"""Local overlap comparisons and a Gaussian exponential-tilt diagnostic."""
import csv,json,math
a=json.load(open('results/results.json'));rows=[]
pairs={'CGA':(2.55,2.60),'SQA':(2.50,2.55)};kBT=.00198720425864083*310.15
for k,(r0,r1) in pairs.items():
 z=a[k];re=z['reactant_H'];ts=z['saddle_H'];s=re['thermal']['25']['quantum_A'];bas=z['archived_electronic_barrier_semilocal']
 def b(r):return bas+.5*(ts['R_k_kcal_A2']*(r-ts['R_A'])**2-re['R_k_kcal_A2']*(r-re['R_A'])**2)
 b0,b1=b(r0),b(r1);slope=(b1-b0)/(r1-r0)
 rows.append([k,re['R_A'],ts['R_A'],s,(re['R_A']-ts['R_A'])/s,.5*math.erfc((re['R_A']-ts['R_A'])/s/math.sqrt(2)),r0,b0,r1,b1,slope,2*kBT/s])
with open('results/finite_window_summary.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow('case,R_re_A,R_ts_A,sigma_harmonic_A,compression_sigmas,gaussian_pop_at_or_below_Rts,R1_A,V1_kcal,R2_A,V2_kcal,local_slope_kcal_per_A,linear_extrapolation_threshold_for_2sigma_tail'.split(','));w.writerows(rows)
