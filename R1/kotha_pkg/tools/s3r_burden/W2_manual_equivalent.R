# W2: manual KOTHA-equivalent. Same statin task, all outputs O1-O15, written by hand in R.
suppressPackageStartupMessages({library(bayesmeta); library(RBesT); library(jsonlite); library(digest)})
d <- read.csv("statins_inputs.csv", stringsAsFactors = FALSE)
d$y <- log(d$estimate); d$se <- (log(d$ci_upper) - log(d$ci_lower)) / (2 * qnorm(0.975))
R <- d[d$role == "rct", ]; E <- d[d$role == "external", ]
hn <- function(t) dhalfnormal(t, scale = 0.5)
bm <- function(x) bayesmeta(y = x$y, sigma = x$se, mu.prior.mean = 0, mu.prior.sd = 10, tau.prior = hn)
b0 <- bm(R); bE <- bm(E)
summ_bm <- function(b) list(median = exp(b$qposterior(mu.p = 0.5)), lo = exp(b$qposterior(mu.p = 0.025)),
                            hi = exp(b$qposterior(mu.p = 0.975)), P_lt_1 = b$pposterior(mu = 0))
mE <- unname(bE$summary["mean", "mu"]); VE <- unname(bE$summary["sd", "mu"])^2
T2 <- integrate(function(t) t^2 * bE$dposterior(tau = t), 0, Inf)$value
mR <- unname(b0$summary["mean", "mu"]); VR <- unname(b0$summary["sd", "mu"])^2
z <- (mR - mE) / sqrt(VR + VE); conflict <- list(z = z, p = 2 * pnorm(-abs(z)))   # O3
tau <- seq(0, 2, length.out = 401); wt <- c(0.5, rep(1, 399), 0.5) * dhalfnormal(tau, scale = 0.5)
post_mix <- function(m0, v0) {   # RE likelihood for the RCTs with a normal prior on mu, integrated over tau
  lw <- mu <- v <- numeric(length(tau))
  for (i in seq_along(tau)) {
    s2 <- R$se^2 + tau[i]^2; prec <- 1 / v0 + sum(1 / s2)
    v[i] <- 1 / prec; mu[i] <- v[i] * (m0 / v0 + sum(R$y / s2))
    lw[i] <- log(wt[i] + 1e-300) + dmvnorm_ind(R$y, m0, v0, s2)
  }
  list(w = exp(lw - max(lw)) / sum(exp(lw - max(lw))), mu = mu, v = v, lml = max(lw) + log(sum(exp(lw - max(lw)))))
}
dmvnorm_ind <- function(y, m0, v0, s2) {   # marginal log-likelihood of y under mu ~ N(m0, v0), y_i ~ N(mu, s2_i)
  S <- diag(s2, length(y)) + v0; as.numeric(-0.5 * (determinant(S)$modulus + t(y - m0) %*% solve(S, y - m0)))
}
pmixn <- function(p, x) sum(p$w * pnorm(x, p$mu, sqrt(p$v)))
qmixn <- function(p, q) uniroot(function(x) pmixn(p, x) - q, c(-10, 10), tol = 1e-12)$root
summ_mix <- function(p) list(median = exp(qmixn(p, 0.5)), lo = exp(qmixn(p, 0.025)), hi = exp(qmixn(p, 0.975)),
                             P_lt_1 = pmixn(p, 0), P_lt_085 = pmixn(p, log(0.85)))
fixed <- lapply(c(0.1, 0.2, 0.3, 0.5, 0.7, 1.0), function(a) c(alpha = a, summ_mix(post_mix(mE, VE / a))))   # O4
al <- seq(0.01, 1, by = 0.01); comps <- lapply(al, function(a) post_mix(mE, VE / a))                      # O5
lml <- sapply(comps, `[[`, "lml"); npp_w <- exp(lml - max(lml)) / sum(exp(lml - max(lml)))   # p(alpha | RCT) with uniform alpha prior
npp <- list(w = unlist(lapply(seq_along(al), function(k) npp_w[k] * comps[[k]]$w)),
            mu = unlist(lapply(comps, `[[`, "mu")), v = unlist(lapply(comps, `[[`, "v")))
rmap <- lapply(c(0.2, 0.5, 0.8), function(w) {                                                              # O6
  a <- post_mix(mE, VE + T2); b <- post_mix(mE, 4); m <- max(a$lml, b$lml)
  wa <- (1 - w) * exp(a$lml - m); wb <- w * exp(b$lml - m); wa <- wa / (wa + wb)
  p <- list(w = c(wa * a$w, (1 - wa) * b$w), mu = c(a$mu, b$mu), v = c(a$v, b$v)); c(w_vague = w, summ_mix(p), w_informative = wa)
})
tip <- sapply(c(0.975, 0.95), function(th) { ok <- al[sapply(comps, pmixn, 0) >= th]; if (length(ok)) min(ok) else NA })  # O7
meta <- fromJSON("statins_meta.json", simplifyVector = FALSE)                                               # O8-O10 typed by hand
out <- list(primary = "rct_only", rct_only = summ_bm(b0), external = list(m_E = mE, V_E = VE, T2_E = T2),     # O11
            conflict = conflict, stage_c = meta$stage_c,
            borrowing_label = if (meta$stage_c$judgement == "credible") "conditional" else "EXPLORATORY",    # O12
            fixed_alpha = fixed, npp = summ_mix(npp), robust_map = rmap, tipping_alpha = setNames(as.list(tip), c("0.975", "0.95")),
            target_estimand = meta$target_estimand, provenance = d[, c("label", "source_doi", "source_locator", "verification_level")])
out$input_hash <- digest(toJSON(list(d, meta), auto_unbox = TRUE, digits = NA), "sha256", serialize = FALSE)  # O14
write_json(out, "W2_result.json", auto_unbox = TRUE, digits = NA, pretty = TRUE)                            # O13
out$result_hash <- digest(file = "W2_result.json", algo = "sha256")
html <- c("<html><body><h1>Statin borrowing report</h1>",                                                     # O15
          sprintf("<h2>RCT-only (primary)</h2><p>HR %.3f (%.3f-%.3f), P(HR<1)=%.3f</p>", out$rct_only$median, out$rct_only$lo, out$rct_only$hi, out$rct_only$P_lt_1),
          sprintf("<p>Conflict z=%.2f p=%.3f (statistical diagnostic)</p><p>Stage C judgement (human): %s</p>", z, conflict$p, meta$stage_c$judgement),
          sprintf("<h2>Borrowing: %s</h2>", out$borrowing_label),
          paste0("<p>Fixed alpha ", sapply(fixed, function(f) sprintf("%.1f: HR %.3f", f$alpha, f$median)), "</p>"),
          paste0("<p>Robust MAP w=", sapply(rmap, function(f) sprintf("%.1f: HR %.3f", f$w_vague, f$median)), "</p>"),
          sprintf("<p>Tipping alpha: %s</p><p>input %s result %s</p></body></html>", paste(tip, collapse = ", "), out$input_hash, out$result_hash))
writeLines(html, "W2_report.html")
