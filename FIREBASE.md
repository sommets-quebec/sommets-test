# Activer les comptes (Firebase)

1. **Créer le projet** : https://console.firebase.google.com › « Ajouter un projet » (Google Analytics : pas nécessaire).
2. **Connexion** : *Build › Authentication › Commencer* › onglet « Mode de connexion » : activer **Adresse e-mail/Mot de passe** et **Google**.
   Puis *Authentication › Paramètres › Domaines autorisés* › ajouter `sommets-quebec.github.io`.
3. **Base de données** : *Build › Firestore Database › Créer une base de données* › mode **production** › région `northamerica-northeast1 (Montréal)`.
   Onglet **Règles** : coller tout le contenu de `firestore.rules`, puis **Publier**.
4. **Configuration Web** : *Paramètres du projet (⚙) › Vos applications › </>* (application Web) › copier l'objet `firebaseConfig`
   et le coller dans `firebase-config.js` à la place de `null`.
5. **Compte administrateur** : sur le site, créer votre compte, ouvrir « Mon compte » et copier l'**Identifiant** affiché.
   Dans Firestore › *Commencer une collection* : nom `admins`, ID du document = cet identifiant, un champ `role` = `admin`.
   Rechargez le site : le bouton « Ouvrir l'espace administrateur » apparaît dans « Mon compte ».
6. **Index** : la première fois que vous ouvrez l'onglet Signalements ou Utilisateurs, Firebase peut demander un index : il n'en faut pas pour ces requêtes simples.
