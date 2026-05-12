import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json
from datetime import datetime
import time
import random

# Import custom modules
from data import (
    get_timeline_data, get_economic_data, get_regional_data, 
    get_neuro_data, get_ai_timeline
)
from styles import apply_custom_styles
from components import (
    render_metric_box, render_section_card, 
    render_event_item, render_era_header
)

# Apply custom styles
apply_custom_styles()

# Load data
timeline_data = get_timeline_data()
economic_data = get_economic_data()
regional_data = get_regional_data()
neuro_data = get_neuro_data()
ai_timeline = get_ai_timeline()

# ============================================================
# SIDEBAR NAVIGATION
# ============================================================
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <h2 style="font-family: 'Orbitron'; color: #ffd700; font-size: 1.5rem;">🎵 SONIC ODYSSEY</h2>
        <p style="color: #a0a0c0; font-size: 0.8rem;">Navigate Through Time</p>
    </div>
    """, unsafe_allow_html=True)
    
    page = st.radio("", [
        "🏠 Home & Overview",
        "⏳ Interactive Timeline",
        "💰 Economic Impact",
        "🧠 Neuroscience & Therapy",
        "🤖 AI Revolution",
        "🌍 Global Markets",
        "🔮 Future Projections",
        "📊 Data Explorer"
    ], label_visibility="collapsed")
    
    st.markdown("""
    <div style="margin-top: 30px; padding: 15px; background: rgba(131, 56, 236, 0.1); border-radius: 10px;">
        <p style="color: #a0a0c0; font-size: 0.8rem; text-align: center;">
            <span style="color: #ffd700;">✨ Tip:</span> Use the timeline slider to explore different eras!
        </p>
    </div>
    """, unsafe_allow_html=True)

# ============================================================
# HOME PAGE
# ============================================================
if page == "🏠 Home & Overview":
    st.markdown('<h1 class="main-title">🎵 THE SONIC ODYSSEY</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">A Journey Through 50,000 Years of Music, Mind & Money</p>', unsafe_allow_html=True)
    
    # Animated intro
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
        <div style="text-align: center; padding: 30px; background: rgba(255,255,255,0.03); border-radius: 20px; margin: 20px 0;">
            <p style="font-size: 1.2rem; color: #d0d0e0; line-height: 1.8;">
                From the <span class="highlight-text">vulture bone flutes</span> of prehistoric Germany to the 
                <span class="highlight-text">AI neural synthesizers</span> of 2035, music has been humanity's constant companion — 
                a technology of social bonding, emotional expression, cognitive enhancement, and economic revolution.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # Key metrics
    st.markdown("### 🌟 The Numbers That Define Music")
    cols = st.columns(4)
    metrics = [
        ("50,000+", "Years of Music-Making", "#ff006e"),
        ("$31.7B", "2025 Recorded Revenue", "#06ffa5"),
        ("837M", "Streaming Subscribers", "#3a86ff"),
        ("$200B", "Projected 2035 Total", "#ffbe0b")
    ]
    
    for col, (value, label, color) in zip(cols, metrics):
        with col:
            render_metric_box(value, label, color)
    
    # Interactive era selector
    st.markdown("### 🗺️ Select an Era to Explore")
    selected_era = st.selectbox("", list(timeline_data.keys()), label_visibility="collapsed")
    
    era = timeline_data[selected_era]
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(f'<div class="section-card">', unsafe_allow_html=True)
        st.markdown(f'<h2 style="color: {era["color"]}; font-family: "Cinzel";">{selected_era}</h2>', unsafe_allow_html=True)
        st.markdown(f'<p style="color: #a0a0c0; font-size: 1.1rem;">{era["period"]}</p>', unsafe_allow_html=True)
        st.markdown(f'<hr style="border-color: {era["color"]}; opacity: 0.3;">', unsafe_allow_html=True)
        st.markdown(f'<h4 style="color: #ffd700;">📅 Key Events</h4>', unsafe_allow_html=True)
        
        for event in era['events']:
            render_event_item(event['year'], event['title'], event['desc'], event['icon'])
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        # Instruments cloud
        st.markdown(f"""
        <div class="section-card" style="text-align: center;">
            <h4 style="color: #ffd700; margin-bottom: 15px;">🎸 Instruments of the Era</h4>
        """, unsafe_allow_html=True)
        
        for inst in era['instruments']:
            st.markdown(f"""
            <span style="display: inline-block; padding: 8px 15px; margin: 5px; 
            background: linear-gradient(135deg, {era['color']}33, {era['color']}11); 
            border: 1px solid {era['color']}66; border-radius: 20px; color: #d0d0e0; font-size: 0.9rem;">
                {inst}
            </span>
            """, unsafe_allow_html=True)
        
        st.markdown("""
            <hr style="border-color: rgba(255,255,255,0.1); margin: 20px 0;">
            <h4 style="color: #ffbe0b;">💰 Economic Model</h4>
        """, unsafe_allow_html=True)
        
        st.info(era['economy'])
        
        st.markdown("""
            <hr style="border-color: rgba(255,255,255,0.1); margin: 20px 0;">
            <h4 style="color: #06ffa5;">🧠 Neuroscience Insight</h4>
        """, unsafe_allow_html=True)
        
        st.success(era['neuroscience'])
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Quote section
    st.markdown("""
    <div class="quote-box">
        "Music is so culturally important that it doesn't make sense to have an AI world and a non-AI world of music. 
        The goal is an ecosystem where AI and human artistry thrive together."
        <br><span style="color: #a0a0c0; font-size: 0.9rem;">— Mikey Shulman, CEO of Suno, 2025</span>
    </div>
    """, unsafe_allow_html=True)

# ============================================================
# INTERACTIVE TIMELINE
# ============================================================
elif page == "⏳ Interactive Timeline":
    st.markdown('<h1 class="main-title">⏳ INTERACTIVE TIMELINE</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Scroll Through 50,000 Years of Musical Evolution</p>', unsafe_allow_html=True)
    
    # Timeline slider
    era_names = list(timeline_data.keys())
    selected_era = st.select_slider("Drag to explore eras", options=era_names)
    selected_idx = era_names.index(selected_era)
    
    # Visual timeline bar
    st.markdown("""
    <div style="display: flex; justify-content: space-between; align-items: center; 
    padding: 20px; background: rgba(255,255,255,0.03); border-radius: 15px; margin: 20px 0;">
    """, unsafe_allow_html=True)
    
    timeline_html = ""
    for i, era in enumerate(era_names):
        color = timeline_data[era]['color']
        if i == selected_idx:
            timeline_html += f"""
            <div style="text-align: center; flex: 1;">
                <div style="width: 30px; height: 30px; border-radius: 50%; 
                background: {color}; margin: 0 auto; box-shadow: 0 0 20px {color}; 
                border: 3px solid white;"></div>
                <p style="color: {color}; font-weight: bold; margin-top: 10px; font-size: 0.8rem;">{era}</p>
            </div>
            """
        else:
            timeline_html += f"""
            <div style="text-align: center; flex: 1;">
                <div style="width: 15px; height: 15px; border-radius: 50%; 
                background: {color}66; margin: 0 auto;"></div>
                <p style="color: #666; font-size: 0.7rem; margin-top: 5px;">{era[:4]}..</p>
            </div>
            """
        if i < len(era_names) - 1:
            timeline_html += f'<div style="flex: 0.5; height: 2px; background: linear-gradient(90deg, {color}66, {timeline_data[era_names[i+1]]["color"]}66);"></div>'
    
    st.markdown(timeline_html + "</div>", unsafe_allow_html=True)
    
    # Detailed era view
    era = timeline_data[selected_era]
    
    st.markdown(f"""
    <div class="section-card">
        <h2 style="color: {era['color']}; font-family: 'Cinzel'; font-size: 2.5rem; text-align: center;">
            {selected_era}
        </h2>
        <p style="text-align: center; color: #a0a0c0; font-size: 1.2rem; letter-spacing: 3px;">{era['period']}</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Create a visual timeline of events
    fig = go.Figure()
    
    for i, event in enumerate(era['events']):
        y_pos = len(era['events']) - i
        fig.add_trace(go.Scatter(
            x=[i], y=[y_pos],
            mode='markers+text',
            marker=dict(size=40, color=era['color'], symbol='diamond',
                       line=dict(color='white', width=2)),
            text=[event['icon']],
            textfont=dict(size=20),
            hovertemplate=f"<b>{event['year']}</b><br>{event['title']}<br>{event['desc']}<extra></extra>",
            showlegend=False
        ))
        
        fig.add_annotation(
            x=i, y=y_pos - 0.3,
            text=f"<b>{event['year']}</b><br>{event['title']}",
            showarrow=False,
            font=dict(size=11, color='#d0d0e0'),
            align='center'
        )
    
    fig.update_layout(
        showlegend=False,
        height=400,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(showgrid=False, showticklabels=False, zeroline=False),
        yaxis=dict(showgrid=False, showticklabels=False, zeroline=False, range=[0, len(era['events'])+1]),
        margin=dict(l=20, r=20, t=20, b=20)
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Deep dive cards
    st.markdown("### 🔍 Deep Dive")
    
    tabs = st.tabs(["🎼 Musical Innovation", "💰 Economic Impact", "🧠 Brain Science", "🌍 Cultural Context"])
    
    with tabs[0]:
        st.markdown(f"""
        <div class="section-card info-tech">
            <h4 style="color: #3a86ff;">Key Musical Developments</h4>
            <ul style="color: #d0d0e0; line-height: 2;">
                <li><b>Instruments:</b> {', '.join(era['instruments'])}</li>
                <li><b>Notation:</b> {'Advanced staff notation' if 'Medieval' in selected_era or 'Renaissance' in selected_era else 'Oral tradition' if 'Prehistory' in selected_era else 'Standardized forms'}</li>
                <li><b>Performance:</b> {'Ritual/ceremonial' if 'Ancient' in selected_era or 'Prehistory' in selected_era else 'Public concerts' if 'Classical' in selected_era or 'Romantic' in selected_era else 'Digital distribution'}</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with tabs[1]:
        st.markdown(f"""
        <div class="section-card info-econ">
            <h4 style="color: #ffbe0b;">Economic Structure</h4>
            <p style="color: #d0d0e0; font-size: 1.1rem; line-height: 1.8;">{era['economy']}</p>
        </div>
        """, unsafe_allow_html=True)
    
    with tabs[2]:
        st.markdown(f"""
        <div class="section-card info-neuro">
            <h4 style="color: #06ffa5;">Neuroscience Insight</h4>
            <p style="color: #d0d0e0; font-size: 1.1rem; line-height: 1.8;">{era['neuroscience']}</p>
        </div>
        """, unsafe_allow_html=True)
    
    with tabs[3]:
        context_text = {
            "Prehistory": "Music emerges from evolutionary pressures for social cohesion, infant care, and territorial signaling. Cave acoustics create the first immersive theaters.",
            "Ancient Civilizations": "Music serves religious, political, and entertainment functions. Professional musicians achieve high status. Mathematical relationships between pitch and string length establish music as science.",
            "Medieval Era": "The Church monopolizes musical knowledge. Gregorian chant creates a unified European soundscape. Polyphony's emergence represents intellectual revolution.",
            "Renaissance": "Humanism reasserts classical ideals. The printing press democratizes music. Amateur music-making becomes a marker of social status and education.",
            "Baroque Era": "Absolute monarchs and the Church compete as patrons. Opera becomes the first multimedia art form. Public concerts emerge as commercial enterprises.",
            "Classical Era": "The Enlightenment shapes 'cosmopolitan' music. The composer evolves from servant to autonomous genius. Concert halls become public institutions.",
            "Romantic Era": "Nationalism and individualism reshape musical expression. The cult of the virtuoso emerges. Recording technology begins to transform the economics of music.",
            "Recording Age": "Technology democratizes listening but disrupts live performance economics. Genres fragment and globalize. The studio becomes a compositional instrument.",
            "Streaming Era": "Access replaces ownership. Algorithms curate discovery. AI begins to augment and challenge human creativity. Vinyl's resurgence shows desire for tangible connection.",
            "AI Future": "Licensed AI partnerships emerge. Brain-computer interfaces enable thought-composition. Music becomes personalized medicine. The $200B industry reflects music's total integration into human life."
        }
        
        st.markdown(f"""
        <div class="section-card info-culture">
            <h4 style="color: #ff006e;">Cultural Context</h4>
            <p style="color: #d0d0e0; font-size: 1.1rem; line-height: 1.8;">{context_text.get(selected_era, "Rich cultural developments shaped musical expression.")}</p>
        </div>
        """, unsafe_allow_html=True)

# ============================================================
# ECONOMIC IMPACT
# ============================================================
elif page == "💰 Economic Impact":
    st.markdown('<h1 class="main-title">💰 ECONOMIC IMPACT</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">From Gift Economy to $200 Billion Global Industry</p>', unsafe_allow_html=True)
    
    # Key economic metrics
    cols = st.columns(4)
    econ_metrics = [
        ("$31.7B", "2025 Recorded Music", "+6.4% YoY", "#06ffa5"),
        ("$164.85B", "2024 Live Events Market", "+9.5% CAGR", "#3a86ff"),
        ("837M", "Paid Subscribers", "Global", "#ffbe0b"),
        ("$200B", "2035 Projection", "Goldman Sachs", "#ff006e")
    ]
    
    for col, (value, label, growth, color) in zip(cols, econ_metrics):
        with col:
            render_metric_box(value, label, color, growth=growth)
    
    # Revenue evolution chart
    st.markdown("### 📈 Industry Revenue Evolution (1999–2035)")
    
    df_econ = pd.DataFrame(economic_data)
    
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    
    fig.add_trace(go.Scatter(
        x=df_econ["Year"], y=df_econ["Recorded Music ($B)"],
        name="Recorded Music", mode='lines+markers',
        line=dict(color='#3a86ff', width=3),
        fill='tonexty', fillcolor='rgba(58, 134, 255, 0.1)'
    ), secondary_y=False)
    
    fig.add_trace(go.Scatter(
        x=df_econ["Year"], y=df_econ["Live Music ($B)"],
        name="Live Music", mode='lines+markers',
        line=dict(color='#ff006e', width=3)
    ), secondary_y=False)
    
    fig.add_trace(go.Scatter(
        x=df_econ["Year"], y=df_econ["Publishing ($B)"],
        name="Publishing", mode='lines+markers',
        line=dict(color='#ffbe0b', width=3)
    ), secondary_y=False)
    
    fig.add_trace(go.Scatter(
        x=df_econ["Year"], y=df_econ["Total Industry ($B)"],
        name="Total Industry", mode='lines+markers',
        line=dict(color='#06ffa5', width=4, dash='dot'),
        marker=dict(size=10, symbol='star')
    ), secondary_y=True)
    
    fig.update_layout(
        height=500,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#d0d0e0'),
        legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1),
        hovermode='x unified'
    )
    
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='rgba(255,255,255,0.1)')
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='rgba(255,255,255,0.1)', 
                     title_text="Revenue ($B)", secondary_y=False)
    fig.update_yaxes(title_text="Total ($B)", secondary_y=True)
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Economic breakdown
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🎵 Revenue Composition 2025")
        
        pie_data = {
            "Segment": ["Subscription Streaming", "Ad-Supported Streaming", "Physical", "Downloads", "Sync", "Performance Rights"],
            "Value": [16.6, 5.4, 2.5, 0.8, 0.6, 5.8],
            "Color": ["#3a86ff", "#8338ec", "#ff006e", "#ffbe0b", "#06ffa5", "#DC143C"]
        }
        
        fig_pie = go.Figure(data=[go.Pie(
            labels=pie_data["Segment"],
            values=pie_data["Value"],
            hole=0.4,
            marker_colors=pie_data["Color"],
            textinfo='label+percent',
            textfont=dict(color='white', size=11)
        )])
        
        fig_pie.update_layout(
            height=400,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            showlegend=False,
            margin=dict(l=20, r=20, t=30, b=20)
        )
        
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col2:
        st.markdown("### 🌍 Regional Distribution")
        
        df_regional = pd.DataFrame(regional_data)
        
        fig_bar = go.Figure()
        
        fig_bar.add_trace(go.Bar(
            x=df_regional["Region"],
            y=df_regional["2025 Revenue ($B)"],
            name="Revenue ($B)",
            marker_color='#3a86ff',
            text=df_regional["2025 Revenue ($B)"],
            textposition='auto'
        ))
        
        fig_bar.add_trace(go.Bar(
            x=df_regional["Region"],
            y=df_regional["Growth Rate (%)"],
            name="Growth %",
            marker_color='#ff006e',
            text=df_regional["Growth Rate (%)"],
            textposition='auto',
            yaxis='y2'
        ))
        
        fig_bar.update_layout(
            height=400,
            barmode='group',
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#d0d0e0'),
            yaxis=dict(title="Revenue ($B)", showgrid=True, gridcolor='rgba(255,255,255,0.1)'),
            yaxis2=dict(title="Growth %", overlaying='y', side='right', showgrid=False),
            legend=dict(orientation='h', yanchor='bottom', y=1.02)
        )
        
        st.plotly_chart(fig_bar, use_container_width=True)
    
    # Economic impact details
    st.markdown("### 💡 Economic Multiplier Effects")
    
    impact_cols = st.columns(3)
    impacts = [
        ("🏨 Tourism & Hospitality", "Music festivals drive hotel occupancy, restaurant spending, and local employment. The ESSENCE Festival generated $346.3M in total economic impact in 2024.", "info-econ"),
        ("💻 Technology Sector", "Streaming platforms, audio hardware, software instruments, and AI development create high-skill employment. Spotify alone employs 9,000+ globally.", "info-tech"),
        ("🏥 Healthcare", "Music therapy is increasingly recognized as a cost-effective, non-pharmacological intervention. The global music therapy market is projected to reach $2.5B by 2030.", "info-neuro")
    ]
    
    for col, (title, desc, css_class) in zip(impact_cols, impacts):
        with col:
            render_section_card(title, desc, css_class=css_class)
    
    # Superfan economy
    render_section_card("👑 The Superfan Economy", 
                        "20% of paying subscribers are 'superfans' willing to spend twice the average. "
                        "Expanded rights (merchandise, live, brand partnerships) grew <b>21.5%</b> in 2025 — "
                        "faster than streaming for the first time in the streaming era. "
                        "K-pop's integrated idol systems demonstrate the model: fans don't just listen, they invest "
                        "in a lifestyle ecosystem.", 
                        css_class="info-econ", title_color="#ffbe0b")

# ============================================================
# NEUROSCIENCE & THERAPY
# ============================================================
elif page == "🧠 Neuroscience & Therapy":
    st.markdown('<h1 class="main-title">🧠 NEUROSCIENCE & THERAPY</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">How Music Reshapes the Brain and Heals the Mind</p>', unsafe_allow_html=True)
    
    # Neuroscience metrics
    cols = st.columns(4)
    neuro_metrics = [
        ("0.62", "Effect Size (Cognitive)", "Music Therapy Meta-Analysis", "#06ffa5"),
        ("45", "Alzheimer's Studies", "2025 Meta-Analysis", "#3a86ff"),
        ("68%", "Parkinson's Gait Improvement", "Rhythmic Stimulation", "#ffbe0b"),
        ("$2.5B", "Therapy Market by 2030", "Global Projection", "#ff006e")
    ]
    
    for col, (value, label, sub, color) in zip(cols, neuro_metrics):
        with col:
            render_metric_box(value, label, color, sub=sub)
    
    # Effectiveness chart
    st.markdown("### 📊 Music Therapy Effectiveness by Condition")
    
    df_neuro = pd.DataFrame(neuro_data)
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        y=df_neuro["Condition"],
        x=df_neuro["Effectiveness Score"],
        orientation='h',
        marker=dict(
            color=df_neuro["Effectiveness Score"],
            colorscale='Viridis',
            showscale=True,
            colorbar=dict(title="Effectiveness", tickfont=dict(color='#d0d0e0'))
        ),
        text=[f"{s:.0%}" for s in df_neuro["Effectiveness Score"]],
        textposition='auto',
        hovertemplate="<b>%{y}</b><br>Effectiveness: %{x:.0%}<br>Studies: %{customdata}<extra></extra>",
        customdata=df_neuro["Studies Count"]
    ))
    
    fig.update_layout(
        height=400,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#d0d0e0'),
        xaxis=dict(title="Effectiveness Score", showgrid=True, gridcolor='rgba(255,255,255,0.1)', range=[0, 1]),
        yaxis=dict(showgrid=False),
        margin=dict(l=20, r=20, t=30, b=20)
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Mechanism network
    st.markdown("### 🔬 Neural Mechanisms of Music Therapy")
    
    mechanisms = {
        "Memory Preservation": {"brain": "Hippocampus, Temporal Lobe", "music": "Musical memory relatively preserved in Alzheimer's", "color": "#3a86ff"},
        "Motor Entrainment": {"brain": "Basal Ganglia, Cerebellum", "music": "RAS restores gait rhythmicity in Parkinson's", "color": "#ff006e"},
        "Emotion Regulation": {"brain": "Amygdala, Prefrontal Cortex", "music": "Dopamine modulation reduces depression symptoms", "color": "#06ffa5"},
        "Neuroplasticity": {"brain": "Motor Cortex, Auditory Cortex", "music": "Music training increases gray matter volume", "color": "#ffbe0b"},
        "Social Connection": {"brain": "Mirror Neuron System", "music": "Group music releases oxytocin, reduces isolation", "color": "#8338ec"},
        "Pain Modulation": {"brain": "Anterior Cingulate, Periaqueductal Gray", "music": "Endorphin release reduces chronic pain perception", "color": "#DC143C"}
    }
    
    mech_cols = st.columns(3)
    for i, (mech, details) in enumerate(mechanisms.items()):
        with mech_cols[i % 3]:
            content = f"<b>🧠 Brain Region:</b> {details['brain']}<br><br>{details['music']}"
            render_section_card(mech, content, border_color=details['color'], title_color=details['color'])
    
    # Brain visualization placeholder
    st.markdown("### 🧠 Music-Activated Brain Networks")
    
    # Create a network-like visualization
    nodes = {
        "Auditory Cortex": (0.2, 0.5),
        "Motor Cortex": (0.4, 0.8),
        "Prefrontal Cortex": (0.6, 0.9),
        "Amygdala": (0.5, 0.3),
        "Hippocampus": (0.7, 0.4),
        "Cerebellum": (0.8, 0.2),
        "Nucleus Accumbens": (0.3, 0.6),
        "Corpus Callosum": (0.5, 0.6)
    }
    
    fig_brain = go.Figure()
    
    # Draw connections
    connections = [
        ("Auditory Cortex", "Motor Cortex", 0.7),
        ("Auditory Cortex", "Amygdala", 0.9),
        ("Auditory Cortex", "Hippocampus", 0.6),
        ("Motor Cortex", "Cerebellum", 0.8),
        ("Prefrontal Cortex", "Nucleus Accumbens", 0.7),
        ("Amygdala", "Nucleus Accumbens", 0.8),
        ("Hippocampus", "Prefrontal Cortex", 0.5),
        ("Auditory Cortex", "Prefrontal Cortex", 0.6)
    ]
    
    for n1, n2, strength in connections:
        x1, y1 = nodes[n1]
        x2, y2 = nodes[n2]
        fig_brain.add_trace(go.Scatter(
            x=[x1, x2], y=[y1, y2],
            mode='lines',
            line=dict(color='rgba(131, 56, 236, 0.3)', width=strength*5),
            hoverinfo='skip',
            showlegend=False
        ))
    
    # Draw nodes
    for node, (x, y) in nodes.items():
        fig_brain.add_trace(go.Scatter(
            x=[x], y=[y],
            mode='markers+text',
            marker=dict(size=30, color='rgba(6, 255, 165, 0.8)', 
                       line=dict(color='white', width=2)),
            text=[node],
            textposition='top center',
            textfont=dict(size=10, color='#d0d0e0'),
            hovertemplate=f"<b>{node}</b><br>Music-activated region<extra></extra>",
            showlegend=False
        ))
    
    fig_brain.update_layout(
        height=500,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(showgrid=False, showticklabels=False, zeroline=False, range=[0, 1]),
        yaxis=dict(showgrid=False, showticklabels=False, zeroline=False, range=[0, 1]),
        margin=dict(l=20, r=20, t=30, b=20)
    )
    
    st.plotly_chart(fig_brain, use_container_width=True)
    
    # Future of music therapy
    render_section_card("🔮 The Future: Music as Medicine", 
                        "Researchers are exploring <b>gamma-band stimulation</b> — pairing music with choreographed light displays "
                        "at frequencies shown to improve neural circuit function. Early results suggest memory improvements in "
                        "mild cognitive impairment and Alzheimer's patients. By 2035, music may be prescribed like pharmaceuticals, "
                        "with personalized algorithms generating therapeutic compositions based on individual brain patterns and "
                        "biometric responses.", 
                        css_class="info-neuro", title_color="#06ffa5")

# ============================================================
# AI REVOLUTION
# ============================================================
elif page == "🤖 AI Revolution":
    st.markdown('<h1 class="main-title">🤖 AI REVOLUTION</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">The Disruption, The Lawsuits, and The Partnerships</p>', unsafe_allow_html=True)
    
    # AI metrics
    cols = st.columns(4)
    ai_metrics = [
        ("$2.45B", "Suno Valuation", "2025", "#ff006e"),
        ("$100M+", "Suno ARR", "Annual Recurring", "#3a86ff"),
        ("$150K", "Per Work Damages", "RIAA Lawsuits", "#ffbe0b"),
        ("2026", "Licensed AI Service", "Warner/UMG Launch", "#06ffa5")
    ]
    
    for col, (value, label, sub, color) in zip(cols, ai_metrics):
        with col:
            render_metric_box(value, label, color, sub=sub)
    
    # AI Timeline
    st.markdown("### ⚖️ The Legal Timeline: From Lawsuits to Partnerships")
    
    df_ai = pd.DataFrame(ai_timeline)
    df_ai['Date'] = pd.to_datetime(df_ai['Date'])
    
    fig = go.Figure()
    
    colors_map = {"Launch": "#06ffa5", "Legal": "#ff006e", "Settlement": "#3a86ff", 
                  "Partnership": "#ffbe0b", "Regulation": "#8338ec", "Litigation": "#DC143C"}
    
    for etype in df_ai['Type'].unique():
        mask = df_ai['Type'] == etype
        fig.add_trace(go.Scatter(
            x=df_ai[mask]['Date'],
            y=df_ai[mask]['Impact'],
            mode='markers+text',
            name=etype,
            marker=dict(size=df_ai[mask]['Impact']*4, color=colors_map[etype], 
                       line=dict(color='white', width=2)),
            text=df_ai[mask]['Event'],
            textposition='top center',
            textfont=dict(size=10, color='#d0d0e0'),
            hovertemplate="<b>%{text}</b><br>%{x|%b %Y}<br>Impact: %{y}/10<extra></extra>"
        ))
    
    fig.update_layout(
        height=400,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#d0d0e0'),
        xaxis=dict(title="Timeline", showgrid=True, gridcolor='rgba(255,255,255,0.1)'),
        yaxis=dict(title="Impact Score", showgrid=True, gridcolor='rgba(255,255,255,0.1)', range=[0, 12]),
        legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='center', x=0.5),
        margin=dict(l=20, r=20, t=80, b=20)
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Current legal status
    st.markdown("### 📋 Current Legal Landscape (2026)")
    
    legal_cols = st.columns(2)
    
    with legal_cols[0]:
        st.markdown("""
        <div class="section-card info-culture">
            <h4 style="color: #ff006e;">❌ What You CANNOT Copyright</h4>
            <ul style="color: #d0d0e0; line-height: 2;">
                <li>Raw AI-generated music (no human authorship)</li>
                <li>Text prompts alone</li>
                <li>Unmodified algorithmic outputs</li>
                <li>Works in the "legal gray zone" resembling public domain</li>
            </ul>
            <p style="color: #a0a0c0; font-size: 0.9rem; margin-top: 10px;">
                <b>U.S. Copyright Office Position:</b> Purely AI-generated works cannot receive copyright protection. 
                Human authorship remains essential.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    with legal_cols[1]:
        st.markdown("""
        <div class="section-card info-neuro">
            <h4 style="color: #06ffa5;">✅ What You CAN Copyright</h4>
            <ul style="color: #d0d0e0; line-height: 2;">
                <li>Substantial human modifications to AI output</li>
                <li>Original lyrics written by humans</li>
                <li>Human vocal performances over AI instrumentation</li>
                <li>Curated selections and arrangements</li>
                <li>Creative direction and editorial choices</li>
            </ul>
            <p style="color: #a0a0c0; font-size: 0.9rem; margin-top: 10px;">
                <b>Key Principle:</b> Copyright protects human creativity, not algorithmic generation.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # Settlement details
    st.markdown("### 🤝 The Settlement Era (2025–2026)")
    
    settlements = [
        {
            "date": "October 2025",
            "parties": "Universal Music Group ↔ Udio",
            "terms": "Licensed agreements for recorded music and publishing. 2026 subscription service with licensed content.",
            "significance": "First major label to embrace licensed AI generation"
        },
        {
            "date": "November 2025",
            "parties": "Warner Music Group ↔ Suno",
            "terms": "Partnership for 'next-generation licensed AI music.' Artist opt-in for voices and compositions.",
            "significance": "Establishes artist-consent framework for AI training"
        },
        {
            "date": "Ongoing",
            "parties": "Sony Music Entertainment",
            "terms": "Active litigation continues. No settlement reached.",
            "significance": "Last major holdout — potential landmark ruling"
        }
    ]
    
    for settlement in settlements:
        content = f"<b>Terms:</b> {settlement['terms']}<br><b>Significance:</b> {settlement['significance']}"
        title = f"{settlement['parties']} <span style='float: right; color: #ffbe0b; font-family: Orbitron; font-size: 0.9rem;'>{settlement['date']}</span>"
        render_section_card(title, content, border_color="#ffbe0b")
    
    # AI Music Generator Simulator
    st.markdown("### 🎹 AI Music Generator Simulator")
    st.markdown("*Experience how text-to-music AI works (simulated)*")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        genre = st.selectbox("Genre", ["Electronic", "Classical", "Jazz", "Rock", "Ambient", "Hip-Hop"])
        mood = st.select_slider("Mood", ["Melancholic", "Calm", "Energetic", "Euphoric", "Aggressive"])
        tempo = st.slider("Tempo (BPM)", 60, 180, 120)
        complexity = st.slider("Complexity", 1, 10, 5)
        
        if st.button("🎵 GENERATE MUSIC", key="generate"):
            with st.spinner("Neural networks composing..."):
                time.sleep(2)
                st.success("✨ Composition generated! (Simulated)")
                st.balloons()
    
    with col2:
        # Visual representation of "generated" music
        np.random.seed(42)
        t = np.linspace(0, 4, 1000)
        
        # Create waveform based on parameters
        base_freq = tempo / 60
        wave = np.sin(2 * np.pi * base_freq * t)
        
        if genre == "Electronic":
            wave += 0.3 * np.sin(2 * np.pi * base_freq * 2 * t) * np.random.random(1000)
        elif genre == "Classical":
            wave += 0.2 * np.sin(2 * np.pi * base_freq * 1.5 * t)
        elif genre == "Jazz":
            wave += 0.4 * np.sin(2 * np.pi * base_freq * (1 + 0.1 * np.sin(t)))
        
        # Add complexity
        for i in range(complexity):
            wave += 0.1 * np.sin(2 * np.pi * (base_freq * (i+2)) * t + np.random.random())
        
        fig_wave = go.Figure()
        fig_wave.add_trace(go.Scatter(
            x=t, y=wave,
            mode='lines',
            line=dict(color='#3a86ff', width=1),
            fill='tonexty',
            fillcolor='rgba(58, 134, 255, 0.2)'
        ))
        
        fig_wave.update_layout(
            height=300,
            title=dict(text=f"Generated: {genre} | {mood} | {tempo} BPM", font=dict(color='#d0d0e0')),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#d0d0e0'),
            xaxis=dict(title="Time (s)", showgrid=True, gridcolor='rgba(255,255,255,0.1)'),
            yaxis=dict(title="Amplitude", showgrid=True, gridcolor='rgba(255,255,255,0.1)'),
            margin=dict(l=20, r=20, t=50, b=20)
        )
        
        st.plotly_chart(fig_wave, use_container_width=True)
        
        # Frequency spectrum
        freqs = np.fft.fftfreq(len(wave), t[1]-t[0])
        spectrum = np.abs(np.fft.fft(wave))
        
        fig_spec = go.Figure()
        fig_spec.add_trace(go.Scatter(
            x=freqs[:len(freqs)//2], y=spectrum[:len(spectrum)//2],
            mode='lines',
            line=dict(color='#ff006e', width=2),
            fill='tonexty',
            fillcolor='rgba(255, 0, 110, 0.2)'
        ))
        
        fig_spec.update_layout(
            height=200,
            title=dict(text="Frequency Spectrum", font=dict(color='#d0d0e0', size=14)),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#d0d0e0'),
            xaxis=dict(title="Frequency (Hz)", showgrid=True, gridcolor='rgba(255,255,255,0.1)'),
            yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.1)'),
            margin=dict(l=20, r=20, t=40, b=20)
        )
        
        st.plotly_chart(fig_spec, use_container_width=True)

# ============================================================
# GLOBAL MARKETS
# ============================================================
elif page == "🌍 Global Markets":
    st.markdown('<h1 class="main-title">🌍 GLOBAL MARKETS</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Regional Dynamics and Emerging Powerhouses</p>', unsafe_allow_html=True)
    
    # Regional metrics
    df_regional = pd.DataFrame(regional_data)
    
    cols = st.columns(4)
    region_highlights = [
        ("Asia", "10.9%", "Fastest Major Market", "#3a86ff"),
        ("Latin America", "17.1%", "Fastest Growing", "#06ffa5"),
        ("China", "#4", "Global Ranking 2025", "#ffbe0b"),
        ("MENA", "15.2%", "Emerging Power", "#ff006e")
    ]
    
    for col, (region, stat, label, color) in zip(cols, region_highlights):
        with col:
            render_metric_box(region, label, color, sub=stat)
    
    # World map visualization
    st.markdown("### 🗺️ Global Music Revenue Distribution 2025")
    
    # Create a choropleth-like visualization using scatter geo
    fig_map = go.Figure()
    
    # Simplified coordinates for regions
    region_coords = {
        "North America": (45, -100),
        "Europe": (50, 10),
        "Asia": (35, 100),
        "Latin America": (-15, -60),
        "MENA": (25, 45),
        "Sub-Saharan Africa": (0, 20),
        "Oceania": (-25, 135)
    }
    
    for _, row in df_regional.iterrows():
        region = row['Region']
        lat, lon = region_coords.get(region, (0, 0))
        
        fig_map.add_trace(go.Scattergeo(
            lon=[lon],
            lat=[lat],
            mode='markers+text',
            marker=dict(
                size=row['2025 Revenue ($B)'] * 8,
                color=row['Growth Rate (%)'],
                colorscale='Viridis',
                showscale=True if region == "North America" else False,
                colorbar=dict(title="Growth %", tickfont=dict(color='#d0d0e0')),
                line=dict(color='white', width=2)
            ),
            text=[region],
            textposition='top center',
            textfont=dict(size=12, color='#d0d0e0', family='Rajdhani'),
            hovertemplate=f"<b>{region}</b><br>Revenue: ${row['2025 Revenue ($B)']}B<br>Growth: {row['Growth Rate (%)']}%<br>Subscribers: {row['Subscribers (M)']}M<extra></extra>",
            name=region
        ))
    
    fig_map.update_layout(
        height=500,
        geo=dict(
            showframe=False,
            showcoastlines=True,
            coastlinecolor='rgba(255,255,255,0.2)',
            showland=True,
            landcolor='rgba(255,255,255,0.05)',
            showocean=True,
            oceancolor='rgba(0,0,0,0)',
            showcountries=True,
            countrycolor='rgba(255,255,255,0.1)',
            bgcolor='rgba(0,0,0,0)',
            projection_type='natural earth'
        ),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#d0d0e0'),
        margin=dict(l=0, r=0, t=30, b=0),
        showlegend=False
    )
    
    st.plotly_chart(fig_map, use_container_width=True)
    
    # Regional deep dive
    st.markdown("### 📊 Regional Market Analysis")
    
    selected_region = st.selectbox("Select a region for detailed analysis", df_regional['Region'].tolist())
    
    region_data = df_regional[df_regional['Region'] == selected_region].iloc[0]
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        render_metric_box(f"${region_data['2025 Revenue ($B)']}B", "2025 Revenue", "#3a86ff")
    
    with col2:
        render_metric_box(f"{region_data['Growth Rate (%)']}%", "Growth Rate", "#06ffa5")
    
    with col3:
        render_metric_box(f"{region_data['Subscribers (M)']}M", "Subscribers", "#ffbe0b")
    
    # Regional context
    regional_context = {
        "North America": "Mature market with high ARPU ($8.50/month). Streaming saturation at 85% penetration. Vinyl resurgence strongest here. Focus on superfan monetization and live experiences.",
        "Europe": "Diverse regulatory landscape (EU AI Act, GDPR). Strong classical music tradition. UK remains #3 global market. Germany and France lead continental growth.",
        "Asia": "Fastest-growing major market. China rose to #4 globally. K-pop exports drive regional influence. Japan maintains strong physical market. India emerging as next billion-user market.",
        "Latin America": "Fastest-growing region (17.1%). Brazil and Mexico climbing global rankings. Reggaeton and Latin pop driving streaming. Mobile-first consumption dominant.",
        "MENA": "15.2% growth driven by youth demographics. Saudi Arabia's entertainment reforms. Egyptian and Lebanese music traditions meeting digital distribution.",
        "Sub-Saharan Africa": "15.2% growth from low base. Afrobeats global explosion (Burna Boy, Wizkid). Mobile money enabling micro-payments. Boomplay leading regional platform.",
        "Oceania": "Mature market dominated by Spotify. Strong live music culture. Australia music tourism significant. New Zealand per-capita streaming among world's highest."
    }
    
    render_section_card(f"🎯 {selected_region} Market Dynamics", 
                        regional_context.get(selected_region, "Dynamic market with unique characteristics."), 
                        title_color="#ffd700")
    
    # Growth trajectory
    st.markdown("### 📈 Projected Growth Trajectory by Region (2025–2035)")
    
    years = list(range(2025, 2036))
    
    # Projected growth curves
    growth_curves = {
        "North America": [11.2 * (1.04 ** (y-2025)) for y in years],
        "Europe": [8.5 * (1.051 ** (y-2025)) for y in years],
        "Asia": [6.8 * (1.109 ** (y-2025)) for y in years],
        "Latin America": [2.8 * (1.171 ** (y-2025)) for y in years],
        "MENA": [0.9 * (1.152 ** (y-2025)) for y in years],
        "Sub-Saharan Africa": [0.6 * (1.152 ** (y-2025)) for y in years],
        "Oceania": [0.9 * (1.038 ** (y-2025)) for y in years]
    }
    
    fig_growth = go.Figure()
    
    colors = ['#3a86ff', '#8338ec', '#ff006e', '#06ffa5', '#ffbe0b', '#DC143C', '#00CED1']
    
    for i, (region, values) in enumerate(growth_curves.items()):
        fig_growth.add_trace(go.Scatter(
            x=years, y=values,
            mode='lines+markers',
            name=region,
            line=dict(color=colors[i], width=3),
            marker=dict(size=6),
            hovertemplate=f"<b>{region}</b><br>%{{x}}: $%{{y:.1f}}B<extra></extra>"
        ))
    
    fig_growth.update_layout(
        height=450,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#d0d0e0'),
        xaxis=dict(title="Year", showgrid=True, gridcolor='rgba(255,255,255,0.1)'),
        yaxis=dict(title="Projected Revenue ($B)", showgrid=True, gridcolor='rgba(255,255,255,0.1)'),
        legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='center', x=0.5),
        hovermode='x unified',
        margin=dict(l=20, r=20, t=80, b=20)
    )
    
    st.plotly_chart(fig_growth, use_container_width=True)

# ============================================================
# FUTURE PROJECTIONS
# ============================================================
elif page == "🔮 Future Projections":
    st.markdown('<h1 class="main-title">🔮 FUTURE PROJECTIONS</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">The $200 Billion Horizon: 2025–2035 and Beyond</p>', unsafe_allow_html=True)
    
    # Goldman Sachs projections
    cols = st.columns(4)
    future_metrics = [
        ("$200B", "2035 Total Market", "Goldman Sachs", "#ff006e"),
        ("1.15B", "2030 Subscribers", "Paid Streaming", "#3a86ff"),
        ("68%", "From Emerging Markets", "New Subscribers", "#06ffa5"),
        ("$136", "Avg Ticket Price", "Major Tours 2030", "#ffbe0b")
    ]
    
    for col, (value, label, sub, color) in zip(cols, future_metrics):
        with col:
            render_metric_box(value, label, color, sub=sub)
    
    # Interactive projection calculator
    st.markdown("### 🧮 Interactive Growth Calculator")
    
    calc_cols = st.columns(3)
    
    with calc_cols[0]:
        base_revenue = st.number_input("Base Revenue 2025 ($B)", value=31.7, step=1.0)
        growth_rate = st.slider("Annual Growth %", 0.0, 20.0, 6.4, 0.1)
    
    with calc_cols[1]:
        years_project = st.slider("Projection Years", 1, 20, 10)
    
    with calc_cols[2]:
        scenario = st.selectbox("Scenario", ["Conservative", "Base Case", "Optimistic", "Goldman Sachs"])
        scenario_multipliers = {"Conservative": 0.7, "Base Case": 1.0, "Optimistic": 1.3, "Goldman Sachs": 1.5}
        multiplier = scenario_multipliers[scenario]
    
    projected = base_revenue * ((1 + growth_rate/100 * multiplier) ** years_project)
    
    st.markdown(f"""
    <div class="section-card" style="text-align: center; padding: 30px;">
        <h3 style="color: #a0a0c0; font-family: 'Rajdhani';">Projected Revenue in {2025 + years_project}</h3>
        <div style="font-family: 'Orbitron'; font-size: 3rem; color: #06ffa5; text-shadow: 0 0 30px rgba(6, 255, 165, 0.5);">
            ${projected:.1f}B
        </div>
        <p style="color: #a0a0c0;">Under {scenario} scenario with {growth_rate * multiplier:.1f}% effective growth</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Future technologies timeline
    st.markdown("### 🚀 Technology Roadmap: 2025–2035")
    
    future_tech = [
        {"year": 2026, "tech": "Licensed AI Music Services", "desc": "Warner/UMG launch subscription platforms with artist-opt-in AI generation", "impact": "High", "color": "#3a86ff"},
        {"year": 2027, "tech": "Spatial Audio Standard", "desc": "Dolby Atmos and Sony 360 Reality Audio become default formats", "impact": "Medium", "color": "#8338ec"},
        {"year": 2028, "tech": "Neural Music Interfaces", "desc": "First commercial brain-computer devices for thought-to-melody composition", "impact": "Very High", "color": "#ff006e"},
        {"year": 2029, "tech": "Holographic Concerts", "desc": "Photorealistic AI performers tour globally without physical presence", "impact": "High", "color": "#06ffa5"},
        {"year": 2030, "tech": "Quantum Audio Processing", "desc": "Quantum computers enable impossible acoustic simulations", "impact": "Medium", "color": "#ffbe0b"},
        {"year": 2031, "tech": "Biometric Composition", "desc": "Music generated in real-time based on heart rate, stress levels, EEG", "impact": "High", "color": "#DC143C"},
        {"year": 2032, "tech": "Emotion-Responsive AI", "desc": "AI composers that adapt to listener's emotional state via facial/biometric monitoring", "impact": "Very High", "color": "#00CED1"},
        {"year": 2033, "tech": "Decentralized Music Rights", "desc": "Blockchain-based automatic royalty distribution with smart contracts", "impact": "High", "color": "#3a86ff"},
        {"year": 2034, "tech": "Genetic Music Therapy", "desc": "Personalized compositions based on genetic markers for optimal therapeutic effect", "impact": "Very High", "color": "#06ffa5"},
        {"year": 2035, "tech": "Full Sensory Immersion", "desc": "Music combined with haptic suits, scent diffusion, and taste modulation", "impact": "Medium", "color": "#ffbe0b"}
    ]
    
    for tech in future_tech:
        impact_badge = {"Low": "🟢", "Medium": "🟡", "High": "🟠", "Very High": "🔴"}
        title = f"{tech['year']} | {tech['tech']} <span style='float: right; background: {tech['color']}33; color: {tech['color']}; padding: 2px 10px; border-radius: 10px; font-size: 0.7rem;'>{impact_badge.get(tech['impact'], '⚪')} {tech['impact']} Impact</span>"
        render_section_card(title, tech['desc'], border_color=tech['color'], title_color="#ffd700")
    
    # Scenario comparison
    st.markdown("### 📊 Scenario Comparison: 2035 Market Size")
    
    scenarios = {
        "Conservative": {"recorded": 45, "live": 85, "publishing": 13, "other": 20},
        "Base Case": {"recorded": 65, "live": 120, "publishing": 18.9, "other": 35},
        "Optimistic": {"recorded": 85, "live": 160, "publishing": 25, "other": 50},
        "Goldman Sachs": {"recorded": 75, "live": 140, "publishing": 22, "other": 45}
    }
    
    fig_scenario = go.Figure()
    
    scenario_names = list(scenarios.keys())
    segment_names = ["Recorded", "Live", "Publishing", "Other"]
    segment_colors = ["#3a86ff", "#ff006e", "#ffbe0b", "#06ffa5"]
    
    for i, segment in enumerate(segment_names):
        values = [scenarios[s][segment.lower()] for s in scenario_names]
        fig_scenario.add_trace(go.Bar(
            name=segment,
            x=scenario_names,
            y=values,
            marker_color=segment_colors[i],
            text=values,
            textposition='auto'
        ))
    
    fig_scenario.update_layout(
        height=450,
        barmode='stack',
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#d0d0e0'),
        xaxis=dict(title="Scenario", showgrid=False),
        yaxis=dict(title="Revenue ($B)", showgrid=True, gridcolor='rgba(255,255,255,0.1)'),
        legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='center', x=0.5),
        margin=dict(l=20, r=20, t=80, b=20)
    )
    
    st.plotly_chart(fig_scenario, use_container_width=True)
    
    # Key drivers
    st.markdown("### 🎯 Key Growth Drivers")
    
    driver_cols = st.columns(2)
    
    with driver_cols[0]:
        content = """<ul style="color: #d0d0e0; line-height: 2;">
                <li><b>Streaming acceleration:</b> 12% annual growth through 2030</li>
                <li><b>AI collaboration tools:</b> Lower barriers to creation</li>
                <li><b>Spatial/immersive audio:</b> New premium tiers</li>
                <li><b>Blockchain rights management:</b> Transparent royalties</li>
                <li><b>5G/6G infrastructure:</b> Seamless high-quality streaming</li>
            </ul>"""
        render_section_card("📱 Technology Drivers", content, css_class="info-tech", title_color="#3a86ff")
    
    with driver_cols[1]:
        content = """<ul style="color: #d0d0e0; line-height: 2;">
                <li><b>Emerging markets:</b> 68% of new subscribers from developing economies</li>
                <li><b>Tencent Music expansion:</b> From 11% to 23% global market share</li>
                <li><b>Superfan monetization:</b> 20% of users spend 2x average</li>
                <li><b>Music tourism:</b> $3.2B+ direct economic impact</li>
                <li><b>Brand partnerships:</b> $346M+ from single festival deals</li>
            </ul>"""
        render_section_card("🌍 Market Drivers", content, css_class="info-econ", title_color="#ffbe0b")

# ============================================================
# DATA EXPLORER
# ============================================================
elif page == "📊 Data Explorer":
    st.markdown('<h1 class="main-title">📊 DATA EXPLORER</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Explore the Raw Data Behind the Sonic Odyssey</p>', unsafe_allow_html=True)
    
    # Dataset selector
    dataset = st.selectbox("Select Dataset", [
        "Economic Evolution (1999–2035)",
        "Regional Markets 2025",
        "Neuroscience Effectiveness",
        "AI Legal Timeline",
        "Complete Era Database"
    ])
    
    if dataset == "Economic Evolution (1999–2035)":
        df = pd.DataFrame(economic_data)
        st.dataframe(df.style.background_gradient(cmap='viridis', subset=['Recorded Music ($B)', 'Live Music ($B)', 'Total Industry ($B)']),
                    use_container_width=True, height=400)
        
        # Download option
        csv = df.to_csv(index=False)
        st.download_button("📥 Download CSV", csv, "music_economy_evolution.csv", "text/csv")
        
        st.markdown("""
        <div class="section-card">
            <h4 style="color: #ffd700;">📋 Dataset Information</h4>
            <p style="color: #d0d0e0;">
                <b>Sources:</b> IFPI Global Music Report 2026, Goldman Sachs Music in the Air report, 
                PwC Global Entertainment & Media Outlook.<br>
                <b>Methodology:</b> Recorded music from IFPI; live music from live nation/Pollstar; 
                publishing from CISAC/NMPA; projections from Goldman Sachs analyst consensus.<br>
                <b>Last Updated:</b> May 2026
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    elif dataset == "Regional Markets 2025":
        df = pd.DataFrame(regional_data)
        st.dataframe(df.style.background_gradient(cmap='plasma', subset=['2025 Revenue ($B)', 'Growth Rate (%)']),
                    use_container_width=True, height=300)
        
        csv = df.to_csv(index=False)
        st.download_button("📥 Download CSV", csv, "regional_music_markets_2025.csv", "text/csv")
        
        st.markdown("""
        <div class="section-card">
            <h4 style="color: #ffd700;">📋 Dataset Information</h4>
            <p style="color: #d0d0e0;">
                <b>Sources:</b> IFPI Global Music Report 2026, regional trade associations.<br>
                <b>Note:</b> MENA = Middle East & North Africa. Subscriber counts are paid streaming only.<br>
                <b>Last Updated:</b> May 2026
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    elif dataset == "Neuroscience Effectiveness":
        df = pd.DataFrame(neuro_data)
        st.dataframe(df.style.background_gradient(cmap='Greens', subset=['Effectiveness Score']),
                    use_container_width=True, height=300)
        
        csv = df.to_csv(index=False)
        st.download_button("📥 Download CSV", csv, "music_therapy_effectiveness.csv", "text/csv")
        
        st.markdown("""
        <div class="section-card">
            <h4 style="color: #ffd700;">📋 Dataset Information</h4>
            <p style="color: #d0d0e0;">
                <b>Sources:</b> Meta-analysis of 14 studies (2010–2025) on music therapy cognitive effects; 
                Cochrane Reviews; American Music Therapy Association.<br>
                <b>Effectiveness Score:</b> Standardized mean difference (SMD) from meta-analyses where available, 
                otherwise composite score from available RCTs.<br>
                <b>Last Updated:</b> May 2026
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    elif dataset == "AI Legal Timeline":
        df = pd.DataFrame(ai_timeline)
        st.dataframe(df, use_container_width=True, height=300)
        
        csv = df.to_csv(index=False)
        st.download_button("📥 Download CSV", csv, "ai_music_legal_timeline.csv", "text/csv")
        
        st.markdown("""
        <div class="section-card">
            <h4 style="color: #ffd700;">📋 Dataset Information</h4>
            <p style="color: #d0d0e0;">
                <b>Sources:</b> RIAA press releases, court filings (S.D.N.Y.), SEC filings, 
                trade press (Music Business Worldwide, Billboard).<br>
                <b>Impact Score:</b> Subjective 1–10 scale based on industry analyst consensus 
                regarding market disruption potential.<br>
                <b>Last Updated:</b> May 2026
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    elif dataset == "Complete Era Database":
        # Flatten the timeline data
        flat_data = []
        for era_name, era_info in timeline_data.items():
            for event in era_info['events']:
                flat_data.append({
                    "Era": era_name,
                    "Period": era_info['period'],
                    "Year": event['year'],
                    "Event": event['title'],
                    "Description": event['desc'],
                    "Economy": era_info['economy'],
                    "Neuroscience": era_info['neuroscience']
                })
        
        df = pd.DataFrame(flat_data)
        st.dataframe(df, use_container_width=True, height=500)
        
        csv = df.to_csv(index=False)
        st.download_button("📥 Download CSV", csv, "complete_music_history_database.csv", "text/csv")
        
        st.markdown("""
        <div class="section-card">
            <h4 style="color: #ffd700;">📋 Dataset Information</h4>
            <p style="color: #d0d0e0;">
                <b>Sources:</b> Synthesized from archaeological journals (Nature, Science), 
                music history texts (Taruskin, Grout/Palisca), economic reports (IFPI, Goldman Sachs), 
                and neuroscience literature (Nature Neuroscience, Frontiers in Psychology).<br>
                <b>Scope:</b> 50,000 BCE to 2035 CE.<br>
                <b>Last Updated:</b> May 2026
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # Custom query builder
    st.markdown("### 🔍 Custom Data Query")
    
    query_col1, query_col2 = st.columns(2)
    
    with query_col1:
        query_era = st.multiselect("Filter by Era", list(timeline_data.keys()), default=list(timeline_data.keys())[:3])
    
    with query_col2:
        query_metric = st.selectbox("Metric to Analyze", ["Event Count", "Economic Complexity", "Technological Innovation", "Neuroscience Integration"])
    
    if st.button("🔎 GENERATE ANALYSIS"):
        filtered_events = []
        for era in query_era:
            for event in timeline_data[era]['events']:
                filtered_events.append({
                    "Era": era,
                    "Year": event['year'],
                    "Event": event['title']
                })
        
        st.success(f"Found {len(filtered_events)} events across {len(query_era)} eras")
        
        # Simple visualization
        era_counts = pd.DataFrame(filtered_events)['Era'].value_counts().reset_index()
        era_counts.columns = ['Era', 'Event Count']
        
        fig_query = px.bar(era_counts, x='Era', y='Event Count', 
                          color='Era', color_discrete_sequence=px.colors.sequential.Plasma)
        fig_query.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#d0d0e0')
        )
        
        st.plotly_chart(fig_query, use_container_width=True)

# ============================================================
# FOOTER
# ============================================================
st.markdown("""
<div style="text-align: center; padding: 40px 20px; margin-top: 50px; 
border-top: 1px solid rgba(255,255,255,0.1);">
    <p style="font-family: 'Orbitron'; color: #ffd700; font-size: 1.2rem;">
        🎵 THE SONIC ODYSSEY
    </p>
    <p style="color: #a0a0c0; font-size: 0.9rem;">
        From prehistoric caves to neural interfaces — the song continues.
    </p>
    <p style="color: #666; font-size: 0.8rem; margin-top: 20px;">
        Data compiled from IFPI, Goldman Sachs, RIAA, Nature, Science, and academic sources.<br>
        Built with Streamlit • Visualization with Plotly • Design by AI
    </p>
    <p style="color: #444; font-size: 0.75rem; margin-top: 10px;">
        "Music is the universal language of mankind." — Henry Wadsworth Longfellow
    </p>
</div>
""", unsafe_allow_html=True)

# Easter egg: Secret trigger
if st.sidebar.button("✨", help="Unlock the secret of music", key="easter_trigger"):
    st.session_state['easter_egg'] = True

if st.session_state.get('easter_egg', False):
    st.balloons()
    st.markdown("""
    <div style="text-align: center; padding: 20px; background: rgba(255,0,110,0.1); border-radius: 15px; margin: 20px 0;">
        <h3 style="color: #ff006e; font-family: 'Orbitron';">🎉 EASTER EGG UNLOCKED!</h3>
        <p style="color: #d0d0e0;">You've discovered the hidden feature! Music is truly infinite.</p>
    </div>
    """, unsafe_allow_html=True)