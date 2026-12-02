# Cutest Kitten Picture Showdown — entry

make.fun competition: `u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115`
($2, winner takes all; deadline 2026-12-03 22:00 CST).

## The picture

`kitten.png` — an AI-generated photograph of a tiny cream-white kitten
wearing a small pink bow, round face, huge dark glossy eyes, head tilted,
both front paws together showing pink paw pads, warm soft light, clean
pale blush background, close-up portrait.

Chosen from 4 AI-generated candidates made in the build session (kept
outside this repo at `../kitten-candidates/`), by pairwise judging against
the published judge brief (warmth first, then craft, then a fresh idea,
then instant readability). The winner won on the biggest, glossiest eyes,
both pink paws forward, a pronounced head tilt, and the cleanest, most
centered composition.

## How it runs

`main.py` copies the shipped `kitten.png` to `/output/entry.png`.
No network access, no secrets, no image generation at run time.

## Gate check (local)

- `kitten.png`: 1024 x 1024 px PNG, 891,417 bytes (gate: <= 1024 x 1024, <= 1 MiB).

## License

MIT — see `LICENSE`.
