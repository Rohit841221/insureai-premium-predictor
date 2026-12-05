# # import streamlit as st
# # import requests

# # API_URL = "http://127.0.0.1:8000/predict"

# # st.title("Insurance Premium Category Predictor")
# # st.markdown("Enter your details below:")

# # # Input fields
# # age = st.number_input("Age", min_value=1, max_value=119, value=30)
# # weight = st.number_input("Weight (kg)", min_value=1.0, value=65.0)
# # height = st.number_input("Height (m)", min_value=0.5, max_value=2.5, value=1.7)
# # income_lpa = st.number_input("Annual Income (LPA)", min_value=0.1, value=10.0)
# # smoker = st.selectbox("Are you a smoker?", options=[True, False])
# # city = st.text_input("City", value="Mumbai")
# # occupation = st.selectbox(
# #     "Occupation",
# #     ['retired', 'freelancer', 'student', 'government_job', 'business_owner', 'unemployed', 'private_job']
# # )

# # if st.button("Predict Premium Category"):
# #     input_data = {
# #         "age": age,
# #         "weight": weight,
# #         "height": height,
# #         "income_lpa": income_lpa,
# #         "smoker": smoker,
# #         "city": city,
# #         "occupation": occupation
# #     }

# #     try:
# #         response = requests.post(API_URL, json=input_data)
# #         result = response.json()

# #         if response.status_code == 200 and "response" in result:
# #             prediction = result["response"]
# #             st.success(f"Predicted Insurance Premium Category: **{prediction['predicted_category']}**")
# #             st.write("🔍 Confidence:", prediction["confidence"])
# #             st.write("📊 Class Probabilities:")
# #             st.json(prediction["class_probabilities"])

# #         else:
# #             st.error(f"API Error: {response.status_code}")
# #             st.write(result)

# #     except requests.exceptions.ConnectionError:
# #         st.error("❌ Could not connect to the FastAPI server. Make sure it's running.")
# import streamlit as st
# import requests

# # Page Configuration
# st.set_page_config(
#     page_title="Insurance Premium AI Predictor",
#     page_icon="🛡️",
#     layout="centered"
# )

# # API Endpoint (Exact working URL)
# API_URL = "http://127.0.0.1:8000/predict"

# # Custom CSS for clean modern look
# st.markdown("""
#     <style>
#     .hero-banner {
#         background: linear-gradient(135deg, #0f172a 0%, #1e40af 100%);
#         padding: 24px;
#         border-radius: 14px;
#         color: white;
#         text-align: center;
#         margin-bottom: 24px;
#         box-shadow: 0 4px 12px rgba(0,0,0,0.15);
#     }
#     .stButton>button {
#         width: 100%;
#         background: linear-gradient(90deg, #2563eb 0%, #1d4ed8 100%);
#         color: white;
#         font-weight: 600;
#         font-size: 16px;
#         border-radius: 10px;
#         padding: 12px;
#         border: none;
#         transition: 0.3s;
#     }
#     .stButton>button:hover {
#         transform: translateY(-1px);
#         box-shadow: 0 4px 10px rgba(37, 99, 235, 0.4);
#     }
#     </style>
# """, unsafe_allow_html=True)

# # Header Banner
# st.markdown("""
#     <div class="hero-banner">
#         <h2 style="margin:0;">🛡️ Insurance Premium Category Predictor</h2>
#         <p style="margin:6px 0 0 0; opacity:0.85; font-size:15px;">
#             Enter applicant health & financial details to predict the premium risk tier
#         </p>
#     </div>
# """, unsafe_allow_html=True)

# # Input Form Card
# with st.container(border=True):
#     st.subheader("📋 Applicant Profile")
    
#     col1, col2 = st.columns(2)
    
#     with col1:
#         age = st.number_input("Age (Years)", min_value=1, max_value=119, value=30)
#         weight = st.number_input("Weight (kg)", min_value=1.0, value=65.0, step=0.5)
#         height = st.number_input("Height (m)", min_value=0.5, max_value=2.5, value=1.70, step=0.01)
        
#     with col2:
#         income_lpa = st.number_input("Annual Income (LPA)", min_value=0.1, value=10.0, step=0.5)
#         smoker = st.selectbox("Are you a smoker?", options=[True, False], format_func=lambda x: "Yes" if x else "No")
#         city = st.text_input("City", value="Mumbai")

#     occupation = st.selectbox(
#         "Occupation",
#         ['retired', 'freelancer', 'student', 'government_job', 'business_owner', 'unemployed', 'private_job']
#     )

# # Live Health & Financial Quick Metrics
# bmi = round(weight / (height ** 2), 2)
# if bmi < 18.5:
#     bmi_label = "Underweight"
# elif bmi < 25:
#     bmi_label = "Normal"
# elif bmi < 30:
#     bmi_label = "Overweight"
# else:
#     bmi_label = "Obese"

# m1, m2, m3 = st.columns(3)
# m1.metric("Calculated BMI", f"{bmi}", bmi_label)
# m2.metric("Annual Income", f"₹{income_lpa} LPA")
# m3.metric("Smoker Risk", "High" if smoker else "Low")

# st.write("")

# # Prediction Action
# if st.button("🚀 Predict Premium Category"):
#     input_data = {
#         "age": age,
#         "weight": weight,
#         "height": height,
#         "income_lpa": income_lpa,
#         "smoker": smoker,
#         "city": city,
#         "occupation": occupation
#     }

#     with st.spinner("Running ML model prediction..."):
#         try:
#             response = requests.post(API_URL, json=input_data)
#             result = response.json()

#             if response.status_code == 200:
#                 # Supports both {"predicted_category": "Low"} and {"response": {...}}
#                 prediction = result.get("response", result)
#                 category = prediction.get("predicted_category", "Unknown")

#                 st.divider()
#                 st.subheader("🎯 AI Prediction Result")

#                 if str(category).lower() == "low":
#                     st.success(f"### ✅ Predicted Category: **{category.upper()}**\nLow risk profile — eligible for standard base insurance rates.")
#                 elif str(category).lower() == "medium":
#                     st.warning(f"### ⚠️ Predicted Category: **{category.upper()}**\nModerate risk profile — standard coverage with adjusted premium.")
#                 else:
#                     st.error(f"### 🚨 Predicted Category: **{category.upper()}**\nHigh risk profile — higher premium tier recommended.")

#                 # Optional: If backend sends confidence & probabilities, display visual bars
#                 if "confidence" in prediction:
#                     st.metric("Model Confidence", f"{round(prediction['confidence'] * 100, 2)}%")
#                 if "class_probabilities" in prediction:
#                     st.write("📊 **Class Probabilities:**")
#                     for cls_name, prob in prediction["class_probabilities"].items():
#                         st.progress(float(prob), text=f"{cls_name}: {round(float(prob)*100, 1)}%")
#             else:
#                 st.error(f"API Error: {response.status_code}")
#                 st.write(result)

#         except requests.exceptions.ConnectionError:
#             st.error("❌ Could not connect to the FastAPI server. Make sure `uvicorn` is running.")
import streamlit as st
import requests
import pandas as pd

# 1. Wide Dashboard Layout
st.set_page_config(
    page_title="InsureAI • Premium Risk Engine",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Exact working API URL
API_URL = "http://127.0.0"

# 2. Modern Fintech CSS (Glassmorphism, Custom Cards, Clean Typography)
st.markdown("""
    <style>
    /* Main Background & Font */
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }
    /* Hero Banner */
    .fintech-hero {
        background: linear-gradient(120deg, #090d16 0%, #1e293b 50%, #1d4ed8 100%);
        padding: 28px 32px;
        border-radius: 16px;
        color: white;
        margin-bottom: 24px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.2);
    }
    .fintech-hero h1 {
        margin: 0;
        font-size: 28px;
        font-weight: 700;
        letter-spacing: -0.5px;
    }
    .fintech-hero p {
        margin: 6px 0 0 0;
        color: #cbd5e1;
        font-size: 15px;
    }
    /* Result Badge Cards */
    .result-card {
        padding: 24px;
        border-radius: 14px;
        text-align: center;
        margin-top: 10px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.08);
    }
    .low-risk {
        background: linear-gradient(135deg, #ecfdf5 0%, #d1fae5 100%);
        border: 1px solid #10b981;
        color: #065f46;
    }
    .med-risk {
        background: linear-gradient(135deg, #fffbeb 0%, #fef3c7 100%);
        border: 1px solid #f59e0b;
        color: #92400e;
    }
    .high-risk {
        background: linear-gradient(135deg, #fef2f2 0%, #fee2e2 100%);
        border: 1px solid #ef4444;
        color: #991b1b;
    }
    /* Primary CTA Button */
    .stButton>button {
        width: 100%;
        background: linear-gradient(90deg, #2563eb 0%, #4f46e5 100%);
        color: white;
        font-weight: 600;
        font-size: 16px;
        border-radius: 10px;
        padding: 14px;
        border: none;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.3);
        transition: all 0.2s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(79, 70, 229, 0.45);
    }
    </style>
""", unsafe_allow_html=True)

# 3. Left Sidebar: Clean Input Controls
with st.sidebar:
    st.markdown("### 👤 Applicant Parameters")
    st.caption("Adjust sliders & details to simulate premium tier")
    st.divider()

    age = st.slider("🎂 Age (Years)", min_value=18, max_value=100, value=30)
    
    col_w, col_h = st.columns(2)
    with col_w:
        weight = st.number_input("⚖️ Weight (kg)", min_value=20.0, max_value=200.0, value=65.0, step=0.5)
    with col_h:
        height = st.number_input("📏 Height (m)", min_value=1.0, max_value=2.5, value=1.70, step=0.01)

    income_lpa = st.slider("💰 Annual Income (LPA)", min_value=0.5, max_value=50.0, value=10.0, step=0.5)
    
    smoker = st.radio(
        "🚬 Smoking Habit",
        options=[False, True],
        format_func=lambda x: "Non-Smoker (Clean)" if not x else "Active Smoker",
        horizontal=True
    )

    city = st.text_input("🏙️ City", value="Mumbai")
    occupation = st.selectbox(
        "💼 Occupation",
        ['private_job', 'government_job', 'business_owner', 'freelancer', 'student', 'retired', 'unemployed']
    )

# 4. Main Dashboard Area
st.markdown("""
    <div class="fintech-hero">
        <h1>🛡️ InsureAI • Smart Underwriting Dashboard</h1>
        <p>Real-time Machine Learning Risk Profiling & Insurance Premium Tier Estimator</p>
    </div>
""", unsafe_allow_html=True)

# Calculate Live Derived Features (Same logic as ML pipeline)
bmi = round(weight / (height ** 2), 2)
if bmi < 18.5:
    bmi_status, bmi_delta = "Underweight", "-Low BMI"
elif bmi < 25:
    bmi_status, bmi_delta = "Healthy", "Optimal"
elif bmi < 30:
    bmi_status, bmi_delta = "Overweight", "+Moderate"
else:
    bmi_status, bmi_delta = "Obese", "+High Risk"

age_group = "Young" if age < 25 else ("Adult" if age < 45 else ("Middle-Aged" if age < 60 else "Senior"))

# Top KPI Cards Row
kpi1, kpi2, kpi3, kpi4 = st.columns(4)
with kpi1:
    with st.container(border=True):
        st.metric("Calculated BMI", f"{bmi} kg/m²", f"{bmi_status}")
with kpi2:
    with st.container(border=True):
        st.metric("Age Bracket", f"{age} Yrs", age_group)
with kpi3:
    with st.container(border=True):
        st.metric("Annual Income", f"₹{income_lpa} LPA", "Verified Input")
with kpi4:
    with st.container(border=True):
        st.metric("Lifestyle Flag", "Smoker" if smoker else "Non-Smoker", "-Risk" if not smoker else "+Risk", delta_color="inverse")

st.write("")

# Two-Column Dashboard Split: Left = Profile Summary & Chart, Right = AI Prediction Engine
left_col, right_col = st.columns([1.1, 1], gap="large")

with left_col:
    with st.container(border=True):
        st.subheader("📊 Risk Factor Breakdown")
        st.caption("Visual overview of key underwriting parameters")
        
        # Simple clean bar comparison for visual appeal
        chart_data = pd.DataFrame({
            "Factor": ["Age Score", "BMI Index", "Income Shield"],
            "Score": [
                min(round((age / 80) * 100, 1), 100),
                min(round((bmi / 40) * 100, 1), 100),
                min(round((income_lpa / 30) * 100, 1), 100)
            ]
        }).set_index("Factor")
        
        st.bar_chart(chart_data, color="#3b82f6", height=220)
        
        st.markdown(f"**Applicant Summary:** `{age}` yr old **{occupation.replace('_', ' ').title()}** residing in **{city}**.")

with right_col:
    with st.container(border=True):
        st.subheader("🤖 AI Underwriting Engine")
        st.caption("Click below to run real-time FastAPI inference")
        
        predict_clicked = st.button("⚡ Analyze & Predict Premium Tier")

        if predict_clicked:
            input_data = {
                "age": age,
                "weight": weight,
                "height": height,
                "income_lpa": income_lpa,
                "smoker": smoker,
                "city": city,
                "occupation": occupation
            }

            with st.spinner("Connecting to ML inference server..."):
                try:
                    response = requests.post(API_URL, json=input_data)
                    result = response.json()

                    if response.status_code == 200:
                        prediction = result.get("response", result)
                        category = str(prediction.get("predicted_category", "Unknown"))

                        if category.lower() == "low":
                            st.markdown(f"""
                                <div class="result-card low-risk">
                                    <div style="font-size:13px; text-transform:uppercase; font-weight:700; letter-spacing:1px;">Recommended Tier</div>
                                    <h2 style="margin:6px 0; font-size:32px;">✅ {category.upper()} PREMIUM</h2>
                                    <p style="margin:0; font-size:14px;">Low actuarial risk profile. Eligible for best base rates & discounts.</p>
                                </div>
                            """, unsafe_allow_html=True)
                        elif category.lower() == "medium":
                            st.markdown(f"""
                                <div class="result-card med-risk">
                                    <div style="font-size:13px; text-transform:uppercase; font-weight:700; letter-spacing:1px;">Recommended Tier</div>
                                    <h2 style="margin:6px 0; font-size:32px;">⚠️ {category.upper()} PREMIUM</h2>
                                    <p style="margin:0; font-size:14px;">Moderate risk profile. Standard coverage with balanced pricing.</p>
                                </div>
                            """, unsafe_allow_html=True)
                        else:
                            st.markdown(f"""
                                <div class="result-card high-risk">
                                    <div style="font-size:13px; text-transform:uppercase; font-weight:700; letter-spacing:1px;">Recommended Tier</div>
                                    <h2 style="margin:6px 0; font-size:32px;">🚨 {category.upper()} PREMIUM</h2>
                                    <p style="margin:0; font-size:14px;">Elevated risk factors detected. Comprehensive high-tier plan advised.</p>
                                </div>
                            """, unsafe_allow_html=True)

                        # Show probabilities if returned by backend
                        if "class_probabilities" in prediction:
                            st.write("")
                            st.markdown("**Model Confidence Breakdown:**")
                            for cls_name, prob in prediction["class_probabilities"].items():
                                st.progress(float(prob), text=f"{cls_name}: {round(float(prob)*100, 1)}%")
                    else:
                        st.error(f"API Error ({response.status_code}): {result}")

                except requests.exceptions.ConnectionError:
                    st.error("❌ FastAPI Server Offline. Please ensure `uvicorn app:app --reload` is running.")
        else:
            st.info("👈 Adjust applicant parameters in the sidebar and click **Analyze & Predict Premium Tier** to see the AI assessment.")
