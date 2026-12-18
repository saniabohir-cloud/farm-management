# Smart Farm — Farm Management & Problem Investigation

A Streamlit + Python + Supabase starter application with a premium forest-green, charcoal and gold theme.

## Features
- Dashboard overview
- Farm management: crop tracking, worker tracking and farm activity records
- Problem investigation: record symptoms and organize a basic investigation checklist
- Reports and crop-area summary
- Supabase integration, with session-only demo mode if Supabase is not configured

> The investigation checklist is not an AI diagnosis. Confirm crop problems with a qualified agricultural professional before treatment.

## Run locally
1. Install Python 3.10 or newer.
2. Create and activate a virtual environment.
3. Install packages:
   ```bash
   pip install -r requirements.txt
   ```
4. Run:
   ```bash
   streamlit run app.py
   ```

## Connect Supabase
1. Create a Supabase project.
2. Open the Supabase SQL Editor and run `supabase_schema.sql`.
3. In the project settings, copy the Project URL and anon/public key.
4. Create `.streamlit/secrets.toml` locally using `.streamlit/secrets.toml.example` as a template.
5. Add:
   ```toml
   SUPABASE_URL = "https://YOUR-PROJECT.supabase.co"
   SUPABASE_KEY = "YOUR-ANON-PUBLIC-KEY"
   ```
6. Restart Streamlit.

Never commit `.streamlit/secrets.toml` or any service-role key to GitHub. Add authentication and row-level security policies before using real farm or worker data in a public deployment.

## Deploy with Streamlit Community Cloud
1. Push this project to your GitHub repository.
2. Create a new app in Streamlit Community Cloud and select your repository and `app.py`.
3. In the app's Secrets settings, add `SUPABASE_URL` and `SUPABASE_KEY`.
4. Deploy.

## Project structure
```text
smart_farm/
├── app.py
├── database.py
├── styles.py
├── requirements.txt
├── supabase_schema.sql
├── README.md
└── .streamlit/
    ├── config.toml
    └── secrets.toml.example
```
