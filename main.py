"""Kitchen perfumery: inspired-by Black Opium, bitter coffee ahead of vanilla."""
from pathlib import Path

line = """Midnight Kitchen (inspired-by, ~30 ml): perfumer's alcohol 24 g; black coffee absolute 1.2 g, vanilla absolute 1.0 g, jasmine absolute 0.5 g, orange blossom absolute 0.4 g, pear accord 0.6 g, pink pepper CO2 0.15 g, patchouli oil 0.5 g, cedarwood oil 0.65 g. Warm the absolutes in a water bath, dissolve in alcohol, add oils and pear last, shake. Macerate dark 3 weeks, shaking daily week one; rest 1 week, chill 24 h, filter. The bitter coffee stays ahead of the vanilla, so it reads dark gourmand, not cafe. Patch-test diluted on inner elbow 24 h; avoid broken skin, eyes, pregnancy; flammable."""
out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line + "\n", encoding="utf-8")
