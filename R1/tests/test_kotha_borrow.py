import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'code'))
import kotha_borrow as kb

yR = np.array([-0.05, 0.0]); sR = np.array([0.05, 0.06])
ext = dict(m_E=-0.3, V_E=0.01, T2_E=0.02, k_E=5)


def _mean(m):
    return float(m.moments()[0])


def test_fixed_alpha_zero_equals_rct_only():
    a, *_ = kb.rct_only(yR, sR); b, *_ = kb.fixed_power_prior(yR, sR, ext, 0.0)
    assert abs(_mean(a) - _mean(b)) < 1e-12


def test_borrowing_monotone_in_alpha():
    ms = [_mean(kb.fixed_power_prior(yR, sR, ext, a)[0]) for a in (0.1, 0.5, 1.0)]
    assert ms[0] > ms[1] > ms[2] > ext['m_E']


def test_robust_map_between_rct_and_full_borrow():
    r = _mean(kb.rct_only(yR, sR)[0]); m = _mean(kb.robust_map(yR, sR, ext)[0]); f = _mean(kb.fixed_power_prior(yR, sR, ext, 1.0)[0])
    assert f < m < r


def test_robust_map_weight_drops_under_conflict():
    w_ok = kb.robust_map(yR, sR, dict(ext, m_E=-0.02))[1][0]
    w_conf = kb.robust_map(yR, sR, dict(ext, m_E=-1.5))[1][0]
    assert w_conf < w_ok


def test_fixed_effect_matches_inverse_variance():
    r = kb.fixed_effect(yR, sR); w = 1 / sR ** 2
    assert abs(r['est'] - np.exp((w * yR).sum() / w.sum())) < 1e-10 or abs(r['est'] - (w * yR).sum() / w.sum()) < 1e-10


def test_kotha_decision_rules():
    assert kb.kotha_decision(2.0, True, 0.5)[1] is False
    assert kb.kotha_decision(0.5, True, 0.01)[1] is False
    assert kb.kotha_decision(0.5, False, 0.5)[1] is True
