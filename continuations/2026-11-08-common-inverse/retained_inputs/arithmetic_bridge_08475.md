# Retuning the existing signed scalar supplier to the retained sub-0.1 heat threshold

Date: 8 November 2026, Australia/Melbourne. This is a new audit deduction from explicitly retained source identities. It proves a sufficient implication and checks its exact exponent price. It does **not** prove the new scalar inequality, a stronger zero-free half-plane, or an unconditional bound below 0.1.

## 1. Sources and assumptions

The exact source is `audit_work/dropbox_text/Attack_27_32_20261103.tex`, especially Sections 1–4 and 8, equations labelled `eq:geometry`, `eq:profile`, `eq:Mellin`, `eq:physical`, `eq:PC`, `eq:Pscalar`, `eq:Cscalar`, `eq:open`, and `eq:gap`.

Keep the *existing* geometry and profiles:

\[
H=Z^{31/32},\qquad
S_U(Z)=\sum_q\mu_K(q)\vartheta(q)U(Nq/Z),\qquad
K=\mathbb Q(\sqrt{-3}),
\]

where the source's fixed real smooth annular profile \(U\) has \(\widehat U(s)\ne0\) for \(\Re s>0\), and \(V(x)=x^{1/6}U(x)\). All ideals, good-prime restrictions, Gauss conventions and character zeros are the original ones.

Retain the source's audited physical identity with its full analytic dependencies:

\[
L(Z)=a_H Z^{5/32} S_U(Z)+E(Z),\qquad
0<c\le a_H\le C,
\tag{1}
\]

and, for every \(\epsilon>0\), \(E(Z)=O_\epsilon(Z^{1+\epsilon})\), for all sufficiently large real \(Z\). This follows from its displayed \(O_\epsilon((HZ)^\epsilon Z)\) after choosing the input loss smaller. The exact \(a_H\) is real and positive. It is not replaced by a constant inside a signed integral.

The exact scalar completion in that source is

\[
L=-P_m-C_m.
\tag{2}
\]

Two source constructions are available:

* The common hard inverse \(m=m_{Z^{5/8}}\), which is the same coefficient vector across physical rows and satisfies \(|P_m|\ll_\epsilon Z^{1+\epsilon}\) under the retained \(H_K(7/8)\) harmonic seed.
* The source's explicit row-dependent pole-cancelling inverse, supported on ideal norms \(O(\sqrt Z\log Z)\), for which \(P_m=0\) exactly. Its coefficients must remain those constructed in the source. A source-mean theorem requiring one common coefficient vector across \(h\) does not automatically apply to this choice.

**Preferred statement for the next arithmetic estimate:** use the common hard inverse \(m_U=\mu_K\mathbf1_{Nn\le U}\), \(U=Z^{5/8}\), in (7) below. Its entire pole is already paid. This preserves one coefficient vector across physical rows, the eligibility condition used by several retained source means. The row-dependent pole-cancelling inverse is an optional second version, not a prerequisite for the new target.

The present deduction applies to either construction. The signed continuous source must be the \(C_m\) belonging to the selected construction; component estimates from different inverses cannot be spliced.

The separate heat converter used below is the *retained conditional statement* in the direct source `audit_work/heat_sources/conditional_d/Lambda_Probe_Redesign_and_Arithmetic_Proof_Package_2026-10-22/continuation_20261022d/root_analysis/REVISED_PROBE_CONDITIONAL_THEOREM.md`, especially lines 5–46 and 227–276. The parent heat audit independently checked this package and its exact replay. The later summaries `audit_work/extracted/broad_dropbox_review_20261107/broad_review/arithmetic/COVARIANCE_TARGET_0615.md` and `operators/energy_operator_threshold.md` record the same threshold:

\[
H_\zeta(339/400)+\mathsf P_{\rm heat}
\ \Longrightarrow\
\Lambda\le0.099987535868<0.1.
\tag{3}
\]

Here \(\mathsf P_{\rm heat}\) denotes the full physical and global comparison premises of the October 22 redesigned comparison. This note does not audit or reprove those premises. In particular it does not substitute the different 28 October review-edition-3 tables used for the old \(27/32\) calculation in `Attack_27_32_20261103.tex`.

## 2. General fixed-geometry lemma

**Lemma.** Let \(\beta\ge27/32\). Assume (1)–(2), and either \(P_m=0\) or \(|P_m|\ll_\epsilon Z^{1+\epsilon}\) for every \(\epsilon>0\). If, for every \(\epsilon>0\), there are finite constants \(C_\epsilon,Z_\epsilon\) such that

\[
\Re C_m(Z^{31/32},Z)\ge
-C_\epsilon Z^{\beta+5/32+\epsilon}
\qquad (Z\ge Z_\epsilon),
\tag{4}
\]

then \(\zeta_K(s)\ne0\) for \(\Re s>\beta\), and hence \(H_\zeta(\beta)\). The reversed one-sided inequality is also sufficient. All scales in (4) are real; a dyadic-only theorem needs a valid uniform profile-dilation extension.

**Proof.** Taking real parts of (1)–(2), applying (4), and using the permitted pole and approximation bounds gives, after allocating the small losses,

\[
a_H Z^{5/32}S_U(Z)
\le C_\epsilon Z^{\beta+5/32+\epsilon}
   + O_\epsilon(Z^{1+\epsilon}).
\]

Division by the positive \(a_H Z^{5/32}\), with \(a_H\ge c>0\), yields

\[
S_U(Z)\le C'_\epsilon Z^{\beta+\epsilon}
           +O_\epsilon(Z^{27/32+\epsilon})
\ll_\epsilon Z^{\beta+\epsilon}.
\tag{5}
\]

The reversed inequality in (4) gives the corresponding lower bound in (5).

The source's exact Mellin identity is

\[
\int_0^\infty S_U(Z)Z^{-s}\,\frac{dZ}{Z}
=\widehat U(s)\frac{\mathcal H(s)}{\zeta_K(s)}
\qquad(\Re s>1),
\tag{6}
\]

where \(\mathcal H\) is holomorphic and nonvanishing for \(\Re s>0\). The reciprocal \(1/\zeta_K\) is holomorphic at every positive real point: for \(0<s<1\), \(\zeta(s)<0\) by the alternating eta representation, while

\[
L(s,\chi_{-3})=
\sum_{n\ge0}\bigl((3n+1)^{-s}-(3n+2)^{-s}\bigr)>0;
\]

at \(s=1\) the reciprocal has a zero, and for \(s>1\) the Euler products are nonzero.

For any \(a>\beta\), choose the loss in (5) smaller than \(a-\beta\), so that \(S_U(Z)\le C_a Z^a\). The function \(g(Z)=C_a Z^a-S_U(Z)\) is eventually nonnegative. It is polynomially bounded and its Mellin transform, using (6), is meromorphic and holomorphic near every real \(s>a\). Landau's positivity argument forces its Mellin abscissa of convergence to be at most \(a\): otherwise the convergence abscissa would be a real singularity. Explicitly, at a real point just to the right of that abscissa, the Taylor coefficients after alternating derivatives are nonnegative integral moments; a holomorphic extension across the abscissa and monotone convergence would extend the integral farther left, a contradiction. Thus the transform of \(S_U\) is holomorphic on \(\Re s>a\).

Neither \(\widehat U\) nor \(\mathcal H\) vanishes there. A zero of \(\zeta_K\) with real part greater than \(a\) would therefore give a pole in (6), a contradiction. Letting \(a\downarrow\beta\) proves nonvanishing for \(\Re s>\beta\). The lower-bound case applies the same argument to \(-S_U\). Finally \(\zeta_K(s)=\zeta(s)L(s,\chi_{-3})\), with the latter factor holomorphic in the relevant half-plane, transfers nonvanishing to ordinary \(\zeta\). QED for the implication.

This proof does not change any physical profile, row/column geometry, inverse identity, or heat certificate. It only weakens the arithmetic target to the half-plane actually sufficient for the separately retained converter.

## 3. The exact less demanding target

Set \(\beta=339/400\). Then

\[
\beta+5/32=803/800=1.00375,
\qquad
\frac{33}{32}-\frac{803}{800}
=\frac{11}{400}=0.0275.
\]

Therefore the new sufficient scalar supplier is

\[
\boxed{
\Re C_m(Z^{31/32},Z)
\ge-C_\epsilon Z^{803/800+\epsilon}
\quad\text{for every }\epsilon>0\text{ and all sufficiently large real }Z.
}
\tag{7}
\]

The source's existing \(7/8\) bound is only \(|C_m|\ll_\epsilon Z^{33/32+\epsilon}\). Its remaining scalar exponent gap is **11/400**, rather than the **1/32** needed for the stricter \(27/32\) target. The audit has relaxed the requested scalar saving by \(3/800=0.00375\), or 12% of the former exponent gap. It has not obtained that remaining saving.

The safety target used in the \(0.615\) covariance note is \(\beta=6779/8000\). Keeping exactly the same scalar geometry gives

\[
\beta+5/32=8029/8000,
\qquad
33/32-8029/8000=221/8000.
\tag{8}
\]

This would retain the same \(1/8000\) margin in the zero-free boundary below \(339/400\).

The agreement with the selected-operator and Riesz-energy diagnostics is exact:

\[
7/8-339/400=11/400,
\qquad 2(7/8-339/400)=11/200=0.055.
\]

The scalar and operator norm prices are linear in the zero boundary; the corresponding squared-energy prices double them. These are the same numerical change in a zero boundary, not independent savings that can be added. Their arithmetic objects are not identical: this Eisenstein scalar supplier implies \(H_K(\beta)\), hence also nonvanishing for \(L(s,\chi_{-3})\), whereas the ordinary Riesz/selected-operator criteria only demand \(H_\zeta(\beta)\). No converse coefficient transfer from the ordinary criterion to the Eisenstein one is claimed.

The existing complete ordinary moment can also be retargeted without changing its old cutoffs. In `project_sources/28-Moment_19_Completion_and_Arithmetic_Target.tex`, the proved difference between the complete fixed-profile prime sum and \(Q_X=\mathcal R_X^\circ+\mathcal S_X^\circ\) is at exponent \(34/43<339/400\). Consequently the weaker all-scale bound

\[
\int_X^{2X}|Q_X(x)|^2\,dx
\ll_\epsilon X^{539/200+\epsilon},
\qquad 539/200=1+2(339/400),
\tag{9}
\]

would already supply the ordinary half-plane needed by (3). The old \(111/43\) moment target remains the sufficient target for the more ambitious \(34/43\) half-plane. Its label `(19)` denotes an equation, not a nineteenth moment. The one-core finite-prime replacement and the later smaller signed core may likewise be used at the weaker exponent because their proved errors are already below it. This does not estimate any of those cores.

For the complete native energy at the unchanged \(H=Z^{31/32}\), the retained physical observation in `project_sources/32-Half_Plane_Joint_Progress.tex` gives

\[
\mathcal E\ge cZ^{-11/16}|S_U(Z)|^2-C_\epsilon Z^{1+\epsilon}.
\]

Thus \(\mathcal E\ll_\epsilon Z^{403/400+\epsilon}\), with \(403/400=2(339/400)-11/16\), would also suffice. In the source's exact diagonal-plus-small-gcd decomposition, it is sufficient to bound the complete signed small-gcd covariance by \(Z^{403/400+\epsilon}\) instead of \(Z^{1+\epsilon}\). This is a relaxed sufficient full-energy route; the one-sided scalar route need not control its orthogonal remainder.

## 4. A better published seed changes the price, not the conclusion

If the separately verified stronger Hecke/Dedekind seed is \(H_K(\kappa)\), then the same fixed physical observation gives

\[
|C_m|\ll_\epsilon Z^{\kappa+5/32+\epsilon}
\]

for the exact pole-cancelling inverse, and also for the common hard inverse when its pole remains paid. The missing scalar saving for (7) is simply \(\kappa-339/400\).

The parent audit located Liu v2's value approximately \(\kappa=0.874957019420098946\). If its exact theorem is retained with the required scope, the gap becomes approximately \(0.027457019420098946\). This is only about \(0.000042980579901054\) smaller than the price from \(7/8\). A decimal approximation is not used here as an exact rational premise, and no heat endpoint is recomputed from it.

The older local small-core appendix instead used \(2186169/2500000=0.8744676\), a different and stronger project-relative seed. Its provenance must be separately established before any decimal table depending on it is promoted. The main small-core sector theorem does not need that seed; it uses only \(7/8\).

## 5. Limits and recommended consumer

The common hard inverse already pays the entire pole at \(Z^{1+\epsilon}\), below the new \(Z^{803/800+\epsilon}\) supplier scale. It consequently offers a coherent target with one coefficient vector across rows. The row-dependent exact pole cancellation is a legitimate alternative representation, but does not itself save a power: when \(P_m=0\), its complete continuous scalar is exactly \(-L\), independent of how the cancelling inverse was represented.

No theorem for the separate squarefree principal covariance, the completed Kubota remainder, or a positive source mean has been shown here to bound (7). The required source remains the complete signed scalar with its actual coefficients, original holes, reflected/complementary pieces, and common profiles. The new result is the precise retuned implication, conditional on the source identities and, for the final numerical payoff, on (3).
