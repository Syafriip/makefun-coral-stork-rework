#!/usr/bin/env python3
"""make.fun entry: Cerita Pendek Terbaik untuk Animasi AI (rework)

Rework of the earlier lighthouse story under the standing rework rule:
the first version summarised months of backstory and spoke its moral
aloud. This version keeps one scene only — the storm night — in
concrete nouns and drawable beats, and ends on the moment itself.

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: no network, no clock, no randomness.
"""
import os

# The scored artifact: one single-scene short story, written to be
# animated shot by shot — stairs, wet match, iron lever, one horn,
# a palm on cold glass, and the fourth turn of the lamp.
LINE = """Badai menampar kaca mercusuar pukul sembilan malam ketika Sinta, 9 tahun, memanjat 63 anak tangga dengan kaleng minyak tanah di tangan kiri dan tangan kanan meraba dinding yang basah. Di puncak, ia menyalakan sumbu lampu dengan korek basah — gagal dua kali, menyala di ketiga — lalu memutar tuas besi itu tiga kali ke kiri, pelan, seperti yang diajarkan kakeknya dari ranjang sakitnya: tiga putaran untuk kapal yang tersesat. Di bawah, ombak menghantam dermaga kampung; di tengah hitamnya, sebuah perahu kecil menjawab dengan satu bunyi klakson pendek. Sinta menempelkan telapak tangannya ke kaca yang dingin dan berbisik, "Satu putaran lagi." Tuas berputar keempat kalinya — dan dari perahu yang merapat itu terdengar suara yang sudah setahun tidak ia dengar memanggil namanya: "Sinta!" Ia tidak turun. Ia tetap memutar lampu, menangis, sampai perahu ayahnya menyentuh dermaga."""
LIMIT = 1000


def main() -> None:
    text = LINE.strip()
    assert 0 < len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"entry.txt: {len(text)} chars")


if __name__ == "__main__":
    main()
