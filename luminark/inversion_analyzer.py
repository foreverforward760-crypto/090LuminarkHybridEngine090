"""
Inversion Analyzer - Core stage detection and trap identification.
Integrates recalibration and dissolution logic.
"""

from .sap_types import NSDTVector, SAPStage, SystemState
from .recalibration import RecalibrationEngine
from .dissolution import DissolutionEngine

class InversionAnalyzer:
    @staticmethod
    def compute_stage(nsdt: NSDTVector, allow_recalibration: bool = True) -> SystemState:
        p_score = nsdt.physical_score()
        c_score = nsdt.conscious_score()

        # Stage determination logic
        if nsdt.coherence >= 95 and nsdt.adaptability >= 80:
            stage = SAPStage.RELEASE
        elif p_score >= 70 and c_score < 60:
            stage = SAPStage.FOUNDATION if nsdt.stability > nsdt.tension else SAPStage.INTEGRATION
        elif p_score < 50 and c_score >= 70:
            stage = SAPStage.NAVIGATION if nsdt.complexity < 40 else SAPStage.THRESHOLD
        elif p_score >= 60 and c_score >= 60:
            stage = SAPStage.UNITY
        else:
            stage = SAPStage.ANALYSIS

        is_trap = False
        trap_reason = ""
        if stage == SAPStage.UNITY and nsdt.adaptability < 30:
            is_trap = True
            trap_reason = "Denying inversion: claiming stability in both domains"

        state = SystemState(
            stage=stage,
            nsdt=nsdt,
            is_trap=is_trap,
            trap_reason=trap_reason,
            recommended_action=InversionAnalyzer._recommend_action(stage, is_trap, nsdt),
            unified_field_value=InversionAnalyzer._unified_field(nsdt)
        )

        # Apply recalibration if enabled and applicable
        if allow_recalibration:
            should_recal, reason = RecalibrationEngine.should_recalibrate(state)
            if should_recal:
                state = RecalibrationEngine.apply_recalibration(state)

        # Check for dissolution (Stage 9 -> 0)
        should_diss, reason = DissolutionEngine.should_dissolve(state)
        if should_diss:
            state = DissolutionEngine.dissolve(state)

        return state

    @staticmethod
    def _recommend_action(stage: SAPStage, is_trap: bool, nsdt: NSDTVector) -> str:
        if is_trap:
            return "INTERVENE: Trap Detected"
        if stage == SAPStage.THRESHOLD and nsdt.tension > 80:
            return "PIVOT: Consider Graceful Regression or Prepare for Crisis"
        if stage == SAPStage.INTEGRATION:
            return "WARNING: Unsustainable Peak State"
        if stage == SAPStage.RELEASE:
            return "RELEASE: System ready for dissolution"
        return "HOLD: Monitor"

    @staticmethod
    def _unified_field(nsdt: NSDTVector) -> float:
        G = nsdt.stability / 100.0
        P = nsdt.adaptability / 100.0
        E = nsdt.tension / 100.0
        L = nsdt.coherence / 100.0
        return (0.25 * G) + (0.30 * P) + (0.20 * E) + (0.25 * L)
