import streamlit as st
from datetime import date
from database import get_supabase, fetch_rows, insert_row, delete_row

st.set_page_config(
    page_title="Smart Farm",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded",
)

try:
    from styles import load_css
    load_css()
except Exception:
    pass

# Login is intentionally postponed. Until authentication is implemented,
# use session-only demo data. Do NOT expose the tables with public RLS policies.
USE_SUPABASE_WITH_AUTH = False

st.session_state.setdefault("crops_local", [
    {"id": "local-1", "name": "Wheat", "area_acres": 5.0,
     "status": "Growing", "planting_date": str(date.today())},
    {"id": "local-2", "name": "Rice", "area_acres": 3.0,
     "status": "Growing", "planting_date": str(date.today())},
])
st.session_state.setdefault("workers_local", [
    {"id": "local-1", "name": "Farm Supervisor",
     "role": "Supervisor", "phone": ""},
    {"id": "local-2", "name": "Field Worker",
     "role": "Field worker", "phone": ""},
])
st.session_state.setdefault("records_local", [])
st.session_state.setdefault("investigations_local", [])
st.session_state.setdefault("chat_local", [])

# Authentication is being added later, so Supabase writes stay disabled.
# This avoids exposing authenticated-only tables through an anonymous key.
supabase = get_supabase() if USE_SUPABASE_WITH_AUTH else None
db_mode = "Local demo mode · login not enabled yet"

def load_data(table, local_key):
    if supabase:
        try:
            return fetch_rows(supabase, table)
        except Exception as exc:
            st.warning(f"Could not load {table}: {exc}")
    return st.session_state[local_key]

def save_row(table, local_key, row):
    if supabase:
        try:
            insert_row(supabase, table, row)
            st.success("Saved to Supabase.")
            return True
        except Exception as exc:
            st.error(f"Could not save to Supabase: {exc}")
            return False
    items = st.session_state[local_key]
    items.insert(0, {"id": f"local-{len(items)+1}", **row})
    st.success("Saved for this session only. Data may reset when the app restarts.")
    return True

def delete_local_or_db(table, local_key, row_id):
    if supabase and not str(row_id).startswith("local-"):
        try:
            delete_row(supabase, table, row_id)
            return True
        except Exception as exc:
            st.error(f"Delete failed: {exc}")
            return False
    st.session_state[local_key] = [
        row for row in st.session_state[local_key]
        if str(row.get("id")) != str(row_id)
    ]
    return True

def get_crops():
    return load_data("crops", "crops_local")

def get_workers():
    return load_data("workers", "workers_local")

def get_records():
    return load_data("farm_records", "records_local")

def get_investigations():
    return load_data("investigations", "investigations_local")

def page_header(eyebrow, title, subtitle):
    st.markdown(
        f"<div class='eyebrow'>{eyebrow}</div>"
        f"<h1>{title}</h1><p class='subhead'>{subtitle}</p>",
        unsafe_allow_html=True,
    )

def ask_gemini(question, context):
    """Call Gemini using the API key stored in Streamlit Secrets."""
    api_key = st.secrets.get("GEMINI_API_KEY", "")
    model = st.secrets.get("GEMINI_MODEL", "gemini-2.5-flash")
    if not api_key:
        return "Gemini is not configured yet. Add GEMINI_API_KEY to Streamlit Secrets."
    try:
        from google import genai
        client = genai.Client(api_key=api_key)
        prompt = f"""
You are Smart Farm's agricultural support assistant.
Give practical, cautious, easy-to-understand advice.
Do not claim certainty when diagnosing plant diseases. Ask for more
details or photos when needed. Do not recommend pesticide dosage.
Encourage confirmation from a local agricultural extension officer
before chemical treatment.

Farm information:
{context}

Farmer's question:
{question}
"""
        response = client.models.generate_content(
            model=model,
            contents=prompt,
        )
        return response.text or "Gemini returned an empty response."
    except Exception as exc:
        return f"Gemini request failed: {exc}"

with st.sidebar:
    st.markdown(
        "<div class='brand'><span class='brand-icon'>✳</span>"
        "<div><b>SMART FARM</b><small>MANAGEMENT SYSTEM</small></div></div>",
        unsafe_allow_html=True,
    )
    st.markdown("<div class='side-caption'>WORKSPACE</div>", unsafe_allow_html=True)
    page = st.radio(
        "Navigation",
        ["Dashboard", "Farm Management", "Problem Investigation",
         "AI Farm Assistant", "Reports"],
        label_visibility="collapsed",
        format_func=lambda x: {
            "Dashboard": "▦  Dashboard",
            "Farm Management": "♧  Farm Management",
            "Problem Investigation": "⌕  Problem Investigation",
            "AI Farm Assistant": "✳  AI Farm Assistant",
            "Reports": "▤  Reports",
        }[x],
    )
    st.markdown("---")
    st.markdown(
        f"<div class='connection'><span class='dot'></span>{db_mode}</div>",
        unsafe_allow_html=True,
    )
    st.caption("Smart Farm · Version 1.1")
    st.caption("Demo data is session-only until login is enabled.")

if page == "Dashboard":
    crops, workers, records, investigations = (
        get_crops(), get_workers(), get_records(), get_investigations()
    )
    page_header(
        "OVERVIEW", "Farm dashboard",
        "A clear view of your farm operations and agricultural investigations.",
    )
    st.markdown("""
    <div class="hero">
      <div><div class="gold-label">SMART FARMING, MADE SIMPLE</div>
      <h2>Manage your farm.<br>Grow your future.</h2>
      <p>Track daily operations, organize farm data and investigate crop problems in one place.</p></div>
      <div class="hero-mark">✳</div>
    </div>""", unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    for col, label, value, note in [
        (c1, "REGISTERED CROPS", len(crops), "Crop records"),
        (c2, "FARM WORKERS", len(workers), "Worker records"),
        (c3, "FARM ACTIVITIES", len(records), "Saved entries"),
        (c4, "INVESTIGATIONS", len(investigations), "Problem reports"),
    ]:
        with col:
            st.markdown(
                f"<div class='metric-card'><div class='metric-label'>{label}</div>"
                f"<div class='metric-value'>{value}</div>"
                f"<div class='metric-note'>{note}</div></div>",
                unsafe_allow_html=True,
            )
    left, right = st.columns([1.25, 1])
    with left:
        st.markdown("<div class='section-title'>Crop overview</div>", unsafe_allow_html=True)
        if crops:
            st.dataframe(
                [{"Crop": r.get("name", ""),
                  "Area (acres)": r.get("area_acres", 0),
                  "Status": r.get("status", "")} for r in crops],
                use_container_width=True, hide_index=True,
            )
        else:
            st.info("No crops added yet. Open Farm Management to register your first crop.")
    with right:
        st.markdown("<div class='section-title'>Your workspace</div>", unsafe_allow_html=True)
        st.markdown(
            "<div class='feature-card'><b>♧ &nbsp; Farm Management</b>"
            "<p>Manage operations, crops, workers and farm records.</p></div>"
            "<div class='feature-card'><b>⌕ &nbsp; Problem Investigation</b>"
            "<p>Record symptoms, review possible causes and plan next steps.</p></div>"
            "<div class='feature-card'><b>✳ &nbsp; AI Farm Assistant</b>"
            "<p>Ask Gemini questions using your farm's current demo data.</p></div>",
            unsafe_allow_html=True,
        )

elif page == "Farm Management":
    page_header(
        "OPERATIONS", "Farm management",
        "Manage farm operations, track crops and workers, and record farm data.",
    )
    tab1, tab2, tab3 = st.tabs(["Crop tracking", "Worker tracking", "Farm records"])
    with tab1:
        st.markdown("<div class='section-title'>Add a crop</div>", unsafe_allow_html=True)
        with st.form("crop_form", clear_on_submit=True):
            a, b, c = st.columns([1.2, 1, 1])
            name = a.text_input("Crop name", placeholder="e.g. Wheat")
            area = b.number_input("Area (acres)", min_value=0.0, step=0.5)
            status = c.selectbox("Status", ["Planned", "Growing", "Needs attention", "Harvested"])
            planting = st.date_input("Planting date", value=date.today())
            submitted = st.form_submit_button("＋ Add crop", use_container_width=True)
            if submitted:
                if not name.strip() or area <= 0:
                    st.error("Enter a crop name and an area greater than zero.")
                else:
                    save_row("crops", "crops_local", {
                        "name": name.strip(), "area_acres": area,
                        "status": status, "planting_date": str(planting),
                    })
        crops = get_crops()
        st.markdown("<div class='section-title'>Registered crops</div>", unsafe_allow_html=True)
        if crops:
            st.dataframe(
                [{"Crop": r.get("name"), "Area (acres)": r.get("area_acres"),
                  "Status": r.get("status"), "Planting date": r.get("planting_date")}
                 for r in crops],
                use_container_width=True, hide_index=True,
            )
            options = {
                f"{r.get('name')} · {r.get('area_acres')} acres · ID {r.get('id')}": r.get("id")
                for r in crops
            }
            chosen = st.selectbox("Remove a crop", list(options), key="remove_crop")
            if st.button("Remove selected crop"):
                if delete_local_or_db("crops", "crops_local", options[chosen]):
                    st.success("Crop removed.")
                    st.rerun()
        else:
            st.info("No crop records yet.")

    with tab2:
        st.markdown("<div class='section-title'>Register a worker</div>", unsafe_allow_html=True)
        with st.form("worker_form", clear_on_submit=True):
            name = st.text_input("Worker name", placeholder="Full name")
            role = st.selectbox(
                "Role", ["Farm owner", "Supervisor", "Field worker", "Equipment operator", "Other"]
            )
            phone = st.text_input("Phone (optional)", placeholder="Contact number")
            submitted = st.form_submit_button("＋ Add worker", use_container_width=True)
            if submitted:
                if not name.strip():
                    st.error("Enter the worker's name.")
                else:
                    save_row("workers", "workers_local", {
                        "name": name.strip(), "role": role, "phone": phone.strip()
                    })
        workers = get_workers()
        st.markdown("<div class='section-title'>Farm team</div>", unsafe_allow_html=True)
        if workers:
            st.dataframe(
                [{"Name": r.get("name"), "Role": r.get("role"),
                  "Phone": r.get("phone", "")} for r in workers],
                use_container_width=True, hide_index=True,
            )
            options = {
                f"{r.get('name')} · {r.get('role')} · ID {r.get('id')}": r.get("id")
                for r in workers
            }
            chosen = st.selectbox("Remove a worker", list(options), key="remove_worker")
            if st.button("Remove selected worker"):
                if delete_local_or_db("workers", "workers_local", options[chosen]):
                    st.success("Worker removed.")
                    st.rerun()
        else:
            st.info("No workers registered yet.")

    with tab3:
        st.markdown("<div class='section-title'>Record a farm activity</div>", unsafe_allow_html=True)
        with st.form("record_form", clear_on_submit=True):
            activity_date = st.date_input("Activity date", value=date.today())
            category = st.selectbox(
                "Activity type",
                ["Irrigation", "Fertilizer", "Pest control", "Planting",
                 "Harvesting", "Inspection", "Other"],
            )
            description = st.text_area(
                "Description",
                placeholder="Describe the work completed, observations or quantities used...",
            )
            submitted = st.form_submit_button("Save farm record", use_container_width=True)
            if submitted:
                if not description.strip():
                    st.error("Add a short description before saving.")
                else:
                    save_row("farm_records", "records_local", {
                        "activity_date": str(activity_date),
                        "category": category,
                        "description": description.strip(),
                    })
        records = get_records()
        st.markdown("<div class='section-title'>Activity history</div>", unsafe_allow_html=True)
        if records:
            st.dataframe(
                [{"Date": r.get("activity_date"), "Type": r.get("category"),
                  "Description": r.get("description")} for r in records],
                use_container_width=True, hide_index=True,
            )
        else:
            st.info("No farm activities recorded yet.")

elif page == "Problem Investigation":
    page_header(
        "AGRICULTURAL SUPPORT", "Problem investigation",
        "Document crop symptoms, investigate possible causes and keep a record of findings.",
    )
    crops = get_crops()
    crop_names = [r.get("name", "") for r in crops] or ["Not specified"]
    with st.form("investigation_form"):
        a, b = st.columns(2)
        crop = a.selectbox("Affected crop", crop_names)
        issue_type = b.selectbox(
            "Problem category",
            ["Unknown", "Leaf discoloration", "Spots or lesions", "Wilting",
             "Insect damage", "Poor growth", "Root or stem problem", "Other"],
        )
        symptoms = st.text_area(
            "Describe symptoms",
            placeholder="When did it start? Which plant parts are affected? How many plants are affected?",
        )
        conditions = st.text_area(
            "Recent conditions (optional)",
            placeholder="Recent rain, irrigation, fertilizer, pesticide use, soil or weather observations...",
        )
        submitted = st.form_submit_button("Save investigation", use_container_width=True)
        if submitted:
            if not symptoms.strip():
                st.error("Describe the symptoms before saving.")
            else:
                row = {
                    "crop_name": crop, "problem_category": issue_type,
                    "symptoms": symptoms.strip(), "conditions": conditions.strip(),
                    "created_at": str(date.today()),
                }
                save_row("investigations", "investigations_local", row)
                st.session_state["latest_investigation"] = row
    latest = st.session_state.get("latest_investigation")
    if latest:
        st.markdown("<div class='section-title'>Investigation checklist</div>", unsafe_allow_html=True)
        st.info(
            f"Investigation saved for **{latest['crop_name']}**. "
            "This checklist helps organize observations; it is not an automated diagnosis."
        )
        st.markdown("""
        1. Compare affected plants with healthy plants nearby.
        2. Inspect both sides of leaves, stems, roots and surrounding soil.
        3. Note the pattern: isolated plants, rows, field edges or the whole field.
        4. Review irrigation, recent weather, fertilizer and pesticide history.
        5. Take clear photographs and seek confirmation from a local agricultural extension officer or qualified agronomist before treatment.
        """)
        st.warning(
            "Do not apply pesticides or other treatments based only on this preliminary checklist. "
            "Confirm the cause first."
        )
    investigations = get_investigations()
    st.markdown("<div class='section-title'>Previous investigations</div>", unsafe_allow_html=True)
    if investigations:
        st.dataframe(
            [{"Date": r.get("created_at"), "Crop": r.get("crop_name"),
              "Category": r.get("problem_category"), "Symptoms": r.get("symptoms")}
             for r in investigations],
            use_container_width=True, hide_index=True,
        )
    else:
        st.caption("No investigations saved yet.")

elif page == "AI Farm Assistant":
    page_header(
        "GEMINI AI", "AI farm assistant",
        "Ask questions about crops, farm activities and general agricultural practices.",
    )
    crops, workers, records = get_crops(), get_workers(), get_records()
    farm_context = (
        f"Crops: {crops}\nWorkers: {workers}\nFarm activity records: {records}\n"
        f"Investigations: {get_investigations()}"
    )
    st.caption("Gemini responses are informational, not a substitute for local agronomic advice.")
    for item in st.session_state.chat_local:
        with st.chat_message(item["role"]):
            st.markdown(item["content"])
    question = st.chat_input("Ask Gemini about your farm...")
    if question:
        st.session_state.chat_local.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)
        with st.chat_message("assistant"):
            with st.spinner("Gemini is thinking..."):
                answer = ask_gemini(question, farm_context)
            st.markdown(answer)
        st.session_state.chat_local.append({"role": "assistant", "content": answer})
    if st.button("Clear chat"):
        st.session_state.chat_local = []
        st.rerun()

elif page == "Reports":
    page_header(
        "FARM INSIGHTS", "Reports",
        "Review the information currently recorded in your farm system.",
    )
    crops, workers, records, investigations = (
        get_crops(), get_workers(), get_records(), get_investigations()
    )
    c1, c2 = st.columns(2)
    c1.metric("Total crop area", f"{sum(float(r.get('area_acres') or 0) for r in crops):g} acres")
    c2.metric("Registered workers", len(workers))
    st.markdown("<div class='section-title'>Crop status summary</div>", unsafe_allow_html=True)
    if crops:
        statuses = {}
        for row in crops:
            key = row.get("status", "Unknown")
            statuses[key] = statuses.get(key, 0) + 1
        st.bar_chart(statuses)
    else:
        st.info("Add crops to see a crop status summary.")
    st.markdown("<div class='section-title'>Data summary</div>", unsafe_allow_html=True)
    st.write({
        "Crops": len(crops), "Workers": len(workers),
        "Farm records": len(records), "Investigations": len(investigations),
    })

st.markdown(
    "<div class='footer'>SMART FARM · FARM MANAGEMENT & AI AGRICULTURAL SUPPORT</div>",
    unsafe_allow_html=True,
)

