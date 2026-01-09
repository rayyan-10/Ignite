from app.db.supabase import supabase
from app.db.encryption import encrypt_dict

def store_summary(summary: str):
    supabase.table("conversation_summaries").insert(
        encrypt_dict({"summary": summary})
    ).execute()
