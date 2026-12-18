# 只在分块的有限阶不动点上检验互易性

接[线性谱](rigidity-spectrum.md)与[反对称差](rigidity-curl.md)。(1)–(5) 给出无漂移的一项充分条件。它只涉及有限阶不动点处的**一次**分块微分，不要求在整个邻域中构造另一个流，也不要求各个阶数之间的选择相容。下文未从原格验证 (3)。

## 有限阶固定的准确含义

取解析图表 $T$，原点固定。$A=DT(0)$ 的单位圆广义空间 $U$ 有限维，且 $A|_U=1$。令 $V$ 为不含该谱的闭不变补空间，$P$ 投向 $U$，$i$ 为包含。沿用[反对称差稿 (10)](rigidity-curl.md)，有解析图 $z(x)$ 及有限维 $f$，满足 $Pz(x)=x$，并且

$$
 (T-1)(z(x))=i f(x),\qquad
            (DT(z(x))-1)J(x)=iDf(x),\qquad J=Dz .                 \tag{1}
$$

特别 $J(0)=i$，$f(0)=Df(0)=0$。若 $m=\dim U>0$，令

$$
   R=\mathbb R\{x_1,\ldots,x_m\},\quad \mathfrak m=(x_1,\ldots,x_m),
       \quad I=(f_1,\ldots,f_m),\quad
                R_n=R/(I+\mathfrak m^n),\quad n\ge1 .              \tag{2}
$$

在有限维实代数 $R_n$ 中，$\bar z$ 严格满足 $T(\bar z)=\bar z$。任何取值在实有限维局部代数、常数项为零且极大理想的 $n$ 次幂为零的固定点都由此得到。确实先给 $x=Pz$，再按极大理想逐次幂用 $A|_V-1$ 的可逆性解出补空间坐标，唯一解是 $\psi(x)=z(x)-ix$，剩余条件恰是 $f(x)=0$。

以下 $J,Df,DT$ 一律先作解析微分再取商。不能在 $R_n$ 上对零元 $\bar f$ 求导来宣称 $\overline{Df}=0$。例如 $f(x)=x^2$、$n=2$ 时，$\bar f=0$ 而 $\overline{Df}=2\bar x\ne0$。

## 一个分块步骤的判据

对每个 $n$ 令 $A_n=DT(\bar z)$。输入一份 $R_n$ 线性读出 $L_n$，值域是 $R_n^m$，及同环 $m$ 阶矩阵 $B_n,H_n$，满足

$$
 \boxed{\quad L_n A_n=B_n L_n,\qquad H_n=H_n^{\mathsf T},
               \qquad H_n B_n=B_n^{\mathsf T}H_n .\quad}             \tag{3}
$$

只要求 $L_n i$ 的常数项可逆、$H_n$ 的常数项正定。此时 $B_n$ 常数项自动为恒等。$R_n$ 上不谈正数大小。

令 $C_n=L_n\bar J$，$D_n=L_n i$，它们常数项相同。由 (1) 有

$$
    (B_n-1)C_n=D_n\overline{Df},\qquad
                     G_n=C_n^{\mathsf T} H_n D_n .                  \tag{4}
$$

于是 $G_n\overline{Df}=C_n^{\mathsf T}H_n(B_n-1)C_n$ 对称。$G_n$ 常数项正定。下一节证明存在实解析矩阵 $G$，其常数项正定且

$$
                      G Df-(G Df)^{\mathsf T}\in I^{m\times m}.     \tag{5}
$$

各分量按 $f_j$ 展开并在小球内对解析系数取上界，正是[反对称差 (1)](rigidity-curl.md)。由该页即可得到局部长度。此处只需对任意大的 $n$ 建立 (3)。

同样可以用方向的**嵌入** $M_n$ 代替读出，假设 $A_n M_n=M_n B_n$ 且 $M_n(0)$ 同构到 $iU$。用 $M_n$ 和 $V$ 作列分解，$A_n$ 写作

$$
                      \begin{pmatrix}B_n&C\\0&D\end{pmatrix}.
$$

$D$ 常数项为 $A|_V$。解 $B_n X-XD=C$，常数阶算子 $X\mapsto X(1-A|_V)$ 可逆，按极大理想逐阶解即可。于是 $L_n=(1,X)$ 满足 (3) 的首式及可逆条件。若另有满足后两式的 $H_n$，已经足够。

## 线性方程的解析提升

令 $\mathcal S$ 为 $R$ 上的反对称矩阵空间，$\ell(G)=G Df-(G Df)^{\mathsf T}$。设

$$
       \mathcal M=\ell(\mathfrak m R^{m\times m})+I\mathcal S.
$$

可作第 $n$ 阶常数项的实对称矩阵恰为

$$
   U_n=\{g\in\operatorname{Sym}_m(\mathbb R):
                      \ell(g)\in\mathcal M+\mathfrak m^n\mathcal S\}.
$$

这是一列递减的有限维实线性子空间，故最终相同。由 (4)，每个空间都有正定元素。取最终空间中的一枚正定 $g$，则 $\ell(g)$ 在所有 $\mathcal M+\mathfrak m^n\mathcal S$ 中，故在 $\mathcal M$ 中。从 $g$ 减去相应非常数部分即得 (5)。这只用线性方程组的闭性，可用 [Krull 交定理](https://stacks.math.columbia.edu/tag/00IP)。给出不用解析环 Noether 性的直接证明。

将 $\mathcal S$ 写成 $R^k$。对非零向量级数，在单项 $x^\alpha e_j$ 上先按总次，再按字典序，再按分量排序，取最小项。$\mathcal M$ 的首单项集对各分量向上封闭，即同分量再乘任一单项式仍在集合中。它由有限多个单项生成。否则有无穷多个两两不可比的极小指数，但对无穷个自然数向量可依次在每个坐标选取不减的无穷子列。对每个极小首单项 $p_i$ 取 $h_i=p_i+u_i\in\mathcal M$。

取正数权 $w=(w_1,\ldots,w_m)$ 足够靠近 $(1,\ldots,1)$，再取各分量小正权 $\sigma_j$，使 $p_i$ 的权 $\alpha\cdot w+\sigma_j$ 严格小于 $u_i$ 所有项的权。确实，有限多个同阶比较可由依次减小的字典序扰动实现，取总扰动足够小可保留到最大首项次数加一的总次比较，更高总次由正权下界保证。令 $0<t<1$，单项范数为 $t^{\alpha\cdot w+\sigma_j}$，系数用绝对和得到 Banach 范数。$t$ 充分小时全部 $h_i$ 和给定待判别向量 $v$ 绝对收敛，并有 $\|u_i\|\le\|p_i\|/2$。

将所有单项分成互不相交的区，落在多个 $p_i$ 倍数集的按最小编号归属，未覆盖的为余区。令 $Q_i$ 取第 $i$ 区并除以 $p_i$ 得标量级数，$Q_*$ 取余区。则 $K(v)=\sum_i u_i Q_i v$ 满足 $\|K\|\le1/2$。解 $(1+K)y=v$ 得

$$
                     v=\sum_i h_i Q_i y + Q_*y .
$$

$Q_i y$ 是收敛实级数。若 $v\in\bigcap_n(\mathcal M+\mathfrak m^nR^k)$，余项 $Q_* y$ 也属于此交。若它非零，取 $n$ 大于它的首项总次，便有 $\mathcal M$ 中向量与其首单项相同，和余区定义冲突。故余项为零，证明所需闭性。

## 两处分离的检验

说明 (3) 中的对称性可以如何取得。把两处独立读数置于 $S^3$ 的南北极 $p,q$。假定在有限阶固定点上，它们按 $R_n^m$ 标记，有二点矩阵 $H_n$，常数项为正定的标量初级二点矩阵。交换两极的球面等距变换与两次插入交换给出对称性。若保持这两极的伸缩在两处的标签变换分别为 $B_n,B_n^{-1}$，且二点配对不变，则

$$
                  H_n=B_n^{\mathsf T}H_n B_n^{-1}
        \quad\Longrightarrow\quad H_n B_n=B_n^{\mathsf T}H_n .
$$

两极的局部长度因子互逆，故两个标量密度的体积因子恰相消。只需分离二点，不需求整个球上的二阶积分或有限部分。这里的假设既包括该配对的存在，也包括其标签变换和分块读出 $L_n$ 相容。仅凭原点 $X$ 一枚场的反演对称性只能得到 $n=1$ 的检验。即使对所有实不动点都知道此对称性，也未证明 (3)。

还能把旧[有限阶共轭](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)的输入精确减到所需部分。假定源映射 $q(g)$ 有 $q(0)=0$，$Dq(0)$ 同构到 $iU$，源一步为 $B(g)$，$DB(0)=1$。在 $R_n$ 中令 $g$ 由 $Pq(g)=\bar x$ 决定。**只要在该 $g$ 处**有

$$
  q(g)=\bar z,\qquad B(g)=g,\qquad
                   A_n Dq(g)=Dq(g)DB(g),                           \tag{6}
$$

就能用 $M_n=Dq(g)$，$B_n=DB(g)$。这允许只多保留一枚来自独立变分的标记。若先有 $T(q(g))=q(B(g))$ 到 $n$ 阶，也确实给 (6)。为核对，改坐标 $u=Pq(g)$，令 $q(g)=iu+\eta(u)$，$Pq(B(g))=u+b(u)$。记 $Y=\eta-\psi$，$F=T-1$，$\Delta F$ 表从 $z$ 到 $z+Y$ 的平均导数，$\Delta\eta$ 同理从 $u$ 到 $u+b$。由共轭等式的补空间和中心分量，

$$
 (1-iP)\Delta F\,Y=\Delta\eta\, b,\qquad f+P\Delta F\,Y=b .
$$

第一式左侧在 $V$ 上的系数常数项可逆，故 $Y=Rb$，且 $R(0)=0$。于是 $f=(1-P\Delta F R)b$，右侧矩阵可逆，故 $b=0,\ Y=0$ 在 $R_n$ 中成立。共轭等式先微分再取商，正得 (6) 末式。

## 缺口

该判据把分块非线性问题限制在每个有限阶固定点的一次动力学。对于实际临界 Ising 图表，尚需在这些有限维局部代数上构造 (3) 的读出和配对，或证明 (6) 和上述二点变换律。有限阶可检验性没有自动给出全部阶的检验。
