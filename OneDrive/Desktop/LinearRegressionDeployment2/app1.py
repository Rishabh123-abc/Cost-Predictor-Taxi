import streamlit as st
import pickle
import numpy as np

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="Taxi Cost Predictor",
    page_icon="🚖",
    layout="centered"
)

# ================= LOAD MODEL =================
try:
    with open("linear_regression2.pkl", "rb") as file:
        model = pickle.load(file)
except:
    model = None

# ================= CUSTOM CSS =================
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

/* Background */
.stApp{
    background: linear-gradient(
        135deg,
        #89f7fe 0%,
        #66a6ff 30%,
        #a18cd1 70%,
        #fbc2eb 100%
    );
}

/* Main Card */
.main-card{
    background: rgba(255,255,255,0.22);
    backdrop-filter: blur(16px);
    padding: 35px;
    border-radius: 25px;
    box-shadow: 0px 8px 32px rgba(31,38,135,0.25);
    margin-bottom: 25px;
}

/* Title */
.title{
    text-align:center;
    font-size:3rem;
    font-weight:700;
    color:#0f172a;
}

/* Input Box */
.stNumberInput > div > div > input{
    border-radius:12px;
    font-size:18px;
}

/* Button */
.stButton > button{
    width:100%;
    background:linear-gradient(90deg,#4f46e5,#7c3aed);
    color:white;
    border:none;
    border-radius:15px;
    padding:14px;
    font-size:18px;
    font-weight:600;
    transition:0.3s;
}

.stButton > button:hover{
    transform:translateY(-2px);
    box-shadow:0px 10px 25px rgba(79,70,229,0.4);
}

/* Result Card */
.prediction-card{
    background: linear-gradient(
        135deg,
        #00c9ff,
        #92fe9d
    );
    padding:30px;
    border-radius:20px;
    text-align:center;
    margin-top:25px;
    color:#0f172a;
    box-shadow:0px 10px 30px rgba(0,0,0,0.15);
}

.prediction-card h3{
    margin-bottom:10px;
}

.prediction-card h1{
    font-size:3.5rem;
    margin:0;
}

/* Footer */
.footer{
    text-align:center;
    margin-top:30px;
    color:#1e293b;
    font-weight:600;
}

</style>
""", unsafe_allow_html=True)

# ================= HEADER =================
st.markdown("""
<div class="main-card">
    <div class="title">🚖 Taxi Cost Predictor</div>
</div>
""", unsafe_allow_html=True)

# ================= INPUT =================
distance = st.number_input(
    "📍 Enter Distance (KM)",
    min_value=0.1,
    value=5.0,
    step=0.1
)

# ================= PREDICTION =================
if st.button("✨ Predict Cost"):

    if model is not None:
        prediction = model.predict(np.array([[distance]]))[0]
    else:
        prediction = distance * 15

    st.markdown(f"""
    <div class="prediction-card">
        <h3>Estimated Cost</h3>
        <h1>₹ {prediction:.2f}</h1>
    </div>
    """, unsafe_allow_html=True)

# ================= FOOTER =================
st.markdown("""
<div class="footer">
    🚀 Built with Streamlit
</div>
""", unsafe_allow_html=True)