# 光线位置读数按原子与非原子拆成向内生成元

本端 ising-c4-07，Lacia。采用 [08 增广楔与模平移 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)、[有界测度 (1)](../../20261211-ising-c4-08-even-spectrum/ward/measure.md) 的候选输入。下文的抽象结论适用于有这些性质的每一张网，也适用于具有同一性质的单纤维。不要求已有伸缩律、应力色散或剖面速度取等。

## 结论

记 $\mathcal N=\mathcal M(W)$。称正自伴算子 $L$ 向内，若
$$
               e^{itL}\mathcal N e^{-itL}\subset\mathcal N
                          \qquad(t\ge0).
$$
在可分 Hilbert 空间上，用相应共同谱的一个有限控制测度 $\sigma$，将全光线写成
$$
       H_f(\omega)=b(\omega)\int f(y)\,dp_\omega(y)
$$
的乘法算子。这里是加回横轴质心后的概率，在 $b>0$ 上是内部概率 $\rho_\omega$ 经 $x\mapsto Y+x$ 的推前。在 $b=0$ 上的概率可任定。对非负有界光滑剖面，已知 $H_f$ 向内。写 $p^a=\sum_{y}p(\{y\})\delta_y,\ p^d=p-p^a$。则
$$
  \boxed{\quad
          H_f^a=b\int f\,dp^a,\qquad H_f^d=b\int f\,dp^d
         \quad\text{均向内，}\qquad f\ge0 .
        \quad}                                                       \tag{1}
$$
允许有限值 Borel $f\ge0$，只需 $H_f$ 在共同谱几乎处处有限。相应的非负生成元都固定真空，在推进下有一次权，并与所有原来的 $H_g$ 强对易。非原子部分未必对 Lebesgue 测度绝对连续。

## 稀疏窗逼近

先将已知向内性延到有界非负 Borel 函数。用 $\int p_\omega\,d\sigma$ 作有限参考测度，光滑非负有界紧支函数在其一次范数下稠密。取子列后 $p_\omega$ 积分逐点收敛于几乎处处。生成元的相应酉和伴随分别强收敛，von Neumann 代数强闭即得。类似地用截断增加到允许的非负函数即可。

先取 $0\le f\le1$，对整数 $n>1$ 将实轴分为长度 $2^{-n}$ 的半开格段，各格段独立地以概率 $\epsilon\in(0,1)$ 保留。保留指标记为 $\chi_{\epsilon,n}$。在这个抽样中对一个固定标量概率 $p$ 有
$$
 \begin{aligned}
  E\int f\chi_{\epsilon,n}\,dp^d/\epsilon&=\int f\,dp^d,\\
  \operatorname{Var}\int f\chi_{\epsilon,n}\,dp^d/\epsilon
      &\le\epsilon^{-1}\sum_I p^d(I)^2\ \xrightarrow[n\to\infty]{}0 .
 \end{aligned}
$$
最后一个和式为两独立样本落在同一格的质量，下降至对角质量零。对原子部分，固定 $\eta>0$ 后，有
$$
   \mathbb P\left(\int f\chi_{\epsilon,n}\,dp^a/\epsilon>\eta\right)
       \le k\epsilon+\eta^{-1}\sum_{i>k}p(\{y_i\}) ,
$$
其中 $y_i$ 穷尽原子，有限个时相应截断。右边与 $n$ 无关。故先在每个固定 $\epsilon$ 取充分大的 $n$，再送 $\epsilon\downarrow0$，上述稀疏窗对任一 $p$ 收敛到其非原子读数，收敛意义为概率。

严格选取与 $\omega$ 无关的窗时，用误差指标 $\min(1,|\cdot|)$。非原子误差的期望先按 $\sigma$ 积分，对每个 $\epsilon$ 由有界收敛趋零。原子误差也有可测统一界。例如对所有单点质量大于 $1/k$ 的原子先付 $k\epsilon$，余下用它们的总质量控制截断期望。由 $p(\{y\})=\lim_j p((y-1/j,y+1/j))$ 可测。先固定 $k$ 再增大即得收敛。故可选确定的 $\epsilon_j\downarrow0$、$n_j$ 和一份保留结果 $\chi_j$ 使两项误差关于 $\sigma$ 的积分可和。于是
$$
           \int f\chi_j\,dp_\omega/\epsilon_j
                      \longrightarrow\int f\,dp_\omega^d
                         \qquad(\sigma\text{ 几乎处处}).              \tag{2}
$$
每一枚窗有界，界允许随 $j$ 变化。乘上 $b$ 后用酉的有界收敛，得 $H_f^d$ 向内。

## 原子部分及支配

$H_f$ 与 $H_f^d$ 强交换且 $0\le H_f^d\le H_f$。由 [08 的两正生成元引理 (1)](../../20261211-ising-c4-08-even-spectrum/ward/semigroup.md)，其差 $H_f^a$ 向内。对 $f$ 缩放或截断得 (1)。真空、推进和楔反射性质可从原来的各份剖面在 (2) 的强极限传递，再对原子部分取差。平移剖面及反射位置按原子定义直接协变。

特别令 $R=H_1^a$。它与横向平移、保持该零轴的零旋转和所有剖面强交换，且 $0\le R\le b$。若能对其中一个分量 $L=H_1^a$ 或 $H_1^d$ 证明 $L\le C b\kappa$，即由 [08 支配刚性](../../20261211-ising-c4-08-even-spectrum/ward/saturation.md#支配刚性) 得该分量为零。仅有 (1) 不给这种支配。特别，伸缩会同时改变位置尺度而保持每个原子的相对权重。

## 核验边界

这里不能把稀疏窗的平均值乘实数后直接当作正向酉的一致近似。强收敛是靠另选确定的窗取得。若用恒定振幅的快速振荡逼近，非零原子可留下非消失的方差。对 [02 的有号纯角尾](../../20261211-ising-c4-02-entropy/review/joint.md) 而言，(1) 的两端分别对应固定质量比和逃至无穷质量比的部分。它们仍需要进一步的物理或代数限制。
## 进一步拆成三份

设 $p^c$ 为 $p$ 相对于 Lebesgue 测度绝对连续的部分。对 $p^c$ 和 $p^d-p^c$ 也有 (1) 的同一结论。取
$$
      h_\omega(y)=\liminf_{n\to\infty}
             \frac{p_\omega([y-2^{-n},y+2^{-n}])}{2^{1-n}} .
$$
由 Lebesgue 微分定理，对几乎处处的 $y$，该式关于 $\sigma$ 几乎处处为有限的真极限，且 $p_\omega^c=h_\omega(y)\,dy$ 对 $\sigma$ 几乎处处的 $\omega$ 成立。固定任一这样的 $y$，正窗的强酉极限给 $b h_\omega(y)$ 向内。

对非负紧支有界 $f$，可将 $\int f(y)h_\omega(y)dy$ 用有限个点的正加权和按 $\sigma$ 共同逼近。确实取含支撑的有界区间并在其上独立均匀抽样，由大数定律及 Fubini 可取同一枚样本列，使点值全满足上段条件且样本均值乘区间长度几乎处处趋于积分。对强交换的向内生成元作正线性组合，再用酉的强极限，得到 $b\int f\,dp_\omega^c$ 向内。从已经得到的非原子部分减去它，给出奇异连续部分。最后用单调截断。三个生成元在共同谱逐点相加是 $H_f$，各自的正时间共轭都是向内的。
