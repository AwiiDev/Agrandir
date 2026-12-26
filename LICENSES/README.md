# Licences des projets utilisés

| Projet | Rôle | Licence | Fichier |
|---|---|---|---|
| [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) — © 2021 Xintao Wang | modèle d'agrandissement (realesr-general-x4v3 et realesr-general-wdn-x4v3), architecture SRVGGNetCompact | BSD 3-Clause | `Real-ESRGAN-BSD-3.txt` |
| [ONNX Runtime](https://github.com/microsoft/onnxruntime) — © Microsoft | exécution du modèle sur le processeur | MIT | `onnxruntime-MIT.txt` |
| [Pillow](https://github.com/python-pillow/Pillow) | lecture et écriture des images | MIT-CMU | `pillow-MIT-CMU.txt` |
| [NumPy](https://github.com/numpy/numpy) | calcul sur les images | BSD 3-Clause | `numpy-BSD-3.txt` |
| [Gradio](https://github.com/gradio-app/gradio) | interface web | Apache 2.0 | `Apache-2.0.txt` |

## Modèles modifiés

Les fichiers du dossier `models/` ne sont pas les fichiers d'origine. Ils ont été créés à partir des poids
officiels de Real-ESRGAN (version v0.2.5.0) :

1. les poids `realesr-general-x4v3` et `realesr-general-wdn-x4v3` sont mélangés, comme le fait l'option
   `--denoise_strength` de Real-ESRGAN. Le niveau « Léger » vaut 0, « Moyen » vaut 0,5 et « Fort » vaut 1 ;
2. chaque mélange est converti au format ONNX.

Le script de conversion est `tools/convert_models.py`. Ces modèles restent sous la licence BSD 3-Clause de
Real-ESRGAN, et l'avis de copyright ci-dessus doit les accompagner.

L'interface, le thème et les textes AwiiDev sont ajoutés par-dessus ces projets.
Leurs licences d'origine restent valables pour leurs parties respectives.
