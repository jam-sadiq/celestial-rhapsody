import numpy as np
import pytest

from celestial_rhapsody import System, accelerations, simulate


def original_n_body_acc(positions, masses, G=1.0):
    """Loop version, as written in the original nbody.py (N_Body), for comparison."""
    acc = np.zeros_like(positions)
    for i in range(len(positions)):
        for k in range(len(positions)):
            if k != i:
                r_ik = positions[i] - positions[k]
                acc[i] -= G * masses[k] * r_ik / np.linalg.norm(r_ik) ** 3
    return acc


def circular_binary(dt=0.01, T=10.0):
    # Two unit masses 1 apart, each on a circle of radius 0.5: v = sqrt(G m / (4 r)) = sqrt(0.5)
    v = np.sqrt(0.5)
    return System(names=["a", "b"], masses=[1, 1], positions=[[0.5, 0], [-0.5, 0]],
                  velocities=[[0, v], [0, -v]], G=1.0, dt=dt, final_time=T)


def test_vectorised_matches_original_loop():
    rng = np.random.default_rng(1)
    pos, m = rng.normal(size=(7, 2)), rng.uniform(0.1, 2, size=7)
    np.testing.assert_allclose(accelerations(pos, m, G=2.5), original_n_body_acc(pos, m, G=2.5))


def test_newtons_law_two_bodies():
    a = accelerations(np.array([[0.0, 0.0], [2.0, 0.0]]), np.array([3.0, 1.0]))
    np.testing.assert_allclose(a, [[0.25, 0.0], [-0.75, 0.0]])


def test_total_momentum_change_is_zero():
    rng = np.random.default_rng(0)
    m = rng.uniform(0.5, 2, size=5)
    a = accelerations(rng.normal(size=(5, 3)), m)
    np.testing.assert_allclose(np.sum(m[:, None] * a, axis=0), 0, atol=1e-12)


def test_rk4_circular_orbit():
    tr = simulate(circular_binary())
    sep = np.linalg.norm(tr.positions[:, 0] - tr.positions[:, 1], axis=-1)
    np.testing.assert_allclose(sep, 1.0, rtol=1e-6)
    assert tr.energy_drift < 1e-8


def test_higher_order_is_more_accurate():
    drift = {m: simulate(circular_binary(dt=0.01, T=5), method=m).energy_drift for m in ("euler", "rk2", "rk4")}
    assert drift["rk4"] < drift["rk2"] < drift["euler"]


def test_ends_exactly_at_final_time():
    tr = simulate(circular_binary(dt=0.03, T=1.0), save_every=7)
    assert tr.times[0] == 0.0
    assert tr.times[-1] == pytest.approx(1.0)


def test_bad_method():
    with pytest.raises(ValueError):
        simulate(circular_binary(), method="magic")
