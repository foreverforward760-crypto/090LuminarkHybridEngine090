"""
tests/test_sap_energy.py
Full test suite for luminark/sap_energy.py

Covers:
  • VESSEL_OF_GROUNDING_TRAP_AMPLIFIER canonical value
  • Stage 8 dual-chamber (Chamber A: Illusion of Arrival / Chamber B: Illusion of Permanence)
  • Stage 8 TrapScore amplification math
  • Stage 8 Exit Watch trigger
  • Stage 8 Gratitude Mechanism (gratitude_resonance_available)
  • Stage 8 deprecated term guard (FALSE_HELL / FALSE_HEAVEN must never appear)
  • Stage 5 three-outcome bifurcation (ADVANCE / RETREAT / FREEZE)
  • Stage 5 boundary conditions
  • Stage 9 dissolution trigger
  • Input validation

© 2026 Richard L. Stanfield / Meridian Axiom Alignment Technologies LLC
"""
import pytest
from luminark.sap_energy import (
    SAPEnergy,
    SAPEnergyResult,
    Stage8TrapResult,
    Stage8Chamber,
    Stage5Bifurcation,
    Stage9Action,
    VESSEL_OF_GROUNDING_TRAP_AMPLIFIER,
    VESSEL_OF_GROUNDING_CHAMBER_A,
    VESSEL_OF_GROUNDING_CHAMBER_B,
    VESSEL_OF_GROUNDING_CONSTRUCT,
    DYNAMO_OF_WILL_ADVANCE_THRESHOLD,
    DYNAMO_OF_WILL_RETREAT_THRESHOLD,
)

# ─── Canonical Constant Tests ─────────────────────────────────────────────────

class TestCanonicalConstants:
    def test_trap_amplifier_exact_value(self):
        """VESSEL_OF_GROUNDING_TRAP_AMPLIFIER must be exactly 1.45."""
        assert VESSEL_OF_GROUNDING_TRAP_AMPLIFIER == 1.45

    def test_chamber_a_canonical_name(self):
        assert VESSEL_OF_GROUNDING_CHAMBER_A == "Illusion of Arrival"

    def test_chamber_b_canonical_name(self):
        assert VESSEL_OF_GROUNDING_CHAMBER_B == "Illusion of Permanence"

    def test_construct_canonical_name(self):
        assert VESSEL_OF_GROUNDING_CONSTRUCT == "Stage 8 Dual-Chamber Trap"

    def test_stage5_advance_threshold(self):
        assert DYNAMO_OF_WILL_ADVANCE_THRESHOLD == 65.0

    def test_stage5_retreat_threshold(self):
        assert DYNAMO_OF_WILL_RETREAT_THRESHOLD == 35.0


# ─── Input Validation ─────────────────────────────────────────────────────────

class TestInputValidation:
    def test_rejects_short_nsdt(self):
        with pytest.raises(ValueError, match="5 elements"):
            SAPEnergy.compute(stage=8, nsdt=[50.0, 50.0, 50.0])

    def test_rejects_long_nsdt(self):
        with pytest.raises(ValueError, match="5 elements"):
            SAPEnergy.compute(stage=8, nsdt=[50.0] * 7)

    def test_rejects_value_above_100(self):
        with pytest.raises(ValueError, match="range"):
            SAPEnergy.compute(stage=8, nsdt=[50.0, 150.0, 50.0, 50.0, 50.0])

    def test_rejects_value_below_0(self):
        with pytest.raises(ValueError, match="range"):
            SAPEnergy.compute(stage=8, nsdt=[-1.0, 50.0, 50.0, 50.0, 50.0])

    def test_accepts_boundary_values(self):
        """0.0 and 100.0 must be valid NSDT values."""
        result = SAPEnergy.compute(stage=8, nsdt=[0.0, 0.0, 0.0, 100.0, 0.0])
        assert result.stage == 8


# ─── Stage 8 Dual-Chamber Trap ───────────────────────────────────────────────

class TestStage8DualChamberTrap:

    def test_returns_stage8_result(self):
        result = SAPEnergy.compute(stage=8, nsdt=[60.0, 70.0, 30.0, 75.0, 40.0])
        assert result.stage == 8
        assert result.stage8_trap is not None
        assert result.stage5_bifurcation is None

    def test_amplifier_math_exact(self):
        """amplified = raw × 1.45 to within floating point."""
        result = SAPEnergy.compute(stage=8, nsdt=[60.0, 50.0, 50.0, 80.0, 20.0])
        trap = result.stage8_trap
        assert abs(trap.amplified_trap_score - trap.raw_trap_score * 1.45) < 0.01

    def test_chamber_a_illusion_of_arrival(self):
        """High S, low T → stability_advantage > tension_dominance → Chamber A."""
        # S=85, T=30, C=20 → stability_advantage=65, tension_dominance=10 → Chamber A
        result = SAPEnergy.compute(stage=8, nsdt=[50.0, 85.0, 30.0, 30.0, 20.0])
        trap = result.stage8_trap
        assert trap.active_chamber == Stage8Chamber.CHAMBER_A
        assert trap.chamber_label == "Illusion of Arrival"

    def test_chamber_b_illusion_of_permanence(self):
        """High T, low S → tension_dominance > stability_advantage → Chamber B."""
        # S=30, T=85, C=20 → stability_advantage=10, tension_dominance=65 → Chamber B
        result = SAPEnergy.compute(stage=8, nsdt=[50.0, 30.0, 30.0, 85.0, 20.0])
        trap = result.stage8_trap
        assert trap.active_chamber == Stage8Chamber.CHAMBER_B
        assert trap.chamber_label == "Illusion of Permanence"

    def test_no_deprecated_terms_in_output(self):
        """FALSE_HELL, FALSE_HEAVEN, False Hell, False Heaven must never appear."""
        deprecated = [
            "FALSE_HELL", "FALSE_HEAVEN", "False Hell", "False Heaven",
            "F-HELL", "PRIMA_MATERIA",
        ]
        result = SAPEnergy.compute(stage=8, nsdt=[60.0, 50.0, 50.0, 75.0, 35.0])
        trap = result.stage8_trap
        check_fields = [trap.chamber_label, trap.recommended_action]
        for term in deprecated:
            for field_val in check_fields:
                assert term not in field_val, (
                    f"Deprecated term '{term}' found in Stage 8 output: {field_val}"
                )

    def test_exit_watch_triggers_when_amplified_above_80(self):
        """Very high T, very low C → amplified TrapScore > 80 → exit_watch = True."""
        result = SAPEnergy.compute(stage=8, nsdt=[50.0, 30.0, 20.0, 95.0, 5.0])
        assert result.stage8_trap.exit_watch is True

    def test_exit_watch_false_when_score_low(self):
        result = SAPEnergy.compute(stage=8, nsdt=[50.0, 80.0, 70.0, 20.0, 85.0])
        assert result.stage8_trap.exit_watch is False

    def test_gratitude_resonance_when_s_t_within_20(self):
        """When |S − T| ≤ 20, Gratitude Mechanism is available."""
        # S=55, T=65 → |S-T|=10 ≤ 20 → gratitude_resonance_available = True
        result = SAPEnergy.compute(stage=8, nsdt=[50.0, 55.0, 40.0, 65.0, 40.0])
        assert result.stage8_trap.gratitude_resonance_available is True

    def test_gratitude_resonance_unavailable_when_spread_large(self):
        """When |S − T| > 20, Gratitude Mechanism is not available."""
        # S=20, T=85 → |S-T|=65 > 20 → gratitude_resonance_available = False
        result = SAPEnergy.compute(stage=8, nsdt=[50.0, 20.0, 30.0, 85.0, 30.0])
        assert result.stage8_trap.gratitude_resonance_available is False

    def test_tension_gradient_range(self):
        """Tension gradient must be in [−1.0, +1.0]."""
        for s, t in [(10.0, 90.0), (90.0, 10.0), (50.0, 50.0)]:
            result = SAPEnergy.compute(stage=8, nsdt=[50.0, s, 50.0, t, 50.0])
            g = result.stage8_trap.tension_gradient
            assert -1.0 <= g <= 1.0


# ─── Stage 5 Bifurcation ──────────────────────────────────────────────────────

class TestStage5Bifurcation:

    def test_returns_stage5_result(self):
        result = SAPEnergy.compute(stage=5, nsdt=[50.0]*5)
        assert result.stage == 5
        assert result.stage5_bifurcation is not None
        assert result.stage8_trap is None

    def test_advance_when_coherence_high(self):
        # C=80 ≥ 65.0 → ADVANCE
        result = SAPEnergy.compute(stage=5, nsdt=[50.0, 60.0, 55.0, 40.0, 80.0])
        bif = result.stage5_bifurcation
        assert bif.bifurcation == Stage5Bifurcation.ADVANCE
        assert bif.arc_direction == "ascending"

    def test_retreat_when_coherence_low(self):
        # C=20 ≤ 35.0 → RETREAT
        result = SAPEnergy.compute(stage=5, nsdt=[50.0, 40.0, 55.0, 60.0, 20.0])
        bif = result.stage5_bifurcation
        assert bif.bifurcation == Stage5Bifurcation.RETREAT
        assert bif.arc_direction == "descending"

    def test_freeze_when_coherence_mid(self):
        # C=50 in (35, 65) → FREEZE
        result = SAPEnergy.compute(stage=5, nsdt=[50.0, 50.0, 50.0, 50.0, 50.0])
        bif = result.stage5_bifurcation
        assert bif.bifurcation == Stage5Bifurcation.FREEZE
        assert bif.arc_direction == "frozen"

    def test_advance_at_exact_threshold(self):
        # C=65.0 exactly → ADVANCE
        result = SAPEnergy.compute(stage=5, nsdt=[50.0, 50.0, 50.0, 50.0, 65.0])
        assert result.stage5_bifurcation.bifurcation == Stage5Bifurcation.ADVANCE

    def test_retreat_at_exact_threshold(self):
        # C=35.0 exactly → RETREAT
        result = SAPEnergy.compute(stage=5, nsdt=[50.0, 50.0, 50.0, 50.0, 35.0])
        assert result.stage5_bifurcation.bifurcation == Stage5Bifurcation.RETREAT

    def test_backward_doorway_in_retreat_action(self):
        """Backward doorway must be named in RETREAT recommended action."""
        result = SAPEnergy.compute(stage=5, nsdt=[50.0, 40.0, 55.0, 60.0, 20.0])
        assert "backward doorway" in result.stage5_bifurcation.recommended_action.lower()

    def test_middle_path_gateway_in_advance_action(self):
        result = SAPEnergy.compute(stage=5, nsdt=[50.0, 60.0, 55.0, 40.0, 80.0])
        assert "middle path gateway" in result.stage5_bifurcation.recommended_action.lower()


# ─── Stage 9 Dissolution ──────────────────────────────────────────────────────

class TestStage9Dissolution:

    def test_dissolve_when_all_conditions_met(self):
        # C=96, D=85, T=15 → all three conditions → DISSOLVE_TO_PLENARA
        result = SAPEnergy.compute(stage=9, nsdt=[50.0, 80.0, 85.0, 15.0, 96.0])
        assert result.stage9_action == Stage9Action.DISSOLVE_TO_PLENARA

    def test_harrowing_hold_when_coherence_insufficient(self):
        # C=70 < 95 → HARROWING_HOLD
        result = SAPEnergy.compute(stage=9, nsdt=[50.0, 60.0, 85.0, 15.0, 70.0])
        assert result.stage9_action == Stage9Action.HARROWING_HOLD

    def test_harrowing_hold_when_tension_too_high(self):
        # T=50 > 20 → HARROWING_HOLD even if C and D qualify
        result = SAPEnergy.compute(stage=9, nsdt=[50.0, 60.0, 85.0, 50.0, 96.0])
        assert result.stage9_action == Stage9Action.HARROWING_HOLD

    def test_harrowing_hold_when_adaptability_insufficient(self):
        # D=50 < 80 → HARROWING_HOLD
        result = SAPEnergy.compute(stage=9, nsdt=[50.0, 60.0, 50.0, 15.0, 96.0])
        assert result.stage9_action == Stage9Action.HARROWING_HOLD


# ─── Non-Special Stages ───────────────────────────────────────────────────────

class TestNonSpecialStages:

    @pytest.mark.parametrize("stage", [0, 1, 2, 3, 4, 6, 7])
    def test_standard_stages_return_energy_note(self, stage):
        result = SAPEnergy.compute(stage=stage, nsdt=[50.0] * 5)
        assert result.stage8_trap is None
        assert result.stage5_bifurcation is None
        assert result.stage9_action is None
        assert len(result.energy_note) > 0

    @pytest.mark.parametrize("stage", [0, 1, 2, 3, 4, 6, 7])
    def test_standard_stages_correct_stage_number(self, stage):
        result = SAPEnergy.compute(stage=stage, nsdt=[50.0] * 5)
        assert result.stage == stage
