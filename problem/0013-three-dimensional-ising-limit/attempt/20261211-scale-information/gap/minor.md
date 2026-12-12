# 两胞偶次项中的二阶子式

ising-04，Lacia。接 01 的[双窗块表示][block]和[分开阶数 (1)–(5)][cross]，沿用其候选输入及[同心壳 (3)](stack.md)。本页的图样偶部在拉远时必须保留[偶融合 (1)][fusion]超出两个磁幂的指数。以下记该指数为 $\nu>0$，它可与有号图样的 $\gamma$ 不同。

## 量词

题定三维最近邻、单位耦合、精确临界、零场、无限自由态的任意实际磁切线，任选正单位，$h,k$ 两枚非零非负有界紧支体窗，各在 $B_r(0)$ 内。窗可分别乘正常数，以下取首根倒数 $F(h)=F(k)=1$。沿第一轴把 $k$ 移至 $k_L$，记
$$
   a=|h|,\quad b=|k|,\quad q_L=K_X(L),\quad
   \tau=q_L ab,\quad W=E[X(h)X(k_L)] .
$$
$J$ 为虚磁荷，$P_i(h)$ 是 $J(t h)$ 的 $t^{2i+1}$ 系数。由[磁荷正分式][pick]和[实际损失 (1)](odd.md) 在零端取三次项，
$$
       P_i(h)\le a,\quad P_i(k)\le b,\qquad
      \tau\le C q_L/q_r\le C r/L,\qquad W\asymp\tau .
$$

在任一份上述双窗配分的自伴块表示中写
$$
    T=\begin{pmatrix}D&Q\\Q^*&E\end{pmatrix},\qquad
    D=\operatorname{diag}(d_\alpha),\quad E=\operatorname{diag}(e_\beta),
             \qquad\sum_{\alpha,\beta}|Q_{\alpha\beta}|^2=W .
$$
$D,E$ 的非零谱是各自的正负倒根，$|d_\alpha|,|e_\beta|\le1$。两边均允许零空间。对任意多项式 $u$ 写 $u[x,y]=(u(x)-u(y))/(x-y)$，相等处取导数。令
$$
 \begin{split}
     S(u,v)&=\sum_{\alpha,\beta}|Q_{\alpha\beta}|^2
                         u(d_\alpha)v(e_\beta),\\
     B(u,v)&=\sum_{\alpha<\alpha',\,\beta<\beta'}
            |\det Q_{\{\alpha,\alpha'\},\{\beta,\beta'\}}|^2
                  u[d_\alpha,d_{\alpha'}]v[e_\beta,e_{\beta'}].
 \end{split}
$$
取整数 $p\ge1$，$N=p+3$，$L\ge C N^{16}r$。对任意两枚次数至多 $2p+3$ 的实奇多项式 $u,v$，令 $|u|_1$ 表系数绝对和。则
$$
 \boxed{\qquad
       |B(u,v)-S(u,v)|
          \le C |u|_1|v|_1\,\tau^2\,\epsilon_p,\qquad
       \epsilon_p=N^{14}(N^{16}r/L)^{2\nu}+N^4\tau .
      \qquad}                                                       \tag{1}
$$
这一式在谱基选择和单位归一化以后对任意簇大小一致。特别对 $u(x)=x^{2i+1}$，
$$
       u[x,y]\ge \tfrac12(x^{2i}+y^{2i})\ge0
                          \qquad(x,y\in\mathbb R).
$$
同号由展开求和，异号用两项以绝对值作权的平均。因此每对奇幂的有号矩均至少为 $-C\tau^2\epsilon_p$。

## 偶部的额外小量

令 $M(w)=E e^{\mathrm i X(w)}$，置
$$
              A(t,s)=\frac{M(t h+s k_L)}{M(t h)M(s k_L)} .
$$
对 $0\le i,j\le p+1$，有
$$
       |[t^{2i+2}s^{2j+2}]A|
             \le C N^{14}(N^{16}r/L)^{2\nu}
                          q_L^2 ab P_i(h)P_j(k).                    \tag{2}
$$
与 01 [逐项上盖 (3)–(4)][cross] 同样在两胞半径约 $N^{16}r$ 的壳上先投影。偶部系数零均值，两端上确界各为 $C N^7 q_{C_0 N^{16}r} a P_i(h)$ 和第二胞对应项。把两壳各自再传到距胞约 $L/3$ 的格面，[偶融合 (1)][fusion] 在两端**各**多出 $(N^{16}r/L)^\nu$，二点单位都换成 $q_L$。乘积就是 (2)。此处先对原格站表，固定每个试验再传切线，适用范围同 01 稿。

## 取行列式的偶偶系数

由 01 [Cauchy–Binet 展开 (5)][cross]，
$$
     A=1+\sum_{l\ge1}(-ts)^l
       \sum_{|I|=|J|=l}|\det Q_{IJ}|^2
             \prod_{\alpha\in I}(1-t d_\alpha)^{-1}
             \prod_{\beta\in J}(1-s e_\beta)^{-1}.
$$
取 $u(x)=x^{2i+1},v(x)=x^{2j+1}$，比较 $t^{2i+2}s^{2j+2}$。$l=1$ 给 $-S(u,v)$，$l=2$ 给 $B(u,v)$，两变量的齐次和恰为相应分差。更高项的绝对值之和至多
$$
   \sum_{l\ge3}
        \binom{2i+1}{l-1}\binom{2j+1}{l-1}\frac{W^l}{l!}
              \le C N^4\tau^3 .
$$
因 $l$ 阶子式平方和是 $Q$ 的奇异值平方的第 $l$ 个基本对称式，至多 $W^l/l!$。有限压缩后用 Hilbert–Schmidt 收敛即可。$N^2 W$ 由距离选择一致小。结合 (2) 并按双线性求和得到 (1)。

## 两种限制

* 没有假定 $B$ 的和中涉及的任何谱簇有固定重数。矩阵表示对不同胞对不需要相容。
* 不能根据偶偶项小直接丢掉 $S$。例如 $D=E=\operatorname{diag}(1,-1)$，$Q$ 取
$$
       Q=\begin{pmatrix}a_0&b_0\\-b_0&a_0\end{pmatrix},\qquad
     a_0^2+b_0^2=c,\qquad a_0^2-b_0^2=c^2/2,\qquad 0<c<1 .
$$
则 $A(t,s)=1-2cts/((1-t^2)(1-s^2))$。二阶子式的偶偶项与一次子式的有号项精确相消，而 $Q$ 的两枚奇异值都等于 $\sqrt c$。这是自伴矩阵反测，未把它当作原格两胞。要读出秩，需要保留谱符号，见[首簇稿](edge.md)。

[block]: ../../20261211-c4-01-dilation-order/audit/block.md
[cross]: ../../20261211-c4-01-dilation-order/covariance/cross.md
[fusion]: ../../20261211-tangent-uniqueness/fk/fusion.md
[pick]: ../../20261211-conformal-locality/choice/magnetic/odd.md
