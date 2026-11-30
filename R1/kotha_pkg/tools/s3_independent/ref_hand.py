"""S3 independent reference (REF-H / REF-H401). Does NOT import kotha or kotha_borrow.

Written from the model specification (S1/S2 docs), not from the engine code paths:
  y_i ~ N(mu, s_i^2 + tau^2) (marginal over theta_i), tau ~ HalfNormal(0.5), prior on mu a normal mixture.
Marginal likelihood per prior component uses the full multivariate-normal density of y with covariance
diag(s^2 + tau^2) + V_k * 11' (the engine instead factorises via a precision-weighted mean).
REF-H integrates tau over (0, inf) adaptively (scipy.integrate.quad); REF-H401 uses a 401-point
trapezoid on [0, 2] (the documented engine grid) so algorithm and grid error can be separated.
"""
import json, math, sys
import numpy as np
from scipy import integrate, optimize, special

SC = 0.5
LOG_THR = [0.0, math.log(0.9), math.log(0.85), math.log(0.8)]

def to_log(e):
    y = math.log(e["estimate"])
    if e.get("se_log") is not None:
        return y, float(e["se_log"])
    z = special.ndtri(1 - (1 - e["ci_level"]) / 2)
    return y, (math.log(e["ci_upper"]) - math.log(e["ci_lower"])) / (2 * z)

def hn_pdf(t):
    return math.sqrt(2 / math.pi) / SC * math.exp(-t * t / (2 * SC * SC))

def mvn_logpdf(y, cov, m):
    d = y - m
    sign, ld = np.linalg.slogdet(cov)
    return -0.5 * (len(y) * math.log(2 * math.pi) + ld + d @ np.linalg.solve(cov, d))

class Post:
    """Posterior of mu: mixture over tau and prior components (w_k, m_k, V_k)."""
    def __init__(self, y, s, comps, mode):
        self.y, self.s, self.comps, self.mode = np.asarray(y, float), np.asarray(s, float), comps, mode
        J = np.ones((len(y), len(y)))
        self._J = J
        # shift for numerical stability: log integrand at tau = 0
        self.shift = max(self._logterms(0.0)[0])
        self.Z = self._integrate(lambda t: sum(self._w(t)))
        self.comp_post = [self._integrate(lambda t, k=k: self._w(t)[k]) / self.Z for k in range(len(comps))]

    def _logterms(self, t):
        out, pm, pv = [], [], []
        D = np.diag(self.s ** 2 + t * t)
        prec = np.sum(1 / (self.s ** 2 + t * t))
        sw = np.sum(self.y / (self.s ** 2 + t * t))
        for (w, m, V) in self.comps:
            out.append(math.log(w) + mvn_logpdf(self.y, D + V * self._J, m))
            v = 1 / (1 / V + prec); pv.append(v); pm.append(v * (m / V + sw))
        return out, pm, pv

    def _w(self, t):
        lt, _, _ = self._logterms(t)
        return [math.exp(a - self.shift) * hn_pdf(t) for a in lt]

    def _integrate(self, f):
        if self.mode == "quad":
            v, _ = integrate.quad(f, 0, np.inf, epsabs=0, epsrel=1e-11, limit=400)
            return v
        t = np.linspace(0, 4 * SC, 401); h = t[1] - t[0]
        vals = np.array([f(x) for x in t]); return h * (vals.sum() - 0.5 * (vals[0] + vals[-1]))

    def _cond(self, t, g):
        lt, pm, pv = self._logterms(t)
        return sum(math.exp(a - self.shift) * hn_pdf(t) * g(m, v) for a, m, v in zip(lt, pm, pv))

    def expect(self, g):
        return self._integrate(lambda t: self._cond(t, g)) / self.Z

    def cdf(self, x):
        return self.expect(lambda m, v: special.ndtr((x - m) / math.sqrt(v)))

    def summary(self):
        mean = self.expect(lambda m, v: m)
        sd = math.sqrt(self.expect(lambda m, v: v + m * m) - mean ** 2)
        q = {}
        for p in (0.025, 0.5, 0.975):
            q[p] = optimize.brentq(lambda x: self.cdf(x) - p, mean - 40 * sd, mean + 40 * sd, xtol=1e-13, rtol=1e-13)
        out = {"post_mean_log": mean, "post_sd_log": sd, "ratio_lo": math.exp(q[0.025]),
               "ratio_median": math.exp(q[0.5]), "ratio_hi": math.exp(q[0.975])}
        for thr, name in zip(LOG_THR, ["P_lt_1", "P_lt_0.90", "P_lt_0.85", "P_lt_0.80"]):
            out[name] = self.cdf(thr)
        return out

def dl(y, s):
    w = 1 / s ** 2; fe = np.sum(w * y) / np.sum(w); k = len(y)
    Q = np.sum(w * (y - fe) ** 2); C = np.sum(w) - np.sum(w * w) / np.sum(w)
    t2 = max(0.0, (Q - (k - 1)) / C) if k > 1 else 0.0
    return t2, 1 / np.sum(1 / (s ** 2 + t2)), 1 / np.sum(w)

def reference(job, mode):
    R = [to_log(e) for e in job["estimates"] if e["role"] == "rct"]
    E = [to_log(e) for e in job["estimates"] if e["role"] == "external"]
    yR, sR = np.array([a for a, _ in R]), np.array([b for _, b in R])
    yE, sE = np.array([a for a, _ in E]), np.array([b for _, b in E])
    res = {}
    r0 = Post(yR, sR, [(1.0, 0.0, 100.0)], mode); res["rct_only"] = r0.summary()
    pe = Post(yE, sE, [(1.0, 0.0, 100.0)], mode)
    mE = pe.expect(lambda m, v: m); VE = pe.expect(lambda m, v: v + m * m) - mE ** 2
    # E[tau^2 | yE]
    T2 = pe._integrate(lambda t: t * t * sum(pe._w(t))) / pe.Z
    res["external_summary"] = {"m_E": mE, "V_E": VE, "T2_E": T2, "k_E": len(yE)}
    z = (res["rct_only"]["post_mean_log"] - mE) / math.sqrt(res["rct_only"]["post_sd_log"] ** 2 + VE + T2)
    res["conflict_diagnostics"] = {"z": z, "p": 2 * special.ndtr(-abs(z))}
    t2, vdl, vfe = dl(yR, sR)
    req = ((special.ndtri(0.975) + special.ndtri(0.8)) / abs(math.log(job["clinically_relevant_ratio"]))) ** 2
    res["rct_info"] = {"dl_tau2": t2, "fisher_information_dl": 1 / vdl, "fisher_information_fe": 1 / vfe,
                       "required_information": req, "info_fraction": (1 / vdl) / req}
    meth = {}
    for a in (0.1, 0.2, 0.3, 0.5, 0.7, 1.0):
        p = Post(yR, sR, [(1.0, mE, VE / a)], mode); meth[f"Fixed-alpha power prior (alpha={a})"] = dict(p.summary(), borrowing_strength=a)
    alphas = [i / 100 for i in range(1, 101)]
    p = Post(yR, sR, [(1 / 100, mE, VE / a) for a in alphas], mode)
    meth["Normalised power prior (alpha~U(0,1))"] = dict(p.summary(), borrowing_strength=float(np.dot(p.comp_post, alphas)))
    for w in (0.2, 0.5, 0.8):
        p = Post(yR, sR, [(1 - w, mE, VE + T2), (w, mE, 4.0)], mode)
        meth[f"Robust MAP (w_vague={w})"] = dict(p.summary(), borrowing_strength=p.comp_post[0])
    res["methods"] = meth
    # tipping alpha on the 0.01 grid, with bracket values
    tip = {}
    for thr in (0.975, 0.95):
        found = None; prev = None
        for i in range(0, 101):
            a = i / 100
            P = Post(yR, sR, [(1.0, 0.0, 100.0)] if a == 0 else [(1.0, mE, VE / a)], mode).cdf(0.0)
            if P >= thr:
                found = {"alpha": a, "P_at_alpha": P, "P_at_prev": prev}; break
            prev = P
        tip[str(thr)] = found if found else {"alpha": None, "P_at_1": prev}
    res["tipping_alpha"] = tip
    return res

if __name__ == "__main__":
    job = json.load(open(sys.argv[1])); mode = sys.argv[2]
    json.dump(reference(job, mode), open(sys.argv[3], "w"), indent=1)
