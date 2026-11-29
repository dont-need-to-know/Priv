# C-Flow Presenter

Add a C project (.c/.h plus the data files it reads) and present it as a visual, step-by-step walkthrough.

## Run locally
    pip install -r requirements.txt
    streamlit run app.py

## Deploy on Streamlit Community Cloud
Push these files to a GitHub repo and choose `app.py` as the main file.

    app.py
    requirements.txt
    .streamlit/config.toml   (optional: theme colours)

The presentation loads React from cdnjs and fonts from Google Fonts, so the viewer's browser needs internet access.
