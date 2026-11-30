#!/usr/bin/env python3
"""Gate 3: constructive nonidentification example (two data-generating worlds, identical observable aggregate data).

World A: no effect modification (Delta=0), observational bias b=-0.25.
World B: effect modification Delta=-0.25, no observational bias (b=0).
Trials enrol no stratum-U patients (rct_U=0); observational studies report stratum U only.
Observational counts arise from the confounded association thU+b, so the observable distribution
depends on (thR, thU+b) only. Both worlds are therefore generated from their common reduced form
(thU+b, bias 0), which yields bit-identical datasets from the same seeds, while the stratum-U target
effect differs by 0.25 on the log-OR scale. The confirmatory generator (simulation_R1.gen) computes the
observational SE at the causal thU rather than at thU+b; the size of that approximation is reported.
"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import simulation_R1 as S
import sim_stagec_R1 as C

REPS = 1000
base = dict(theta0=0.0, thR=0.0, rct_U=0.0, n_arm=2500, obs_report='U', pi_O=1.0, pi_target=1.0, relevance=False, rho=1.0, cfg='U')
WA = dict(base, delta=0.0, thU=0.0, obs_bias=-0.25, target=0.0)
WB = dict(base, delta=-0.25, thU=-0.25, obs_bias=0.0, target=-0.25)


def reduced(w):
    return dict(w, thU=w['thU'] + w['obs_bias'], obs_bias=0.0)


def main():
    est = {w: {m: [] for m in C.METHODS} for w in 'AB'}
    for r in range(REPS):
        dA = S.gen(np.random.default_rng(20261122 + 5000 + r), reduced(WA))
        dB = S.gen(np.random.default_rng(20261122 + 5000 + r), reduced(WB))
        assert all(np.array_equal(a, b) for a, b in zip(dA, dB)), 'observable data differ'
        for w, d, s in [('A', dA, WA), ('B', dB, WB)]:
            res, *_ = C.fit(*d, s, True, True)
            for m, v in res.items():
                est[w][m].append(v[0])
    out = {'reps': REPS, 'identical_datasets': True, 'target_A': WA['target'], 'target_B': WB['target'], 'methods': {}}
    for m in C.METHODS:
        a, b = np.array(est['A'][m]), np.array(est['B'][m])
        assert np.array_equal(a, b)
        out['methods'][m] = dict(mean_est=float(a.mean()), bias_A=float(a.mean() - WA['target']), bias_B=float(b.mean() - WB['target']),
                                 sum_abs_bias=float(abs(a.mean() - WA['target']) + abs(b.mean() - WB['target'])))
    sa = S.gen(np.random.default_rng(1), WA)[3]; sb = S.gen(np.random.default_rng(1), WB)[3]
    out['confirmatory_generator_obs_se_max_rel_diff'] = float(np.max(np.abs(sa - sb) / sb))
    json.dump(out, open(os.path.join(S.RES, 'two_worlds_R1.json'), 'w'), indent=1)
    for m, v in out['methods'].items():
        print(f"{m:32s} mean {v['mean_est']:+.4f} biasA {v['bias_A']:+.4f} biasB {v['bias_B']:+.4f} sum|bias| {v['sum_abs_bias']:.4f}")


if __name__ == '__main__':
    main()
