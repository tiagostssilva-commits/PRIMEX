"""Inspect the 64 integers after three powers of ten using exact trial division."""

import argparse
from math import isqrt

EXPONENTS = (8, 12, 16)
WIDTH = 64
CUTOFF = 97


def least_factor(n):
    """Return the least prime factor of an integer n >= 2."""
    for p in (2, 3):
        if n % p == 0:
            return p
    limit = isqrt(n)
    d = 5
    while d <= limit:
        for candidate in (d, d + 2):
            if n % candidate == 0:
                return candidate
        d += 6
    return n


def windows():
    for exponent in EXPONENTS:
        base = 10**exponent
        factors = [least_factor(base + k) for k in range(1, WIDTH + 1)]
        yield exponent, factors


def draw(rows, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch

    paper, ink, muted = "#102733", "#F6F3E7", "#B4C7CC"
    ordinary, hidden, prime = "#294451", "#F2BE78", "#82E5D1"
    fig = plt.figure(figsize=(12, 6.3), facecolor=paper)
    fig.text(.05, .90, "Where does +39 go?", color=ink, size=32, family="DejaVu Serif")
    fig.text(.052, .84, "O que acontece com +39?", color=muted, size=16)
    for i, (exponent, factors) in enumerate(rows):
        left = .05 + .315 * i
        ax = fig.add_axes([left, .18, .27, .58])
        ax.set(xlim=(0, 8), ylim=(8, 0), aspect="equal")
        ax.axis("off")
        ax.set_title(f"$10^{{{exponent}}}+k$", color=ink, fontsize=23, pad=10)
        for k, factor in enumerate(factors, 1):
            y, x = divmod(k - 1, 8)
            color = prime if factor == 10**exponent + k else hidden if factor > CUTOFF else ordinary
            tile = FancyBboxPatch((x+.055, y+.055), .89, .89,
                                  boxstyle="round,pad=0,rounding_size=0.13",
                                  facecolor=color, linewidth=2 if k == 39 else 0,
                                  edgecolor=ink)
            ax.add_patch(tile)
            ax.text(x+.5, y+.5, str(k), ha="center", va="center",
                    color=paper if color != ordinary else muted,
                    fontsize=10, weight="bold" if color != ordinary else "normal")
    for x, color, title, translation in [
        (.05, ordinary, "Factor ≤ 97", "Fator ≤ 97"),
        (.365, hidden, "Composite, least factor > 97", "Composto, menor fator > 97"),
        (.68, prime, "Prime", "Primo"),
    ]:
        fig.text(x, .116, "■", size=20, color=color)
        fig.text(x+.027, .122, title, size=12, color=ink)
        fig.text(x+.027, .080, translation, size=11, color=muted)
    fig.savefig(path, dpi=160, facecolor=paper)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figure", metavar="PNG", help="render the three maps (requires Matplotlib)")
    args = parser.parse_args()
    rows = list(windows())
    print("exponent,offset,integer,least_prime_factor,is_prime")
    for exponent, factors in rows:
        for k, factor in enumerate(factors, 1):
            n = 10**exponent + k
            print(f"{exponent},{k},{n},{factor},{int(factor == n)}")
    if args.figure:
        draw(rows, args.figure)


if __name__ == "__main__":
    main()
