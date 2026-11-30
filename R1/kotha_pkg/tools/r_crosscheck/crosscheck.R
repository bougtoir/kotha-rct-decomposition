# S2 independent cross-check of the packaged engine against bayesmeta (RCT-only RE posterior) and RBesT (robust MAP, tau=0 likelihood).
suppressMessages({library(jsonlite); library(bayesmeta); library(RBesT)})
H <- getwd(); cases <- fromJSON(file.path(H, "inputs_s2.json"))
out <- list(runtime = paste(R.version.string, "bayesmeta", packageVersion("bayesmeta"), "RBesT", packageVersion("RBesT")))
for (nm in names(cases)) {
  c <- cases[[nm]]; tp <- function(t) dhalfnormal(t, scale = 0.5)
  bR <- bayesmeta(y = c$yR, sigma = c$sR, mu.prior.mean = 0, mu.prior.sd = 10, tau.prior = tp)
  bE <- bayesmeta(y = c$yE, sigma = c$sE, mu.prior.mean = 0, mu.prior.sd = 10, tau.prior = tp)
  qR <- bR$qposterior(mu.p = c(0.025, 0.5, 0.975))
  ET2 <- integrate(function(t) t^2 * bE$dposterior(tau = t), 0, Inf)$value
  e <- c$package_external
  prior <- mixnorm(inf = c(0.5, e$m_E, sqrt(e$V_E + e$T2_E)), rob = c(0.5, e$m_E, 2), sigma = 1)
  ybar <- sum(c$yR / c$sR^2) / sum(1 / c$sR^2); se <- 1 / sqrt(sum(1 / c$sR^2))
  post <- postmix(prior, m = ybar, se = se); q <- qmix(post, c(0.025, 0.5, 0.975))
  out[[nm]] <- list(
    bayesmeta_rct_only = list(mean = bR$summary["mean", "mu"], sd = bR$summary["sd", "mu"], lo = qR[1], median = qR[2], hi = qR[3]),
    bayesmeta_external = list(m_E = bE$summary["mean", "mu"], V_E = bE$summary["sd", "mu"]^2, T2_E = ET2),
    rbest_tau0_robust_map_w05 = list(mean = summary(post)[["mean"]], sd = summary(post)[["sd"]], lo = q[1], median = q[2], hi = q[3],
                                     post_inf_weight = unname(post[1, "inf"])))
}
write_json(out, file.path(H, "result_r_s2.json"), auto_unbox = TRUE, digits = NA, pretty = TRUE)
cat("ok\n")
