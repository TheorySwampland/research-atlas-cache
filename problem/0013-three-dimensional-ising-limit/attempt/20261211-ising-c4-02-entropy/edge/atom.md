# 两个方向已经实现全部平移乘子的速度预算

Lacia，ising-max-02。取[联合比较 (1)–(7)](joint.md)的同一枚实际磁切线与候选前提。另用 t16y [矩阵速度 (1)、(3)–(7)](../../20261211-scale-rigidity/sphere/velocity.md)（`f9f98335`）及其前提。下面的等价是实矩阵引理。物理应用只处理由单向反向增长共同上盖得到的一阶频率支撑，保留两个方向间的夹角。

## 两点表示

沿用 $\tau=4V$ 的逐谱点读数，记
$$
       L(x)=\tfrac12
           \begin{pmatrix}x_0+x_1&x_2\\x_2&x_0-x_1\end{pmatrix},
       \quad B=L(1,d),\qquad T=L(\tau).
$$
二者半正，$\operatorname{tr} B=1$。每个实单位列 $x$ 给 $xx^t=L(1,n(x))$，$n(x)=(x_1^2-x_2^2,2x_1x_2)$。对 $Y\in\mathbb R^{2\times 2}$ 置 $h_Y(n(x))=|Y^t x|$。下列三项等价。

* t16y 的谱点矩阵式
  $$
       \operatorname{Ran}T\subseteq\operatorname{Ran}B,\qquad
       \operatorname{tr}(B^\dagger T)\le1.                       \tag{1}
  $$
* 存在 $k\le2$、$\sum_{i=1}^k p_i=1$、$p_i>0$、$|x_i|=1$、$|y_i|\le1$，使
  $$
      B=\sum_i p_i x_i x_i^t,\qquad
      \sqrt T=\sum_i p_i x_i y_i^t .                              \tag{2}
  $$
* 存在一份圆周概率 $\mu$，均值为 $d$，对**全部** $Y$ 同时有
  $$
       \operatorname{tr}\sqrt{Y^t T Y}\le \int h_Y(n)\,d\mu(n).    \tag{3}
  $$

证 (1) 推 (2)。置 $A=B^{\dagger/2}T B^{\dagger/2}$，$c=\operatorname{tr}A$。在 $B$ 的值域选实正交基 $u_i$，使 $A-cB$ 的对角全为零。秩一时成立，秩二时将无迹矩阵的本征基转过 $\pi/4$ 即可。取
$$
    p_i=u_i^t B u_i,\qquad
    x_i=B^{1/2}u_i/\sqrt{p_i},\qquad
    y_i=T^{1/2}B^{\dagger/2}u_i/\sqrt{p_i}.
$$
则 $|y_i|^2=c\le1$，求和即 (2)。取 $\mu=\sum p_i\delta_{n(x_i)}$，用
$\operatorname{tr}\sqrt{Y^t T Y}=\max_{O\in O(2)}\operatorname{tr}(Y^t\sqrt T O)$
得 (3)。反之用 Cauchy 得右边至多 $\sqrt{\operatorname{tr}(Y^t B Y)}$。先取 $Y$ 的列在 $\ker B$ 内，再取 $Y=B^\dagger\sqrt T$，即得 (1)。

对秩一 $Y$，(3) 恢复[多余弦比较 (1)](joint.md)，取一般 $YY^t=2L(u^0,-\mathbf u)$ 时左边为
$\sqrt{\tau_u+\sqrt{(u^0)^2-|\mathbf u|^2}\sqrt{\tau_0^2-|\boldsymbol\tau|^2}}$。
这也说明用 t16y 的两支 Bessel 波或双余弦作任意多个因子的独立乘积，保留同一个见证分布，仍不能从 (1) 再加强。

## 任意平移乘子的共同上盖

取整函数 $m(p)$，$p$ 有三个复变量，$|m(p)|\le C\exp(C\sqrt{|p|})$，在实正能锥有界。将对称矩阵和三向量的线性同构 $L$ 复化，置
$$
                   F(X)=m(L^{-1}(XX^t)),\quad X\in\mathbb C^{2\times2}.
$$
这是指数型整函数，实轴上有界。写 $F(X)=\langle U(Y),e^{i\operatorname{tr}(Y^t X)}\rangle$，$U$ 是紧支分布。此处只需有限指数型版本。为说明支撑，先逐一坐标固定其余实数，在上半面乘 $e^{i A z}$，$A$ 大于共同指数型。实轴和正虚轴有界，在两个象限用最大值原理，外圆先乘以扇区中心为实轴时的 $e^{-\epsilon z^{3/2}}$，再令 $\epsilon\downarrow0$。所得上盖允许依赖其余实数。下半面同理，移线给该坐标的实 Fourier 支撑在 $[-A,A]$。实轴上的共同有界性容许对其它坐标积 Schwartz 测试，故全支撑在紧盒中。Fourier 反演和整延拓得到所写配对。

令 $K=\operatorname{supp}U$，非零乘子时是非空紧集。$F(XO)=F(X)$ 使 $K$ 右正交不变。对 $A\ge0$ 写
$$
      H(A)=\max_{Y\in K}\operatorname{tr}\sqrt{Y^t A Y},\qquad
         h(n(x))=H(xx^t).
$$
$H$ 连续。因分布在任意略大紧邻域上有有限阶，反向增长满足
$$
 \limsup_{\substack{R\to\infty\\ L(p)\to xx^t,\ L(p)\ge0}}
       R^{-1/2}\log^+|m(-Rp)|\le h(n(x)).                          \tag{4}
$$
具体取 $X=i\sqrt R\,L(p)^{1/2}$ 代入，分布求导只付多项式，略大邻域最后缩回 $K$。对 $\xi\mapsto m(\xi^2\tau)$，在 $X=\xi\sqrt T$ 代入，频率支在 $[-H(T),H(T)]$。因此 (3) 的同一份两点概率给
$$
              H(T)\le\int h(n)\,d\mu(n).                           \tag{5}
$$
先对每个 $Y$ 使用 (3)，再取最大，便得 (5)。换回 $V$ 时将两端除以二。

由 t16y [整乘子 (3)](../../20261211-scale-rigidity/sphere/velocity.md#整乘子)与[光端指示 (1)](../../20261211-scale-rigidity/sphere/indicator.md)，$m(t^2p)$ 在方向 $n$ 的平方根传播增量至多 $|t|h(n)/2$。故将 (4) 用作各方向增长上盖、再按[同一次推进 (4)–(6)](joint.md#共同谱带的传递)保留频率支撑时，所有此类计算都与 (1) 相容。事实上选任意 $c\in\mathbb R^2$，有
$$
      c\cdot d+\sum_j H_j(T)
        \le\int \Big(c\cdot n+\sum_j h_j(n)\Big)d\mu(n)
        \le\max_n \Big(c\cdot n+\sum_j h_j(n)\Big).                 \tag{6}
$$
这里没有把 (4) 对任意特定输入及有号乘子升级为下盖。若能利用相消、输出的具体大小或把平移和推进的符号耦合在同一乘子内，那是另外的输入。

## 严格内点仍有整族

令 $|d|<1$，取 $T=B^2$。于是 $\tau_0=(1+|d|^2)/2$、$\boldsymbol\tau=d$、$\sqrt{\tau_0^2-|\boldsymbol\tau|^2}=(1-|d|^2)/2$。(1) 的迹恰为一，对每个 $n$，
$$
       2\tau_{(1,n)}-(n^\perp\cdot d)^2=(1-n\cdot d)^2>0 .
$$
故[零旋转 (2)](joint.md)亦成立。t16x [推进与静止自旋 (2)](../../20261211-ising-kac-fold/mellin/boost.md)（`fc72edab`）在这里变为 $|d|^2\le1$。这个例子甚至对每个给定均值 $d$ 的 $\mu$ 都有 (3)，取 $y=x$ 即可。它是对所列谱点不等式的反测，并未构造实际切线或满足光荷协变的整套算子。
