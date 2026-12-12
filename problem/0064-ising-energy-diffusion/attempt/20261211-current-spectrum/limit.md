# 固定权重与限序

2026-12-12 UTC。此处只考虑下面指定的奇偶分层截断。结果解释这种截断在长时极限中会产生的弹道信号，不是原链的弹道结论。

## 截断

记 $E_N$ 为偶 $Y$ 宇称、权重至多 $N$ 的所有向量，$O_{N+1}$ 为奇 $Y$、权重至多 $N+1$ 的所有向量。两者允许任意间距。$N\ge2$。置
$$
J_{N,k}=\delta_k|_{E_N}: E_N\to O_{N+1},
\qquad
\delta_{N,k}=
\begin{pmatrix}0&-J_{N,k}^\dagger\\J_{N,k}&0\end{pmatrix}.
$$
这是有界反自伴压缩。保留偶侧向外一层是为了在 $\|J_{N,k}a\|^2$ 中计入全部输出。$e\in E_N$，$j\in O_{N+1}$，故连续性方程精确保留。令 $B_{N,k}$ 是在此空间压去 $e$ 的生成元，$s=s(k)$。定义
$$
M_N(k,\eta)=s^{-1}\langle j,(\eta-B_{N,k})^{-1}j\rangle_k,\qquad\eta>0.
$$
记原链的投影响应为 $M(k,\eta)$。由消去偶侧或者最小二乘公式，
$$
s\eta M_N(k,\eta)
=\inf_{a\in E_N,\ a\perp e}\bigl(\|j-\delta_k a\|_k^2+\eta^2\|a\|_k^2\bigr).
\tag{1}
$$
确实，若 $A=J_{N,k}|_{e^\perp}$，右侧等于 $\langle j,\eta^2(\eta^2+AA^\dagger)^{-1}j\rangle_k$。在原链上同式使用全部定义域中的偶向量。有限字为核域，投影连续且能量在定义域内，故
$$
M_N(k,\eta)\downarrow M(k,\eta)\qquad (N\to\infty,\ k,\eta\ {\rm fixed}).
\tag{2}
$$

## 固定层数必有弹道传播

沿任意 $(k,\eta)\to(0,0^+)$，
$$
\eta M_N(k,\eta)\longrightarrow v_N^2:=r_N(0)^2/\chi>0 .
\tag{3}
$$
下界来自 [最优残差](duality.md#残差) 的连续性，上界只需取一个零动量近优向量并投掉 $e(k)$。由 Schur 补，
$$
\int_0^\infty e^{-zt}
\frac{\langle e,\exp(t\delta_{N,k}/|k|)e\rangle_k}{s}\,dt
=\frac{1}{z+4\sin^2(k/2)M_N(k,|k|z)/|k|}
\longrightarrow \frac{z}{z^2+v_N^2}.
$$
时间谱为对称概率测度，因 $Y$ 宇称切换而对称。缩放频率的二阶矩为 $|1-e^{ik}|^2\|j\|^2/(s k^2)$，故一致紧。极限是 $\pm v_N$ 各半，时间像在紧区间上一致趋于 $\cos(v_N t)$。相反，在时间 $1/k^2$ 上正实 Laplace 变换趋零，缩放频率落在任何有界区间的质量均趋零，不能有题设热核极限。这里不主张每个固定时间的振荡点值都趋零。

$v_N\downarrow\|P_{\ker\delta_0}j\|_0/\sqrt\chi$，但无论极限是否为零，每个有限 $N$ 的弹道速度都严格正。即使 $v_N$ 收敛，原链的 Euler 谱也未必由其方差确定。式 (2) 的固定参数极限不能与式 (3) 中的低频极限直接交换。

## 无界权重时的必要增长

若在 $k\to0,\ \eta=k^2z$ 上选 $N=N(k)$，并要求 $M_N(k,\eta)\le C$，则 (1) 及 [电流见证](weight.md#对联合极限的约束) 要求
$$
r_N(k)^2\le Cs(k)\eta,\qquad
\|w_N(k)\|_k\ge\sqrt{s(k)/(C\eta)}
$$
对该层所有满足局域对偶恒等式的 $w_N$ 成立。因每个固定层的 $w_N$ 为局域量，必有 $N(k)\to\infty$。这是逼近问题的限制。为从 (2) 推出扩散仍需在层数与 $k$ 联合变化时取得上界和下界并证明其极限相同。
