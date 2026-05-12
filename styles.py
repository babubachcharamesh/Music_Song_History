import streamlit as st

def apply_custom_styles():
    st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Cinzel:wght@400;700&family=Rajdhani:wght@300;500;700&display=swap');

/* Main background with animated gradient */
.stApp {
background: linear-gradient(135deg, #0a0a1a 0%, #1a0a2e 25%, #16213e 50%, #0f3460 75%, #1a1a2e 100%);
background-attachment: fixed;
}

/* Custom headers */
.main-title {
font-family: 'Orbitron', sans-serif;
font-size: 3.5rem;
font-weight: 900;
text-align: center;
background: linear-gradient(90deg, #ff006e, #8338ec, #3a86ff, #06ffa5, #ffbe0b);
background-size: 300% 300%;
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
animation: gradientShift 8s ease infinite;
text-shadow: 0 0 30px rgba(131, 56, 236, 0.5);
margin-bottom: 0.5rem;
}

@keyframes gradientShift {
0% { background-position: 0% 50%; }
50% { background-position: 100% 50%; }
100% { background-position: 0% 50%; }
}

.subtitle {
font-family: 'Rajdhani', sans-serif;
font-size: 1.3rem;
text-align: center;
color: #a0a0c0;
letter-spacing: 3px;
text-transform: uppercase;
margin-bottom: 2rem;
}

.era-title {
font-family: 'Cinzel', serif;
font-size: 2.2rem;
color: #ffd700;
text-shadow: 0 0 20px rgba(255, 215, 0, 0.3);
border-bottom: 2px solid rgba(255, 215, 0, 0.3);
padding-bottom: 10px;
margin-top: 30px;
}

.section-card {
background: rgba(255, 255, 255, 0.03);
backdrop-filter: blur(10px);
border: 1px solid rgba(255, 255, 255, 0.1);
border-radius: 15px;
padding: 25px;
margin: 15px 0;
box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
transition: all 0.3s ease;
}

.section-card:hover {
border-color: rgba(131, 56, 236, 0.5);
box-shadow: 0 12px 40px rgba(131, 56, 236, 0.2);
transform: translateY(-2px);
}

.metric-box {
background: linear-gradient(135deg, rgba(131, 56, 236, 0.2), rgba(58, 134, 255, 0.2));
border-radius: 12px;
padding: 20px;
text-align: center;
border: 1px solid rgba(131, 56, 236, 0.3);
}

.metric-value {
font-family: 'Orbitron', sans-serif;
font-size: 2rem;
color: #06ffa5;
font-weight: 700;
}

.metric-label {
font-family: 'Rajdhani', sans-serif;
color: #a0a0c0;
font-size: 0.9rem;
text-transform: uppercase;
letter-spacing: 2px;
}

.timeline-dot {
width: 20px;
height: 20px;
border-radius: 50%;
background: linear-gradient(135deg, #ff006e, #8338ec);
box-shadow: 0 0 15px rgba(255, 0, 110, 0.6);
display: inline-block;
margin-right: 10px;
}

.quote-box {
border-left: 4px solid #ff006e;
padding-left: 20px;
font-style: italic;
color: #d0d0e0;
font-size: 1.1rem;
margin: 20px 0;
}

.highlight-text {
background: linear-gradient(90deg, #ff006e, #8338ec);
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
font-weight: 700;
}

.stTabs [data-baseweb="tab-list"] {
gap: 10px;
}

.stTabs [data-baseweb="tab"] {
background: rgba(255, 255, 255, 0.05);
border-radius: 10px 10px 0 0;
padding: 10px 20px;
font-family: 'Rajdhani', sans-serif;
font-weight: 600;
color: #a0a0c0;
}

.stTabs [aria-selected="true"] {
background: linear-gradient(135deg, rgba(131, 56, 236, 0.3), rgba(58, 134, 255, 0.3)) !important;
color: #ffffff !important;
}

/* Scrollbar styling */
::-webkit-scrollbar {
width: 8px;
}

::-webkit-scrollbar-track {
background: #0a0a1a;
}

::-webkit-scrollbar-thumb {
background: linear-gradient(180deg, #8338ec, #3a86ff);
border-radius: 4px;
}

.stButton>button {
background: linear-gradient(135deg, #8338ec, #3a86ff);
color: white;
border: none;
border-radius: 25px;
padding: 12px 30px;
font-family: 'Orbitron', sans-serif;
font-weight: 700;
text-transform: uppercase;
letter-spacing: 2px;
transition: all 0.3s ease;
}

.stButton>button:hover {
transform: scale(1.05);
box-shadow: 0 0 30px rgba(131, 56, 236, 0.6);
}

.stSlider > div > div > div > div {
background: linear-gradient(90deg, #ff006e, #8338ec, #3a86ff);
}

/* Custom info boxes */
.info-neuro { border-left: 4px solid #06ffa5; background: rgba(6, 255, 165, 0.05); }
.info-econ { border-left: 4px solid #ffbe0b; background: rgba(255, 190, 11, 0.05); }
.info-tech { border-left: 4px solid #3a86ff; background: rgba(58, 134, 255, 0.05); }
.info-culture { border-left: 4px solid #ff006e; background: rgba(255, 0, 110, 0.05); }

.pulse-animation {
animation: pulse 2s infinite;
}

@keyframes pulse {
0% { opacity: 1; }
50% { opacity: 0.5; }
100% { opacity: 1; }
}
</style>
""", unsafe_allow_html=True)
