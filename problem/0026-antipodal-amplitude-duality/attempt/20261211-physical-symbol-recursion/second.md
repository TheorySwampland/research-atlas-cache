# 第一共线幂的次高长度也满足反序

旧单元 work/first-power-sewing.md 比较了 $v$ 一次项在 $L$ 圈的长度 $2L-1$ 分量。本节比较**下一层 $2L-2$**，同时保留任意 $\log v$ 次数。两端有不同的来源。振幅需要物理圈的实部，即第二次变分，还需要指定 BDS-like 比率的普通 Steinmann 条件。形状因子需要原来因降长而去掉的有理核，以及局域谱处方的次级影响。最后可用软角正则性唯一消去处方歧义，无须计算各次固定圈的高阶捏合留数。

这是条件性的、每一圈都适用的第一幂定理。它增加了实际比较的符号信息。对固定圈的所有词，比较仍未完成。

## 表述

取 $u$ 固定，$b=1-u$，$v\to0$，$w=b-v$。记

$$
q=g^2,\qquad A=b/u,\qquad U=[u],\quad B=[b],\quad
X=B-U,\quad C=B+U,\qquad L_v=\log v,\quad J=A+A^{-1}.
$$

普通函数乘积在词上用 shuffle，$L_v$ 作普通形式多项式变量，次数也计入长度。将 $U,B$ 读作切向起点固定的 HPL 字母，作为实对数时分别表示 $\log u,\log b$。记 $\partial_C$ 为以 $C,X$ 作基、在**最右**删去 $C$ 的算子，$\partial_v^\ell=\partial/\partial L_v$。前者等于用 $U,B$ 作基时两种最右删字之和的一半。因为 $L_v$ 只按 shuffle 插入，删字与 $\partial_v^\ell$ 都是导子。

定义 $\mathcal W(q,L_v)$ 为 [DDP 能标及物理谱公式](regge.md) 中下式逐阶取最大长度的结果，

$$
q\,\mathcal I_A\!\left[\Phi_{\rm Reg}\exp(-\omega L_v)\right],
\qquad a_{\rm DDP}=2q .
\tag{1}
$$

变换包括 $\pi^{-1}\sum_n(-1)^n\int d\nu\, A^{2i\nu}/(\nu^2+n^2/4)$，用 DDP 的零自旋处方。取 $q^L$ 时保留总长度 $2L-1$，故 $\mathcal W=2q C+O(q^2)$。设

$$
\tau=\tfrac12\operatorname{rev}\mathcal W-qC .
$$

反序作用在 $U,B$ 词，$L_v$ 作为 shuffle 因子保持。对 $L\ge2$，比较下列两个量。

1. 物理三点连通余项 $R_3$ 的 $[v]$ 系数。
2. 以 $\operatorname{rev}\mathcal S_{2L}(\phi^*R_6^{(L)})$ 作最高张量，对应纯迭代积分在 $v$ 一次项的无正权常数展开。这里只对振幅作反序，不把它用作三点输入。

在下面的输入下，两者长度 $2L-1$ 及 $2L-2$ 的分量分别相等，均为下列两式的 $[q^L]$，

$$
\boxed{\quad h_1=\frac{\tau}{ub},\qquad
h_2=2\partial_C\tau-J\partial_v^\ell\tau
        +2q L_v J\tau+4q^2 L_v(A B+A^{-1}U).\quad}
\tag{2}
$$

第二式明确含一个只在两圈需要的项。各长度是按有理函数分开的边界词系数，取 $v$ 正幂时自然出现有理前因子。公式也可读作真实 HPL 函数按 $u=0$ 正实单位切线展开的两个最高变量长度，采用下述无一次常数约定。整个 $R_3$ 若也有标准纯六线表示且没有额外的权一常数乘低一权项，则给出其完整符号推出的同两层。

### 输入

* 振幅端采用 [绕行](winding.md)、[实线极限](regge.md)、[首对约束](steinmann.md) 的微扰输入，且限制后有纯六线表示。欧氏余项的普通软边界为零。物理 Regge 公式采用 [DDP §2](https://arxiv.org/pdf/1207.0186v2) 加 [BCHS 的全阶谱](https://arxiv.org/pdf/1407.3766v2)，传播谱在此约定实，宇称配对后实线系数实。这里只把定圈通用横向点上的因子化当作物理输入。
* 形状因子端采用 [完整软角的约定](mirror.md)，包括第一幂三类配对、严格共线余项消失以及物理 $G=G_{\rm oct}$。最后一项可分别换为 [热多项式](thermal.md) 或 [一般二次型的条件](quadratic.md)。三点侧的第一幂积分本身有 HPL 表示，在这一侧的计算不要求其完整两变量符号已知。
* 复用 Topic 旧单元提交 98a594a 的 work/period-free-bes.md、period-free-dispersion.md、localized-free-fusion.md、all-log-bfkl-word.md 的无正权常数源和词变换。具体需要的等式在下文重述。它们比较的是谱和双点原函数，未使用两环以上的三点余项值。取两个最高长度时，正权核常数、单腿对数核的端点常数及 cusp 的高圈部分至少降二，见下文。无需引入一般的超越常数代数独立性猜想。

## 振幅端

### 从实部读两次变分

记 $R$ 为振幅限制余项的最大符号级数，逐圈按 $q$ 分级。$\Phi$ 为普通 $v=0$ 边界的零幂映射，保留 $L_v$，$\lambda=\nu_{y,\mathrm{left}}/2$ 用 [绕行式 (3)](winding.md) 的法向圈。定义

$$
T=-\Phi\lambda R,\qquad \mathcal J=\Phi\lambda^2 R .
$$

沿正室将基点输送到 $B_{\rm Gram}=0$ 的小圈，实支下复共轭将逆圈变正圈。因此顺时针物理圈的虚部用 $M_y^{-1/2}-M_y^{1/2}$ 的一半，实部减欧氏值用 $(M_y^{-1/2}+M_y^{1/2})/2-1$。后者没有一次变分，对权 $2L$ 的最高可能长度是 $2L-2$。写 $p=i\pi$，虚部连同 $i$ 的最高项是 $2pT$，实部的最高项是 $2p^2\mathcal J$。这说明为什么仅用单圈的实部便能读出第二层，也避免把定值 $\pi$ 误当作可以自由变化的变量。

物理公式在所需长度只须展开至

$$
R_{\circlearrowright y}
=\log\!\left[\cosh(2pq X)+p\mathcal W(L_v+p)\right]-2pq C.
\tag{3}
$$

这里的等号逐项限于上述两个最高长度。能标对数按 [实线极限](regge.md) 化简。$p$ 的三次及以上只留更短长度，$\delta$ 和 Regge 极点频率的高阶 cusp 项也一样。逐阶 $\Phi_{\rm Reg}$ 和 $\omega$ 的实性在取实部时很重要。由 (3) 得

$$
T=\mathcal W/2-qC,\qquad
\mathcal J=\partial_v^\ell T+q^2X^2-(T+qC)^2 .
\tag{4}
$$

因此 $\tau=\operatorname{rev}T$。特别地 (4) 的二次项来自取对数，不能将 Regge 比率和余项混用。

### 第二槽消元

写 $a_i=u_i/(u_j u_k), d_i=(1-u_i)/u_i$，以 $R_{ij},R_{i;j}$ 表示分别固定首对 $d_i d_j,d_i a_j$ 的系数，$D_{ij}=\Phi R_{ij}, E_{ij}=\Phi R_{i;j}$。在边界上

$$
\Phi(d_u,d_v,d_w)=(X,-L_v,-X),\qquad
\Phi(a_u,a_v,a_w)=(-X-L_v,L_v-C,X-L_v).
\tag{5}
$$

由 $\Phi R=0$ 与首槽类，$\Phi R_{d_v}=0$，$\Phi R_{d_u}=\Phi R_{d_w}=T$。[首对定理](steinmann.md) 及首槽可积性给 $E_{ii}=0$。普通 Steinmann 用在 $\widetilde A_6$ 上。其形式对数最大张量为

$$
R-q\sum_{i\ne j} d_i\otimes a_j .
$$

在边界上三条 $d_i$ 首槽尾为 $H_u=T+2qU,\ H_v=2qL_v,\ H_w=T+2qB$。对 shuffle 指数取两次首槽导子，再约去指数本身，得到

$$
D_{ij}=-H_i H_j\qquad(i\ne j).
\tag{6}
$$

故 (4) 末式是 $\mathcal J=\partial_v^\ell T+D_{uw}$。

为避免首尾混淆，暂记 $T_C,T_X$ 为 $C,X$ 的**最左**删字，$T_L=\partial_v^\ell T$。由 (5) 分别比较三个首槽尾可得

$$
\begin{aligned}
 E_{vu}-E_{vw}&=D_{vu}-D_{vw},&
 E_{vu}+E_{vw}&=-D_{vv},\\
 E_{uv}=E_{wv}&=-T_C,&
 E_{uw}&=-T_C-D_{uv}-T_L,\\
 E_{wu}&=-T_C-D_{wv}-T_L,&
 D_{uu}&=T_X+D_{uw}+T_C+D_{uv}+T_L,\\
 D_{ww}&=-T_X+D_{uw}+T_C+D_{wv}+T_L .
\end{aligned}
\tag{7}
$$

$\lambda$ 在 $d_u,d_v,d_w$ 上取 $(-1,1,-1)/2$，在 $a_v$ 上取 $-1$，另两个 $a$ 上为零。故

$$
4\mathcal J=D_{vv}+4D_{uw}-D_{uv}-D_{wv}+2T_L-2T_C,
\qquad
D_{vv}=2T_L+2T_C+D_{uv}+D_{wv}.
\tag{8}
$$

### 反序后的第一幂

对任意六线词的 $v$ 导数，按 $a_u,a_v,a_w,d_u,d_v,d_w$ 顺序，$1/v$ 留数与常数项分别是

$$
\eta=(-1,1,-1,0,-1,0),\qquad
r=(1/b,1/b,-1/b,0,-1,1/(ub)).
$$

一个固定末槽给一次导数，恢复第一幂时用 $(1+\partial_v^\ell)^{-1}$，见旧单元 work/boundary-full-jet.md 式 (1)–(4)。对反序词，就是先从 $R$ 的最左读槽。最高层只读 $r$，下一层读 $\eta\otimes r$，另减去前一层的 $\partial_v^\ell$。于是

$$
h_1=\tau/(ub),\qquad
h_2=\operatorname{rev}\left[
 D_{vv}-D_{vw}/(ub)-(E_{vu}-E_{vw})/b-T_L/(ub)
\right].
\tag{9}
$$

代入 (6)–(8)，用 $1/(ub)=J+2$，即得 (2)。至此只用了振幅信息。

## 形状因子端

### 两腿源与词

为使外部变量和内部词可区分，在原函数的自由代数中取 $X,Z$ 两字母，最终 $Z\mapsto U,\ X\mapsto B-U$。引入共同时间 $\mathbf t=(t_0,t_1,\ldots)$，

$$
\begin{aligned}
 S&=X+2Z,\qquad \Theta=\sum_{m\ge0}t_m X^{m+1},\\
 \mathscr A&=\left(\cosh(\Theta/2)-S\,\sinh(\Theta/2)/X\right)^{-1},\\
 Q&=\mathscr A\left(S\cosh(\Theta/2)-X\sinh(\Theta/2)\right).
\end{aligned}
$$

这里除以 $X$ 仅表示去掉幂级数中公有的一个 $X$。令 $\delta_Z$ 把一个 $Z$ 换成标记并对所有位置求和，结果保留标记前、后两个独立词。直接微分给 $\delta_Z Q=2\mathscr A\,\delta Z\,\operatorname{rev}\mathscr A$。记 $\mathsf L,\mathsf R$ 为左、右连接 $X$，$\mathsf M_X$ 为 shuffle 乘 $X$。令

$$
\begin{aligned}
 z(X)&=\frac{\sqrt{1+4qX^2}-1}{2gX},\qquad z_l=z(\mathsf L),\quad z_r=z(\mathsf R),\\
 \Delta_j&=\sum_{m\ge0}[X^m]\frac{z(X)^j}X\,\partial_{t_m},\\
 \mathcal H&=\exp\left(-\sum_{j\ge1}\frac{(-1)^{j-1}}{j}\Delta_j^2\right),\\
 \mathcal F&=\frac{(1-z_l^2)(1-z_r^2)\sqrt{1+z_l z_r}}
                   {[(1+z_l^2)(1+z_r^2)]^{3/4}},\\
 \mathcal P&=\sum_{j\ge0}\frac{(g/2)^j}{j!}\mathsf M_X^j(z_l+z_r)^j,\\
 P&=\left.\mathcal P\mathcal F\mathcal H Q\right|_{\Theta=t z(X)/g},\qquad
 t=2qL_v .
\end{aligned}
\tag{10}
$$

对 $P$ 用实线完成 $\mathcal C(w)=\sum_{w=rs}r\shuffle\operatorname{rev}(s)$。旧单元 work/all-log-bfkl-word.md 的输入等式是

$$
q\,\mathcal C(P)=\operatorname{rev}\mathcal W .
\tag{11}
$$

下面将 $q\mathcal C(P)/2$ 暂记为 $Y$，计算形状因子本身时不代入振幅。

说明所用的两个谱推导。标量单腿去掉 $\operatorname{sech}\sigma$ 后，$\psi(1/2\pm ir)-\psi(1)$ 的对数差分核分别为旧单元 work/first-power-conditional-closure.md 式 (9)，其均值在词上为 $\mathsf L_0$，半差为 $-\mathsf L/2$。取与 $\mathsf M_X$ 的交换子即给高阶导数。由 work/ope-word-hierarchy.md 的交换恒等式，所有对称源模作用于单腿单位函数的生成元为 $\mathscr A$，共同时间作用于两腿。Bessel 系数的 Lagrange 反演给出 $z(X)$。双腿对称源之和的平方给 $\mathcal H$，热部分、初等测度和 CDD 给 $\mathcal F$，先乘动量插入再乘外部普通对数给 $\mathcal P$。这些步骤在 work/period-free-bes.md 式 (7)–(20) 中逐源列出。独立的 BCHS 变换中，能量标记和能量的快度导数变成同一组共同时间导子。两个大根的倒数变为 $iz_l/g,iz_r/g$，测度有理部分给 $\mathcal F$，二次指数给 $\mathcal H$，保留 Fourier 坐标变化给同一顺序的 $\mathcal P$。这是 (11) 所用的谱变换输入，不依赖 (2)。

从 (10) 到局域两物种使用旧单元 work/localized-free-fusion.md 的整数位移。理由是将标量源腿置于 $r\pm ij/2$ 时，$j=1,2$ 分别给费米子和胶子的平均源，差别仅在源的整体号及奇偶号。这里可将每个 BES 逆核换为单位阵，改动至少带权二常数。热源的差在整数位移时为零。单腿初等指数的其余差由 $\int(J_0(2gx)-1)\cos(rx)\,dx/x=\log(r/X_{\rm Zh}(r))$ 的大根展开补齐，正好给局域测度的 Zhukowski 因子。固定阶乘子不增加其它极点位置。

### 为什么下一层仍可使用这些词

单腿 HPL 在正区间中取实代表，按 $0,1$ 作切向正规化。三种运算均保持相应纯权。单腿的两种差分积分把 HPL 增加一权。多伽马导数由与坐标对数的交换子取得，每次再增一权。初等项以及谱乘子由这些操作的乘积得到。每次从实端点取来的正权常数为 $0,1$ 字母的正规化值，没有非零权一值。Bessel 热核的非恒等项及其它正权源常数也从权二开始。因此在总源权 $d$ 时，用词替代真实函数的误差长度至多 $d-2$，一次单极点或有限部积分后至多 $d-1$。对于 $q^L$ 所需的 $d=2L-2$，不影响 (2)。高圈 cusp 归一化改动亦在此界之下。这里不把 $\pi\tanh \pi r$ 当作常数，已用两种 digamma 的差处理。

### 双点函数

写 $0<x<1$，

$$
p_1=\frac{x}{A+x},\quad p_2=\frac1{1+Ax},\quad
K(x)=\frac1x-\frac1{x+A}-\frac1{x+1/A}.
$$

对词 $w$ 定义双点函数
$\mathbb B(w)=\sum_{w=rs}H_r(p_1)H_{\operatorname{rev}(s)}(p_2)$。
$H$ 表示上述 HPL，其中 $Z=[p]$，$X=[(1-p)/p]$。对带标记词 $r\,\delta Z\,s$，只取对应一项 $H_r(p_1)H_{\operatorname{rev}(s)}(p_2)$，记作 $\mathbb B_\bullet$。置

$$
G=\tfrac12\mathbb B_\bullet(\delta_ZP),\qquad
U_*=\tfrac12\mathbb B_\bullet(\delta_{ZZ}P).
$$

$\delta_{ZZ}$ 是将相邻的一块 $ZZ$ 换成一个标记求和，允许所有出现位置。沿本曲线两腿的 $X$ 微分相消，于是

$$
\partial_x\mathbb B(P)=2K(x)G,\qquad
\mathbb B(P)|_{x=1}=\mathcal C(P)
\tag{12}
$$

在所取长度成立。$G$ 是所需双腿乘子。注意外部 $\log A$ 在双点曲线上是两腿 $X$ 对数之和的一半，与 $x$ 无关。标记一个 $Z$ 后仍有这个关系，因为 shuffle 的额外 $X$ 只能在标记两侧。

产生 $U_*$ 的两个办法是从 $G$ 的任一腿删去最右的 $Z$，所得完全相同。这使得

$$
\partial_x G=\frac{V_*}{x}+K(x)U_* ,
\tag{13}
$$

其中 $V_*$ 是两腿删去最右 $X$ 后之差，权也比 $G$ 低一。关键的新式为

$$
\boxed{\qquad U_*=(2qL_v-\partial_v^\ell)G .\qquad}
\tag{14}
$$

证明先在未热演化的 $\mathscr A$ 上删最右 $Z$。由几何级数解，只有 $S\sinh(\Theta/2)/X$ 的尾项 $t_0 Z$ 贡献，所以 $\mathscr A^Z=t_0\mathscr A$。故 $\delta_{ZZ}Q=t_0\delta_Z Q$，在两个标记位置均如此。对 $\mathcal H$ 作交换，

$$
\mathcal H\, t_0=(t_0-2g\Delta_1)\mathcal H,\qquad
\left.\Delta_1\right|_{\Theta=t z(X)/g}=g\partial_t .
$$

最后一个等号表示求偏导后再限制到轨迹，右侧为沿该轨迹求导。左右连接 $X$ 不参与相邻块。对 $\mathsf M_X$，若插入位置切开所标两字母，就不再是 $ZZ$，故只有插在整块两侧的项保留，标记运算正好交换。于是 (14) 成立。若把热演化与 $t_0$ 的乘法顺序颠倒，将丢掉整个 $-\partial_v^\ell$ 项。

### 有理核及其余项

把三种 Born 核相加，分别为

$$
\frac{-4A(x-x^2/2)}{(A+x)(1+Ax)},\quad
\frac{2A(x+x^{-1})}{(A+x)(1+Ax)},\quad
\frac{-A(x^2+x^{-2})}{(A+x)(1+Ax)} .
$$

总和是 $K(x)/(ub)+1-x^{-2}$。前者来自标量 Green 卷积，另两者对应相对位移 $j=1,2$ 的 $\cosh(j\log x)$ 核，分别乘 $1/2,-1/4$。因而要计算

$$
q\,\operatorname{FP}\int_0^1\left(\frac{K(x)}{ub}+1-x^{-2}\right)G\,dx
\tag{15}
$$

与物理处方之差。有限部指在共同下限中取幂对数常数项。

有一类余项暂可不算。它们在每个固定长度上都是

$$
P_0(X,L_v)+A P_+(X,L_v)+A^{-1}P_-(X,L_v)
\tag{16}
$$

的齐次普通对数多项式组合。这里 $X=\log A$。说明所有处方差为何确属此类。

* $x=0$ 时 $p_1\to0,p_2\to1$，两腿的零次对数只含 $\log x\pm\log A$，乘端点常数。$K$ 的原函数下端乘 $1/(ub)=2+A+A^{-1}$，因而属于 (16)。
* 对 $|\Re j|<1$，$\cosh(j\log x)$ 的坐标卷积由 Fourier 变换等于移位 $r\pm ij/2$ 的谱积分。带已展开的多伽马乘子仍然成立。每一固定阶在端点有幂对数展开，故 $j$ 的亚纯延拓常数项等于坐标有限部。谱轮廓经过 $j=1$ 时穿越首个热极点，到 $j=2$ 时与下一极点重合。具体地，穿越线为 $r=\pm i(1-j)/2$，其在两个整数处只到达 $0,\pm i/2$。其它热极点从更远处出发，未穿过实轴。小片或实轴处方限于既定的局部接触项。与固定整数实轴轮廓的差只来自这些小圈或分布，见旧单元 work/born-pinch-counterterm.md 式 (3)–(9)。升高局部极阶只多取导数。$e^{2ir\log A}$ 在这些中心给 $1,A^{\pm1}$，其余都是 $\log A,L_v$ 的有限多项式。故无需指定 (16) 系数，即使高阶捏合有限部不直接为零也足够。

由 (12)，(15) 中 $K/(ub)$ 部分给 $Y/(ub)$ 加 (16)。一次降长没有其它项。另对剩余有理核分部积分，

$$
\begin{aligned}
\operatorname{FP}\int_0^1(1-x^{-2})G\,dx
={}&\operatorname{FP}[(x+x^{-1})G]_0^1\\
 &-\operatorname{FP}\int_0^1(x+x^{-1})\partial_xG\,dx .
\end{aligned}
\tag{17}
$$

若 $G$ 为总长度 $d$，下限的 $x^1$ 系数至多长 $d-1$。上限给 $2G(1)=\partial_C\mathcal C(P)$，因为对完成词删最右 $Z$ 有两种末腿选择，而 $\partial_C$ 为该删字的一半。积分内 $V_*$ 的核 $1+x^{-2}$ 有有理原函数，不能增一长。对 $U_*$ 的核，三个有限简单留数给

$$
-(x+x^{-1})K(x)=J K(x)+1-x^{-2}.
$$

例如在 $x=-A,-1/A$ 时 $x+x^{-1}=-J$，在零点的简单留数为 $J$。结合 (12)、(14)，(17) 对所求长度给

$$
2\partial_C Y + J(2q L_v-\partial_v^\ell)Y
\tag{18}
$$

加 (16)，已恢复整体 $q$。这项再进行任何一次只含有理原函数的分部积分都会降到更短长度。

## 用双软极限固定全部接触项

下面不用振幅的软因子化来规定三点端。先证明 $\tau_*=Y-qC$ 每个圈次在 $u=0$ 或 $b=0$ 的零幂最高对数为零。取 $B=0$ 或 $U=0$ 的单字母商，$S=\pm X$，所有时间流静止。左右连接相同，$\mathcal F$ 把 $X$ 变成 $f(x)=x(1-z^2)^2/(1+z^2)$，其中 $z=z(x)$。$\mathsf M_X$ 对 $x^r$ 给 $(r+1)x^{r+1}$，故动量算子后 $x^N$ 的系数是

$$
[x^N] f(x)(1+gxz)^N
=g^{N-1}\operatorname{Res}_{z=0}z^{-N}dz=\mathbf1_{N=1},
$$

用 $x=z/(g(1-z^2))$。符号负号随 $S$ 的选择保持。实线完成按单字母长度乘 $2^N$，故只有 $qC$ 存留。这个计算也是旧单元 work/period-free-zero-mode.md 的逆换元。

由 [双软正则性](soft.md)，物理 $[v]R_3^{(L)}$ 在 $u\to0$ 的 $u^{-1}$ 和 $u^0$ 项全部为零。另一端同理，先换用 $w$ 固定的 $v$ 展开，因为 $[v^0]R_3=0$，第一幂没有坐标改动。于是长度 $2L-1$ 上，$Y/(ub)$ 已经没有任何禁止的零幂或负幂同长度对数，(16) 在两端的 $u^{-1},b^{-1}$ 系数先迫使 $P_\pm=0$，再由零次项得 $P_0=0$。这里及以下只取 $L\ge2$。即使未给出接触项次数上界，定圈也只有有限次，先从超过 $2L-1$ 的最高次以同一两端条件向下归零即可。

对 $2L-2$ 长度，(18) 与下式只差 (16)，

$$
2\partial_C\tau_*-J\partial_v^\ell\tau_*
   +2qL_v J\tau_*+4q^2L_v(AB+A^{-1}U).
\tag{19}
$$

事实上在 $q^2$ 差为 $2q^2L_v(A-A^{-1})X$，方向取 (19) 减 (18)，更高阶没有差。现在检查 (19) 确实满足端点要求。$u^{-1}$ 的同长度对数为零，因 $\tau_*$ 的零幂最高项为零，且 $B$ 在 $u=0$ 消失。$b^{-1}$ 同理。检查 $u^0$ 时，**必须计入更长一层的第一次幂**。用 $\Psi$ 表示 $u=0$ 的切向首项。由 $d\tau_*=\tau_*^U d\log u+\tau_*^B d\log b$ 在切向字母部分的微分，

$$
[u^1]\tau_*\big|_{\text{降一长}}=-\Psi(\tau_*^B),
\qquad \Psi(\tau_*^U)=0 .
$$

右上标在最右删字。前一式因为乘 $1/u$ 的 $\tau_*^U$ 的正幂还会多降一长。于是第一层 $\tau_* /(ub)$ 给 $-\Psi(\tau_*^B)$，恰与 (19) 的 $2\partial_C\tau_*$ 零次项抵消。其余项含 $A$ 时到零幂还要再降一长，含 $A^{-1}$ 时在此端为零。另一端交换两字母即可。所有更短 HPL 的端点展开都不会升长，故实际的长度 $2L-2$ 层与 (19) 的差 (16) 必为零。

由 (11) 有 $\tau_*=\tau$。这完成两个长度的独立推导。除去旧谱变换输入，新的论证只用同一阶和前一阶的边界词。特别是最后的 $q^2$ 项由端点与有理前因子决定，不能在两个谱量之间随意分配。

## 独立有限核验

[check_second.py](check_second.py) 只读旧单元 work/physical-connection.json 中三点端的矩阵及 work/three-loop-target.json 的独立三圈余项。用两个末槽直接求第一幂的两个长度，再用第一层验证 (2) 的第二层。不用振幅数据，也不把这项检查充作谱证明。命令为从 Research 根运行

~~~sh
uv run python research-atlas-cache/problem/0026-antipodal-amplitude-duality/attempt/20261211-physical-symbol-recursion/check_second.py Topic/planar-n4-amplitude/research/antipodal-amplitude-duality/work
~~~

| 圈数 | 余项原始六线词数 | $\tau$ 词数 | 次高长度差的非零系数数 |
| --- | ---: | ---: | ---: |
| 2 | 84 | 8 | 0 |
| 3 | 4770 | 130 | 0 |

这仍只涉及一次共线幂的两层。更低长度牵涉更长的边界首槽序列，不由一次圈实部和虚部两项直接给出。
