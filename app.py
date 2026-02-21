import streamlit as st
import numpy as np

# 1. THE BRAIN (Your Exact Code from Colab)
def elite_quant_model(home, away, h_net, a_net, h_w8, a_w8, sims=10000):
    # W8 Momentum Adjustment Logic
    h_adj = h_net + (h_w8 * 0.18)
    a_adj = a_net + (a_w8 * 0.18)
    
    # 10,000 Iteration Engine
    h_sims = np.random.poisson(h_adj, sims)
    a_sims = np.random.poisson(a_adj, sims)
    
    # Probability Calculations
    h_win_prob = np.sum(h_sims > a_sims) / sims
    a_win_prob = np.sum(a_sims > h_sims) / sims
    
    total_goals = h_sims + a_sims
    o15 = np.sum(total_goals > 1.5) / sims
    o25 = np.sum(total_goals > 2.5) / sims
    u35 = np.sum(total_goals < 3.5) / sims
    u45 = np.sum(total_goals < 4.5) / sims
    
    # Win Either Half Logic
    h_weh = "HIGH" if (h_win_prob > 0.60 or h_w8 > 0.5) else "LOW"
    
    # Quant Performance Metrics
    h_total_shots = np.random.normal(h_adj * 6.5, 3.0, sims).mean()
    h_sot = h_total_shots * 0.34
    f_total = 23.5 - (h_w8 + a_w8) * 2.5
    gk_total = 16.5 - (h_adj + a_adj) * 1.5
    
    # Final Risk Assessment
    confidence = max(h_win_prob, a_win_prob, o25, u35)
    risk = "LOW" if confidence > 0.76 else "MEDIUM" if confidence > 0.62 else "HIGH"

    # --- THE WEBSITE OUTPUT ---
    st.divider()
    st.header(f"🚀 MODEL-APPROVED: {home} vs {away}")
    st.metric("Confidence Score", f"{confidence:.1%}", f"Risk: {risk}")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Match Result")
        st.write(f"**Winner:** {home if h_win_prob > a_win_prob else away}")
        st.write(f"**Win Either Half ({home}):** {h_weh}")
        st.write(f"**Fouls:** {f_total:.1f} | **Goal Kicks:** {gk_total:.1f}")
    with col2:
        st.subheader("Goal Markets")
        st.write(f"**Over 1.5:** {o15:.1%} | **Over 2.5:** {o25:.1%}")
        st.write(f"**Under 3.5:** {u35:.1%} | **Under 4.5:** {u45:.1%}")
        st.write(f"**Shots:** {h_total_shots:.1f} | **SOT:** {h_sot:.1f}")

# 2. THE WEBSITE INTERFACE
st.title("🎯 Quant-Sim 10K Elite")
st.write("W8 Momentum + Algorithmic Reasoning Model")

with st.container():
    c1, c2 = st.columns(2)
    with c1:
        h_team = st.text_input("Home Team", "Arsenal")
        h_n = st.number_input("Net Rating (Home)", 2.1)
        h_w = st.slider("W8 Momentum (Home)", -1.0, 1.0, 0.7)
    with c2:
        a_team = st.text_input("Away Team", "Liverpool")
        a_n = st.number_input("Net Rating (Away)", 1.8)
        a_w = st.slider("W8 Momentum (Away)", -1.0, 1.0, 0.3)

if st.button("RUN 10,000 SIMULATIONS"):
    elite_quant_model(h_team, a_team, h_n, a_n, h_w, a_w)
    
