#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Dec 23 15:06:20 2026

@author: mariaassuntaiacovo
"""
import time
import streamlit as st

st.set_page_config(
    page_title="Che belva ti senti?",
    page_icon="🦁",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# CSS personalizzato per un look moderno, colorato e mobile-friendly
st.markdown("""
    <style>
    /* Sfondo generale morbido */
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #e4ecf7 100%);
    }
    
    /* Riduce margini su smartphone */
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2.5rem;
        padding-left: 1rem;
        padding-right: 1rem;
    }

    /* Titolo principale */
    .main-title {
        font-size: 2.4rem;
        font-weight: 900;
        text-align: center;
        background: linear-gradient(90deg, #ff512f, #dd2476);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
    }
    .subtitle {
        text-align: center;
        color: #4a5568;
        font-size: 1rem;
        font-weight: 500;
        margin-bottom: 1.8rem;
    }

    /* Box domande stile Card colorata e Bold */
    .question-box {
        background: #ffffff;
        border-left: 6px solid #dd2476;
        border-radius: 14px 14px 0 0;
        padding: 16px 18px 8px 18px;
        margin-top: 18px;
        margin-bottom: 6px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.06);
    }
    .question-box.blue {
        border-left-color: #2563eb;
    }
    .question-box.orange {
        border-left-color: #f97316;
    }
    .question-box.purple {
        border-left-color: #7c3aed;
    }
    .question-text {
        font-size: 1.12rem;
        font-weight: 800;
        color: #1e293b;
        margin: 0;
        line-height: 1.35;
    }

    /* Stile dei radio button sotto le card */
    div[role="radiogroup"] {
        background: #ffffff;
        padding: 10px 16px 14px 16px;
        border-radius: 0 0 14px 14px;
        margin-top: -10px;
        margin-bottom: 10px;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.04);
    }
    div[role="radiogroup"] label {
        padding: 7px 0px;
        font-size: 1rem;
        font-weight: 600;
        color: #334155;
    }

    /* Pulsanti grandi e vistosi (perfetti per smartphone) */
    div.stButton > button {
        width: 100%;
        height: 3.4rem;
        font-size: 1.15rem;
        font-weight: 800;
        border-radius: 14px;
        border: none;
        background: linear-gradient(90deg, #ff512f, #dd2476);
        color: white;
        box-shadow: 0 6px 16px rgba(221, 36, 118, 0.35);
        margin-top: 16px;
        transition: transform 0.15s ease;
    }
    div.stButton > button:hover {
        transform: scale(1.01);
        color: white;
    }

    /* Card finale del risultato */
    .result-card {
        background: #ffffff;
        border-radius: 20px;
        padding: 24px 20px;
        text-align: center;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
        border: 3px solid #ff512f;
        margin-top: 12px;
    }
    .result-badge {
        display: inline-block;
        background: #fff1f2;
        color: #e11d48;
        font-weight: 800;
        font-size: 0.85rem;
        padding: 6px 14px;
        border-radius: 999px;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 10px;
    }
    .result-animal {
        font-size: 2.2rem;
        font-weight: 900;
        color: #ea580c;
        margin: 8px 0 12px 0;
    }
    .trait-pill {
        background: #f8fafc;
        border: 2px solid #e2e8f0;
        border-radius: 12px;
        padding: 12px;
        margin: 10px 0;
        text-align: left;
        font-weight: 600;
        color: #1e293b;
    }
    .reveal-banner {
        background: linear-gradient(90deg, #f97316, #ea580c);
        color: white;
        font-size: 1.25rem;
        font-weight: 800;
        padding: 16px;
        border-radius: 14px;
        text-align: center;
        margin-top: 20px;
        box-shadow: 0 6px 18px rgba(234, 88, 12, 0.35);
    }
    </style>
""", unsafe_allow_html=True)

# Stato della sessione
if "step" not in st.session_state:
    st.session_state.step = 1

# Header fisso
st.markdown('<div class="main-title">Che belva ti senti?</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Assessment attitudinale e comportamentale · Profilo Predominante</div>', unsafe_allow_html=True)

# --- STEP 1: INTRODUZIONE ---
if st.session_state.step == 1:
    st.markdown("""
        <div class="question-box blue">
            <p class="question-text">👋 Prima di iniziare l'analisi, inserisci il tuo nome:</p>
        </div>
    """, unsafe_allow_html=True)
    
    nome = st.text_input("Nome", placeholder="Scrivi qui il tuo nome...", label_visibility="collapsed")
    
    st.write("")
    if st.button("Inizia il Test →"):
        if nome.strip():
            st.session_state.nome = nome.strip()
            st.session_state.step = 2
            st.rerun()
        else:
            st.warning("Inserisci il tuo nome per procedere!")

# --- STEP 2: LE TUE DOMANDE PERSONALIZZATE ---
elif st.session_state.step == 2:
    st.markdown(f"**Candidato/a:** `{st.session_state.nome}` — Rispondi con la massima sincerità.")

    # Domanda 1
    st.markdown("""
        <div class="question-box">
            <p class="question-text">1. Come ti comporti quando il tuo amico Pinci inizia a imporre il suo pensiero durante una tranquilla chiacchierata tra amici?</p>
        </div>
    """, unsafe_allow_html=True)
    st.radio(
        "q1",
        [
            "A) Sorrido e annuisco",
            "B) Gli offro qualcosa da bere",
            "C) Gli faccio vedere davvero chi comanda",
            "D) Parto con le mie lezioni filosofiche sulla vita"
        ],
        label_visibility="collapsed"
    )

    # Domanda 2
    st.markdown("""
        <div class="question-box blue">
            <p class="question-text">2. Domanda molto complicata: che lavoro fa tuo zio?</p>
        </div>
    """, unsafe_allow_html=True)
    st.radio(
        "q2",
        [
            "A) Il fruttivendolo abusivo a Livraga",
            "B) Il pizzaiolo imprenditore",
            "C) Il parrucchiere"
        ],
        label_visibility="collapsed"
    )

    # Domanda 3
    st.markdown("""
        <div class="question-box orange">
            <p class="question-text">3. Qual è la tua reazione alla domanda: "Cosa si fa a Capodanno?"</p>
        </div>
    """, unsafe_allow_html=True)
    st.radio(
        "q3",
        [
            "A) Cerchi molte soluzioni",
            "B) Non ci pensi, in fondo mancano solo cinque giorni...",
            "C) Ponte di Legnooooo"
        ],
        label_visibility="collapsed"
    )

    # Domanda 4
    st.markdown("""
        <div class="question-box purple">
            <p class="question-text">4. Chi reputi TORO DELL'ANNO 2026?</p>
        </div>
    """, unsafe_allow_html=True)
    st.radio(
        "q4",
        [
            "A) Dario, perché ha lo status",
            "B) Desi, perché riesce ancora a vomitare sul tavolo a 26 anni...",
            "C) Te stesso"
        ],
        label_visibility="collapsed"
    )

    if st.button("Elabora il mio profilo ✨"):
        st.session_state.step = 3
        st.rerun()

# --- STEP 3: CALCOLO E REVEAL ---
elif st.session_state.step == 3:
    with st.spinner("Valutazione delle risposte in corso..."):
        time.sleep(1.8)
    with st.spinner("Incrocio con il database del Toro dell'Anno..."):
        time.sleep(1.8)
    with st.spinner("Generazione del profilo animale definitivo..."):
        time.sleep(1.5)

    st.balloons()

    st.markdown(f"""
        <div class="result-card">
            <div class="result-badge">Analisi Completata · {st.session_state.nome}</div>
            <div style="font-size: 1.05rem; color: #475569; font-weight: 600;">La tua vera natura è:</div>
            <div class="result-animal">🐠 IL PESCE ROSSO</div>
        </div>
    """, unsafe_allow_html=True)

    st.write("")
    # Immagine del pesce rosso ad alta qualità
    st.image(
        "/Users/mariaassuntaiacovo/pescerosso.jpg",
        use_container_width=True
    )

    st.markdown("""
        <div class="trait-pill">🧠 <b>Gestione dello stress:</b> Resetti tutto ogni 3 secondi, zero rancori.</div>
        <div class="trait-pill">🔄 <b>Problem solving:</b> Giri intorno agli ostacoli con estrema eleganza.</div>
        <div class="trait-pill">✨ <b>Leadership:</b> Silenziosa, magnetica e con lo sguardo perennemente sornione.</div>
    """, unsafe_allow_html=True)

    st.markdown("""
        <div class="reveal-banner">
            🎁 Ora puoi aprire il tuo regalo...
        </div>
    """, unsafe_allow_html=True)

    st.write("")
    if st.button("🔄 Rifai il test"):
        st.session_state.step = 1
        st.rerun()