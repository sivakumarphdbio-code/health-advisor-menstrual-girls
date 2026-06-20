import streamlit as st

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Health Advisor - Menstrual Girls", 
    page_icon="🩸", 
    layout="centered"
)

# Initialize data history securely using streamlit session state
if "history" not in st.session_state:
    st.session_state.history = []

# --- EMERGENCY CRISIS SYSTEM ---
st.error("🚨 CRISIS BUTTON: In severe pain right now?")
if st.button("🔴 CLICK FOR INSTANT PAIN RELIEF GUIDE", use_container_width=True):
    st.markdown("""
    ### 🛑 Steps to Take Right Now:
    1. **Apply Heat:** Use a hot water bottle or heating pad on your lower tummy.
    2. **Hydrate:** Sip warm water or herbal tea (ginger tea helps with cramps).
    3. **Rest:** Lie down in a comfortable position like the fetal position (curled up on your side).
    4. **Seek Help:** Tell a parent, teacher, or school nurse immediately if you feel like vomiting or crying from pain.
    """)

st.divider()

# --- ACCESSIBILITY MANAGEMENT ---
st.sidebar.header("⚙️ Accessibility Options")
font_size = st.sidebar.radio("Text Size:", ["Standard", "Large (Easier to read)"])

if font_size == "Large (Easier to read)":
    st.markdown("""
        <style>
        html, body, [class*="css"], p, label, li { font-size: 24px !important; }
        .stButton button { font-size: 26px !important; height: 3.5em !important; }
        </style>
    """, unsafe_allow_html=True)

# --- MAIN INTERFACE UI ---
st.title("🩸 Health Advisor - Menstrual Girls")
st.write("A simple, private tool to monitor your cycle, assess anemia risk, and get personalized food advice.")

# User Evaluation Inputs
flow = st.selectbox(
    "How heavy is your period flow usually?",
    ["Normal", "Heavy (Changing pads every 2-3 hours)", "Severe (Changing pads every 1 hour)"]
)

fatigue = st.radio(
    "How tired, dizzy, or weak do you feel on normal days?",
    ["Energetic / Normal", "A little tired / Occasional weakness", "Constantly exhausted / Severe dizziness"]
)

diet_habit = st.radio(
    "How often do you eat green vegetables, lentils, beans, or iron-fortified food?",
    ["Every day", "Sometimes", "Rarely"]
)

# --- ENGINE LOGIC & DIET ARCHITECTURE ---
st.subheader("🥦 Check Your Condition & Get Food Advice")

if st.button("📊 Calculate My Health Risk Score & Food Plan", use_container_width=True):
    risk_score = 0
    food_recommendations = []
    condition_summary = ""

    # Conditional scoring structures
    if flow == "Severe (Changing pads every 1 hour)": 
        risk_score += 4
    elif flow == "Heavy (Changing pads every 2-3 hours)": 
        risk_score += 2
    
    if fatigue == "Constantly exhausted / Severe dizziness": 
        risk_score += 4
        food_recommendations.append("🌟 **Immediate Energy Boosters:** Bananas, dates, raisins, and jaggery (*gur*) provide rapid, natural iron and energy spikes.")
    elif fatigue == "A little tired / Occasional weakness": 
        risk_score += 2
        
    if diet_habit == "Rarely": 
        risk_score += 2
    elif diet_habit == "Sometimes": 
        risk_score += 1

    # Base iron compilation data string
    iron_foods = """
    * 🥬 **Green Leafy Vegetables:** Spinach (*palak*), fenugreek (*methi*), and amaranth leaves.
    * 🫘 **Pulses & Beans:** Chickpeas (*chana*), lentils (*dal*), and kidney beans (*rajma*).
    * 🥜 **Nuts & Seeds:** Sesame seeds (*til*), almonds, and peanuts.
    * 🍊 **Vitamin C Boosters:** Oranges, lemons, and amla. *(Vitamin C helps your body absorb the iron!)*
    """

    if risk_score >= 6:
        condition_summary = "High Risk of Anemia"
        st.error(f"⚠️ **Your Condition Status:** {condition_summary}")
        st.warning("👉 **Medical Advice:** Your symptoms heavily indicate a lack of iron. Please consult a doctor or school nurse for a routine hemoglobin checkup.")
        st.markdown("### 🥗 Your Priority Food Plan:")
        for food in food_recommendations:
            st.write(food)
        st.markdown(iron_foods)
    elif 3 <= risk_score < 6:
        condition_summary = "Moderate Risk of Anemia"
        st.warning(f"🟡 **Your Condition Status:** {condition_summary}")
        st.markdown("### 🥗 Your Targeted Food Plan:")
        st.write("Your body is displaying early indicators of low iron levels. Boosting your diet can reverse this quickly.")
        st.markdown(iron_foods)
    else:
        condition_summary = "Healthy / Low Risk"
        st.success(f"✅ **Your Condition Status:** {condition_summary}")
        st.markdown("### 🥗 Maintenance Diet Advice:")
        st.write("Your metrics look great! Keep eating a balanced diet containing whole grains, dairy, fruits, and vegetables to maintain your energy.")

    # Logging processing state matrices
    st.session_state.history.append({"Condition": condition_summary, "Flow": flow, "Fatigue": fatigue})

st.divider()

# --- PRIVACY & HISTORY MANAGEMENT LAYER ---
st.subheader("🔒 Your Saved Health History")

if st.session_state.history:
    for idx, record in enumerate(st.session_state.history):
        st.write(f"**Record #{idx+1}:** Status: **{record['Condition']}** | Flow: {record['Flow']}")
    
    if st.button("🗑️ Clear History Instantly", type="primary", use_container_width=True):
        st.session_state.history = []
        st.success("History completely wiped out!")
        st.rerun()
else:
    st.write("No previous health records saved.")
