from .pii import redact_pii
from .clinical import validate_clinical
from .bias import bias_scan

def guarded(agent_fn):
    def wrapper(state):
        state["user_input"] = redact_pii(state["user_input"])
        state = agent_fn(state)
        state["response"] = validate_clinical(state["response"])

        if bias_scan(state["response"]):
            state["response"] = "Guidance adjusted to be inclusive and neutral."

        return state
    return wrapper
