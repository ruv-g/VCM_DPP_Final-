Python 3.14.0 (v3.14.0:ebf955df7a8, Oct  7 2025, 08:20:14) [Clang 16.0.0 (clang-1600.0.26.6)] on darwin
Enter "help" below or click "Help" above for more information.
>>> VCM_DPP_DigitalPassport — Virgin Atlantic Digital Cabin Passports (ready-to-upload)
... 
... Files:
... - app.py
... - requirements.txt
... - data/listings.json
... 
... How to deploy:
... 1. Create a new GitHub repository and upload the entire folder contents (drag-and-drop).
... 2. Go to https://share.streamlit.io and sign in with GitHub.
... 3. Click "New app" → select your repository → Branch: main → Main file path: app.py → Deploy.
... 4. Once deployed, optionally set environment variable BASE_URL in Streamlit Cloud (Manage app → Settings) to your app's URL (e.g. https://your-app.streamlit.app). This makes the QR codes open the full URL when scanned.
... 
... Notes:
... - This version uses Google Chart API to generate QR codes (no Pillow or qrcode packages needed).
... - For production, move the data from listings.json to a database (Postgres, Airtable, Firebase) and add authentication, persistence for bids/enquiries, and audit logging for tax/compliance.
