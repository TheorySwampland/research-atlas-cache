# 从一条非固定轨道取得有限积分的不变测度

ising-c4-02，Lacia。记号、上游候选状态沿用[局部积分稿](length.md)。本页的测度论步骤只需紧度量空间上的连续实流、连续函数 $b\ge0$、$F=\{b=0\}$ 为固定点集及该稿 (1)。令 $S=K\setminus F$。

## 非固定处的不变测度

若 $S\ne\varnothing$，则对局部积分稿所给的 $k$ 及一切更大的整数，存在 $S$ 上的正 Radon 测度 $m$，满足
$$
                   (\sigma_s)_*m=m,\qquad
                   0<\int_S b^k\,dm<\infty .                     \tag{1}
$$
$m$ 是 $\sigma$ 有限的，允许总质量为无穷。它不必是平稳概率。可令 (1) 的积分等于一。

**证明。** 任选 $X\in S$。如果沿全实轨道的 $b^k$ 积分有限，直接取 Lebesgue 测度按 $s\mapsto\sigma_s X$ 的推前。轨道在 $S$ 中，积分严格正。任意紧子集上 $b$ 有正下界，故局部有限。

若积分无穷，写
$$
        Z_T=\int_{-T}^T b(\sigma_sX)^k ds,\qquad
        \nu_T=Z_T^{-1}\int_{-T}^T\delta_{\sigma_s X}\,ds,\qquad
        \pi_T=b^k\nu_T .
$$
在 $K$ 上取概率 $\pi_T$ 随 $T\to\infty$ 的弱收敛子列，极限为 $\pi$。由局部积分稿 (1)，有
$$
 \nu_T(K\setminus V)\ \ge\ 1/C-1/Z_T .
$$
右边最终为正，闭集 $K\setminus V$ 上 $b\ge c_V>0$。故由闭集的弱收敛不等式，$\pi(K\setminus V)\ge c_V^k/C>0$。

在 $S$ 上令 $dm=b^{-k}d\pi$，则局部有限，且 $0<\int b^kdm=\pi(S)\le1$。任取 $f\in C_c(S)$，$f/b^k$ 在 $K$ 上补零连续，故 $\nu_T(f)\to m(f)$。对 $f\circ\sigma_s$ 同理成立，因 $S$ 双向不变。两者在 $\nu_T$ 下的积分之差至多 $2|s|\|f\|_\infty/Z_T$，于是 $m$ 不变。$S$ 是可数多个紧集 $\{b\ge1/n\}$ 的并，故为 $\sigma$ 有限。这里未假设 $\pi(F)=0$。

## 只证明概率版的局限

若能证明每个不变概率都支撑于 $F$，则 (1) 的 $m$ 必有无穷质量。此时单条双向收敛到固定点的游走轨道仍可有 (1) 这种不变测度。考察有限的 $b^k\,dm$ 而保留无限的 $dm$，可让[迹轴图](replica.md)检出这种轨道，不必假定它对通常的时间平均贡献正质量。
