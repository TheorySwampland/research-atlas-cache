# 固定磁窗对任意有界奇读数的替换

固定临界原格态 $\nu$ 及方差归一探针 $p$。记 $S_n=Q_n$，$T_n=Q_{3n}\setminus Q_{2n}$，$X_n(f)$ 为格距 $1/n$ 下的归一读数，$I=\{1/2<\|x\|_\infty<1\}$，$O=\{2<\|x\|_\infty<3\}$。在 $U$ 内的正测试指非负紧支光滑函数，闭支集包含于 $U$。

给定任意 $n_j\to\infty$ 和 $\epsilon>0$，有共同子列、固定有限组 $I$ 内的正测试 $f_i$ 及 $O$ 内的正测试 $g_i$，以及常数 $K<\infty$。在该子列的每个充分晚的 $n$，对每个 $S_n$ 上的 $|F|\le1$ 且 $F(-\sigma)=-F(\sigma)$，存在 $|b_i|\le K$ 使

$$
  \mathbb E_\nu\left|\mathbb E_\nu[F\mid T_n]-
    \sum_i b_i\sinh X_n(g_i)\right|\le\epsilon.                   \tag{1}
$$

同样，对每个 $T_n$ 上的有界奇读数有逆向结论，输出 $f_i$。测试和 $K$ 先于 $F$ 选定。下游工程 `UniqueCFT.Lattice.SignedPivot.Approximation` 的 `finite_readings` 已逐文件严格检查，无解析分块假设。

## 开环带上的强核

沿给定序列先取磁弱极限 $\mu$，再作[双磁窗耦合](rigidity-transfer.md)。在该稿 (1) 的薄带选择中，内面的半径 $x'$ 可取 $1/2<x'<1$，外面半径 $y'$ 可取 $2<y'<3$。因而该稿 (2) 中的磁窗读数分别来自 $I,O$，无需把 $I$ 扩张到原点，也无需把 $O$ 扩张到无限远。两份独立耦合上完整记录的密度 $W_n$ 强收敛于

$$
 W\in L^2(\mathcal F_I,\mu)\,\widehat\otimes\,L^2(\mathcal F_O,\mu)
$$

的拉回。这里 $\mathcal F_U$ 由场在 $U$ 内的任意实紧支光滑测试生成。对应 `Band` 中的 `density_in_bands`。

## 正测试的指数族

任意开域 $U$ 上，$e^{\Phi(f)}$ 对正测试 $f$ 的实线性包在 $L^2(\mathcal F_U,\mu)$ 中稠密。确实，若 $w\in L^2(\mu)$ 与这些指数正交，则对任意正测试 $f,g$，任意 $m\ge0$ 及 $t>0$ 有

$$
 \int w\left(\frac{e^{t\Phi(f)}-e^{t\Phi(g)}}t\right)^m\,d\mu=0.
$$

展开后每项只含非负线性组合的测试。$0<t\le1$ 时括号的 $m$ 次幂绝对值至多
$2^m(e^{m|\Phi(f)|}+e^{m|\Phi(g)|})$，由真实极限的指数矩可送 $t\downarrow0$。每个实测试 $h$ 可写为 $f-g$，取 $g$ 为支于 $U$、在 $h$ 的支集上大于等于 $\sup |h|$ 的光滑截断，令 $f=h+g$。于是 $\int w\Phi(h)^m\,d\mu=0$。由局部联合矩决定性，$\int_A w\,d\mu=0$ 对每个 $A\in\mathcal F_U$ 成立。再取两次正交补即得。对应 `Cone`、`Difference`、`Laplace`、`Total`。

## 从核到预测

在两份独立极限场上用有限和 $\sum_i a_i e^{\Phi(f_i)}e^{\Phi'(g_i)}$ 逼近 $W$，误差小于 $\epsilon/2$。各因子在实格耦合上强 $L^2$ 收敛，故最终

$$
 \left\|W_n-\sum_i a_i e^{X_n(f_i)} e^{X'_n(g_i)}\right\|_2
 \le\epsilon.                                                   \tag{2}
$$

与 $F(\sigma)H(\sigma')$ 配对，其中 $H$ 为 $T_n$ 上任意 $|H|\le1$ 的读数。左项中完整密度的配对等于单份样本上的 $\mathbb E_\nu[FH]$，右项中的各乘积直接分离。于是 $b_i=a_i\mathbb E_\nu[F e^{X_n(f_i)}]$ 适用，并且 $|b_i|\le |a_i|\,\|e^{X_n(f_i)}\|_2$ 共同有界。把 $H$ 换成其翻号奇部，因 $\nu$ 对称而 $F$ 奇，左项不变，右项中的外端指数被换成 $\sinh$。取 $H$ 为 (1) 中误差的符号即得。逆向交换两端即可。对应 `Product`、`Pull`、`Witness`、`Odd`、`Support`、`Projection`、`Expansion`、`Approximation`。

(1) 将任意有界奇读数替换为固定组磁窗。要推出两端任意读数的有号首项，还需在发散半径比下对固定四枚正测试的 $\sinh$ 协方差行列式取得相对小量，并在替换时用相对混合支付跨尺度的小因子。(2) 只用于固定比例的 $1,2,3$ 三圈，不提供该相对小量。
