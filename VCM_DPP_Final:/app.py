Python 3.14.0 (v3.14.0:ebf955df7a8, Oct  7 2025, 08:20:14) [Clang 16.0.0 (clang-1600.0.26.6)] on darwin
Enter "help" below or click "Help" above for more information.
import streamlit as st
import json, os, urllib.parse

st.set_page_config(page_title="Virgin Atlantic — Digital Cabin Passports", layout="wide", page_icon="✈️")

# Branding
VIRGIN_RED = "#D50032"
VIRGIN_PLUM = "#4D0026"

st.markdown(f"""
<div style='display:flex;align-items:center;gap:16px;padding:12px 0'>
  <div style='width:64px;height:64px;background:{VIRGIN_RED};border-radius:8px;display:flex;align-items:center;justify-content:center;color:white;font-weight:bold'>VA</div>
  <div>
    <h1 style='margin:0;color:{VIRGIN_PLUM}'>Virgin Atlantic — Digital Cabin Passports</h1>
    <div style='color:#6b6b6b'>Circular cabin asset passports • Composition • Certifications • Repair history • End-of-life</div>
  </div>
</div>
<hr>
""", unsafe_allow_html=True)

DATA_FILE = os.path.join("data", "cabin_materials.json")
with open(DATA_FILE, "r", encoding="utf-8") as f:
    LISTINGS = json.load(f)

# Sidebar filters
with st.sidebar:
    st.header("Filters & Search")
    aircrafts = sorted({l.get("aircraft","Unknown") for l in LISTINGS})
    types = sorted({l.get("part_type","Unknown") for l in LISTINGS})
    aircraft_filter = st.selectbox("Aircraft", options=["All"] + aircrafts, index=0)
    type_filter = st.selectbox("Part type", options=["All"] + types, index=0)
    status_filter = st.selectbox("Status", options=["All","available","reserved","sold"], index=0)
    q = st.text_input("Search (title / id / description)")

# read query param to open a specific passport (QR / link behavior)
query_params = st.experimental_get_query_params()
selected_id = query_params.get("id", [None])[0]

# QR helper: use Google Chart API so no pillow/qrcode dependency needed
BASE_URL = os.getenv("BASE_URL", "").rstrip("/")
def qr_url(part_id):
    if BASE_URL:
        target = f"{BASE_URL}/?id={urllib.parse.quote(part_id)}"
    else:
        target = f"/?id={urllib.parse.quote(part_id)}"
    enc = urllib.parse.quote(target, safe="")
    return f"https://chart.googleapis.com/chart?chs=220x220&cht=qr&chl={enc}&choe=UTF-8"

# KPIs
col1, col2, col3 = st.columns(3)
col1.metric("Total materials", len(LISTINGS))
col2.metric("Available", sum(1 for l in LISTINGS if l.get("status","").lower()=="available"))
col3.metric("Total CO₂ saved (kg)", f"{sum(int(l.get('co2_saved',0)) for l in LISTINGS)} kg")

st.markdown("---")

def render_passport(item):
    st.markdown(f"## {item['title']}  —  `{item['id']}`")
    two = st.columns([1,2])
    with two[0]:
        if item.get("image"):
            st.image(item["image"], use_column_width=True)
        st.write("### Scan to open passport")
        st.image(qr_url(item["id"]), width=180)
    with two[1]:
        st.write(f"**Aircraft:** {item.get('aircraft')}  •  **Part type:** {item.get('part_type')}  •  **Status:** {item.get('status')}")
        st.write(item.get("description",""))
        if item.get("fmv"):
            st.markdown("**Fair Market Value:** " + ("£"+str(item.get("fmv"))))
        st.markdown("**Estimated CO₂ saved (kg):** " + str(item.get("co2_saved",0)))
        st.markdown("### Composition")
        for k,v in item.get("dpp",{}).get("composition",{}).items():
            st.write(f"- **{k}**: {v}")
        st.markdown("### Certifications")
        for c in item.get("dpp",{}).get("certifications",[]):
            st.write(f"- {c}")
        st.markdown("### Repair / Refurbishment History")
        for h in item.get("dpp",{}).get("repair_history",[]):
            st.write(f"- {h}")
        st.markdown("### End-of-life guidance")
        st.write(item.get("dpp",{}).get("end_of_life",""))

... # if QR / link target present, show that passport
... if selected_id:
...     rec = next((r for r in LISTINGS if r["id"]==selected_id), None)
...     if rec:
...         render_passport(rec)
...     else:
...         st.warning("No passport found for id: "+str(selected_id))
... else:
...     # browse grid
...     shown = 0
...     for item in LISTINGS:
...         if aircraft_filter!="All" and item.get("aircraft")!=aircraft_filter: continue
...         if type_filter!="All" and item.get("part_type")!=type_filter: continue
...         if status_filter!="All" and item.get("status")!=status_filter: continue
...         combined = (item.get("title","")+" "+item.get("id","")+" "+item.get("description","")).lower()
...         if q and q.lower() not in combined: continue
... 
...         c1, c2 = st.columns([1,3])
...         with c1:
...             if item.get("image"):
...                 st.image(item["image"], width=240)
...             st.image(qr_url(item["id"]), width=120)
...         with c2:
...             st.markdown(f"**{item['title']}**  —  `{item['id']}`")
...             st.write(item.get("description",""))
...             st.write(f"**CO₂ saved:** {item.get('co2_saved',0)} kg  •  **Status:** {item.get('status')}")
...             if st.button("View passport", key=f"view_{item['id']}"):
...                 st.experimental_set_query_params(id=item['id'])
...                 st.experimental_rerun()
...         shown += 1
... 
...     if shown==0:
...         st.info("No items matched your filters.")
... 
... st.markdown('---')
... st.caption('Prototype • Virgin Atlantic — Digital Cabin Passports (VCM)')
