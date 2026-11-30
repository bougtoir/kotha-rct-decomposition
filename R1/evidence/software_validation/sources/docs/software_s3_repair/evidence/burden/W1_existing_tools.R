# W1: existing tools, native features only (bayesmeta 3.5 + RBesT 1.12). Statin task, outputs O1-O7 where native.
suppressPackageStartupMessages({library(bayesmeta); library(RBesT)})
set.seed(20261122)
d <- read.csv("statins_inputs.csv")
d$y <- log(d$estimate); d$se <- (log(d$ci_upper) - log(d$ci_lower)) / (2 * qnorm(0.975))
R <- d[d$role == "rct", ]; E <- d[d$role == "external", ]
hn <- function(t) dhalfnormal(t, scale = 0.5)
b0 <- bayesmeta(y = R$y, sigma = R$se, mu.prior.mean = 0, mu.prior.sd = 10, tau.prior = hn)
bE <- bayesmeta(y = E$y, sigma = E$se, mu.prior.mean = 0, mu.prior.sd = 10, tau.prior = hn)
print(exp(b0$summary[c("median", "95% lower", "95% upper"), "mu"]))            # O1
print(b0$pposterior(mu = 0))
print(bE$summary[c("mean", "sd"), "mu"])                                          # O2
map <- gMAP(cbind(y, se) ~ 1 | label, data = E, family = gaussian, weights = NULL,
            tau.dist = "HalfNormal", tau.prior = 0.5, beta.prior = cbind(0, 10))
mapx <- automixfit(map)
for (w in c(0.2, 0.5, 0.8)) {                                                     # O6 (tau = 0 RCT likelihood)
  rm <- robustify(mapx, weight = w, mean = summary(mapx)["mean"], sigma = 2)
  po <- postmix(rm, m = sum(R$y / R$se^2) / sum(1 / R$se^2), se = sqrt(1 / sum(1 / R$se^2)))
  print(c(w = w, exp(qmix(po, c(0.025, 0.5, 0.975))), P_lt_1 = pmix(po, 0)))
}
