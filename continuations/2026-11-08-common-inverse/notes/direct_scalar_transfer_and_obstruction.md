# Direct scalar continuation: a paid sector, an eligible consumer, and sharp limits of the existing mean

Date: 8 November 2026. This is new mathematical work on the actual remaining scalar estimate. All statements below retain the analytic identities and source mean of `audit_work/dropbox_text/Attack_27_32_20261103.tex`; no Planat-provided input is used. The new common aggregate-pole inverse is supplied by the parallel construction, not proved in this note.

## 1. Exact object and inverse class

Write

\[
C_m=\frac1{2\pi iD_H}\int_{(\sigma)}\widehat V(s-1/2)Z^{s-1/2}
\sum_{h\ \mathrm{sf}}\frac{\Phi(Nh/H)}{(Nh)^{1/6}}
\sum_{\substack{r\ \mathrm{sf}\\(r,h)=1}}
\frac{\beta_m(r)G(rh)}{(Nr)^{s-1/2}}\psi_{rh}(rh,s)\,ds,
\qquad \beta_m=m*m.
\tag{1}
\]

Here \(D_H\asymp H^{1/3}\), the profiles are the unchanged original smooth profiles, \(|G(k)|=1\) on the retained squarefree good ideals, and \(1<\sigma\le5/4\). In particular the source hole in (1) is **exactly \(rh\)**.

The results in Sections 2–5 apply to any common finite squarefree-supported inverse with \(|m(n)|\le M\), where \(M\) is independent of \(Z\). For the limiting-coefficient and sharpness results, additionally assume \(m=\mu_K\) through \(S\), \(S\asymp\sqrt Z\), and support at most \(CS\). This includes the new common aggregate-pole inverse once its construction and uniform bounds are retained.

The target at \(H=Z^{31/32}\) is one-sided \(C_m\) of size \(Z^{803/800+\epsilon}\). The hard inverse's paid whole pole, the common aggregate inverse's zero whole pole, and the later universal \(\vartheta_2\) inverse's paid residual whole pole all allow the same scalar consumer. The last variant is independent of the row profile and row scale, and the strengthened proof in `scale_route.md` pays its full pole at \(Z^{313/512+\epsilon}\). No estimate below is a proof of the full remaining target.

## 2. A valid direct source mean and a paid original-r sector

The source's natural-hole mean is

\[
\sum_{n,a}|\psi_{QaD(n,a)}(e n a^2,s)|^2
\ll Z^\epsilon(1+|\tau|)^4(Ne)^{1/2}\mathcal B(N,A),
\tag{2}
\]

for any selected \(D(n,a)\mid\operatorname{rad}(na)\), with the other stated coprimality and numerator conditions. Choose \(a=e=Q=1\), \(n=rh\), and \(D(n,1)=n\). This is the original numerator and original hole, without deleting either. Since

\[
\mathcal B(K,1)=2K+K^{5/6}\ll K,
\]

and an ideal has only a divisor-subpower number of factorizations, the mean gives

\[
\sum_{\substack{Nr\asymp R,\ Nh\asymp H\\r,h\ \mathrm{sf},\ (r,h)=1}}
|\psi_{rh}(rh,\sigma+i\tau)|^2
\ll (RH)^\epsilon(1+|\tau|)^4 RH.
\tag{3}
\]

The source is a single function of the product \(n\), so there is no unaccounted moving-hole choice in this first application. Counting factorizations costs only \(\tau_K(n)\).

For \(C_{m,R}\), the contribution to (1) from \(Nr\asymp R\), one has \(|\beta_m(r)|\le M^2\tau_K(r)\). The squared coefficient norm before the normalizer is at most

\[
\sum_{r,h}|\beta_m(r)|^2(Nr)^{1-2\sigma}(Nh)^{-1/3}|\Phi(Nh/H)|^2
\ll (RH)^\epsilon R^{2-2\sigma}H^{2/3}.
\]

Cauchy, (3), and smooth Mellin decay therefore prove the quantitative theorem

\[
\boxed{|C_{m,R}|\ll_{\sigma,\epsilon}Z^{\sigma-1/2+\epsilon}
H^{1/2}R^{3/2-\sigma}.}
\tag{4}
\]

All original Gauss phases, coprimality conditions, holes and common profiles are retained before applying absolute values. The source theorem is eligible for the common inverse; indeed only its bounded coefficients were needed at this stage.

For \(R\le Z\), take \(\sigma=1+\delta(\epsilon)\) and allocate the small losses. Then

\[
|C_{m,R}|\ll_\epsilon Z^{1/2+\epsilon}H^{1/2}R^{1/2}.
\tag{5}
\]

At \(H=Z^{31/32}\), this is \(Z^{63/64+\epsilon}R^{1/2}\). Consequently

\[
\boxed{C_{m,\,Nr\le Z^{31/800}}=O_\epsilon(Z^{803/800+\epsilon}).}
\tag{6}
\]

This is a proved complete scalar component, not a bound for all \(r\). Dyadic recombination costs only an allowable small loss.

More generally, if the physical observation is retained at \(H=Z^h\), a target scalar exponent \(\gamma=\beta+h/3-1/6\) pays the range

\[
Nr\le Z^{2\gamma-1-h}=Z^{2\beta-4/3-h/3}.
\tag{7}
\]

For the parent investigation's \(h=383/400\), \(\beta=339/400\), one has \(\gamma=1\) and paid cutoff \(Z^{17/400}\). The source-mean assertion is valid at that polynomial row length; using it as a zero detector also requires the physical observation at that geometry.

## 3. A stronger paid sector after the exact numerator deletion

The exact direct deletion identity in the source is

\[
G(rh)\psi_{rh}(rh,s)=w_s(r)
\sum_{d\mid r}\mu_K(d)(Nd)^{3/2-2s}G(rh/d)\psi_h(rh/d,s),
\qquad w_s(p)=(1-(Np)^{2-3s})^{-1}.
\tag{8}
\]

Put \(r=ed\), retaining \((e,d)=1\), and define

\[
D_m(e,h;s)=\sum_{\substack{d\ \mathrm{sf}\\(d,eh)=1}}
\mu_K(d)\beta_m(ed)w_s(ed)(Nd)^{2-3s}.
\tag{9}
\]

Then (1) is exactly the same Mellin integral with its inner sum replaced by

\[
\sum_{\substack{e\ \mathrm{sf}\\(e,h)=1}}
(Ne)^{1/2-s}D_m(e,h;s)G(eh)\psi_h(eh,s).
\tag{10}
\]

For every fixed \(\sigma>1\), uniformly in \(\tau,h\) and the inverse support,

\[
|D_m(e,h;\sigma+i\tau)|
\ll_{\sigma,M}2^{\omega(e)}|w_s(e)|
\ll_{\sigma,M,\epsilon}(Ne)^\epsilon.
\tag{11}
\]

Indeed the remaining absolute series is
\(\sum_{d\ \mathrm{sf}}2^{\omega(d)}|w_s(d)|(Nd)^{2-3\sigma}\), whose Euler product converges because \(3\sigma-2>1\). This is a deletion expansion bound, not absolute convergence of the original Gauss series.

Now pool \(n=eh\). The source in (10) has hole \(h\), a divisor of the squarefree numerator \(n\). For each \(n\), the number of admissible \(h\) is divisor-subpower. The maximum over those holes can be bounded using the **uniform any-selected-hole quantifier** in (2): select a maximizing \(D(n,1)=h\), separately for the given spectral point. This selection is used only in the pointwise norm inequality. It is never substituted into the analytic Mellin integral and requires no holomorphic dependence on \(s\). Hence

\[
\sum_{Ne\asymp E,Nh\asymp H}|\psi_h(eh,s)|^2
\ll (EH)^{1+\epsilon}(1+|\tau|)^4.
\tag{12}
\]

The coefficient supremum (11) is taken before this source mean, as required by the source's own common-vector argument. If one were to retain only a weaker theorem for a fixed hole, (12) would require a new proof; it follows here from the explicit stronger quantifier in the supplied theorem.

Equations (11)–(12) prove the same estimate (4), with \(E\) in place of \(R\), for the complete surviving-label dyad in (10). In particular,

\[
\boxed{C^{\mathrm{fold}}_{m,\,Ne\le Z^{31/800}}
=O_\epsilon(Z^{803/800+\epsilon}).}
\tag{13}
\]

This is stronger as a decomposition than (6): it includes terms with original \(r=ed\) far above \(Z^{31/800}\), provided their surviving numerator label \(e\) is small. There is no remaining original-overlap qualification. A sufficient next theorem is consequently the same one-sided bound for only the coherent folded sector \(Ne>Z^{31/800}\), with its exact coefficient (9).

## 4. A universal nonvanishing deletion coefficient

Here is a quantitative obstruction to transplanting the free-deletion \(U^{-1/2}V^{1/4}\) factor wholesale into (9). It applies to the new common inverse as well as the hard inverse.

**Proposition.** Suppose \(m=\mu_K\) on \(Nn\le S\), \(|m|\le M\), and \(m\) is finite and squarefree-supported. For fixed \(\sigma>1\), squarefree \(e\) with \(Ne\le S\), and \((e,h)=1\),

\[
\boxed{\left|D_m(e,h;s)-\mu_K(e)2^{\omega(e)}w_s(e)
\prod_{p\nmid eh}\frac{1+(Np)^{2-3s}}{1-(Np)^{2-3s}}\right|
\ll_{\sigma,M,\epsilon}(Ne)^\epsilon(S/Ne)^{3-3\sigma+\epsilon}.}
\tag{14}
\]

Products are over the retained good primes. The bound is uniform in all holes \(h\) and all spectral heights \(\tau\). For convergence as \(S/Ne\to\infty\), take the small loss less than \(3(\sigma-1)\).

**Proof.** For squarefree \(ed\) with \(N(ed)\le S\), every divisor lies below \(S\), so

\[
\beta_m(ed)=\mu_K(ed)2^{\omega(ed)}.
\]

Thus \(\mu_K(d)\beta_m(ed)=\mu_K(e)2^{\omega(e)}2^{\omega(d)}\) on that range. Replacing all coefficients by these values gives the absolutely convergent Euler product with local factor

\[
1+2w_s(p)(Np)^{2-3s}=\frac{1+(Np)^{2-3s}}{1-(Np)^{2-3s}}.
\]

The difference is supported on \(Nd>S/Ne\); it is bounded there by \((M^2+1)2^{\omega(e)}2^{\omega(d)}|w_s(ed)|(Nd)^{2-3\sigma}\). The divisor bound and partial summation for ideals give the tail in (14). Removing primes through \(h\) only decreases this absolute majorant. QED.

In particular, for \(e=1\), real \(s=\sigma>1\), the Euler product is at least 1. Therefore

\[
\Re D_m(1,h;\sigma)\ge\tfrac12
\tag{15}
\]

for all sufficiently large \(S\), uniformly even in the moving physical row \(h\). The full product without holes equals the good-prime version of
\(\zeta_K(3s-2)^2/\zeta_K(6s-4)\).

The new bounded coefficients added at norm \(\asymp\sqrt Z\) cannot restore a global negative power of \(S\) to this scalar coefficient. The obstruction is stronger than observing that a sign disappears: the exact coefficient has a nonzero uniform limit. The low-\(e\) sector containing this obstruction is nonetheless already paid by (13). Thus (15) does not obstruct the full scalar target; it identifies where the existing harmonic-transfer proof stops applying.

Partial deletion does not fix that proof: an inverse prime is either left in the remaining numerator/hole, or its inverse Möbius sign is multiplied by the deletion sign and disappears. A free harmonic variable is not created. Nonnegative averaging in \(h\) or \(Z\) preserves the nonvanishing coefficient conclusion. Signed averaging could exploit actual source cancellation, but that would be an additional theorem, not the existing free-deletion estimate.

## 5. The direct Cauchy price is sharp in exponent for the actual inverse coefficients

At the unchanged geometry, (5) for \(R\asymp Z\) gives

\[
|C_{m,R}|\ll Z^{95/64+\epsilon},
\qquad \frac{95}{64}-\frac{803}{800}=\frac{769}{1600}.
\tag{16}
\]

For the hard inverse or the aggregate-pole inverse under discussion, the already retained physical/Mertens seed gives the much better \(Z^{33/32+\epsilon}\). Equation (16) is the best generic direct consequence of this source mean plus the coefficient Cauchy step; it is not a better full scalar bound.

There is an actual-coefficient obstruction to reducing its price merely by pooling \(n=rh\) first. The pooled coefficient is

\[
A_n(s)=\sum_{\substack{rh=n\\Nr\asymp R}}
\beta_m(r)(Nr)^{1/2-s}(Nh)^{-1/6}\Phi(Nh/H).
\tag{17}
\]

Choose two distinct good prime ideals \(p,q\) in fixed subintervals of the core of size \(\asymp\sqrt Z\), and a good prime ideal \(h\) in an interval on which \(\Phi(Nh/H)\) is bounded below by a positive constant. Arrange the fixed core intervals so \(r=pq\asymp Z\) is in the retained original-r range. Since \(m(p)=m(q)=-1\) and \(m(pq)=0\),

\[
\beta_m(pq)=2.
\]

For large \(Z\), the inequalities

\[
Np,Nq\ll H\ll N(pq)
\]

hold at \(H=Z^{31/32}\). The only divisor of \(n=pqh\) in the support of the row profile is therefore \(h\). There is no divisor cancellation inside (17). Unique ideal factorization keeps the resulting triples distinct up to interchange of \(p,q\). The retained fixed-field prime ideal theorem supplies \(\gg ZH/(\log Z)^3\) such ideals. Hence, for a suitable constant-size product annulus,

\[
\boxed{\sum_n|A_n(\sigma+i\tau)|^2
\gg R^{2-2\sigma}H^{2/3}(\log Z)^{-3},\qquad R\asymp Z.}
\tag{18}
\]

This matches the coefficient upper bound used in (4) in exponent. It applies to the new bounded common inverse: the added reservoir coefficients cannot change \(\beta_m(pq)=2\) for primes chosen in its unchanged core. It also applies to any admissible hard inverse supported below the original column annulus.

Equation (18) is not a lower bound for \(C_m\), since the source values can cancel against this vector. It rigorously shows that the missing improvement cannot be obtained solely by claiming a power saving in the actual coefficient norm, using \(r=ab\), or pooling \(h\) into \(n\). A useful theorem must correlate that non-small vector with the actual \(\psi\) source.

For a longer hard inverse, the apparent \(r>Z\) growth in (4) is avoidable. When \(Nr>a_1Z\), the original \(A_{rh}(Z/Nr)\) vanishes exactly, so that piece of the continuous integral is the negative of its pole. Its absolute pole cost is only

\[
Z^{5/6+\epsilon}H^{1/3}\sum_{r>a_1Z}\frac{|\beta_m(r)|\vartheta(r)}{Nr}
\ll Z^{37/32+\epsilon},
\]

below (16). Thus longer inverse support does not worsen the generic direct full Cauchy exponent after this exact annulus reduction, and shortening it does not by itself improve that exponent.

## 6. A legitimate downstream consumer of the new common inverse

Suppose the parallel construction establishes uniformly for all relevant forced factors and holes

\[
|W^\vartheta_{d;Q}[m]|\ll Z^\epsilon S^{-\eta}(Nd)^\eta,
\qquad S\asymp\sqrt Z,
\tag{19}
\]

with bounded squarefree coefficients and one common vector. The weighted Euler transfer and exact shifted bilinear identity in Attack Sections 5–6 then apply to this inverse. They use (19), not multiplicativity of \(m\). Consequently the **rational-cell continuous source**, with its own original numerator and holes, satisfies

\[
\sum_{u,v}|\mathfrak G^m_{u,v;b}(\sigma+i\tau)|^2
\ll Z^\epsilon(1+|\tau|)^4S^{-4\eta}V^{2\eta}
\mathcal B(X\sqrt{V/A},A).
\tag{20}
\]

At \(\eta=1/8\) this gives the squared gain \(S^{-1/2}V^{1/4}\). The new support is \(V\ll S^2\asymp Z\), shorter than the previous designed inverse's \(Z^{13/12}\). This is an eligible, coherent consumer of the new construction.

Equation (20) does **not** transfer that gain to (9): its free inverse factors are coprime to a fixed numerator before deletion, while every inverse prime in the direct scalar starts inside \(rh\). Proposition (14) proves the distinction quantitatively. Cancellation of the aggregate physical pole also does not cancel every rational-cell pole. Thus (20) is a continuous-component theorem; a complete-cell claim needs its corresponding poles and other pieces checked in the same representation.

## 7. General hard cutoff optimisation

For \(U=Z^\rho\), the retained harmonic seed gives

\[
|P_{m_U}|\ll Z^{5/6+\epsilon}H^{1/3}U^{-2\eta}.
\]

To fit the scalar target \(Z^{\beta+h/3-1/6+\epsilon}\), it is enough that

\[
\rho\ge\frac{1-\beta}{2\eta}.
\tag{21}
\]

At \(\beta=339/400\), \(\eta=1/8\), the smallest power supplied by this argument is \(\rho=61/100\), independent of \(h\). Thus the hard common inverse can be shortened from \(Z^{5/8}\) to \(Z^{61/100}\) while still paying its whole pole at the new target. The new aggregate-pole construction reaches the near-square-root support without needing that larger cutoff.

Shortening a hard inverse weakens its free-deletion gain, so these changes must be priced together. At fixed original geometry, the retuned native energy target is \(403/400\) and the squared cell target is \(107/100\). Substituting \(\rho=61/100\) into the existing cell formula preserves exactly the old \(53/176\) all-ratio and \(53/112\) square continuous cutoffs: the relaxed target compensates the weaker inverse gain. No independent powers have been added.

## 8. Precise next target after the proved reduction

The new common inverse removes the common-vector eligibility issue and the aggregate pole. The present work also removes the complete small surviving-label sector (13). What remains is a coefficient-sensitive, one-sided estimate for

\[
\frac1{2\pi iD_H}\int_{(1+\delta)}\widehat V(s-1/2)Z^{s-1/2}
\sum_h\frac{\Phi(Nh/H)}{(Nh)^{1/6}}
\sum_{\substack{Ne>Z^{31/800}\\(e,h)=1}}
(Ne)^{1/2-s}D_m(e,h;s)G(eh)\psi_h(eh,s)\,ds.
\tag{22}
\]

The required lower bound is \(-O_\epsilon(Z^{803/800+\epsilon})\), or the opposite upper bound, for every positive \(\epsilon\) and all sufficiently large real \(Z\). In this formulation choose \(\delta=\delta(\epsilon)>0\) sufficiently small, and fix it before \(Z\) grows. The paid small-label estimate carries \((Z/E)^\delta\); a fixed positive \(\delta\) must not be silently absorbed into every arbitrarily small \(\epsilon\). All inverse coefficients, numerator valuations, actual holes and the shared Mellin profile in (22) are fixed by the exact identities above. The sums include every inverse product in the support of \(\beta_m\), even when an original whole annular sum would vanish; no individual folded completed piece is dropped on that ground. Existing generic means and coefficient-norm estimates do not supply this bound. The limiting-coefficient and prime-triple arguments specify two failed routes precisely, while leaving genuine joint source cancellation available for further research.
