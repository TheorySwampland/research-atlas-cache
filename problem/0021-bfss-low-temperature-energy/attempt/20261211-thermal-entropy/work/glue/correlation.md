# 低温近优态的玻色与费米相关下界

这里分析从许多小系统构造跨倍秩态时的一个必要条件。推导来自本次 `macro` 子代理，本端整理。设 $F$ 为题面 Yukawa 项，$T,V$ 为动能和四次项。给定相对物理或环境态 $\rho$，测量所有玻色位置后的经典变量记为 $X$，费米系统记为 $\mathcal F$。记 $I(X:\mathcal F)$ 为此经典量子态的互信息，$E_f$ 为原玻色、费米二分的形成纠缠，即纯态分解中平均费米边缘熵的下确界。以下估计对任意固定正质量、逆温及由能量所定的常数成立，不需要模型本身的压力收敛。

## 纯玻色代价

在全相对空间有
$$
 T+V\ge \frac94(\log\pi)n^2-O(n).
\tag{1}
$$
对每个有序对 $i\ne j$ 取 $T_j/16+V_{ij}/2$，$V_{ij}=n\|[X_i,X_j]\|_2^2/2$。这用掉一半总动能及全部四次能。固定 $X_i$ 特征值 $x_a$，每个 $X_j$ 跨特征值对有两个实振子，合计底能 $|x_a-x_b|/\sqrt{32}$，对角方向动能非负。由去迹，
$\sum_{a<b}|x_a-x_b|\ge n\sum_a|x_a|/2$。对 $j$ 求和后
$$
 T+V\ge\sum_i (T_i/2+n\operatorname{Tr}|X_i|/\sqrt2).
$$
每项可添迹向实正交坐标，取宽 $1/\sqrt n$ 的高斯。新增动能 $O(1)$，绝对值势按三角不等式新增 $O(n)$，故只需估计完整 Hermitian 矩阵。其基态可取共轭不变，因标量束缚势下热核严格正，或按群均方取根不增 Dirichlet 能量。对角化并乘 Vandermonde 得 $n$ 个一维反对称粒子，单体
$h=-\partial_x^2/(4n)+n|x|/\sqrt2$。由 Golden–Thompson 及自由热核
$$
 \operatorname{Tr}e^{-2h/n}\le\frac n{\sqrt{2\pi}}
          \int_{\mathbb R}e^{-\sqrt2|x|}dx=n/\sqrt\pi.
$$
对最低的 $n$ 个本征值用 Jensen，其和至少 $n^2\log\pi/4$。九项相加即得 (1)。

## 色平均的指数矩

任取费米色不变态 $\sigma$。对每个确定的 $X$，有
$$
 \log\operatorname{Tr}_{\mathcal F}
     \exp(\log\sigma+tF(X))\le C t^2 n |X|^2,\qquad t\in\mathbb R .
\tag{2}
$$
可先在支撑空间压缩所有算符，或加色不变的满秩正则项。写 $A(g)=F(gXg^*)$，$g\in SU(n)$。由于 $F$ 对 $X$ 线性并协变，按迹度量的负 Laplacian 有 $-\Delta A=2n A$，且
$$
 \sum_a (\partial_a A)^2\le C n^2|X|^2 I .
\tag{3}
$$
证明第二式时，在单一空间方向对角化 $\Gamma^i$，其符号正负各八种。$F_i$ 的色系数因 CAR 是两组色生成元之差（相差固定规范常数），每组为四份复伴随外代数。故 $F_i(X_i)=\operatorname{Tr}_{\rm color} X_i L_i$，$\|L_i\|\le C n$，由[基本表示与费米 Casimir 交叉项](../linear/projection.md#轨道导数的收支)即得。于是单方向导数平方和为 $\operatorname{Tr}_{\rm color}(\mathrm i[gX_i g^*,L_i])^2$，由完备关系和色迹为零得到。对 $gX_i g^*$ 取对角基，按色行、列分别求 $\sum_k (L_i)_{jk}(L_i)_{kj}\le\|L_i\|^2 I$，故上界 $4\|L_i\|^2\operatorname{Tr} X_i^2$。对九方向用 Cauchy–Schwarz 得 (3)。

令 $Z(t)$ 为 (2) 左侧取指数，并以 $A(g)$ 替换 $F(X)$ 后作 Haar 积分。色不变性使其值不变。对 $Z'(t)$ 使用 $-\Delta A=2n A$ 和分部积分，置 $H=\log\sigma+tA(g)$，得
$$
 Z'(t)=\frac{t}{2n}\int\sum_a\int_0^1
    \operatorname{Tr}\!\left[
       (\partial_a A)e^{s H}(\partial_a A)e^{(1-s)H}\right]ds\,dg .
$$
在 $H$ 的本征基上用加权算术几何均值，内层积分至多 $\operatorname{Tr} e^H(\partial_a A)^2$。故 $|Z'(t)|\le C |t| n |X|^2 Z(t)$，由 $Z(0)=1$ 得 (2)。

## 信息下界

设 $\mathcal U$ 为总色群平均，$b(\rho)=S(\mathcal U\rho)-S(\rho)$。有限能量下这些熵均有限。对位置条件费米态 $\rho_{\mathcal F|X}$ 用相对熵变分与 (2)，取 $\sigma$ 为费米边缘的色平均，则
$$
 |\langle F\rangle_\rho|^2
  \le C n\langle |X|^2\rangle_\rho\big(I(X:\mathcal F)+b(\rho)\big).
\tag{4}
$$
确实平均相对熵恰为 $I(X:\mathcal F)+D(\rho_{\mathcal F}\Vert\sigma)$，第二项由偏迹数据处理至多 $D(\rho\Vert\mathcal U\rho)=b(\rho)$。可在平均后再优化 $t$。实际物理态 $b(\rho)=0$。

也有形成纠缠版本。置 $\bar j=\langle\mathsf j_n\rangle$，则
$$
 |\langle F\rangle_\rho|^2
  \le C n\langle |X|^2\rangle_\rho
     \big(E_f(\rho)+C\bar j\log(e+n^2/\bar j)
                            +C\log(e(1+\bar j))\big).
\tag{5}
$$
对真 singlet，括号内可只用 $E_f$。对任一纯态分解逐项用 (4)，纯态测量后的费米条件态仍纯，互信息等于相应费米熵。每个纯态经色平均，新增熵至多表示标签熵加两倍平均载体对数维数，因每个重数边缘的秩至多载体维数。按[分组维数](../linear/projection.md#输出维数)和凹性平均即可，再用 Cauchy–Schwarz 和纯态分解下确界。若支撑在物理空间，每个纯态分别色不变。一般无限维的概率纯态分解同样按积分处理。

由[去质量基态上界](envelope.md#固定分块)，$m$ 充分小时基态密度上极限小于 (1) 主项的一半。在每个这样的固定质量下，对 $\beta$ 充分大，由热迹割线和固定正质量热迹上界，物理 Gibbs 态及任意热压损失 $o(1)$ 的态均有 $\langle H_{n,m}\rangle/n^2$ 严格小于 (1) 主项。例如取固定 $\beta_0>0$，用
$$
 (\beta-\beta_0)\langle H\rangle
    \le \log Z(\beta_0)+\beta E_{0,n,m}+o(n^2).
$$
于是 $-\langle F\rangle\ge c n^2$。半径二阶矩 $\le C_m n$，故 (4)、(5) 给
$$
 \liminf_n n^{-2} I(X:\mathcal F)>0,\qquad
 \liminf_n n^{-2} E_f(\rho_n)>0 .
$$
这些结论同样适用于能量密度有上述严格间隔的 $\bar j=o(n^2)$ 环境态。得到的正常数可随 $m$ 减小而消失。这里的纠缠不是热态自身的 von Neumann 熵，不能由此断言残余热熵为正。

## 独立小秩块的线性组合

令任意多个源系统的秩为 $n_a\le d_0$，源状态对各自 $U(n_a)$ 的联合玻色、费米色群**分别不变**，不要求彼此张量独立。允许对所有源的玻色实象限 $(\sqrt{n_a}X,P/\sqrt{n_a})$ 作齐次实线性组合，取目标的 $\sqrt N X$，对 Majorana 模作实正交行变换，保留所需的目标费米模。假设变换合法且目标 $\langle |X|^2\rangle\le C N$。那么
$$
 N^{-2}|\langle F_N\rangle|\le C'\sqrt{d_0/N}.
\tag{6}
$$
额外的确定玻色位移，在目标 $\bar j=o(N^2)$ 且二阶位置有界时也只给 $o(N^2)$ 的 Yukawa 期望。事实上目标费米边缘到其色平均的相对熵为 $o(N^2)$，由上述表示维数证明。对位移直接用 (2) 即可。位移平方范数至多目标二阶矩，因为源的各无迹线性坐标均值为零。

为证 (6)，色不变性使三阶相关中分属不同源的项均为零。固定一个源秩 $r$，对十八个象限的实对称协方差作正交对角化，按色基有 $\langle y_i y_j\rangle_{\rm sym}=v\delta_{ij}$。固定这个象限及两种费米指标，$\langle y_i\psi_j\psi_k\rangle$ 是无迹伴随的三线性不变量，故是 $\operatorname{Tr}(t_i t_j t_k)$ 及逆序的线性组合，系数至多 $C\sqrt{v/r}$。确实三阶置换收缩中含单点循环者为零。两种迹的实、虚部正交，平方范数由完备关系分别为 $(r^2-1)(r^2-4)/(2r)$ 和 $r(r^2-1)/2$，$r=2$ 时略去实部。与这两种张量的收缩均值至多 $C r^{3/2}\mathbb E|y|\le C r^{5/2}\sqrt v$，因为固定 Hermitian $y$ 的左乘、右乘在色空间上的 HS 范数至多 $\sqrt r |y|$，费米二次型按单粒子迹范数控制。各 $y_i$ 在固定象限内可联合测量。

设 $A_i,B_j,C_k$ 是三个输入颜色模在目标矩阵中的列，$a=v\sum\|A_i\|_2^2,\ b=\sum\|B_j\|_2^2,\ c=\sum\|C_k\|_2^2$。源与目标的两个循环收缩等于
$$
 \operatorname{Tr}_{rN}\!\left[
     \left(\sum_i t_i\otimes A_i\right)
     \left(\sum_j t_j\otimes B_j\right)
     \left(\sum_k t_k\otimes C_k\right)\right]
$$
或在某一侧取转置后的同式。用三个 HS 范数乘积、源系数界及目标的 $1/\sqrt N$，贡献至多 $C\sqrt{abc/(rN)}$。$b,c\le C r^2$，故至多 $C\sqrt{r/N}(a+b+c)$。$v=0$ 的项直接删去。所有源上的 $\sum a\le C N^2$ 由目标位置二阶矩和源色不变性，$\sum b,\sum c\le C N^2$ 由正交行。空间及自旋指标个数固定，求和得到 (6)。

所以单纯将 $o(N)$ 秩的小块经齐次线性玻色变换和正交费米变换放大，不能在上述小质量低温窗逼近物理热压。结论不排除固定比例的大块或非线性、含实际色关联的复合。正是 (1) 中保留的正玻色代价使丢失三阶循环成为可量化的限制。
