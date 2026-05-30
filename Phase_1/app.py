# app.py
# OmniIngest Universal: Premium Executive Command Center for Multi-Sector Health-Tech Data

import streamlit as st
import pandas as pd
import numpy as np
import os
import json
from datetime import datetime
from sector_config import SECTOR_CONFIGS
from src.ingress_core import OmniIngressCore
from src.database_core import OmniVaultCore
from src.analytics_engine import OmniAnalyticsEngine

# 1. Custom CSS & Page Setup
st.set_page_config(
    page_title="OmniIngest Universal Dashboard",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom premium styling
st.markdown("""
    <style>
    /* Dark glassmorphic background & main body */
    .stApp {
        background-color: #0b0f17;
        color: #e2e8f0;
    }
    
    /* Elegant gradient headers */
    .main-title {
        font-family: 'Outfit', 'Inter', sans-serif;
        font-weight: 800;
        background: linear-gradient(135deg, #10a37f 0%, #008080 50%, #4facfe 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.8rem;
        margin-bottom: 0.5rem;
    }
    
    .subtitle {
        font-size: 1.1rem;
        color: #94a3b8;
        margin-bottom: 2rem;
    }
    
    /* Premium Glassmorphic Metric Cards */
    .metric-card {
        background: rgba(22, 27, 34, 0.6);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.2);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        border-color: rgba(16, 163, 127, 0.3);
        box-shadow: 0 10px 40px rgba(16, 163, 127, 0.1);
    }
    
    .metric-val {
        font-size: 1.8rem;
        font-weight: 700;
        color: #10a37f;
        margin-bottom: 0.3rem;
    }
    
    .metric-label {
        font-size: 0.85rem;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    /* The first hollow capsule design */
    .hollow-step-container {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 2.5rem;
        background: rgba(30, 41, 59, 0.25) !important;
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        border-radius: 50px !important;
        padding: 0.5rem 0.8rem !important;
        width: 100% !important;
    }
    
    /* Milestone buttons inside the hollow capsule */
    .hollow-step-btn {
        flex: 1;
        text-align: center;
        font-family: 'Outfit', 'Inter', sans-serif;
        font-weight: 600;
        font-size: 0.9rem;
        padding: 0.6rem 1rem;
        border-radius: 40px;
        color: #64748b;
        background: transparent;
        transition: all 0.3s ease;
        margin: 0 0.25rem;
        white-space: nowrap;
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 0.5rem;
    }
    
    /* Active step button style */
    .hollow-step-btn.active {
        color: #ffffff !important;
        background: linear-gradient(135deg, #10a37f 0%, #008080 100%) !important;
        box-shadow: 0 4px 15px rgba(16, 163, 127, 0.3) !important;
    }
    
    /* Completed step button style */
    .hollow-step-btn.completed {
        color: #10a37f !important;
        background: rgba(16, 163, 127, 0.08) !important;
    }
    
    /* Hover state for clean interaction */
    .hollow-step-btn:hover {
        color: #ffffff;
    }

    /* Style selectbox inputs for readability */
    div[data-baseweb="select"] {
        background-color: #1e293b !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        border-radius: 8px !important;
    }
    
    div[data-baseweb="select"] * {
        background-color: transparent !important;
        color: #ffffff !important;
    }
    
    /* File uploader label text visibility override */
    div[data-testid="stFileUploader"] label, 
    div[data-testid="stFileUploader"] label * {
        color: #ffffff !important;
        font-weight: 600 !important;
        font-size: 1.05rem !important;
    }
    
    /* Dropdown lists options readability */
    ul[role="listbox"], div[data-testid="stVirtualDropdown"] {
        background-color: #1a202c !important;
        color: #ffffff !important;
        border: 1px solid rgba(255, 255, 255, 0.15) !important;
    }
    
    ul[role="listbox"] *, div[data-testid="stVirtualDropdown"] * {
        color: #ffffff !important;
    }
    
    li[role="option"], div[role="option"] {
        color: #ffffff !important;
        background-color: #1a202c !important;
    }
    
    li[role="option"]:hover, li[role="option"][aria-selected="true"],
    div[role="option"]:hover, div[role="option"][aria-selected="true"] {
        background-color: #10a37f !important;
        color: #ffffff !important;
    }

    /* Target top Streamlit header to remove the ugly white bar */
    header[data-testid="stHeader"] {
        background-color: #0b0f17 !important;
        backdrop-filter: blur(10px) !important;
        border-bottom: 1px solid rgba(255, 255, 255, 0.05) !important;
    }
    
    header[data-testid="stHeader"] * {
        color: #ffffff !important;
    }

    /* Style Streamlit top-right Main Menu popup and other popovers */
    div[data-baseweb="popover"], div[data-testid="stMainMenuPopover"], ul[role="menu"] {
        background-color: #1a202c !important;
        border: 1px solid rgba(255, 255, 255, 0.15) !important;
        border-radius: 8px !important;
    }
    
    div[data-baseweb="popover"] *, div[data-testid="stMainMenuPopover"] *, ul[role="menu"] * {
        background-color: transparent !important;
        color: #ffffff !important;
    }
    
    /* Styling list menu item hovers inside popover dropdowns */
    div[data-baseweb="popover"] li:hover, 
    div[data-baseweb="popover"] button:hover,
    div[data-baseweb="popover"] div[role="menuitem"]:hover,
    ul[role="menu"] li:hover {
        background-color: #10a37f !important;
        color: #ffffff !important;
    }

    /* Target the sidebar container background and text color to resolve light theme conflicts */
    section[data-testid="stSidebar"] {
        background-color: #0b0f17 !important;
        border-right: 1px solid rgba(255, 255, 255, 0.05) !important;
    }
    
    section[data-testid="stSidebar"] h1, 
    section[data-testid="stSidebar"] h2, 
    section[data-testid="stSidebar"] h3 {
        color: #ffffff !important;
        font-weight: 700 !important;
    }
    
    section[data-testid="stSidebar"] p, 
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] div {
        color: #e2e8f0 !important;
    }
    
    section[data-testid="stSidebar"] label {
        color: #ffffff !important;
        font-weight: 600 !important;
    }

    /* Style the sidebar action buttons explicitly to prevent white boxes */
    section[data-testid="stSidebar"] button {
        background-color: #1e293b !important;
        color: #ffffff !important;
        border: 1px solid rgba(255, 255, 255, 0.15) !important;
        transition: all 0.3s ease !important;
    }
    
    section[data-testid="stSidebar"] button:hover {
        background-color: #10a37f !important;
        border-color: #10a37f !important;
        color: #ffffff !important;
    }

    /* High contrast Alert boxes */
    div[data-testid="stAlert"] {
        background-color: rgba(30, 41, 59, 0.8) !important;
        border: 1px solid rgba(255, 255, 255, 0.15) !important;
        border-radius: 10px !important;
    }
    
    /* Alert text color contrast */
    div[data-testid="stAlert"] p, div[data-testid="stAlert"] div, div[data-testid="stAlert"] span {
        color: #ffffff !important;
        font-weight: 500 !important;
    }
    
    /* Custom Tabs styling */
    button[data-baseweb="tab"] {
        color: #94a3b8 !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
    }
    
    button[data-baseweb="tab"]:hover {
        color: #ffffff !important;
    }
    
    button[data-baseweb="tab"][aria-selected="true"] {
        color: #10a37f !important;
        border-bottom-color: #10a37f !important;
    }
    
    /* Expander header styling */
    div[aria-expanded="true"], div[aria-expanded="false"] {
        background-color: rgba(22, 27, 34, 0.6) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 8px !important;
    }
    </style>
""", unsafe_allow_html=True)

# 2. Session State Initialization
if "step" not in st.session_state:
    st.session_state.step = "UPLOAD"
if "active_sector" not in st.session_state:
    st.session_state.active_sector = None
if "raw_df" not in st.session_state:
    st.session_state.raw_df = None
if "file_name" not in st.session_state:
    st.session_state.file_name = None
if "suggested_sector" not in st.session_state:
    st.session_state.suggested_sector = None
if "detection_score" not in st.session_state:
    st.session_state.detection_score = 0.0
if "detection_matches" not in st.session_state:
    st.session_state.detection_matches = 0
if "detection_total" not in st.session_state:
    st.session_state.detection_total = 0
if "detection_fields" not in st.session_state:
    st.session_state.detection_fields = []
if "mapped_cols" not in st.session_state:
    st.session_state.mapped_cols = {}
if "processed_df" not in st.session_state:
    st.session_state.processed_df = None
if "audit_logs" not in st.session_state:
    st.session_state.audit_logs = []
if "reset_counter" not in st.session_state:
    st.session_state.reset_counter = 0

# Instantiate backend engines
ingress = OmniIngressCore()
vault = OmniVaultCore()
analytics = OmniAnalyticsEngine()

# 3. Sidebar UI Elements
st.sidebar.markdown("<div style='text-align: center; margin-bottom: 2rem;'><h2 style='font-size:1.8rem; background: linear-gradient(135deg, #10a37f 0%, #4facfe 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>🛡️ OmniIngest Universal</h2><span style='color: #64748b; font-size: 0.85rem;'>PRO-GRADE MULTI-SECTOR COMPLIANCE</span></div>", unsafe_allow_html=True)

st.sidebar.markdown("### 🌐 Context Framework")
# Sector dropdown box (defaults to empty)
sector_options = ["Choose Sector..."] + list(SECTOR_CONFIGS.keys())
selected_sector_index = 0
if st.session_state.active_sector in SECTOR_CONFIGS:
    selected_sector_index = list(SECTOR_CONFIGS.keys()).index(st.session_state.active_sector) + 1

sector_selection = st.sidebar.selectbox(
    "Active Operational Sector:",
    options=sector_options,
    index=selected_sector_index,
    key=f"sector_select_{st.session_state.reset_counter}"
)

if sector_selection != "Choose Sector...":
    st.session_state.active_sector = sector_selection
else:
    st.session_state.active_sector = None

st.sidebar.markdown("---")

# Sandbox Module (Only Load Sandbox button)
st.sidebar.markdown("### 🛠️ Interactive Sandbox")
if st.sidebar.button("🧪 Load Sandbox", use_container_width=True):
    if not st.session_state.active_sector:
        st.sidebar.error("⚠️ Please select a sector in the dropdown above first!")
    else:
        config = SECTOR_CONFIGS[st.session_state.active_sector]
        sandbox_path = os.path.join(r"D:\OmniIngest_Universal\Phase_1\sandboxes", config["sandbox_file"])
        if os.path.exists(sandbox_path):
            df = pd.read_csv(sandbox_path)
            st.session_state.raw_df = df
            st.session_state.file_name = config["sandbox_file"]
            
            # Fuzzy Auto-detect
            det_sector, score, matches, total_req, matched_fields = ingress.detect_sector(df)
            st.session_state.suggested_sector = det_sector
            st.session_state.detection_score = score
            st.session_state.detection_matches = matches
            st.session_state.detection_total = total_req
            st.session_state.detection_fields = matched_fields
            
            st.session_state.step = "SECTOR_CONFIRM"
            st.sidebar.success(f"Loaded sandbox for {st.session_state.active_sector}!")
            st.rerun()
        else:
            st.sidebar.error(f"Sandbox file {config['sandbox_file']} not found!")

# Reset Action
if st.sidebar.button("🔄 Reset Global State", type="secondary", use_container_width=True):
    curr_counter = st.session_state.get("reset_counter", 0)
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.session_state.reset_counter = curr_counter + 1
    st.rerun()

st.sidebar.markdown("<br><br><div style='text-align: center; color: #475569; font-size: 0.75rem;'>OmniIngest v1.1.0-Universal<br>© 2026 Health-Tech Vault Systems</div>", unsafe_allow_html=True)


# 4. Step Progress Bar UI Helper
def render_progress():
    steps_list = [
        ("UPLOAD", "📂 Ingest"),
        ("SECTOR_CONFIRM", "🧬 Context"),
        ("MAPPING", "🗺️ Mapping"),
        ("VALIDATION", "📊 Validation"),
        ("GOLD_INSIGHTS", "✨ Insights")
    ]
    
    # Determine active step index
    active_idx = 0
    for idx, (key, _) in enumerate(steps_list):
        if st.session_state.step == key:
            active_idx = idx
            break
            
    html = "<div class='hollow-step-container'>"
    for idx, (key, label) in enumerate(steps_list):
        # Determine button state class
        if idx < active_idx:
            step_class = "completed"
        elif idx == active_idx:
            step_class = "active"
        else:
            step_class = ""
            
        html += f"<div class='hollow-step-btn {step_class}'>{label}</div>"
        
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)


# 5. Main Area Processing Router
st.markdown("<h1 class='main-title'>🛡️ OmniIngest Universal Command Center</h1>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Universal Zero-Failure ingestion gateway compliant with ABDM Discovery & DPDP Rule 8.3 safety rails</div>", unsafe_allow_html=True)

render_progress()

# Ensure we have active sector for steps 2 to 5. If not, redirect to UPLOAD!
if st.session_state.step != "UPLOAD" and not st.session_state.active_sector:
    st.session_state.step = "UPLOAD"
    st.rerun()

# ----------------------------------------------------
# STEP 1: FILE UPLOAD / SANDBOX LOAD
# ----------------------------------------------------
if st.session_state.step == "UPLOAD":
    st.subheader("📂 Step 1: Secure File Ingest")
    
    if st.session_state.active_sector:
        config = SECTOR_CONFIGS[st.session_state.active_sector]
        st.markdown(f"**Current Context:** {config['display_name']} ({config['description']})")
    else:
        st.markdown("**Current Context:** 🔍 Auto-Sector Detection Mode")
        st.info("💡 **Getting Started:** Upload any medical CSV, XLSX, or JSON, and our Fuzzy Semantic Engine will auto-detect the operational sector. Alternatively, choose a sector in the left sidebar to load a pre-configured sandbox.")
    
    uploaded_file = st.file_uploader(
        "Select and upload raw hospital, R&D, diagnostics, insurance, or Govt health files:",
        type=["csv", "xlsx", "json"]
    )
    
    if uploaded_file:
        st.session_state.file_name = uploaded_file.name
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        elif uploaded_file.name.endswith(".xlsx"):
            df = pd.read_excel(uploaded_file)
        elif uploaded_file.name.endswith(".json"):
            df = pd.read_json(uploaded_file)
            
        st.session_state.raw_df = df
        
        # Auto-detect Sector Context
        det_sector, score, matches, total_req, matched_fields = ingress.detect_sector(df)
        st.session_state.suggested_sector = det_sector
        st.session_state.detection_score = score
        st.session_state.detection_matches = matches
        st.session_state.detection_total = total_req
        st.session_state.detection_fields = matched_fields
        
        # Auto-select the sector so sidebar and context confirm align!
        st.session_state.active_sector = det_sector
        st.session_state.step = "SECTOR_CONFIRM"
        st.rerun()

# For all other steps, we must have active sector config loaded
if st.session_state.step != "UPLOAD":
    config = SECTOR_CONFIGS[st.session_state.active_sector]

# ----------------------------------------------------
# STEP 2: SECTOR CONFIRMATION (AUTO-DETECTION GATEWAY)
# ----------------------------------------------------
if st.session_state.step == "SECTOR_CONFIRM":
    st.subheader("🧬 Step 2: Auto-Detection & Context Validation")
    st.markdown("OmniIngest's **Fuzzy Semantic Matcher** parsed your data structures and suggested the following context:")
    
    col_det1, col_det2 = st.columns(2)
    with col_det1:
        matched_str = ", ".join(st.session_state.detection_fields) if st.session_state.detection_fields else "None"
        st.markdown(f"""
            <div style='background: rgba(16, 163, 127, 0.08); padding: 1.5rem; border-radius: 12px; border-left: 5px solid #10a37f;'>
                <h3 style='margin-top:0; color:#10a37f;'>🤖 Engine Detected Context</h3>
                <h2 style='margin-bottom:0.5rem;'>{SECTOR_CONFIGS[st.session_state.suggested_sector]['display_name']}</h2>
                <p style='color:#ffffff; font-size:0.95rem; margin-bottom:0.2rem;'>Confidence Score: <b>{st.session_state.detection_score}%</b> (Fuzzy Header Analysis)</p>
                <div style='background: rgba(255, 255, 255, 0.05); padding: 0.8rem; border-radius: 8px; border: 1px dashed rgba(255, 255, 255, 0.1); margin-top:0.8rem;'>
                    <span style='color: #94a3b8; font-size: 0.8rem; font-weight: bold; text-transform: uppercase;'>Conclusion Logic</span><br>
                    <span style='color: #e2e8f0; font-size: 0.9rem;'>Matched <b>{st.session_state.detection_matches} of {st.session_state.detection_total}</b> canonical required fields:</span><br>
                    <span style='color: #10a37f; font-size: 0.9rem; font-weight: 500;'>{matched_str}</span>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
    with col_det2:
        st.markdown("### Verify Operations Context")
        st.info("The auto-detected sector will load custom validation keys and compliance pipelines. You can override it if necessary.")
        
        confirm_options = list(SECTOR_CONFIGS.keys())
        confirm_index = confirm_options.index(st.session_state.suggested_sector)
        
        confirmed_sector = st.selectbox(
            "Confirm Operations Sector Context:",
            options=confirm_options,
            index=confirm_index
        )
        
    col_btns = st.columns([1, 1, 4])
    with col_btns[0]:
        if st.button("⬅️ Re-upload", use_container_width=True):
            st.session_state.step = "UPLOAD"
            st.rerun()
    with col_btns[1]:
        if st.button("Proceed ➡️", type="primary", use_container_width=True):
            st.session_state.active_sector = confirmed_sector
            st.session_state.step = "MAPPING"
            st.rerun()

# ----------------------------------------------------
# STEP 3: SEMANTIC COLUMN MAPPING
# ----------------------------------------------------
if st.session_state.step == "MAPPING":
    st.subheader("🗺️ Step 3: Semantic Column Mapping")
    st.markdown(f"Map the columns of your uploaded file to the **Canonical {st.session_state.active_sector} Fields** required for validation and database vault persistent storage:")
    
    raw_cols = list(st.session_state.raw_df.columns)
    
    col_map_main, col_map_info = st.columns([3, 2])
    
    with col_map_main:
        st.markdown("### Required Fields Mapping")
        
        # Map each required field for the active sector
        new_mappings = {}
        for canon_key, label in config["required_fields"].items():
            # Heuristic guess for dropdown default index
            default_idx = 0 # Default to skip
            canon_lower = canon_key.lower().replace("_", "")
            label_lower = label.lower().replace(" ", "")
            for idx, c in enumerate(raw_cols):
                c_clean = str(c).lower().replace(" ", "").replace("_", "")
                if c_clean == canon_lower or c_clean == label_lower:
                    default_idx = idx + 1 # offset by 1 because index 0 is Skip
                    break
            
            map_options = ["❓ Skip (Optional / Not present)"] + raw_cols
            selected_col = st.selectbox(
                f"🏷️ **{label}** (Canonical Field: `{canon_key}`):",
                options=map_options,
                index=default_idx,
                key=f"map_{canon_key}"
            )
            
            if selected_col == "❓ Skip (Optional / Not present)":
                new_mappings[canon_key] = None
            else:
                new_mappings[canon_key] = selected_col
            
    with col_map_info:
        st.markdown("### Schema Integrity Requirements")
        st.info(f"The selected **{st.session_state.active_sector}** sector demands strict mapping of all listed components. If you map multiple required fields to the *same* column, or leave key mappings missing, the system will identify a **Mapping Conflict** in Step 5 and disable subsequent AI calculations.")
        
        # Display raw columns preview
        with st.expander("👁️ View Source File Header & First Row"):
            st.dataframe(st.session_state.raw_df.head(2), use_container_width=True)

    col_btns = st.columns([1, 1, 4])
    with col_btns[0]:
        if st.button("⬅️ Back", use_container_width=True):
            st.session_state.step = "SECTOR_CONFIRM"
            st.rerun()
    with col_btns[1]:
        if st.button("Confirm Map ➡️", type="primary", use_container_width=True):
            st.session_state.mapped_cols = new_mappings
            st.session_state.step = "VALIDATION"
            st.rerun()

# ----------------------------------------------------
# STEP 4: INTEGRITY VALIDATION & COMPLIANCE DASHBOARD
# ----------------------------------------------------
if st.session_state.step == "VALIDATION":
    st.subheader(f"📊 Step 4: Compliance Validation Center - {config['display_name']}")
    
    # Run ingress standardizer
    df_processed = ingress.run_ingress(
        st.session_state.raw_df, 
        st.session_state.active_sector, 
        st.session_state.mapped_cols
    )
    st.session_state.processed_df = df_processed

    # Calculate counts
    total_rec = len(df_processed)
    success_rec = len(df_processed[df_processed["Ingest_Status"] == "PROCESSED"])
    purged_rec = len(df_processed[df_processed["Ingest_Status"] == "PURGED"])
    quar_rec = len(df_processed[df_processed["Ingest_Status"] == "QUARANTINED"])
    
    # Render Premium Metrics Cards in a nice, large layout
    st.markdown(f"""
        <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 1.5rem; margin-bottom: 2rem;">
            <div class="metric-card">
                <div class="metric-val" style="color: #60a5fa;">{total_rec}</div>
                <div class="metric-label">Total Ingested</div>
            </div>
            <div class="metric-card">
                <div class="metric-val" style="color: #10a37f;">{success_rec}</div>
                <div class="metric-label">High-Integrity Success</div>
            </div>
            <div class="metric-card">
                <div class="metric-val" style="color: #f87171;">{purged_rec}</div>
                <div class="metric-label">Purged (DPDP Rule 8)</div>
            </div>
            <div class="metric-card">
                <div class="metric-val" style="color: #fb923c;">{quar_rec}</div>
                <div class="metric-label">Double-Lock Quarantine</div>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    # 2-Tab Validated Data vs Quarantine
    tab_ok, tab_threat = st.tabs(["✅ VALIDATED VAULT DATA", "🚨 COMPLIANCE QUARANTINE LOGS"])
    
    with tab_ok:
        st.markdown("### Validated Records")
        st.markdown("These records passed our semantic rules and clinical safety gates. PII identifiers are dynamically masked.")
        
        ok_df = df_processed[df_processed["Ingest_Status"] == "PROCESSED"].copy()
        if not ok_df.empty:
            # Apply dynamic masking on display
            masked_records = []
            for _, r in ok_df.iterrows():
                masked_records.append(vault.anonymize_data(r.to_dict(), st.session_state.active_sector))
            masked_df = pd.DataFrame(masked_records)
            st.dataframe(masked_df, use_container_width=True, height=350)
            
            # Download Button for clean master CSV
            csv_data = ok_df.to_csv(index=False).encode('utf-8')
            st.download_button(
                "📥 Download Clean Master Records (CSV)",
                data=csv_data,
                file_name=f"{st.session_state.active_sector.lower()}_master_records.csv",
                mime="text/csv",
                use_container_width=True
            )
        else:
            st.info("Zero records are currently validated. All payloads are quarantined or purged.")

    with tab_threat:
        st.markdown("### Suspicious & Expired Records")
        st.markdown("These records either lack required medical tags, possess format errors, or represent revoked patient profiles.")
        
        quar_df = df_processed[df_processed["Ingest_Status"] != "PROCESSED"].copy()
        if not quar_df.empty:
            st.dataframe(
                quar_df.style.map(
                    lambda val: "color: #f87171;" if val == "PURGED" else "color: #fb923c;" if val == "QUARANTINED" else "",
                    subset=["Ingest_Status"]
                ),
                use_container_width=True,
                height=350
            )
            
            # Download Quarantine Audit Trail
            quar_csv = quar_df.to_csv(index=False).encode('utf-8')
            st.download_button(
                "📥 Export Threat & Compliance Audit Logs (CSV)",
                data=quar_csv,
                file_name=f"{st.session_state.active_sector.lower()}_quarantine_logs.csv",
                mime="text/csv",
                use_container_width=True
            )
        else:
            st.success("Clean Gate! All records have successfully passed validation rules.")

    # DPDP Masking Expander Preview
    st.markdown("<br>", unsafe_allow_html=True)
    with st.expander("👁️ DPDP Sanitization Preview (Anonymization Simulator)"):
        st.markdown("This simulator displays how raw fields are transformed into privacy-safe JSON payloads according to **DPDP Act 2023 Rules**.")
        
        col_json1, col_json2 = st.columns(2)
        
        # Show first row example
        if not df_processed.empty:
            first_row = df_processed.iloc[0].to_dict()
            
            # Remove internal Ingest Statuses to show raw input clearly
            raw_show = first_row.copy()
            raw_show.pop("Ingest_Status", None)
            raw_show.pop("Status_Reason", None)
            
            masked_show = vault.anonymize_data(raw_show, st.session_state.active_sector)
            
            with col_json1:
                st.markdown("##### 📝 Raw Ingress Payload")
                st.json(raw_show)
            with col_json2:
                st.markdown("##### 🔒 Masked & Sanitized Vault Payload")
                st.json(masked_show)
        else:
            st.info("No records loaded.")

    # Save to DB master vault in background
    if not df_processed.empty:
        vault.save_records_bulk(
            df_processed.to_dict("records"),
            st.session_state.active_sector,
            list(df_processed["Ingest_Status"]),
            list(df_processed["Status_Reason"])
        )

    col_btns = st.columns([1, 1, 4])
    with col_btns[0]:
        if st.button("⬅️ Map Fields", use_container_width=True):
            st.session_state.step = "MAPPING"
            st.rerun()
    with col_btns[1]:
        if st.button("Proceed to Insights ➡️", type="primary", use_container_width=True):
            st.session_state.step = "GOLD_INSIGHTS"
            st.rerun()

# ----------------------------------------------------
# STEP 5: EXECUTIVE GOLD INSIGHTS SUITE
# ----------------------------------------------------
if st.session_state.step == "GOLD_INSIGHTS":
    st.subheader(f"✨ Step 5: {config['insight_title']}")
    
    # Calculate insights with mapping conflict detection
    insights = analytics.generate_insights(
        st.session_state.raw_df,
        st.session_state.active_sector,
        st.session_state.mapped_cols
    )
    
    if "error" in insights:
        # Print mapping conflict warning!
        st.error(f"⚠️ **Vault Analytics Engine Halted!**\n\n{insights['error']}")
        st.warning("💡 **Recommended Action:** Click **⬅️ Map Fields** to review your column definitions. Verify that you haven't mapped multiple required fields to the *same* source column.")
        
        if st.button("⬅️ Map Fields", type="primary"):
            st.session_state.step = "MAPPING"
            st.rerun()
    else:
        # Render custom insights dashboard
        st.success("✅ **AI Executive Calculations Successful!** Custom business insights generated for your audit records:")
        
        # Display metrics cards dynamically
        metrics_dict = insights["metrics"]
        m_cols = st.columns(len(metrics_dict))
        for i, (m_label, m_val) in enumerate(metrics_dict.items()):
            with m_cols[i]:
                st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-val" style="color: #f59e0b;">{m_val}</div>
                        <div class="metric-label">{m_label}</div>
                    </div>
                """, unsafe_allow_html=True)
                
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Display custom tables
        for table_name, table_df in insights["tables"].items():
            st.markdown(f"#### 📊 {table_name}")
            if table_df is not None and not table_df.empty:
                st.dataframe(table_df, use_container_width=True)
            else:
                st.info(f"No anomalous cases detected under {table_name}.")
                
        st.markdown("---")
        
        # DPDP Rule 8 forced hard-delete
        st.markdown("### 🔒 DPDP Regulatory Governance Control")
        st.markdown("Under **DPDP Act 2023 Rule 8.3**, Data Principals retain absolute Rights to Erasure. Clicking below executes a true hard-delete, completely erasing all stored records for this sector from the SQLite database vault.")
        
        if st.button("🔴 Hard-Purge Master Vault Data (True Delete)", type="secondary", use_container_width=True):
            vault.hard_delete_all(st.session_state.active_sector)
            st.success(f"Regulatory Hard-Purge successful! All database vault persistence records for {st.session_state.active_sector} have been destroyed.")
            
            # Reset local state
            st.session_state.processed_df = None
            st.session_state.step = "UPLOAD"
            st.rerun()

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("⬅️ Back to Compliance Validation"):
            st.session_state.step = "VALIDATION"
            st.rerun()

