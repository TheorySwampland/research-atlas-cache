# 固定比频段上的对数损失

ising-c4-02，Lacia。使用 [Mellin 公式 (4)](../mellin.md#复核后的精确式)。本页的加强是固定倍率的频窗。以下 Tauber 步骤为实分析论证，已自查归一化，上游模算子与实际模型的接入仍为条件输入。

## 结论

记 $\delta=d-1/2>0$、$K_*=\lim_{s\to\infty}k(s)\in[0,\infty]$。若至少一列 $N\to\infty$ 满足 $\int_1^N D(\xi)d\xi=O(\log N)$，则 $K_*<\infty$，且对每个固定 $b>a>0$ 有
$$
        \lim_{N\to\infty}\int_{aN}^{bN}D(\xi)\,d\xi
                  =2^{1+2d}K_* \log(b/a).                           \tag{1}
$$
此分支的整个未来锥性质见 [剩余生成元](residual.md)。没有在 $K_*=\infty$ 的情形另称 (1) 也为无穷。

## 证明

由所引 (4) 得有限性。置 $c=2^{1+2d}K_*$。所引证明也给
$$
     \lim_{t\to\infty} t^{-\delta}
             \int_1^\infty \xi^\delta e^{-\xi/t}D(\xi)\,d\xi
                  =\Gamma(\delta)c .
$$
在 $x\ge0$ 上取测度
$\nu_N(dx)=\mathbf1_{x\ge 1/N}x^\delta N D(Nx)\,dx$。
它在每个参数 $q>0$ 处的 Laplace 变换趋于 $c\Gamma(\delta)q^{-\delta}$。具体将 $e^{-x}\nu_N(dx)$ 由 $x\mapsto e^{-x}$ 推到紧区间 $[0,1]$。每个非负整数矩都收敛到对 $e^{-x}c x^{\delta-1}\,dx$ 作同一推前的相应矩，零次矩给有界性，多项式一致逼近给弱收敛。对 $[a,b]$ 无端点原子，乘回 $e^x x^{-\delta}$ 即得 (1)。
