#!/usr/bin/env python3
"""Exact accounting for the 8 November scalar continuation.

This program uses fractions.Fraction for every acceptance comparison.
It checks arithmetic and named source-text bindings. It does not establish
the unproved large-label estimate or replay the prior heat certificates.
Only its JSON receipt is written; the source documents are read-only.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import re


TASK_DIR = Path(__file__).resolve().parent
DEFAULT_SOURCE_ROOT = TASK_DIR.parent.parent
HEAT_RELATIVE = Path(
    "audit_work/heat_sources/conditional_d/"
    "Lambda_Probe_Redesign_and_Arithmetic_Proof_Package_2026-10-22/"
    "continuation_20261022d/root_analysis/"
    "REVISED_PROBE_CONDITIONAL_THEOREM.md"
)
ATTACK_RELATIVE = Path("audit_work/dropbox_text/Attack_27_32_20261103.tex")
CHECKS: list[dict[str, object]] = []


def fixed_decimal(integer: int, places: int) -> str:
    sign = "-" if integer < 0 else ""
    digits = str(abs(integer)).zfill(places + 1)
    if places == 0:
        return sign + digits
    return sign + digits[:-places] + "." + digits[-places:]


def rational(value: F, places: int = 40) -> dict[str, object]:
    """Decimal bounds by exact integer division, including negatives."""
    value = F(value)
    scale = 10**places
    scaled_num = value.numerator * scale
    low = scaled_num // value.denominator
    high = -((-scaled_num) // value.denominator)
    low_fraction, high_fraction = F(low, scale), F(high, scale)
    if not low_fraction <= value <= high_fraction:
        raise ArithmeticError("Internal directed-decimal enclosure failed")
    return {
        "exact": str(value),
        "decimal_lower": fixed_decimal(low, places),
        "decimal_upper": fixed_decimal(high, places),
        "decimal_places": places,
        "decimal_bounds_are_exact_rational_enclosures": True,
    }


def eq(name: str, actual: F, expected: F) -> None:
    actual, expected = F(actual), F(expected)
    if actual != expected:
        raise ArithmeticError(f"{name}: {actual} != {expected}")
    CHECKS.append({"name": name, "kind": "exact_equality", "value": str(actual)})


def check(name: str, condition: bool, expression: str) -> None:
    if not condition:
        raise ArithmeticError(f"{name}: failed {expression}")
    CHECKS.append({"name": name, "kind": "exact_condition", "expression": expression})


def require_text(name: str, haystack: str, needle: str) -> None:
    if needle not in haystack:
        raise ValueError(f"Source binding missing: {name}: {needle}")
    CHECKS.append({"name": name, "kind": "source_text_binding", "needle": needle})


def fingerprint(path: Path, root: Path, role: str) -> dict[str, object]:
    content = path.read_bytes()
    try:
        name = str(path.relative_to(root))
    except ValueError:
        name = str(path)
    return {
        "path": name,
        "bytes": len(content),
        "sha256": hashlib.sha256(content).hexdigest(),
        "role": role,
        "modified_by_this_program": False,
    }


def locate_source(explicit: Path | None, candidates: list[Path], *, required: bool) -> Path | None:
    if explicit is not None:
        path = explicit.resolve()
        if not path.is_file():
            raise FileNotFoundError(path)
        return path
    for candidate in candidates:
        if candidate.is_file():
            return candidate.resolve()
    if required:
        raise FileNotFoundError("Required source not found; tried: " + ", ".join(map(str, candidates)))
    return None


def build_receipt(
    source_root: Path,
    heat_source: Path | None = None,
    scalar_source: Path | None = None,
) -> dict[str, object]:
    CHECKS.clear()
    kappa, eta = F(7, 8), F(1, 8)
    h, beta, hard_u = F(31, 32), F(339, 400), F(5, 8)
    gamma = h / 3 - F(1, 6)
    old_scalar = kappa + gamma
    scalar_target = beta + gamma
    scalar_gap = old_scalar - scalar_target
    row_shift = kappa / 2
    row_error = row_shift - F(1, 3)
    normalized_row_error = row_shift - F(2, 3)
    new_pole = F(5, 6) + h * normalized_row_error
    elementary_row_error = F(1, 6)
    elementary_pole = F(5, 6) - h / 6
    folded_base = F(1, 2) + h / 2
    folded_cutoff = 2 * (scalar_target - folded_base)
    h_min = F(7, 2) - 3 * beta
    hard_u_min = (1 - beta) / (2 * eta)
    paid_hard_pole = F(5, 6) + h / 3 - 2 * eta * hard_u
    shortest_hard_pole = F(5, 6) + h / 3 - 2 * eta * hard_u_min
    native_target = 2 * beta - F(4, 3) + 2 * h / 3
    cell_target = native_target + 2 - 2 * h
    physical_error_after_division = 1 - gamma

    eq("harmonic_seed_complement", kappa + eta, F(1))
    eq("physical_multiplier_exponent", gamma, F(5, 32))
    eq("old_complete_scalar_exponent", old_scalar, F(33, 32))
    eq("new_complete_scalar_target", scalar_target, F(803, 800))
    eq("remaining_scalar_gap", scalar_gap, F(11, 400))
    eq("gap_is_the_zero_boundary_gap", scalar_gap, kappa - beta)
    eq("row_contour_real_part_before_small_loss", row_shift, F(7, 16))
    eq("weighted_row_error_exponent", row_error, F(5, 48))
    eq("normalized_weighted_row_error", normalized_row_error, -F(11, 48))
    eq("improved_complete_pole_exponent", new_pole, F(313, 512))
    eq("elementary_row_error_exponent", elementary_row_error, F(1, 6))
    eq("elementary_complete_pole_exponent", elementary_pole, F(43, 64))
    eq("folded_source_base_exponent", folded_base, F(63, 64))
    eq("paid_folded_label_cutoff_exponent", folded_cutoff, F(31, 800))
    eq("folded_sector_exactly_reaches_target", folded_base + folded_cutoff / 2, scalar_target)
    eq("minimum_row_exponent", h_min, F(383, 400))
    eq("minimum_hard_inverse_exponent", hard_u_min, F(61, 100))
    eq("old_hard_inverse_whole_pole_is_paid_at_one", paid_hard_pole, F(1))
    eq("shortest_hard_inverse_pole_reaches_target", shortest_hard_pole, scalar_target)
    eq("retuned_native_energy_target", native_target, F(403, 400))
    eq("retuned_squared_cell_target", cell_target, F(107, 100))
    eq("divided_physical_error_exponent", physical_error_after_division, F(27, 32))
    eq("minimal_row_observation_error_reaches_beta", F(7, 6) - h_min / 3, beta)
    eq("minimal_row_scalar_target", beta + h_min / 3 - F(1, 6), F(1))
    eq("minimal_row_folded_cutoff", 2 * beta - F(4, 3) - h_min / 3, F(17, 400))
    eq("minimal_row_improved_pole", F(5, 6) + h_min * normalized_row_error, F(3929, 6400))

    check("new_pole_is_strictly_below_elementary_pole", new_pole < elementary_pole,
          "313/512 < 43/64")
    check("both_pole_bounds_are_paid", new_pole < scalar_target and elementary_pole < scalar_target,
          "313/512 < 803/800 and 43/64 < 803/800")
    check("physical_error_is_paid", F(1) < scalar_target, "1 < 803/800")
    check("folded_cutoff_is_a_proper_positive_sector", F(0) < folded_cutoff < F(1),
          "0 < 31/800 < 1")
    check("physical_division_error_below_zero_target", physical_error_after_division < beta,
          "27/32 < 339/400")
    check("known_scalar_estimate_still_insufficient", old_scalar > scalar_target,
          "33/32 > 803/800")

    # Sign accounting: L = -P - (C_small + C_large), and
    # a_H Z^gamma S = Re(L) - Re(E). This is not an analytic bound.
    l_coefficients = {"Re_P": F(-1), "Re_C_small": F(-1), "Re_C_large": F(-1)}
    eq("large_scalar_lower_bound_gives_L_upper_orientation", l_coefficients["Re_C_large"], F(-1))
    eq("large_scalar_upper_bound_gives_L_lower_orientation", l_coefficients["Re_C_large"], F(-1))
    total_paid_exponent = max(scalar_target, new_pole, F(1))
    eq("all_paid_errors_fit_the_same_scalar_target", total_paid_exponent, scalar_target)
    eq("positive_physical_division_returns_beta", total_paid_exponent - gamma, beta)

    heat_path = locate_source(
        heat_source,
        [TASK_DIR / "retained_inputs" / "REVISED_PROBE_CONDITIONAL_THEOREM.md", source_root / HEAT_RELATIVE],
        required=True,
    )
    attack_path = locate_source(
        scalar_source,
        [TASK_DIR / "retained_inputs" / "Attack_27_32_20261103.tex", source_root / ATTACK_RELATIVE],
        required=False,
    )
    heat_text = heat_path.read_text(encoding="utf-8")
    compact_heat = re.sub(r"\s+", "", heat_text)
    flat_heat = re.sub(r"\s+", " ", heat_text)

    require_text("prior_heat_input_beta_binding", compact_heat, r"H_\zeta(339/400)")
    require_text("prior_heat_headline_binding", compact_heat,
                 r"\frac{24996883967}{250000000000}")
    require_text("prior_heat_terminal_time_binding", compact_heat, r"\frac{12793}{128000}")
    require_text("prior_heat_terminal_square_binding", compact_heat,
                 r"\frac{3345279816384862204004609}{39614081257132168796771975168}")
    require_text("prior_heat_exact_endpoint_binding", compact_heat,
                 r"\frac{990228592638164973824531588477}{9903520314283042199192993792000}")
    require_text("prior_heat_strict_initial_square_binding", compact_heat,
                 r"\frac{483025000001}{10^{12}}")
    require_text("prior_heat_imported_framework_binding", flat_heat,
                 "physical source identification, finite-head confinement, zero-motion interpretation, and global first-contact and cleanup premises")
    require_text("prior_heat_full_probe_count_binding", flat_heat, "61 rational probe rows")
    require_text("prior_heat_used_probe_count_binding", flat_heat, "first 60 rows")
    if attack_path is not None:
        attack_text = attack_path.read_text(encoding="utf-8")
        compact_attack = re.sub(r"\s+", "", attack_text)
        require_text("source_exact_scalar_sign_binding", compact_attack, r"L_{H,Z}=-P_m-C_m")
        require_text("source_positive_physical_multiplier_binding", compact_attack, r"0<c\lea_H\leC")

    true_halfwidth = 2 * beta - 1
    true_square = true_halfwidth**2
    initial_square = true_square + F(1, 10**12)
    terminal_time = F(12793, 128000)
    terminal_square = F(3345279816384862204004609, 39614081257132168796771975168)
    cleanup = terminal_square / 2
    endpoint = terminal_time + cleanup
    headline = F(24996883967, 250000000000)
    target = F(1, 10)

    eq("heat_initial_halfwidth", true_halfwidth, F(139, 200))
    eq("heat_initial_true_square", true_square, F(19321, 40000))
    eq("heat_strict_startup_square", initial_square, F(483025000001, 10**12))
    eq("heat_exact_endpoint_assembly", endpoint,
       F(990228592638164973824531588477, 9903520314283042199192993792000))
    eq("heat_printed_headline_decimal", headline, F("0.099987535868"))
    check("heat_terminal_square_positive_and_small", F(0) < terminal_square < F(1, 10000),
          "0 < q_e < 1/10000")
    check("heat_terminal_time_before_target", terminal_time < target, "12793/128000 < 1/10")
    check("heat_headline_covers_exact_endpoint", endpoint < headline,
          "t_e + q_e/2 < 24996883967/250000000000")
    check("heat_headline_strictly_below_goal", headline < target, "0.099987535868 < 0.1")
    eq("heat_headline_margin_to_goal", target - headline, F("0.000012464132"))

    values = {
        "kappa": kappa, "eta": eta, "row_exponent_h": h,
        "target_zero_boundary_beta": beta, "old_hard_inverse_exponent_u": hard_u,
        "physical_multiplier_gamma": gamma, "old_scalar_exponent": old_scalar,
        "new_scalar_target": scalar_target, "remaining_scalar_exponent_gap": scalar_gap,
        "row_contour_sigma_without_small_loss": row_shift,
        "weighted_row_error_exponent": row_error,
        "normalized_row_error_exponent": normalized_row_error,
        "complete_pole_exponent": new_pole,
        "elementary_complete_pole_exponent": elementary_pole,
        "folded_source_base_exponent": folded_base,
        "paid_folded_label_cutoff": folded_cutoff,
        "minimum_row_exponent": h_min,
        "minimum_hard_inverse_exponent": hard_u_min,
        "retuned_native_energy_exponent": native_target,
        "retuned_squared_cell_exponent": cell_target,
        "physical_error_exponent_after_division": physical_error_after_division,
        "minimal_row_folded_cutoff": F(17, 400),
        "minimal_row_complete_pole_exponent": F(3929, 6400),
    }
    source_fingerprints = [
        fingerprint(heat_path, source_root, "Retained original conditional heat converter"),
        fingerprint(Path(__file__).resolve(), source_root, "This exact accounting program"),
    ]
    if attack_path is not None:
        source_fingerprints.append(
            fingerprint(attack_path, source_root, "Optional source binding of scalar sign and positive multiplier")
        )

    return {
        "schema": "SCALAR_CONTINUATION_EXACT_ACCOUNTING_V1",
        "status": "PASS_EXACT_ACCOUNTING_ONLY",
        "audit_date": "2026-11-08",
        "audit_timezone": "Australia/Melbourne",
        "executed_at_utc": datetime.now(timezone.utc).isoformat(),
        "arithmetic_backend": "Python standard-library fractions.Fraction and exact integer division",
        "binary_floating_point_used_for_acceptance": False,
        "check_count": len(CHECKS),
        "checks": CHECKS,
        "portable_inputs": {
            "required": "Only REVISED_PROBE_CONDITIONAL_THEOREM.md; use --heat-source or sibling retained_inputs/",
            "optional": "Attack_27_32_20261103.tex, used only for two additional source-text bindings",
            "scalar_sign_and_positive_multiplier_text_bound": attack_path is not None,
            "scalar_identities_are_retained_assumptions_even_without_optional_text": True,
            "prior_json_interval_or_FLINT_payload_required": False,
        },
        "exponents": {name: rational(value) for name, value in values.items()},
        "one_sided_large_label_implication": {
            "exact_decomposition": "C_total = C_fold_small + C_fold_large; L = -P - C_total",
            "small_sector": "Ne <= Z^(31/800)",
            "small_sector_absolute_bound": "O_epsilon(Z^(803/800+epsilon))",
            "remaining_sector": "Ne > Z^(31/800), with the exact complete folded coefficient and original holes/profiles",
            "missing_lower_bound": "Re C_fold_large >= -C_epsilon Z^(803/800+epsilon)",
            "lower_bound_orientation": "Re C_large lower -> Re C_total lower -> Re L upper -> S_U upper",
            "alternative_upper_bound_orientation": "Re C_large upper -> Re C_total upper -> Re L lower -> S_U lower",
            "error_exponents": {
                "small_folded_sector": str(scalar_target),
                "new_complete_pole": str(new_pole),
                "physical_approximation": "1",
            },
            "positive_divisor_required": "a_H >= c > 0 uniformly; retain a_H exactly in any signed primitive",
            "quantifier": "For every epsilon > 0, with finite constants, for all sufficiently large real Z",
            "no_dyadic_only_or_finite_scale_substitution": True,
            "detector_retained_inputs": [
                "Exact physical and complete-source identities for the same inverse, holes and profiles",
                "Fixed real smooth annular profile with Mellin transform nonzero on Re s > 0",
                "Exact Mellin identity with holomorphic nonvanishing Euler correction",
                "No positive-real zeros of zeta_K for K = Q(sqrt(-3))",
                "Landau positivity transfer applied to an eventually nonnegative Mellin tail",
                "Dedekind nonvanishing implies ordinary-zeta nonvanishing via zeta_K = zeta L(chi_-3)",
            ],
            "conclusion_if_missing_bound_is_proved": "H_K(339/400), hence H_zeta(339/400), then the retained conditional heat converter",
            "missing_large_label_bound_proved_by_this_program": False,
        },
        "retained_heat_converter": {
            "input": "H_zeta(339/400) plus the retained redesigned-comparison physical/global framework",
            "output": "Lambda <= 0.099987535868 < 0.1",
            "initial_halfwidth": rational(true_halfwidth),
            "initial_true_square": rational(true_square),
            "strict_initial_square": rational(initial_square),
            "terminal_time": rational(terminal_time),
            "terminal_square": rational(terminal_square),
            "cleanup_cost": rational(cleanup),
            "exact_endpoint": rational(endpoint, places=60),
            "headline_upper_bound": rational(headline),
            "headline_minus_exact_endpoint": rational(headline - endpoint, places=60),
            "one_tenth_minus_headline": rational(target - headline),
            "stated_probe_rows": 61,
            "stated_used_probe_rows": 60,
            "stated_comparison_arcs": 12793,
            "source_location": source_fingerprints[0]["path"],
            "source_sections": [
                "Section 1: Precise implication and its scope",
                "Sections 2-4: complete source domain, finite head, charges and whole-strip geometry",
                "Section 5: Directed comparison and startup, equations (14)-(17)",
            ],
            "retained_assumptions": [
                "Ordinary H_zeta(339/400) gives the initial heat strip through the stated H_0 normalization",
                "Complete physical source identification, both native branches/cutoffs/activations, and error licences",
                "Licensed probe heights, translations, full time cells and exterior coordinate domain",
                "Complete signed kernel inequality, whole-other-zero strip, and full own-pair response",
                "Finite-height confinement and source wall, with the correct thermal and height ranges",
                "Paired zero motion, positive-time real-tail confinement, global simple/multiple first-contact argument",
                "Strict positive-time startup and correctly oriented time-row joins/upward endpoint rounding",
                "Directed source/geometry/comparison certificates retained as historical inputs",
                "Ordinary de Bruijn strip contraction for the complete q_e/2 cleanup cost",
            ],
            "exact_final_assembly_recomputed": True,
            "prior_interval_enclosures_recomputed": False,
            "prior_geometry_certificates_replayed": False,
            "prior_12793_arcs_replayed": False,
            "historical_physical_or_literature_proofs_reproved": False,
        },
        "scope": {
            "proves_new_large_label_source_bound": False,
            "proves_new_zero_free_half_plane": False,
            "proves_unconditional_lambda_below_one_tenth": False,
            "recomputes_exact_exponent_and_endpoint_accounting": True,
            "verifies_source_text_identity_for_prior_converter": True,
            "analytic_results_are_not_certified_by_arithmetic_checks": True,
        },
        "sources": source_fingerprints,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", type=Path, default=DEFAULT_SOURCE_ROOT)
    parser.add_argument("--heat-source", type=Path,
                        help="Explicit unchanged prior heat theorem; otherwise prefer sibling retained_inputs/")
    parser.add_argument("--scalar-source", type=Path,
                        help="Optional Attack TeX for two additional source-text bindings")
    parser.add_argument("--output", type=Path, default=TASK_DIR / "continuation_accounting_receipt.json")
    args = parser.parse_args()
    receipt = build_receipt(args.source_root.resolve(), args.heat_source, args.scalar_source)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(f"PASS: {receipt['check_count']} exact arithmetic/source-binding checks")
    print("Pole exponent: 313/512; folded paid cutoff: 31/800; scalar target: 803/800")
    endpoint = receipt["retained_heat_converter"]["exact_endpoint"]
    print(f"Prior heat endpoint: {endpoint['exact']}")
    print("Scope: accounting only; large-label estimate unproved; historical certificates not rerun")
    print(f"Receipt: {args.output.resolve()}")


if __name__ == "__main__":
    main()
