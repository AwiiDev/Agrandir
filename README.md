---
title: Agrandir vos photos — AwiiDev
emoji: 🔍
colorFrom: yellow
colorTo: gray
sdk: gradio
sdk_version: 6.34.0
app_file: app.py
pinned: false
license: other
short_description: Agrandissez vos photos ×2 ou ×4, sans flou. Gratuit.
---

# Agrandir vos photos — AwiiDev

Cet outil agrandit une photo trop petite ×2 ou ×4. Les contours restent nets, et le bruit et les artefacts
JPEG sont retirés. Il sert pour les photos produits, les logos et les vieilles images.

![Agrandissement ×4 d'un petit portrait compressé](screenshots/cover.webp)

## Ce que fait l'outil

- **×2 ou ×4**, jusqu'à 8000 px de côté.
- **Trois niveaux de nettoyage.** « Léger » garde le grain de la photo, « Moyen » convient à la plupart des images et « Fort » est fait pour les photos très bruitées.
- **Comparaison avant / après.** Une barre à faire glisser compare l'agrandissement classique et le résultat, sur la photo entière ou sur un détail à 100 %.
- **Transparence gardée.** Un PNG transparent (un logo, un produit détouré) reste transparent.
- **Fichiers PNG et JPG** prêts à télécharger.
- **Hors ligne.** Tout tourne sur votre PC et aucune photo n'est envoyée.

## Captures

![L'outil après un agrandissement ×4](screenshots/01-agrandir.webp)

| Détail à 100 % | Version mobile |
|---|---|
| ![Détail à 100 %](screenshots/02-detail.webp) | ![Mobile](screenshots/04-mobile.webp) |

## Outil 100 % gratuit — non revendable

Vous pouvez l'utiliser librement, pour vos photos personnelles ou professionnelles.
Il est interdit de le revendre, ou de le proposer payant sous un autre nom.

## Lancer sur votre PC

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows  (Linux/Mac : source .venv/bin/activate)
pip install -r requirements.txt
python app.py
```

Ouvrez ensuite http://127.0.0.1:7860. Les modèles (environ 5 Mo chacun) sont déjà dans le dossier `models/`,
il n'y a rien d'autre à télécharger.

Sur un processeur ordinaire, une photo de 360 × 422 px agrandie ×4 prend 10 à 20 secondes.

| Variable | Rôle | Valeur par défaut |
|---|---|---|
| `AWIIDEV_MAX_MPX` | Taille maximale calculée par le modèle, en mégapixels. Au-delà, l'outil travaille sur une copie réduite, puis met l'image à la taille demandée. Augmentez cette valeur sur un PC puissant. | `0.6` |
| `AWIIDEV_THREADS` | Nombre de cœurs du processeur utilisés | tous |

## Licences

L'outil est construit sur [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) (BSD 3-Clause, © 2021 Xintao Wang),
avec les modèles `realesr-general-x4v3` et `realesr-general-wdn-x4v3`. Ces modèles ont été mélangés en trois niveaux,
puis convertis au format ONNX ; le script de conversion est `tools/convert_models.py`.
Le détail est dans le dossier [LICENSES](LICENSES/README.md). La couche AwiiDev (interface, thème, textes) suit
[LICENSE.md](LICENSE.md) : l'usage est gratuit et la revente est interdite.

Photo de démonstration : portrait officiel de Grace Hopper, US Navy, domaine public. Elle a été réduite et compressée pour la démonstration.

## Contact

[awiidev.site](https://awiidev.site) · [Facebook](https://facebook.com/awiidev) · [GitHub](https://github.com/AwiiDev) · WhatsApp +213 660 90 51 35
