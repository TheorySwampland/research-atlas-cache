# 固定的单柱接线足以作全格距检验

本页把[离轴软源](tube.md)和[稀疏硬钉](pin.md)简化为**同一张确定几何的普通放大**。字母的位置、形状、点数规则和截断长度均不使用方差或任何未知指数。一个方向的正部平均是否消失仍待证明。

采用[柱源稿](tube.md)中的零场与分离点候选输入，特别是 t13t [固定阶分离核的解析性](../../20261211-conformal-locality/stress/kernel.md)、t13s [固定硬钉](../../20261211-tangent-uniqueness/box/fixed.md)、[接线稿的子列传递](../../20261211-tangent-uniqueness/field/wired.md#子列传递)、[有号投影 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)、[短对估计 (3)](../../20261211-tangent-uniqueness/defect/thermal-slope.md)和 t13v [硬钉磁荷 (1)–(2)](../../20261211-ising-kac-fold/extremal/capacity.md)。上游均未在这里独立核验。原格为最近邻、单位耦合、精确临界、零场、无限体积自由态。接线是该态上的条件观测。

## 单个固定外点

设 $D=B_{1/8}(e_2)$ 是最大范数开盒。取字母表 $\mathcal D$ 为其中所有**有限枚同尺寸**、两两有正距、轴平行、顶点有理的闭立方并，再加空集。每个字母内部各块等大，不同字母的边长可不同。以 $P\to X$ 表 $P\to\infty$ 且方差一格场趋于实际切线 $X$。固定一枚非空字母 $A$，令
$$
      r_X(A)=\lim_{P\to X}
         u_P E_\nu[\sigma_0\mid \sigma|_{P A\cap\mathbb Z^3}=+] .
$$
这里 $u_P$ 只在证明中使用。由上述子列传递，取整不影响固定字母的极限，且该值严格正。固定的其它分离位置、有限个互离字母同时钉正时也有极限。

**引理。** 对任意两枚不同的方差一切线 $X,Y$，有非空字母 $A,B$ 使
$$
                      r_X(A)r_Y(B)\ne r_X(B)r_Y(A).
 \tag{1}
$$
因此不必改变外点，也不必把字母放到与外点相距趋于无穷的两边。

### 小立方的容斥

取互异有理点 $x_1,\ldots,x_n\in D$，在各点放边长 $s$ 的小立方 $B_i$，$s>0$ 有理且充分小。写 $A_I=\bigcup_{i\in I}B_i$，$r_X(\varnothing)=0$。令 $c_X(s)$ 为单枚这样的全正立方的远端磁荷，按 t13v 的单位，$c_X(s)\asymp (u_P g_{Ps})^{-1}$ 沿给出 $X$ 的列取上下极限，特别 $c_X(s)\to0$。则
$$
      \sum_{I\subset[n]}(-1)^{n-|I|}r_X(A_I)
       = c_X(s)^n\left[\kappa_X(0,x_1,\ldots,x_n)+o(1)\right],
                         \qquad s\downarrow0.
 \tag{2}
$$

核对 (2)。在格上令 $W_i$ 为 $P B_i$ 的全正事件除以其概率，$F_i=W_i-1$，$Z_i=u_P\sigma_{\lfloor P x_i\rfloor}$，$Z_0=u_P\sigma_0$。给全部 $x_i$ 及原点各留一个固定物理半径、彼此分离的立方缓冲，给定全部缓冲以外的站。由最近邻性，内部独立。记条件均值为 $E_\partial$。有号投影给
$$
     E_\partial F_i
       = c_{i,P}(s) E_\partial Z_i
                  +O\!\left(c_{i,P}(s)\,s^\eta\right),\qquad
          c_{i,P}(s)=\ell(W_i)/u_P .
$$
这是因为 $E|F_i|\le2$，误差中的磁幂比不超过 $C g_P/g_{Ps}\lesssim c_{i,P}(s)$。常数可依赖固定的分离点组。各 $E_\partial Z_i$ 与 $E_\partial Z_0$ 均一致有界，来自正负边界一臂。对固定 $s$，$c_{i,P}(s)\to c_X(s)$。

故 $E\prod_{i\in J} F_i$ 及 $E[Z_0\prod_{i\in J}F_i]$ 的相应格极限都等于 $c_X(s)^{|J|}$ 乘以同组磁矩加 $O(s^\eta)$ 的误差，后者也在括号内。若不先选硬钉概率比的极限，只须对这些有限多个有界数同时再抽子列，以上误差估计仍成立。$J=\varnothing$ 的两项恰为一和零。

将
$$
      \frac{E[Z_0\prod_{i\in I}(1+F_i)]}
           {E[\prod_{i\in I}(1+F_i)]}
$$
的分母倒数在常数项一处展开到 $n$ 阶。每个非空子组贡献的次数至少为其点数。对 $I$ 容斥后，仅保留覆盖全部 $n$ 个指标的项，故小于 $n$ 阶的项消失，恰为 $n$ 阶时每个指标只出现一次。这时系数正是
$$
      [t_1\cdots t_n]\,
      \frac{E[X(0)\prod_i(1+t_i X(x_i))]}
           {E[\prod_i(1+t_i X(x_i))]},
$$
用形式系数及分离点矩解释，是 $\kappa_X(0,x_1,\ldots,x_n)$。误差在除去 $c_X(s)^n$ 后至多为 $O(s^\eta+c_X(s))$，得 (2)。

### 比例的消去

反设 $r_X=c\,r_Y$ 对全部字母成立。式 (2) 取 $n=1$，比较不同位置，得 $K_X/K_Y$ 在 $D$ 上恒定。由解析性在所有非零差向量上恒定，方差一消去该常数，且 $c_X(s)/c_Y(s)\to c$。再取所有 $n$ 得
$$
   \kappa_X(0,x_1,\ldots,x_n)=
                      c^{1-n}\kappa_Y(0,x_1,\ldots,x_n).
 \tag{3}
$$
先在 $D$ 内，再由分离点连续性、实解析性和有序互异构形空间连通性推广到全空间。

取 $n=3$，令 $x_2\to x_1$，其余位置固定分离。由[短对估计 (3)](../../20261211-tangent-uniqueness/defect/thermal-slope.md)，普通四点减掉 $K(x_1-x_2)K(x_3)$ 趋于零。两层的四阶累积量均趋于
$$
                     -2 K(x_1)K(x_1-x_3)<0 .
$$
故 $c=1$。由 (3)、平移、Wick 可积及矩确定性，$X,Y$ 同律，与假设矛盾。这证明 (1)。

## 一张不依赖格宽的几何

把 $\mathcal D$ 用作[柱源稿的字母表](tube.md#一套固定图样)。固定一个非空首字母，随后连接 $w_{1+v_2(m)}$，$m\ge1$，其中 $w_j$ 遍历全部非空有限字且字长不超过 $j$。记所得字母为 $D_1,D_2,\ldots$。定义
$$
        \mathcal W=\bigcup_{j\ge1}(j e_1+D_j),\qquad
        \mathcal W_N=\bigcup_{1\le j\le N}(j e_1+D_j).
$$
几何与模型的未知常数无关。取 $P\in\mathbb N$。将 $P\mathcal W_N\cap\mathbb Z^3$ 的所有站收缩到同一枚自由站 $g$。令
$$
      \pi_{P,N}(n)=\Pr(Pn e_1\longleftrightarrow g),
             \qquad v_{P,N}(n)=\frac{\pi_{P,N}(n)}{\pi_{P,N}(0)} .
$$
FK 表述与全正条件均值的等式见[稀疏硬钉稿](pin.md)。只对足够大的 $P$ 使用比值。还可用 $N=\infty$，按前缀单调极限定义每个 $\pi_{P,\infty}(n)$。

### 柱上截断

轴点 $ne_1$ 处删去所有 $|j-n|\ge L$ 的字母，对 $u_P\pi_{P,N}(n)$ 的影响至多
$$
                          C L^{1-2a},\qquad a>1/2 .
 \tag{4}
$$
确实由 GHS，每次删一枚的损失不超过该枚单独造成的磁化，且可用一整枚固定盒 $\overline D$ 替代此字母作上盖。对 $l=|j-n|$ 充分大，令 $W$ 为整盒全正事件除以概率。在两处各留半径 $lP/4$ 的互离缓冲，给定缓冲以外。由[相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)有 $|E_\partial W-1|\lesssim g_{lP}/g_P$，而 $|E_\partial\sigma_{Pn e_1}|\lesssim g_{lP}$。条件独立给 $u_P E[W\sigma_{Pn e_1}]\lesssim (g_{lP}/g_P)^2\lesssim l^{-2a}$。求和即得 (4)。所有轴点与所有硬钉保持固定正物理距离，故全正边界一臂给 $u_P\pi_{P,N}(n)\lesssim1$。原点的下盖由首字母、子列收敛和紧性给出。

## 等价的轴向平均量

令 $P=R,Q=kR$，$N=R$ 或 $\infty$，两层取相同截断。只比较
$$
      D_n=v_{P,N}(n)v_{Q,N}(n+1)-v_{Q,N}(n)v_{P,N}(n+1).
$$
则
$$
 \boxed{\quad
   \text{C}\quad\Longleftrightarrow\quad
   \liminf_{R\to\infty}\limsup_{k\to\infty}
       \min_{\epsilon=\pm1}
          \frac1R\sum_{1\le n<R}(\epsilon D_n)_+=0 .
 \quad}
 \tag{5}
$$

若场律相距至少 $\delta>0$，则在所有充分大的 $R$ 上，至少 $c_\delta R$ 个 $D_n$ 可依次选出，符号交替且绝对值至少 $c_\delta$。沿任意违反列抽出异律切线。取 (1) 的两枚字母 $A,B$，用 (4) 选充分大的固定 $L$，再照[柱源稿的三字形](tube.md#正负变化的次数)反复使用
$$
                  \varnothing^L A\varnothing^{L-1}
                          B\varnothing^{L-1} A\varnothing^L .
$$
三处读数由 (4) 逼近孤立字母。各层在三处之间的分母下盖只需保留第一枚 $A$，由有限个轴点的正极限给出。两次望远镜分别给正负方向的固定余量。正下密度与子列的统一性同所引证明。这样即得 (5) 由右向左的含义，包括全部实格距的量词。

反向要留意字母的几何复杂度无共同上界，不能在全轴直接取一致的有限字母逼近。先用 (4) 保留固定长度 $2L-1$ 的邻段。在前 $M$ 个连接块中，编号 $j>J$ 的字贡献的字母数至多
$$
           \sum_{j>J} j\left\lfloor M/2^{j-1}\right\rfloor
                           \lesssim M(J+1)2^{-J}.
$$
因每个连接块至少一枚字母，在前 $R+L$ 个位置中取 $M=R+L$ 即为上盖。连同其 $L$ 邻域，异常点上密度为 $O(L(J+1)2^{-J})$。其它点只涉及固定有限种局部几何，由 C 和固定硬钉极限，两层 $u_P\pi_{P,N}(n)$ 与 $u_Q\pi_{Q,N}(n)$ 在这组截断图样上差一致趋零。在原点也先截断，再用有限前缀传递，且分母有共同正下盖。由统一上盖先送格宽、再送 $J\to\infty$、最后 $L\to\infty$，得平均绝对值趋零，证明 (5)。

这个判据保留同一外形和一侧全正接线。它仍要求比较不同放大尺度上的接线概率；单层的正关联和远尾可和没有给出 (5) 右侧。
