"""Regression and structural/limit checks for the model."""
import unittest
from dataclasses import replace
import numpy as np
from scipy.linalg import expm
from model import *
class Tests(unittest.TestCase):
    def setUp(self):self.p=Rates()
    def test_canonical_matrix_positivity_and_mass(self):
        for n in [0,.04,.8,4.]:
            z=trajectory(replace(self.p,nqo1=n),np.linspace(0,25,151))
            np.testing.assert_allclose(z.sum(axis=1),1.,atol=2e-11)
            self.assertGreaterEqual(z.min(),-1e-11)
    def test_three_integrators(self):
        for p in [self.p,replace(self.p,nqo1=0.),replace(self.p,leuco_rad=.25)]:
            t=np.array([0,.3,4.,12.,25.]);y=trajectory(p,t)
            for i,T in enumerate(t):
                end,auc=exposure(p,T)
                np.testing.assert_allclose(y[i],expm(matrix(p)*T)@init(1.),atol=5e-11)
                np.testing.assert_allclose(end,y[i],atol=5e-11)
                self.assertTrue(np.all(auc>=0))
    def test_integrals_vs_high_resolution_quadrature(self):
        t=np.linspace(0,12,12001);z=trajectory(self.p,t);end,auc=exposure(self.p,12.)
        np.testing.assert_allclose(np.trapezoid(z[:,:4],x=t,axis=0),auc,rtol=4e-7)
    def test_closed_form_balances_and_direction_random(self):
        g=np.random.default_rng(187)
        for _ in range(240):
            p=Rates(**{k:float(10**g.uniform(-1.3,0.65)) for k in asdict(self.p)})
            h=analytic(p); wt=analytic(replace(p,nqo1=.8)); low=analytic(replace(p,nqo1=.04))
            np.testing.assert_allclose(h['auc'][A],h['Ac_AUC_formula'],rtol=1e-10)
            self.assertAlmostEqual(float(h['absorption'].sum()),1.,places=11)
            self.assertGreaterEqual(low['auc'][A],wt['auc'][A])
            sign=np.sign(p.leuco_rad*(p.gstm2+p.ac_other)-p.one_e*p.leuco_exit)
            self.assertEqual(np.sign(wt['auc'][R]-low['auc'][R]),sign)
    def test_no_nqo1_still_makes_leuco_upstream(self):
        p=replace(self.p,nqo1=0.)
        z=trajectory(p,[0,.1,1.])
        self.assertGreater(z[1,L],0.); self.assertGreater(z[2,R],0.)
        self.assertAlmostEqual(analytic(p)['upstream_leuco'],analytic(self.p)['upstream_leuco'])
    def test_storage_only_changes_timing_not_lifetime_ac_exposure(self):
        p=replace(self.p,leuco_exit=0.,leuco_rad=0.)
        q=replace(p,nqo1=0.)
        self.assertAlmostEqual(analytic(p)['auc'][A],analytic(q)['auc'][A],places=12)
        self.assertAlmostEqual(analytic(p)['auc'][R],analytic(q)['auc'][R],places=12)
        self.assertGreater(exposure(q,12.)[1][A],exposure(p,12.)[1][A])
    def test_two_gst_products_are_separate(self):
        p=replace(self.p,gstm2=0.); q=replace(self.p,gstm2_doq=0.)
        self.assertEqual(analytic(p)['absorption'][1],0.)
        self.assertGreater(analytic(p)['absorption'][5],0.)
        self.assertEqual(analytic(q)['absorption'][5],0.)
        self.assertGreater(analytic(q)['absorption'][1],0.)
    def test_optional_leuco_radical_route_can_reverse_radical_not_ac(self):
        p=replace(self.p,leuco_rad=.25); q=replace(p,nqo1=.04)
        self.assertGreater(analytic(q)['auc'][A],analytic(p)['auc'][A])
        self.assertLess(analytic(q)['auc'][R],analytic(p)['auc'][R])
    def test_stationary_no_pulse_and_invalid_values(self):
        self.assertTrue(np.all(trajectory(self.p,[0,3],pulse=0)==0.))
        with self.assertRaises(ValueError):matrix(replace(self.p,ox=-1.))
if __name__=='__main__':unittest.main(verbosity=2)

