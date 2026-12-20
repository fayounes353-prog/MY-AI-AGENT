import streamlit as st
from datetime import date
from io import BytesIO
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

st.set_page_config(page_title="Comptabilité Maroc AI", page_icon="🇲🇦", layout="wide")
st.title("🇲🇦 Comptabilité Maroc AI")
st.caption("Outil de gestion et de calcul — version MVP. Vérifiez les résultats selon votre situation et la réglementation en vigueur.")

with st.sidebar:
    st.header("Navigation")
    page = st.radio("Module", ["Tableau de bord", "Calcul TVA", "Facture simple", "Écriture comptable"])
    st.divider()
    st.caption("Version 0.1 • Démonstration")

if page == "Tableau de bord":
    st.subheader("Bienvenue")
    c1,c2,c3 = st.columns(3)
    c1.metric("Modules disponibles", "3")
    c2.metric("Langue", "Français")
    c3.metric("Version", "0.1")
    st.info("Commencez par le calcul de TVA ou créez une facture simple.")
    st.markdown("**Prochaines évolutions :** clients/fournisseurs, export PDF, journal général, rapprochement bancaire et espace utilisateur.")

elif page == "Calcul TVA":
    st.subheader("Calcul de TVA")
    mode = st.radio("Type de calcul", ["HT vers TTC", "TTC vers HT"], horizontal=True)
    taux = st.selectbox("Taux de TVA (%)", [20, 14, 10, 7, 0], index=0)
    montant = st.number_input("Montant (DH)", min_value=0.0, value=1000.0, step=100.0, format="%.2f")
    if mode == "HT vers TTC":
        ht = montant
        tva = ht * taux / 100
        ttc = ht + tva
    else:
        ttc = montant
        ht = ttc / (1 + taux/100) if taux else ttc
        tva = ttc - ht
    a,b,c = st.columns(3)
    a.metric("Montant HT", f"{ht:,.2f} DH")
    b.metric("TVA", f"{tva:,.2f} DH")
    c.metric("Montant TTC", f"{ttc:,.2f} DH")
    st.caption("Calcul arithmétique indicatif. Le taux applicable dépend de la nature de l'opération et des règles fiscales en vigueur.")

elif page == "Facture simple":
    st.subheader("Créer une facture")
    with st.form("invoice"):
        col1,col2 = st.columns(2)
        with col1:
            numero = st.text_input("N° facture", value="FA-2026-001")
            emetteur = st.text_input("Votre société", placeholder="Nom de la société")
            ice = st.text_input("ICE (facultatif)")
        with col2:
            client = st.text_input("Client")
            date_facture = st.date_input("Date", value=date.today())
            taux = st.selectbox("TVA (%)", [20,14,10,7,0])
        designation = st.text_input("Désignation", value="Prestation de service")
        qte = st.number_input("Quantité", min_value=0.01, value=1.0, step=1.0)
        prix = st.number_input("Prix unitaire HT (DH)", min_value=0.0, value=1000.0, step=100.0)
        submitted = st.form_submit_button("Calculer la facture")
    if submitted:
        ht = qte * prix
        tva = ht * taux / 100
        ttc = ht + tva
        st.markdown("### Aperçu")
        st.write(f"**{emetteur or 'Émetteur'}** — ICE : {ice or 'Non renseigné'}")
        st.write(f"Facture **{numero}** • {date_facture} • Client : **{client or 'Non renseigné'}**")
        st.table([{"Désignation":designation,"Qté":qte,"PU HT":f"{prix:.2f} DH","Total HT":f"{ht:.2f} DH"}])
        x,y,z = st.columns(3)
        x.metric("Total HT", f"{ht:,.2f} DH")
        y.metric("TVA", f"{tva:,.2f} DH")
        z.metric("Net à payer TTC", f"{ttc:,.2f} DH")
        st.warning("Cette version est un calculateur et aperçu, pas encore une facture fiscale certifiée. Complétez les mentions légales obligatoires avant émission.")

elif page == "Écriture comptable":
    st.subheader("Proposition d'écriture — achat ou vente")
    sens = st.selectbox("Nature", ["Achat", "Vente"])
    ht = st.number_input("Montant HT (DH)", min_value=0.0, value=1000.0, step=100.0)
    taux = st.selectbox("Taux TVA (%)", [20,14,10,7,0])
    tva = ht*taux/100
    ttc = ht+tva
    if sens == "Achat":
        rows = [
            ("6111", "Achats / charges (à adapter)", ht, 0),
            ("34552", "État - TVA récupérable (si déductible)", tva, 0),
            ("4411", "Fournisseurs", 0, ttc),
        ]
    else:
        rows = [
            ("3421", "Clients", ttc, 0),
            ("7111", "Ventes / prestations (à adapter)", 0, ht),
            ("4455", "État - TVA facturée", 0, tva),
        ]
    st.table([{"Compte":n,"Libellé":l,"Débit (DH)":f"{d:.2f}","Crédit (DH)":f"{c:.2f}"} for n,l,d,c in rows])
    st.metric("Contrôle équilibre", "Équilibrée" if abs(sum(r[2] for r in rows)-sum(r[3] for r in rows))<0.01 else "À vérifier")
    st.caption("Comptes indicatifs du plan comptable marocain : adaptez-les à votre plan, à la nature de l'opération et au traitement fiscal réel.")

st.divider()
st.caption("Comptabilité Maroc AI • Outil d'aide — ne remplace pas la validation d'un professionnel comptable ou fiscal.")
