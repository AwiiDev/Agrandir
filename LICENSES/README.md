# Licences of the projects used

| Project | Role | Licence | File |
|---|---|---|---|
| [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) — © 2021 Xintao Wang | upscaling models (realesr-general-x4v3 and realesr-general-wdn-x4v3), SRVGGNetCompact architecture | BSD 3-Clause | `Real-ESRGAN-BSD-3.txt` |
| [ONNX Runtime](https://github.com/microsoft/onnxruntime) — © Microsoft | running the model on the processor | MIT | `onnxruntime-MIT.txt` |
| [Pillow](https://github.com/python-pillow/Pillow) | reading and writing images | MIT-CMU | `pillow-MIT-CMU.txt` |
| [NumPy](https://github.com/numpy/numpy) | image computation | BSD 3-Clause | `numpy-BSD-3.txt` |
| [Gradio](https://github.com/gradio-app/gradio) | web interface | Apache 2.0 | `Apache-2.0.txt` |

## Modified models

The files in the `models/` folder are not the original files. They were created from the official
Real-ESRGAN weights (release v0.2.5.0):

1. the `realesr-general-x4v3` and `realesr-general-wdn-x4v3` weights are blended, as Real-ESRGAN's
   `--denoise_strength` option does. The Light level is 0, Medium is 0.5 and Strong is 1;
2. each blend is converted to ONNX.

The conversion script is `tools/convert_models.py`. These models remain under Real-ESRGAN's BSD 3-Clause
licence, and the copyright notice above must accompany them.

The AwiiDev interface, theme and texts are added on top of these projects.
Their original licences still apply to their respective parts.
