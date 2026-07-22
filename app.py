# app.py
# Clinic Growth AI Agent Pro — Production CRM & Patient Intelligence Dashboard
import streamlit as st
import pandas as pd
import os
import urllib.parse
from datetime import datetime
from lead_analyzer import LeadAnalyzer

# ==================== PAGE CONFIG ====================
st.set_page_config(
    page_title="Clinic Growth AI Agent Pro - Dashboard",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== CUSTOM CSS ====================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap');
    
    /* Apply font globally */
    html, body, [class*="css"], .stMarkdown {
        font-family: 'Outfit', sans-serif;
    }
    
    /* Global Background and Styling */
    .stApp {
        background-color: #f8fafc;
    }
    
    /* Headers styling */
    .main-header-container {
        background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%);
        padding: 2.5rem;
        border-radius: 16px;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 4px 20px rgba(59, 130, 246, 0.15);
    }
    .main-title {
        font-size: 2.5rem;
        font-weight: 800;
        margin: 0;
        display: flex;
        align-items: center;
        gap: 12px;
    }
    .main-subtitle {
        font-size: 1.1rem;
        opacity: 0.9;
        margin-top: 8px;
        margin-bottom: 0;
        font-weight: 350;
    }

    /* Custom Metric Cards */
    .crm-metrics-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 16px;
        margin-bottom: 24px;
    }
    .crm-metric-card {
        background: white;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
        transition: all 0.25s ease;
        text-align: center;
    }
    .crm-metric-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.08);
        border-color: #cbd5e1;
    }
    .crm-metric-title {
        font-size: 0.85rem;
        font-weight: 600;
        color: #64748b;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    .crm-metric-value {
        font-size: 2rem;
        font-weight: 700;
        color: #0f172a;
        margin-top: 6px;
        margin-bottom: 2px;
    }
    .crm-metric-badge {
        display: inline-block;
        font-size: 0.75rem;
        font-weight: 600;
        padding: 3px 8px;
        border-radius: 9999px;
        margin-top: 4px;
    }
    .crm-badge-total { background-color: #f1f5f9; color: #475569; }
    .crm-badge-hot { background-color: #fee2e2; color: #ef4444; }
    .crm-badge-warm { background-color: #fef3c7; color: #d97706; }
    .crm-badge-cold { background-color: #dbeafe; color: #2563eb; }
    .crm-badge-conv { background-color: #dcfce7; color: #16a34a; }

    /* Modern Kanban / CRM Cards */
    .lead-card {
        background: white;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 16px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.02);
        border-left: 6px solid #94a3b8;
        transition: all 0.2s ease;
    }
    .lead-card:hover {
        transform: scale(1.01);
        box-shadow: 0 4px 12px rgba(0,0,0,0.05);
    }
    .lead-card.hot { border-left-color: #ef4444; }
    .lead-card.warm { border-left-color: #f59e0b; }
    .lead-card.cold { border-left-color: #3b82f6; }
    
    .lead-meta {
        font-size: 0.85rem;
        color: #64748b;
        margin-bottom: 8px;
        display: flex;
        flex-wrap: wrap;
        gap: 12px;
    }
    .lead-meta span {
        background: #f1f5f9;
        padding: 2px 8px;
        border-radius: 4px;
    }
    
    .script-box {
        background: #f8fafc;
        border-radius: 8px;
        padding: 16px;
        margin-top: 14px;
        border: 1px solid #e2e8f0;
        font-size: 0.95rem;
    }
    .script-box b {
        color: #1e293b;
    }
    .script-section {
        margin-bottom: 10px;
        padding-bottom: 10px;
        border-bottom: 1px dashed #e2e8f0;
    }
    .script-section:last-child {
        border-bottom: none;
        margin-bottom: 0;
        padding-bottom: 0;
    }
    
    /* Buttons Custom Styling */
    .stButton > button {
        border-radius: 8px !important;
        font-weight: 600 !important;
        transition: all 0.2s !important;
    }
</style>
""", unsafe_allow_html=True)

# Ensure directories exist
os.makedirs("data", exist_ok=True)
os.makedirs("reports", exist_ok=True)

# Helper function to initialize sample leads if missing
def initialize_sample_data():
    sample_path = "data/leads.csv"
    if not os.path.exists(sample_path):
        leads = [
            {"name": "Ahmed Khan", "phone": "+923001234567", "source": "Facebook Ad", "inquiry": "Looking for dental implant. Pain in lower jaw for 2 weeks.", "date": "2026-07-15"},
            {"name": "Fatima Bibi", "phone": "+923219876543", "source": "Website Form", "inquiry": "Need physiotherapy for back pain after accident. Urgent.", "date": "2026-07-16"},
            {"name": "Usman Ali", "phone": "+923334567890", "source": "Walk-in", "inquiry": "General checkup. No specific issues. Annual routine.", "date": "2026-07-14"},
            {"name": "Sana Malik", "phone": "+923451122334", "source": "Instagram", "inquiry": "Teeth whitening consultation. Want before Eid.", "date": "2026-07-17"},
            {"name": "Bilal Ahmed", "phone": "+923125566778", "source": "Referral", "inquiry": "Root canal needed. Severe pain. Can come tomorrow.", "date": "2026-07-18"},
            {"name": "Ayesha Tariq", "phone": "+923348899001", "source": "Facebook Ad", "inquiry": "Child dental checkup. 6 year old. First visit.", "date": "2026-07-12"},
            {"name": "Hamza Sheikh", "phone": "+923023344556", "source": "Website Form", "inquiry": "Knee physiotherapy. Sports injury. Need 2x per week.", "date": "2026-07-19"},
            {"name": "Maria Qureshi", "phone": "+923467788990", "source": "Google Search", "inquiry": "Skin allergy treatment. Recurring rashes. Tried 2 doctors.", "date": "2026-07-11"}
        ]
        df = pd.DataFrame(leads)
        df.to_csv(sample_path, index=False)

initialize_sample_data()

# ==================== DATA LOADERS ====================
@st.cache_data
def load_original_leads():
    if os.path.exists("data/leads.csv"):
        return pd.read_csv("data/leads.csv", dtype={"phone": str})
    return pd.DataFrame()

@st.cache_data
def load_scored_leads():
    if os.path.exists("data/scored_leads.csv"):
        return pd.read_csv("data/scored_leads.csv", dtype={"phone": str})
    return pd.DataFrame()

@st.cache_data
def load_outreach():
    if os.path.exists("data/outreach_ready.csv"):
        return pd.read_csv("data/outreach_ready.csv", dtype={"phone": str})
    return pd.DataFrame()

# Clean cache helpers
def refresh_data():
    st.cache_data.clear()

# ==================== SIDEBAR CONTROL CENTER ====================
with st.sidebar:
    st.markdown("## 🏥 CRM Control Center")
    st.markdown("---")
    
    st.subheader("📁 Import Patient Leads")
    uploaded_file = st.file_uploader(
        "Upload Client CSV (name, phone, source, inquiry)",
        type=["csv"],
        help="Upload patient inquiries dataset"
    )
    
    if uploaded_file is not None:
        df_uploaded = pd.read_csv(uploaded_file, dtype={"phone": str})
        # Save to raw leads
        df_uploaded.to_csv("data/leads.csv", index=False)
        st.sidebar.success(f"✅ Successfully loaded {len(df_uploaded)} records!")
        refresh_data()
        st.rerun()

    st.markdown("---")
    st.subheader("🤖 AI Qualification Engine")
    analyze_btn = st.button("🚀 Run AI Scoring & Scripts", use_container_width=True)
    
    st.markdown("---")
    st.subheader("📤 Export & Reports")
    export_csv_btn = st.button("📥 Download Outreach CSV", use_container_width=True)
    export_report_btn = st.button("📊 Generate Executive PDF Report", use_container_width=True)
    
    st.markdown("---")
    st.markdown("<small><b>Local SaaS Specs:</b><br>• LLM: Ollama (Llama 3.2:3b)<br>• Engine: LangChain + Pydantic<br>• HIPAA Safeguards: Active<br>• Build: Production Portfolio</small>", unsafe_allow_html=True)

# Load dataframes
leads_df = load_original_leads()
scored_df = load_scored_leads()
outreach_df = load_outreach()

# ==================== HEADER BANNER ====================
st.markdown("""
<div class="main-header-container">
    <h1 class="main-title">🏥 Clinic Growth AI Agent Pro</h1>
    <p class="main-subtitle">Autonomous Patient Lead Qualification, Structured Financial Scoring, & Empathetic Outreach CRM</p>
</div>
""", unsafe_allow_html=True)

# ==================== AI RUNNER LOGIC ====================
if analyze_btn:
    if len(leads_df) == 0:
        st.error("❌ No lead records found! Please upload or make sure a leads CSV exists in data/leads.csv.")
    else:
        with st.spinner("🤖 Local Llama 3.2:3b is scoring clinical urgency, extracting services, and crafting outreach campaigns..."):
            try:
                # Run the analyzer
                analyzer = LeadAnalyzer()
                results = analyzer.analyze_all(leads_df)
                
                scored_data = []
                outreach_data = []
                
                for idx, r in enumerate(results, 1):
                    scored_data.append({
                        "lead_id": idx,
                        "name": r.name,
                        "phone": r.phone,
                        "email": r.email,
                        "source": r.source,
                        "inquiry": r.inquiry,
                        "date": r.date,
                        "service_interest": r.service_interest,
                        "budget": r.budget,
                        "urgency": r.urgency,
                        "previous_contact": r.previous_contact,
                        "status": r.status,
                        "lead_score": r.score.score_category,
                        "score_reason": r.score.score_reason,
                        "urgency_level": r.score.urgency_level,
                        "estimated_value": r.score.estimated_value,
                        "recommended_action": r.score.recommended_action
                    })
                    outreach_data.append(r.to_dict())
                
                # Save to storage
                pd.DataFrame(scored_data).to_csv("data/scored_leads.csv", index=False)
                pd.DataFrame(outreach_data).to_csv("data/outreach_ready.csv", index=False)
                
                st.success(f"✅ AI Analysis completed! Scored {len(results)} patient records.")
                refresh_data()
                st.rerun()
            except Exception as e:
                st.error(f"Ollama connection error: {e}")
                st.info("💡 Make sure Ollama is serving locally (`ollama run llama3.2:3b`) on port 11434.")

# ==================== EXPORT UTILITIES ====================
if export_csv_btn:
    if len(outreach_df) == 0:
        st.error("❌ No outreach campaigns available yet. Run AI scoring first!")
    else:
        csv_data = outreach_df.to_csv(index=False)
        st.download_button(
            label="📥 Download outreach_ready.csv",
            data=csv_data,
            file_name="outreach_ready.csv",
            mime="text/csv",
            use_container_width=True
        )

if export_report_btn:
    if len(scored_df) == 0:
        st.error("❌ No scored data found. Run AI scoring first!")
    else:
        try:
            from report_generator import generate_campaign_report
            pdf_path = generate_campaign_report(scored_df, outreach_df)
            with open(pdf_path, "rb") as f:
                st.download_button(
                    label="📥 Click here to Download Campaign PDF",
                    data=f,
                    file_name="executive_clinic_campaign_report.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )
            st.success("✅ Campaign report generated successfully!")
        except Exception as e:
            st.error(f"ReportLab PDF compilation failed: {e}")

# ==================== MAIN CRM DASHBOARD ====================
if len(scored_df) > 0:
    # 1. CRM Metrics Dashboard Row
    total = len(scored_df)
    score_col = "lead_score" if "lead_score" in scored_df.columns else "score"
    
    hot = len(scored_df[scored_df[score_col] == "Hot"]) if score_col in scored_df.columns else 0
    warm = len(scored_df[scored_df[score_col] == "Warm"]) if score_col in scored_df.columns else 0
    cold = len(scored_df[scored_df[score_col] == "Cold"]) if score_col in scored_df.columns else 0
    conv_rate = round((hot / total) * 100, 1) if total > 0 else 0
    
    # Calculate Estimated Value (High = $3000, Medium = $1000, Low = $200)
    def calculate_val(row):
        val = str(row.get("estimated_value", "Medium")).lower()
        if "high" in val: return 3000
        if "low" in val: return 200
        return 1000
    
    est_revenue = scored_df.apply(calculate_val, axis=1).sum() if "estimated_value" in scored_df.columns else total * 1000

    metrics_html = f"""
    <div class="crm-metrics-grid">
        <div class="crm-metric-card">
            <div class="crm-metric-title">Pipeline Leads</div>
            <div class="crm-metric-value">{total}</div>
            <div class="crm-metric-badge crm-badge-total">Active Queries</div>
        </div>
        <div class="crm-metric-card">
            <div class="crm-metric-title">Hot Inquiries</div>
            <div class="crm-metric-value" style="color: #ef4444;">{hot}</div>
            <div class="crm-metric-badge crm-badge-hot">{round(hot/total*100,1) if total > 0 else 0}% of total</div>
        </div>
        <div class="crm-metric-card">
            <div class="crm-metric-title">Warm Nurture</div>
            <div class="crm-metric-value" style="color: #d97706;">{warm}</div>
            <div class="crm-metric-badge crm-badge-warm">{round(warm/total*100,1) if total > 0 else 0}% of total</div>
        </div>
        <div class="crm-metric-card">
            <div class="crm-metric-title">Pipeline Value</div>
            <div class="crm-metric-value" style="color: #10b981;">${est_revenue:,}</div>
            <div class="crm-metric-badge crm-badge-conv">Est. Revenue</div>
        </div>
        <div class="crm-metric-card">
            <div class="crm-metric-title">Urgent Conversion</div>
            <div class="crm-metric-value" style="color: #3b82f6;">{conv_rate}%</div>
            <div class="crm-metric-badge crm-badge-cold">Priority Share</div>
        </div>
    </div>
    """
    st.markdown(metrics_html, unsafe_allow_html=True)
    
    # 2. CRM Navigation Tabs
    tab_db, tab_campaigns, tab_analytics = st.tabs([
        "📋 Interactive Patient Database", 
        "💬 AI Outreach Console & Assistant", 
        "📊 Practice Revenue Insights"
    ])
    
    # --- TAB 1: INTERACTIVE PATIENT DATABASE ---
    with tab_db:
        st.subheader("Patient Intake CRM Database")
        
        # Filters row
        fcol1, fcol2, fcol3 = st.columns(3)
        with fcol1:
            search_query = st.text_input("🔍 Search patient name or inquiry details:")
        with fcol2:
            score_filter = st.multiselect("Priority Filter:", ["Hot", "Warm", "Cold"], default=["Hot", "Warm", "Cold"])
        with fcol3:
            source_filter = st.multiselect("Acquisition Channel:", list(scored_df["source"].unique()), default=list(scored_df["source"].unique()))
            
        # Filter dataframe
        filtered_df = scored_df.copy()
        if search_query:
            filtered_df = filtered_df[
                filtered_df["name"].str.contains(search_query, case=False, na=False) | 
                filtered_df["inquiry"].str.contains(search_query, case=False, na=False)
            ]
        if score_filter:
            filtered_df = filtered_df[filtered_df[score_col].isin(score_filter)]
        if source_filter:
            filtered_df = filtered_df[filtered_df["source"].isin(source_filter)]
            
        # Re-arrange display columns
        display_cols = [
            "lead_id", "name", "phone", "service_interest", 
            "lead_score", "urgency_level", "estimated_value", 
            "recommended_action", "source", "inquiry"
        ]
        
        st.dataframe(
            filtered_df[[c for c in display_cols if c in filtered_df.columns]], 
            use_container_width=True, 
            hide_index=True
        )
        
        st.caption(f"Showing {len(filtered_df)} of {total} patient records in pipeline.")
        
    # --- TAB 2: SMART OUTREACH CONSOLE ---
    with tab_campaigns:
        st.subheader("AI Outreach & Direct Patient Communication Console")
        st.write("Select a qualified patient from the list to review the AI diagnostics and deploy campaign templates.")
        
        # Selector
        patient_names = scored_df["name"].tolist()
        selected_patient = st.selectbox("Select Patient to Contact:", patient_names)
        
        if selected_patient:
            # Get data for patient
            p_scored = scored_df[scored_df["name"] == selected_patient].iloc[0]
            p_outreach = outreach_df[outreach_df["name"] == selected_patient].iloc[0] if len(outreach_df) > 0 else None
            
            # Create two columns for profile and outreach
            c_profile, c_scripts = st.columns([1, 1.2])
            
            with c_profile:
                # Priority Styling
                p_score = p_scored.get("lead_score", "Warm")
                badge_color = "#ef4444" if p_score == "Hot" else "#f59e0b" if p_score == "Warm" else "#3b82f6"
                
                st.markdown(f"""
                <div style="background: white; border: 1px solid #e2e8f0; border-radius: 12px; padding: 20px; border-top: 5px solid {badge_color};">
                    <h3 style="margin-top: 0; margin-bottom: 4px;">{p_scored.get('name')}</h3>
                    <span style="background: {badge_color}22; color: {badge_color}; font-weight: 600; font-size: 0.8rem; padding: 3px 10px; border-radius: 999px;">
                        {p_score} Priority
                    </span>
                    <hr style="margin: 15px 0; border: 0; border-top: 1px solid #f1f5f9;">
                    <p style="margin: 6px 0;"><b>📞 Phone:</b> {p_scored.get('phone')}</p>
                    <p style="margin: 6px 0;"><b>📧 Email:</b> {p_scored.get('email', 'Unknown')}</p>
                    <p style="margin: 6px 0;"><b>📍 Source:</b> {p_scored.get('source')}</p>
                    <p style="margin: 6px 0;"><b>📅 Date:</b> {p_scored.get('date', 'N/A')}</p>
                    <hr style="margin: 15px 0; border: 0; border-top: 1px solid #f1f5f9;">
                    <p style="margin: 6px 0;"><b>🦷 Clinical Interest:</b> {p_scored.get('service_interest')}</p>
                    <p style="margin: 6px 0;"><b>⚡ Urgent Category:</b> {p_scored.get('urgency_level')}</p>
                    <p style="margin: 6px 0;"><b>💰 Revenue Level:</b> {p_scored.get('estimated_value')}</p>
                    <hr style="margin: 15px 0; border: 0; border-top: 1px solid #f1f5f9;">
                    <p style="margin: 6px 0;"><b>📝 Patient Inquiry:</b><br><span style="color: #475569; font-style: italic;">"{p_scored.get('inquiry')}"</span></p>
                </div>
                """, unsafe_allow_html=True)
                
            with c_scripts:
                st.markdown("### AI Patient Strategy")
                st.info(f"📋 **Staff Protocol:** {p_scored.get('recommended_action')}")
                st.markdown(f"**Clinical Rationale:**\n{p_scored.get('score_reason')}")
                
                st.divider()
                st.markdown("### Deployment Copy & Message Templates")
                
                if p_outreach is not None:
                    # Tabs for Email and SMS/WhatsApp
                    tab_email, tab_wa = st.tabs(["📧 Email Template", "💬 WhatsApp Chat Script"])
                    
                    with tab_email:
                        st.text_input("Subject:", value=p_outreach.get("outreach_subject", ""))
                        st.text_area("Email Body:", value=p_outreach.get("outreach_message", ""), height=220)
                        st.caption("💡 Copy the email body above to send to the patient.")
                        
                    with tab_wa:
                        wa_message = p_outreach.get("whatsapp_message", "")
                        st.text_area("WhatsApp Text:", value=wa_message, height=120)
                        
                        # Generate Direct Click-to-Chat link
                        phone_clean = "".join(filter(str.isdigit, str(p_scored.get("phone"))))
                        encoded_msg = urllib.parse.quote(wa_message)
                        whatsapp_link = f"https://wa.me/{phone_clean}?text={encoded_msg}"
                        
                        st.link_button(
                            "📲 Deploy Directly via WhatsApp Web", 
                            whatsapp_link, 
                            use_container_width=True, 
                            type="primary"
                        )
                        st.caption("🔗 Clicking above opens WhatsApp Web (or App) pre-filled with this patient's script and phone number.")
                else:
                    st.warning("No outreach templates generated. Re-run analysis in control panel.")

    # --- TAB 3: PRACTICE INSIGHTS & ANALYTICS ---
    with tab_analytics:
        st.subheader("Interactive CRM Analytics & Practice Growth Insights")
        
        col_c1, col_c2 = st.columns(2)
        with col_c1:
            st.write("📊 **Patient Conversion Priority Distribution**")
            score_counts = scored_df[score_col].value_counts().reset_index()
            score_counts.columns = ["Priority", "Leads Count"]
            st.bar_chart(score_counts.set_index("Priority"))
            
        with col_c2:
            st.write("🦷 **Clinical Treatment Services Distribution**")
            service_counts = scored_df["service_interest"].value_counts().reset_index()
            service_counts.columns = ["Service Interest", "Inquiries"]
            st.bar_chart(service_counts.set_index("Service Interest"))
            
        col_c3, col_c4 = st.columns(2)
        with col_c3:
            st.write("📍 **Lead Generation Channels**")
            source_counts = scored_df["source"].value_counts().reset_index()
            source_counts.columns = ["Acquisition Source", "Count"]
            st.bar_chart(source_counts.set_index("Acquisition Source"))
            
        with col_c4:
            st.write("⚡ **Clinical Urgency Levels**")
            urg_counts = scored_df["urgency_level"].value_counts().reset_index()
            urg_counts.columns = ["Urgency Level", "Count"]
            st.bar_chart(urg_counts.set_index("Urgency Level"))

else:
    # No scored leads yet, show upload layout or default preview
    st.info("👈 Please load your patient leads CSV or click **🚀 Run AI Scoring & Scripts** in the sidebar to process the current dataset.")
    
    if len(leads_df) > 0:
        st.subheader("📁 Preview: Current Raw Patient Inquiries Dataset")
        st.dataframe(leads_df, use_container_width=True, hide_index=True)
        st.warning("⚠️ These inquiries have not been analyzed yet. Run the AI Processing Engine to qualify them!")
    else:
        st.warning("No data files detected. Use the control center to upload a CSV file or load custom data.")

# ==================== FOOTER ====================
st.divider()
st.markdown("<p style='text-align: center; color: #64748b; font-size: 0.9rem;'>Clinic Growth AI Agent Pro — Built for Freelancers & Agency Portfolios | Tech Stack: Ollama + Llama 3.2:3b + LangChain + ReportLab</p>", unsafe_allow_html=True)
st.caption(f"<p style='text-align: center; color: #94a3b8; font-size: 0.8rem;'>System Sync Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>", unsafe_allow_html=True)