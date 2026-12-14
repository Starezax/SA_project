"""Axelrod (1986) Norms and Metanorms games, many independent runs simulated at once with numpy.

State of one run: 20 agents, each with boldness b and vengefulness v stored as 3-bit integers 0..7 (value = k/7).
Arrays have shape (runs, agents).
"""
import numpy as np

AXELROD = dict(n=20, rounds=4, mut=0.01, T=3.0, H=-1.0, E=-2.0, P=-9.0, ME=-2.0, MP=-9.0)


def play_round(B, V, rng, p, meta, M=None):
    """One round: every agent gets one chance to defect. Returns payoffs (runs, n).
    B, V are values in [0, 1]. M is the meta-vengefulness (None = same as V, as in Axelrod)."""
    R, n = B.shape
    M = V if M is None else M
    S = rng.random((R, n))                                   # chance of being seen, one per opportunity
    defect = B > S                                           # defect if boldness > S
    pay = np.zeros((R, n))
    pay += p["T"] * defect
    nd = defect.sum(1, keepdims=True)
    pay += p["H"] * (nd - defect)                            # hurt from every other defector
    # see[r, j, i]: agent i sees defector j
    eye = np.eye(n, dtype=bool)
    see = (rng.random((R, n, n), dtype=np.float32) < S[:, :, None]) & defect[:, :, None] & ~eye
    punish = see & (rng.random((R, n, n), dtype=np.float32) < V[:, None, :])
    pay += p["P"] * punish.sum(2)                            # defector j punished
    pay += p["E"] * punish.sum(1)                            # punisher i pays
    if meta:
        r, j, i = np.nonzero(see & ~punish)                  # i saw j defect and did not punish
        if len(r):
            # every other agent k (not i, not j) sees this with the same S_j and meta-punishes with prob M_k
            q = S[r, j][:, None] * M[r]                      # (events, n)
            mp = rng.random((len(r), n), dtype=np.float32) < q
            ev = np.arange(len(r))
            mp[ev, i] = False
            mp[ev, j] = False
            flat = pay.reshape(-1)
            flat += p["MP"] * np.bincount(r * n + i, weights=mp.sum(1), minlength=R * n)   # non-punisher i
            starts = np.flatnonzero(np.r_[True, r[1:] != r[:-1]])                         # r is sorted
            flat.reshape(R, n)[r[starts]] += p["ME"] * np.add.reduceat(mp, starts, axis=0)  # meta-punishers k
    return pay


def select(pay, rng, how="axelrod"):
    """Return parent index (runs, n) for the next generation."""
    R, n = pay.shape
    if how == "tournament":
        a, b = rng.integers(0, n, (2, R, n))
        pa, pb = np.take_along_axis(pay, a, 1), np.take_along_axis(pay, b, 1)
        tie = rng.random((R, n)) < 0.5
        return np.where((pa > pb) | ((pa == pb) & tie), a, b)
    m, sd = pay.mean(1, keepdims=True), pay.std(1, keepdims=True)
    kids = np.where(pay >= m + sd, 2, np.where(pay <= m - sd, 0, 1))   # 2 checked first: if sd = 0 everyone gets 2
    slots = np.repeat(np.arange(n)[None], 2, 0).T.reshape(-1)          # agent index of 2n slots
    valid = np.concatenate([kids[:, :, None] > 0, kids[:, :, None] > 1], 2).reshape(R, 2 * n)
    keys = np.where(valid, rng.random((R, 2 * n)), np.inf)
    order = np.argsort(keys, 1)                                         # valid slots first, in random order
    N = valid.sum(1, keepdims=True)
    k = np.arange(n)[None]
    pick = np.where(k < N, k, np.floor(rng.random((R, n)) * N).astype(int))  # too few: copy random survivors
    return slots[np.take_along_axis(order, pick, 1)]


def mutate(G, rng, mut):
    flips = (rng.random(G.shape + (3,)) < mut) * np.array([1, 2, 4])
    return G ^ flips.sum(-1)


def simulate(runs=5, gens=100, meta=False, seed=0, select_how="axelrod", sep_meta=False, record_every=1, **params):
    """Returns dict with mean boldness and vengefulness per recorded generation, shape (records, runs).
    Generations are recorded every `record_every` steps, plus densely at the start (every generation up to 100,
    then every 10 until record_every), so plots show the early dynamics instead of a straight line from 0."""
    p = dict(AXELROD, **params)
    rng = np.random.default_rng(seed)
    n = p["n"]
    Bg, Vg = rng.integers(0, 8, (2, runs, n))
    Mg = rng.integers(0, 8, (runs, n)) if sep_meta else None
    rec = {"gen": [], "B": [], "V": [], "M": []}
    for g in range(gens + 1):
        if g % record_every == 0 or g <= 100 or (g < record_every and g % 10 == 0):
            rec["gen"].append(g)
            rec["B"].append(Bg.mean(1) / 7)
            rec["V"].append(Vg.mean(1) / 7)
            if sep_meta:
                rec["M"].append(Mg.mean(1) / 7)
        if g == gens:
            break
        B, V = Bg / 7, Vg / 7
        M = Mg / 7 if sep_meta else None
        pay = sum(play_round(B, V, rng, p, meta, M) for _ in range(p["rounds"]))
        par = select(pay, rng, select_how)
        Bg = mutate(np.take_along_axis(Bg, par, 1), rng, p["mut"])
        Vg = mutate(np.take_along_axis(Vg, par, 1), rng, p["mut"])
        if sep_meta:
            Mg = mutate(np.take_along_axis(Mg, par, 1), rng, p["mut"])
    out = {k: np.array(v) for k, v in rec.items() if len(v)}
    out["final_B"], out["final_V"] = Bg / 7, Vg / 7
    return out


def collapsed(B, V):
    """Galan & Izquierdo (2005): average boldness >= 6/7 and average vengefulness <= 1/7."""
    return (B >= 6 / 7 - 1e-9) & (V <= 1 / 7 + 1e-9)


def established(B, V):
    """Average boldness <= 2/7 and average vengefulness >= 5/7."""
    return (B <= 2 / 7 + 1e-9) & (V >= 5 / 7 - 1e-9)
