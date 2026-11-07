# Revised probes: a weaker starting strip suffices for a sub-0.1 comparison

22 October 2026. Continuation d of Dale James Raymond's research corpus.

## 1. Precise implication and its scope

Write $H_\zeta(\sigma)$ for ordinary-zeta nonvanishing in
$\operatorname{Re}s>\sigma$. Retain the physical source identification,
finite-head confinement, zero-motion interpretation, and global
first-contact and cleanup premises used by the preceding comparison.
Under these premises the new rational probe schedule gives

\[
\boxed{H_\zeta(339/400)\ \Longrightarrow\
\Lambda\le\frac{24996883967}{250000000000}
=0.099987535868<0.1.}
\tag{1}
\]

The exact endpoint before the final decimal ceiling is

\[
T_*=
\frac{990228592638164973824531588477}
{9903520314283042199192993792000}.
\tag{2}
\]

This is an improvement of the *conditional input needed* for a sub-0.1
comparison. It does not establish $H_\zeta(339/400)$, improve the retained
ceiling under $H_\zeta(7/8)$, or prove RH. The new source and geometry are
not simply attached to the old schedule: the signed probes and their
admissible contact-height caps are changed and checked afresh.

The predecessor required $H_\zeta(84403/100000)$ for its accepted
$0.099999912441$ endpoint. Since

\[
\frac{339}{400}-\frac{84403}{100000}
=\frac{347}{100000}=0.00347,
\]

the new half-plane assumption is weaker. The allowed initial zero height
in the heat-function coordinate increases from $0.68806$ to $139/200=0.695$.
The finite global physical premises remain explicit imported premises;
finite rational replay does not establish their analytic interpretation.

## 2. Declared finite objects

The new plan contains 61 rational probe rows on the original time partition.
The accepted flow uses the first 60 rows and stops before $t=0.1$.
On row $i$, let $[t_i^-,t_i^+]$ be its time interval and let

\[
\mathcal P_i=\{(h_{ij},v_{ij},a_{ij})\}_j
\]

be its actual heights, symmetric translations and signed weights. Every
height is one of that time row's seven previously certified native heights.
Every $|v_{ij}|\le39/20$, all weights are exact rationals, and the full signed
mass $M_i=\sum_j a_{ij}$ is positive. Rationalisation is paid using the exact
total variation, including any tiny excess over the numerical search's
variation target. No floating optimiser output is an acceptance premise.

The common source domain is

\[
x\ge X_0=6000000185827,\quad
0\le t\le19/125,\quad N_0=690988,\quad K=4096.
\]

Every time-height row obeys the inherited guard

\[
\frac{1+h_{ij}-1/100}{2}
+\frac{t_i^-}{8}\frac{2689}{100}>\frac54.
\tag{3}
\]

The source uses all $K-1=4095$ labels $2\le n\le4096$. The global native
remainder is retained through the complete per-node bounds, so this finite
filter does not truncate the physical function.

## 3. Complete new source inequality

Put

\[
c_0=\tfrac12\log N_0,\qquad
b_t(n)=e^{t\log^2n/4},\qquad
d_t(n)=(\log n)b_t(n)
-\sum_{\substack{k\mid n\\2\le k<n}}d_t(k)b_t(n/k).
\tag{4}
\]

These are formal Dirichlet coefficients; no convergent infinite
heat-weighted Dirichlet series is asserted. The retained coefficient
differential identity gives $d_t(n)\ge0$ and monotonicity in $t$.
For the new probe define the *complete signed filter*

\[
F_i(n)=\sum_j a_{ij}n^{-h_{ij}/2}
\cos\!\left(\tfrac12v_{ij}\log n\right).
\tag{5}
\]

The new finite endpoint budgets are

\[
A_{i,k}=
\frac12\sum_{n=2}^{4096}
d_{t_i^+}(n)n^{-1/2-t_{i,k}c_0}|F_i(n)|,
\qquad (t_{i,0},t_{i,1})=(t_i^-,t_i^+).
\tag{6}
\]

Crucially, the coefficient in **both** endpoint sums is
$d_{t_i^+}(n)$. The lower endpoint is not computed using $d_{t_i^-}(n)$.
For fixed $n$, $n^{-tc_0}$ is convex in $t$. Combining that convexity with
$0\le d_t(n)\le d_{t_i^+}(n)$ gives the valid chord majorant

\[
\frac12\sum_{n=2}^{4096}d_t(n)n^{-1/2-tc_0}|F_i(n)|
\le(1-\theta)A_{i,0}+\theta A_{i,1},\qquad
\theta=\frac{t-t_i^-}{t_i^+-t_i^-}.
\tag{7}
\]

Let $E_i(h)$ be the previously reconstructed complete global analytic-plus-
physical native charge at height $h$. The exact source allowance is

\[
E_i^{\rm new}=
\sum_j|a_{ij}|E_i(h_{ij})
+8\cdot10^{-12}\sum_j|a_{ij}|.
\tag{8}
\]

This is the general signed-weight statement of the preceding native-node
theorem. The last term is the complete common-coordinate allowance; it is
not replaced by a fixed $10^{-9}$ unless the variation bound licensing that
replacement is separately checked. No old shared-filter envelope, composite
credit, or angular credit is reused after the weights change.

The complete physical probe source therefore satisfies

\[
\boxed{\mathcal S_i(t,x)\ge
B_i(t):=M_ic_0-E_i^{\rm new}
-(1-\theta)A_{i,0}-\theta A_{i,1}.}
\tag{9}
\]

The inequalities in (9) hold uniformly over the inherited global source
domain. Their derivation uses the same common finite model and physical
approximation as the predecessor. The new work recomputes (4)-(8) for every
new weight; it does not pretend to regenerate all historical native
transcendental primitives from scratch.

There are directed 192- and 256-bit constructions with reversed orders.
The independent source consumer additionally reconstructs the finite sums at
384 bits using a divisor-list recurrence, checks all row guards, reconstructs
the 469 inherited native nodes, and checks input identities. These are
computer-assisted real/complex arithmetic calculations, not Lean proofs.

## 4. Complete new geometry and exact own pair

For $h>|b|$, write

\[
K_h(d,b)=\frac{h-b}{d^2+(h-b)^2}
+\frac{h+b}{d^2+(h+b)^2},
\quad
R_i(d,b)=\frac12\sum_j a_{ij}
\{K_{h_{ij}}(d+v_{ij},b)+K_{h_{ij}}(d-v_{ij},b)\}.
\]

For every row's declared cap $0\le q\le Q_i$, exact rational polynomial
certificates establish

\[
R_i(d,\sqrt q)\le\frac4{d^2+4q}\qquad(d\in\mathbb R),
\quad h_{ij}^2>Q_i.
\tag{10}
\]

The separately proved strip-Poisson identity extends (10) to every other
zero with $|b|\le\sqrt q$:

\[
R_i(d,b)\le\frac2{\sqrt q}K_{\sqrt q}(d,b).
\tag{11}
\]

Thus the whole other-zero strip remains included, even when the allowed
contact caps are reduced. The exact full signed own contribution is

\[
O_i(q)=\sum_j
\frac{2a_{ij}h_{ij}(h_{ij}^2+v_{ij}^2-q)}
{(h_{ij}^2+v_{ij}^2-q)^2+4v_{ij}^2q}.
\tag{12}
\]

Every aggregate $O_i$ is nondecreasing on $[0,Q_i]$. Both (10) and this
aggregate derivative inequality are proved by clearing positive denominators,
compactifying $d^2\in[0,\infty)$, and exact integer Bernstein subdivision.
The whole 61-row family requires 650 accepted boundary leaves, maximum
subdivision depth 5, and 61 own-pair intervals. An independent algebra
consumer checks the general kernel identities with symbolic indeterminates,
the basis conversion, subdivision and negative controls. No sampled mesh is
used to establish continuum positivity.

Under the retained paired zero-motion theorem, (9)-(12) give at a first
whole-strip contact

\[
\boxed{q'\le-2-2q\{B_i(t)-O_i(q)\}.}
\tag{13}
\]

Selecting a different probe on a later time cell adds no derivative of the
probe parameters: (13) is an instantaneous comparison at the contact. The
comparison curve, its joins and its allowed caps are nevertheless checked
at every step.

## 5. Directed comparison and startup

$H_\zeta(339/400)$ puts the initial heat-function zero heights within
$|y|\le139/200$. Start the comparison at

\[
q_{\rm init}=\left(\frac{139}{200}\right)^2+10^{-12}
=\frac{483025000001}{10^{12}}.
\tag{14}
\]

Each step has $\Delta t\le1/128000$. The source lower bound increases along
each row because the endpoint budget decreases; the comparison height
decreases; and $O_i$ is nondecreasing. Therefore the inward coefficient on a
whole step is bounded below using its initial time and upper initial height.
The producer rounds a positive rate $r$ down from
$2(B_i(t)-O_i(q))-10^{-12}$ and rounds the next height up from

\[
(q+2/r)e^{-r\Delta t}-2/r.
\tag{15}
\]

The producer bounds the exponential by its even alternating Taylor
polynomial of degree 12. The independent consumer uses the reciprocal of
the positive degree-20 Taylor sum for $e^{r\Delta t}$. It checks every
inequality in (15), all cap margins, row ownership, source evaluation,
own-pair subtraction, joins and downward steps.

The source begins at positive time $\tau=10^{-14}$. The inherited universal
heat-strip inequality and the initial cushion give a strict startup gap:

\[
10^{-12}-r_0q_{\rm init}\tau>\tfrac12\,10^{-12}.
\tag{16}
\]

The exact calculation has 12,793 steps and ends at

\[
t_e=\frac{12793}{128000},\qquad
q_e=\frac{3345279816384862204004609}
{39614081257132168796771975168}<10^{-4}.
\tag{17}
\]

Applying the retained cleanup inequality adds $q_e/2$ to $t_e$, giving (2).
The final ceiling in (1) exceeds (2) and remains strictly below $1/10$.
The startup, confinement and cleanup interpretations are the same analytic
premises as in the preceding physical comparison.

## 6. What changes in the arithmetic target

In the retained principal short-row route,

\[
H=D^r,\qquad \sigma(r)=\tfrac12+\tfrac{5r}{12}.
\tag{18}
\]

The new sufficient choice is consequently

\[
\boxed{r=\frac{417}{500}=0.834,\qquad
\sigma(r)=\frac{339}{400}=0.8475.}
\tag{19}
\]

The exact returned complete unequal-norm source is

\[
\mathcal S_{\xi,\ne}(D,H)
=\frac1D\sum_{v\ne0}\Phi(Nv/H)
\{|A_{\eta,v}(D)|^2-\Delta_{\eta,v}(D)\}.
\tag{20}
\]

Actual ideal Möbius coefficients, conductor zeros, and residual rational-
norm coprimality are retained by the complete resummation in (20). The
required *upper* estimate at (19) is still unproved. If it is formulated on
the exact middle range, the separately paid exterior hypotheses must be
retained. The preceding signed lower bound supplies no missing upper saving.

For comparison:

| Quantity | Preceding target | New sufficient target |
|:--|--:|--:|
| Ordinary-zeta half-plane input | $0.84403$ | $0.8475$ |
| Short-row exponent $r$ | $0.825672$ | $0.834$ |
| Sixth-power mask exponent $r/6$ | $0.137612$ | $0.139$ |
| Retained complete-source exponent $(5+r)/6$ | $0.970945333\ldots$ | $0.972333333\ldots$ |
| Remaining power saving $(5+r)/6-r$ | $0.145273333\ldots$ | $83/600=0.138333333\ldots$ |

The required power saving is reduced by exactly $347/50000=0.00694$, about
4.78% of the earlier gap. This is a quantified improvement of the sufficient
arithmetic burden. It does not constitute that arithmetic power saving.

The new exact mask-projection theorem shows that even optimally fitting all
mask information except one allowed prime leaves the necessary residual
target

\[
\mathcal R_{\mathfrak p}(D,D^{139/1000})
\ll_\varepsilon D^{917/500+\varepsilon}.
\tag{21}
\]

For the declared Mellin-nonvanishing profile, this is equivalent to the
fixed principal ideal-Möbius exponent $339/400$, and hence to the
corresponding principal Dedekind-zeta half-plane condition. That condition
implies the ordinary-zeta input in (1); the converse from ordinary zeta
alone is not asserted. A fixed-prime or scalar predictor therefore does not
remove the central unknown estimate.

## 7. Why this is outside the old fixed-schedule obstruction

The preceding exact optimistic barrier set all nonnegative finite and native
charges to zero while retaining the *old* probes and their full signed own
pair. It showed that that fixed schedule, with initial $q=9/16$, could not
certify a cleanup by $0.1$ using those debit reductions alone. The present
construction changes both the probe geometry and the conditional initial
height. It neither contradicts that obstruction nor converts it into a
lower bound on the actual de Bruijn-Newman constant.

At the new comparison's row starts, illustrative values of the certified
source-minus-own coefficient are:

| Time | Retained probes | New probes | Increase |
|--:|--:|--:|--:|
| $0$ | $6.2057163654$ | $6.3585370622$ | $0.1528206968$ |
| $0.05$ | $8.1448912155$ | $8.3082391598$ | $0.1633479442$ |
| $0.075$ | $9.4292914419$ | $9.5802519276$ | $0.1509604857$ |
| $0.09875$ | $10.8408295876$ | $10.9546333432$ | $0.1138037556$ |

These decimals describe exact rational comparisons at the specified points.
The global conclusion uses the complete directed flow, not interpolation of
this small table.

## 8. Compatibility with the retained local contact-current theorem

The new comparison is also covered by the preceding robust contact-current
certificate on its late portion. An exact domain consumer checks all 2,553
new arcs beginning at $t=0.08$, as well as the final cleanup, against

\[
0<q\le1/16,\qquad
0.08\le t\le0.1,\qquad
r\le24+150(t-0.08).
\]

The quantitative conclusion is $J_U>y^4$ in that theorem's real-type $U$
normalisation. The physical current equals $|A_{\rm sc}|^2J_U$ and therefore
has the same positive sign. This retains every actual native term, every
permitted terminal-prime phase perturbation and the complete value-error
allowance of that theorem.

The horizontal domain remains only
$|x-6000000189299|\le1.9$. This is a checked compatibility statement for a
new comparison curve, not a larger horizontal coverage theorem or an
additional numerical credit in (1). The separate spectral-factor obstruction
has its own checked height envelope; the next section supplies a distinct
bridge into that region without identifying the old and new trajectories.

## 9. Where the new trajectory enters the continuous band obstruction

The continuous spectral-factor theorem uses the lower envelope

\[
q_-(t)=\max\{0,Q_0-(2+27Q_0)(t-2/25)\},\qquad
Q_0=\frac{62117097105513176443749}{1208925819614629174706176}.
\]

The new trajectory begins below this envelope at $t=0.08$, so its full late
interval cannot be imported from the old-flow bridge. A separate independent
exact consumer proves that it enters the certified region at the stored node

\[
t_s=\frac{2683}{32000}=0.08384375.
\]

At that node the exact positive clearance is

\[
Q(t_s)-q_-(t_s)=
\frac{23629425225481899577897}{198070406285660843983859875840}>0.
\]

All 2,061 subsequent arcs have $0<r<27$, $0<Q\le Q_0$, positive exact
endpoints and outward endpoint resets. Thus $Q'\ge-2-27Q_0$ on each arc.
The difference from the affine lower envelope is nondecreasing while that
envelope is positive, and the nonnegative resets preserve the inequality.
The final rate-zero cleanup has the same property. After the envelope
vanishes, positivity of $Q$ suffices directly.

Consequently the continuous $6\log2$ spectral-factor obstruction applies to
the new comparison from $t_s$ to its terminal zero, at positive contact
heights. The first stored qualifying node is recorded; no claim about the
earliest continuous crossing inside the preceding arc is made. The separate
consumer checks 14,496 exact conditions, including the full source/receipt
bindings, all arc inequalities and terminal cleanup.

This transfers a limitation of that particular necessary contact constraint
to the new trajectory. It neither improves nor weakens the accepted endpoint
in (1), and it does not assert that a physical contact exists there.
