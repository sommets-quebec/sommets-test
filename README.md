> **Version de test** de https://sommets-quebec.github.io — les changements y sont essayés avant d'être publiés sur le vrai site. Non indexée par les moteurs de recherche.

# Sommets de l'Est en 3D

Carte 3D des montagnes de l'est de l'Amérique du Nord : sentiers, boucles, voies d'escalade (roche et glace), pistes d'hiver, défis et carnet personnel. Site statique (un seul `index.html` + le dossier `data/`), sans serveur.

Voir la page « Mentions légales » du site pour les conditions d'utilisation, la confidentialité et les licences.

## Données et licences
- Sentiers, repères, pistes d'hiver, sommets : © contributeurs OpenStreetMap, ODbL 1.0, via Overture Maps.
- Voies d'escalade : OpenBeta, CC BY-SA 4.0.
- three.js r128 (`vendor/three/`) : © les auteurs de three.js, licence MIT (voir `vendor/three/LICENSE`), hébergé sur le site pour ne dépendre d'aucun serveur externe.
- Limites des régions (`data/regions.json`) : régions administratives du Québec d'OpenStreetMap (© contributeurs OpenStreetMap, ODbL), provinces et États de Natural Earth (domaine public), simplifiées.
- Relief : AWS Terrain Tiles (SRTM, USGS 3DEP, CDEM, ETOPO1).
- Images satellite : contient des données Copernicus Sentinel-2 modifiées (ESA).
- Fond satellite de la carte générale : Sentinel-2 cloudless – https://s2maps.eu par EOX IT Services GmbH (contient des données Copernicus Sentinel modifiées 2016), CC BY 4.0, chargé directement par le navigateur.
- Météo au sommet et températures pour l'estimation de la glace : Open-Meteo.com (CC BY 4.0, usage non commercial), appelé directement par le navigateur. La page « Où aller en fin de semaine » envoie les coordonnées des sommets proposés, jamais la position du visiteur.
- Avalanches (Chic-Chocs) : lien vers le bulletin officiel d'Avalanche Québec, sans copier ses données ni afficher de cote de danger.
- Gestionnaires de sentiers et chiens admis au Québec : Tourisme Québec, « Nature, sports et plein air » (SIT Québec, Données Québec), CC BY 4.0, associé aux sommets par le site.
- SDK Firebase 10.14.1 (`vendor/firebase/`) : © Google, licence Apache 2.0 (voir `vendor/firebase/LICENSE`), hébergé sur le site.
- `vendor/mp4-muxer.js` : mp4-muxer (licence MIT, voir `vendor/mp4-muxer.LICENSE`), pour créer les vidéos MP4.
- three.js : licence MIT.

## Licences des fichiers de données redistribués
- `data/trails.json`, `data/m/*_r.json`, `data/x/*.json`, `data/meta.json` : dérivés d'OpenStreetMap, **ODbL 1.0** (© contributeurs OpenStreetMap).
- `data/climb.json` et les voies dans `data/m/*_r.json` : dérivés d'OpenBeta, **CC BY-SA 4.0**.
- `data/tiles/`, `data/m/*.json` (relief) : AWS Terrain Tiles (sources publiques). `data/sat/` : contient des données Copernicus Sentinel-2 modifiées.
- `fonts/` : polices Barlow et Barlow Condensed (fichiers @fontsource), SIL Open Font License 1.1 (voir `fonts/Barlow-OFL.txt`).
