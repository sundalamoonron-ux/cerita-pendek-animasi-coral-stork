#!/usr/bin/env python3
"""Entry: Cerita Pendek Terbaik untuk Animasi AI.

Writes one short story (max 1000 characters, Bahasa Indonesia) to
/output/entry.txt. The story: a man's shadow goes on strike and drags
him to the sea — an original, emotional, shot-by-shot visual premise.
"""

import os

STORY = """Bayangan yang Mogok

Sejak Selasa, bayangan Dimas mogok. Ia tak mau lagi menempel di tumit tuannya. Pagi itu, di trotoar pasar, bayangan itu duduk bersila, menolak bergerak, sementara Dimas melangkah dan tersandung oleh kakinya sendiri yang kehilangan bayangan.

Dimas membujuk dengan kopi, mengancam dengan lampu senter, bahkan memohon. Bayangan itu hanya menunjuk ke barat, ke arah laut.

Maka Dimas berjalan kaki ke pantai, seharian, dengan bayangan yang merangkak malas di belakangnya seperti anak kecil yang dipaksa pulang. Di tepi ombak, bayangan itu akhirnya berdiri, merentang panjang di atas pasir basah, lalu menari — melompat, berputar, mengejar buih.

Dimas tertawa. Tawa pertama sejak pemakaman ibunya. Ia melepas sepatu, berlari menyusul, dan sore itu, untuk pertama kalinya, ia tidak berjalan di depan bayangannya. Ia berjalan di sampingnya."""


def main() -> None:
    text = STORY.strip()
    assert 1 <= len(text) <= 1000, f"story length {len(text)} out of gate"
    assert text.strip(), "story is only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
