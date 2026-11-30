# S3-R: exercise competitor functions on the same aggregate statin inputs (not only READMEs).
# Output: one row per (package, check) with what was actually executed and the observed result.
args <- commandArgs(TRUE); inp <- args[1]; out <- args[2]
suppressMessages({library(jsonlite)})
d <- read.csv(inp, stringsAsFactors = FALSE)
z <- qnorm(1 - (1 - d$ci_level) / 2)
d$y <- log(d$estimate); d$se <- (log(d$ci_upper) - log(d$ci_lower)) / (2 * z)
R <- d[d$role == "rct", ]; E <- d[d$role == "external", ]
wR <- 1 / R$se^2; yR <- sum(wR * R$y) / sum(wR); seR <- sqrt(1 / sum(wR))
rows <- list()
add <- function(pkg, check, executed, result, note = "") rows[[length(rows) + 1]] <<- data.frame(package = pkg, version = tryCatch(as.character(packageVersion(pkg)), error = function(e) "not installed"), check = check, executed = executed, result = result, note = note)
run <- function(pkg, check, expr, note = "") {
  r <- tryCatch(list(ok = TRUE, v = force(expr)), error = function(e) list(ok = FALSE, v = conditionMessage(e)))
  add(pkg, check, if (r$ok) "yes" else "error", substr(paste(format(r$v, digits = 6), collapse = "; "), 1, 300), note)
}
kw <- function(pkg) { if (!requireNamespace(pkg, quietly = TRUE)) return(add(pkg, "exports", "no", "package not installed", "function-level check not possible"))
  ex <- getNamespaceExports(pkg)
  add(pkg, "exports", "yes", paste(length(ex), "exported objects"), "")
  for (k in c("estimand", "provenance", "tipping", "report", "export|json|save", "conflict|compat|prior_data"))
    add(pkg, paste0("exports matching /", k, "/"), "yes", { m <- grep(k, ex, value = TRUE, ignore.case = TRUE); if (length(m)) paste(head(m, 8), collapse = ",") else "none" }, "name search only; a feature may exist under another name")
}
for (p in c("RBesT", "bayesmeta", "metafor", "bayesDP", "SAMprior", "NPP", "BayesPPD", "historicalborrow", "psrwe", "psborrow2", "hdbayes")) kw(p)
set.seed(20261122)
suppressMessages(library(RBesT))
run("RBesT", "gMAP on 5 external log-HRs (HalfNormal(0.5) tau, N(0,10^2) mean)", {
  map_fit <<- gMAP(cbind(y, se) ~ 1 | label, data = E, family = gaussian, weights = NULL, tau.dist = "HalfNormal", tau.prior = 0.5, beta.prior = cbind(0, 10))
  s <- summary(map_fit)$theta.pred; c(mean = s[["mean"]], sd = s[["sd"]]) })
run("RBesT", "automixfit + robustify(w=0.5) + postmix with pooled RCT log-HR", {
  mix <- automixfit(map_fit); rmap <- robustify(mix, weight = 0.5, mean = summary(mix)[["mean"]], sigma = 2)
  post <- postmix(rmap, m = yR, se = seR); c(P_HR_lt_1 = pmix(post, 0), post_weight_informative = sum(post[1, -ncol(post)])) },
  "robust MAP, RCT-only analysis, conflict assessment of design credibility not part of this call")
suppressMessages(library(bayesmeta))
run("bayesmeta", "RCT-only random-effects, HalfNormal(0.5) tau, N(0,10^2) mu", {
  b <- bayesmeta(y = R$y, sigma = R$se, labels = R$label, tau.prior = function(t) dhalfnormal(t, scale = 0.5), mu.prior = c(0, 10))
  c(mu_mean = b$summary["mean", "mu"], P_HR_lt_1 = b$pposterior(mu = 0)) })
suppressMessages(library(metafor))
run("metafor", "rma REML on external log-HRs + prediction interval", { m <- rma(yi = E$y, sei = E$se); p <- predict(m); c(mu = p$pred, pi_lb = p$pi.lb, pi_ub = p$pi.ub) })
if (requireNamespace("bayesDP", quietly = TRUE)) { suppressMessages(library(bayesDP))
run("bayesDP", "bdpnormal one-arm with summary inputs (log-HR as mean; N=1000, sigma=se*sqrt(N) so that sigma/sqrt(N)=se)", {
  m0 <- rma(yi = E$y, sei = E$se, method = "FE")
  f <- bdpnormal(mu_t = yR, sigma_t = seR * sqrt(1000), N_t = 1000, mu0_t = m0$b[1], sigma0_t = m0$se * sqrt(1000), N0_t = 1000, method = "fixed", number_mcmc = 20000)
  c(alpha_discount = f$posterior_treatment$alpha_discount, post_mean = mean(f$posterior_treatment$posterior_mu)) },
  "mapping a log-HR to a one-arm normal mean is this audit's adaptation, not a documented use") }
if (requireNamespace("SAMprior", quietly = TRUE)) { suppressMessages(library(SAMprior))
run("SAMprior", "SAM_weight(LRT) with RBesT MAP mixture and pooled RCT mean", {
  mix <- automixfit(map_fit); sigma(mix) <- seR
  c(w_SAM = SAM_weight(if.prior = mix, delta = 0.2, method.w = "LRT", m = yR, n = 1, sigma = seR)) }, "delta=0.2 on log-HR chosen by this audit") }
add("NPP", "NormalNPP_MCMC signature", "yes", paste(names(formals(NPP::NormalNPP_MCMC)), collapse = ","), "requires current/historical sample size, mean and variance per arm (CompStat); not run on HR aggregates")
add("BayesPPD", "glm.fixed.a0 signature", if (requireNamespace("BayesPPD", quietly = TRUE)) "yes" else "no", tryCatch(paste(names(formals(BayesPPD::glm.fixed.a0)), collapse = ","), error = function(e) "not installed"), "inputs are patient-level design matrices / outcomes; aggregate HRs not supported")
add("historicalborrow", "hb_mcmc_mixture signature", if (requireNamespace("historicalborrow", quietly = TRUE)) "yes" else "no", tryCatch(paste(names(formals(historicalborrow::hb_mcmc_mixture)), collapse = ","), error = function(e) "not installed"), "inputs are patient-level data frames")
add("psrwe", "exports (propensity-score RWE)", if (requireNamespace("psrwe", quietly = TRUE)) "yes" else "no", tryCatch(paste(head(getNamespaceExports("psrwe"), 12), collapse = ","), error = function(e) "not installed"), "propensity scores need patient-level covariates")
o <- do.call(rbind, rows); o$R <- R.version.string; write.csv(o, out, row.names = FALSE)
