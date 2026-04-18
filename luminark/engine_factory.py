"""
Engine Factory - Unified instantiation layer for all four SAP builds.
Provides named presets and a single create() method for downstream consumers.
"""

from dataclasses import dataclass
from typing import Literal, Any, Optional, Dict

@dataclass
class EngineConfig:
    """Configuration for any SAP engine instance."""
    build: Literal["overwatch", "kairos", "defense", "unified"]
    allow_regression: bool = False
    temperature: float = 0.5
    beta: float = 0.8
    gamma: float = 1.0
    delta: float = 1.0
    preset_name: str = "default"


class EngineFactory:
    """Factory for creating SAP engine instances with consistent interface."""

    PRESETS: Dict[str, EngineConfig] = {
        "industrial_strict": EngineConfig(
            build="overwatch",
            temperature=0.4,
            beta=0.8,
            allow_regression=False,
            preset_name="industrial_strict"
        ),
        "therapeutic_kairos": EngineConfig(
            build="kairos",
            temperature=0.7,
            beta=0.6,
            allow_regression=True,
            preset_name="therapeutic_kairos"
        ),
        "high_safety": EngineConfig(
            build="defense",
            beta=1.2,
            gamma=1.5,
            preset_name="high_safety"
        ),
        "exploratory": EngineConfig(
            build="unified",
            temperature=0.9,
            allow_regression=True,
            preset_name="exploratory"
        ),
    }

    @staticmethod
    def create(config: Optional[EngineConfig] = None, preset: str = "industrial_strict") -> Any:
        """
        Factory method to instantiate any SAP engine build.

        Args:
            config: Full EngineConfig object (overrides preset)
            preset: Named preset from PRESETS dictionary

        Returns:
            Instantiated engine object with .analyze() method
        """
        if config is None:
            config = EngineFactory.PRESETS.get(preset, EngineFactory.PRESETS["industrial_strict"])

        if config.build == "overwatch":
            try:
                from build1_overwatch_strict.nsdt_engine_v6 import OverwatchEngine
                return OverwatchEngine(
                    temperature=config.temperature,
                    beta=config.beta
                )
            except ImportError as e:
                raise ImportError(
                    "Overwatch build not found. Ensure build1_overwatch_strict/ is in PYTHONPATH."
                ) from e

        elif config.build == "kairos":
            try:
                from build2_kairos.kairos_engine import KairosEngine
                return KairosEngine(
                    temperature=config.temperature,
                    beta=config.beta,
                    allow_regression=config.allow_regression
                )
            except ImportError as e:
                raise ImportError(
                    "Kairos build not found. Ensure build2_kairos/ is in PYTHONPATH."
                ) from e

        elif config.build == "defense":
            try:
                from build3_active_defense.nsdt_engine_v7 import ActiveDefenseEngine
                return ActiveDefenseEngine(
                    beta=config.beta,
                    gamma=config.gamma
                )
            except ImportError as e:
                raise ImportError(
                    "Active Defense build not found. Ensure build3_active_defense/ is in PYTHONPATH."
                ) from e

        elif config.build == "unified":
            try:
                from nsdt_engine_v8 import NSDataTEngineV8
                return NSDataTEngineV8(
                    beta=config.beta,
                    gamma=config.gamma,
                    delta=config.delta
                )
            except ImportError as e:
                raise ImportError(
                    "Unified build not found. Ensure nsdt_engine_v8.py is in PYTHONPATH."
                ) from e

        raise ValueError(f"Unknown build: {config.build}")


# Backward compatibility alias
create_engine = EngineFactory.create
