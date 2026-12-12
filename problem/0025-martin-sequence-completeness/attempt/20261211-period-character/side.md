# 第三条边的二元表和行列式投影

在[四端问题](wick.md)式 (5) 中取 $q_{ab}=0,q_{az}=X$，其余变量取一。这恰好保留[四端系数](corner.md)的 $k=0$ 边。记两张图的特化响应各自除以 $(r!)^{10}$ 后为 $R_{31}(X),R_{35}(X)$，次数不超过 $2r$。这里给出 $R_{35}$ 的两种分解，计算其一个交替加权和，并将 $R_{31}$ 的同一加权和归约为[已证的三项递推](projection.md)。整条边的逐项相等性仍待证。

记 $D_i=\binom ri,C=\binom{2r}r$，并设

$$
 L_r(x_1,\ldots,x_k)=\sum_{m_1+\cdots+m_k=r}
 \left(\frac{r!}{m_1!\cdots m_k!}\right)^2 x_1^{m_1}\cdots x_k^{m_k},
 \qquad d(x,y)=1+x+y+Xxy.
$$

## 两种分解

用[交换恒等式](gate-proof.md)式 (3) 前的 $\mathcal H_X(P,Q)$。有

$$
 R_{35}(X)=[P^rQ^r]\mathcal H_X(P,Q)L_r(P,Q,d(P,Q)).
 \tag{1}
$$

事实上，先去掉共同外边 $ab$，再提掉直接的 $zw$，便可将 $q_{zw}$ 置零。其余输出必连左岸 $a,b$ 与右岸 $z,w$，其交叉内积矩阵为 $D_X$。按[邻接表](flag.md)，保留内点 $E$，先消去以 $bz,aw$ 为外端对的两点 $C,H$。设直接产生的交叉边数按 $az,aw,bz,bw$ 顺序为 $i,j,k,l$，总数为 $r$。由[两点公式](wick.md)，这一项的系数含 $S_r(j,k)$。令

$$
 J_X(P,Q)=\sum_{i+j+k+l=r}\frac{r!}{i!j!k!l!}
 S_r(j,k) X^iP^{i+j}Q^{i+k}.
$$

则双点响应为 $(r!)^4[P^rQ^r]J_X(P,Q)(q_{bE}+Pq_{aE})^r(q_{wE}+Qq_{zE})^r$。展开 $S_r(j,k)$，先标出两种指定的边，再给其余边任意赋值，得到 $J_X=L_r(P,Q,d(P,Q))$。余下三角形的三对外端为 $(a,z),(b+Pa,w+Qz),(b,w)$。同岸的内积都为零，[三点公式](triangle.md)给出 $(r!)^6\mathcal H_X(P,Q)$。这就证明了 (1)。

令 $d_0=d(P,Q),d_1=d(a+P,b+Q),e=(1+a+P)(1+b+Q)$，其中 $a,b$ 临时作形式变量。进一步有

$$
 R_{35}(X)
 =[a^r b^r P^r Q^r]
 L_r(P,Q,d_0)L_r(Xab,d_0,d_1)L_r(d_1,e).
 \tag{2}
$$

为此，在[交换恒等式](gate-proof.md)的二层计数里用第一个坐标和第二个坐标的两个值分别记录行、列。在第二行的位置可以另选是否取 $P$，在第二列的位置可以另选是否取 $Q$。$11$ 格的因子为 $X$，$12$ 格为 $1+XQ$，$21$ 格为 $1+XP$，$22$ 格为 $d_0$。补表中不被保留的部分只给出 $1+P$ 和 $1+Q$，对应矩阵第三列或第三行。于是每个被保留位置的填法生成式为

$$
 G=X+(1+XP)x+(1+XQ)y+d_0xy ,
$$

未保留位置的为 $J=(1+(1+P)x)(1+(1+Q)y)$。若第二层固定保留 $i$ 个，则由该文式 (10)、(11) 得到因子 $D_i^2$，这里两种端口选择已直接计入生成式。第一层的 $S_r$ 在指定 $11$ 和 $22$ 位置后给出 $L_r(X,d_0xy,G)$，第二层对 $i$ 求和给出 $L_r(G,J)$。故

$$
 \mathcal H_X(P,Q)=[x^r y^r]L_r(X,d_0xy,G)L_r(G,J).
$$

代入 $x=1/a,y=1/b$，每个 $L_r$ 内的三个或两个自变量同乘 $ab$，便得 (2)。

另一种分解保留两个双点块之间的对称。记 $A=d(x,y),B=d(z,w),G=d(x,w),H=d(z,y)$。则

$$
 R_{35}(X)
 =[x^r y^r z^r w^r] L_r(Xxy,1,A)L_r(z,w,B)L_r(AB,GH).
 \tag{3}
$$

**证明。** 将两个双点块各自产生的 $r$ 条直接边分别记为二阶表 $n,p$，行顺序 $a,b$，列顺序 $z,w$。$x,y$ 标记第一块中 $a,z$ 的出现数，$z,w$ 两个形式变量标记第二块的同类出现数。由 (1) 中同样的 $S_r$ 展开，这些边的生成式分别为 $L_r(Xxy,1,A)$ 和 $L_r(z,w,B)$。每块在每岸还各有 $r$ 个端口接最后的 $E$。将第一块左岸对到第一块右岸的条数记为 $i$，则两块间的条数表为

$$
 \begin{pmatrix}i&r-i\\r-i&i\end{pmatrix}.
$$

两块中各自的左、右端口都有标号，按此表配对有 $(r!)^2 D_i^2$ 种。每对可取四种外标签，用 $A,B,G,H$ 记录。端口的标号与上面两个双点块各自的二项展开一致。除去 $(r!)^{10}$ 后，最后一步正给出 $L_r(AB,GH)$，再取次数保证各块的四个端点重数都为 $r$。这证明 (3)。

## 行列式投影

令 $F$ 为次数不超过 $2r$ 的多项式。定义

$$
 \Lambda F=\sum_{h=0}^{2r}\frac{(-1)^h}{\binom{2r}h}[X^h]F,
 \qquad
 m_r=\begin{cases}\binom r{r/2},&r\ \text{偶},\\0,&r\ \text{奇}.\end{cases}
$$

下面证明

$$
 \boxed{\Lambda R_{35}=\frac{m_r^8}{C}.}
 \tag{4}
$$

### 一个匹配引理

取 $N=2r$。先给定 $N$ 个二值行列标签对，第一种行标签和第一种列标签的个数分别为 $p,q$，同时具有这两种标签的对数为 $a$。另外给出 $N$ 个行端和 $N$ 个列端，恰有 $N-p$ 个第一种行标签、$N-q$ 个第一种列标签。后两组间作均匀随机的双射，得到 $H$ 个同时具有两种第一标签的对。则

$$
 \mathbb E\frac{(-1)^{a+H}}{\binom N{a+H}}
 =\frac{(-1)^{p+q}}{\binom Np\binom Nq}.
 \tag{5}
$$

以 $X_{ij}$ 记录标签对。给定的 $N$ 个对产生单项式 $P$，随机双射的单项式平均为 $Q$。写 $\Omega=\partial_{11}\partial_{22}-\partial_{12}\partial_{21}$。总行列次数均为 $N$，故左边等于 $\Omega^N(PQ)/(N!)^2$。在双射中交换两条边的列端会使对应的行列式微分项相消，故 $\Omega Q=0$。展开 $\Omega^N$ 时因 $P,Q$ 总次数相同，每个存活的微分对必分别作用于 $P,Q$ 各一次。一对给定的行列标签需要配到行、列标签都相反的一对。先把剩余行端按相反标签分给给定的 $N$ 个对，再独立地对列端作同样的安排，故可行的安排有 $p!(N-p)!q!(N-q)!$ 种。每个安排唯一确定剩余双射。导数对可按 $N!$ 种顺序分配至 $P$ 的 $N$ 条边，抵消双射平均的 $1/N!$，符号为 $(-1)^{p+q-2a}$，得 (5)。

### 两个边际

设 $n$ 的第一行、第一列的重数为 $i,j$。记

$$
 W(i,j)=\binom{i+j}i\binom{2r-i-j}{r-i}
       =\frac{C D_iD_j}{\binom{2r}{i+j}}.
$$

由[有向根引理](root.md)式 (14) 后的取样求和，两个双点块在 $X=1$ 时对这样的边际的权分别为

$$
 [x^iy^j]L_r(xy,1,d(x,y)|_{X=1})=D_i D_j W(i,j),\qquad
 [x^iy^j]L_r(x,y,d(x,y)|_{X=1})=D_i D_j W(i,r-j).
$$

实际上先选第一行占用的 $i$ 个位置，再选第一列的 $j$ 个位置，第一种权取两子集及两补集的交数作 $S_r$ 的参数，第二种权补掉列子集即可。

在 (3) 中给定两块的直接边后，剩余的行端中，每块各有 $r$ 个位置，其第一行标签个数分别是 $r-i,r-k$，列端同理为 $r-j,r-l$。指定这些位置的办法有 $D_iD_jD_kD_l$ 种，剩余双射总数除去 $(r!)^2$ 后为 $C$。对每个直接边配置应用 (5)，再代入 $W$ 的第二个表达式，得到

$$
 \Lambda R_{35}
 =\frac1C\sum_{i,j,k,l}(-1)^{i+j+k+l} D_iD_jD_kD_l
 W(i,j)W(k,r-l)W(i,k)W(j,l).
 \tag{6}
$$

### 矩阵的配对消去

用 $W$ 表示上面的对称矩阵，令 $D=\operatorname{diag}((-1)^iD_i)$，$B=WD$，$J$ 表示下标 $i\mapsto r-i$ 的反序置换矩阵。$WJ=JW$，$DJ=(-1)^rJD$。故 (6) 为 $(-1)^r\operatorname{Tr}(B^4J)/C$。若 $r$ 奇，$JB=-BJ$，按迹的循环性即得零。

以下设 $r$ 偶。$W$ 正定，因为

$$
 W(i,j)=C(2r+1)D_iD_j
 \int_0^1 t^{i+j}(1-t)^{2r-i-j}\,dt
$$

是线性无关多项式 $D_i t^i(1-t)^{r-i}$ 的 Gram 矩阵乘正数。$B$ 与实对称矩阵 $W^{1/2}DW^{1/2}$ 相似，故可对角化。它与 $J$ 可同时对角化。

构造三对角矩阵 $A$，越界项省略，

$$
 \begin{aligned}
 A_{i,i-1}&=i^2(r-i+1),\qquad
 A_{i,i+1}=-(r-i)^2(i+1),\\
 A_{ii}&=b_i=2i^3-3ri^2+(r^2-r)i+r^2/2.
 \end{aligned}
$$

则 $AJ=-JA$ 且 $AB=-BA$。前式用 $b_{r-i}=-b_i$。后式将 $(AB+BA)_{ij}$ 除以非零的 $B_{ij}$，记 $s=i+j$，由相邻项的比值得到

$$
 (i^2-ij+j^2)(2r+1-s)
 -((r-i)^2-(r-i)(r-j)+(r-j)^2)(1+s)
 +b_i+b_j=0 .
$$

边界 $s=0,2r$ 时相应的首项或次项直接为零，也满足此式。

由 $A$ 的上副对角线各项非零，核的维数至多为一。它把 $B,J$ 的联合特征空间 $(\lambda,\epsilon)$ 映到 $(-\lambda,-\epsilon)$，其中 $\epsilon=\pm1$。每对空间的维数差的绝对值之和故至多为一。总维数 $r+1$ 为奇数，必恰多出一个维度。由 $\operatorname{Tr}J=1$ 知多出的是 $\epsilon=+1$。成对部分对 $\operatorname{Tr}B$ 和 $\operatorname{Tr}(B^4J)$ 均无贡献，故

$$
 \operatorname{Tr}(B^4J)=(\operatorname{Tr}B)^4.
$$

最后

$$
 \begin{aligned}
 \operatorname{Tr} B
 &=\sum_i(-1)^i D_i \binom{2i}i\binom{2r-2i}{r-i}\\
 &=\operatorname{CT}_{x,y}\big((y+y^{-1})^2-(x+x^{-1})^2\big)^r
 =m_r^2 .
 \end{aligned}
$$

最后一步将括号内分解为 $(y/x-x/y)(xy-1/(xy))$，两单项式 $y/x,xy$ 的指数向量线性无关。代回 (6) 即得 (4)。

## 第一图的对应问题

令 $Q_i(\lambda;s,t)$ 为[有向树公式](root.md)式 (9) 的多项式，定义

$$
 q_i=\sum_{a=0}^{2r}
 \frac{(-1)^{r+a}}{\binom{2r}a}[\lambda^a]Q_i(\lambda;1,1),
 \qquad v_i=(-1)^iD_iq_i .
 \tag{7}
$$

### 投影化简

在 $Q_i$ 中每个单项式都有形状 $s^b t^c\lambda^{2r-b-c}$，其中 $b,c\le r$。事实上含 $s$ 的项必有一个 $x$，含 $t$ 的项必有一个 $y$。用[有向树公式](root.md)的 $E_r$ 平均后令 $s=X,t=1$，得到 $X^b$ 乘以从 $2r$ 个位置中抽 $2r-b-c$ 个所形成的超几何分布的生成式，其中 $r$ 个位置计入次数。套用 (5) 时取 $p=r,q=b+c,a=b$，四个预配重数为 $b,r-b,c,r-c$，非负性由刚才的界保证。故由该文 (10) 第一式，

$$
 \Lambda R_{31}=\sum_{i=0}^r D_i^2 T_i q_i
 =\sum_{j=0}^r D_j^2(Bv)_j,\qquad
 T_i=\sum_j D_j^2 W(i,j).
 \tag{8}
$$

这里有一个归一化因子。该文的 $F_{31}$ 要乘 $(r!)^{12}/(2r)!$ 再除以 $(r!)^{10}$，所以 $R_{31}=F_{31}/C$，留下的 $C$ 与 (5) 中的 $\binom{2r}p$ 抵消。

### 端点

可无条件求得

$$
 q_0=\frac{m_r^4}{C}.
 \tag{9}
$$

在 $Q_0$ 中有 $M=(\lambda+x)(1+y),L=(\lambda+y)(1+x)$。先在
$L^r(M+\lambda/u+xy/v)^r$ 中取 $x^r$，用 $k$ 记录第二个因子所提供的 $x$ 的次数，得到

$$
 \sum_k D_k^2 \lambda^{r-k}(\lambda+y)^r
 (1+y+1/u)^{r-k}(1+y+y/v)^k .
$$

在最后两项中分别选 $a$ 次 $1+1/u$ 和 $b$ 次 $y(1+1/v)$。再取 $y^r$ 及与 $(1+u+v)^r$ 相乘后的常数项，给出

$$
 Q_0(\lambda;1,1)=\sum_k D_k^2\lambda^{r-k}
 \sum_{a,b}\binom{r-k}a\binom kb
 S_r(a,b)D_{r-k-a+b}\lambda^{r-k-a+b}.
$$

内和按 $j=r-k-a+b$ 分组，和前面求两个边际相同，等于 $\sum_j D_j^2 W(k,j)\lambda^j$。代入 (7)，有

$$
 Cq_0=\sum_{k,j}(-1)^{k+j} D_kD_j W(k,j)W(k,r-j)
 =(-1)^r\operatorname{Tr}(B^2J).
$$

由 (4) 证明中同样的矩阵配对，奇数时迹为零，偶数时为 $(\operatorname{Tr} B)^2$。这就证明了 (9)。

### 一个充分递推

[散度证书](projection.md)证明了以下递推

$$
 (r-i)^3 q_{i+1}-i^3 q_{i-1}+b_i q_i=0,\qquad 0\le i\le r,
 \tag{10}
$$

其中越界项省去。由 (10) 得 $\Lambda R_{31}=\Lambda R_{35}$。以下说明推导。

按定义，(10) 等价于 $Av=0$。奇数 $r$ 时，由 (9) 递推得 $v=0$。偶数 $r$ 时，(9) 说明 $v\ne0$，因此 $v$ 张成 $A$ 的核。$B,J$ 保持该核，且联合特征空间中多出的一个维度必在核内。故 $Bv=m_r^2 v$，$Jv=v$。

还需要 $\sum_i(-1)^i D_i v_i=v_0$。写 $F(z)=\sum_i D_i v_i z^i$，$P=z(1+z)$。对 $Av=0$ 左乘各行权 $D_i z^i$，求和并收集导数，得到

$$
 P^2 F'''+(2-r)P(1+2z)F''
 +\big((r^2-4r+2)P-r\big)F'
 +r^2(z+1/2)F=0 .
$$

在 $z\mapsto-1-z$ 下方程左端整体换号，所以 $F(-1-z)$ 也来自 $A$ 的核。最高次为偶数 $r$ 且系数 $v_r=v_0\ne0$，核又是一维，故 $F(-1-z)=F(z)$，特别地 $F(-1)=v_0$。等价的闭式为

$$
 F(z)=q_0\sum_{k=0}^{r/2}
 \binom{2k}k\frac{\binom{r/2}k^2}{D_k}\big(z(1+z)\big)^k.
 \tag{11}
$$

事实上，将 $F=\sum_k c_k P^k$ 代回方程，按 $P$ 次数比较，得到 $(k+1)^2(r-k)c_{k+1}=(k+1/2)(r-2k)^2c_k$。

最后，令 $d$ 为列向量 $d_i=(-1)^iD_i$。有 $Wd=d$，因为

$$
 \sum_j (-1)^j D_j W(i,j)
 =[x^i y^{r-i}](1+x)^i(1+y)^{r-i}(y-x)^r
 =(-1)^iD_i.
$$

故 $d^{\mathsf T}B$ 第 $i$ 项为 $D_i^2$，由 (8) 得

$$
 \Lambda R_{31}=d^{\mathsf T}B^2v=m_r^4 v_0=\frac{m_r^8}{C}.
$$

与[递推证明](projection.md)合用，(4) 的结论适用于两图。

### 两个子集的计数

另给一个不涉及多项式取系数的 $q_i$ 表达。取 $2r$ 元集的两个固定 $r$ 元子集 $A,\Omega$，令 $|A\cap\Omega|=r-i$。则

$$
 q_i=\sum_{|X|=|Y|=r}
 S_r(|A\cap X\cap Y|,|A\cap X^c\cap Y^c|)
 \frac{(-1)^d}{\binom{2r}{r+d}},
 \qquad d=|\Omega\cap X|-|\Omega\cap Y|.
 \tag{12}
$$

事实上，$Q_i(\lambda;1,1)$ 中有 $r$ 份 $M=(\lambda+x)(1+y)$，$r$ 份 $L=(\lambda+y)(1+x)$。其中 $r-i$ 份 $M$ 与 $i$ 份 $L$ 还要加 $\lambda/u+xy/v$。将所有 $M$ 的位置记为 $\Omega$，被加项的位置记为 $A$。标记取 $x$ 的位置为 $X$，取 $y$ 的位置为 $Y$。由于只取 $x^r y^r$，两集合大小都是 $r$。在 $A$ 内，同时取 $x,y$ 或同时不取的两类位置，恰好给出 $S_r$ 的两个参数。$\lambda$ 的次数为 $r-|\Omega\cap X|+r-|\Omega^c\cap Y|=r-d$。代回 (7) 即得 (12)。

还可先按 $X,Y$ 取值相同的位置集 $E$ 分组。设 $|E|=2h$，则 $|X\cap Y|=|X^c\cap Y^c|=h$，另外两类各有 $n=r-h$ 个位置。固定 $E$ 后，令 $a=|E\cap A|,b=|E^c\cap\Omega|$，其贡献分解为

$$
 \left(\sum_j\binom aj\binom{2h-a}{h-j}S_r(j,a-j)\right)
 \left((-1)^b\sum_k\binom bk\binom{2n-b}{n-k}
 \frac1{\binom{2r}{r+2k-b}}\right).
$$

只对两项普通选择数都非零的指标求和。第一因子只计 $E$ 中的两类，第二因子只计其补集中的两类。

## 有限核对

运行 [side.py](side.py) 用有理数复算。

    uv run python -B side.py

对 $1\le r\le3$，直接相乘并取 (2)、(3) 的四变量系数，与双点块求和逐项比较。对 $1\le r\le12$，复算 (4)、(9)，并对 $0\le i\le r$ 逐项检验递推 (10) 和偶数时的闭式 (11)。这些有限检验均通过。
