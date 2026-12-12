# 单个严格正 Schwartz 窗的远端磁化

取三维临界最近邻零场自由态，使用[远端磁系数与恢复](../../../20261211-tangent-uniqueness/transport/charge.md)、[相对混合](../../../20261211-tangent-uniqueness/fk/mixing.md)和[滑动幂界](../../../20261211-tangent-uniqueness/transport/local.md)的工作输入。这里不用正场质量隙、高强度压强的梯度展开、尺度协变或预先知道相同的二点极限。

以 $\psi(x)=e^{-|x|^2}$ 的方差为一，写格站规范 $X_R(f)=b_R\sum_i f(i/R)\sigma_i$，$u_R=R^3 b_R\asymp1/g_R$。令 $y_R=\lfloor R^2\rfloor e_1$。下文给出一枚固定的、处处严格正的 Schwartz 窗 $F$。只在这枚窗施加实磁场，只读一枚远站的磁化

$$
      m_R(t)=\frac{E[\sigma_{y_R}\exp(t X_R(F))]}
                          {E\exp(t X_R(F))},\qquad
      C_R(t)=\frac{m_R(t)}{m'_R(0)}\int_{\mathbb R^3} F .
$$

$m'_R(0)$ 是同一站对同一磁窗的线性响应。也可以把 $C_R(t)$ 改为 $m_R(t)/(u_R G(0,y_R))$。定义振荡

$$
         \omega(t)=\limsup_{R\to\infty} C_R(t)
                             -\liminf_{R\to\infty} C_R(t) .
$$

**判据。** 取整数 $n_1=1024,\ n_{j+1}=n_j^{400}$，$t_j=n_j^j$。则以下三项等价。

1. Comparator C 成立。
2. 每个固定 $t>0$ 都有 $\omega(t)=0$。
3. $\omega(t_j)=o(n_j)$。

特别是，任意一个固定的对数幂上界都足够，甚至 $\omega(t_j)=O(t_j^{1/\log\log t_j})$ 已足够。若 C 不成立，则存在 $c>0$ 及无穷多个 $j$ 使 $\omega(t_j)\ge c n_j$。本页只证明判据，未证明原格上实际振荡的上界。

## 远端磁荷的强度无关界

写 $\mathcal K$ 为全部方差归一磁切线。对 $X\in\mathcal K$，记 $\mathcal L_X$ 为[磁响应稿 (3)](../../../20261211-tangent-uniqueness/transport/charge.md)的线性泛函，
$L_X(f)=\mathcal L_X(e^{X(f)})/E e^{X(f)}$。有 $1/2<a\le d<3/4$ 使半径 $r\ge1$ 的盒内任意可积读数 $V$ 满足

$$
       |\mathcal L_X(V)|\le C r^d E|V|,\qquad
          0\le L_X(f+k)-L_X(f)\le\int k\quad(f,k\ge0).               \tag{1}
$$

前式在格上取 $\ell/u_R$，代入直径 $O(rR)$ 的有号图样估计，$\ell$ 的一阶范数上盖是 $C/g_{\lfloor rR\rfloor}$。再用 $g_R/g_{\lfloor rR\rfloor}\le C r^d$。对固定半径先传连续柱函数，再由局部一阶稠密性传一般读数。后式在原格用 FKG 及 GHS，将远站磁化随正源增量夹在零和零场线性响应之间，除以远端单位并送极限。故 $L_X$ 在非负源上按 $L^1$ 连续，适用任意非负 Schwartz 尾部。特别是支撑在半径 $r$ 内的非负磁源，无论强度多大，其磁荷都至多 $C r^d$。

若 $X_R\to X$，则对每一枚固定非负 Schwartz 源 $f$，

$$
       \frac{E[\sigma_{y_R}e^{X_R(f)}]}
                   {u_R G(0,y_R)E e^{X_R(f)}}\ \longrightarrow\ L_X(f).
                                                                        \tag{2}
$$

对固定紧支源，把远端比值换为原格磁荷，误差为 $O_f(R^{-\epsilon})$，由[磁响应稿 (2)](../../../20261211-tangent-uniqueness/transport/charge.md)和 $|y_R|\asymp R^2$。该稿 (3) 给出余下极限。格站和格胞读数的差在 $L^2$ 为 $O_f(R^{-1})$，故指数倾斜的 $L^1$ 误差趋零，可先在局部磁荷上处理。对 Schwartz 尾部，取 $0\le k\le f$ 为删去的部分，GHS 将左边的改变量上盖于

$$
                R^{-3}\sum_i k(i/R)\frac{G(i,y_R)}{G(0,y_R)} .
$$

在 $|i|\le |y_R|/2$，比值有共同上盖。在补集，比值至多 $C R^{4d}$，Schwartz 衰减使这部分消失。故固定截断后可再去截断。相同的估计及二点固定小相对位移连续性给 $m'_R(0)/(u_R G(0,y_R))\to\int F$。于是 $\omega(t)$ 正是 $L_X(tF)$ 在 $\mathcal K$ 上的振幅。

## 多个远隔正源的可加性

取 $N$ 枚非负紧支源 $f_i$，分别支在半径 $r_i\ge1$ 的盒内。各中心距离至少为 $L$，并且所有中心同处一枚半径 $M\ge L$ 的盒内。令

$$
                 \zeta=\sum_i (r_i/L)^a .
$$

若 $\zeta$ 足够小，则有对所有非负强度一致的界

$$
    \left|L_X\left(\sum_i f_i\right)-\sum_i L_X(f_i)\right|
                                   \le C M^d\zeta^2 .                \tag{3}
$$

先在原格作估计，半径和距离各乘 $R$ 取整。记 $D_i=e^{X_R(f_i)}/E e^{X_R(f_i)}$，$W_i$ 为它在本盒中心半径 $LR/8$ 的格面上的条件均值。由[相对密度界](../../../20261211-tangent-uniqueness/fk/mixing.md)，

$$
                 E W_i=1,\qquad \|W_i-1\|_\infty\le C(r_i/L)^a .
$$

给定全部格面以外后各内盒条件独立。故在求普通期望或远端磁荷时，均可把 $\prod_iD_i$ 换成 $\prod_i W_i$。对每个单项同样可换。逐项展开给

$$
       \prod_i W_i=1+\sum_i(W_i-1)+E_*,\quad
       \|E_*\|_\infty\le C\zeta^2,\quad E\prod_i W_i=1+O(\zeta^2).
$$

在覆盖全部格面的共同盒上使用 (1) 的原格形式，常数项磁荷为零，余项的磁荷代价至多 $CM^d\zeta^2$。一阶和的上确界至多 $C\zeta$，所以除去乘积期望时另付的费用也可吸收。对固定各源送网格极限即得 (3)。特别注意此处没有使用原始 $D_i$ 的任何二阶矩上盖。任意强的旧源都能按半径收费。

## 一个固定窗口

从所有非负光滑紧支函数里取一族在非负 $L^1$ 中稠密的可数窗，按每个出现无穷次的方式排成 $(f_j)$。可通过补零使 $f_j$ 的支撑在半径 $j$ 的盒内，每个固定阶的导数从某个下标起都由 $j$ 上盖。例如第 $m$ 批只放入前 $m$ 枚，每次先补零，直到下标不小于该窗的支撑半径和前 $m$ 阶导数上界。

置 $L_j=n_j^{32},\ z_{jk}=kL_j e_1$，定义

$$
                F=\psi+\sum_{j\ge1}t_j^{-1}
                           \sum_{k=1}^{n_j} f_j(\cdot-z_{jk}) .
$$

每个固定多项式权及固定导数的第 $j$ 项上界至多 $C_q j n_j^{33q+1-j}$，故 $F$ 是处处正的 Schwartz 函数。对 $t=t_j$，所有晚层的 $L^1$ 质量至多 $C t_j\sum_{l>j} l^4 n_l^{1-l}=o(1)$。取 $r=n_j^{1/2}$，把 $\psi$ 光滑截到半径 $r$，在 $r/2$ 以内保留原值。放大 $t_j$ 后的尾质量仍为 $o(1)$。由 (1)，两次截去的磁荷费用一致为 $o(1)$。

所有旧层与截断的 $\psi$ 都在半径 $r$ 内，因为 $n_{j-1}^{33}=n_j^{33/400}$。将它们合为原点一枚源，与本层 $n_j$ 枚各自强度一的 $f_j$ 用 (3)。有 $M\le 2n_j^{33}$，$\zeta\le (n_j+1)(r/L_j)^a$，故

$$
             M^d\zeta^2\le C n_j^{33d+2-63a}=o(1).
$$

旧源的磁荷至多 $C n_j^{d/2}$，平移不改变单源磁荷。综上，对全部切线一致地有

$$
                   \boxed{\quad
                L_X(t_jF)=n_j L_X(f_j)+O(n_j^{d/2}+1).
                   \quad}                                         \tag{4}
$$

若第三项成立，沿每个固定 $f$ 反复出现的下标除以 $n_j$，即见所有切线的 $L_X(f)$ 一致。由 (1) 补到所有非负紧支源，再用[两次同点微分恢复](../../../20261211-tangent-uniqueness/transport/charge.md)得到整个场律一致。反向由 (2) 和网格紧性直接成立。若 C 不成立，某枚重复窗分开两条切线，(4) 就给所说的无穷多次严格下盖。
