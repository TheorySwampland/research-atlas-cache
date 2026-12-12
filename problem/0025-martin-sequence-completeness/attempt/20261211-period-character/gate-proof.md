# 第二条边的交换恒等式

沿用[四点树归约](arc.md)的记号。这里证明其中式 (6) 的矩阵恒等式，因而对所有正整数 $r$ 有

$$
 \boxed{A_r(X)=B_r(X).}
$$

这证明[四端系数](corner.md)中 $m=0$ 的一整条边。交换 $a,b$ 也得到 $l=0$ 的一整条边。这个结论没有覆盖全部四端系数。

核心是一个带三个二值坐标的计数问题。将第一个和第二个坐标中各选 $m$ 项，第三个坐标中选 $d$ 项。在指定的权下，交换 $d,m$ 保持所计统计量的分布。证明先改用二项式基底，再作两次 Vandermonde 求和。下文的 $m$ 始终指选取数，与边界上的次数指标无关。

## 互反

记 $C=\binom{2r}r$，$D_i=\binom ri$，$z=X-1$，$w=1+zpq$。对非负整数表 $N$，用 $N!$ 和 $|N|$ 分别表示各项阶乘的积和各项的和。设 $J$ 为交换第一、第三列的置换矩阵，$u=1+zp$，$\beta=1+zp(1-q)$，简写 $M=M_A(X;p,q)$，$E=E_pE_q$。有

$$
 \begin{aligned}
 E f_r(M_B)
 &= E\left[w^r f_r(MJ)\right]\\
 &= X^{2r}E\left[\big(1+(X^{-1}-1)pq\big)^r
      f_r\big(M_A(X^{-1};p,q)\big)\right].
 \end{aligned}
 \tag{1}
$$

证明只需要 $f_r$ 的每行每列次数为 $r$，以及形式平均的系数表示

$$
 E_q g(q)=\frac{1}{C}
 [Q^r](1+Q)^{2r}g\left(\frac{Q}{1+Q}\right)
 \qquad(\deg g\le 2r).
 \tag{2}
$$

先看第一步。交换 $M_B$ 的第一、第三列后，中列为 $q$ 倍首列加 $(1-q)u$ 倍末列，故

$$
 f_r(M_B)=\beta^r f_r\big(M_A(X;p,q/\beta)J\big).
$$

在 (2) 中，$\beta=(u+Q)/(1+Q)$，$q/\beta=Q/(u+Q)$。令 $Q=uQ'$，提取次数 $r$ 产生的 $u^{-r}$ 抵消 $u+Q$ 的 $r$ 次幂中的 $u^r$，多出的权为 $((1+uQ')/(1+Q'))^r$，这就是 $w^r$。

再令 $\tilde p=Xp/u,\tilde q=1-q$。直接有

$$
 MJ=\operatorname{diag}(X,u,1) M_A(X^{-1};\tilde p,\tilde q),
 \qquad w=u\big(1+(X^{-1}-1)\tilde p\tilde q\big).
$$

(2) 在 $q\mapsto 1-q$ 下不变。在 $P=p/(1-p)$ 中有 $\tilde p/(1-\tilde p)=XP$，故 $E_p[u^{2r}g(\tilde p)]=X^r E_p g(p)$。合并行因子即得 (1)。这些有理换元可在 $\mathbb Q(X)$ 上作，结论作为多项式恒等式也适用于 $X=0$。

### 二元形式

写

$$
 B(P)=\begin{pmatrix}1&0\\P&1\\0&1\end{pmatrix},\quad
 D_X=\begin{pmatrix}X&1\\1&1\end{pmatrix},\quad
 \mathcal H_X(P,Q)=f_r(B(P)D_X B(Q)^{\mathsf T}).
$$

对两方向同时用 (2)，把第二行和第二列的分母提到 $f_r$ 之外，得到

$$
 \begin{aligned}
 G(X,W)&=C^2 E\left[(1+(W-1)pq)^r f_r(M)\right]\\
 &=[P^r Q^r](1+P+Q+W P Q)^r\mathcal H_X(P,Q).
 \end{aligned}
 \tag{3}
$$

由 (1)，只需证明下面的恒等式在 $W=1$ 处成立。实际将证明它对任意 $W$ 成立。

$$
 G(X,W)=X^{2r}G(X^{-1},W/X).
 \tag{4}
$$

引入常数项

$$
 \mathcal P(U,V)=V^r\operatorname{CT}_t
 \mathcal H_{U/V}\left(V(1+t),V+\frac{1+V}{t}\right).
$$

对任意非负整数 $a,b$ 有

$$
 \begin{aligned}
 [V^s]\operatorname{CT}_t
 \big(V(1+t)\big)^a\left(V+\frac{1+V}{t}\right)^b
 &=\sum_h\binom ah\binom bh\binom h{a+b-s}\\
 &=[P^s Q^s](1+P+Q)^s P^a Q^b .
 \end{aligned}
$$

末式按 Vandermonde 求和，范围内为 $s!/((s-a)!(s-b)!(a+b-s)!)$，范围外为零。特别地，

$$
 [W^{r-s}]G(X,W)=\binom rs[V^{r+s}]\mathcal P(XV,V),\qquad 0\le s\le r.
 \tag{5}
$$

若 $\mathcal P(U,V)=\mathcal P(V,U)$，则 (5) 右边在 $X\mapsto 1/X$ 后乘 $X^{r+s}$ 保持不变，正是 (4) 中 $W^{r-s}$ 的系数。这里按总次数 $r+s$ 提取，不要求 $\mathcal P$ 齐次。

## 四元齐次式

将 $\mathcal P$ 中的 $V^r$ 吸收到矩阵第一行，转置后将 $t$ 换成 $1/t$。由于 $S_r$ 只看对角元，转置不改 $f_r$。乘出矩阵可得

$$
 \mathcal P(U,V)=\mathcal Q(U,1+U,V,1+V),
$$

其中以下四个变量可以独立取值，记 $H=(1+t)(c+v/t)$，

$$
 \mathcal Q(u,b,v,c)=\operatorname{CT}_t f_r
 \begin{pmatrix}
 u & b+u/t & 1\\
 bv+uct & bH & c(1+t)\\
 v & c+v/t & 1
 \end{pmatrix}.
 \tag{6}
$$

要证 $\mathcal Q$ 在 $(u,b,v,c)\mapsto(v,c,u,b)$ 下不变。固定[四点树归约](arc.md)式 (4) 中的矩阵 $N$，令 $d=N_{33}$。除去权 $(r!)^3 S_r(N_{11},N_{22},d)/N!$ 后，本项为

$$
 u^{N_{11}}b^{N_{22}}c^{N_{23}}v^{N_{31}}
 \operatorname{CT}_t
 (b+u/t)^{N_{12}}(c+v/t)^{r-N_{12}}
 (bv+uct)^{N_{21}}(1+t)^{r-N_{21}}.
$$

在第二列选择 $m$ 个位置取 $t^{-1}$，在第二行选择 $m$ 个位置取 $t$。两次选择彼此独立，即使位置同在 $22$ 格也如此。于是各单项式的次数为

$$
 u^K b^{r+d-K} v^{r+m-K} c^{r-d-m+K},\qquad
 K=N_{11}+\#\{12\text{ 格选中列端}\}+\#\{21\text{ 格选中行端}\}.
 \tag{7}
$$

事实上 $u,b$ 的总次数为左上二阶块的重数 $r+d$，$u,v$ 的总次数为首列重数 $r$ 加第二列选中的 $m$ 个位置。记固定 $d,m$ 后按 $K$ 生成的多项式为 $L_{d,m}(X)$，即把 (7) 替换为 $X^K$，保留各项权和选择数。

固定 $N$ 和两种被计入 $K$ 的选中数 $i,j$，选择数为

$$
 \binom{N_{12}}i\binom{r-N_{12}}{m-i}
 \binom{N_{21}}j\binom{r-N_{21}}{m-j}.
$$

同时交换 $N$ 的第一、第二行和第一、第二列不改权，因为 $S_r$ 关于三参数对称。再取 $i'=N_{21}-j,j'=N_{12}-i,m'=r-m$，选择数不变，且新 $K$ 为 $N_{22}+i'+j'=r+d-K$。所以 $\mathcal Q$ 在 $(u,b,v,c)\mapsto(b,u,c,v)$ 下不变。若能证明

$$
 L_{d,m}(X)=L_{m,d}(X),\qquad 0\le d,m\le r,
 \tag{8}
$$

则按 (7) 还可单独交换 $b,v$。将这次交换用前一个变换共轭，就能单独交换 $u,c$。三种变换的复合给出所需的 $(u,b,v,c)\mapsto(v,c,u,b)$。

## 二值坐标计数

记 $C(n;i,j)=n!/(i!j!(n-i-j)!)$，超出范围时为零。以下把 $N$ 的左上二阶块记为 $B$。由于 $|B|=r+d$，从[三点公式](triangle.md)得

$$
 S_r(N_{11},N_{22},d)
 =\sum_{\substack{0\le n\le B\\ |n|=r}}
 \left(\prod_{i,j=1}^2\binom{B_{ij}}{n_{ij}}\right) S_r(n_{11},n_{22}).
 \tag{9}
$$

这里的二元 $S_r$ 是三元 $S_r$ 把第三参数置零。展开右边，先在 $11,22$ 格分别指定 $p,q$ 个，再从剩下的 $r+d-p-q$ 个中选 $r-p-q$ 个。最后的二项式等于 $\sum_l\binom{r-p-q}l\binom dl$，正好得到左边。

写 $a=B-n$，其重数之和为 $d$。令 $\alpha_i=N_{i3},\beta_j=N_{3j}$，两者各自和为 $r-d$。将 (9) 代回 $N$ 的权后，每项为

$$
 \frac{(r!)^3 S_r(n_{11},n_{22})}{n!a!\alpha!\beta!d!}.
$$

把 $\alpha,\beta$ 作为新二阶表 $b_0$ 的行和、列和。由给两组各 $r-d$ 个带标号端点配对，
$\sum_{b_0} 1/b_0!=(r-d)!/(\alpha!\beta!)$。令 $k_0=a+b_0$，则上式可改为对所有这样的补表求和，每项为

$$
 (r!)^2D_d\,\frac{S_r(n_{11},n_{22})}{n!k_0!}
 \prod_{i,j=1}^2\binom{(k_0)_{ij}}{a_{ij}}.
 \tag{10}
$$

此时 $n,k_0$ 均有 $r$ 个位置，合起来两行、两列的重数各为 $r$。反向给定这两个表和 $k_0$ 中选出的 $d$ 个位置，便可用 $B=n+a$ 和余下各边际重构 $N$。在 $N$ 的第二行和第二列，落到原来第三列或第三行的那些位置可分别对应到补表的行端和列端。它们不会给 $K$ 增加次数，因此无论补表如何配对都给出相同的行、列选取计数。

等价地，取两个各含 $r$ 个带标号位置的层，分别对应 $n,k_0$。每个位置写一对值 $(i,j)\in\{1,2\}^2$，两层合起来每个坐标恰有 $r$ 个值为二。按下述规则作三个独立的均匀选择。

* 第二层的 $r$ 个位置中选 $d$ 个。第一层全部保留，第二层只保留选中的位置。
* 在两层中第一坐标为二的 $r$ 个位置选 $m$ 个行端。
* 在两层中第二坐标为二的 $r$ 个位置选 $m$ 个列端。

在保留的位置中，$11$ 总计入 $K$，$12$ 只在列端选中时计入，$21$ 只在行端选中时计入，$22$ 不计。每个位置填法赋权 $S_r(n_{11},n_{22})$。令 $Z_{d,m}(X)$ 为对全部填法求和、对这三次选择取平均后的 $X^K$ 加权和。由 (10)，有

$$
 L_{d,m}(X)=D_d^2 D_m^2 Z_{d,m}(X).
 \tag{11}
$$

第一个 $D_d$ 来自 (10)，第二个来自选取改为平均，$D_m^2$ 来自行端和列端的两次选择。两层的标号数 $(r!)^2/(n!k_0!)$ 已计入 $Z$。

## 固定两个指标的交换引理

设 $J=(1+x)(1+y)$，$L=1+p x+q y$。记 $E_m$ 为对形式变量 $p,q$ 的乘积平均，其中

$$
 E_m p^a=E_m q^a=\frac{\binom ma}{D_a},\qquad 0\le a\le r .
$$

这里 $x,y$ 分别标记第一、第二坐标为二，$p,q$ 分别标记行端、列端是否选中。在指定的 $a$ 个不同的行端都要选中时，取样概率是 $\binom ma/D_a$，列端同理。保留位置的四种填法 $11,21,12,22$ 贡献依次为 $1+z,x(1+zp),y(1+zq),xy$，和为 $J+zL$，其中 $z=X-1$。未保留的位置贡献 $J$。对第一层的 $S_r$ 展开，先指定 $g$ 个 $11$ 和 $h$ 个 $22$，再填余位。因此

$$
 Z_{d,m}(X)=
 \sum_{g,h} C(r;g,h)^2 X^g
 E_m\!\left[[x^{r-h}y^{r-h}](J+zL)^{r+d-g-h}J^{r-d}\right].
 \tag{12}
$$

两个 $C(r;g,h)$ 分别出自 $S_r$ 和选择指定位置。第二层的 $d$ 个位置可固定，因为它们在填法求和下可置换。先取 $x,y$ 的系数后，各取样变量的次数自动不超过 $r$。

固定 $g$，令 $n=r-g$。保留 $X^g$ 不动，只在其余因子中取 $z^k$。去掉公共因子 $D_g^2 X^g$ 后，所余为

$$
 B_{n,k}(d,m)=\sum_{h=0}^n \binom nh^2\binom{n-h+d}k
 E_m\!\left[[x^{r-h}y^{r-h}]J^{r+n-h-k} L^k\right].
 \tag{13}
$$

这里 $0\le k\le r+n$。若 $r+n-h-k<0$，原选择数为零，直接跳过该项。即使 $k>r$，式 (13) 中的 $E_m$ 也只作用于提取 $x,y$ 次数后可能存活的单项式。

**引理。** 对任意 $0\le n\le r$ 和 $0\le k\le r+n$，
$B_{n,k}(d,m)=B_{n,k}(m,d)$。

### 二项式基底

把 $B_{n,k}$ 在 $0\le d,m\le r$ 上展开为 $\sum_{i,j=0}^r b_{ij}\binom di\binom mj$。二项式超出范围为零，包括负的上指标。用

$$
 \binom{n-h+d}k=\sum_i\binom di\binom{n-h}{k-i},
 \quad
 \binom ma\binom mb=\sum_j\binom mj C(j;j-a,j-b).
$$

后一式按两子集的并集大小分组。写 $R=r+n-k$，则

$$
\begin{aligned}
 b_{ij}
 =\sum_{0\le h\le\min(n,R)}
 &\binom nh^2\binom{n-h}{k-i}
 \sum_{a,b} C(k;a,b) C(j;j-a,j-b)\\
 &\cdot
 \frac{\binom{R-h}{r-h-a}\binom{R-h}{r-h-b}}{D_aD_b}.
\end{aligned}
\tag{14}
$$

内和取 $0\le a,b\le r$。若 $i>k$ 或 $j>k$ 则为零。令

$$
 s=k-i,\quad t=k-j,\quad u=n-s,\quad v=n-t .
$$

只有 $u,v\ge0$ 才可能有贡献。对 $u$ 用 $\binom{n-h}s$，对 $v$ 用 $a\le j$ 以及 $R-h\ge r-h-a$ 所要求的 $a\ge k-n$。此时 $0\le u,v\le \min(n,R)$。

### 消去内和

设 $\alpha=j-a,\ \beta=j-b,\ \gamma=j-\alpha-\beta$。于是 $k-a-b=t-\gamma$，且 $\alpha,\beta\le v$。若 $k>2n$，则 $j>n+v=2v+t$，与 $j=\alpha+\beta+\gamma$ 以及 $\gamma\le t$ 矛盾。因此此范围的全部系数都为零。余下假设 $k\le 2n$。

先把 (14) 内和的第一对因子与分母合并，得到

$$
 \frac{C(k;a,b)C(j;j-a,j-b)}{D_aD_b}
 =\frac{k!j!}{(r!)^2}
 \frac{(r-a)!(r-b)!}{\alpha!\beta!\gamma!(t-\gamma)!}.
$$

再用

$$
 (r-a)!\binom{R-h}{r-h-a}
 = (R-h)!\,h!\,\frac{\binom{R-v+\alpha}h}{(v-\alpha)!}
$$

及相应的 $b,\beta$ 式。合并 $h$ 的外因子，得到

$$
\begin{aligned}
 b_{ij}
 &=\frac{k!j!(n!)^2}{(r!)^2s!t!(v!)^2}
 \sum_{h=0}^{u}\frac{(R-h)!^2}{(n-h)!(u-h)!} I_h,\\
 I_h
 &=\sum_{\alpha,\beta}
 \binom v\alpha\binom v\beta\binom t{j-\alpha-\beta}
 \binom{R-v+\alpha}h\binom{R-v+\beta}h.
\end{aligned}
\tag{15}
$$

现在对最后两项作容斥展开。在 $R$ 个元素中避开指定的 $v-\alpha$ 个，给出

$$
 \binom{R-v+\alpha}h
 =\sum_A(-1)^A\binom{v-\alpha}A\binom{R-A}{h-A}.
$$

用 $\binom v\alpha\binom{v-\alpha}A=\binom vA\binom{v-A}\alpha$，以及另一项的同类式。对 $\alpha,\beta$ 作 Vandermonde 求和，便有

$$
 I_h=\sum_{A,B}(-1)^{A+B}
 \binom vA\binom vB
 \binom{R-A}{h-A}\binom{R-B}{h-B}
 \binom{n+v-A-B}j .
 \tag{16}
$$

### 消去外和

将 (16) 代入 (15)。$(R-h)!^2$ 恰好抵消两个二项式中的同名分母。余下的 $h$ 和为

$$
 \sum_h\frac{1}{(n-h)!(u-h)!(h-A)!(h-B)!}
 =
 \frac{(n+u-A-B)!}{(n-A)!(n-B)!(u-A)!(u-B)!}.
$$

这是第二次 Vandermonde 求和，按 $\binom{n-A}{h-A}\binom{u-B}{h-B}$ 分组即可。最后用 $n+v-j=2n-k$，得到

$$
\begin{aligned}
 b_{ij}
 =\frac{k!(n!)^2}{(r!)^2s!t!}
 \sum_{A,B}&\frac{(-1)^{A+B}(R-A)!(R-B)!}{A!B!(n-A)!(n-B)!}\\
 &\cdot\frac{(n+u-A-B)!(n+v-A-B)!}
 {(u-A)!(u-B)!(v-A)!(v-B)!(2n-k-A-B)!}.
\end{aligned}
\tag{17}
$$

此处 $0\le A,B\le\min(u,v)$ 且 $A+B\le 2n-k$，所有阶乘都有非负指标。式 (17) 在 $s,t$ 交换并同时交换 $u,v$ 时不变，这正是 $i,j$ 交换。引理得证。

## 结论

由 (12)、(13) 有

$$
 Z_{d,m}(X)=\sum_{g=0}^r D_g^2 X^g
 \sum_{k=0}^{2r-g}(X-1)^k B_{r-g,k}(d,m).
$$

引理说明每项在 $d,m$ 交换时不变。由 (11) 得 (8)，进而得到 (6) 的四元齐次式在交换 $(u,b)$ 与 $(v,c)$ 时不变。因此 $\mathcal P(U,V)=\mathcal P(V,U)$。结合 (5)、(4)、(1) 得

$$
 E f_r(M_A)= E f_r(M_B).
$$

[四点树归约](arc.md)式 (6) 的两边有同一个原始阶乘因子，故边上的原始响应相同。

## 附录

式 (4) 还同时证明了更强的一族互反式。定义 $F_j(X)=E[w^j f_r(M)]$，$0\le j\le r$。由二项式定理，

$$
 \sum_j\binom rj T^j F_j(X)
 =\frac{(1+T)^r}{C^2}
 G\left(X,\frac{1+XT}{1+T}\right).
$$

把 $X,T$ 同时取倒数时，$W=(1+XT)/(1+T)$ 变成 $W/X$。故 (4) 给出

$$
 F_j(X)=X^{2r} F_{r-j}(1/X).
$$

另一个直接推论是，在二值坐标计数中可用下式替换 $S_r(n_{11},n_{22})$，其中 $\lambda_0,\ldots,\lambda_r$ 是任意常数。

$$
 \sum_{g,h}\lambda_g C(r;g,h)\binom{n_{11}}g\binom{n_{22}}h .
$$

所得 $Z_{d,m}(X)$ 仍在 $d,m$ 交换下不变，因为 (12) 中只多了一个 $\lambda_g$，而引理在固定 $g$ 后成立。这个推论只涉及二值坐标计数，前面的矩阵置换还使用了三元 $S_r$ 的对称性。

### 有限核对

运行 [gate-proof.py](gate-proof.py) 用整数及有理数核对中间式。

    uv run python -B gate-proof.py

对 $1\le r\le5$，逐个比较 (14) 和 (17) 的所有 $3191$ 个二项式基底系数，包括零项。由 (17)、(13)、(12)、(11) 还原的 $L_{d,m}$ 与直接逐表展开 (6) 的结果一致。把 (6) 特化并按 (5) 投影后，也与直接从形式平均展开 (3) 的结果一致。这部分只核对下标和归一化，全指标依据是上面的推导。
