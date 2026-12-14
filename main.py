# SPDX-License-Identifier: MIT
from pathlib import Path

ENTRY_TEXT = "LOCK THE LOOK: original Nara.\n1 REF sheet front/side/3-4, 3 expressions, outfit, palette hex, face/hand detail. Paste verbatim: 'Nara, chin-length teal bob, round amber eyes, cream hoodie, red satchel left hip, 3.5-head, cel shading'.\n2 SHOT=[identity]+[action/expression]+[camera lens/angle/move]+[lighting]+[background/prop]+[style]. Negative: changed hair/eyes/outfit, extra fingers, morphing, text.\n3 LOCK: same seed, ref/IP-Adapter/LoRA .7-.85 each shot; wardrobe/props/palette fixed; log seed/ref/prop-side; end-frame N=start ref N+1; cut on action, match eyeline.\n4 SOUND: one voice (age/pitch/accent/pace, fixed TTS+seed); dialogue first ~2.5w/s, pauses marked, lip-sync to audio plosives; ambience -28dB, music -18dB ducked, SFX on visible action.\n5 FINISH: deflicker, inpaint hands/eyes, upscale 2x, 24fps interpolation if choppy; H.264 CRF18, AAC192k, -14 LUFS.\n6 CHECK cuts: hair/eyes/outfit/voice/lips/props stable? Drift: raise ref weight, lower motion/CFG, 3-5s shots, regen from ref."

def main() -> None:
    # Entry must fit the 1000-character limit.
    assert 1 <= len(ENTRY_TEXT) <= 1000, len(ENTRY_TEXT)
    assert ENTRY_TEXT.strip()
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        alt = Path("output/entry.txt")
        alt.parent.mkdir(parents=True, exist_ok=True)
        alt.write_text(ENTRY_TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
