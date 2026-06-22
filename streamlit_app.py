import streamlit as st
import pandas as pd
import numpy as np
import joblib
import time
import os
import plotly.graph_objects as go


##### CONFIG

st.set_page_config(page_title="ROP AI", layout="wide")


##### BACKGROUND

import base64

def set_bg():
    with open("bg.jpg", "rb") as f:
        img = base64.b64encode(f.read()).decode()

    st.markdown(
        f"""
        <style>

        /*  Background */
        .stApp {{
            background: 
            linear-gradient(rgba(10,15,25,0.6), rgba(10,15,25,0.8)),
            url("data:image/jpg;base64,{img}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}

        /*  Main container (glass effect) */
        .block-container {{
            background: rgba(255,255,255,0.05);
            padding: 2rem;
            border-radius: 20px;
            backdrop-filter: blur(20px);
            box-shadow: 0 0 40px rgba(0,0,0,0.6);
        }}

        /*  Titles */
        h1 {{
            font-size: 40px;
            font-weight: bold;
            color: #ffffff !important;
        }}

        h2, h3, h4 {{
            color: #d1eaff !important;
        }}

        /*  Upload box */
        section[data-testid="stFileUploader"] {{
            background: rgba(255,255,255,0.08);
            padding: 20px;
            border-radius: 15px;
            border: 1px solid rgba(255,255,255,0.2);
        }}

        /*  Buttons */
        button {{
            border-radius: 12px !important;
            background: linear-gradient(135deg, #00c6ff, #0072ff) !important;
            color: white !important;
            font-weight: bold !important;
        }}

        /*  Metrics */
        [data-testid="metric-container"] {{
            background: rgba(255,255,255,0.07);
            border-radius: 15px;
            padding: 15px;
            text-align: center;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )
set_bg()


##### LOAD MODEL

model_path = None
for path in ["model.pkl", "rop_model.pkl"]:
    if os.path.exists(path):
        model_path = path
        break

if model_path is None:
    st.error("❌ Model not found")
    st.stop()

model = joblib.load(model_path)


##### SESSION

if "page" not in st.session_state:
    st.session_state.page = "upload"


# PAGE 1: UPLOAD

if st.session_state.page == "upload":

    st.markdown("# 🛢️ Drilling Optimization AI")
    st.markdown("### Upload your drilling data")

    uploaded_file = st.file_uploader("📂 Upload file", type=["csv", "xlsx"])

    if uploaded_file:
        if st.button("🚀 Start Analysis"):

            df = pd.read_csv(uploaded_file) if uploaded_file.name.endswith(".csv") else pd.read_excel(uploaded_file)

            required_cols = list(model.feature_names_in_)

            if "ROP" in df.columns:
                df = df.drop(columns=["ROP"])

            if not all(col in df.columns for col in required_cols):
                st.error("❌ Missing columns")
                st.write("Required:", required_cols)
                st.stop()

            st.session_state.data = df
            st.session_state.page = "loading"
            st.rerun()


##### PAGE 2: LOADING

elif st.session_state.page == "loading":

    st.markdown("## ⚙️ Running AI Analysis...")

    progress = st.progress(0)
    for i in range(100):
        time.sleep(0.015)
        progress.progress(i + 1)

    df = st.session_state.data
    input_data = df.iloc[0].to_dict()

    if "ROP" in input_data:
        del input_data["ROP"]

    expected_cols = list(model.feature_names_in_)

    def prepare(df_dict):
        temp = pd.DataFrame([df_dict])
        for col in expected_cols:
            if col not in temp.columns:
                temp[col] = 0
        return temp[expected_cols]

    #  Prediction
    input_df = prepare(input_data)
    rop_pred = model.predict(input_df)[0]

    #  Optimization
    best_input = input_data.copy()
    best_rop = rop_pred

    for _ in range(300):
        temp = input_data.copy()

        temp['RPM'] += np.random.uniform(-20, 20)
        temp['WOB'] += np.random.uniform(-10, 10)
        temp['FlowRate'] += np.random.uniform(-100, 100)
        temp['Torque'] += np.random.uniform(-10, 10)
        temp['MudWeight'] += np.random.uniform(-2, 2)
        temp['StandpipePressure'] += np.random.uniform(-500, 500)

        temp_df = prepare(temp)
        pred = model.predict(temp_df)[0]

        if pred > best_rop:
            best_rop = pred
            best_input = temp

    st.session_state.rop = rop_pred
    st.session_state.best = best_input
    st.session_state.best_rop = best_rop

    st.session_state.page = "results"
    st.rerun()

##### PAGE 3: RESULTS

elif st.session_state.page == "results":

    st.markdown("# 🚀 AI Optimization Dashboard")

    rop_val = st.session_state.best_rop
    
    #####  COMPARISON (FINAL UI)
   

    st.markdown("""
    <style>
    .big-metric {
        font-size: 34px;   
        font-weight: bold;
        color: white;
    }

    .metric-label {
        font-size: 30px;   
        font-weight: 600;
        color: #ccc;
    }

    .arrow {
        font-size: 45px;
        text-align: center;
        margin-top: 25px;
        color: #00ffcc;
    }
    </style>
    """, unsafe_allow_html=True)

    col_space1, col1, col_arrow, col2, col_space2 = st.columns([4,2,1,2,4])
    #  Original
    with col1:
        st.markdown(f"""
            <div style="text-align: center;">
                <div class="metric-label">Original ROP</div>
                <div class="big-metric"style="color:#00ffcc;">{st.session_state.rop:.2f}</div>
            </div>
        """, unsafe_allow_html=True)

    with col_arrow:
        st.markdown('<div class="arrow">➡️</div>', unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
            <div style="text-align: center;">
                <div class="metric-label">Optimized ROP 🚀</div>
                <div class="big-metric" style="color:#00ffcc;">
                    {st.session_state.best_rop:.2f}
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    #####  ROP GAUGE (PRO)
    
    st.markdown("<div style='height: 30px;'></div>", unsafe_allow_html=True)
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=rop_val,
        title={'text': "Optimized ROP"},
        gauge={
            'axis': {'range': [0, rop_val * 1.5], 'tickcolor': "white"},

            'bar': {'color': "#00ffcc", 'thickness': 0.3},

            'steps': [
                {'range': [0, rop_val * 0.5], 'color': "#0a1f44"},
                {'range': [rop_val * 0.5, rop_val], 'color': "#003366"},
                {'range': [rop_val, rop_val * 1.5], 'color': "#004d4d"},
            ],

            'threshold': {
                'line': {'color': "#00ffcc", 'width': 5},
                'value': rop_val
            },

            'bgcolor': "rgba(0,0,0,0)",
            'borderwidth': 0
        }
    ))

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white", size=24),
        margin=dict(l=20, r=20, t=60, b=20)
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    
    ##### GAUGE FUNCTION (PRO)
    
    def gauge(title, value, min_val, max_val):

        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=value,
            title={'text': title},

            gauge={
                'axis': {
                    'range': [min_val, max_val],
                    'tickcolor': "white"
                },

                'bar': {'color': "#00ffcc", 'thickness': 0.25},

                'steps': [
                    {'range': [min_val, max_val * 0.5], 'color': "#0a1f44"},
                    {'range': [max_val * 0.5, max_val * 0.8], 'color': "#003366"},
                    {'range': [max_val * 0.8, max_val], 'color': "#004d4d"},
                ],

                'threshold': {
                    'line': {'color': "#00ffcc", 'width': 4},
                    'value': value
                },

                'bgcolor': "rgba(0,0,0,0)",
                'borderwidth': 0
            }
        ))

        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="white", size=16),
            margin=dict(l=10, r=10, t=40, b=10)
        )

        return fig

    best = st.session_state.best

   
    ##### PARAMETERS
    
    col1, col2, col3 = st.columns(3)

    with col1:
        if "RPM" in best:
            st.plotly_chart(gauge("RPM", best["RPM"], 0, 200), use_container_width=True)
        if "WOB" in best:
            st.plotly_chart(gauge("WOB", best["WOB"], 0, 100), use_container_width=True)

    with col2:
        if "Torque" in best:
            st.plotly_chart(gauge("Torque", best["Torque"], 0, 50), use_container_width=True)
        if "FlowRate" in best:
            st.plotly_chart(gauge("FlowRate", best["FlowRate"], 0, 500), use_container_width=True)

    with col3:
        if "MudWeight" in best:
            st.plotly_chart(gauge("MudWeight", best["MudWeight"], 0, 20), use_container_width=True)
        if "StandpipePressure" in best:
            st.plotly_chart(gauge("Pressure", best["StandpipePressure"], 0, 5000), use_container_width=True)

    st.markdown("---")

    
    
    ##### RESTART
    
    if st.button("🔄 Restart"):
        st.session_state.page = "upload"
        st.rerun()