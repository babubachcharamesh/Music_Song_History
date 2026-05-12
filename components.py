import streamlit as st

def render_metric_box(value, label, color, sub=None, growth=None):
    sub_html = f'<div style="color: #a0a0c0; font-size: 0.75rem; margin-top: 5px;">{sub}</div>' if sub else ""
    growth_html = f'<div style="color: {color}; font-size: 0.8rem; margin-top: 5px;">📈 {growth}</div>' if growth else ""
    
    st.markdown(
        f'<div class="metric-box" style="border-color: {color};">'
        f'<div class="metric-value" style="color: {color};">{value}</div>'
        f'<div class="metric-label">{label}</div>'
        f'{sub_html}{growth_html}</div>', 
        unsafe_allow_html=True
    )

def render_section_card(title, content=None, css_class="", border_color=None, title_color="#ffd700"):
    border_style = f"border-left: 4px solid {border_color};" if border_color else ""
    
    html = f'<div class="section-card {css_class}" style="{border_style}">'
    html += f'<h4 style="color: {title_color};">{title}</h4>'
    if content:
        html += f'<p style="color: #d0d0e0; line-height: 1.6;">{content}</p>'
    html += '</div>'
    st.markdown(html, unsafe_allow_html=True)

def render_event_item(year, title, desc, icon):
    st.markdown(
        f'<div style="display: flex; align-items: start; margin: 10px 0; padding: 10px; background: rgba(255,255,255,0.02); border-radius: 8px;">'
        f'<span style="font-size: 1.5rem; margin-right: 15px;">{icon}</span>'
        f'<div><span style="color: #ff006e; font-weight: bold; font-family: \'Orbitron\';">{year}</span>'
        f'<br><span style="color: #d0d0e0; font-weight: 600;">{title}</span>'
        f'<br><span style="color: #a0a0c0; font-size: 0.9rem;">{desc}</span></div></div>',
        unsafe_allow_html=True
    )

def render_era_header(name, period, color):
    st.markdown(
        f'<div class="section-card">'
        f'<h2 style="color: {color}; font-family: \'Cinzel\'; font-size: 2.5rem; text-align: center;">{name}</h2>'
        f'<p style="text-align: center; color: #a0a0c0; font-size: 1.2rem; letter-spacing: 3px;">{period}</p></div>',
        unsafe_allow_html=True
    )
