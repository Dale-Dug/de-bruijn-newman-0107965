# Post 108: common inverse and remaining signed source

Prepared for Dale James Raymond, 8 November 2026 (Australia/Melbourne), with AI assistance.

## Result and proof status

This package continues the signed physical scalar route towards **Lambda < 0.1**. It establishes new deductions **under the explicitly retained analytic inputs**:

- A rational inverse common to all physical rows and independent of the row scale, row profile and spectral height, supported on ideal norms O(sqrt(Z)).
- Exact reconstruction on every original annular ideal, including nonsquarefree ideals.
- Cancellation of the averaged form with local weight theta2(p) = Np/(Np+2).
- A bound for the **complete physical pole** of Z^(313/512 + epsilon) at H = Z^(31/32). The elementary row-count fallback is Z^(43/64 + epsilon).
- Preservation of the shifted harmonic rows and the specifically identified rational-cell continuous-source interface.
- A complete bound of Z^(803/800 + epsilon) for the folded continuous sector with surviving label Ne <= Z^(31/800), including all original inverse products.
- An alternative common inverse that cancels the full aggregate pole exactly, at the cost of depending on the row weights.

**The required bound on the remaining large-label signed integral is unproved.** The retained complete scalar bound remains Z^(33/32 + epsilon), with missing exponent 11/400. This package does not establish a stronger zero-free half-plane or an unconditional bound below 0.1.

The one-sided remaining estimate would supply H_K(339/400), hence H_zeta(339/400). The separately retained October 22 heat converter, with its full physical/global premises, then gives Lambda <= 0.099987535868 < 0.1.

## Start here

- **Raymond_Common_Inverse_and_Signed_Source_20261108.pdf**: consolidated proofs, precise assumptions, complete remaining integral and verification scope.
- **Raymond_Common_Inverse_and_Signed_Source_20261108.tex**: editable source.
- **PROOF_STATUS.json**: machine-readable separation of established deductions, retained premises and open obligations.
- **SOURCE_REGISTER.json**: provenance, unchanged source hashes, exact source locators and baseline identity.
- **notes/**: detailed construction, direct scalar argument, independent scale/contour review and final interface review.
- **receipts/** and **logs/**: exact finite replay evidence.

The prior corpus audit is preserved unchanged as a ZIP under retained_inputs/. It contains its complete PDF/TeX, source inventory, audit notes and earlier replay evidence. Its presence is not a claim that those historical producers were rerun again in this continuation.

## Reproduce the finite checks

Python 3.10 or later and the standard library are sufficient:

    python verify_bundle.py

The verifier first checks every manifest hash. It then copies only the required scripts and retained source texts into a temporary directory and runs both checkers there, preserving this package unchanged. The new receipts are compared with the packaged receipts after excluding their execution timestamps.

The algebra checker verifies both quadratic matrices, exact cancellation, 44 shifted-row identities, the new local density identity, exact exponent arithmetic, and all-ideal reconstruction on 319 actual good Eisenstein ideals of norms 800 through 1599, including 43 nonsquarefree ideals. The test keeps prime ideals of equal norm distinct. At its deliberately small test scale the correction coefficients are not claimed bounded by one; eventual boundedness is proved in the mathematical text.

The accounting checker makes 57 exact rational and source-text binding checks when both retained texts are supplied. It reassembles the prior heat endpoint and checks every exponent and the sign accounting of the sufficient implication. It does not rerun the historical interval certificates, 12,793 comparison arcs, analytic source theorems, or formalisation.

The checkers can also be run separately:

    python check_common_inverse_algebra.py
    python continuation_accounting.py --source-root . --heat-source retained_inputs/REVISED_PROBE_CONDITIONAL_THEOREM.md --scalar-source retained_inputs/Attack_27_32_20261103.tex --output continuation_accounting_receipt.json

Direct runs write a receipt beside the checker or to the requested output. Use verify_bundle.py to leave the archived files unchanged.

To rebuild the report with a standard TeX Live installation:

    pdflatex -interaction=nonstopmode -halt-on-error Raymond_Common_Inverse_and_Signed_Source_20261108.tex

Repeat until references and the contents page stabilise. The delivered PDF was rendered and visually inspected.

## Continue from the exact remaining integral

Use the explicit rational inverse in the report's equation for c,d and the exact folded coefficient D_m(e,h;s). Prove a one-sided bound at exponent 803/800 for the coherent integral over Ne > Z^(31/800), keeping the actual G(eh) psi_h(eh,s) correlation, its hole h, the fixed row/Mellin profiles and every original inverse product.

The target is for every positive epsilon and all sufficiently large **real** scales. For a quantitative estimate choose sigma = 1 + delta(epsilon) close enough to one and fixed before the scale grows. The component-level contour proof establishes that the large-label integral is the same quantity on every permissible line.

Do not combine the pole from one inverse with the continuous source from another. The identity C_m - C_n = P_n - P_m makes the bookkeeping explicit. A small pole is not a complete scalar saving. The small-label sector is already paid and should not be counted as new progress a second time.

## Provenance and preservation

The preceding pinned research baseline is commit **4ba185268c7705cc570fb628bf91b463a68d5ca2** in Dale-Dug/de-bruijn-newman-0107965, on the 7 November strip-and-force continuation. This new package is intended for the separate research branch:

    continuation/2026-11-08-common-inverse

No Planat-provided manuscript or certificate is used as a new mathematical premise. Raymond-owned retained source texts remain unchanged. Primary external source identities and bounds are used with the exact scope recorded in the report and reviews; they are not replaced by finite numerical tests.
