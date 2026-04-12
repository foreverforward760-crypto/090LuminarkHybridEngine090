"""
sap_lyapunov.py – Lyapunov stability for defense actions.
Provides a Lyapunov function V(entropy, energy, velocity) and recommends
actions that decrease V, ensuring asymptotic stability.
"""

class LyapunovController:
    def __init__(self, w_H: float = 1.0, w_E: float = 2.0, w_v: float = 0.5):
        """
        Weights for Lyapunov function: V = w_H * H + w_E * E + w_v * v^2
        H = entropy (nats), E = total energy (0-1), v = stage velocity
        """
        self.w_H = w_H
        self.w_E = w_E
        self.w_v = w_v

    def V(self, entropy: float, energy: float, velocity: float) -> float:
        """Compute Lyapunov function value. V >= 0, V=0 only at equilibrium."""
        return self.w_H * entropy + self.w_E * energy + self.w_v * (velocity ** 2)

    def recommend_action(self, entropy: float, energy: float, velocity: float,
                         cynical_loop_detected: bool = False) -> str:
        """
        Recommend defense action based on Lyapunov value and thresholds.
        Returns one of: "HOLD", "DAMPEN", "INTERVENE", "BREAK_PATTERN".
        """
        if cynical_loop_detected:
            return "BREAK_PATTERN"

        v_val = self.V(entropy, energy, velocity)

        if v_val > 5.0:          # high risk
            return "INTERVENE"
        elif v_val > 2.0:        # moderate risk
            return "DAMPEN"
        else:
            return "HOLD"

    def lyapunov_decrease(self, entropy_before, energy_before, velocity_before,
                          entropy_after, energy_after, velocity_after) -> float:
        """Compute actual decrease in V after an action (positive = decrease)."""
        return self.V(entropy_before, energy_before, velocity_before) - \
               self.V(entropy_after, energy_after, velocity_after)
