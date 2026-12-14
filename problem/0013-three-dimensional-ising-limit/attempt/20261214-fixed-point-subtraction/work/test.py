"""三分量稿 (5) 的独立数值检查，不参与解析证明。

运行 uv run --no-project --with numpy --with scipy python -B work/test.py
"""

import numpy as np
from scipy.linalg import solveh_banded


def first_moment(h, k, step, xmin=-30.0, xmax=4.0):
    """令 r=exp(x), (u,v)=sqrt(r) Y，在 x 上用线性元和两端零值。"""
    x = np.arange(xmin + step, xmax, step)
    r = np.exp(x)
    B = np.array([[0.5, k], [0.0, 0.5]])
    # 质量型为 ||Y'+BY||²，势项为 ||rY||²。矩阵和右侧同除网格宽。
    A = B.T @ B
    diagonal = 2 * np.eye(2) / step**2 + 2 * A / 3
    upper = -np.eye(2) / step**2 + (B.T - B) / (2 * step) + A / 6
    bands = np.zeros((4, 2 * x.size))
    for i in range(2):
        for j in range(2):
            bands[2 + j - i, i:-2:2] = upper[i, j]
            if j >= i:
                bands[j - i, i::2] = diagonal[i, j] + (i == j) * r**2
    d = np.array([h, k])
    g = np.sqrt(r) * np.exp(-r)
    Y = solveh_banded(bands, np.outer(g, d).ravel(), lower=True)
    return step * (r**1.5 @ (Y.reshape(-1, 2) @ d))


if __name__ == "__main__":
    print("k   h   网格宽乘以 k   一阶矩   扣除 h(h+1)log(k) 后的值")
    for k in (8, 32, 128, 256):
        for h in (-0.5, 1.0):
            for resolution in (0.24, 0.12):
                val = first_moment(h, k, resolution / k)
                print(k, h, resolution, f"{val:.6f}", f"{val-h*(h+1)*np.log(k):.6f}")
