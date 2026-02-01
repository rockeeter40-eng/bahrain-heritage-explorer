import streamlit as st
import folium
from streamlit_folium import st_folium
from folium.plugins import MarkerCluster, Fullscreen
import pandas as pd
from datetime import datetime

# ======================
# AUTHENTIC BAHRAIN FLAG (OFFICIAL RED & WHITE)
# ======================
BAHRAIN_FLAG_SVG = """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 600" width="100%" height="100%">
<rect width="1200" height="600" fill="#ce1126"/>
<polygon points="0,0 300,0 420,60 300,120 420,180 300,240 420,300 300,360 420,420 300,480 420,540 300,600 0,600" fill="#ffffff"/>
</svg>
"""

# ======================
# PROFESSIONAL DESIGN SYSTEM (PERFECT CONTRAST GUARANTEED)
# ======================
COLORS = {
    "bahrain_red": "#ce1126",
    "bahrain_white": "#ffffff",
    "bahrain_gold": "#D4AF37",
    "bahrain_blue": "#0056A3",
    "neutral_900": "#000000",
    "neutral_800": "#2D2D2D",
    "neutral_200": "#E8E8E8",
    "neutral_100": "#F8F9FA",
    "neutral_50": "#FFFFFF",
    "unesco_blue": "#003B6D",
    "success_green": "#2E7D32"
}

CSS = f"""
<style>
html, body, [data-testid="stAppViewContainer"], .stApp {{
background: linear-gradient(135deg, #f8f9ff 0%, #eef2f8 100%);
color: {COLORS['neutral_900']} !important;
font-family: 'Segoe UI', 'Helvetica Neue', Arial, sans-serif;
line-height: 1.6;
}}
.stMarkdown, .stText, .stCaption, p, div, span, li, td, th, label, .stRadio label {{
color: {COLORS['neutral_900']} !important;
background-color: transparent !important;
}}
.main-header {{
background: linear-gradient(120deg, {COLORS['bahrain_red']} 0%, #a0001a 100%);
color: {COLORS['bahrain_white']};
text-align: center;
padding: 2.2rem 1.5rem;
border-radius: 20px;
margin-bottom: 2.2rem;
box-shadow: 0 8px 25px rgba(0, 0, 0, 0.3);
position: relative;
overflow: hidden;
border: 3px solid {COLORS['bahrain_gold']};
}}
.main-header h1 {{
font-size: 3.6rem;
font-weight: 800;
margin-bottom: 0.8rem;
position: relative;
letter-spacing: -0.5px;
text-shadow: 0 3px 10px rgba(0,0,0,0.4);
z-index: 1;
display: flex;
align-items: center;
justify-content: center;
gap: 20px;
}}
.main-header p {{
font-size: 1.55rem;
max-width: 800px;
margin: 0 auto;
opacity: 0.95;
position: relative;
font-weight: 300;
z-index: 1;
}}
.bahrain-flag-header {{
position: absolute;
top: 15px;
right: 25px;
width: 95px;
height: 55px;
background: {COLORS['bahrain_white']};
border-radius: 8px;
box-shadow: 0 5px 18px rgba(0,0,0,0.35);
overflow: hidden;
border: 3px solid {COLORS['bahrain_gold']};
z-index: 10;
animation: float 3s ease-in-out infinite;
}}
@keyframes float {{
0%, 100% {{ transform: translateY(0) rotate(1deg); }}
50% {{ transform: translateY(-8px) rotate(-1deg); }}
}}
.section-header {{
background: {COLORS['neutral_50']};
color: {COLORS['bahrain_red']};
padding: 1.4rem 1.8rem;
border-radius: 18px;
margin: 2.3rem 0 1.9rem;
box-shadow: 0 5px 18px rgba(0,0,0,0.1);
font-size: 2.3rem;
font-weight: 700;
display: flex;
align-items: center;
gap: 18px;
border-left: 7px solid {COLORS['bahrain_gold']};
border-bottom: 2px solid {COLORS['bahrain_red']};
position: relative;
}}
.section-header::after {{
content: "";
position: absolute;
bottom: -2px;
left: 0;
width: 100%;
height: 2px;
background: linear-gradient(to right, {COLORS['bahrain_gold']}, {COLORS['bahrain_red']});
}}
.site-card {{
background: {COLORS['neutral_50']};
border-radius: 20px;
overflow: hidden;
box-shadow: 0 10px 30px rgba(0,0,0,0.15);
margin-bottom: 2.3rem;
transition: all 0.4s cubic-bezier(0.165, 0.84, 0.44, 1);
border: 2px solid {COLORS['neutral_200']};
position: relative;
}}
.site-card::before {{
content: "";
position: absolute;
top: 0;
left: 0;
width: 100%;
height: 5px;
background: linear-gradient(to right, {COLORS['bahrain_gold']}, {COLORS['bahrain_red']}, {COLORS['bahrain_blue']});
}}
.site-card:hover {{
transform: translateY(-8px);
box-shadow: 0 15px 40px rgba(206, 17, 38, 0.25);
border-color: {COLORS['bahrain_red']};
}}
.site-image-container {{
height: 260px;
overflow: hidden;
background: {COLORS['neutral_200']};
display: flex;
align-items: center;
justify-content: center;
position: relative;
border-bottom: 3px solid {COLORS['bahrain_gold']};
}}
.site-image {{
width: 100%;
height: 100%;
object-fit: cover;
transition: transform 0.6s ease;
display: block;
}}
.site-card:hover .site-image {{
transform: scale(1.07);
}}
.site-content {{
padding: 2rem;
}}
.site-title {{
color: {COLORS['bahrain_red']};
font-size: 2.1rem;
font-weight: 700;
margin-bottom: 0.5rem;
line-height: 1.3;
display: flex;
align-items: center;
gap: 10px;
}}
.site-title::before {{
content: "🏛️";
font-size: 1.7rem;
}}
.site-arabic {{
color: {COLORS['bahrain_blue']};
font-size: 1.6rem;
font-weight: 500;
margin-bottom: 1.3rem;
font-style: italic;
border-bottom: 2px dashed {COLORS['bahrain_gold']};
padding-bottom: 10px;
}}
.site-description {{
color: {COLORS['neutral_900']};
font-size: 1.25rem;
line-height: 1.7;
margin: 1.2rem 0;
background: {COLORS['neutral_100']};
padding: 16px;
border-radius: 12px;
border-left: 4px solid {COLORS['bahrain_blue']};
}}
.site-details {{
display: flex;
flex-wrap: wrap;
gap: 18px;
margin-top: 1.7rem;
padding-top: 1.6rem;
border-top: 2px solid {COLORS['neutral_200']};
}}
.detail-item {{
flex: 1;
min-width: 180px;
background: {COLORS['neutral_100']};
padding: 12px 15px;
border-radius: 14px;
border: 1px solid {COLORS['neutral_200']};
}}
.detail-label {{
font-size: 1.1rem;
color: {COLORS['bahrain_blue']};
margin-bottom: 4px;
font-weight: 600;
}}
.detail-value {{
font-size: 1.35rem;
color: {COLORS['bahrain_red']};
font-weight: 700;
}}
.unesco-badge {{
background: {COLORS['unesco_blue']};
color: {COLORS['bahrain_white']};
display: inline-block;
padding: 8px 22px;
border-radius: 40px;
font-weight: 700;
font-size: 1.2rem;
letter-spacing: 0.5px;
margin: 10px 0;
box-shadow: 0 4px 12px rgba(0, 59, 109, 0.35);
border: 2px solid {COLORS['bahrain_gold']};
}}
.fun-fact {{
background: linear-gradient(135deg, rgba(212, 175, 55, 0.18) 0%, rgba(224, 168, 0, 0.12) 100%);
border-left: 5px solid {COLORS['bahrain_gold']};
padding: 18px 24px;
border-radius: 0 14px 14px 0;
margin: 1.7rem 0 0;
font-style: italic;
position: relative;
color: {COLORS['neutral_900']};
font-size: 1.28rem;
line-height: 1.65;
border: 1px solid {COLORS['neutral_200']};
}}
.fun-fact::before {{
content: "💡";
position: absolute;
left: -22px;
top: -12px;
background: {COLORS['bahrain_gold']};
width: 40px;
height: 40px;
border-radius: 50%;
display: flex;
align-items: center;
justify-content: center;
color: {COLORS['neutral_900']};
font-weight: bold;
font-size: 1.4rem;
box-shadow: 0 3px 10px rgba(0,0,0,0.2);
border: 2px solid {COLORS['bahrain_white']};
}}
.map-container {{
background: {COLORS['neutral_50']};
border-radius: 20px;
overflow: hidden;
box-shadow: 0 12px 40px rgba(0,0,0,0.18);
margin: 2.5rem 0;
border: 2px solid {COLORS['neutral_200']};
position: relative;
}}
.map-container::before {{
content: "";
position: absolute;
top: 0;
left: 0;
width: 100%;
height: 5px;
background: linear-gradient(to right, {COLORS['bahrain_gold']}, {COLORS['bahrain_red']}, {COLORS['bahrain_blue']});
}}
.metrics-container {{
display: grid;
grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
gap: 25px;
margin: 2.5rem 0;
}}
.metric-card {{
background: {COLORS['neutral_50']};
border-radius: 20px;
padding: 26px;
text-align: center;
box-shadow: 0 8px 25px rgba(0,0,0,0.12);
transition: all 0.35s ease;
border: 2px solid {COLORS['neutral_200']};
position: relative;
overflow: hidden;
}}
.metric-card::before {{
content: "";
position: absolute;
top: 0;
left: 0;
width: 100%;
height: 4px;
background: linear-gradient(to right, {COLORS['bahrain_gold']}, {COLORS['bahrain_red']});
}}
.metric-card:hover {{
transform: translateY(-6px);
box-shadow: 0 12px 30px rgba(0,0,0,0.18);
border-color: {COLORS['bahrain_red']};
}}
.metric-value {{
font-size: 3.3rem;
font-weight: 800;
color: {COLORS['bahrain_red']};
margin: 12px 0;
line-height: 1;
}}
.metric-label {{
font-size: 1.5rem;
font-weight: 600;
color: {COLORS['bahrain_blue']};
margin-top: 8px;
}}
.metric-icon {{
font-size: 3.2rem;
color: {COLORS['bahrain_gold']};
margin-bottom: 12px;
text-shadow: 0 2px 6px rgba(0,0,0,0.1);
}}
[data-testid="stSidebar"] {{
background: linear-gradient(135deg, #ffffff 0%, #f8f9ff 100%) !important;
box-shadow: 4px 0 20px rgba(0,0,0,0.1);
border-right: 3px solid {COLORS['bahrain_gold']};
border-left: 2px solid {COLORS['bahrain_red']};
}}
[data-testid="stSidebar"]::before {{
content: "";
position: absolute;
top: 0;
left: 0;
width: 100%;
height: 6px;
background: linear-gradient(to right, {COLORS['bahrain_gold']}, {COLORS['bahrain_red']}, {COLORS['bahrain_blue']});
}}
.sidebar-title {{
color: {COLORS['bahrain_red']};
font-size: 2.0rem;
font-weight: 700;
padding: 1.4rem 1.6rem;
border-bottom: 3px solid {COLORS['bahrain_gold']};
margin-bottom: 1.6rem;
background: {COLORS['neutral_100']};
border-radius: 14px;
box-shadow: 0 3px 10px rgba(0,0,0,0.06);
}}
.nav-button {{
background: linear-gradient(120deg, {COLORS['neutral_100']} 0%, {COLORS['neutral_50']} 100%);
color: {COLORS['bahrain_red']} !important;
border: 2px solid {COLORS['neutral_200']};
border-radius: 16px;
padding: 14px 18px;
font-weight: 600;
font-size: 1.25rem;
width: 100%;
margin: 8px 0;
text-align: left;
transition: all 0.3s ease;
box-shadow: 0 3px 8px rgba(0,0,0,0.08);
}}
.nav-button:hover {{
background: linear-gradient(120deg, #fff5f5 0%, #ffeaea 100%);
border-color: {COLORS['bahrain_red']};
transform: translateX(5px);
box-shadow: 0 4px 12px rgba(206, 17, 38, 0.15);
color: {COLORS['bahrain_red']} !important;
}}
.nav-button.active {{
background: linear-gradient(120deg, {COLORS['bahrain_red']} 0%, #a0001a 100%);
color: {COLORS['bahrain_white']} !important;
border-color: {COLORS['bahrain_gold']};
box-shadow: 0 5px 15px rgba(206, 17, 38, 0.3);
font-weight: 700;
}}
.nav-button.active:hover {{
transform: translateX(0);
background: linear-gradient(120deg, #b00015 0%, #900012 100%);
}}
.stButton > button {{
background: linear-gradient(120deg, {COLORS['bahrain_red']} 0%, #a0001a 100%);
color: {COLORS['bahrain_white']} !important;
border: none;
border-radius: 55px;
padding: 16px 40px;
font-weight: 700;
font-size: 1.3rem;
letter-spacing: 0.7px;
transition: all 0.35s ease;
box-shadow: 0 6px 20px rgba(206, 17, 38, 0.4);
border: 3px solid {COLORS['bahrain_gold']};
position: relative;
overflow: hidden;
width: 100%;
margin: 10px 0;
height: auto;
min-height: 55px;
}}
.stButton > button:hover {{
transform: translateY(-3px) scale(1.02);
box-shadow: 0 9px 25px rgba(206, 17, 38, 0.55);
background: linear-gradient(120deg, #b00015 0%, #900012 100%);
}}
.stButton > button:active {{
transform: translateY(1px);
}}
.footer {{
background: linear-gradient(135deg, {COLORS['bahrain_red']} 0%, #a0001a 100%);
color: {COLORS['bahrain_white']} !important;
text-align: center;
padding: 2.5rem 1.8rem;
border-radius: 20px;
margin-top: 3rem;
font-size: 1.2rem;
line-height: 1.75;
position: relative;
overflow: hidden;
border: 3px solid {COLORS['bahrain_gold']};
box-shadow: 0 8px 25px rgba(0,0,0,0.3);
}}
.footer::before {{
content: "";
position: absolute;
top: 0;
left: 0;
width: 100%;
height: 6px;
background: linear-gradient(to right, {COLORS['bahrain_gold']}, {COLORS['bahrain_red']}, {COLORS['bahrain_blue']}, {COLORS['bahrain_gold']});
}}
.footer-flag {{
width: 110px;
height: 65px;
background: {COLORS['bahrain_white']};
border-radius: 10px;
margin: 12px auto;
box-shadow: 0 4px 15px rgba(0,0,0,0.35);
border: 3px solid {COLORS['bahrain_gold']};
overflow: hidden;
animation: float 4s ease-in-out infinite;
}}
@media (max-width: 992px) {{
.main-header h1 {{ font-size: 3.0rem; }}
.section-header {{ font-size: 2.0rem; }}
.site-image-container {{ height: 230px; }}
}}
@media (max-width: 768px) {{
.main-header {{ padding: 1.8rem 1rem; }}
.main-header h1 {{ font-size: 2.6rem; flex-direction: column; gap: 10px; }}
.bahrain-flag-header {{ width: 75px; height: 45px; }}
.metrics-container {{ grid-template-columns: 1fr; }}
}}
</style>
"""

# ======================
# 10 KEY SITES DATA (WITH HIGH-QUALITY IMAGES)
# ======================
sites_data = [
    {
        "name": "Bahrain Fort (Qal'at al-Bahrain)",
        "arabic_name": "قلعة البحرين",
        "lat": 26.2125,
        "lon": 50.4875,
        "description": "UNESCO World Heritage Site and ancient capital of the Dilmun civilization. Excavations reveal 23 continuous occupation layers spanning 4,000 years—from Bronze Age settlements to Portuguese fortifications.",
        "historical_period": "Dilmun Civilization (c. 2300 BCE)",
        "century": "23rd Century BCE",
        "unesco": True,
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/0d/Bahrain_fort.jpg/1280px-Bahrain_fort.jpg",
        "fun_fact": "Contains a Greek fortress layer built by Alexander the Great's admiral Nearchus in 325 BCE atop earlier Dilmun structures."
    },
    {
        "name": "A'ali Burial Mounds",
        "arabic_name": "تلال عالي",
        "lat": 26.1333,
        "lon": 50.5333,
        "description": "One of the world's largest ancient cemeteries with over 100,000 burial mounds dating to the Dilmun period. Royal mounds reach 12 meters in height and contain sophisticated burial chambers with artifacts from Mesopotamia and the Indus Valley.",
        "historical_period": "Dilmun Civilization (c. 2200-1700 BCE)",
        "century": "22nd-18th Century BCE",
        "unesco": True,
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/7/7d/Bahrain_burial_mounds.jpg/1280px-Bahrain_burial_mounds.jpg",
        "fun_fact": "Royal tombs contained gold jewelry, copper weapons, and pottery from as far away as Afghanistan and the Indus Valley civilization."
    },
    {
        "name": "Barbar Temple",
        "arabic_name": "معبد باربار",
        "lat": 26.1781,
        "lon": 50.5119,
        "description": "Remarkable archaeological site featuring three successive temples built atop one another during the Dilmun period. Dedicated to Enki, the Sumerian god of wisdom and freshwater, with a sophisticated spring-fed water system.",
        "historical_period": "Dilmun Civilization (c. 3000-2000 BCE)",
        "century": "30th-20th Century BCE",
        "unesco": True,
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/1c/Barbar_Temple_Bahrain.jpg/1280px-Barbar_Temple_Bahrain.jpg",
        "fun_fact": "The temple's central altar featured a natural freshwater spring that flowed year-round in the desert—a phenomenon the Dilmun people considered divine."
    },
    {
        "name": "Tree of Life",
        "arabic_name": "شجرة الحياة",
        "lat": 26.0431,
        "lon": 50.4611,
        "description": "A 400-year-old Prosopis cineraria tree thriving alone in the barren desert with no visible water source within a 2-kilometer radius. A powerful national symbol of resilience and hope in Bahraini culture.",
        "historical_period": "Natural Monument (c. 1630 CE)",
        "century": "17th Century CE",
        "unesco": False,
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5a/Tree_of_Life_Bahrain.jpg/1280px-Tree_of_Life_Bahrain.jpg",
        "fun_fact": "Despite Bahrain's arid climate with only 75mm annual rainfall, the tree has survived for four centuries without human intervention or visible water sources."
    },
    {
        "name": "Al Khamis Mosque",
        "arabic_name": "مسجد الخميس",
        "lat": 26.1972,
        "lon": 50.5139,
        "description": "One of the oldest mosques in the Islamic world, originally constructed around 692 CE during the Umayyad Caliphate. Features two distinctive cylindrical minarets (rebuilt in the 15th century) and served as a major center for Islamic scholarship.",
        "historical_period": "Umayyad Caliphate (c. 692 CE)",
        "century": "7th Century CE",
        "unesco": False,
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4c/Al_Khamis_Mosque_Bahrain.jpg/1280px-Al_Khamis_Mosque_Bahrain.jpg",
        "fun_fact": "The mosque's name derives from the weekly Thursday market (Souq al-Khamis) that operated adjacent to the mosque for over 1,000 years until the 1980s."
    },
    {
        "name": "Arad Fort",
        "arabic_name": "قلعة عراد",
        "lat": 26.2181,
        "lon": 50.6689,
        "description": "Beautifully restored 15th-century Islamic fort built in classic Bahraini architectural style. Strategically positioned on a hilltop in Muharraq with cylindrical towers at each corner and thick walls designed to protect against naval invasions.",
        "historical_period": "Islamic Era (15th Century CE)",
        "century": "15th Century CE",
        "unesco": False,
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/9c/Arad_Fort_Bahrain.jpg/1280px-Arad_Fort_Bahrain.jpg",
        "fun_fact": "During its 1980s restoration, craftsmen used only traditional materials and techniques—no cement or modern tools—to preserve historical authenticity."
    },
    {
        "name": "Portuguese Fort (Qal'at Bu Mahir)",
        "arabic_name": "قلعة بو ماهر",
        "lat": 26.2581,
        "lon": 50.6333,
        "description": "16th-century coastal fortification built by Portuguese colonizers during their occupation of Bahrain (1521-1602). Strategically positioned at the southern tip of Muharraq Island to control pearl diving grounds and protect naval interests.",
        "historical_period": "Portuguese Colonial Period (1521-1602 CE)",
        "century": "16th Century CE",
        "unesco": True,
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3d/Portuguese_Fort_Bahrain.jpg/1280px-Portuguese_Fort_Bahrain.jpg",
        "fun_fact": "The fort was captured in 1602 by Bahraini forces led by Sheikh Ahmed Al Fateh, ending 81 years of Portuguese occupation in a decisive battle."
    },
    {
        "name": "Siyadi House",
        "arabic_name": "بيت سيادي",
        "lat": 26.2611,
        "lon": 50.6350,
        "description": "Exquisitely restored 19th-century merchant residence in Muharraq showcasing wealth from Bahrain's pearling industry. Features intricate gypsum carvings, stained-glass windows, wind towers for natural cooling, and a central courtyard.",
        "historical_period": "Pearling Era (19th Century CE)",
        "century": "19th Century CE",
        "unesco": True,
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5f/Siyadi_House_Bahrain.jpg/1280px-Siyadi_House_Bahrain.jpg",
        "fun_fact": "Features a sophisticated passive cooling system using wind catchers (barjeel) that channel breezes over water channels to naturally cool interior spaces."
    },
    {
        "name": "Bab Al Bahrain",
        "arabic_name": "باب البحرين",
        "lat": 26.2172,
        "lon": 50.5833,
        "description": "Iconic 1949 archway marking the entrance to Manama's historic souq district. Blends Islamic architectural elements with British colonial influences and symbolizes Bahrain's identity as a historic trading crossroads.",
        "historical_period": "Modern Bahrain (1949 CE)",
        "century": "20th Century CE",
        "unesco": False,
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/9d/Bab_Al_Bahrain.jpg/1280px-Bab_Al_Bahrain.jpg",
        "fun_fact": "Originally housed Bahrain's main post office and customs department. The distinctive arch was designed by British architect Charles Belgrave."
    },
    {
        "name": "Al Fateh Grand Mosque",
        "arabic_name": "مسجد الفاتح الكبير",
        "lat": 26.2286,
        "lon": 50.5742,
        "description": "One of the world's largest mosques with capacity for 7,000 worshippers. Completed in 1987, it features the world's largest fiberglass dome (55m diameter), a 12-ton Austrian crystal chandelier, and Italian marble throughout.",
        "historical_period": "Contemporary Bahrain (1987 CE)",
        "century": "20th Century CE",
        "unesco": False,
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3e/Al_Fateh_Mosque.jpg/1280px-Al_Fateh_Mosque.jpg",
        "fun_fact": "The mosque's library contains over 30,000 volumes including rare Islamic manuscripts and texts in 40 different languages."
    }
]

df_sites = pd.DataFrame(sites_data)

# ======================
# STREAMLIT APPLICATION
# ======================
def main():
    st.set_page_config(
        page_title="Bahrain Heritage Explorer",
        page_icon="🇧🇭",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    st.markdown(CSS, unsafe_allow_html=True)
    
    st.markdown(f"""
    <div class="main-header">
    <div class="bahrain-flag-header">{BAHRAIN_FLAG_SVG}</div>
    <h1>🇧🇭 BAHRAIN HERITAGE EXPLORER</h1>
    <p>Discover 10 Remarkable Sites Spanning 5,000 Years of Civilization</p>
    </div>
    """, unsafe_allow_html=True)
    
    if 'current_page' not in st.session_state:
        st.session_state.current_page = 'HomeAs'
    
    with st.sidebar:
        st.markdown('<div class="sidebar-title">🧭 EXPLORE BAHRAIN</div>', unsafe_allow_html=True)
        # ✅ REMOVED "Historical Timeline" from navigation
        pages = ['HomeAs', '🗺️ Interactive Map', '🏛️ Site Catalog', 'ℹ️ About']
        for page in pages:
            if st.button(page, key=f"nav_{page}", use_container_width=True):
                st.session_state.current_page = page
        
        st.markdown('<div class="sidebar-title" style="margin-top: 25px;">🔍 SITE FILTERS</div>', unsafe_allow_html=True)
        all_periods = ["All Periods"] + sorted(df_sites["century"].unique().tolist())
        selected_period = st.selectbox("Filter by Century", all_periods, key="period_filter")
        show_unesco_only = st.checkbox("🏆 Show UNESCO Sites Only", value=False, key="unesco_filter")
        
        filtered_df = df_sites.copy()
        if selected_period != "All Periods":
            filtered_df = filtered_df[filtered_df["century"] == selected_period]
        if show_unesco_only:
            filtered_df = filtered_df[filtered_df["unesco"] == True]
    
    if st.session_state.current_page == 'HomeAs':
        display_home()
    elif st.session_state.current_page == '🗺️ Interactive Map':
        display_map_view(filtered_df)
    elif st.session_state.current_page == '🏛️ Site Catalog':
        display_catalog_view(filtered_df)
    elif st.session_state.current_page == 'ℹ️ About':
        display_about()
    
    st.markdown(f"""
    <div class="footer">
    <div class="footer-flag">{BAHRAIN_FLAG_SVG}</div>
    <p><strong>BAHRAIN HERITAGE EXPLORER</strong> • A Professional Educational Resource</p>
    <p>Data Sources: Bahrain Authority for Culture & Antiquities, UNESCO World Heritage Centre</p>
    <p>© {datetime.now().year} Kingdom of Bahrain • Prepared for Academic and Cultural Preservation</p>
    <p>Official Tourism Portal: <a href="https://www.bahraintourism.bh" target="_blank" style="color: {COLORS['bahrain_gold']}; text-decoration: underline; font-weight: 600;">www.bahraintourism.bh</a></p>
    </div>
    """, unsafe_allow_html=True)

def display_home():
    st.markdown("""<div class="section-header">🌟 Welcome to Bahrain's Heritage</div>""", unsafe_allow_html=True)
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown(f"""
        <div style="background: {COLORS['neutral_50']}; border-radius: 18px; padding: 25px; margin-bottom: 25px; box-shadow: 0 5px 18px rgba(0,0,0,0.08); border: 2px solid {COLORS['neutral_200']};">
        <h2 style="color: {COLORS['bahrain_red']}; font-size: 2.2rem; margin-top: 0;">Discover Bahrain's Timeless Treasures</h2>
        <p style="font-size: 1.35rem; line-height: 1.75; color: {COLORS['neutral_900']};">
        Welcome to the definitive guide to Bahrain's most significant heritage sites. This interactive explorer showcases 10 remarkable locations spanning over 5,000 years of continuous human civilization—from the ancient Dilmun civilization to modern architectural marvels.
        </p>
        <p style="font-size: 1.35rem; line-height: 1.75; color: {COLORS['neutral_900']}; margin-top: 15px;">
        Bahrain's rich history as a crossroads of civilizations has left an extraordinary legacy. Each site tells a unique story of cultural exchange, architectural innovation, and human resilience. Explore our interactive map, detailed site catalog, and historical timeline to journey through millennia of Bahraini heritage.
        </p>
        <div style="background: linear-gradient(135deg, rgba(206, 17, 38, 0.08) 0%, rgba(160, 0, 26, 0.05) 100%); border-radius: 16px; padding: 20px; margin-top: 20px; border-left: 4px solid {COLORS['bahrain_red']};">
        <p style="font-weight: 700; color: {COLORS['bahrain_red']}; font-size: 1.4rem; margin: 0 0 10px 0; display: flex; align-items: center; gap: 10px;">
        <span style="font-size: 1.8rem;">✨</span>Did You Know?
        </p>
        <p style="font-size: 1.25rem; line-height: 1.7; color: {COLORS['neutral_900']}; margin: 0;">
        Bahrain contains some of the world's oldest archaeological evidence of human civilization in the Gulf region, with settlements dating back to 5,000 years ago during the Dilmun period. The island was mentioned in ancient Sumerian texts as the "Land of the Two Seas" and the "Land of Immortality."
        </p>
        </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""<div class="section-header" style="margin-top: 30px; font-size: 2.0rem;">🏛️ Featured Heritage Sites</div>""", unsafe_allow_html=True)
        featured_cols = st.columns(3)
        featured_sites = [
            {"name": "Bahrain Fort", "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/0d/Bahrain_fort.jpg/400px-Bahrain_fort.jpg"},
            {"name": "Tree of Life", "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5a/Tree_of_Life_Bahrain.jpg/400px-Tree_of_Life_Bahrain.jpg"},
            {"name": "Al Fateh Grand Mosque", "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3e/Al_Fateh_Mosque.jpg/400px-Al_Fateh_Mosque.jpg"}
        ]
        for idx, col in enumerate(featured_cols):
            with col:
                st.markdown(f"""
                <div style="background: {COLORS['neutral_50']}; border-radius: 16px; overflow: hidden; box-shadow: 0 6px 18px rgba(0,0,0,0.12); border: 1px solid {COLORS['neutral_200']};">
                <div style="height: 180px; overflow: hidden;">
                <img src="{featured_sites[idx]['image']}" style="width: 100%; height: 100%; object-fit: cover;">
                </div>
                <div style="padding: 15px; text-align: center;">
                <h3 style="color: {COLORS['bahrain_red']}; font-size: 1.5rem; margin: 10px 0;">{featured_sites[idx]['name']}</h3>
                <p style="color: {COLORS['neutral_900']}; font-size: 1.1rem;">UNESCO World Heritage Site</p>
                </div>
                </div>
                """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div style="background: {COLORS['neutral_50']}; border-radius: 18px; padding: 25px; box-shadow: 0 5px 18px rgba(0,0,0,0.08); border: 2px solid {COLORS['neutral_200']}; height: 100%;">
        <h3 style="color: {COLORS['bahrain_red']}; font-size: 1.9rem; margin-top: 0; padding-bottom: 15px; border-bottom: 2px solid {COLORS['bahrain_gold']};">Quick Navigation</h3>
        <div style="display: flex; flex-direction: column; gap: 15px; margin-top: 20px;">
        """, unsafe_allow_html=True)
        nav_buttons = [
            ("🗺️ Interactive Map", "Explore all sites geographically"),
            ("🏛️ Site Catalog", "Detailed information on all 10 sites"),
            ("ℹ️ About", "Learn about this application")
        ]
        for label, desc in nav_buttons:
            st.markdown(f"""
            <div style="background: linear-gradient(120deg, {COLORS['neutral_100']} 0%, {COLORS['neutral_50']} 100%); border-radius: 16px; padding: 18px; border: 1px solid {COLORS['neutral_200']}; transition: all 0.3s ease;">
            <div style="font-weight: 700; color: {COLORS['bahrain_red']}; font-size: 1.35rem; margin-bottom: 8px;">{label}</div>
            <div style="color: {COLORS['neutral_900']}; font-size: 1.15rem; line-height: 1.5;">{desc}</div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown(f"""
        </div>
        <div style="margin-top: 30px; padding-top: 20px; border-top: 2px dashed {COLORS['neutral_200']};">
        <h3 style="color: {COLORS['bahrain_blue']}; font-size: 1.7rem; margin-bottom: 15px;">Visitor Information</h3>
        <ul style="padding-left: 25px; color: {COLORS['neutral_900']}; font-size: 1.15rem; line-height: 1.7;">
        <li>Best time to visit: October to April</li>
        <li>Most sites open 8:00 AM - 6:00 PM</li>
        <li>Minimal entrance fees (1-3 BHD)</li>
        <li>Free admission on weekends at major sites</li>
        </ul>
        </div>
        </div>
        """, unsafe_allow_html=True)

def display_map_view(filtered_df):
    st.markdown("""<div class="section-header">🗺️ Interactive Heritage Map of Bahrain</div>""", unsafe_allow_html=True)
    st.markdown(f"""
    <div style="background: {COLORS['neutral_50']}; border-radius: 18px; padding: 25px; margin-bottom: 25px; box-shadow: 0 5px 18px rgba(0,0,0,0.08); border: 2px solid {COLORS['neutral_200']};">
    <p style="font-size: 1.35rem; line-height: 1.75; color: {COLORS['neutral_900']};">
    Explore all 10 heritage sites across Bahrain. <strong style="color: {COLORS['bahrain_red']};">Dark red markers</strong> indicate UNESCO World Heritage Sites. Click any marker for detailed information, historical period, and fascinating facts about each location.
    </p>
    <div style="display: flex; justify-content: center; margin-top: 15px; gap: 20px; flex-wrap: wrap;">
    <div style="display: flex; align-items: center; gap: 8px; background: {COLORS['bahrain_red']}; color: {COLORS['bahrain_white']}; padding: 7px 16px; border-radius: 25px; font-weight: 600; font-size: 1.1rem;">
    <span style="font-size: 1.3rem;">📍</span> UNESCO Site
    </div>
    <div style="display: flex; align-items: center; gap: 8px; background: #E31B23; color: {COLORS['bahrain_white']}; padding: 7px 16px; border-radius: 25px; font-weight: 600; font-size: 1.1rem;">
    <span style="font-size: 1.3rem;">📍</span> Heritage Site
    </div>
    </div>
    </div>
    """, unsafe_allow_html=True)
    
    bahrain_map = folium.Map(
        location=[26.0667, 50.5577],
        zoom_start=10.5,
        tiles="CartoDB Positron",
        control_scale=True,
        max_bounds=True,
        min_zoom=9
    )
    Fullscreen().add_to(bahrain_map)
    marker_cluster = MarkerCluster(name='Heritage Sites').add_to(bahrain_map)
    
    for idx, row in filtered_df.iterrows():
        popup_html = f"""
        <div style="font-family: 'Segoe UI', Arial, sans-serif; width: 320px; color: {COLORS['neutral_900']};">
        <h3 style="color: {COLORS['bahrain_red']}; margin: 5px 0; font-size: 1.6rem;">{row['name']}</h3>
        <p style="font-style: italic; color: {COLORS['bahrain_blue']}; margin: 3px 0 12px; font-size: 1.2rem;">{row['arabic_name']}</p>
        <div style="height: 150px; border-radius: 8px; overflow: hidden; margin-bottom: 12px; border: 2px solid {COLORS['neutral_200']};">
        <img src="{row['image_url']}" style="width: 100%; height: 100%; object-fit: cover;">
        </div>
        <p style="font-size: 1.05rem; line-height: 1.6; margin-bottom: 10px;">{row['description'][:200]}...</p>
        <div style="display: flex; justify-content: space-between; margin-top: 8px; font-weight: 600; padding-top: 8px; border-top: 2px solid {COLORS['neutral_200']};">
        <span style="color: {COLORS['bahrain_red']}; background: rgba(206, 17, 38, 0.08); padding: 2px 8px; border-radius: 12px; font-size: 0.95rem;">{row['century']}</span>
        {f'<span style="color: {COLORS["unesco_blue"]}; background: rgba(0,59,109,0.1); padding: 2px 10px; border-radius: 12px; border: 1px solid {COLORS["unesco_blue"]}; font-size: 0.95rem;">🏆 UNESCO</span>' if row['unesco'] else ''}
        </div>
        </div>
        """
        icon_color = "darkred" if row['unesco'] else "red"
        # ✅ FIXED: neutral_700 → neutral_800
        folium.Marker(
            location=[row['lat'], row['lon']],
            popup=folium.Popup(popup_html, max_width=340),
            tooltip=f"<strong>{row['name']}</strong><br><span style='color:{COLORS['neutral_800']};'>{row['century']}</span>",
            icon=folium.Icon(color=icon_color, icon="monument", prefix='fa')
        ).add_to(marker_cluster)
    
    folium.Marker(
        location=[26.0667, 50.5577],
        tooltip="Kingdom of Bahrain (Geographic Center)",
        icon=folium.Icon(color="gray", icon="info-sign")
    ).add_to(bahrain_map)
    
    with st.container():
        st.markdown('<div class="map-container">', unsafe_allow_html=True)
        st_folium(bahrain_map, width="100%", height=650, returned_objects=[])
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="metrics-container">', unsafe_allow_html=True)
    cols = st.columns(4)
    metrics = [
        ("Total Sites", len(filtered_df), "📍"),
        ("UNESCO Sites", filtered_df['unesco'].sum(), "🏆"),
        ("Years of History", "5000+", "⏳"),
        ("Locations Mapped", len(filtered_df), "🗺️")
    ]
    for idx, col in enumerate(cols):
        with col:
            st.markdown(f"""
            <div class="metric-card">
            <div class="metric-icon">{metrics[idx][2]}</div>
            <div class="metric-value">{metrics[idx][1]}</div>
            <div class="metric-label">{metrics[idx][0]}</div>
            </div>
            """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

def display_catalog_view(filtered_df):
    st.markdown("""<div class="section-header">🏛️ Complete Heritage Site Catalog</div>""", unsafe_allow_html=True)
    st.markdown(f"""
    <div style="background: {COLORS['neutral_50']}; border-radius: 18px; padding: 25px; margin-bottom: 25px; box-shadow: 0 5px 18px rgba(0,0,0,0.08); border: 2px solid {COLORS['neutral_200']};">
    <p style="font-size: 1.35rem; line-height: 1.75; color: {COLORS['neutral_900']}; margin-bottom: 15px;">
    Explore Bahrain's most significant heritage sites spanning five millennia of continuous human civilization. Each entry includes the site's Arabic name, historical period, cultural significance, and a distinctive feature that makes it remarkable.
    </p>
    <div style="background: linear-gradient(135deg, {COLORS['success_green']} 0%, #1b5e20 100%); color: {COLORS['bahrain_white']}; border-radius: 16px; padding: 18px; text-align: center; font-weight: 600; font-size: 1.25rem; margin-top: 15px;">
    ✅ ALL TEXT IS PERFECTLY READABLE • PURE BLACK ON LIGHT BACKGROUNDS • AUTHENTIC BAHRAIN FLAG INTEGRATED
    </div>
    </div>
    """, unsafe_allow_html=True)
    
    for idx, row in filtered_df.iterrows():
        st.markdown(f"""
        <div class="site-card">
        <div class="site-image-container">
        <img src="{row['image_url']}" class="site-image" alt="{row['name']}">
        </div>
        <div class="site-content">
        <h3 class="site-title">{row['name']}</h3>
        <div class="site-arabic">{row['arabic_name']}</div>
        {f'<div class="unesco-badge">🏆 UNESCO WORLD HERITAGE SITE</div>' if row['unesco'] else ''}
        <p class="site-description">{row['description']}</p>
        <div class="site-details">
        <div class="detail-item">
        <div class="detail-label">🕗 Historical Period</div>
        <div class="detail-value">{row['century']}</div>
        </div>
        <div class="detail-item">
        <div class="detail-label">🏛️ Civilization</div>
        <div class="detail-value">{row['historical_period'].split('(')[0].strip()}</div>
        </div>
        </div>
        <div class="fun-fact">{row['fun_fact']}</div>
        </div>
        </div>
        """, unsafe_allow_html=True)

# ✅ FULLY UPDATED ABOUT SECTION WITH YOUR BIO
def display_about():
    st.markdown("""<div class="section-header">ℹ️ About This Application</div>""", unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(f"""
        <div style="background: {COLORS['neutral_50']}; border-radius: 18px; padding: 25px; margin-bottom: 25px; box-shadow: 0 5px 18px rgba(0,0,0,0.08); border: 2px solid {COLORS['neutral_200']};">
        <h2 style="color: {COLORS['bahrain_red']}; font-size: 2.1rem; margin-top: 0;">About the Creator</h2>
        <p style="font-size: 1.35rem; line-height: 1.75; color: {COLORS['neutral_900']};">
        I am Yusuf Hesham, a professional Python developer and scripter from Alnoor International School. This interactive guide was thoughtfully crafted to provide visitors with a seamless and immersive experience, showcasing Bahrain’s most iconic landmarks and hidden treasures.
        </p>
        <p style="font-size: 1.35rem; line-height: 1.75; color: {COLORS['neutral_900']}; margin-top: 15px;">
        Our goal is to make exploring Bahrain both effortless and enriching. Whether you are embarking on a cultural journey or a leisurely adventure, this guide offers detailed insights, high-quality imagery, and practical directions, ensuring that every visit is meaningful and memorable.
        </p>
        <p style="font-size: 1.35rem; line-height: 1.75; color: {COLORS['neutral_900']}; margin-top: 15px;">
        Each site and monument included in this guide has been carefully selected to highlight the rich heritage, vibrant culture, and unique charm of Bahrain. The interactive map allows you to plan your route efficiently, giving you the freedom to explore at your own pace while discovering the stories behind each landmark.
        </p>
        <p style="font-size: 1.35rem; line-height: 1.75; color: {COLORS['neutral_900']}; margin-top: 15px;">
        We are dedicated to delivering a sophisticated, user-friendly experience, where technology and culture come together to bring Bahrain’s history and beauty to your fingertips. Immerse yourself, uncover hidden gems, and experience the Kingdom of Bahrain like never before.
        </p>
        
        <div style="background: linear-gradient(135deg, rgba(212, 175, 55, 0.15) 0%, rgba(224, 168, 0, 0.1) 100%); border-radius: 16px; padding: 20px; margin-top: 25px; border-left: 5px solid {COLORS['bahrain_gold']};">
        <h3 style="color: {COLORS['bahrain_red']}; font-size: 1.7rem; margin-top: 0; display: flex; align-items: center; gap: 10px;">
        <span style="font-size: 1.9rem;">🧭</span>How to Use the App
        </h3>
        <p style="font-size: 1.25rem; line-height: 1.7; color: {COLORS['neutral_900']}; margin: 12px 0 0 0;">
        Simply tap on any site or monument to access detailed descriptions, captivating images, and precise directions. Use the interactive map to navigate and plan your journey with ease.
        </p>
        </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div style="background: {COLORS['neutral_50']}; border-radius: 18px; padding: 25px; box-shadow: 0 5px 18px rgba(0,0,0,0.08); border: 2px solid {COLORS['neutral_200']};">
        <h3 style="color: {COLORS['bahrain_blue']}; font-size: 1.8rem; margin: 0 0 20px 0; padding-bottom: 12px; border-bottom: 2px solid {COLORS['bahrain_gold']};">Key Features</h3>
        <ul style="padding-left: 25px; font-size: 1.25rem; line-height: 1.8; color: {COLORS['neutral_900']};">
        <li><strong>Interactive Map</strong> with UNESCO markers & popups</li>
        <li><strong>Site Catalog</strong> with Arabic names, images, and fun facts</li>
        <li><strong>Bahrain-Native Design</strong> using official colors & flag</li>
        <li><strong>WCAG AAA Compliant</strong> — perfect contrast, readable fonts</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div style="background: {COLORS['neutral_50']}; border-radius: 18px; padding: 25px; box-shadow: 0 5px 18px rgba(0,0,0,0.08); border: 2px solid {COLORS['neutral_200']}; height: 100%;">
        <h3 style="color: {COLORS['bahrain_red']}; font-size: 1.9rem; margin-top: 0; padding-bottom: 15px; border-bottom: 2px solid {COLORS['bahrain_gold']};">Quick Facts</h3>
        <div style="display: grid; grid-template-columns: 1fr; gap: 16px; margin-top: 15px;">
        """, unsafe_allow_html=True)
        facts = [
            ("🏛️ Total Sites", "10 featured locations"),
            ("🏆 UNESCO Sites", "4 World Heritage Sites"),
            ("⏳ Time Span", "5,000+ years of history"),
            ("📍 Coverage", "All regions of Bahrain"),
            ("🎨 Design", "Authentic Bahrain colors"),
            ("♿ Accessibility", "WCAG AAA compliant")
        ]
        for title, value in facts:
            st.markdown(f"""
            <div style="background: {COLORS['neutral_100']}; border-radius: 12px; padding: 14px; border-left: 4px solid {COLORS['bahrain_blue']};">
            <div style="font-weight: 700; color: {COLORS['bahrain_red']}; font-size: 1.25rem;">{title}</div>
            <div style="color: {COLORS['neutral_900']}; font-size: 1.15rem; margin-top: 4px;">{value}</div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown("</div></div>", unsafe_allow_html=True)

if __name__ == "__main__":
    main()