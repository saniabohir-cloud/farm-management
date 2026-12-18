import streamlit as st

@st.cache_resource
def get_supabase():
    try:
        url = st.secrets["SUPABASE_URL"]
        key = st.secrets["SUPABASE_KEY"]
        from supabase import create_client
        return create_client(url, key)
    except Exception:
        return None

def fetch_rows(client, table):
    return client.table(table).select("*").order("id", desc=True).execute().data

def insert_row(client, table, row):
    return client.table(table).insert(row).execute()

def delete_row(client, table, row_id):
    return client.table(table).delete().eq("id", row_id).execute()
