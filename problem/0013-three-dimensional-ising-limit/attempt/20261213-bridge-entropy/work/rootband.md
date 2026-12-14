# 总剪切的任意远带共用一枚随机因子

## 1　读数与分离

仍在[内圈稿](rootspread.md)的题定模型，另采用[单站 (1)–(14)](solverange.md)、[逐样本 (3)–(5)](onewall.md)、[空间平方 (3)、(4)、(10)–(11)](squarefield.md)及[有号分解 (2)、(6)–(7)][ann]的候选输入。置
$$
 Q_j=B_{2^j},\quad e_j=E_\pi Q_j^2,\quad
 Z_I=\sum_{j\in I} Q_j,\qquad Z=\sum_{j\ge1}Q_j .
$$
即 $Q_j$ 用 $2^j\le n<2^{j+1}$ 的全部层，系数为单站稿的 $a_n(1)$，水平不截。$Z$ 在 $\pi$ 下绝对收敛。以下各式里的确定常数可增大以覆盖小指标。

**共同因子。** 任取 $J$ 大、整数区间 $I\subset[J,\infty)$ 有限。取内圈稿的 $\mathcal E$，用上标 $0$ 表把未读的各块都填正。定义
$$
    A_j=C_j^0/C_J^0,\qquad
    B_I=\sum_{j\in I}Q_j^0/C_J^0 .
$$
这两者都只读 $\mathcal E$。有一致的逐图样估计
$$
 \begin{split}
 C_j &= C_J A_j(1+O(e^{-cJ}))\quad(j\ge J),\\
 |Z_I-C_J B_I|&\le Ce^{-cJ}\sum_{j\in I} C_j .                     \tag{1}
 \end{split}
$$
因子 $C_J$ 使用实际面。若只用正负抵消后的 $Z_I$ 作相对误差的分母，结论未经证明。

首先，对 $s=2^j$，[逐样本 (4)–(5)](onewall.md)的证明给出
$$
    \operatorname{osc}_{|z|_\infty\le\sqrt s}
                    (Q_j/C_j)\le C s^{-c}.                         \tag{2}
$$
详述幂精度。分母先用 $s^{3/2}\Gamma_\eta(\sigma_o,X_{\lfloor c_0s\rfloor})$，$c_0$ 固定充分小。只留 $|z|\le s^{1+\delta}$，代价 $O(s^{-2\kappa\delta})$，外端清洁读数范数至多 $C s^{2\delta}$。用该稿 (5) 把内端换成高度 $r\asymp s^{1-\theta}$ 的清洁点，误差 $O(s^{2\delta-\theta\zeta})$。改变 $\sqrt s$ 内记录在新商中的误差至多
$C s^{2\delta+2D\theta-\lambda(1/2-\theta)}$，用[赔率][post]和分母粗下盖 $c s^{-D\theta}$。先取 $\theta>0$ 足够小，再取 $\delta>0$ 足够小即可。将外端换成 $X_s$ 或 $X_{2s}$ 的清洁壁预测，得到同样误差，且两份磁商均与一可比。相除证明 (2) 及
$$
     \operatorname{osc}_{|z|_\infty\le\sqrt s}
                      \log(C_{j+1}/C_j)\le C s^{-c}.
$$
对最后一式从 $J$ 到 $j-1$ 求和，全部未读块都在 $2^{J/2}$ 以内。再用 $|Q_j|\lesssim C_j$ 和 (2)，即得 (1)。这一步避免用误差只有绝对幂精度的长程秩一式去除很小的长程分母。

## 2　给一整段读数加上反集中因子

对 $|I|\le C_0J$，在任意 $x>0$ 有
$$
  \boxed{\quad x^2\pi\{|Z_I|>x\}
            \le \frac{C}{\sqrt J}\sum_{j\in I} e_j+C e^{-cJ}.\quad} \tag{3}
$$
另有如下带位置的反向式。记 $L=L_J,\ M=E_\pi[C_J^2\mid\mathcal E]$，$m_2$ 为内圈稿在 $j=J$ 的条件均值。对给定 $D<\infty$，$u\in\mathbb R$，置
$$
           G=\{B_I\ne0,\ |m_2+\log|B_I|-u|\le D\sqrt J\}.
$$
则
$$
   e^{2u}\pi\{|Z_I|>2e^u\}
        \ge c_D J^{-1/2} E_\pi[M B_I^2 1_G]-C e^{-cJ}.             \tag{4}
$$

**证明。** 由 $E C_j^2\lesssim1$，(1) 的误差二次矩至多 $C e^{-c'J}$。条件到 $\mathcal E$，在 $B_I\ne0$ 处记 $v=\log(x/|B_I|)$，有恒等式
$$
 x^2\pi\{|C_J B_I|>x\mid\mathcal E\}
         =M B_I^2 E_{P_2}[e^{-2(L-v)}1_{L>v}] .                  \tag{5}
$$
按单位段求和，用[内圈 (1)](rootspread.md)得右侧至多 $C M B_I^2/\sqrt J$。取 $x=3e^u$，在 $G$ 上用[内圈 (2)](rootspread.md)于 $[v+1,v+1+2H]$ 得相应下界。两边给 (1) 的误差留出固定比例即可。

还要验证整段的二次代价上盖。用[逐样本 (3)](onewall.md)的 $P_s$ 和谱测度 $\tau$。对任意 $0<x<1$，
$$
       \left(\sum_{j\in I} P_{2^j}(x)\right)^2
                   \le C\sum_{j\in I} P_{2^j}(x)^2 .               \tag{6}
$$
确实 $s(1-x)\le1$ 一侧在 $x\ge1/2$ 时 $P_s\asymp s^{5/2}$，另一侧最初固定数目档后 $P_{2s}/P_s\le C e^{-c s(1-x)}$，后一式可把 $[2s,4s)$ 的每两项同 $[s,2s)$ 的一项配对。$x<1/2$ 直接用后一式。按[单站稿 (10)](solverange.md)的热浴面积上盖，对 $x\ge1/2$ 至多再乘四，$x<1/2$ 的退一层核付 $O(\exp(-c2^J))$。于是
$$
         E_\pi Z_I^2\le C\sum_{j\in I} e_j+C\exp(-c2^J).
$$
反向 $E_\pi Z_I^2\ge c\sum_{j\in I}e_j-C\exp(-c2^J)$ 用同处下盖和各 $P_s\ge0$。这就给出 (3) 与 (4)。

## 3　任一活动层都会留下同号总配对

对任意固定 $\delta>0$，在所有足够大的 $j$ 满足 $e_j\ge\delta$ 时，任意包含 $j$ 的有限段 $I$ 均有
$$
       E_\pi Q_j Z_I\ge\delta/2 .                                  \tag{7}
$$
事实上[单站稿 (12)](solverange.md)使得 $|i-j|>N$ 的总绝对代价至多 $Ce^{-cN}$。对每个固定的非零差 $i-j$，[空间平方 (11) 及其极限](squarefield.md)将沿任何实际切线的交叉矩写成两个有限带对非负核 $K_X$ 的积分。紧性给 $\liminf_{j\to\infty}E Q_j Q_{j+l}\ge0$，先定 $N$ 再取 $j$ 即得。这里不要求已知切线相位，也不要求格上每个交叉矩非负。

进而有与 $I$ 无关的 $0<a_\delta<b_\delta<\infty$ 使
$$
        E_\pi[C_j^2\,1_{a_\delta C_j\le |Z_I|\le b_\delta C_j}]
                                 \ge c_\delta>0.                   \tag{8}
$$
记 $T=|Z_I|/C_j$。由 (7) 及 $|Q_j|\le C C_j$，$E C_j^2 T\ge c\delta$。在测度 $C_j^2\pi$ 下，$T$ 的大值一阶矩一致可去。确实由[单站稿 (7)](solverange.md) 有 $E C_i C_j\le C e^{-c|i-j|}$。$T$ 的 $N$ 档以外部分的绝对上盖在该测度下一阶矩至多 $Ce^{-cN}$，以内部分由相邻倍率比较至多为某个 $B_N$。若 $T>2B_N$ 则 $T$ 至多是外部绝对上盖的两倍。先选 $N$ 再去掉很小的 $T$ 即得 (8)。

[ann]: ../../20261211-ising-c4-03-even-channel/annealed.md
[post]: ../../20261211-tangent-uniqueness/box/posterior.md
