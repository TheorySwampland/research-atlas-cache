# 相切圆盘模生成元任意固定幂的强导数

Lacia，`ising-02`。沿用[Laurent 稿 (1)–(8)](laurent.md)的实际三维临界磁切线、增广网、稠密测试和全部候选输入，另用[模图序](../domain.md#嵌套与收敛)。记 $U(s)=e^{isB},U_c(s)=e^{is B_c}$，$B$ 为楔模推进，$B_c$ 是直径 $1/c$ 的相切盘模生成元。$\mathcal E$ 中用 $a\in G(D_{c_0})$ 作实起始向量，然后取 $e^{-tB^2+i r B}a$ 的复跨度。以下 $B^j$ 的定义域是普通 Hilbert 空间算子域。

## 结论

$\mathcal E$ 在 $B$ 及充分小 $c$ 的 $B_c$ 的全部固定幂域中。对一份给定 $b\in\mathcal E$ 和任一整数 $m\ge1$，有
$$
 \boxed{\qquad
     \frac{B^m b-B_c^m b}{c}
       \ \longrightarrow\
          \sum_{j=0}^{m-1} B^{m-1-j}(Q_++Q_-)B^j b
                   \qquad\text{强}.
       \qquad}                                                       \tag{1}
$$
特别 $m=1$ 是两个真实光向抛物线荷之和，非单磁输入也可用。本页不将右边解释为 $Q_+$ 与 $Q_-$ 的任意乘积。

## 共同高阶域

计算中允许把 $\mathcal E$ 中的 Gaussian 推进系数乘任一固定多项式。记所得复线性域为 $\mathcal E_1$。对单项写
$$
          b=\int_{\mathbb R} g(v)U(v)a\,dv ,
$$
其中 $g$ 为多项式乘平移后的高斯。它的 Fourier 乘子在乘上任意固定实指数后仍为同类复移位高斯乘多项式。因此 $B$ 保持 $\mathcal E_1$，$J$ 也保持该域，且 $b$ 在两份 $Q_\pm$ 各自的任意整数幂域。最后一条用[Laurent 稿 (4)](laurent.md#高斯输入的实分解)前的图积分。该稿 (6)–(7) 逐字适用于 $\mathcal E_1$，复系数可拆成实部与虚部两项。若 $g$ 在有界实段内平移，以下范数界一致。

记 $P_\pm(L)$ 为 $B_c\ge L$、$B_c\le-L$ 的投影。由 $D_c\subset W$ 的图投影序，对 $L>1$，
$$
 \begin{aligned}
      \|P_+(L)b\|^2
         &\le 2\langle b,(1+e^{2\pi(L-B_c)})^{-1} b\rangle\\
         &\le 2\langle b,(1+e^{2\pi(L-B)})^{-1} b\rangle
          \le 2e^{-2\pi L}\|e^{\pi B}b\|^2 .                       \tag{2}
 \end{aligned}
$$
负端不直接交换包含方向。$U(z)a$ 在 $0\le\Im z\le\pi$ 内有界，范数至多 $\|a\|$，由 $e^{-\pi B}a=Ja$ 及谱 Hölder。对所有小 $c$ 和实 $|v|\le1$，$U(v)a\in G(D_c)$，于是 $\|P_-(L)U(v)a\|\le e^{-\pi L}\|a\|$。在中线上 $v+i\pi/2$，下边这段实区间的谐测度为
$$
             \int_{-1}^1\frac{dw}{2\pi\cosh(v-w)}
                                  \ \ge\ c_* e^{-|v|}.
$$
对单位向量配对取两常数估计，在 $b$ 的积分中把路径移到该中线，得
$$
 \boxed{\quad
        \|P_-(L)b\|
          \le \|a\|\int_{\mathbb R}|g(v+i\pi/2)|
                         e^{-\pi c_* L e^{-|v|}}dv
          \le C_N(1+L)^{-N}\quad(N>0).
        \quad}                                                      \tag{3}
$$
移线的两竖边由高斯衰减，末步用 $e^{-x}\le C_N x^{-N}$。此处只用一段有界的推进滞留，不要求所有实推进下的 $a$ 都在盘中。这也使 $U(s)b$ 及其各阶实导数对 $s$ 在紧段上按 $B_c^j$ 图范数连续，直接将平移高斯换成差并用 (2)–(3) 即可。

## 对实模时间微分

先取任意 $b\in\mathcal E_1$，按[前稿 (7)](laurent.md)选固定实节点并取 $M\ge 3$。记 $T_{M,c}(s)=\sum_{j=-M}^M e^{js} b_j^{[M]}(c)$。在任一固定紧段上，
$$
          Z_c(s)b=T_{M,c}(s)+O(c^{M+1}),\qquad
                      Z_c(s)=U_c(-s)U(s).
$$
在稍大的段上，两侧的各固定阶导数都有一致上盖。确实左边可逐次用 $B_c$ 及 $B$ 按乘积法则求导，全部费用已由 (2)–(3) 支付。对余项作任意固定阶 $k\ge1$ 微分后仍为 $o(c)$。例如以步长 $h=c^{(M+1)/(2k)}$ 用 $2k$ 个等距节点取 $k$ 阶差商，选权使对次数小于 $2k$ 的多项式精确。Taylor 积分余项给 $C_k h^k$，函数本身的误差付 $C_k c^{M+1}h^{-k}$。皆为 $o(c)$。

代入前稿 (7) 的强系数极限可得
$$
 \boxed{\quad
 \frac{\partial_s^k Z_c(s)b}{c}
       \longrightarrow i\big(e^s Q_-+(-1)^{k+1} e^{-s}Q_+\big)b
       \quad(k\ge1)
        \quad}                                                      \tag{4}
$$
在固定紧段强一致。特别地 $\partial_s Z_c(0)b=i(B-B_c)b$。

最后，$U(-s)Q_\pm U(s)=e^{\mp s}Q_\pm$。因此
$$
           Q_-B=(B-i)Q_-,\qquad Q_+B=(B+i)Q_+
$$
在 $\mathcal E_1$ 上成立，且作用后的向量均在所需 $B$ 幂域中。确实 $Q_\pm U(s)b$ 可由 Gaussian 图积分任意次求导，结合上述共轭即知 $U(s)Q_\pm b$ 强光滑。利用乘积 $U_c(-s)b=Z_c(s)U(-s)b$，在零点的第 $m$ 阶导数用 Leibniz 公式，只须 (4) 作用在 $B^j b$ 上。等价地其一阶曲率差恰为
$$
          i\big((e^s-1)Q_-+(1-e^{-s})Q_+\big)U(-s)b
             =i\int_0^s U(-v)(Q_-+Q_+)U(v-s)b\,dv .
$$
在零点求 $m$ 阶导数，积分两边的两份幂级数只需有限阶 Taylor，得 (1)。本稿没有得到任一 $m$ 时左端对 $c$ 的下一阶误差，也没有把强导数推广到未经推进磨光的全部局域输入。

主要版本为 Laurent 稿 `481db8e3fa2f`，对数时间窗 `1abc307342e2`。
