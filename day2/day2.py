from collections import Counter

TRACK = "roygbv"
MOD = len(TRACK)  # 6

with open("input.txt", "r", encoding="utf-8") as file:
    program = [ch for ch in file.read().strip() if ch in TRACK]

counts = Counter(program)
pos = 0
total_dist = 0

while sum(counts.values()) > 0:
    best_color = None
    best_dist = -1

    for color in TRACK:
        if counts[color] == 0:
            continue

        target = TRACK.index(color)
        dist = (target - pos % MOD) % MOD or MOD

        if dist > best_dist:
            best_dist = dist
            best_color = color

    counts[best_color] -= 1
    total_dist += best_dist
    pos += best_dist

print("Total distance (Part 2):", total_dist)