"""Toy shapes only; not measured spectra or hyperfine predictions."""
import unittest
import numpy as np
from spectrum_fit import fit
class Synthetic(unittest.TestCase):
    def setUp(self):
        self.x=np.linspace(330,336,1001)
        self.a,self.b,self.c=[(self.x-u)*np.exp(-(self.x-u)**2/.12) for u in [331.5,332.8,334.]]
        self.T=np.c_[self.a,self.b,self.c]
    def test_target_and_two_interferents(self):
        y=self.T@np.array([1.2,.5,.22])+3+.2*(self.x-333)**2
        np.testing.assert_allclose(fit(self.x,y,self.T)['coefficients_in_input_template_units'],[1.2,.5,.22],atol=1e-10)
    def test_competitor_not_false_target(self):
        out=fit(self.x,4*self.b+.7*self.c+2.,self.T)
        self.assertLess(out['coefficients_in_input_template_units'][0],1e-10)
        self.assertLess(out['residual_sum_of_squares_improvement'],1e-10)
    def test_exactly_indistinguishable(self):
        out=fit(self.x,self.a,np.c_[self.a,self.a,self.b])
        self.assertIsNone(out['coefficients_in_input_template_units'])
        self.assertTrue(out['verdict'].startswith('unresolved'))
    def test_near_collinearity_flagged_in_metric(self):
        out=fit(self.x,self.a,np.c_[self.a,self.a+.001*self.b,self.c])
        self.assertLess(out['target_unique_fraction_of_shape_norm'],.01)
    def test_bad_sample_grid(self):
        with self.assertRaises(ValueError):fit(self.x[::-1],self.a,self.T)
    def test_no_biological_identity_call(self):
        g=np.random.default_rng(77);y=1.2*self.a+.6*self.b+g.normal(0,.005,len(self.x))
        self.assertIn('no identity',fit(self.x,y,self.T)['verdict'])
if __name__=='__main__':unittest.main(verbosity=2)

