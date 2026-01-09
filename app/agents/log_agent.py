from app.guardrails.wrapper import guarded
from app.db.supabase import supabase

@guarded
def log_agent(state):
    data = supabase.table("health_logs").select("*").limit(1).execute()
    state["logs"] = data.data
    state["response"] = f"Last recorded values: {data.data}"
    return state
