# -*- coding: utf-8 -*-
"""
Counts messages per sender from two WhatsApp export files and plots:
- Base = counts from File 1 (labels INSIDE bars)
- Stack = delta (File 2 - File 1) (labels OUTSIDE bars)
Legend in the top-left.
"""

from collections import Counter
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patheffects as path_effects

# ----------------------------
# Config
# ----------------------------
# Provide two WhatsApp export files (same format as your current .txt export)
files = [
    "WhatsApp Chat with Toasted Cooking0903.txt",   # File 1 (baseline)
    "WhatsApp Chat with Toasted Cooking1001.txt",   # File 2 (comparison)
]

# Keys that appear in the exported chat identifying each person
clowns = [
    "+27 82 766 2842",
    "Christian Booyens",
    "Rohin Dick",
    "Cameron Wrigley",
    "Cameron Goss",
    "Stuart Carmichael",
    "Liam Dodds",
    "+27 82 494 7255",
    "Björn Dierks",
    "+27 76 780 4864",
    "+1 (315) 679-1495",
]

# Display names for plotting (1:1 with `clowns`)
clownsName = [
    "Thomas",
    "Christian Booyens",
    "Rohin Dick",
    "Cameron Wrigley",
    "Cameron Goss",
    "Stuart Carmichael",
    "Liam Dodds",
    "Sebastian",
    "Björn Dierks",
    "Pranav",
    "Stu"
]

plot_title = "Message counts and delta (File2 − File1)"
legend_labels = ("File 1 count", "Delta (File2 − File1)")

# ----------------------------
# Helpers
# ----------------------------
def parse_whatsapp_txt(path: str) -> list[str]:
    """
    Parse WhatsApp .txt export lines and extract sender for each message.
    Keeps your original heuristic: sender is msg[20:].split(':')[0].
    """
    p = Path(path)
    with p.open(encoding="utf8") as f:
        lines = f.read().split("\n")

    senders = []
    for msg in lines:
        if not msg:
            continue
        try:
            sender = msg[20:].split(":")[0]
        except Exception:
            continue
        if sender:
            senders.append(sender.strip())
    return senders


def counts_for_file(path: str) -> Counter:
    return Counter(parse_whatsapp_txt(path))


def safe_get(counter: Counter, key: str) -> int:
    return int(counter.get(key, 0))


def add_labels_inside(rects, values, text_color="white"):
    """Center labels inside bar sections (used for File 1)."""
    for rect, val in zip(rects, values):
        h = rect.get_height()
        if h == 0:
            continue
        x_center = rect.get_x() + rect.get_width() / 2.0
        y_center = h / 2.0
        t = plt.text(
            x_center, y_center, f"{int(val)}",
            ha="center", va="center",
            fontsize=10, fontweight="bold", color=text_color,
        )
        # Outline for readability on dark fills
        t.set_path_effects([
            path_effects.Stroke(linewidth=1.5, foreground="black"),
            path_effects.Normal()
        ])


def add_labels_outside_stacked(rects, values, bases):
    """
    Place labels just OUTSIDE the stacked section (used for Delta).
    Above the bar if positive; below the base if negative.
    """
    for rect, val, base in zip(rects, values, bases):
        h = rect.get_height()  # equals val
        if h == 0:
            continue
        x_center = rect.get_x() + rect.get_width() / 2.0

        if h > 0:
            y_pos = base + h  # top of orange section
            va, offset = "bottom", 3
        else:
            # For negative deltas, stacked section extends downward from the base
            y_pos = base + h   # bottom of orange section
            va, offset = "top", -3

        t = plt.text(
            x_center, y_pos + offset, f"{val:+d}",
            ha="center", va=va,
            fontsize=10, fontweight="bold", color="black",
        )
        # Light outline in case of gridline overlap
        t.set_path_effects([
            path_effects.Stroke(linewidth=1.5, foreground="white"),
            path_effects.Normal()
        ])

# ----------------------------
# Main
# ----------------------------
if len(files) < 2:
    raise SystemExit("Please provide two files in the `files` list (baseline, comparison).")

file1, file2 = files[0], files[1]

cnt1 = counts_for_file(file1)
cnt2 = counts_for_file(file2)

counts1, deltas = [], []
print(f"\nCounts from: {file1}")
for k in clowns:
    c1 = safe_get(cnt1, k)
    counts1.append(c1)
    print(f"{k}: {c1}")

print(f"\nCounts from: {file2}")
for k in clowns:
    c2 = safe_get(cnt2, k)
    print(f"{k}: {c2}")

print("\nDelta (File2 − File1):")
for i, k in enumerate(clowns):
    d = safe_get(cnt2, k) - counts1[i]
    deltas.append(d)
    print(f"{k}: {d:+d}")

# ----------------------------
# Plot
# ----------------------------
plt.figure(figsize=(14, 6), dpi=150)

x = range(len(clownsName))

bars1 = plt.bar(x, counts1, label=legend_labels[0])                 # File 1 (blue)
bars2 = plt.bar(x, deltas, bottom=counts1, label=legend_labels[1])  # Delta (orange)

plt.title(plot_title)
plt.xlabel("Sender")
plt.ylabel("Messages")
plt.xticks(x, clownsName, rotation=30, ha="right")
plt.grid(True, axis="y", linestyle="--", alpha=0.4)
plt.legend(loc="upper left")

# Labels: File 1 inside, Delta outside
add_labels_inside(bars1, counts1, text_color="white")
add_labels_outside_stacked(bars2, deltas, bases=counts1)

plt.tight_layout()
plt.show()

print("\nDone!!!")
