"""Recompute the soft auxiliary signs and the contribution of the four children."""
import csv
import itertools
import math
from pathlib import Path
import sys


def read_chains(path):
    with open(path) as file:
        return list(csv.DictReader(file, delimiter="\t"))


def evaluate(rows):
    sweeps = sum(int(r["sweeps"]) for r in rows)
    def mean(key):
        return sum(float(r[key]) for r in rows) / sweeps
    v, cross = mean("V"), mean("G")
    t = float(rows[0]["dose"])/math.sqrt(float(rows[0]["pilot"]))
    mx, my, plus, minus = [mean(k) for k in ("MX", "MY", "Mplus", "Mminus")]
    theta = t*t*cross
    exchange = .5*math.log(plus/minus)
    gamma = math.log(plus/(mx*my))
    early = math.log(mean("MXW")/(mx*mean("W")))
    certified = 24*(theta-gamma)/(t**4*v*v)
    magnetic = t*mean("WYresponse")/mx
    attenuation = mean("Wloss")/mx
    shift = t*t*mean("Wcross")/mx-theta
    single = theta-magnetic
    assert abs(attenuation-shift-single)<1.e-8*max(1.,abs(theta)), (attenuation,shift,single)
    signed_bound = 24*(theta-exchange)/(t**4*v*v)
    return (theta, exchange, gamma, theta-exchange, exchange-gamma, early, gamma-early, certified,
            magnetic, attenuation, shift, single, signed_bound, magnetic/theta, exchange/theta)


def summarize(rows):
    print("W dose theta K Gamma theta-K K-Gamma early late b_H t_m saturation tilt onegap b_sign single_ratio sign_ratio")
    groups = itertools.groupby(sorted(rows, key=lambda r:(int(r["width"]),float(r["dose"]))),
                               key=lambda r:(r["width"],r["dose"]))
    for (w, a), group in groups:
        group=list(group)
        values=evaluate(group)
        loo=[evaluate(group[:i]+group[i+1:]) for i in range(len(group))]
        n=len(loo)
        def fmt(v, col):
            m=sum(col)/n
            e=math.sqrt((n-1)/n*sum((u-m)**2 for u in col))
            return f"{v:.6f}({e:.6f})"
        print(w,a,*[fmt(v,col) for v,col in zip(values,zip(*loo))])

def wall_summary(free, wall):
    def estimate(f, w):
        nf=sum(int(r["sweeps"]) for r in f)
        nw=sum(int(r["sweeps"]) for r in w)
        v=sum(float(r["V"]) for r in f)/nf
        g=sum(float(r["G"]) for r in f)/nf
        m=sum(float(r["Wmag"]) for r in w)/nw
        return (m,m/math.sqrt(v),(32/9)*g**3/(m*m*v*v))
    print("W wall_m wall_m/sqrt(V_H) physical_wall_lower")
    for width in sorted({int(r["width"]) for r in wall}):
        f=[r for r in free if int(r["width"])==width and float(r["dose"])==2]
        w=[r for r in wall if int(r["width"])==width]
        value=estimate(f,w)
        free_loo=[estimate(f[:i]+f[i+1:],w) for i in range(len(f))]
        wall_loo=[estimate(f,w[:i]+w[i+1:]) for i in range(len(w))]
        def jackvar(values):
            n=len(values)
            mean=sum(values)/n
            return (n-1)/n*sum((x-mean)**2 for x in values)
        result=[]
        for v,fcol,wcol in zip(value,zip(*free_loo),zip(*wall_loo)):
            result.append(f"{v:.7f}({math.sqrt(jackvar(fcol)+jackvar(wcol)):.7f})")
        print(width,*result)


if __name__ == "__main__":
    default=Path(__file__).resolve().parents[1]/"output"/"soft-cell-chain.tsv"
    path=Path(sys.argv[1]) if len(sys.argv)>1 else default
    free=read_chains(path)
    summarize(free)
    wall=path.with_name("soft-wall-chain.tsv")
    if wall.is_file():
        wall_summary(free,read_chains(wall))
