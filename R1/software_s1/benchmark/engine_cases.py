import json, time
import numpy as np
import kotha_borrow as kb
TP = ('halfnormal', 0.5)

def s(m):
    r = kb.summarise(m); return {k: float(r[k]) for k in ('mean', 'sd', 'lo', 'median', 'hi', 'p_lt_1.00')}

def run(cases):
    out = {}
    for name, c in cases.items():
        yR, sR, yE, sE = map(np.asarray, (c['yR'], c['sR'], c['yE'], c['sE']))
        t0 = time.perf_counter()
        ext = kb.external_summary(yE, sE, tau_prior=TP)
        m0, *_ = kb.rct_only(yR, sR, tau_prior=TP)
        mm, cw, *_ = kb.robust_map(yR, sR, ext, w_vague=0.5, tau_prior=TP)
        mf, *_ = kb.fixed_power_prior(yR, sR, ext, 0.3, tau_prior=TP)
        mn, cwn, al = kb.normalised_power_prior(yR, sR, ext, tau_prior=TP)
        comp = kb.compatibility(m0.moments()[0], m0.moments()[1], ext)
        tip = None
        for a in np.round(np.arange(0.0, 1.0001, 0.01), 2):
            if kb.fixed_power_prior(yR, sR, ext, a, tau_prior=TP)[0].cdf(0.0)[0] >= 0.975:
                tip = float(a); break
        z0, *_ = kb.rct_only(yR, sR, tau_prior=('zero', 0))
        zm, zcw, *_ = kb.robust_map(yR, sR, ext, w_vague=0.5, tau_prior=('zero', 0))
        out[name] = {'ext': {k: float(v) for k, v in ext.items()}, 'rct_only': s(m0), 'robust_map_w05': s(mm),
                     'robust_map_post_inf_weight': float(cw[0]), 'fixed_pp_a03': s(mf), 'npp': s(mn),
                     'npp_mean_alpha': float(np.sum(cwn * al)), 'compat_p': float(comp['p']), 'tipping_alpha_975': tip,
                     'tau0_rct_only': s(z0), 'tau0_robust_map_w05': s(zm), 'tau0_post_inf_weight': float(zcw[0]),
                     'seconds': time.perf_counter() - t0}
    return out
