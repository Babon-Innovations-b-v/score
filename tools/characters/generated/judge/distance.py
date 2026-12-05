"""DreamSim distances between picture pairs, in DreamSim's own throwaway environment (never the repo's: torch is kept
out of it). The judge runs it as

    uv run --no-project -p 3.11 --index <torch cu128> --index-strategy unsafe-best-match --with torch==2.11.0
        --with torchvision==0.26.0 --with dreamsim==0.2.1 python -I distance.py <pairs.json> <out.json> <cache>

<pairs.json> is a list of [picture a, picture b]; <out.json> the list of their distances (0 alike, larger apart).
The backbone is DINOv2 ViT-B/14 (`dinov2_vitb14`): DreamSim's code and its LoRA heads are MIT, DINOv2's code and
weights Apache-2.0; its default `ensemble` also loads OpenAI CLIP and LAION OpenCLIP weights, not used. The weights
go to <cache> (DINOv2 from torch hub, DreamSim's head from its GitHub release), held under CACHE_CAP_BYTES: a cache
over it is emptied before the load, and the downloaded zip is deleted once unpacked. On the processor unless
JUDGE_DEVICE names a card (the card is shared with the render queue). Prints one line: the pairs and seconds."""
import json
import os
import pathlib
import shutil
import sys
import time

CACHE_CAP_BYTES = 2 * 1024 ** 3
BACKBONE = "dinov2_vitb14"
BATCH = 16


def cache_held(cache):
    """The cache folder made, emptied first when it holds more than CACHE_CAP_BYTES."""
    cache = pathlib.Path(cache)
    if cache.exists() and sum(item.stat().st_size for item in cache.rglob("*") if item.is_file()) > CACHE_CAP_BYTES:
        shutil.rmtree(cache)
    cache.mkdir(parents=True, exist_ok=True)
    return cache


def model_loaded(cache, device):
    """DreamSim on BACKBONE and its preprocessing, its downloaded zip deleted once unpacked."""
    from dreamsim import dreamsim
    model, preprocess = dreamsim(pretrained=True, device=device, cache_dir=str(cache), dreamsim_type=BACKBONE)
    (cache / "pretrained.zip").unlink(missing_ok=True)
    return model.eval(), preprocess


def distances(model, preprocess, pairs, device):
    """Each pair's DreamSim distance, BATCH pairs at a time."""
    import torch
    from PIL import Image
    found = []
    with torch.no_grad():
        for start in range(0, len(pairs), BATCH):
            chunk = pairs[start:start + BATCH]
            first = torch.cat([preprocess(Image.open(a).convert("RGB")) for a, _ in chunk]).to(device)
            second = torch.cat([preprocess(Image.open(b).convert("RGB")) for _, b in chunk]).to(device)
            found += [float(value) for value in model(first, second).cpu()]
    return found


def main():
    pairs_path, out_path, cache = sys.argv[1:4]
    device = os.environ.get("JUDGE_DEVICE", "cpu")
    started = time.time()
    pairs = json.loads(pathlib.Path(pairs_path).read_text())
    model, preprocess = model_loaded(cache_held(cache), device)
    pathlib.Path(out_path).write_text(json.dumps(distances(model, preprocess, pairs, device)))
    print(f"dreamsim {BACKBONE}: {len(pairs)} pairs in {time.time() - started:.0f} s on {device}", flush=True)


if __name__ == "__main__":
    main()
