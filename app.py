import streamlit as st
import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns

# Configuration de la page
st.set_page_config(page_title="Academic Predictor - UY1", layout="wide")

# Fichier de stockage (Base de données locale)
DATA_FILE = "stats_etudiants_uy1.csv"

# Chargement des données
if os.path.exists(DATA_FILE):
    df = pd.read_csv(DATA_FILE)
else:
    df = pd.DataFrame(columns=["UE", "Note_CC", "Heures_Etude", "Assiduite", "Stress"])

# --- INTERFACE DE COLLECTE (SIDEBAR) ---
st.sidebar.header("📥 Collecte des Données")
with st.sidebar.form("mon_formulaire", clear_on_submit=True):
    ues = ["Mathématiques (TGS 212)", "INF 232", "INF 212", "INF 222", "PPE", "INF 242", "INF 262"]
    ue_choisie = st.selectbox("Choisir l'UE", ues)
    note = st.number_input("Note de CC (0-20)", 0.0, 20.0, 10.0)
    h_etude = st.number_input("Heures d'étude / semaine", 0, 100, 5)
    presence = st.slider("Taux de présence (%)", 0, 100, 80)
    stress = st.select_slider("Niveau de Stress", options=range(1, 11), value=5)
    
    valider = st.form_submit_button("Enregistrer")

if valider:
    nouvelle_ligne = pd.DataFrame([[ue_choisie, note, h_etude, presence, stress]], columns=df.columns)
    df = pd.concat([df, nouvelle_ligne], ignore_index=True)
    df.to_csv(DATA_FILE, index=False)
    st.sidebar.success("Donnée enregistrée avec succès !")

# --- ANALYSE DESCRIPTIVE (MAIN PAGE) ---
st.title("📊 Analyse Descriptive - Programme INF 232")

if not df.empty:
    # 1. Résumé statistique (Moyennes)
    col1, col2, col3 = st.columns(3)
    col1.metric("Moyenne CC", f"{df['Note_CC'].mean():.2f}/20")
    col2.metric("Assiduité Moyenne", f"{df['Assiduite'].mean():.1f}%")
    col3.metric("Stress Global", f"{df['Stress'].mean():.1f}/10")

    st.divider()

    # 2. Graphiques avec Matplotlib et Seaborn
    c1, c2 = st.columns(2)
    
    with c1:
        st.subheader("Répartition des Notes par UE")
        fig1, ax1 = plt.subplots()
        sns.barplot(data=df, x="UE", y="Note_CC", ax=ax1, palette="viridis")
        plt.xticks(rotation=45)
        st.pyplot(fig1)

    with c2:
        st.subheader("Analyse de Corrélation (Régression)")
        fig2, ax2 = plt.subplots()
        # Droite de régression : Note en fonction des Heures d'étude
        sns.regplot(data=df, x="Heures_Etude", y="Note_CC", ax=ax2, color="red")
        st.pyplot(fig2)

    # 3. Affichage du tableau
    st.write("### Base de données brute")
    st.dataframe(df)
else:
    st.info("L'application est prête. Veuillez remplir le formulaire à gauche pour générer les analyses.")
