from functools import wraps
from app.guardrails.pii import PIIRedactor
from app.guardrails.clinical import ClinicalValidator
from app.guardrails.bias import BiasMitigator
from app.state.schema import AgentState


def guarded(fn):
    """
    Decorator for agent *methods*.
    Handles self + state correctly.
    """

    @wraps(fn)
    def wrapper(self, state: AgentState) -> AgentState:
        # --- Pre-processing ---
        if "user_input" in state and state["user_input"]:
            state["user_input"] = PIIRedactor.redact(state["user_input"])

        # --- Agent execution ---
        result = fn(self, state)

        if not isinstance(result, dict):
            raise TypeError(
                f"Agent method must return dict (AgentState), got {type(result)}"
            )

        # --- Post-processing ---
        if result.get("response"):
            try:
                text = ClinicalValidator.validate(result["response"])
                text = BiasMitigator.sanitize(text)
                result["response"] = text
            except ValueError as exc:
                result["response"] = str(exc)

        return result

    return wrapper
