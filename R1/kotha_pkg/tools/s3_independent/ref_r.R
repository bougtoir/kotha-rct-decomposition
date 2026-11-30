# S3 independent R references (written for S3; does not reuse S2 crosscheck.R).
# REF-BM: bayesmeta 3.5, mu ~ N(0, 10^2), tau ~ HalfNormal(0.5): RCT-only posterior and external summary.
# REF-RB: RBesT 1.12, robust MAP prior (1-w) N(m_E, V_E+T2_E) + w N(m_E, 2^2) updated with the
#         fixed-effect (tau = 0) RCT likelihood N(ybar_FE, 1/sum(w_i)); compared with the engine run at tau = 0.
# REF-DL: metafor 5.2.1 rma(method = "DL") for the DerSimonian-Laird tau^2 and SE.
suppressPackageStartupMessages({library(jsonlite); library(bayesmeta); library(RBesT); library(metafor)})
args <- commandArgs(TRUE); job <- fromJSON(args[1], simplifyVector = FALSE)
tolog <- function(e) {
  y <- log(e$estimate)
  if (!is.null(e$se_log)) return(c(y, e$se_log))
  z <- qnorm(1 - (1 - e$ci_level) / 2); c(y, (log(e$ci_upper) - log(e$ci_lower)) / (2 * z))
}
R <- do.call(rbind, lapply(Filter(function(e) e$role == "rct", job$estimates), tolog))
E <- do.call(rbind, lapply(Filter(function(e) e$role == "external", job$estimates), tolog))
bm <- function(M) bayesmeta(y = M[, 1], sigma = M[, 2], mu.prior.mean = 0, mu.prior.sd = 10,
                            tau.prior = function(t) dhalfnormal(t, scale = 0.5))
summ <- function(b) {
  q <- b$qposterior(mu.p = c(0.025, 0.5, 0.975))
  list(post_mean_log = unname(b$summary["mean", "mu"]), post_sd_log = unname(b$summary["sd", "mu"]),
       ratio_lo = exp(q[1]), ratio_median = exp(q[2]), ratio_hi = exp(q[3]),
       P_lt_1 = b$pposterior(mu = 0), "P_lt_0.90" = b$pposterior(mu = log(0.9)),
       "P_lt_0.85" = b$pposterior(mu = log(0.85)), "P_lt_0.80" = b$pposterior(mu = log(0.8)))
}
b0 <- bm(R); bE <- bm(E)
T2 <- integrate(function(t) t^2 * bE$dposterior(tau = t), 0, Inf, rel.tol = 1e-10)$value
out <- list(rct_only = summ(b0),
            external_summary = list(m_E = unname(bE$summary["mean", "mu"]), V_E = unname(bE$summary["sd", "mu"])^2, T2_E = T2))
d <- rma(yi = R[, 1], sei = R[, 2], method = "DL")
out$rct_info <- list(dl_tau2 = d$tau2, fisher_information_dl = 1 / d$se^2,
                     fisher_information_fe = 1 / rma(yi = R[, 1], sei = R[, 2], method = "FE")$se^2)
w <- 1 / R[, 2]^2; ybar <- sum(w * R[, 1]) / sum(w); se <- sqrt(1 / sum(w))
mE <- out$external_summary$m_E; VE <- out$external_summary$V_E
rb <- list()
for (wv in c(0.2, 0.5, 0.8)) {
  pr <- mixnorm(inf = c(1 - wv, mE, sqrt(VE + T2)), vague = c(wv, mE, 2))
  po <- postmix(pr, m = ybar, se = se)
  q <- qmix(po, c(0.025, 0.5, 0.975))
  rb[[sprintf("Robust MAP (w_vague=%s)", wv)]] <- list(
    post_mean_log = summary(po)[["mean"]], post_sd_log = summary(po)[["sd"]],
    ratio_lo = exp(q[1]), ratio_median = exp(q[2]), ratio_hi = exp(q[3]),
    P_lt_1 = pmix(po, 0), "P_lt_0.85" = pmix(po, log(0.85)), w_informative = unname(po[1, 1]))
}
out$rbest_tau0 <- rb
out$versions <- list(R = R.version.string, bayesmeta = as.character(packageVersion("bayesmeta")),
                     RBesT = as.character(packageVersion("RBesT")), metafor = as.character(packageVersion("metafor")))
write_json(out, args[2], auto_unbox = TRUE, digits = NA, pretty = TRUE)
