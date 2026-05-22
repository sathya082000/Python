import streamlit as st
import pandas as pd
import random
from datetime import datetime
from data.cities_data import CITIES_DATA
from utils.recommendations import get_recommendations, filter_by_category
import base64

# Page configuration
st.set_page_config(
    page_title="Incredible India - Discover Amazing Places",
    page_icon="🇮🇳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Vibrant Colorful CSS (No White!)
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Main background - Dark gradient */
    .stApp {
        background: linear-gradient(135deg, #1a0b2e 0%, #2d1b4e 25%, #1e3a5f 50%, #2d1b4e 75%, #1a0b2e 100%);
    }
    
    /* Sidebar - Dark theme */
    .css-1d391kg, .css-1633t6s {
        background: linear-gradient(180deg, #0f172a 0%, #1e1b4b 100%);
    }
    
    /* Main content area */
    .main .block-container {
        padding: 2rem;
    }
    
    /* Hero Section - Colorful gradient */
    .hero-section {
        background: linear-gradient(135deg, #FF3366, #FF6B35, #FFD700, #00C9A7, #3366FF);
        background-size: 300% 300%;
        animation: gradientShift 8s ease infinite;
        border-radius: 30px;
        padding: 3rem;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 20px 40px rgba(0,0,0,0.3);
    }
    
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    .hero-title {
        font-size: 3.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #FFD700, #FF9933, #FF3366);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 1rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .hero-subtitle {
        font-size: 1.2rem;
        color: #FFE4B5;
        font-weight: 500;
    }
    
    /* Stats Cards - Colorful */
    .stat-card {
        background: linear-gradient(135deg, #FF6B35, #FF3366);
        border-radius: 20px;
        padding: 1.5rem;
        text-align: center;
        color: white;
        transition: transform 0.3s ease;
        box-shadow: 0 10px 25px rgba(0,0,0,0.2);
    }
    
    .stat-card:nth-child(2) {
        background: linear-gradient(135deg, #00C9A7, #3366FF);
    }
    
    .stat-card:nth-child(3) {
        background: linear-gradient(135deg, #FFD700, #FF9933);
    }
    
    .stat-card:nth-child(4) {
        background: linear-gradient(135deg, #9B59B6, #E74C3C);
    }
    
    .stat-card:hover {
        transform: translateY(-5px);
    }
    
    .stat-number {
        font-size: 2.5rem;
        font-weight: 800;
    }
    
    .stat-label {
        font-size: 0.9rem;
        opacity: 0.95;
        margin-top: 0.5rem;
    }
    
    /* City Info Card - Dark with border */
    .city-info-card {
        background: linear-gradient(135deg, rgba(255,107,53,0.2), rgba(255,51,102,0.2));
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 1.5rem;
        margin-bottom: 2rem;
        border: 2px solid #FF6B35;
        box-shadow: 0 10px 25px rgba(0,0,0,0.2);
    }
    
    /* Place Cards - Vibrant colors */
    .place-card {
        background: linear-gradient(135deg, #1a1a2e, #16213e);
        border-radius: 20px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        transition: all 0.3s ease;
        border-left: 5px solid #FF6B35;
        border-right: 1px solid #FF6B35;
        box-shadow: 0 5px 15px rgba(0,0,0,0.3);
    }
    
    .place-card:hover {
        transform: translateX(10px);
        box-shadow: 0 10px 25px rgba(255,107,53,0.3);
        border-left: 5px solid #FFD700;
    }
    
    .place-title {
        font-size: 1.5rem;
        font-weight: 700;
        color: #FFD700;
        margin-bottom: 0.5rem;
    }
    
    /* Category Badges */
    .badge {
        display: inline-block;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-right: 0.5rem;
        margin-bottom: 0.5rem;
    }
    
    .badge-spiritual { background: linear-gradient(135deg, #9B59B6, #E74C3C); color: white; }
    .badge-historical { background: linear-gradient(135deg, #F39C12, #D35400); color: white; }
    .badge-nature { background: linear-gradient(135deg, #27AE60, #2ECC71); color: white; }
    .badge-adventure { background: linear-gradient(135deg, #E67E22, #F1C40F); color: white; }
    .badge-beach { background: linear-gradient(135deg, #3498DB, #1ABC9C); color: white; }
    .badge-architectural { background: linear-gradient(135deg, #8E44AD, #C0392B); color: white; }
    
    /* Rating Stars */
    .rating {
        color: #FFD700;
        font-size: 1.2rem;
        margin: 0.5rem 0;
    }
    
    /* Button Styling */
    .stButton > button {
        background: linear-gradient(135deg, #FF6B35, #FF3366);
        color: white;
        border: none;
        padding: 0.6rem 1.5rem;
        border-radius: 25px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(255,107,53,0.4);
        background: linear-gradient(135deg, #FF3366, #FF6B35);
    }
    
    /* Select Box Styling */
    .stSelectbox > div > div {
        background: linear-gradient(135deg, #1a1a2e, #16213e);
        border: 1px solid #FF6B35;
        border-radius: 10px;
        color: #FFD700;
    }
    
    /* Tab Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 1rem;
        background: rgba(0,0,0,0.3);
        padding: 0.5rem;
        border-radius: 15px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: linear-gradient(135deg, #1a1a2e, #16213e);
        border-radius: 10px;
        padding: 0.5rem 1rem;
        color: #FFD700;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #FF6B35, #FF3366);
        color: white;
    }
    
    /* Expand/Collapse */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, #1a1a2e, #16213e);
        color: #FFD700;
        border-radius: 10px;
    }
    
    /* Info/Warning/Success Boxes */
    .stAlert {
        background: linear-gradient(135deg, rgba(255,107,53,0.2), rgba(255,51,102,0.2));
        border-left: 4px solid #FF6B35;
        color: #FFE4B5;
    }
    
    /* Progress Bar */
    .stProgress > div > div {
        background: linear-gradient(135deg, #FF6B35, #FF3366);
    }
    
    /* Footer */
    .footer {
        background: linear-gradient(135deg, #0f172a, #1e1b4b);
        border-radius: 20px;
        padding: 2rem;
        margin-top: 3rem;
        text-align: center;
        border: 1px solid #FF6B35;
    }
    
    .footer-text {
        color: #FFE4B5;
        font-size: 0.9rem;
    }
    
    /* Metric Cards */
    .metric-card {
        background: linear-gradient(135deg, rgba(255,107,53,0.2), rgba(255,51,102,0.2));
        border-radius: 15px;
        padding: 1rem;
        text-align: center;
        backdrop-filter: blur(10px);
        border: 1px solid #FF6B35;
    }
    
    /* Custom Scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: #1a1a2e;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #FF6B35, #FF3366);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(135deg, #FFD700, #FF9933);
    }
    
    /* Input Fields */
    input, textarea {
        background: linear-gradient(135deg, #1a1a2e, #16213e) !important;
        color: #FFD700 !important;
        border: 1px solid #FF6B35 !important;
    }
    
    /* Slider */
    .stSlider > div > div {
        background: #FF6B35;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'favorites' not in st.session_state:
    st.session_state.favorites = []
if 'visited' not in st.session_state:
    st.session_state.visited = []
if 'selected_city' not in st.session_state:
    st.session_state.selected_city = list(CITIES_DATA.keys())[0]
if 'selected_category' not in st.session_state:
    st.session_state.selected_category = "All"

# Hero Section
st.markdown("""
<div class="hero-section">
    <div class="hero-title">🇮🇳 Incredible India</div>
    <div class="hero-subtitle">Discover Temples, Heritage, Nature & Cultural Wonders</div>
</div>
""", unsafe_allow_html=True)

# Stats Row
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-number">{len(CITIES_DATA)}</div>
        <div class="stat-label">🏙️ Beautiful Cities</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    total_places = sum(len(city["places"]) for city in CITIES_DATA.values())
    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-number">{total_places}</div>
        <div class="stat-label">📍 Tourist Places</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-number">{len(st.session_state.favorites)}</div>
        <div class="stat-label">❤️ My Favorites</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-number">{len(st.session_state.visited)}</div>
        <div class="stat-label">✅ Places Visited</div>
    </div>
    """, unsafe_allow_html=True)

# Category Quick Select
st.markdown("## 🎯 Explore by Category")

cat_col1, cat_col2, cat_col3, cat_col4, cat_col5, cat_col6 = st.columns(6)

categories_icons = {
    "Spiritual": "🛕",
    "Historical": "🏰", 
    "Nature": "🌲",
    "Beach": "🏖️",
    "Adventure": "🧗",
    "Architectural": "🏛️"
}

for idx, (category, icon) in enumerate(categories_icons.items()):
    cols = [cat_col1, cat_col2, cat_col3, cat_col4, cat_col5, cat_col6]
    with cols[idx]:
        if st.button(f"{icon} {category}", use_container_width=True):
            st.session_state.selected_category = category
            st.rerun()

# Main Content
col_main, col_sidebar = st.columns([3, 1])

with col_sidebar:
    st.markdown("### 🎯 Filters")
    
    # City Selection
    city_options = list(CITIES_DATA.keys())
    selected_city = st.selectbox("📍 Select City", city_options, 
                                  index=city_options.index(st.session_state.selected_city))
    st.session_state.selected_city = selected_city
    
    # Budget Filter
    budget = st.select_slider("💰 Budget", ["Budget", "Moderate", "Luxury"], value="Moderate")
    
    # Duration
    duration = st.slider("⏰ Days Available", 1, 10, 3)
    
    st.markdown("---")
    
    # Random Discovery
    if st.button("🎲 Surprise Me!", use_container_width=True):
        random_city = random.choice(city_options)
        random_place = random.choice(CITIES_DATA[random_city]["places"])
        st.success(f"✨ Discover {random_place['name']} in {random_city}!")
        st.caption(f"⭐ Rating: {random_place['rating']}/5")
    
    st.markdown("---")
    
    # Favorites
    st.markdown("### ❤️ My Favorites")
    if st.session_state.favorites:
        for fav in st.session_state.favorites[-5:]:
            st.markdown(f"• {fav}")
        if len(st.session_state.favorites) > 5:
            st.caption(f"+ {len(st.session_state.favorites)-5} more")
    else:
        st.info("No favorites yet. Click ❤️ on places!")
    
    # Visited
    st.markdown("### ✅ Visited")
    if st.session_state.visited:
        for place in st.session_state.visited[-5:]:
            st.markdown(f"• {place}")
    else:
        st.info("Mark places you've visited")

with col_main:
    # City Information
    city_data = CITIES_DATA[st.session_state.selected_city]
    
    st.markdown(f"""
    <div class="city-info-card">
        <h2 style="color: #FFD700; margin-bottom: 0.5rem;">🏙️ {st.session_state.selected_city}</h2>
        <p style="color: #FFE4B5; font-size: 1rem; line-height: 1.6;">{city_data['description']}</p>
        <div style="display: flex; gap: 1rem; margin-top: 1rem; flex-wrap: wrap;">
            <div class="badge" style="background: linear-gradient(135deg, #FF6B35, #FF3366);">🌤️ Best: {city_data['best_time']}</div>
            <div class="badge" style="background: linear-gradient(135deg, #00C9A7, #3366FF);">🍽️ {city_data['cuisine']}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Filter places
    filtered_places = city_data["places"]
    if st.session_state.selected_category != "All":
        filtered_places = [p for p in filtered_places if p['category'] == st.session_state.selected_category]
    
    # Tabs
    tab1, tab2, tab3 = st.tabs(["📍 All Places", "⭐ Top Rated", "🎯 For You"])
    
    with tab1:
        for place in filtered_places:
            badge_class = f"badge-{place['category'].lower()}"
            
            st.markdown(f"""
            <div class="place-card">
                <div class="place-title">{place['name']}</div>
                <div>
                    <span class="badge {badge_class}">{place['category']}</span>
                    <span class="badge" style="background: linear-gradient(135deg, #00C9A7, #3366FF);">💰 {place['cost']}</span>
                    <span class="badge" style="background: linear-gradient(135deg, #9B59B6, #E74C3C);">⏰ {place['suggested_duration']}</span>
                </div>
                <p style="color: #CCCCCC; margin: 0.75rem 0;">{place['description']}</p>
                <div class="rating">
                    {'⭐' * place['rating']} <span style="color: #FFE4B5;">({place['rating']}/5)</span>
                </div>
                <p style="color: #FFD700; font-size: 0.9rem;">🕒 Best: {place['best_time']}</p>
            </div>
            """, unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button(f"❤️ Favorite", key=f"fav_{place['name']}"):
                    if place['name'] not in st.session_state.favorites:
                        st.session_state.favorites.append(place['name'])
                        st.success(f"✨ Added {place['name']} to favorites!", icon="🎉")
                    else:
                        st.info("Already in favorites!")
            
            with col2:
                if st.button(f"✅ Mark Visited", key=f"vis_{place['name']}"):
                    if place['name'] not in st.session_state.visited:
                        st.session_state.visited.append(place['name'])
                        st.success(f"🎯 Great! You visited {place['name']}!", icon="🌟")
                    else:
                        st.info("Already visited!")
    
    with tab2:
        st.markdown("### 🌟 Top Rated Destinations")
        top_rated = sorted(filtered_places, key=lambda x: x['rating'], reverse=True)[:5]
        
        for idx, place in enumerate(top_rated, 1):
            with st.expander(f"#{idx} - {place['name']} (⭐ {place['rating']}/5)", expanded=(idx==1)):
                col1, col2 = st.columns([2, 1])
                with col1:
                    st.markdown(f"**📖 Description:** {place['description']}")
                    st.markdown(f"**⏰ Duration:** {place['suggested_duration']}")
                    st.markdown(f"**💰 Cost:** {place['cost']}")
                with col2:
                    st.markdown(f"**🏷️ Category:** {place['category']}")
                    st.markdown(f"**🕒 Best Time:** {place['best_time']}")
                    st.progress(place['rating'] / 5, text="Popularity")
    
    with tab3:
        st.markdown("### 🎯 Personalized For You")
        recommendations = get_recommendations(st.session_state.selected_city, st.session_state.selected_category, budget)
        
        if recommendations:
            for rec in recommendations:
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #1a1a2e, #16213e); 
                            padding: 1.5rem; 
                            border-radius: 15px; 
                            margin-bottom: 1rem;
                            border-left: 4px solid #FFD700;">
                    <h4 style="color: #FFD700; margin-bottom: 0.5rem;">📍 {rec['name']}</h4>
                    <p style="color: #FF6B35;"><strong>Category:</strong> {rec['category']}</p>
                    <p style="color: #CCCCCC;">{rec['description']}</p>
                    <p style="color: #FFE4B5;"><strong>Why for you:</strong> Based on {budget} budget</p>
                    <div class="rating">{'⭐' * rec['rating']}</div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No recommendations found. Try different filters!")

# Travel Tips Section
st.markdown("---")
st.markdown("## 💡 Smart Travel Tips")

tips_col1, tips_col2, tips_col3, tips_col4 = st.columns(4)

tips_data = [
    ("🚗", "Getting Around", "Use Uber/Ola, IRCTC trains, domestic flights"),
    ("📱", "Essential Apps", "Google Maps, IRCTC, Zomato, Paytm"),
    ("🎒", "Packing", "Walking shoes, power bank, first aid kit"),
    ("💰", "Money Tips", "Keep cash, use UPI (Google Pay, PhonePe)")
]

for idx, (icon, title, desc) in enumerate(tips_data):
    cols = [tips_col1, tips_col2, tips_col3, tips_col4]
    with cols[idx]:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #1a1a2e, #16213e); 
                    border-radius: 15px; 
                    padding: 1rem; 
                    text-align: center;
                    border: 1px solid #FF6B35;">
            <div style="font-size: 2rem;">{icon}</div>
            <strong style="color: #FFD700;">{title}</strong>
            <p style="color: #CCCCCC; font-size: 0.8rem; margin-top: 0.5rem;">{desc}</p>
        </div>
        """, unsafe_allow_html=True)

# Footer
st.markdown(f"""
<div class="footer">
    <p class="footer-text">🇮🇳 Incredible India - Discover the magic of diverse cultures, rich heritage, and breathtaking landscapes</p>
    <p class="footer-text" style="margin-top: 1rem;">Made with ❤️ for travelers | Last updated: {datetime.now().strftime("%B %d, %Y")}</p>
    <p class="footer-text">✨ Explore. Experience. Enjoy. ✨</p>
</div>
""", unsafe_allow_html=True)
