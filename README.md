> **Version de test** de https://sommets-quebec.github.io — les changements y sont essayés avant d'être publiés sur le vrai site. Non indexée par les moteurs de recherche.

# Sommets de l'Est en 3D

Carte 3D des montagnes de l'est de l'Amérique du Nord : sentiers, boucles, voies d'escalade (roche et glace), pistes d'hiver, défis et carnet personnel. Site statique (un seul `index.html` + le dossier `data/`), sans serveur.

Voir la page « Mentions légales » du site pour les conditions d'utilisation, la confidentialité et les licences.

## Données et licences
- Sentiers, repères, pistes d'hiver, sommets : © contributeurs OpenStreetMap, ODbL 1.0, via Overture Maps.
- Voies d'escalade : OpenBeta, CC0 (domaine public) ; ni photos ni descriptions. `data/climb-s.json` est l'index léger des sites pour la recherche : il se refait en même temps que `data/climb.json`.
- three.js r128 (`vendor/three/`) : © les auteurs de three.js, licence MIT (voir `vendor/three/LICENSE`), hébergé sur le site pour ne dépendre d'aucun serveur externe.
- Limites des régions (`data/regions.json`) : régions administratives du Québec d'OpenStreetMap (© contributeurs OpenStreetMap, ODbL), provinces et États de Natural Earth (domaine public), simplifiées.
- Relief : AWS Terrain Tiles (Mapzen). 3DEP, SRTM et GMTED2010 : U.S. Geological Survey. Canada : contient de l'information visée par la Licence du gouvernement ouvert – Canada. ETOPO1 : NOAA. ArcticDEM : images de DigitalGlobe, Inc., financé par la National Science Foundation (1043681, 1559691, 1542736).
- Fiches des 178 montagnes ajoutées les 24 et 26 décembre 2026 : faits tirés des pages officielles des gestionnaires et de quelques autres pages, toutes nommées dans `docs/sources-montagnes.md`.
- Images satellite : contient des données Copernicus Sentinel-2 modifiées (ESA).
- Fond satellite de la carte générale : Sentinel-2 cloudless – https://s2maps.eu par EOX IT Services GmbH (contient des données Copernicus Sentinel modifiées 2016), CC BY 4.0, chargé directement par le navigateur.
- Météo au sommet et températures pour l'estimation de la glace : Open-Meteo.com (CC BY 4.0, usage non commercial), appelé directement par le navigateur. La page « Où aller en fin de semaine » envoie les coordonnées des sommets proposés, jamais la position du visiteur.
- Avalanches (Chic-Chocs) : lien vers le bulletin officiel d'Avalanche Québec, sans copier ses données ni afficher de cote de danger.
- Gestionnaires de sentiers et chiens admis au Québec : Tourisme Québec, « Nature, sports et plein air » (SIT Québec, Données Québec), CC BY 4.0, associé aux sommets par le site.
- SDK Firebase 10.14.1 (`vendor/firebase/`) : © Google, licence Apache 2.0 (voir `vendor/firebase/LICENSE`), hébergé sur le site.
- `vendor/mp4-muxer.js` : mp4-muxer (licence MIT, voir `vendor/mp4-muxer.LICENSE`), pour créer les vidéos MP4.
- Sentiers et difficultés de la Sépaq : « Sentiers estivaux » et « Sentiers hivernaux », Données Québec, CC BY 4.0, simplifiés par le site.

## Licences des fichiers de données redistribués
- `data/trails.json`, `data/traces.json`, `data/dormir.json` (campings), `data/m/*_r.json`, `data/x/*.json`, `data/meta.json` : dérivés d'OpenStreetMap, **ODbL 1.0** (© contributeurs OpenStreetMap).
- `data/climb.json` et les voies dans `data/m/*_r.json` : dérivés d'OpenBeta, **CC0 1.0**. Une vingtaine de cotations et 45 classiques de glace du nord-est des États-Unis (nom, cotation, longueur : faits isolés) viennent de Gripped, Elevation Outdoors, Outdoor Research, goEast (EMS), Adirondack Explorer, Adventure Spirit Guides, NEice et Acadia Mountain Guides ; l'adresse de la page accompagne chaque voie.
- `data/tiles/`, `data/m/*.json` (relief) : AWS Terrain Tiles (sources publiques). `data/sat/` : contient des données Copernicus Sentinel-2 modifiées.
- `fonts/` : polices Barlow et Barlow Condensed (fichiers @fontsource), SIL Open Font License 1.1 (voir `fonts/Barlow-OFL.txt`).
