# 整数磁场下根角的幂和与非负级数

任意有限零场自由二体铁磁 Ising 图 $\Lambda$，键有限。采用 t13t [双流删图 (2)](../../20261211-conformal-locality/choice/magnetic/delete.md)及多变量 Lee–Yang。比较 09 端[删标主序](../../20261211-ising-c4-09/coefficient/deletion.md)，后者比较删去磁标后的归一余切平方谱。本稿比较增键前后**未归一的余弦平方谱**及其各阶幂和。不要求图规则或场均匀。

## 三个级数

令 $v_i\in\mathbb Z_{\ge0}$，$n=\sum_i v_i$。记
$$
  Z_G(h)=E_{0,G}e^{h\sigma(v)},\quad x=\operatorname{sech}^2 h,\quad
  m_i=E_{hv}\sigma_i,\quad Q_{ij}=E_{hv}\sigma_i\sigma_j,\quad
  \Gamma_{ij}=Q_{ij}-m_i m_j .
$$
对 $h>0$，有
$$
 \boxed{\quad
     \frac{m_i}{\tanh h}=\sum_{l\ge0} b_{i,l} x^l,\qquad
     Q_{ij}(+\infty)-Q_{ij}(h)=\sum_{l\ge1} c_{ij,l} x^l,\qquad
     \Gamma_{ij}(h)=\sum_{l\ge0} A_{ij,l}x^l .
       \quad}                                                        \tag{1}
$$
所有系数逐项非负。级数收敛半径严格超过一。$Q_{ij}(+\infty)$ 在支撑上钉正，其余站不加场。这里对矩阵 $A_l$ 只断言逐项非负。

$Z_G(\mathrm i y)$ 的正根在每个长 $\pi$ 的区间内重复出现。按重数取 $0<y_j<\pi/2$ 中的全部，置 $\rho_j=\cos^2 y_j$，端点 $\pi/2$ 不计。$n=0$ 时根表为空。对任意删站删键及减弱非负键的子图 $D$，用各自图与 $v$ 的限制计算，则
$$
 \boxed{\qquad
     \sum_j\rho_{j,G}^l\ge\sum_j \rho_{j,D}^l
                                   \quad(l=1,2,\ldots),\qquad
     \partial_{J_{ij}}\sum_j\rho_{j,G}^l = l c_{ij,l}.
      \qquad}                                                       \tag{2}
$$
允许增键从零开始，用右导数。未断言逐排名次序。特别是对正整数 $l$，角窗 $x\mapsto x^l$ 的响应给一次图上二点量。全实强度下的完全单调性可以由 (1) 取级数正和得到，也已有[双流删图稿](../../20261211-conformal-locality/choice/magnetic/delete.md)的直接证明。

## 根角分解

写 $z=e^{-2h}$，则 $Z_G(h)=e^{nh}p_G(z)$，其中 $p_G$ 是非负系数的互反多项式，次数为 $n$。全部根在单位圆周上，且 $p_G(1)=1$。也可从
$$
        Z_G(h)=(\cosh h)^n E_{0,G}\prod_i(1+\sigma_i\tanh h)^{v_i}
$$
看出除去 $(\cosh h)^n$ 后是 $x$ 的多项式。故
$$
 \frac{Z_G(h)}{(\cosh h)^n}
       =C_G\prod_j(1-\rho_{j,G} x),\qquad C_G>0,                     \tag{3}
$$
因为每一对不在 $-1$ 的共轭根对应同一 $x=1/\rho_j$。所有多项式在 $0\le x\le1$ 无零点。求任意站权导数也可直接在有限自旋表内展开，二点量和 $\Gamma$ 为 $x$ 的有理函数，分母仅用 (3) 右侧。磁化除 $\tanh h$ 后同样如此。

视 $m_i$ 为 $z$ 的有理函数，实系数，在单位圆盘内全纯且实部非负。确实连通分量上无磁场时恒为零，否则由多变量 Lee–Yang 的单站分式可得，参照 09 端[有限图输入](../../20261211-ising-c4-09/tube.md)。圆周上除有限点外取纯虚值，因整体翻号。于是在圆周上的极点均单纯，且每个的主部与
$$
                 a_\zeta\frac{\zeta+z}{\zeta-z},
                        \qquad a_\zeta>0,\quad|\zeta|=1,
$$
相同。这只需在极点向内的开半圆察看首项的实部。减完后剩余函数在闭圆盘上全纯，边界实部为零，在 $z=0$ 为实数，故恒零。把共轭对合并，若 $\zeta=e^{2\mathrm i y}$，则两项的平均核在实轴为
$$
          \frac{1-z^2}{1-2z\cos(2y)+z^2}
                 =\frac{\tanh h}{1-x\cos^2y}.
$$
$\zeta=-1$ 时也成立。故 $b_{i,l}$ 是 $[0,1)$ 上一枚非负测度的矩，总质量为钉正极限磁化。

## 从强场端逐项删除

因为 $\partial_{J_{ij}}\log Z_G=Q_{ij}(h)-Q_{ij}(0)$，(3) 给出 (2) 的导数恒等式。以下对所有图按 $l$ 归纳 $c_{ij,l}\ge0$。若全部 $c$ 至 $l-1$ 已非负，则通过删键逐笔积分，有 (2) 的第一项至同阶。删站时先将相接各键减到零，再删孤站。对 $v_i>1$ 的孤站，删去的各阶根角幂和自身非负，故也保持比较。于是对 $K$ 为任意站集、$D=G\setminus K$，
$$
 \frac{Z_D(h)^2}{Z_G(h)^2}
    =\frac{C_D^2}{C_G^2}\, x^{v(K)}
       \exp\left\{2\sum_{a\ge1}\frac{x^a}a
                  \left(\sum_j \rho_{j,G}^a-\sum_j\rho_{j,D}^a\right)\right\}.
                                                                    \tag{4}
$$
指数的内容至 $l-1$ 逐项非负。由[双流删图 (2)](../../20261211-conformal-locality/choice/magnetic/delete.md)，
$$
 -2x\partial_x Q_{ij}(h)
  = \sum_{k:v_k>0} v_k\sum_{(a,b)=(i,j),(j,i)}
     G_0(k,a)\,\mathbb E^{ka,\varnothing}
       \left[\frac{Z_{G\setminus K}(h)^2}{Z_G(h)^2}
                  \frac{m_{G\setminus K,b}(h)}{\tanh h}\right].
$$
$K$ 是带端完整分量，缺站磁化取零。因 $k\in K$，有 $v(K)\ge1$，故右侧的 $x^l$ 系数仅用 (4) 指数中至 $l-1$ 阶的符号及已证的 $b$ 符号。由此得 $c_{ij,l}\ge0$，包括起步的 $l=1$。最后
$$
       \Gamma_{ij}(h)=G_0(i,j)\,
              \mathbb E^{ij,\varnothing}
                    \left[Z_{G\setminus K}(h)^2/Z_G(h)^2\right]      \tag{5}
$$
和 (4) 给全部 $A_{ij,l}\ge0$，允许 $v(K)=0$。这完成 (1)–(2)。

## 最短路

若 $i,j$ 在同一连通分量，记 $d_v(i,j)$ 为正键路上所含**站权**之和的最小值，计入两端，同站只计一次则 $d_v(i,i)=v_i$。由 (4)–(5)，
$$
               \min\{l:A_{ij,l}>0\}=d_v(i,j).                        \tag{6}
$$
完整分量含连接两点的路。任意一条简单路都可在第一色沿路各边放一个单位、第二色取空且其它边全空实现。若两点相同，用两份空流。异分量时全部系数为零。对每格固定的非负整数权，有限自由盒的系数和在 $x=1$ 处至多一，故支撑有限时也可取原格耗尽的逐系数极限，$0<x<1$ 由共同几何尾及有限支撑分布极限识别。这里未把有限图的严格正下盖统一传至格距极限。
