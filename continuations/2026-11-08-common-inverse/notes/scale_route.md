# Scale, profile, and common-inverse continuation

Date: 8 November 2026, Australia/Melbourne. Independent continuation by the heat/source audit agent. The goal is a genuinely improved estimate for the signed scalar supplying the retained 0.8475 heat converter. No original file or excluded manuscript was used or modified.

## Result

The inspected scale-integration and vector-transport estimates do **not** yet give the required complete signed-scalar bound. There is, however, constructive progress in the shared continuation: a common inverse can be designed against the averaged row-density weight \(\vartheta_2(p)=Np/(Np+2)\). An elementary row count bounds its actual complete physical pole by
\[
P_m\ll_\epsilon Z^{5/6}H^{-1/6}(HZ)^\epsilon.
\]
At the original geometry this is \(Z^{43/64+\epsilon}\). **The same retained harmonic seed gives a stronger contour shift and upgrades that pole bound to \(Z^{313/512+\epsilon}\)**, as independently checked in the subsection below. The inverse is independent of the physical row, row scale and row profile. Its original harmonic-row interface survives. It does not, by itself, improve the remaining continuous scalar, because the exact identity still reads \(C_m=-L-P_m\).

Two further exact deductions help direct the next work:

1. The joint scalar geometry/pole conditions at a target \(H_K(\beta)\) are
   \[
   h\ge7/2-3\beta,
   \qquad u\ge4(1-\beta),
   \]
   for \(H=Z^h\), common hard inverse cutoff \(U=Z^u\). At \(\beta=339/400\), the minima are \(h=383/400\), \(u=61/100\).
2. Even after hypothetically deleting every alias loss, the currently retained absolute continuous-cell estimate misses the heat-compatible target by at least \(83/400\) on the actual \(A=V=Z\) block, across these admissible geometries and cutoffs \(U\ll Z\). This is a limitation of that specific collection of upper bounds, not a lower bound for the scalar or an impossibility theorem for a signed argument.

## Sources read

- `audit_work/dropbox_text/Attack_27_32_20261103.tex`, especially lines 131–234, 269–397, 423–543, 547–606 and 682–738.
- `audit_work/heat_sources/Full_Carryover_20261103/prior/small_gcd_advance/work/small_gcd_joint_attack/full_cell_physical_principal_test.md`, especially lines 36–48, 124–208 and 212–296.
- `project_sources/12-Vector_Direction_and_Signed_Core_20261101.tex`, lines 1338–1497.
- `audit_work/heat_sources/Full_Carryover_20261103/prior/small_gcd_advance/work/advances/overlap/INDEPENDENT_AUDIT.md`, lines 140–151, for the cell-to-native factor.
- The shared new construction `audit_work/continuation_scalar_20261108/common_inverse.md` and the root agent's proposed profile-independent refinement. The latter is independently scrutinized here rather than treated as an established historical input.

## 1. General row geometry and common hard cutoff

The full physical observation is proved for independent polynomially related lengths \(H,Z\), not merely the old \(H=Z^{31/32}\):
\[
L_{H,Z}=a_H H^{1/3}Z^{-1/6}S_U(Z)+O_\epsilon((HZ)^\epsilon Z),
\quad 0<c\le a_H\le C.
\]
The unequal-scale source proof explicitly excludes a hidden loss in \(Z/H\). Put
\[
H=Z^h,\qquad \gamma(h)=h/3-1/6.
\]
The desired one-sided scalar exponent for \(H_K(\beta)\) is
\[
p(\beta,h)=\beta+\gamma(h)=\beta+h/3-1/6.
\]
After division by the physical multiplier, the unavoidable error has exponent
\[
1-\gamma(h)=7/6-h/3.
\]
Therefore this particular observation can deliver the target only if
\[
h\ge7/2-3\beta.
\tag{G1}
\]

For the common hard inverse, the retained harmonic exponent \(\eta=1/8\) gives
\[
|P_m|\ll_\epsilon
Z^{5/6+\epsilon}H^{1/3}U^{-1/4}.
\]
Writing \(U=Z^u\), this pole is within the scalar budget precisely when
\[
5/6+h/3-u/4\le\beta+h/3-1/6,
\quad\text{i.e.}\quad u\ge4(1-\beta).
\tag{G2}
\]
The cutoff condition is independent of \(h\). The annular inverse identity further requires agreement with \(\mu_K\) past a constant multiple of \(\sqrt Z\), and support below the column annulus. Both hold for \(1/2<u<1\), and an exponent-one cutoff with a sufficiently small fixed constant also satisfies the identity.

At \(\beta=339/400\):

| \(h\) | \(u\) | Scalar target \(p\) | Complete hard-pole price |
|---|---|---|---|
| \(31/32\) | \(5/8\) | \(803/800\) | \(1\) |
| \(31/32\) | \(61/100\) | \(803/800\) | \(803/800\) |
| \(383/400\) | \(61/100\) | \(1\) | \(1\) |
| \(383/400\) | \(5/8\) | \(1\) | \(797/800\) |

These values were checked with exact rational arithmetic. The smaller row geometry and shorter inverse are legitimate possible parameter choices, but changing either also changes the continuous-source estimate. The current seed gives \(|C_m|\ll Z^{\kappa+\gamma(h)+\epsilon}\), so the difference from the target remains \(\kappa-\beta\). Geometry alone does not reduce that difference.

## 2. A stronger parameter-uniform diagnostic for the current absolute mean

The physical observation gives the native-energy target
\[
a_\beta(h)=2\beta-4/3+2h/3,
\]
subject to (G1). The native rational-cell conversion has factor \(H^2/Z^2\); hence its squared-cell target is
\[
t_\beta(h)=a_\beta(h)+2-2h
=2\beta+2/3-4h/3.
\tag{G3}
\]
At the old row geometry the retuned native exponent is \(403/400\) and its cell exponent is \(107/100\). At the minimal row geometry both native/scalar targets are exponent one, and the cell target is \(217/200\).

The retained continuous-cell theorem has the exact factor structure
\[
\mathcal M(C_{V,A})\ll Z^\epsilon J^2\frac DB U^{-1/2}V^{1/4}
\left(1+\frac{V^2}{D}\right)
\left((A/V)^{1/2}+A^{5/4}V^{-3/4}\right).
\]
Take its allowed block \(D=B\), \(A=V=Z\), with \(J=Z^{1-h/2}\). Even replacing the entire alias factor by one leaves the upper-bound exponent
\[
b(h,u)=11/4-h-u/2.
\]
Its excess over (G3) is
\[
b-t_\beta=25/12+h/3-u/2-2\beta.
\]
For (G1) and \(u\le1\), this is at least
\[
11/4-3\beta.
\]
At the needed \(\beta=339/400\),
\[
\boxed{b-t_\beta\ge83/400=0.2075.}
\tag{G4}
\]
The block lies in the inverse support because \(2u\ge122/100>1\). The actual alias loss would make this diagnostic worse. Thus optimizing only the old cutoff, row length or alias count does not close this absolute component estimate. A signed assembly may avoid paying this component in isolation; (G4) makes no claim against such an argument.

The general complete paid polygon can also be read off without changing the proof. For \(A=Z^a\), \(V=Z^v\), put
\[
D_0=2\beta-4/3-h/3+u/2.
\]
Uniformity over \(D\le B\) is supplied when
\[
2a-v\le4D_0,\quad5a-2v\le4D_0,
\]
\[
2a+7v\le4D_0+2h,\quad5a+6v\le4D_0+2h.
\]
At the old geometry/cutoff and the new target, the right sides become \(281/200\) and \(1337/400\). This enlarges some already-paid sectors slightly, but does not approach the unresolved \(A=V=Z\) block. It is a retuning of the accepted upper bound, not a proof of cancellation outside that polygon.

## 3. What changes of inverse actually control

For any two admissible exact annular inverses \(m,n\), the same physical scalar satisfies
\[
L=-P_m-C_m=-P_n-C_n.
\]
Consequently
\[
\boxed{C_m-C_n=P_n-P_m.}
\tag{I1}
\]
This is an actual signed difference identity. In particular, two hard inverses with cutoffs at least \(Z^{5/8}\), at the old geometry, satisfy
\[
|C_m-C_n|\ll_\epsilon Z^{1+\epsilon},
\]
although the currently supplied absolute bound for either scalar is only \(Z^{33/32+\epsilon}\). The difference is smaller because it removes their common arithmetic component.

For a finite weighted family, the exact identity is
\[
\sum_jw_j C_{m_j}
=-\Bigl(\sum_jw_j\Bigr)L-\sum_jw_jP_{m_j}.
\tag{I2}
\]
A zero-sum contrast eliminates the very scalar one needs to estimate. A unit-sum combination retains it. If all poles are already paid and the total absolute weight remains controlled, mixing inverses preserves the target problem modulo a paid error. Telescoping a sequence of inverse changes must retain (I1) before absolute values; no new endpoint bound follows from separately estimating every increment.

There is an analogous actual row-scale comparison. Normalize \(-C_m\) by \(a_HH^{1/3}Z^{-1/6}\). For row exponents satisfying (G1) and inverses satisfying (G2), every such normalized scalar equals
\[
S_U(Z)+O_\epsilon(Z^{\beta+\epsilon}).
\]
Thus differences between these normalized row-scale observations are already bounded at the target power. They retain a common longitudinal Möbius component. A mean theorem that controls the actual weighted common component could be useful; a theorem only about differences does not do that.

## 4. Independent check of the profile-independent common inverse

The root agent proposed strengthening the exact aggregate construction by canceling the averaged density kernel instead of the profile-specific finite aggregate. This is sound under the retained harmonic and fixed-field counting inputs.

Write \(\vartheta_1(p)=Np/(Np+1)\), and
\[
W_Q(H)=\sum_{(h,Q)=1}\mu_K(h)^2\vartheta_1(h)
(Nh)^{-1/3}\Phi(Nh/H).
\]
For arbitrary good holes \(Q\), its unweighted Dirichlet series is
\[
F_Q(s)=\zeta_K(s)A_Q(s),
\]
where a good prime outside \(Q\) contributes
\[
(1+\vartheta_1(p)(Np)^{-s})(1-(Np)^{-s}),
\]
and a prime dividing \(Q\) contributes only \(1-(Np)^{-s}\). The infinite factors differ from one by
\[
O((Np)^{-1-\sigma}+(Np)^{-2\sigma}).
\]
Thus \(A_Q\) is absolutely convergent for \(\sigma>1/2\). At a fixed such \(\sigma\), the absolute coefficient norm of the deleted-prime correction is bounded by
\[
\prod_{p\mid Q}(1-\vartheta_1(p)(Np)^{-\sigma})^{-1}
\ll_{\sigma,\epsilon}(NQ)^\epsilon.
\]
For completeness, split at a fixed sufficiently large prime threshold: each large-prime factor is at most \((Np)^\epsilon\), while the finite small-prime product is absorbed into the constant. This proves the claimed growing-hole uniformity without assuming independence of row primes.

Elementary ideal counting followed by absolute convolution and partial summation, or the corresponding smooth Mellin shift, gives
\[
W_Q(H)=c_\Phi H^{2/3}\rho(Q)
 +O_{\Phi,\epsilon}(H^{1/6+\epsilon}(NQ)^\epsilon),
\]
\[
\rho(Q)=\prod_{p\mid Q}\frac{Np+1}{Np+2}.
\tag{I3}
\]
The exact positive row-density weight is essential. For the coprime pair \((a,b)=1\) in the pole,
\[
\vartheta_1(ab)\rho(ab)
=\vartheta_2(ab),\qquad
\vartheta_2(p)=\frac{Np}{Np+2}.
\tag{I4}
\]

The harmonic seed transfers from \(\vartheta_1\) to \(\vartheta_2\). The local quotient of their Möbius Euler products has coefficients
\[
r(p^j)=(\vartheta_1(p)-\vartheta_2(p))\vartheta_1(p)^{j-1},
\qquad \vartheta_1(p)-\vartheta_2(p)=O((Np)^{-1}).
\]
Its weighted absolute norm at exponent \(-1+\eta+\epsilon\) converges for \(\eta<1\); deleting primes only decreases this majorant. Convolution therefore preserves the original uniform hole bound.

Now take \(S=C\sqrt Z\), a fixed good prime \(\ell\) of norm 4, reservoir primes \(p\asymp S\), and the common two-family inverse. Apply the earlier exact two-direction algebra to the single signed quadratic form \(T^{\vartheta_2}_1[m]\). It produces
\[
T^{\vartheta_2}_1[m]=0,
\quad \operatorname{supp}m\subset\{Nn\ll\sqrt Z\},
\quad |m(n)|\le1
\]
for all sufficiently large real \(Z\). The added coefficients satisfy
\[
|c|+|d|\ll_\epsilon Z^\epsilon S^{-\eta}\log S=o(1).
\]
They depend on \(Z\) through the base cutoff and reservoir, but not on \(H\), \(h\), or \(\Phi\).

Substituting (I3) into the entire pole and canceling its main term by (I4), the complete error is bounded absolutely by
\[
Z^{5/6}D_H^{-1}H^{1/6+\epsilon}
\sum_{a,b}\frac{|m(a)m(b)|}{(NaNb)^{1-\epsilon}}.
\]
The coprimality restriction can be dropped at this stage because the summand is nonnegative. Since \(m\) is bounded with norm support \(O(\sqrt Z)\), the double sum is \(O_\epsilon(Z^\epsilon)\), after reallocating losses. With \(D_H\asymp H^{1/3}\),
\[
\boxed{P_m\ll_\epsilon Z^{5/6}H^{-1/6}(HZ)^\epsilon.}
\tag{I5}
\]
This is \(43/64\) at \(h=31/32\), and \(539/800\) at \(h=383/400\). It is an actual complete-pole estimate, not an estimate of a favorable subterm.

### Stronger row-count shift from the same harmonic seed

The root agent proposed and I independently checked a sharper factorization:
\[
F_Q(s)=\frac{\zeta_K(s)}{\zeta_K(2s)}G_Q(s),
\]
\[
G_Q(s)=\frac1{1+3^{-s}}
\prod_{p\ {m good}}\frac{1+\vartheta_1(p)(Np)^{-s}}{1+(Np)^{-s}}
\prod_{p\mid Q}\frac1{1+\vartheta_1(p)(Np)^{-s}}.
\tag{I6}
\]
The finite ramified factor accounts for the omitted prime above three. For a good non-hole prime, the correction is
\[
1+\frac{(\vartheta_1(p)-1)(Np)^{-s}}{1+(Np)^{-s}}.
\]
Its absolute Dirichlet-series norm differs from one by
\[
\frac{(Np)^{-\sigma}}{(Np+1)(1-(Np)^{-\sigma})},
\]
which is summable over primes for every fixed \(\sigma>0\). The finite hole inverses have absolute norm at most
\[
\prod_{p\mid Q}(1-\vartheta_1(p)(Np)^{-\sigma})^{-1}
\ll_{\sigma,\epsilon}(NQ)^\epsilon.
\]
Thus \(G_Q\) is analytic on \(\Re s>0\), with a height-uniform \((NQ)^\epsilon\) bound on any fixed closed right half-plane. No derivative of a \(Q\)-dependent Euler product is needed.

Here is a direct polynomial reciprocal bound from the already retained harmonic input. First transfer the \(\vartheta_1\)-weighted harmonic estimate to the unweighted \(\mu_K\) harmonic sum by the Euler quotient whose prime coefficients are \(O((Np)^{-1})\), and restore the omitted ramified prime by its finite factor. Thus, for \(\kappa=1-\eta\),
\[
M_\mu(X)=\sum_{Nn\le X}\frac{\mu_K(n)}{Nn}
\ll_\epsilon X^{\kappa-1+\epsilon}.
\]
Abel summation gives the analytic continuation
\[
\frac1{\zeta_K(w)}
=(w-1)\int_1^\infty M_\mu(x)x^{-w}\,dx,
\qquad \Re w>\kappa,
\tag{I7}
\]
where the boundary term vanishes after choosing the input loss below \(\Re w-\kappa\). On \(\Re w\ge\kappa+\delta\), this is
\[
\frac1{\zeta_K(w)}\ll_\delta 1+|\Im w|
\]
over the fixed vertical strips needed for the contour shift. This elementary polynomial bound is sufficient; no new unproved reciprocal growth condition is introduced.

Use the smooth weighted Mellin integral
\[
W_Q(H)=\frac1{2\pi i}\int
\widehat\Phi(s-1/3)H^{s-1/3}F_Q(s)\,ds.
\]
Move the Dirichlet-variable contour to \(\Re s=\kappa/2+\delta\). The only crossed pole is the numerator pole at \(s=1\). The denominator's pole at \(s=1/2\) makes \(1/\zeta_K(2s)\) vanish; it is **not** an obstruction. The finite-hole denominators have their zeros in the negative half-plane, while \(1+(Np)^{-s}\) has zeros only on \(\Re s=0\). The factorization and the retained \(H_K(\kappa)\) therefore authorize this shift. Polynomial growth of \(\zeta_K\), (I7), and the fixed smooth-profile decay bound the vertical integral and remove the horizontal pieces, uniformly with the stated \(Q\) payment.

The main residue is unchanged, and the improved row error is
\[
W_Q(H)=c_\Phi H^{2/3}\rho(Q)
+O_{\Phi,\epsilon}(H^{\kappa/2-1/3+\epsilon}(NQ)^\epsilon).
\tag{I8}
\]
At \(\kappa=7/8\), the row-error exponent is \(5/48\). The same absolute double-sum estimate already used for (I5) now gives
\[
\boxed{P_m\ll_\epsilon
Z^{5/6}H^{\kappa/2-2/3}(HZ)^\epsilon
=Z^{5/6}H^{-11/48}(HZ)^\epsilon.}
\tag{I9}
\]
At the original row geometry,
\[
\frac56-\frac{11}{48}\frac{31}{32}
=\frac{313}{512}=0.611328125.
\]
At the minimal heat-matched geometry \(h=383/400\), the price is \(3929/6400\). This strengthening uses the same retained harmonic seed as the inverse construction. It does not add a new zero-free assumption, and all previously stated profile-normalization qualifications continue to apply.

### The original harmonic interface survives

The modified inverse still satisfies the original \(\vartheta_1\)-weighted shifted harmonic estimates. The base hard inverse has them. The added support has only forms \(p\) and \(\ell p\). For divisor labels 1 and fixed \(\ell\), its absolute harmonic contribution is
\[
O((|c|+|d|)\sum_{p\asymp S}(Np)^{-1})
\ll_\epsilon Z^\epsilon S^{-\eta}.
\]
For labels \(p\) and \(\ell p\), the contribution is \(O(|c|+|d|)\), absorbed by the permitted bound \(Z^\epsilon S^{-\eta}(Nd)^{\eta}\). Other divisor labels see no added terms. Arbitrary holes only delete the added terms, so these absolute bounds are uniform. The same coefficient vector is retained before invoking any common-row mean.

**Uniform-profile qualification:** the inverse is profile-independent. The constants in (I3) and (I5) are profile-dependent as written. To state uniformity over a varying class of profiles, retain fixed supports, bounded required seminorms and a nondegenerate normalization such as \(\widehat\Phi(2/3)\ge c>0\), or an equivalent bound controlling the normalization. Bounded seminorms alone should not silently be treated as a uniform lower bound on \(D_H\).

This removes the particular common-vector obstruction of the earlier row-dependent exact cancellation. The shorter effective harmonic cutoff is still \(S\asymp\sqrt Z\); it does not automatically improve the old continuous-cell norm, which had a longer hard inverse. The continuous scalar remains the new arithmetic task.

## 5. Scale integration and profile design do not supply a free power

The source already permits a one-sided bound for the correctly normalized logarithmic primitive. Its Mellin multiplier is \(1/s\). More generally, any fixed finite number of primitives multiplies the transform by \(s^{-k}\). A hypothetical zero \(\rho\) with \(\Re\rho>\beta>0\) remains a pole of the same order because \(\rho^{-k}\ne0\). Large imaginary height can make the residue small, but for a fixed zero this is a constant, not a negative power of \(Z\).

For a fixed logarithmic smoothing kernel, the Mellin transform is similarly multiplied by a fixed analytic factor. If that factor is nonzero at every possible zero in the target half-plane, the rightmost poles remain. If it vanishes at a pole, that smoothing no longer detects the corresponding zero without another observation. The corpus's fixed zero-free profile was chosen specifically to avoid this loss.

A scale-dependent kernel with increasing logarithmic width can produce a scale-dependent suppression factor at a fixed frequency, but then it is no longer the same fixed-profile detector. Its support, derivatives, Mellin multiplier and all associated source constants must be rederived. This is not a valid way to claim that a fixed-profile exponent improved.

The physical normalizer may vary with \(H\). It must remain inside any signed primitive, or be replaced only after proving a bound for the resulting error. The exact normalizer is already retained in the source's primitive formula. No bound in the inspected material estimates the needed longitudinal signed primitive more strongly than the original seed.

## 6. Vector movement leaves the arithmetic amplitude

The inspected ordinary-vector theorem controls the transverse vector and its logarithmic derivative, but its exact decomposition is
\[
F=au+G,\qquad \nabla u=0,
\]
\[
\frac{d}{dt}\|F\|^2
=2\Re(a'\overline a)+2\Re\langle\nabla G,G\rangle.
\]
The first term remains uncontrolled. Integrating it gives the endpoint difference \(|a(t_1)|^2-|a(t_0)|^2\), which does not improve the known amplitude exponent. The source itself tests dilation modes and proves they may grow in the retained longitudinal direction while obeying the transverse controls. Those test modes are not claimed to be actual Möbius sums; they demonstrate the logical insufficiency of an argument using only transport identities and the old growth envelope.

Likewise, the positive native energy is a norm, whereas the direct completed scalar is a bilinear physical observation. Its positivity alone does not bound the negative real part of \(C_m\). The exact common-inverse identities (I1)–(I2) explain why controlling many contrasts or cancelling a pole leaves the same leading scalar.

## Remaining highest-leverage task

The new profile-independent common inverse is a useful cleaner supplier: its pole is much smaller than the physical approximation error, its support is near square root, and its harmonic/source-vector eligibility is retained. The next required estimate is for its **complete signed continuous value**, or a correctly normalized one-sided primitive, with the original source holes, Gauss phases and common profiles intact. A successful proof must control the common longitudinal component, not only its changes under inverse choice, row profile, scale or coordinate transport.

No sub-0.1 theorem or improvement of the complete continuous scalar was established by the scale methods inspected here. The new pole bound, parameter tradeoff and quantitative limitation of the old absolute assembly are the independently checked progress.
