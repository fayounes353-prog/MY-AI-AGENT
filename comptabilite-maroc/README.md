# Comptabilité Maroc AI — MVP

Application Streamlit en français pour :
- calcul HT / TVA / TTC ;
- aperçu de facture simple ;
- proposition indicative d'écriture d'achat ou de vente.

## Lancer localement
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Déploiement Streamlit Community Cloud
Créer une nouvelle application en choisissant ce dépôt, puis le fichier principal :
`comptabilite-maroc/app.py`

Dépendances : Streamlit et OpenPyXL.

**Important :** version MVP de démonstration. Les taux, comptes et mentions de facture doivent être vérifiés selon la réglementation marocaine applicable. Ne pas y stocker de données clients confidentielles sans ajouter une authentification et des protections adaptées.
