"""Full-frame-rate technical QC of the Revision 2 previews. Numbers only: none of this judges art quality.
usage: python3 -I qc.py"""
import os, sys, json, glob, subprocess
import numpy as np

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "06_Animation", "stage4b_r2")
SECONDS = {"BG2": None, "CHILDHOOD": 16.0, "BG3": None, "HOUSE": 41.1}

def frames(path, w, h):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={w}:{h}", "-pix_fmt", "gray", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    while len(b := p.stdout.read(w * h)) == w * h:
        yield np.frombuffer(b, np.uint8).astype(np.int16)
    assert p.wait() == 0, f"ffmpeg failed to decode {path}"

def check(path):
    s = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-count_frames", "-show_streams", "-of", "json", path]))["streams"]
    v = [x for x in s if x["codec_type"] == "video"][0]
    tall = "9x16" in path
    fr = list(frames(path, *((135, 240) if tall else (240, 135))))
    num, den = map(int, v["r_frame_rate"].split("/")); fps = num / den
    black = [i for i, f in enumerate(fr) if f.mean() < 6]
    d = [float(np.abs(a - b).mean()) for a, b in zip(fr, fr[1:])]
    # flicker: one frame unlike both neighbours while the neighbours match each other
    flick = [i for i in range(1, len(fr) - 1) if d[i - 1] > 12 and d[i] > 12 and np.abs(fr[i - 1] - fr[i + 1]).mean() < 4]
    jumps = [round(i / fps + 1 / fps, 2) for i, x in enumerate(d) if x > 18]
    return dict(size=f"{v['width']}x{v['height']}", fps=fps, frames=len(fr), seconds=round(len(fr) / fps, 3), audio_streams=sum(x["codec_type"] == "audio" for x in s),
                black_frames_s=[round(i / fps, 2) for i in black], single_frame_flicker_s=[round(i / fps, 2) for i in flick], large_changes_s=jumps)

if __name__ == "__main__":
    out = {os.path.basename(p): check(p) for p in sorted(glob.glob(os.path.join(D, "*_v03.mp4")))}
    assert len(out) == 8, f"expected 8 previews, found {len(out)}"
    for n, r in out.items():
        assert r["size"] == ("608x1080" if "9x16" in n else "1920x1080"), (n, r["size"])
        assert r["fps"] == 24, (n, r["fps"])
    for n in [n for n in out if "16x9" in n]:
        assert out[n]["frames"] == out[n.replace("16x9", "9x16")]["frames"], ("ratio frame counts differ", n)
    json.dump(out, open(os.path.join(D, "QC_fullrate_v03.json"), "w"), indent=1)
    for n, r in out.items(): print(n, r)
