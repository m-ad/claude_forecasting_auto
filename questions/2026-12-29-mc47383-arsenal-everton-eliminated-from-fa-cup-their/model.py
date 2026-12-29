"""P(Arsenal or Everton out), from mid-range 1X2 prices with the margin removed."""


def devig(*decimal_odds: float) -> list[float]:
    """Return proportionally normalised implied probabilities."""
    raw = [1 / o for o in decimal_odds]
    return [r / sum(raw) for r in raw]


# Order: host, draw, Premier League visitor.
wolves = devig(2.75, 3.25, 2.30)
bradford = devig(14.0, 7.5, 1 + 2 / 13)
print("Wolves/draw/Everton", [round(p, 3) for p in wolves])
print("Bradford/draw/Arsenal", [round(p, 3) for p in bradford])
# Share of 90-minute draws the host goes on to win (extra time + penalties): judgement.
for w_share, b_share in ((0.44, 0.30), (0.48, 0.35), (0.52, 0.40)):
    w = wolves[0] + w_share * wolves[1]
    b = bradford[0] + b_share * bradford[1]
    print(f"Everton out {w:.3f}  Arsenal out {b:.3f}  YES {1 - (1 - w) * (1 - b):.3f}")
