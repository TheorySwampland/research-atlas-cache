"""Search for a negative radial log modulus derivative before the first root."""
import argparse
import numpy as np


def check(n, rng, steps):
    x = (((np.arange(2**n)[:, None] >> np.arange(n)) & 1) * 2. - 1.)
    worst = 1.
    for i in range(steps):
        J = np.triu((rng.random((n, n)) < rng.uniform(.15, 1)) * rng.exponential(.8, (n, n)), 1)
        u = ((x @ J) * x).sum(1)
        p = np.exp(u - u.max())
        p /= p.sum()
        f = rng.exponential(1, n)**rng.uniform(.2, 3.)
        f *= rng.choice([.0, 1.], n, p=[.25, .75])
        if f.sum() <= 0:
            continue
        f *= (np.pi / 2) / f.max()
        y = x @ f
        c = p @ np.cos(np.outer(y, np.linspace(0., 1., 48)))
        m = np.flatnonzero(c <= 1.e-6)
        t = (m[0]-1 if len(m) else 47.) / 47.
        if t < 1.:
            l, r = t, t + 1./47
            for j in range(12):
                q = (l+r)/2
                if p @ np.cos(y*q) > 1.e-6:
                    l = q
                else:
                    r = q
            t = l
        t *= 1 - rng.random()**3
        h = rng.standard_normal(n)*10.**rng.uniform(-1.5, .8)
        if i % 3 == 0:
            h -= (p @ ((x@h)*np.sin(y*t)) / (p @ (y*np.sin(y*t)))) * f
        H = x @ h
        c0 = np.exp(H-H.max()) * p
        z = c0 * np.exp(1j * y*t)
        val = (z @ H / z.sum()).real
        d = (c0 @ H / c0.sum())
        worst = min(worst, val/(d+1.e-14))
        if val < -1.e-8:
            print("Recheck", n, i, val, d, dict(J=J.tolist(), h=h.tolist(), v=(t*f).tolist()), flush=True)
            return False
    print("no flag", n, steps, worst, flush=True)
    return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--seed', type=int, default=230341)
    parser.add_argument('--steps', type=int, default=2000)
    parser.add_argument('--size', type=int, default=9)
    args = parser.parse_args()
    rng = np.random.default_rng(args.seed)
    for n in range(2, args.size+1):
        if not check(n, rng, args.steps):
            break
