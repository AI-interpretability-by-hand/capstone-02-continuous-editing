"""Independent checks for the reference implementation or a student submission."""
import unittest
import numpy as np
from numpy.testing import assert_allclose
try:
    import solution as lab
except ModuleNotFoundError as exc:
    if exc.name != "solution":
        raise
    import starter as lab


class Checks(unittest.TestCase):
    def test_data(self):
        x = lab.load()
        self.assertTrue(np.isfinite(x).all())
        assert_allclose(x, lab.generate(), rtol=1.e-9, atol=1.e-10)

    def test_projected_target(self):
        z = np.array([[.1,-.3], [.5,.2]])
        w = np.array([1.,2.,-.4])
        target = np.array([.25,.9])
        modified = lab.move(z, w, target)
        assert_allclose(modified @ w[:-1]+w[-1],lab.logit(target))
        assert_allclose((modified-z) @ np.array([2.,-1.]),0,atol=1.e-10)
        with self.assertRaises(ValueError):
            lab.move(z, np.zeros(3), target)

    def test_endpoint_and_clip(self):
        assert_allclose(lab.logit(np.array([0.,1.])), [-np.log(9999),np.log(9999)])

    def test_preserve_residual(self):
        rows = lab.load()
        train, test = rows[rows[:,1]==0], rows[rows[:,1]==1]
        self.assertFalse(set(train[:,0]) & set(test[:,0]))
        probe = lab.fit(train[:,3:], train[:,2])
        c,V,s,w = probe
        assert_allclose(V.T @ V, np.eye(2),atol=1.e-9)
        assert_allclose(c,train[:,3:].mean(0))
        assert_allclose(((train[:,3:]-c) @ V/s).std(0), np.ones(2))
        states = lab.arms(test[:,3:],test[:,2],probe)
        residual = states["raw"]-states["pca"]
        assert_allclose(residual @ V,0.,atol=1.e-9)
        for k in ("flip","same"):
            assert_allclose(states[k+"_plus_residual"]-states[k],residual,atol=1.e-9)

    def test_target_vs_behavior(self):
        out = lab.run(lab.load())
        self.assertLess(out["flip"]["max_logit_error"],1.e-9)
        self.assertLess(out["same"]["max_logit_error"],1.e-9)
        self.assertGreater(out["pca"]["mean_absolute_shift"],.10)
        self.assertGreater(out["flip_plus_residual"]["slope"]-out["flip"]["slope"], .05)
        self.assertEqual(lab.paper_check()["exceptions"],[(7,"DO",30),(7,"DO",35)])


if __name__ == "__main__":
    unittest.main(verbosity=2)
