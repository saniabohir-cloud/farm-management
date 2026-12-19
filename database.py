import streamlit as st

@st.cache_resource
def get_supabase():
    """Create a Supabase client for use after authenticated access is enabled."""
    try:
        from supabase import create_client
        url = st.secrets["SUPABASE_URL"]
        key = st.secrets["SUPABASE_KEY"]
        return create_client(url, key)
    except Exception:
        return None

def fetch_rows(client, table):
    return (
        client.table(table)
        .select("*")
        .order("id", desc=True)
        .execute()
        .data
    )

def insert_row(client, table, row):
    return client.table(table).insert(row).execute()

def delete_row(client, table, row_id):
    return client.table(table).delete().eq("id", row_id).execute()
