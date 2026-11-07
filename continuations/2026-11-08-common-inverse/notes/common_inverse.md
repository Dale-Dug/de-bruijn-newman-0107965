# A common near-square-root inverse cancelling the aggregate physical pole

## Result and scope

**Main result, conditional on the retained harmonic seed:** there is a rational common inverse, independent of the physical row, row scale and row profile, with `O(sqrt(Z))` support and full physical pole **`P_m << Z^(313/512+epsilon)`**. Its coefficients are bounded by one for sufficiently large scales and retain the shifted harmonic-row interface. Section 8 proves this by cancelling the exact averaged main form with `theta2(p)=Np/(Np+2)`; section 8.5 supplies the contour shift and reciprocal-growth proof from the same retained seed. The elementary **`43/64`** estimate remains a separately proved fallback.

A separate construction in sections 1–7 cancels the complete aggregate physical pole **exactly**, using one vector common to every row. It has the same short support and bounded coefficients, but its coefficients depend on the aggregate row weights. The profile-independent variant and the exactly zero aggregate variant are stated separately throughout.

The key change in the exact construction is to cancel the weighted sum of the row poles, which is all the direct scalar requires. A fixed small prime `ell` may divide some rows. The remaining rows have a fixed positive weighted density, enough to make the aggregate cross coefficient positive. The large-prime reservoir loses at most a bounded number of primes in any row, and in the present geometry loses at most one.

These results remove the particular common-vector eligibility obstruction. They do not improve the proved exponent for the complete signed continuous scalar, establish its missing `11/400` saving, or give a new conclusion about `Lambda`. The exact change of representation explains where a cancelled pole goes in the continuous part.

### Retained inputs

Use the good ideal monoid of `K=Q(sqrt(-3))`, excluding the ramified prime above three. Write `Na` for ideal norm and

\[
\vartheta(a)=\prod_{p\mid a}\frac{Np}{Np+1},\qquad
M_Q(Y)=\sum_{Nn\le Y,(n,Q)=1}\frac{\mu_K(n)\vartheta(n)}{Nn}.
\]

Assume, for a fixed `0<eta<1/2`, the retained uniform harmonic seed

\[
|M_Q(Y)|\ll_\epsilon (NQ)^\epsilon Y^{-\eta+\epsilon},
\qquad Y\ge1.
\tag{HM}
\]

In the present corpus `eta=1/8`. Holes and all lengths below are polynomially bounded in `Z`. The separate continuous-source consequence uses `eta<1/4` and the retained natural-hole source mean, deletion and cube identities.

The fixed physical row profile `Phi` is smooth, nonnegative, compactly supported in `[b0,b1]` with `0<b0<b1`, and not identically zero. Keep

\[
H=Z^{31/32},\qquad
w_h=\frac{\vartheta(h)\Phi(Nh/H)}{(Nh)^{1/3}}
\quad(h\text{ good and squarefree}).
\]

The exact direct scalar completion is

\[
L=-P_m-C_m,\qquad
P_m=\frac{C_1\widehat V(5/6)Z^{5/6}}{D_H}
       \sum_h w_h T_h[m],
\tag{1}
\]

where

\[
T_h[m]=\sum_{(a,b)=1,(ab,h)=1}
\frac{m(a)m(b)\vartheta(ab)}{Na\,Nb}.
\tag{2}
\]

These are the original identities, profiles, character zeros and holes. Sources: `audit_work/dropbox_text/Attack_27_32_20261103.tex`, equations `eq:HM`, `eq:inverse`, `eq:physical`, `eq:PC`, `eq:Pscalar`, `eq:Tscalar`, `eq:Cscalar`, `eq:signedGram`, and sections 4–6.

## 1. Weighted rows avoiding one fixed prime have positive density

Fix one good prime ideal `ell`; take the prime ideal `(2)`, of norm `q=4`, for definiteness. Put

\[
\rho=\frac{\vartheta(\ell)}{N\ell}=\frac1{q+1}=\frac15,
\quad
W=\sum_h w_h,\quad
W_\ell=\sum_{\ell\nmid h}w_h.
\]

Then

\[
W=\kappa I_\Phi H^{2/3}+O_\epsilon(H^{1/6+\epsilon}),
\quad
W_\ell=\frac{q+1}{q+2}\kappa I_\Phi H^{2/3}
       +O_\epsilon(H^{1/6+\epsilon}),
\tag{3}
\]

where `kappa>0` and

\[
I_\Phi=\int_0^\infty\Phi(t)t^{-1/3}\,dt>0.
\]

In particular `W_ell/W -> 5/6`; both `W` and `W_ell` are positive for every sufficiently large real `Z`.

### Proof of the density, including the weight

Let `g(h)=mu_K(h)^2 theta(h)` on good ideals and zero otherwise. Its Dirichlet series is

\[
F(s)=\prod_{p\text{ good}}(1+\vartheta(p)(Np)^{-s})
=\zeta_K(s)\mathcal A(s),
\]

with

\[
\mathcal A(s)=(1-3^{-s})
\prod_{p\text{ good}}(1-(Np)^{-s})(1+\vartheta(p)(Np)^{-s}).
\]

The infinite local factor is

\[
1+(\vartheta(p)-1)(Np)^{-s}-\vartheta(p)(Np)^{-2s}.
\]

Since `theta(p)-1=-1/(Np+1)`, the Dirichlet series of `A` is absolutely convergent for `Re s>1/2`. Its value at one is positive. Elementary lattice counting in the Eisenstein integers gives the count of all nonzero ideals

\[
\#\{a:Na\le X\}=r_KX+O_K(X^{1/2}),
\quad r_K=\frac{\pi}{3\sqrt3}.
\]

Indeed every ideal is principal, there are six units, and the Eisenstein lattice has covolume `sqrt(3)/2`; the boundary error is `O(sqrt(X))`. Convolution with the absolutely convergent coefficients of `A` gives

\[
\sum_{Nh\le X}g(h)=\kappa X+O_\epsilon(X^{1/2+\epsilon}),
\quad \kappa=r_K\mathcal A(1)>0.
\]

Deleting `ell` divides `F(s)` by `1+theta(ell)q^(-s)`, a factor whose reciprocal has an absolutely convergent geometric Dirichlet series in this region. Thus its leading constant is divided by

\[
1+\frac{\vartheta(\ell)}q=1+\frac1{q+1}.
\]

Partial summation against `x^(-1/3)Phi(x/H)` proves (3). The residue ratio is `(q+1)/(q+2)`, not a density computed without the `theta(h)` weight. No uniformity in a growing `ell` is needed.

## 2. One common reservoir survives all row holes

Let the column annulus be `a0 Z <= Nq <= a1 Z`. Choose fixed `C0>0` with `C0^2>a1` and set

\[
S=C_0\sqrt Z,\qquad m_0=\mu_K\mathbf1_{Nn\le S}.
\]

Choose fixed `k>1` and let `P` contain all good prime ideals with

\[
kS<Np\le2kS.
\]

For large `Z`, none is `ell`. Define

\[
\lambda_p=\frac{\vartheta(p)}{Np}=\frac1{Np+1},\qquad
\mathcal L=\sum_{p\in P}\lambda_p,
\]

and, for each row,

\[
\mathcal L_h=\sum_{p\in P,p\nmid h}\lambda_p,
\qquad
\mathcal K_h=\mathcal L_h^2-
             \sum_{p\in P,p\nmid h}\lambda_p^2.
\tag{4}
\]

The fixed-field prime ideal theorem supplies

\[
\mathcal L\asymp1/\log S,
\qquad \sum_{p\in P}\lambda_p^2\ll1/(S\log S).
\]

If `Nh<=Z^C`, the number of distinct reservoir primes dividing `h` is at most `log(Nh)/log(kS)=O_C(1)`. Consequently, uniformly in those rows,

\[
\mathcal L_h=\mathcal L+O_C(S^{-1}),\qquad
\mathcal K_h=\mathcal L^2+O_C(\mathcal L/S+1/(S\log S)),
\]

so

\[
\mathcal L_h\asymp\mathcal L,
\qquad \mathcal K_h=(1+o(1))\mathcal L^2>0.
\tag{5}
\]

In the actual row range `Nh<=b1 Z^(31/32)`, the product of two distinct reservoir primes exceeds `k^2 C0^2 Z`, so at most one can divide a row once `Z` is large. This is a uniform counting fact; no probabilistic independence of `p` and `h` is assumed.

## 3. Exact common two-direction aggregate formula

Add coefficient `c` at every `p in P` and coefficient `d` at every `ell p`:

\[
m_{c,d}=m_0+c\mathbf1_P+d\mathbf1_{\ell P}.
\tag{6}
\]

These families are disjoint from each other and the base support. Put

\[
A_h=M_h(S),\qquad B_h=M_{h\ell}(S),\qquad Q_h=T_h[m_0].
\]

Exact expansion of (2), with no restriction excluding rows divisible by `ell`, gives

\[
T_h[m_{c,d}]=Q_h+2c\mathcal L_hA_h+c^2\mathcal K_h
 +2d\rho\mathbf1_{\ell\nmid h}\mathcal L_hB_h
 +2cd\rho\mathbf1_{\ell\nmid h}\mathcal K_h.
\tag{7}
\]

To check every term: a reservoir prime has norm above `S`, hence cannot divide a base index. An `ell p` term requires the base index and the row to avoid `ell`, explaining `B_h` and its indicator. A mixed reservoir pair `p,ell p'` is coprime exactly when `p!=p'`. Two `ell p` terms are never coprime, so the `d^2` coefficient is exactly zero. `K_h` counts ordered distinct reservoir pairs.

Use the probability-weighted average `<f>=W^(-1)sum_h w_h f_h` and define

\[
Q=\langle Q_h\rangle,\quad
A=\langle\mathcal L_hA_h\rangle,\quad
B=\rho\langle\mathbf1_{\ell\nmid h}\mathcal L_hB_h\rangle,
\]
\[
K=\langle\mathcal K_h\rangle,\quad
J=\rho\langle\mathbf1_{\ell\nmid h}\mathcal K_h\rangle.
\]

The exact aggregate is therefore

\[
\boxed{\langle T_h[m_{c,d}]\rangle
       =Q+2cA+2dB+c^2K+2cdJ.}
\tag{8}
\]

By (3)–(5),

\[
K=(1+o(1))\mathcal L^2,\qquad
J=\left(\rho\frac{q+1}{q+2}+o(1)\right)\mathcal L^2.
\tag{9}
\]

For `q=4`, the leading factor in `J` is exactly `1/6`. Thus the cross coefficient is uniformly positive: `J >= c1 L^2` for a fixed `c1>0` and all sufficiently large `Z`. The positive weights prevent cancellation in this coefficient.

### The three base terms are small

The harmonic seed gives, uniformly in the rows,

\[
|A_h|+|B_h|\ll_\epsilon Z^\epsilon S^{-\eta}.
\]

The original signed Gram identity gives

\[
Q_h=\sum_{\delta\text{ squarefree},(\delta,h)=1}
 \frac{\mu_K(\delta)\vartheta(\delta)^2}{(N\delta)^2}
 \left[\mu_K(\delta)M_{\delta h}(S/N\delta)\right]^2,
\]

where terms with `Ndelta>S` vanish. Taking absolute values after this identity,

\[
|Q_h|\ll_\epsilon Z^\epsilon S^{-2\eta}
 \sum_\delta(N\delta)^{-2+2\eta}
\ll_\epsilon Z^\epsilon S^{-2\eta}.
\tag{10}
\]

The last series converges because `eta<1/2`. Hence

\[
|A|+|B|\ll_\epsilon Z^\epsilon\mathcal L S^{-\eta},
\qquad |Q|\ll_\epsilon Z^\epsilon S^{-2\eta}.
\tag{11}
\]

All hole norms here are polynomially bounded; the small losses in (HM) can be allocated to the displayed epsilon.

## 4. Explicit coefficients and the theorem

Set

\[
E=|A|/\mathcal L+|B|/\mathcal L+\sqrt{|Q|}.
\]

If `E=0`, take `c=d=0`. Otherwise set

\[
\boxed{c=\frac{2\mathcal L E}{J},\qquad
 d=-\frac{Q+2cA+c^2K}{2(B+cJ)}.}
\tag{12}
\]

There is no zero denominator:

\[
B+cJ=B+2\mathcal L E
\ge-|B|+2\mathcal L E\ge\mathcal L E>0.
\tag{13}
\]

Substituting (12) in (8) gives exact zero. Bounds (9)–(11) imply

\[
E\ll_\epsilon Z^\epsilon S^{-\eta},\qquad
|c|\ll E/\mathcal L.
\]

Also `|Q|<=E^2`, `|A|<=L E`, `K<<L^2`, so the numerator of `d` is `O(E^2)` and (13) gives

\[
\boxed{|c|+|d|\ll_\epsilon Z^\epsilon S^{-\eta}\log S=o(1).}
\tag{14}
\]

The last conclusion follows by fixing a sufficiently small epsilon. No logarithmic cost from a growing `ell` remains. The coefficients are real functions of finite exact sums with the fixed physical weights. They need not be rational for an arbitrary smooth `Phi`, and no rationality is claimed. One may replace the square root by the least power of two not smaller than it, an exact dyadic upper bound within a factor two, without changing the argument.

### Theorem: common aggregate pole cancellation

For every sufficiently large real `Z`, there is a single real, squarefree-supported coefficient vector `m_Z`, independent of the individual physical row `h`, such that:

1. `m_Z(n)=mu_K(n)` whenever `Nn<=C0 sqrt(Z)`.
2. `|m_Z(n)|<=1` for all `n`.
3. `N(supp m_Z)<=2kq C0 sqrt(Z)=O(sqrt(Z))`.
4. The original all-ideal inverse identity is exact on the entire column annulus, including nonsquarefree columns.
5. `sum_h w_h T_h[m_Z]=0`, hence the exact direct physical scalar satisfies `P_(m_Z)=0` and `L=-C_(m_Z)`.

**Proof of the remaining inverse assertion.** On every ideal,

\[
\mu_K=2m-m*m*1+(\mu_K-m)*(\mu_K-m)*1.
\]

Both factors in the last convolution vanish up to norm `S`; its support therefore begins above `S^2>a1 Z`. For large `Z`, the whole support of `m_Z` is below `a0 Z`, so `2m_Z` vanishes on the column annulus. Thus `mu_K=-m_Z*m_Z*1` there. All original Gauss factors, holes and literal character zeros remain untouched. The exact aggregate zero then cancels (1). This proves the theorem.

The construction requires only an aggregate zero. Individual `T_h[m_Z]` generally remain nonzero, although the same estimates imply `|T_h[m_Z]|<<Z^epsilon S^(-2eta)` uniformly.

## 5. The common inverse retains the required shifted harmonic rows

For a forced ideal `r` and any polynomially bounded hole `Q`, define the literal row

\[
W^\vartheta_{r;Q}[m]
=\sum_{(n,rQ)=1}\frac{m(rn)\vartheta(n)}{Nn}.
\]

For the base inverse it is zero if `r` is nonsquarefree or `Nr>S`, and otherwise equals

\[
\mu_K(r)M_{rQ}(S/Nr).
\]

It therefore obeys `|W_base|<<Z^epsilon S^(-eta)(Nr)^eta`.

For the perturbation, write `L_Q=sum_(p in P,p not dividing Q)lambda_p`. The following table is exact, including holes meeting the forced factor:

| Forced ideal `r` | `W^theta_(r;Q)[m-m0]` |
|---|---|
| `1` | `c L_Q + d rho 1_(ell not dividing Q) L_Q` |
| `ell` | `d L_Q` |
| `p in P` | `c + d rho 1_(ell not dividing Q)` |
| `ell p`, `p in P` | `d` |
| Every other `r` | `0` |

The first two rows are `O((|c|+|d|)L)=O(Z^epsilon S^(-eta))`. In the last two nonzero rows, `Nr` is comparable to `S` and the coefficient is `O(Z^epsilon S^(-eta)log S)`, which is certainly bounded by `Z^epsilon S^(-eta)(Nr)^eta` after allocating losses. Consequently

\[
\boxed{|W^\vartheta_{r;Q}[m_Z]|
\ll_\epsilon Z^\epsilon S^{-\eta}(Nr)^\eta.}
\tag{15}
\]

This is uniform for arbitrary extra polynomial holes, including overlapping `r,Q`. It is a direct classification and does not assume multiplicativity of the new coefficients.

For `w_s(p)=(1-(Np)^(2-3s))^(-1)`, fixed `Re s=sigma>1`, the retained weighted harmonic transfer gives the corresponding base bound uniformly in `Im s`. The same table holds with `rho` and `L_Q` replaced by `w_s(ell)/q` and `sum w_s(p)/Np`; their moduli are bounded by a constant and `O(L)`. Therefore

\[
|W^w_{r;Q}[m_Z]|\ll_{\epsilon,\sigma}
 Z^\epsilon S^{-\eta}(Nr)^\eta
\tag{16}
\]

uniformly in the spectral height.

### Consequence for the retained continuous-source argument

The generic shifted bilinear identity in the source applies to arbitrary squarefree-supported `m`. With `F=rad(f1 f2)`, its common-prime expansion is

\[
\sum_{(\delta,QF)=1}
\frac{\mu_K(\delta)w_s(\delta)^2}{(N\delta)^{3s}}
W^w_{f_1\delta;QF}[m]
W^w_{f_2\delta;QF}[m].
\tag{17}
\]

To see why multiplicativity of `m` is unnecessary, for squarefree residual factors expand

\[
w_s(\operatorname{rad}(n_1n_2))
=w_s(n_1)w_s(n_2)
\sum_{\delta\mid(n_1,n_2)}\mu_K(\delta)(N\delta)^{2-3s}.
\]

Factoring `delta` from both residual indices supplies its norm denominator squared and gives (17). Bound (16) then makes (17)

\[
\ll Z^\epsilon S^{-2\eta}(Nf_1Nf_2)^\eta,
\]

since the remaining delta series has exponent `3sigma-2eta>1`.

Under the same retained natural-hole source mean and DDDS deletion identities, the deletion-first proof now applies with this common vector. Forced-prime assignments and literal numerator holes are unchanged. The new deletion sum is still bounded by

\[
\sum_e(Ne)^{-\sigma-1/4+\eta+\epsilon}<\infty
\qquad(\eta<1/4,\ \sigma>1).
\]

Thus, for the literal source `G_(u,v;b)` of equation `eq:Gsource`, replacing `beta_U=m_U*m_U` by `beta_m=m_Z*m_Z`, its continuous-source bound is

\[
\sum_{u,v}|\mathfrak G^{(m_Z)}_{u,v;b}(\sigma+i\tau)|^2
\ll Z^\epsilon(1+|\tau|)^4
S^{-4\eta}V^{2\eta}
\mathcal B(X\sqrt{V/A},A).
\tag{18}
\]

All original coprimalities, source holes, natural valuations and common profiles remain part of this statement. This consequence is conditional on the retained analytic source mean, not a new proof of that mean. It is justified by the demonstrated generic shifted-row criterion, not merely by the fact that the coefficients are bounded.

At `eta=1/8`, the mean gain is `S^(-1/2)`, and `beta_m` has support `O(S^2)=O(Z)`. The source's shared-profile finite-alias calculation therefore retains its **continuous component** estimate with `S^(-1/2)` in place of `U^(-1/2)`. It would be incorrect to declare complete rational-cell components paid from this fact: their separate poles have not been cancelled by the aggregate direct-scalar construction.

## 6. What this improvement does and does not buy

The earlier rowwise cancellation was stronger than the direct scalar needed, and its row dependence prevented importing a common-vector source mean. The construction above cancels exactly the required aggregate with one vector, keeps `O(sqrt(Z))` support, and proves the shifted harmonic-row bounds rather than assuming them. This is an actual removal of that representation obstacle.

For the unchanged physical scalar, however,

\[
C_{m_Z}=-L.
\]

If `m0` denotes the base short inverse, representation invariance gives the exact bookkeeping identity

\[
C_{m_Z}-C_{m_0}=P_{m_0}-P_{m_Z}=P_{m_0}.
\tag{19}
\]

Cancelling the pole transfers its full contribution to the continuous scalar; small coefficient corrections do not by themselves imply a small continuous correction. This identity rules out interpreting the exact cancellation as a new power saving.

The retained `H_K(7/8)` physical observation still yields only

\[
|C_{m_Z}|=|L|\ll_\epsilon Z^{33/32+\epsilon}.
\]

The sufficient retuned one-sided target is still

\[
\Re C_{m_Z}\ge-C_\epsilon Z^{803/800+\epsilon},
\]

with missing exponent `33/32-803/800=11/400`. No saving of that size has been proved here.

The shorter support removes ratios above exponent one but weakens the continuous norm factor compared with the hard inverse at `U=Z^(5/8)`. Even after hypothetically deleting all finite aliases, the retained upper estimate on the extreme block `A=V=Z`, `D=B`, has exponent

\[
2(33/64)-1/4+1/4+1/2=49/32,
\]

whereas the original squared-cell target is `17/16=34/32`. This is a limitation of that collection of upper estimates, not a lower bound or an impossibility theorem. The aggregate pole cancellation does not repair it.

Commonality is a necessary eligibility condition for the cited means, not a blanket licence for every theorem in the corpus. Any consumer requiring exact hard-Mobius coefficients, separate cell-pole cancellation, additional normalisations or smooth scale dependence still needs its own interface proof. The construction is pointwise for every large real scale and may jump at cutoff changes; no smooth dependence on `Z` is asserted.

## 7. Mechanical algebra check

`check_common_inverse_algebra.py` independently enumerates a finite squarefree ideal model with 15 base ideals, four valid Eisenstein reservoir prime ideals and six positively weighted row-hole patterns, including rows divisible by `ell` and by reservoir primes. Exact rational arithmetic verifies all nine aggregate matrix entries, strict denominator positivity, exact aggregate cancellation after substitution, and 44 shifted-row identities including overlapping holes.

The same checker also verifies all nine entries of the `theta2` form, its zero `d^2` coefficient and exact cancellation by an independent double sum. It enumerates all 248 good Eisenstein prime ideals of norm at most 1599 and all 644 good ideals up to that norm, including nonsquarefree ideals. Both inverse variants satisfy `mu_K=-m*m*1` on all 156 ideals of norms 800 through 1200 (19 nonsquarefree), and all 319 ideals of norms 800 through 1599 (43 nonsquarefree). The larger interval activates both correction families, including the nonsquarefree ideal `ell^2 * 97a` of norm 1552; the maximum inverse support norm is 508 and `S^2=1600`.

The checker also verifies the exact rational contour row exponent `5/48`, pole height exponent `-11/48`, and final `313/512`, while retaining the `43/64` arithmetic check. These are arithmetic checks, not replacements for the analytic contour proof.

The output is `common_inverse_algebra_receipt.json`. This is a check of the finite algebra, not a numerical proof of the asymptotic density or coefficient estimates, whose proofs are above. Small test-scale coefficients are not asserted to be bounded by one.

## 8. Stronger eligibility variant: cancel the averaged main form with a profile-independent inverse

The exact aggregate construction above depends on the finite row weights and hence on `H,Phi`. There is a second construction whose coefficients depend only on `S`, the fixed field, and the fixed prime/reservoir convention. It cancels the row-average main term exactly and leaves a fully bounded pole far below the scalar target:

\[
\boxed{P_m\ll_\epsilon Z^{313/512+\epsilon}.}
\tag{20}
\]

The leading exponent uses the same retained harmonic seed, through the fully justified contour shift in section 8.5. Section 8.4 first proves the elementary fallback `43/64`. Neither bound estimates the complete continuous scalar at a stronger exponent.

The coefficients in this construction can be rational. This gives stronger compatibility with consumers that require a common coefficient vector independent of the particular row profile. Exact cancellation of the full physical pole and independence of its row weights are different conclusions; this variant proves the latter with a sufficiently small residual, rather than silently claiming both at once.

### 8.1 Uniform weighted density with arbitrary holes

For any good ideal `Q`, define

\[
W_Q(H)=\sum_{h\text{ squarefree},(h,Q)=1}
 \frac{\vartheta_1(h)\Phi(Nh/H)}{(Nh)^{1/3}},
\qquad \vartheta_1(p)=\frac{Np}{Np+1}.
\]

For every fixed `epsilon>0`, uniformly in `Q` and `H>=2`,

\[
\boxed{W_Q(H)=\kappa I_\Phi H^{2/3}\varrho(Q)
 +O_{\epsilon,\Phi}(H^{1/6+\epsilon}(NQ)^\epsilon),}
\tag{21}
\]

where

\[
\varrho(Q)=\prod_{p\mid Q}\frac{Np+1}{Np+2}.
\]

Prime powers in `Q` have no further effect. This is an absolute uniform error, not a claim that the relative error is uniformly small for every growing hole.

**Proof of uniformity.** The Dirichlet series for the squarefree weighted count with hole `Q` is

\[
F_Q(s)=\zeta_K(s)\mathcal A_Q(s),\qquad
\mathcal A_Q(s)=\mathcal A(s)
 \prod_{p\mid Q}(1+\vartheta_1(p)(Np)^{-s})^{-1}.
\]

For each fixed `sigma0>1/2`, the absolute coefficient norm of `A` at `sigma0` is finite. The inverse local factors have absolute norm

\[
\prod_{p\mid Q}(1-\vartheta_1(p)(Np)^{-\sigma_0})^{-1}
\ll_{\sigma_0,\delta}(NQ)^\delta
\tag{22}
\]

for every `delta>0`. For proof, choose a fixed large-prime threshold after which the logarithm of each local factor is at most `delta log(Np)`; the finitely many smaller primes contribute a constant. Each prime is included once, so the result is bounded by `(N rad(Q))^delta <= (NQ)^delta`.

Let `a_Q(d)` be the coefficients of `A_Q`. Taking `sigma0=1/2+delta`, (22) gives

\[
\sum_d\frac{|a_Q(d)|}{(Nd)^{1/2+\delta}}
\ll_\delta(NQ)^\delta.
\]

Convolve with the ideal count `r_KX+O(sqrt(X))`. Both the truncated main-term tail and the accumulated boundary error are bounded by

\[
O_\delta((NQ)^\delta X^{1/2+\delta}).
\]

The main coefficient is `r_K A_Q(1)=kappa varrho(Q)`. Partial summation against the fixed compact row profile proves (21), after choosing the small losses. This establishes the requested hole uniformity without assuming a stronger zero-free region or uniform prime distribution in growing residue classes.

### 8.2 The exact new weight and its harmonic seed

For any common squarefree-supported `m`, interchange the finite `a,b` and `h` sums in (2). The exact row coprimality is `(h,ab)=1`, so (21) gives

\[
\sum_h w_hT_h^{\vartheta_1}[m]
=\kappa I_\Phi H^{2/3}T_1^{\vartheta_2}[m]+\mathcal R,
\tag{23}
\]

where

\[
\boxed{\vartheta_2(p)=\vartheta_1(p)\varrho(p)
=\frac{Np}{Np+2}.}
\tag{24}
\]

There is no extra density factor: the physical `theta1(ab)` is multiplied once by the exact row-exclusion density.

The original harmonic seed transfers to `theta2` with the same exponent. On good primes the quotient of the Mobius-weight Euler products is

\[
\frac{1-\vartheta_2(p)(Np)^{-s}}
     {1-\vartheta_1(p)(Np)^{-s}}
=1+\sum_{j\ge1}g(p^j)(Np)^{-js},
\]

\[
g(p^j)=\vartheta_1(p)^{j-1}
       (\vartheta_1(p)-\vartheta_2(p)),\qquad
\vartheta_1(p)-\vartheta_2(p)
=\frac{Np}{(Np+1)(Np+2)}.
\tag{25}
\]

For `eta<1`, `sum_d |g(d)|/(Nd)^(1-eta)` converges: its first-prime terms are `O((Np)^(-2+eta))`, and the higher powers form a convergent geometric series. Deleting a hole only removes factors and improves this absolute bound. Exact convolution therefore gives

\[
M_Q^{\vartheta_2}(Y)
=\sum_{Nd\le Y,(d,Q)=1}\frac{g(d)}{Nd}
 M_Q^{\vartheta_1}(Y/Nd)
\ll_\epsilon(NQ)^\epsilon Y^{-\eta+\epsilon}.
\tag{26}
\]

This is a consequence of the retained seed, not a new arithmetic hypothesis.

### 8.3 Rational cancellation of the main form

Keep the base `m0`, fixed `ell` of norm four, and reservoir from section 2. Replace every weight in the elementary row-free two-direction construction by `theta2`. Namely let

\[
A_2=M_1^{\vartheta_2}(S),\quad
B_2=M_\ell^{\vartheta_2}(S),\quad
Q_2=T_1^{\vartheta_2}[m_0],\quad
\rho_2=\frac{\vartheta_2(\ell)}{N\ell}=\frac16,
\]

\[
L_2=\sum_{p\in P}\frac1{Np+2},\qquad
K_2=L_2^2-\sum_{p\in P}\frac1{(Np+2)^2}.
\]

Then exactly

\[
T_1^{\vartheta_2}[m_{c,d}]
=Q_2+2cL_2A_2+2d\rho_2L_2B_2+c^2K_2+2cd\rho_2K_2.
\tag{27}
\]

All displayed finite arithmetic quantities are rational. Choose `R` as the least power of two not smaller than `sqrt(|Q2|)` when nonzero, and `R=0` otherwise. This fixes a deterministic rational choice from `Q2` alone, with `sqrt(|Q2|)<=R<2sqrt(|Q2|)`. Let `E2=|A2|+|B2|+R`. If `E2=0`, choose zero corrections. Otherwise choose

\[
\boxed{c=\frac{2L_2E_2}{K_2},\qquad
 d=-\frac{Q_2+2cL_2A_2+c^2K_2}
          {2\rho_2(L_2B_2+cK_2)}.}
\tag{28}
\]

The denominator is positive since `L2 B2+c K2=L2(B2+2E2)>=L2 E2>0`. The signed Gram identity, now with `theta2`, and (26) give `Q2<<Z^epsilon S^(-2eta)` and `|A2|+|B2|<<Z^epsilon S^(-eta)`. Consequently (28) has the same bound `|c|+|d|<<Z^epsilon S^(-eta)log S=o(1)`, and

\[
T_1^{\vartheta_2}[m_{c,d}]=0
\]

exactly. The common inverse has bounded squarefree coefficients, support `O(sqrt(Z))`, and the same exact all-ideal reconstruction. It depends on `S`, but not on `H`, `Phi`, any individual row, or any spectral height. The factor `rho2=1/6` agrees with `rho1*(5/6)`, as the fixed-prime row average predicts.

### 8.4 Bounding the full residual pole

Let `R0=2kqS` bound the support, and use `|m|<=1`. The error in (23) satisfies

\[
|\mathcal R|\ll_\delta H^{1/6+\delta}
 \sum_{Na,Nb\le R_0}
 \frac{|m(a)m(b)|\vartheta_1(ab)}{Na\,Nb}(Nab)^\delta
\ll_\delta H^{1/6+\delta}R_0^{2\delta}\log^2(2R_0).
\tag{29}
\]

The coprimality restriction only decreases this upper bound. The logarithmic sum follows from the elementary ideal count. Since the `theta2` main form is zero, (29) is the full aggregate pole coefficient. The retained row normalisation has `D_H asymp H^(1/3)`, so

\[
|P_m|\ll_\epsilon Z^{5/6+\epsilon}H^{-1/6}.
\tag{30}
\]

At the unchanged `H=Z^(31/32)`, the exponent is

\[
\frac56-\frac1{6}\frac{31}{32}
=\frac{43}{64},
\]

proving the elementary `43/64` fallback. All logarithms and polynomial-hole losses are absorbed by allocating the original small epsilon. No per-row pole cancellation, averaging cancellation in the error, or estimate for a signed source integral was assumed.

### 8.5 The same retained harmonic seed improves the pole to `313/512`

Write `kappa0=1-eta`, so `kappa0=7/8` for the retained seed. This symbol is distinct from the positive density constant `kappa` above. The sharper factorization is

\[
F_Q(s)=\frac{\zeta_K(s)}{\zeta_K(2s)}G_Q(s),
\]
\[
G_Q(s)=\frac1{1+3^{-s}}
\prod_{p\text{ good}}
\frac{1+\vartheta_1(p)(Np)^{-s}}{1+(Np)^{-s}}
\prod_{p\mid Q}\frac1{1+\vartheta_1(p)(Np)^{-s}}.
\tag{31}
\]

The ramified factor removes the omitted prime above three. For each fixed `sigma>0`, the non-hole local correction has absolute Dirichlet norm differing from one by

\[
\frac{(Np)^{-\sigma}}{(Np+1)(1-(Np)^{-\sigma})},
\]

which is summable over primes. The hole factors have absolute norm bounded by `(NQ)^epsilon`, by the same large-prime/small-prime split used in (22). Thus `G_Q` is analytic on `Re s>0` and bounded by `O_(sigma,epsilon)((NQ)^epsilon)` uniformly in the height on each fixed closed right half-plane.

The needed reciprocal growth follows from the retained harmonic seed itself. Transfer from `theta1` to the unweighted Mobius harmonic sum by the Euler quotient whose prime-power coefficients are `theta1(p)^(j-1)(theta1(p)-1)=O((Np)^(-1))`. Its absolute convolution norm converges at exponent `1-eta`; restoring the omitted ramified prime is a finite convolution. Hence

\[
M_\mu(X)=\sum_{Nn\le X}\frac{\mu_K(n)}{Nn}
\ll_\epsilon X^{\kappa_0-1+\epsilon}.
\]

Abel summation, initially to the right of one and then by analytic continuation, gives

\[
\frac1{\zeta_K(w)}
=(w-1)\int_1^\infty M_\mu(x)x^{-w}\,dx,
\qquad \Re w>\kappa_0.
\tag{32}
\]

For `Re w>=kappa0+delta` in the fixed vertical strips required here, take the harmonic loss below `delta`; the convergent integral gives

\[
\frac1{\zeta_K(w)}\ll_\delta1+|\Im w|.
\]

This supplies the polynomial reciprocal bound rather than adding it as an unproved hypothesis.

Now use the fixed smooth-profile Mellin integral

\[
W_Q(H)=\frac1{2\pi i}\int
 \widehat\Phi(s-1/3)H^{s-1/3}F_Q(s)\,ds.
\]

Shift to `Re s=kappa0/2+delta`. The only crossed pole is the numerator pole at one. The pole of `zeta_K(2s)` at `s=1/2` makes its reciprocal vanish; it does not obstruct the shift. The finite hole denominators have their zeros in the negative half-plane, and `1+(Np)^(-s)` has zeros only on the imaginary axis. Equations (31)–(32), polynomial growth of the Dedekind zeta function on fixed strips, and rapid smooth-profile Mellin decay bound the shifted vertical integral and remove the horizontal pieces. All hole payments are uniform as stated above.

The main residue is unchanged. The sharper weighted row estimate is

\[
W_Q(H)=\kappa I_\Phi H^{2/3}\varrho(Q)
+O_{\Phi,\epsilon}
\left(H^{\kappa_0/2-1/3+\epsilon}(NQ)^\epsilon\right).
\tag{33}
\]

At `kappa0=7/8`, the row-error exponent is `5/48`. Replacing the elementary row error in (29) by (33), with the same absolute double-sum bound and the same exactly cancelled `theta2` main form, gives the full physical pole

\[
\boxed{|P_m|\ll_\epsilon
Z^{5/6}H^{\kappa_0/2-2/3}(HZ)^\epsilon
=Z^{5/6}H^{-11/48}(HZ)^\epsilon.}
\tag{34}
\]

At the original `H=Z^(31/32)`,

\[
\frac56+\frac{31}{32}\left(\frac7{16}-\frac23\right)
=\frac56-\frac{31}{32}\frac{11}{48}
=\boxed{\frac{313}{512}}=0.611328125.
\tag{35}
\]

This strengthening uses the same retained harmonic input as the inverse construction. The elementary `43/64` argument in section 8.4 remains a separately proved fallback that does not use this contour shift. The independent analytic review and uniform-hole details are also recorded in `scale_route.md`, subsection “Stronger row-count shift from the same harmonic seed”.

### Theorem: profile-independent common inverse with a paid pole

Under the retained `(HM)` seed, fixed-field prime ideal count, and original scalar identities, the inverse (28) is rational, common to all physical rows, independent of the row profile and row scale, supported on `O(sqrt(Z))`, and bounded by one for all sufficiently large scales. It reconstructs every original annular column exactly, retains the shifted harmonic rows (15)–(16) and conditional continuous-source estimate (18), and its **full physical pole** obeys `P_m<<Z^(313/512+epsilon)`, with the elementary `43/64` estimate available independently of the contour refinement.

This is a stronger consumer interface than the row-dependent exact inverse. For a signed integral whose row profile must stay fixed, the coefficients are no longer chosen using that profile. Smooth dependence on the cutoff scale is still not asserted. The inverse is profile-independent, while the analytic constants are profile-dependent as written. Uniformity over a varying profile class requires fixed support, bounded required seminorms and a nondegenerate normalisation such as `I_Phi>=c>0`; bounded seminorms alone do not bound `D_H` below.

The source target is unchanged. The direct completion now says `C_m=-L-P_m`, with a pole error below `Z^(1+epsilon)` and even below the physical approximation error. Therefore the retuned scalar implication at exponent `803/800` applies to this profile-independent common inverse. The retained `7/8` seed still bounds `L`, and hence `C_m`, only at `33/32+epsilon`. The missing `11/400` scalar saving remains to be proved. The theorem supplies a more coherent short inverse, not that saving. No improved complete `C_m` bound or new conclusion about `Lambda` follows from the pole estimate alone.
