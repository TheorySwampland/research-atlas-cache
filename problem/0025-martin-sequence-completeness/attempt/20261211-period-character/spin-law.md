# 第三条边的二值抽样与二阶矩

沿用[行列式投影](side.md)的 $R_{31},R_{35}$，两者均已除以 $(r!)^{10}$。这里将两边写成**同一概率空间上的两个随机变量**。证明它们的全部二阶矩相等，给出所需的三个有限差分证书。未证明分布相同。

## 概率空间

设 $N=2r$，$A,B$ 为两个不交的 $r$ 元集，在 $A\cup B$ 上取两个各有 $r$ 个正号的向量 $X,Y\in\{-1,1\}^N$。用集合运算时，向量指其正号位置集。每对的概率正比于

$$
  S_r(|A\cap X\cap Y|,|A\cap X^c\cap Y^c|).
$$

$S_r$ 见[两点公式](wick.md)式 (4)。记总权为 $L$。按 $i=|A\cap X|,j=|A\cap Y|$ 分组，由[有向根公式](root.md)式 (13)–(14)，

$$
 L=\sum_{i,j}\binom ri^2\binom rj^2
 \binom{i+j}i\binom{2r-i-j}{r-i}
 =M(K_5^{[r]})/(r!)^4 .
$$

取 $(Z,W)$ 为 $(X,Y)$ 的独立同分布副本，另独立取均匀的 $r$ 元集 $H\subset A\cup B$。记 $\pi$ 为两个 $B$ 副本的并上的独立均匀置换。记 $U\cdot V=\sum_i U_i V_i$，$\Vert$ 表示拼接两段向量，下面所有内积均按符号计算。定义

$$
 \begin{aligned}
 D_{31}&=|Y\cap Z\cap H|-|X\cap Z^c\cap H^c|,\\
 4D_{35}&= X_A\cdot Y_A-Z_A\cdot W_A
 +(X_B\Vert Z_B)\cdot \pi(Y_B\Vert(-W_B)).
 \end{aligned}
$$

两个变量均取 $-r,\ldots,r$ 中的整数，且都有关于零对称的分布。实际上前者等于如下交数减去 $r$。按每个位置处 $Z$ 的正负，从 $X,Y$ 中分别选取 $X$ 或 $Y$ 的符号作第一列，余下的符号作第二列。把 $Z,H$ 的拼接与所造两列的拼接作正号交计数。第一列给出 $|Z\cap X|$，第二列给出 $|H\cap Z\cap Y|+|H\cap Z^c\cap X|$，相加减去 $r$ 即得。后者也等于正号交数减去 $r$，两列各长 $4r$ 且各有 $2r$ 个正号。对 $D_{31}$，交换 $X,Y$，并同时取 $Z,W,H$ 的补集即可反号。对 $D_{35}$，交换两份副本，同时把 $\pi$ 分别在源和目标两侧交换两个 $B$ 块，即得反号。

写 $C=\binom{2r}r$。两个响应有精确表示

$$
 \boxed{ R_j(t)=C L^2\,\mathbb E t^{r+D_j},\qquad j=31,35.} \tag{1}
$$

**证明。** 对 $35$，在[行列式投影](side.md)式 (3) 的两个双点块中，把第一块直接给出的 $r$ 条边依次用 $(X_A,Y_A)$ 标记，第二块用 $(Z_A,-W_A)$ 标记。对第一块，两个正号数为 $i,j$ 时，剩余行端、列端的正号数为 $r-i,r-j$，填法数为 $\binom ri\binom rj$，正好由 $X_B,Y_B$ 提供。第二块同理，其权取反对角两格的 $S_r$，故要反列符号。余下两组 $2r$ 个端口作随机双射，双射总数除以 $(r!)^2$ 为 $C$，得到 (1)。

对 $31$，在[有向根公式](root.md)式 (9)、(10) 中，令 $i=|A\setminus Z|$。取 $s=t$（本页的生成变量），另一种颜色取一。在 $Q_i$ 中对应 $Z$ 的位置为 $(\lambda+tx)(1+y)$，对应 $Z^c$ 的位置为 $(\lambda+y)(1+x)$。在 $A$ 上各加 $\lambda/u+txy/v$ 或 $\lambda/u+xy/v$。取 $x^r y^r$ 指定正号集合 $X,Y$，两个附加项和 $(1+u+v)^r$ 的常数项正好给出 $S_r$。直接取 $t$ 的次数为 $|Z\cap X|$。抽样 $E_r$ 作用的 $\lambda$ 次数为 $2r-|Z\cap X|-|Z^c\cap Y|$，即第二列的正号数。均匀的 $H$ 正好执行此抽样。对 $W$ 的和给出该文的 $T_i=T_{r-i}$，选 $Z$ 有 $\binom ri^2$ 种，再乘归一化因子 $C$ 即证。

## 配对矩

记

$$
 U=\sum_A X_i,\qquad V=\sum_A Y_i,\qquad K=X_A\cdot Y_A ,
$$

并记

$$
 (a,b,c,d,e,f)=\mathbb E(U^2,\ UV,\ K,\ K^2,\ UVK,\ U^2V^2).
$$

下列三个关系对所有正整数 $r$ 成立

$$
 \begin{aligned}
 G_0&=2(r-1)a+(2r+1)b-r^2=0,\\
 G_1&=rc-(r-1)a-rb=0,\\
 G_2&=2r(2r-1)d+2(2r-1)e+f-r^4-2r^3-2ra=0.
 \end{aligned} \tag{2}
$$

### 条件分布

展开 $S_r$，先在 $A$ 中固定 $r-x$ 处为两个正号，$r-y$ 处为两个负号。其余 $n=x+y$ 处自由，含 $B$ 全部和 $A$ 中 $h=n-r$ 处。取 $0\le x,y\le r$、$x+y\ge r$。给定固定位置后，$X,Y$ 在自由位置上独立均匀取各 $x$ 个正号。$(x,y)$ 的总权为

$$
 w(x,y)=\binom r{r-x,r-y,h}^2\binom nx^2
       =\binom rx^2\binom ry^2\binom nr^2.
$$

这里多项式系数的一份来自 $S_r$，另一份来自选择固定位置。给定 $x,y$ 后，固定位置的具体取法不影响上述六个矩。

取 $r\ge2$，令 $\delta=x-y$，$Z_0=\delta^2/n^2$，$P=(\delta^2-n)/(n(n-1))$，$k=2r-n$。单列自由位置的一个符号均值为 $\delta/n$，两个不同符号乘积的均值为 $P$。对两列独立使用，因 $U=-\sum_B X_i$、$V=-\sum_B Y_i$，条件矩依次为

$$
 \begin{aligned}
 a_0&=r+r(r-1)P,& b_0&=r^2 Z_0,& c_0&=k+hZ_0,\\
 d_0&=k^2+2khZ_0+h+h(h-1)P^2,&
 e_0&=r^2(kZ_0+hP^2),& f_0&=a_0^2 .
 \end{aligned} \tag{3}
$$

### 证书

把 (2) 中各矩改为 (3)，所得左端记作 $g_j(x,y)$。令

$$
 \mathcal D F(x,y)=\frac{(r-x)^2}{n^2}F(x,y)
 -\frac{x^2(n-r)^2}{n^2(n-1)^2} F(x-1,y) .
$$

对 $w$ 加权求和，$\mathcal D F$ 总和为零。事实上第二项的权就是 $w(x-1,y)(r-x+1)^2/(n-1)^2$，首项在 $x=r$ 为零，次项在 $x=0$ 或 $n=r$ 为零。取

$$
 \begin{aligned}
 F_0&=-2n(2r\delta+n),\\
 F_1&=2n(r\delta+n),\\
 F_2&=8r\big((r-1)n^2+(r-2n)xy\big).
 \end{aligned}
$$

则

$$
 g_j(x,y)=(\mathcal D F_j)(x,y)+(\mathcal D F_j)(y,x) .
$$

直接代入并乘 $n^2(n-1)^2$ 即是三条多项式恒等式。由权重对称性即得 (2)。$r=1$ 时六个矩分别为 $1,1/3,1/3,1,1,1$，也满足 (2)。

## 两图的方差

写 $P_{ij}=\mathbb E X_i X_j,\ Q_{ij}=\mathbb E X_i Y_j$，$H_i$ 表示 $H$ 的符号。由 (1) 前的交数解释，

$$
 4D_{31}=\sum_i(\epsilon_i X_i+\xi_i Y_i),\qquad
 \epsilon_i=\frac{1+Z_i+H_i-Z_iH_i}2,\qquad
 \xi_i=\frac{-1+Z_i+H_i+Z_iH_i}2 .
$$

因 $Z,H$ 独立且各符号均值为零，记 $V_{ij}=\mathbb E H_i H_j$，有

$$
 4\mathbb E\epsilon_i\epsilon_j=4\mathbb E\xi_i\xi_j=(1+P_{ij})(1+V_{ij}),
 \qquad
 4\mathbb E\epsilon_i\xi_j=-(1-P_{ij})(1-V_{ij}).
$$

设 $r\ge2$，写 $u=(a-r)/(r(r-1))$。在不同位置上 $V_{ij}=-1/(2r-1)$，$P_{ij}$ 在同一块中为 $u$，跨块为 $-a/r^2$。$Q_{ij}$ 在 $A$ 内对角和为 $c$，在 $B$ 上每项均为 $b/r^2$，跨块为 $-b/r^2$。这是因为 $A$ 上同步置换、$B$ 上两列独立置换不改权，且各列两块的符号和相反。故

$$
 \begin{aligned}
 16\mathbb E D_{31}^2
 =&\ 4r+\frac{r-1}{2r-1}\left(-2r+2r(r-1)u^2+2a^2/r^2\right)\\
 &+\frac{r}{2r-1}\left(c+b/r+u(b-c+(r-1)b/r)+2ab/r^2\right).
 \end{aligned} \tag{4}
$$

对 $35$，第二份副本用撇标记，置 $R=-U-U',\ T=-V+V'$。给定两份副本，随机双射项的条件均值为 $RT/(2r)$，二阶矩为
$2r+(R^2-2r)(T^2-2r)/(2r(2r-1))$，由区分相同和不同位置得到。展开后用 $\mathbb E(K-K')RT=2(e-bc)$ 和 $\mathbb E R^2T^2=2f+2a^2-4b^2$，可得

$$
 16\mathbb E D_{35}^2=
 2(d-c^2)+2(e-bc)/r+2r+
 \frac{f+a^2-2b^2-4ra+2r^2}{r(2r-1)} . \tag{5}
$$

在 (4) 减去 (5) 后先按 (2) 中 $G_1,G_0$ 消去 $c,b$，结果恰为 $-G_2/(r(2r-1))=0$。$r=1$ 可由两端角点和总和相同直接得到。整理即有

$$
 \boxed{\sum_{\ell=0}^{2r}(\ell-r)^2[t^\ell]R_{31}
       =\sum_{\ell=0}^{2r}(\ell-r)^2[t^\ell]R_{35}.}
$$

对于 $r\ge2$，还可把 (4) 写成

$$
 16\mathbb E D_j^2=
 \frac{(5r-2)a^2-(2r^3+4r^2)a+13r^5+6r^4}{r^2(2r-1)(2r+1)} .
$$

[spin-law.py](spin-law.py) 用三个独立变量复算证书，并用符号代数复算 (4) 与 (5) 之差。运行 `uv run --with sympy python -B spin-law.py`。
