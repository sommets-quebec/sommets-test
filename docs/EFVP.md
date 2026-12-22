# Évaluation des facteurs relatifs à la vie privée (EFVP) — Sommets de l'Est

*Brouillon préparé le 17 décembre 2026, mis à jour le 22 décembre 2026, à relire et à approuver par le responsable de la protection des renseignements personnels (l'administrateur du site).*

## 1. Projet
Site Web gratuit et non commercial (https://sommets-quebec.github.io) : carte 3D des montagnes, sentiers et voies d'escalade. Comptes facultatifs pour synchroniser un carnet personnel, ajouter des amis, publier des avis et organiser des sorties.

## 2. Renseignements personnels recueillis (seulement si la personne crée un compte)
| Renseignement | Finalité | Accès |
|---|---|---|
| Courriel, mot de passe (géré par Firebase, jamais visible) | Connexion, réinitialisation | La personne ; l'administrateur voit le courriel |
| Nom ou surnom | Affichage aux amis et sur les avis | Amis ; public pour les avis |
| Carnet (sommets, randonnées, voies, dates, notes, itinéraires, traces GPX) | Synchronisation entre appareils | La personne seulement (l'administrateur peut l'effacer sur demande ; il ne le voit pas dans le site) |
| Amis, activité partagée, statistiques de défis | Fonctions sociales (partage **désactivé par défaut**) | Amis acceptés |
| Avis et photos de sentiers | Information des randonneurs | Public |
| Sorties de groupe | Organisation | Personnes invitées |
| Messages « Nous joindre » | Répondre aux demandes | Administrateur ; supprimés une fois traités |

Non recueilli : position (reste dans le navigateur), photos du carnet (restent sur l'appareil), statistiques de navigation, publicité.

## 3. Communication hors Québec
- **Cloud Firestore** (contenu des comptes) : région `northamerica-northeast1` (Montréal).
- **Firebase Authentication** (courriel, identifiant, empreinte du mot de passe) : Google LLC, traitement possible aux États-Unis.
- Bibliothèques de code : hébergées sur le site. L'annonce du site et les avis publics sont lus chez Google Firebase (adresse IP). Hébergement : GitHub Pages (journaux techniques).
- Fond satellite de la carte générale (mode « Satellite » seulement) : EOX IT Services, Autriche (adresse IP seulement, aucune donnée de compte).
- Météo au sommet et températures (estimation de la glace) : Open-Meteo, Suisse (coordonnées du sommet affiché ou des sites d'escalade, et adresse IP seulement). Page « Où aller en fin de semaine » : coordonnées des sommets situés autour du point de départ choisi (au plus 40) ; la position du visiteur n'est pas envoyée, mais ces sommets peuvent laisser deviner sa région.

**Analyse :** les renseignements communiqués hors Québec se limitent aux données de connexion. Google offre des engagements contractuels de protection (Data Processing Terms de Google Cloud, chiffrement en transit et au repos, certifications ISO 27001/27018 et SOC 2). La sensibilité est faible (pas de renseignements de santé, financiers ou de localisation en continu). **Conclusion : protection jugée adéquate**, conformément aux principes de protection des renseignements personnels généralement reconnus.

## 4. Mesures de protection
- Règles d'accès Firestore vérifiées côté serveur (testées le 22 décembre 2026) ; https partout.
- Confidentialité par défaut : partage avec les amis désactivé ; localisation sur demande seulement.
- Comptes réservés aux 14 ans et plus (ou avec consentement parental).
- Droits : accès et portabilité (« Télécharger mes données »), rectification, suppression complète du compte, retrait du consentement, plainte (« Nous joindre », réponse sous 30 jours).
- Suppression : l'identité est confirmée, puis toutes les données en ligne du membre sont effacées ; s'il en reste, le compte n'est pas supprimé et la personne est avertie.
- Appareil partagé : à la déconnexion, le carnet est retiré du navigateur ; deux comptes ne sont jamais mélangés.
- Politique de sécurité du contenu (CSP) : le navigateur refuse tout code qui ne vient pas du site.

## 5. Approbation
Responsable : ______________________ Date : ____________
