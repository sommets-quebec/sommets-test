# Montagnes en cours d'ajout (en pause, rien dans le site)
Retenues : rougemont, bellevue, gleason, stjoseph, loupgarou, corbeau, morissette. Arthabaska écarté : sentiers nommés = vélo à sens unique, marche non confirmée.

Ordre : `fetch.py <id>` (Overture, une montagne à la fois, sinon manque de mémoire), `build.py <id>` (affiche sentiers, sommets, accès), `sat.py <id>`. Les chemins `/tmp/w/bld` et `/home/user/sommets-test` sont écrits en dur. Calibré sur Saint-Grégoire : mêmes chiffres à quelques mètres près.

Reste à faire :
- photo de bellevue : `DZ=-1`, relâcher le filtre de pixels clairs (toits de la ville) ;
- éclaircir les photos (gamma d'environ 0,72) ;
- accès le plus court : partir seulement d'un vrai stationnement ;
- écrire data/m, data/x, data/sat, trails.json, meta.json, vu.json, puis M, SUM, TOPS, ACCES, NOSUM, PARKS, MONTER et en.json ;
- pages statiques montagnes/ et en/mountains/, et le nombre 154 ;
- tests, puis site test.

Faits vérifiés : Rougemont, le sentier public de la cidrerie Michel Jodoin s'arrête vers 230 m, pas au sommet. Loup-Garou 498 m, accès payant, chiens en laisse sur les sentiers de marche. Saint-Joseph 555 m, accès payant. Morissette, 13 km de sentiers, tour d'observation fermée. Grand-Corbeau, aucun sentier au sommet (environ 210 m). Gleason, 395 m selon OSM mais 340 m selon le relief : à trancher.
