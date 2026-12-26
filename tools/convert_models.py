"""Real-ESRGAN realesr-general-x4v3 (BSD-3, xinntao) -> ONNX, trois niveaux de nettoyage.

Architecture SRVGGNetCompact reprise de realesrgan/archs/srvgg_arch.py (BSD-3-Clause).
Niveaux : mélange des poids « general » (nettoyage fort) et « general-wdn » (nettoyage léger),
comme l'option --denoise_strength de Real-ESRGAN (dni).
"""
import sys
from pathlib import Path
import numpy as np
import torch
from torch import nn
from torch.nn import functional as F

SRC = Path(sys.argv[1])          # dossier des .pth officiels
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)


class SRVGGNetCompact(nn.Module):
    def __init__(self, num_in_ch=3, num_out_ch=3, num_feat=64, num_conv=32, upscale=4):
        super().__init__()
        self.upscale = upscale
        self.body = nn.ModuleList()
        self.body.append(nn.Conv2d(num_in_ch, num_feat, 3, 1, 1))
        self.body.append(nn.PReLU(num_parameters=num_feat))
        for _ in range(num_conv):
            self.body.append(nn.Conv2d(num_feat, num_feat, 3, 1, 1))
            self.body.append(nn.PReLU(num_parameters=num_feat))
        self.body.append(nn.Conv2d(num_feat, num_out_ch * upscale * upscale, 3, 1, 1))
        self.upsampler = nn.PixelShuffle(upscale)

    def forward(self, x):
        out = x
        for layer in self.body:
            out = layer(out)
        out = self.upsampler(out)
        return out + F.interpolate(x, scale_factor=self.upscale, mode="nearest")


def load(name):
    sd = torch.load(SRC / name, map_location="cpu", weights_only=True)
    return sd.get("params_ema", sd.get("params", sd))


strong = load("realesr-general-x4v3.pth")
weak = load("realesr-general-wdn-x4v3.pth")
levels = {"leger": 0.0, "moyen": 0.5, "fort": 1.0}
x = torch.rand(1, 3, 64, 80)
for name, s in levels.items():
    sd = {k: s * strong[k] + (1 - s) * weak[k] for k in strong}
    net = SRVGGNetCompact()
    net.load_state_dict(sd, strict=True)
    net.eval()
    path = OUT / f"realesr-general-x4v3-{name}.onnx"
    with torch.no_grad():
        ref = net(x).numpy()
        torch.onnx.export(net, (x,), str(path), input_names=["image"], output_names=["upscaled"],
                          dynamic_axes={"image": {2: "h", 3: "w"}, "upscaled": {2: "H", 3: "W"}},
                          opset_version=17, dynamo=False)
    np.save(OUT / f"check-{name}-in.npy", x.numpy())
    np.save(OUT / f"check-{name}-out.npy", ref)
    print(name, path.stat().st_size)
