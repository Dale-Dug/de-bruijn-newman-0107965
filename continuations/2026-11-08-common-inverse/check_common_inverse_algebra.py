"""Exact finite check of the aggregate two-direction identity, including holes.
The asymptotic density/harmonic claims are proved in common_inverse.md, not here.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json

S = 40
norms = {'ell':4,'7a':7,'7b':7,'13a':13,'13b':13,'19a':19,'19b':19,'5i':25,'31a':31,'31b':31,'37a':37,'37b':37,'97a':97,'103a':103,'109a':109,'127a':127}
ell='ell'
primes=['97a','103a','109a','127a']
P=[frozenset([p]) for p in primes]
small=[p for p,q in norms.items() if q<=S]
def norm(a):
    v=1
    for p in a:v*=norms[p]
    return v
def lam(a):
    v=F(1)
    for p in a:v/=norms[p]+1
    return v
base={}
for k in range(len(small)+1):
    for a in combinations(small,k):
        a=frozenset(a)
        if norm(a)<=S:base[a]=F((-1)**k)
vectors=[base,{p:F(1) for p in P},{p|{ell}:F(1) for p in P}]
rows=[(frozenset(),F(1)),(frozenset([ell]),F(2)),(frozenset(['97a']),F(3)),(frozenset([ell,'103a']),F(4)),(frozenset(['97a','109a']),F(5)),(frozenset(['7a','127a']),F(6))]
W=sum(w for h,w in rows)
def aggregate(i,j):
    return sum((w*ca*cb*lam(a)*lam(b) for h,w in rows for a,ca in vectors[i].items() for b,cb in vectors[j].items() if not (a&b or a&h or b&h)),F(0))/W
M=[[aggregate(i,j) for j in range(3)] for i in range(3)]
rho=F(1,norms[ell]+1)
L=sum((lam(p) for p in P),F(0))
def Mh(h):return sum((ca*lam(a) for a,ca in base.items() if not a&h),F(0))
def Lh(h):return sum((lam(p) for p in P if not p&h),F(0))
def Kh(h):return Lh(h)**2-sum((lam(p)**2 for p in P if not p&h),F(0))
Q=M[0][0]
A=sum((w*Lh(h)*Mh(h) for h,w in rows),F(0))/W
B=rho*sum((w*Lh(h)*Mh(h|{ell}) for h,w in rows if ell not in h),F(0))/W
K=sum((w*Kh(h) for h,w in rows),F(0))/W
J=rho*sum((w*Kh(h) for h,w in rows if ell not in h),F(0))/W
assert M==[[Q,A,B],[A,K,J],[B,J,F(0)]]
assert J>0
R=F(0) if Q==0 else F(1)
if Q:
    while R*R<abs(Q):R*=2
    while R*R/4>=abs(Q):R/=2
E=abs(A)/L+abs(B)/L+R
c=2*L*E/J
d=-(Q+2*c*A+c*c*K)/(2*(B+c*J))
assert B+c*J>=L*E>0
assert Q+2*c*A+2*d*B+c*c*K+2*c*d*J==0
m=base|{p:c for p in P}|{p|{ell}:d for p in P}
def row_T(h):
    return sum((ca*cb*lam(a)*lam(b) for a,ca in m.items() for b,cb in m.items() if not (a&b or a&h or b&h)),F(0))
assert sum((w*row_T(h) for h,w in rows),F(0))==0
# Check exact perturbation rows, including a hole that meets the forced factor.
row_checks=0
for forced in [frozenset(),frozenset([ell]),*P,*[p|{ell} for p in P],frozenset(['7a'])]:
    for hole in [frozenset(),frozenset([ell]),frozenset(['97a']),frozenset([ell,'97a'])]:
        actual=F(0)
        for a,coef in m.items():
            if forced<=a:
                n=a-forced
                if not n&(forced|hole):actual+=(coef-base.get(a,F(0)))*lam(n)
        LQ=Lh(hole)
        if not forced:expected=c*LQ+d*rho*LQ*(ell not in hole)
        elif forced==frozenset([ell]):expected=d*LQ
        elif forced in P:expected=c+d*rho*(ell not in hole)
        elif forced in [p|{ell} for p in P]:expected=d
        else:expected=F(0)
        assert actual==expected
        row_checks+=1
# Profile-independent averaged form theta2(p)=Np/(Np+2).
def lam2(a):
    v=F(1)
    for p in a:v/=norms[p]+2
    return v
def T2(vec):
    return sum((ca*cb*lam2(a)*lam2(b) for a,ca in vec.items() for b,cb in vec.items() if not a&b),F(0))
A2=sum((ca*lam2(a) for a,ca in base.items()),F(0))
B2=sum((ca*lam2(a) for a,ca in base.items() if ell not in a),F(0))
Q2=T2(base)
L2=sum((lam2(p) for p in P),F(0))
K2=L2*L2-sum((lam2(p)**2 for p in P),F(0))
rho2=F(1,norms[ell]+2)
M2=[[sum((ca*cb*lam2(a)*lam2(b) for a,ca in vectors[i].items() for b,cb in vectors[j].items() if not a&b),F(0)) for j in range(3)] for i in range(3)]
assert M2==[[Q2,L2*A2,rho2*L2*B2],[L2*A2,K2,rho2*K2],[rho2*L2*B2,rho2*K2,F(0)]]
R2=F(0) if Q2==0 else F(1)
if Q2:
    while R2*R2<abs(Q2):R2*=2
    while R2*R2/4>=abs(Q2):R2/=2
E2=abs(A2)+abs(B2)+R2
c2=2*L2*E2/K2
d2=-(Q2+2*c2*L2*A2+c2*c2*K2)/(2*rho2*(L2*B2+c2*K2))
assert L2*B2+c2*K2>=L2*E2>0
m2=base|{p:c2 for p in P}|{p|{ell}:d2 for p in P}
assert T2(m2)==0
assert rho*F(norms[ell]+1,norms[ell]+2)==rho2
for q in norms.values():
    assert F(q,q+1)*F(q+1,q+2)==F(q,q+2)
assert F(5,6)-F(31,32)/6==F(43,64)
assert F(7,8)/2-F(1,3)==F(5,48)
assert F(7,8)/2-F(2,3)==-F(11,48)
assert F(5,6)+F(31,32)*(F(7,8)/2-F(2,3))==F(313,512)
# All actual good Eisenstein ideals, including repeated prime factors.
limit=1599
sieve=[True]*(limit+1)
sieve[0]=sieve[1]=False
for pp in range(2,int(limit**0.5)+1):
    if sieve[pp]:
        for jj in range(pp*pp,limit+1,pp):sieve[jj]=False
prime_norms={}
for pp in range(2,limit+1):
    if not sieve[pp] or pp==3:continue
    if pp%3==1:
        prime_norms[str(pp)+'a']=pp
        prime_norms[str(pp)+'b']=pp
    elif pp*pp<=limit:
        prime_norms['ell' if pp==2 else str(pp)+'i']=pp*pp
prime_list=sorted(prime_norms.items(),key=lambda x:(x[1],x[0]))
all_ideals=[]
def enum_ideals(start,current_norm,powers):
    all_ideals.append((tuple(sorted(powers.items())),current_norm))
    for ii in range(start,len(prime_list)):
        label,norm_p=prime_list[ii]
        if current_norm*norm_p>limit:break
        new=powers.copy();new[label]=new.get(label,0)+1
        enum_ideals(ii,current_norm*norm_p,new)
enum_ideals(0,1,{})
assert len(set(fac for fac,_ in all_ideals))==len(all_ideals)
actual_small={frozenset(label for label,e in fac):F((-1)**len(fac)) for fac,nn in all_ideals if nn<=S and all(e==1 for label,e in fac)}
assert actual_small==base
annular=[(dict(fac),nn) for fac,nn in all_ideals if 800<=nn<=limit]
def inverse_check(vec):
    beta={}
    for a,ca in vec.items():
        for b,cb in vec.items():
            if norm(a)*norm(b)>limit:continue
            powers=tuple(sorted((pp,(pp in a)+(pp in b)) for pp in a|b))
            beta[powers]=beta.get(powers,F(0))+ca*cb
    beta={fac:coef for fac,coef in beta.items() if coef}
    for fac,nn in annular:
        actual_mu=0 if any(e>1 for e in fac.values()) else (-1)**len(fac)
        reconstructed=-sum((coef for divisor,coef in beta.items() if all(e<=fac.get(pp,0) for pp,e in divisor)),F(0))
        assert reconstructed==actual_mu,(fac,nn,reconstructed,actual_mu)
    return len(annular)
assert inverse_check(m)==inverse_check(m2)==len(annular)
core=[(fac,nn) for fac,nn in annular if nn<=1200]
annulus_receipt={
    'actual_good_prime_ideals_enumerated':len(prime_list),
    'all_good_ideals_through_1599':len(all_ideals),
    'annulus_800_1200_ideals':len(core),
    'annulus_800_1200_nonsquarefree':sum(any(e>1 for e in fac.values()) for fac,nn in core),
    'annulus_800_1599_ideals':len(annular),
    'annulus_800_1599_nonsquarefree':sum(any(e>1 for e in fac.values()) for fac,nn in annular),
    'c_family_active_ideals':sum(any(fac.get(pp,0)>0 for pp in primes) for fac,nn in annular),
    'd_family_active_ideals':sum(fac.get(ell,0)>0 and any(fac.get(pp,0)>0 for pp in primes) for fac,nn in annular),
    'both_inverse_variants_checked':True,
    'all_ideal_identity_exact':True,
    'base_cutoff_squared':S*S,
    'maximum_inverse_support_norm':max(map(norm,m)),
    'd_family_nonsquarefree_example_norm':4*4*97}
out={'status':'PASS_EXACT_AGGREGATE_IDENTITY_AND_CANCELLATION','base_ideals':len(base),'reservoir_primes':len(P),'weighted_rows':len(rows),'coefficient_matrix_checks':9,'shifted_row_checks':row_checks,'cross_coefficient_positive':True,'denominator_positive':True,'aggregate_pole_exactly_zero':True,'profile_independent_main_form_exactly_zero':True,'profile_independent_matrix_checks':9,'profile_independent_d_squared_coefficient_exactly_zero':True,'theta2_local_density_identity_checked':True,'profile_independent_coefficients_rational':True,'profile_independent_pole_exponent':'313/512','elementary_pole_exponent':'43/64','contour_row_error_exponent':'5/48','contour_pole_height_exponent':'-11/48','pole_exponent_check_scope':'Exact rational arithmetic only; the analytic contour estimate is conditional on the retained harmonic seed and proved in common_inverse.md and scale_route.md.','all_ideal_annular_reconstruction':annulus_receipt,'scope':'Finite algebra test only; asymptotic boundedness and density are proved in the note. Coefficients at this deliberately small test scale are not claimed bounded by one.','Q':str(Q),'A':str(A),'B':str(B),'K':str(K),'J':str(J),'c':str(c),'d':str(d)}
Path(__file__).with_name('common_inverse_algebra_receipt.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ['Q','A','B','K','J','c','d']},indent=2))
