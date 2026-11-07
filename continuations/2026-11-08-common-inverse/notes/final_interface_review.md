# Final interface review: universal common inverse to the remaining signed scalar

**Disposition.** The combined route is mathematically coherent under the retained analytic inputs. The universal \(\vartheta_2\) inverse reconstructs all original columns; the strengthened proof bounds its entire physical pole; and the complete folded small-label sector is paid. A one-sided estimate for the remaining integral below is rigorously sufficient for \(H_K(339/400)\). That remaining estimate has not been proved.

Reviewed sources: `common_inverse.md`, especially section 8; `scale_route.md`, section 4 and its stronger row-count shift; `direct_scalar_transfer_and_obstruction.md`, sections 1–4 and 8; and the literal identities and uniform natural-hole theorem in `audit_work/dropbox_text/Attack_27_32_20261103.tex`.

## 1. Fix the data and quantifiers

Keep one fixed allowed column annulus \([a_0Z,a_1Z]\), a fixed real smooth detector profile \(\mathcal U\) supported there after rescaling, and \(V(x)=x^{1/6}\mathcal U(x)\). Retain the source's nonvanishing \(\widehat{\mathcal U}(s)\) for \(\Re s>0\). Keep one fixed smooth, nonnegative, nonzero row profile \(\Phi\) on a compact subinterval of \((0,\infty)\), and set

\[
H=Z^{31/32},\qquad S=C_0\sqrt Z,\qquad C_0^2>a_1.
\]

The universal construction fixes \(m_Z\) deterministically from \(S\), the good ideal monoid, the fixed prime \(N\ell=4\), and a fixed reservoir convention. It is independent of \(h,H,\Phi,s\), and the later error parameter \(\epsilon\). It may jump as \(Z\) passes a cutoff. No differentiability of \(m_Z\) is used.

All asymptotic statements are for every sufficiently large **real** \(Z\). Constants may depend on the fixed profiles and on the requested small exponent loss. Profile independence of the inverse does not make estimates uniform over a degenerating class of row profiles. Such a class would additionally need fixed supports, bounded required seminorms and a positive normalization lower bound.

## 2. Reconstruction and the whole pole pass the interface

The inverse has \(m_Z=\mu_K\) through \(S\), bounded squarefree coefficients and support \(Nn\le C\sqrt Z<a_0Z\) for large \(Z\). The identity

\[
\mu_K=2m_Z-m_Z*m_Z*1+(\mu_K-m_Z)*(\mu_K-m_Z)*1
\]

is an identity on **all good ideals**. The last convolution begins strictly above \(S^2>a_1Z\), and the first term vanishes on the annulus. Therefore \(\mu_K=-m_Z*m_Z*1\) there, including nonsquarefree columns. Squarefree restrictions in the later scalar formula come from the retained original Gauss/character conditions; they are not substituted for this full reconstruction.

The row-average exclusion density is

\[
\varrho(Q)=\prod_{p\mid Q}\frac{Np+1}{Np+2}.
\]

Consequently the physical weight is multiplied exactly once to give
\(\vartheta_1(p)\varrho(p)=\vartheta_2(p)=Np/(Np+2)\). The finite rational construction makes \(T_1^{\vartheta_2}[m_Z]=0\), not every individual row pole. Its denominator is strictly positive; its bounded-coefficient and shifted-harmonic-row proofs are valid uniformly in the stated holes. The fixed inverse is the same for all subsequent rows and spectral heights.

For the stronger pole estimate, the exact factorization

\[
F_Q(s)=\frac{\zeta_K(s)}{\zeta_K(2s)}G_Q(s)
\]

has \(G_Q\) holomorphic and bounded by \((NQ)^\epsilon\), uniformly in height on fixed closed half-planes \(\Re s>0\). The retained harmonic seed transfers to the unweighted Möbius harmonic sum and gives

\[
\frac1{\zeta_K(w)}=(w-1)\int_1^\infty M_\mu(x)x^{-w}\,dx
\ll_\delta1+|\Im w|,
\qquad \Re w\ge7/8+\delta
\]

on the fixed strips required for the shift. Thus the smooth row-count contour can move to \(\Re s=7/16+\delta\). The only crossed pole is at \(s=1\). The denominator's pole at \(s=1/2\) creates a zero of its reciprocal, not an extra residue. The omitted ramified prime and all finite holes are explicitly included in \(G_Q\).

The resulting row error is \(O(H^{5/48+\epsilon}(NQ)^\epsilon)\). Apply it with \(Q=ab\), retain every coprime pair, and then take absolute values of the complete residual double sum. Its harmonic denominators and support \(O(\sqrt Z)\) cost only a small power. With \(D_H\asymp H^{1/3}\),

\[
\boxed{|P_{m_Z}|\ll_\epsilon Z^{5/6}H^{-11/48}(HZ)^\epsilon
\ll_\epsilon Z^{313/512+\epsilon}.}
\]

No row or inverse-product tail is missing from this whole-pole bound. The exact completion remains \(L=-P_{m_Z}-C_{m_Z}\); the universal variant does not assert \(P_{m_Z}=0\).

## 3. Exact remaining integral

Let \(\beta_Z=m_Z*m_Z\), and, for squarefree coprime \(e,h\), define

\[
\mathcal D_Z(e,h;s)=
\sum_{\substack{d\ \mathrm{sf}\\(d,eh)=1}}
\mu_K(d)\beta_Z(ed)w_s(ed)(Nd)^{2-3s},
\qquad w_s(p)=(1-(Np)^{2-3s})^{-1}.
\]

This is a finite sum because \(\beta_Z\) has support \(O(Z)\). Retain all its terms, including inverse products beyond the original column annulus. Their separate completed pieces need not vanish.

Put \(E_0(Z)=Z^{31/800}\). For \(\sigma=1+\delta\) with \(0<\delta\le1/4\), define

\[
\boxed{
\begin{aligned}
\mathfrak R_{\delta}(Z)
={}&\frac1{2\pi iD_H}\int_{(1+\delta)}
\widehat V(s-1/2)Z^{s-1/2}
\sum_{h\ \mathrm{sf}}\frac{\Phi(Nh/H)}{(Nh)^{1/6}}\\
&\quad\times\sum_{\substack{e\ \mathrm{sf},\ Ne>E_0(Z)\\(e,h)=1}}
(Ne)^{1/2-s}\mathcal D_Z(e,h;s)
G(eh)\psi_h(eh,s)\,ds.
\end{aligned}}
\]

The source hole here is literally \(h\), because it is the result of the exact numerator deletion from the original \(\psi_{rh}(rh,s)\). It has not been guessed, enlarged or removed.

The exact folded identity is

\[
C_{m_Z}=C^{\mathrm{fold}}_{\le E_0,\delta}+\mathfrak R_\delta.
\]

For every fixed \(\sigma>1\), absolute summability of the deletion coefficient gives \(|\mathcal D_Z(e,h;s)|\ll_{\sigma,\epsilon}(Ne)^\epsilon\), uniformly in rows and spectral height. In a dyad \(Ne\asymp E\), pool \(n=eh\) and apply the natural-hole theorem with its external multiplier and square core both equal to one. The source's explicit uniformity for **any selected** \(D(n,1)\mid\operatorname{rad}(n)\) permits selecting a maximizing hole \(h\) at a fixed spectral point. The number of factorizations is divisor-subpower.

This selection is used only after absolute values in a pointwise norm estimate. It is never substituted into the analytic integral; no holomorphic dependence of the maximizing choice is assumed. The original arithmetic sum, common inverse and profile remain fixed. Smooth Mellin decay then yields

\[
|C^{\mathrm{fold}}_{E,\delta}|
\ll_{\delta,\epsilon}Z^{1/2+\delta+\epsilon}H^{1/2}E^{1/2-\delta}.
\]

For any requested final loss, choose \(\delta=\delta(\epsilon)>0\) sufficiently small **once, before \(Z\) grows**, and allocate the other small losses. Dyadic summation proves

\[
\boxed{C^{\mathrm{fold}}_{\le E_0,\delta(\epsilon)}
=O_\epsilon(Z^{803/800+\epsilon}).}
\]

A fixed positive \(\delta\) cannot silently be absorbed into every arbitrarily small \(\epsilon\), since the estimate contains \((Z/E)^\delta\). This contour quantifier is part of the remaining supplier formulation unless separate contour-independence for the component is proved.

## 4. Sufficient assertion and its exact consequence

The sufficient new assertion is: for every \(\epsilon>0\), with a compatible fixed \(\delta(\epsilon)>0\) as above, there exist \(C_\epsilon,Z_\epsilon\) such that

\[
\boxed{\Re\mathfrak R_{\delta(\epsilon)}(Z)
\ge-C_\epsilon Z^{803/800+\epsilon}
\qquad(Z\ge Z_\epsilon,\ Z\text{ real}).}
\]

The reverse one-sided upper bound is equally sufficient. Under the displayed lower bound, exact completion and the paid terms give

\[
a_HZ^{5/32}S_{\mathcal U}(Z)
=-\Re\mathfrak R_\delta(Z)
-\Re C^{\mathrm{fold}}_{\le E_0,\delta}
-\Re P_{m_Z}+O_\epsilon(Z^{1+\epsilon})
\ll_\epsilon Z^{803/800+\epsilon}.
\]

Here \(0<c\le a_H\le C\) is the exact positive physical normalizer. Its division produces
\(S_{\mathcal U}(Z)\ll_\epsilon Z^{339/400+\epsilon}\). The reverse supplier inequality produces the opposite one-sided bound. The fixed-profile Mellin transform is

\[
\widehat{\mathcal U}(s)\mathcal H(s)/\zeta_K(s),
\]

whose numerator is nonvanishing on the relevant half-plane and whose reciprocal denominator is holomorphic at positive real points. The retained one-sided Landau argument therefore yields \(H_K(339/400)\), and hence \(H_\zeta(339/400)\). No nonvanishing assertion on the boundary line is made. Combining with the separately retained October 22 physical comparison gives its conditional sub-0.1 consequence.

**Remaining limitation.** Neither the new common inverse, the stronger whole-pole bound, nor the paid folded sector proves the displayed estimate for \(\mathfrak R\). No improved bound for the complete continuous scalar is asserted. The review found no lost reconstruction terms or invalid interface after the contour and profile qualifications above were made explicit.

## 5. Additional check: each folded component is independent of its permissible line

This closes the concrete issue of defining the **same** large-label scalar on different lines while choosing a line close to one for each requested small loss. The retained primary source is

`audit_work/heat_sources/Full_Carryover_20261103/prior/small_gcd_advance/work/advances/source_audit/sources/ddds_v3/main.tex`.

The exact source locators are equation label `psirsdef` at line 1559, lemma `psi_coprimality_lemma` beginning at line 1564 (part (ii)), and lemma `psi_convexity_lemma` beginning at line 1661. The related general corollary is `general_coprimality_cor` at line 1626.

For squarefree \(h\) and \((e,h)=1\), take \(\alpha=h,\beta=1,r=e\) in part (ii). Analytic continuation of that identity gives

\[
\psi_h(eh,s)=\Delta_h(s)^{-1}
\sum_{f\mid h}\mu_K(f)(Nf)^{1-2s}
\overline{g_3(eh/f,f)}\,\psi(eh/f,s),
\qquad
\Delta_h(s)=\prod_{p\mid h}(1-(Np)^{2-3s}).
\]

The poles-and-convexity lemma states that \(\psi(k,s)\) is holomorphic on \(\Re s>1\) except for at most a simple pole at \(s=4/3\), with polynomial height growth uniformly on fixed closed substrips avoiding that point. The zeros of \(\Delta_h\) lie on \(\Re s=2/3\). Thus the literal deleted source \(\psi_h(eh,s)\) is holomorphic, with polynomial height growth, on every fixed closed substrip of \(1<\Re s<5/4\).

For each fixed real \(Z\), the row set, the inverse-product set and every retained subset of surviving labels are finite and independent of \(s\). The coefficient \(\mathcal D_Z(e,h;s)\) is a finite sum of entire norm powers and finite products of \(w_s(p)\), whose poles also lie on \(\Re s=2/3\). Therefore the integrand defining either the complete small-label component or the complete large-label component is holomorphic throughout \(1<\Re s<5/4\), with polynomial height growth before multiplication by \(\widehat V(s-1/2)\).

The fixed smooth annular profile gives rapid Mellin decay uniformly on each such closed strip. Moving a rectangle between any two lines \(1<\sigma_1<\sigma_2<5/4\), its horizontal sides tend to zero, and no residue is crossed. Consequently, for each fixed \(Z\),

\[
\mathfrak R_{\sigma_1-1}(Z)=\mathfrak R_{\sigma_2-1}(Z),
\qquad
C^{\mathrm{fold}}_{\le E_0,\sigma_1-1}(Z)
=C^{\mathrm{fold}}_{\le E_0,\sigma_2-1}(Z).
\]

This is component-level independence, not merely independence of their sum. No uniform-in-\(Z\) contour limit is needed for this exact equality, and it does not assert uniform constants as \(\sigma\downarrow1\). One may now define a single \(\mathcal C_>(Z)\) on any permissible line and state its all-\(\epsilon\) one-sided target without a line subscript. In the proof of the paid small component, evaluate that same value on \(\sigma=1+\delta(\epsilon)\). The earlier warning about absorbing a fixed positive \(\delta\) concerns the quantitative bound, and is fully consistent with this exact line independence.
