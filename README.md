# C-Flow Presenter

Paste or upload a C project (.c/.h plus the data files it reads) and present it as a visual, step-by-step architecture walkthrough.

## Run locally
    pip install -r requirements.txt
    streamlit run app.py

## Deploy on Streamlit Community Cloud
Push these files to a GitHub repo (keep the folder layout below), then pick `app.py` as the main file.

    app.py
    requirements.txt
    .streamlit/config.toml   (optional, theme only)

The presentation loads React from cdnjs and fonts from Google Fonts, so the viewing browser needs internet access.
