# 从三点 Ward 恒等式到正则例外表示

**定理（Atlas #92）。** 取题设中任一个单 ADE 型在共形原点的相互作用 $(2,0)$ SCFT，使用其平直六维空间上的幺正径向量子化。令 $M$ 为物理零态商中真空局域算符（含后裔）对指定极小超荷的上同调，取能量本征空间的代数直和。则在 $M$ 上存在保物理宇称的正则形式 $E(3|6)$ 表示，沿题设嵌入限制为原有 $\mathfrak{osp}(6|2)$ 作用，湮灭真空，且每个向量被某个 Taylor 尾部湮灭。

这里的 SCFT 取局域幺正超共形场论的通常含义。用到原理论的超共形荷及其径向伴随、物理局域场在分离点的三点 Ward 恒等式和含总 $R$ 流的应力多重态。下文分别写明其内容与用途。论证对这些给定理论统一适用，不以先构造 ADE 理论为任务，也不从孤立的残余李超代数模推断局域 Ward 恒等式。

**要点。** 例外代数和残余代数有相同的负部与零部。把残余模写成诱导模的商后，只需证明关系子模在所有一次奇一形式下稳定。这个检验只含一个待构造的奇元及一个原有的超荷，能在三点函数上完成。三点计算给出复数值的配对，甚至不需要先把它表示成向量。最终作用由商模得到。构造不要求不同最低次数的残余分量之间的所有应力多重态矩阵元均被实现。

## 1　正则代数与分次

取辛平面 $(W,\omega)$，置 $\mu(u,v)w=\omega(u,w)v+\omega(v,w)u$，$\mathfrak a=\mathfrak{sp}(W)=\mathfrak{sl}(W)$。用 $x_1,x_2,x_3$ 表示形式盘坐标，$\partial_i=\partial/\partial x_i$，$\Omega_x=dx_1\wedge dx_2\wedge dx_3$，$\epsilon_{123}=1$。先令 $f,g$ 为多项式。记

$$
V_i(f)=f\partial_i,\qquad C_A(f)=fA,\qquad
Y_i(u;f)=f\,dx_i\otimes\Omega_x^{-1/2}\otimes u .
$$

前两类为偶，末类为奇。$E_{\rm pol}$ 的偶部是向量场与 $\mathfrak a$ 值函数的半直和，向量场按 Lie 导数作用于带 $-1/2$ 次密度的一形式，函数按 $W$ 上的作用逐点作用。奇括号为

$$
\{Y_i(u;f),Y_j(v;g)\}
=\sum_k\epsilon_{ijk}\left[
 \omega(u,v)V_k(fg)-\tfrac12 C_{\mu(u,v)}(f\partial_k g-g\partial_k f)
 \right]. \tag{1}
$$

这组约定可由 [Kac–Rudakov 的五变量实现，§1](https://arxiv.org/pdf/math-ph/0012050v1#page=2) 固定。具体地，在 $t=(t_1,t_2)\in W$ 的辛基上取 $\Xi=-\Omega_x\wedge dt_1\wedge dt_2$。把 $X+A$ 送到 $X-(\tfrac12\operatorname{div}X+A)t\cdot\partial_t$，把 $Y_i(u;f)$ 送到闭二形式 $d(f\omega(u,t)\,dx_i)$。对两奇像 $\alpha,\beta$ 解 $\iota_Z\Xi=\alpha\wedge\beta$。含两个 $dt$ 的项给出 (1) 的水平向量场，含一个 $dt$ 的项给出垂直分量

$$
\tfrac12\sum_k\epsilon_{ijk}
\left[(f\partial_k g-g\partial_k f)\mu(u,v)t
 -\omega(u,v)\partial_k(fg)t\right].
$$

这给出 (1)，也固定了半密度与流项的相对符号。偶奇括号由五维 Lie 导数立即得到。允许形式幂级数即得到题设的 $E$。

令 $\mathsf e=\sum_i x_i\partial_i$，以下整数分次用 $\operatorname{ad}(2\mathsf e)$。若 $f$ 次数为 $n$，$V,C,Y$ 分别有次数 $2n-2,2n,2n-1$。写 $E_j$ 表示相应齐次部分。指定的残余子代数 $\mathfrak s$ 的奇元写成

$$
q_i(u)=Y_i(u;1),\qquad s_j(v)=\sum_{a,k}\epsilon_{ajk}Y_a(v;x_k).
$$

令 $P_i=V_i(1)$ 并简记 $C_A(1)=A$。由 (1)，

$$
\begin{aligned}
\{q_i(u),q_j(v)\}&=\omega(u,v)\sum_k\epsilon_{ijk}P_k,\\
\{q_i(u),s_j(v)\}&=\omega(u,v)(x_i\partial_j-\delta_{ij}\mathsf e)
                 +\delta_{ij}\mu(u,v),\\
\{s_i(u),s_j(v)\}&=\omega(u,v)\sum_k\epsilon_{ijk}x_k\mathsf e .
\end{aligned} \tag{2}
$$

故偶部为射影 $\mathfrak{sl}_4$ 与常数 $\mathfrak a$。例如 $s_1(v)$ 的一形式部分为 $x_2dx_3-x_3dx_2$，[Raghavendran–Williams §3.2.1，式 (3.17)](https://arxiv.org/pdf/2210.07910v1#page=33) 中的半倍基向量是这里的 $s_1(v)/2$。第 3 节核定其物理标号。特别地，

$$
\mathfrak n=\mathfrak s_{<0}=E_{<0},\qquad
\mathfrak k=\mathfrak s_0=E_0=\mathfrak{gl}_3\oplus\mathfrak a .
$$

$\mathfrak n$ 由 $q_i(u)$ 生成。还需要以下生成事实。

**引理 1。** $\mathfrak s$ 和 $E_1$ 生成 $E_{\rm pol}$。

对任意 $a$ 取 $k\ne a$ 和 $\epsilon_{ijk}\ne0$。由 (1)，

$$
\{Y_i(u;x_a),Y_j(u;x_k)\}
=-\tfrac12\epsilon_{ijk} C_{\mu(u,u)}(x_a).
$$

极化给出全部一次流。因 $[\mathfrak a,\mathfrak a]=\mathfrak a$，对单项式次数归纳得到全部多项式流。它们与 $q$ 的括号给全部奇元，再用 (1) 与常数奇元取括号并减去已知流即得全部向量场。$\square$

## 2　只用混合括号的下降原理

考虑带正定内积的分次 $\mathfrak s$ 模 $M$，内积对第一个变量反线性。设 $D=-\mathsf e$ 的谱非负，$M$ 是 $D$ 本征空间 $M_d$ 的代数直和，$D$ 自伴，$\mathfrak s_j^\dagger=\mathfrak s_{-j}$，$\mathfrak k$ 逐向量局部有限。即每个向量的 $U(\mathfrak k)$ 轨道张成有限维空间。这里及以下，$\dagger$ 为普通正定内积的伴随。用 $\rho$ 表示已有的残余作用，作用在向量上时常省略。

**引理 2（配对判据）。** 假定对每个 $y\in E_1$ 有依 $y$ 线性的奇半双线性配对 $B_y(l,b)$，即对 $l$ 反线性、对 $b$ 线性，只配对相反宇称。若对每个 $q\in E_{-1}$ 有

$$
 B_y(q^\dagger l,b)+B_y(l,qb)
 =\langle l,\rho(\{q,y\})b\rangle, \tag{3}
$$

则 $M$ 上存在延拓 $\rho$ 的 $E_{\rm pol}$ 表示。反之任何这样的表示都给出 (3)。

在 (3) 中 $\{q,y\}\in\mathfrak k$ 已知。左边两个值都只含一次 $B$。这里没有假设 $B_y$ 连续、可由向量表示或满足两个未知模之间的关系。

**证明。** 先给出可以容许任意重数的分解。令

$$
 F_d=M_d\cap\ker\mathfrak s_{>0},\qquad
 L(d)=U(\mathfrak n)F_d .
$$

$\mathfrak k$ 保持 $F_d$。由 PBW，$L(d)=U(\mathfrak s)F_d$ 为残余子模，其最小可能次数为 $d$。若 $e>d$，则 $F_e$ 与 $L(d)$ 正交。事实上 $L(d)$ 在次数 $e$ 的向量是正长度的 $\mathfrak n$ 后裔，把最左的生成元取伴随就湮灭 $F_e$。由伴随封闭，整个 $L(e)$ 与 $L(d)$ 正交。

为证这些子模在代数意义下张成 $M$，固定一个齐次向量 $v\in M_h$ 并在 $N=U(\mathfrak s)v$ 内工作。$\mathfrak s_{>0}$ 的每个齐次因子使 $D$ 至少下降 $1/2$，故 $U(\mathfrak s_{>0})v$ 有限维。再作用 $U(\mathfrak k)$ 仍有限维。用 PBW 把 $\mathfrak n$ 排在左端，固定目标次数时左端字长有界，故每个 $N_r=N\cap M_r$ 有限维。在 $N_r$ 内有

$$
 N_r=(N_r\cap F_r)\ \mathbin{\perp\!\oplus}\
 \sum_{j=1,2}\mathfrak s_{-j}N_{r-j/2}.
$$

这是因为右边后裔之和的正交补恰被所有相应伴随湮灭，且这些伴随仍保持 $N$。对 $h+\tfrac12\mathbb Z$ 中非负的次数递增归纳，得到 $v$ 是有限个上述后裔块的和。因而

$$
 M=\bigoplus_d L(d). \tag{4}
$$

整个 $M_r$ 不必有限维。也没有对一个无限维、不完备的子空间作正交投影。

固定 $d$。把 $F_d$ 作为 $E_{\ge0,{\rm pol}}$ 模，正次数作用取零。令

$$
 I(d)=U(E_{\rm pol})\otimes_{U(E_{\ge0,{\rm pol}})} F_d .
$$

由于两代数共用 $\mathfrak n,\mathfrak k$，PBW 在两侧都给出 $U(\mathfrak n)\otimes F_d$。因此 $I(d)$ 限制到 $\mathfrak s$ 恰是从同一顶层诱导的残余模，有自然的 **$\mathfrak s$ 模** 满射

$$
 \pi:I(d)\longrightarrow L(d),\qquad u\otimes b\longmapsto\rho(u)b .
$$

尚未断言它是例外模映射。对 $l,b\in L(d)$ 只保留 $B_y(l,b)$ 中 $D_l=D_b-1/2$ 的矩阵元，记为 $\beta_y$，按代数直和逐项定义。由于 $q$ 升 $1/2$、$q^\dagger$ 降 $1/2$，(3) 的左端两项恰在 $D_l=D_b$ 时同时保留，右端具有零位移。因此 (3) 对 $\beta$ 仍成立。在 $b\in F_d$ 时 $\beta_y(l,b)=0$，因为 $L(d)$ 没有更低次数。

关键等式为

$$
 \boxed{\ \langle l,\pi(ym)\rangle=\beta_y(l,\pi(m))\ }
 \quad(l\in L(d),\ m\in I(d),\ y\in E_1). \tag{5}
$$

它在 $m\in F_d$ 时两边为零。因 $\mathfrak n$ 由常奇元生成，只需对 $q$ 字长归纳。对每个 $l$ 同时作归纳，利用 $q^\dagger l\in L(d)$，得到

$$
\begin{aligned}
 \langle l,\pi(y q m)\rangle
 &=\langle l,\rho(\{q,y\})\pi(m)\rangle
   -\langle q^\dagger l,\pi(ym)\rangle\\
 &=\langle l,\rho(\{q,y\})\pi(m)\rangle
   -\beta_y(q^\dagger l,\pi(m))\\
 &=\beta_y(l,q\pi(m))=\beta_y(l,\pi(qm)).
\end{aligned}
$$

若 $m\in\ker\pi$，由 (5) 左端对所有 $l$ 为零。取 $l=\pi(ym)$ 即得 $\pi(ym)=0$。故 $\ker\pi$ 在 $E_1$ 下稳定，本已在 $\mathfrak s$ 下稳定，引理 1 遂给出整个 $E_{\rm pol}$ 下的稳定性。由 $I(d)/\ker\pi\simeq L(d)$ 把例外作用传到原来的 $L(d)$，再用 (4) 取代数直和。商映射保持次数与宇称，所得作用具有各生成元的指定位移和宇称。反向取 $B_y(l,b)=\langle l,\rho_E(y)b\rangle$ 即可。$\square$

特别地，(5) 在事后说明所保留的配对由原空间中的向量实现。推导中不需要将一个一般三点函数对第二个插入再缝合，也不必先确定两个待构造算符间的对易关系。

## 3　物理调和空间与指定作用

用 $S=J_1+J_2+J_3,\ R=R_1+R_2$。题设指定

$$
 Q=Q_{\rm hol},\qquad
 \Delta=\{Q,Q^\dagger\}=H-S-2R\ge0 .
$$

$Q$ 的能量为 $1/2$，三个自旋均为 $-1/2$，两个 $R$ 荷均为 $1/2$。见 [Chen 等，式 (24)–(26)](https://arxiv.org/abs/2601.17114v1)。对原物理能量 $h$ 作旋转与 $R$ 群的 Weyl 共轭，得

$$
 \sum_i \sigma_i J_i+2\sum_{a=1}^2\tau_a R_a\le h,\qquad
 \prod_i\sigma_i=1,\quad \tau_a=\pm1 .
$$

这些不等式先可作二次型理解。平均其余符号给 $|J_i|\le h,\ |R_a|\le h/2$。因此每个能层只有有限多个可能的紧致权。具体说，通常局域场按有限自旋分量取值。即使把能层理解成包括任意重数向量，紧致群 $\operatorname{Spin}(6)\times\operatorname{Spin}(5)$ 的酉作用也只有有限多种可能的最高权。每种类型为有限维不可约表示与任意重数空间之张量积，单个向量的紧致轨道仍张成有限维空间。等价地，若在不完备的局域态域上工作，上述有界的自伴 Cartan 算符按权格只有有限谱，权投影是多项式，根算符在此有限权集上幂零，再用 PBW 即得局部有限性。

由 $[\Delta,Q]=0$，对于 $\Delta$ 本征值 $\delta>0$ 的闭态 $b$，有 $b=Q(Q^\dagger b/\delta)$。零本征态同时被 $Q,Q^\dagger$ 杀掉，与边界正交。每个有限能量和只用有限多个权投影，所以题设的代数上同调可以直接取为

$$
 M=\ker\Delta,\qquad
 D=\frac{3H+S}{4}.
$$

在联合权调和态上翻转任意两个自旋号，减去 $\Delta=0$ 得 $J_i+J_j\ge0$（$i\ne j$），故 $S\ge0$ 且 $D\ge3H/4\ge0$。这里没有要求其余谱离散或本征值重数有限。

为明确残余生成元，使用 $\mathfrak{osp}(8|4)$ 的复模型，参见 [Drukker–Probst–Trépanier 附录 D.1](https://arxiv.org/pdf/2009.10732v1#page=34)。正交空间为 $L\oplus L^\vee$，基 $e_0,e_1,e_2,e_3$ 与 $e^0,e^1,e^2,e^3$，两个直和项全迷向，对称配对为 $b(e_a,e^c)=\delta_{ac}$。辛空间为正交和 $U\oplus W$，$U$ 有基 $v_+,v_-$，$\omega(v_+,v_-)=1$，$R$ 在其上取值 $\pm1$，在 $W$ 上取零。把 $\mu$ 的公式延用到该辛空间。取

$$
\begin{aligned}
 L_{\xi\eta}\zeta&=b(\eta,\zeta)\xi-b(\xi,\zeta)\eta,\\
 \{\xi\otimes u,\eta\otimes v\}
  &=\omega(u,v)L_{\xi\eta}+b(\xi,\eta)\mu(u,v),\\
 Q_a(w)&=e_a\otimes w,\quad Q_a^\pm=Q_a(v_\pm),\quad
 P_{ab}=L_{e_a e_b},\quad N_a=L_{e_a e^a}\quad\text{（不求和）}.
\end{aligned} \tag{6}
$$

$L$ 是庞加莱超荷的手征旋量，$e_0$ 的三个自旋均为 $-1/2$，$e_i$ 只有第 $i$ 个为 $-1/2$，其余为 $1/2$。于是 $H=\tfrac12\sum_{a=0}^3 N_a$，$H-S=2N_0$。取 $Q=Q_0^+$，$Q^\dagger=2e^0\otimes v_-$，即得 $\Delta=2(N_0-R)$。对于 $1\le i,j,k\le3$ 和 $u\in W$，令

$$
\begin{aligned}
 G_i&=Q_i^-,\qquad q_i(u)=Q_i(u),\qquad s_i(u)=e^i\otimes u,\\
 P_{0i}&=\bar P_i,\qquad P_{ij}=\sum_k\epsilon_{ijk}P_k,\\
 \{Q,G_i\}&=\bar P_i,\qquad \{G_i,G_j\}=\{q_i(u),G_j\}=0 .
\end{aligned} \tag{7}
$$

以适配旋量基的平直复坐标 $z$，$P_i,\bar P_i$ 分别对场实施 $\partial_{z_i},\partial_{\bar z_i}$。这也可从 $\bigwedge^2L$ 的六个基向量看出，互补的 $0i$ 和循环 $jk$ 是相配的复方向，欧氏实结构交换它们，公共尺度由坐标选定。

$e_i,e^i$（$i=1,2,3$）和 $W$ 构成的正交辛子代数与 $Q,Q^\dagger$ 都超对易，在径向伴随下封闭。它代表的正是残余代数。在自然超空间上 $Q$ 使 $e^0\to v_+$ 与 $v_-\to e_0$ 成为两对可缩的复形，剩下的就是上述子空间。对自然超空间取分次外平方给正交辛代数的伴随模，在特征零下取这个张量平方直和项与上同调交换。故嵌入的子代数代表整个伴随上同调。由 (6) 和 (2)，

$$
 L_{e_i e^j}\longmapsto x_i\partial_j-\delta_{ij}\mathsf e,\qquad
 D=\tfrac12\sum_{i=1}^3N_i\longmapsto-\mathsf e .
$$

两个 $s$ 的括号给射影二次场，常数 $\mathfrak a$ 保持原作用。以 $x_i\partial_j-\delta_{ij}\mathsf e$ 作为矩阵单位，线性场对常奇元、反对称一次奇元分别按标准与对偶的 $\mathfrak{gl}_3$ 作用，平移微分其系数，$x_k\mathsf e$ 把常一形式 $dx_i$ 送到 $x_i dx_k-x_k dx_i$ 并杀掉反对称一次一形式，与 (6) 一致。特别地 $D$ 自伴，$\mathfrak s_j^\dagger=\mathfrak s_{-j}$，而 $\mathfrak k$ 由紧致作用与 $D$ 给出，满足引理 2 的全部模条件。

**基底约定。** (2) 说明半倍的生成元须连同其物理标号一起换基。更一般地，在固定常数与反对称一次奇子空间的两种分次识别之间，差别是这一个像代数的分次自同构。它在常数奇部作用为 $T\otimes S_0$，其中 $S_0\in SL(W)$。这是因为 $\mathfrak a$ 是零部导出代数中唯一三维简单理想，其自同构为内自同构，消去它后由 Schur 引理得 $T$。在常一形式上取拉回矩阵 $g=(\det T)^{-1}T$ 并取 $\sqrt{\det g}=(\det T)^{-1}$，半密度作用即为 $T$。这个线性坐标变换连同 $S_0$ 延拓到整个正则代数并保持 Taylor 阶。消去后常奇元与平移逐个固定。一次奇元的像与原元之差遂被全部平移杀掉，因系数一次而为零。由 (2) 其余元也固定。因此若采用文献的另一组基，可在整个 $E$ 上预合成相应的逆变换，得到对原标号逐元相同的限制。

## 4　三点函数的使用范围

以下只用原理论对三个分离点 $\infty,z,0$ 给出的矩阵元。以 $l,b$ 记调和态，$T$ 为任意物理场，写 $\langle l|T(z)|b\rangle$。径向态与局域算符的对应使外端可以是任意物理后裔。物理零态已除去，守恒荷在这里实施其对局域算符的无穷小作用。参见 [Simmons-Duffin §2、§6–7](https://arxiv.org/pdf/1602.07982)。特别地，对原有的齐次荷 $X$，分次 Ward 恒等式为

$$
 \langle l|[X,T(z)]_{\rm s}|b\rangle
 =\langle X^\dagger l|T(z)|b\rangle
 -(-1)^{|X||T|}\langle l|T(z)|Xb\rangle . \tag{8}
$$

这里 $[X,T(z)]_{\rm s}$ 包括该荷对位置的作用。可将 (8) 读成环绕 $0,z$ 的荷减去只环绕 $0$ 的荷，后者移过 $T$ 产生所示符号。没有交换 $l,b$ 或把它们移过 $T$。取 $X=Q$ 时两项消失。对总 $R$ 流取环绕原点插入的一次完整通量，按原理论的荷定标，其值为 $\langle l|\rho(A)|b\rangle$，包括奇 $b$。这是总 $R$ 流的定义性 Ward 归一化。所求的例外模与之有何关系仍需计算。

即使只把三点函数给作分布，也毋须另设它在穿孔空间的正则性。展开有限个能量分量，再取三端有限维旋转轨道的全部分量，旋转与正缩放使它成为 $\mathbb R^6\setminus\{0\}$ 上有限维等变分布。该群作用传递。具体地，在 $\mathbb R\times S^5$ 的对数半径和角变量中，以光滑紧支撑的群近似恒等元作卷积，所得分布光滑（作用映射是浸没），而等变性使卷积只是在分量上乘一个趋于恒等的有限矩阵。取足够近的可逆矩阵即得原分布光滑。这里用旋转的双覆盖，故对旋量也适用。下文只在固定半径球面上积分这种数值函数。

对定义在 $M$ 上的齐次配对 $B$ 记

$$
 (\mathcal L_X B)(l,b)=B(X^\dagger l,b)-(-1)^{|X||B|}B(l,Xb)
 \qquad (X\in\mathfrak s).
$$

把已知算符与其矩阵元等同。直接展开两次可得 $[\mathcal L_X,\mathcal L_Z]_{\rm s}=\mathcal L_{[X,Z]_{\rm s}}$。这是配对空间上的模作用，只复合原有的荷。

## 5　一次球面积分与总流

**所用的物理多重态。** 在局域 SCFT 中，实施超共形变换的总流属于应力多重态。$R$ 流、超流、应力张量的关系见 [Córdova–Dumitrescu–Intriligator §5.1.2](https://arxiv.org/pdf/1612.00809v1#page=97)，六维 $(2,0)$ 的多重态为[同文 §5.7.2，式 (5.132)](https://arxiv.org/pdf/1612.00809v1#page=143)，另见 [Buican–Hayling–Papageorgakis §5.8.3](https://arxiv.org/pdf/1606.00810v4#page=68) 和 [Drukker 等 §3.1，式 (3.5)–(3.7)](https://arxiv.org/pdf/2009.10732v1#page=9)。取对应于物理总荷的这一多重态。即使存在多份同型多重态，也取实施总变换的组合。表中按 $\operatorname{Spin}(6)\times\operatorname{Spin}(5)_R$ 的维数记所需共形初级场，

$$
\begin{array}{c|ccc}
 H&4&9/2&5\\ \hline
 &(\mathbf1,\mathbf{14})&(\mathbf4,\mathbf{16})&
 (\mathbf6,\mathbf{10})\oplus(\mathbf{10},\mathbf5).
\end{array} \tag{9}
$$

能量四的标量为超共形初级场，循环生成该多重态，能量五还含其平移后裔。这里的 $\mathbf6$ 对应于总 $R$ 流。守恒荷的通量定标见 (8) 后的说明，只用平直空间和分离点。

在 $\mathfrak{sp}(U)\oplus\mathfrak a$ 下，

$$
\begin{aligned}
 \mathbf5&=(2,2)\oplus(1,1),&
 \mathbf{10}&=(3,1)\oplus(1,3)\oplus(2,2),\\
 \mathbf{14}&=(3,3)\oplus(2,2)\oplus(1,1),&
 \mathbf{16}&=(3,2)\oplus(2,3)\oplus(2,1)\oplus(1,2).
\end{aligned}
$$

这些分支由 $\mathbf4=U\oplus W$ 的无迹外平方与对称平方、$\mathbf5$ 的无迹对称平方及 $\mathbf4\otimes\mathbf5$ 去掉 $\mathbf4$ 得到。取 $\mathbf{14}$ 中 $R=2$ 的三重态，按第二因子的伴随表示标为 $J_A$，$A\in\mathfrak a$。它满足 $(H,S,R)=(4,0,2)$，故调和。$Q_a^+J_A=0$，因为能量 $9/2$ 无 $R=3$ 分量。又 $q_i(u)J_A$ 保持调和，落入 $\mathbf{16}$ 中 $R=2$ 的唯一双重态。由 $2\otimes3=2\oplus4$，存在依 $u$ 线性的场 $\Psi_i(u)$ 满足

$$
 q_i(u)J_A=-\Psi_i(Au). \tag{10}
$$

**下降。** 取 $\theta_i=d\bar z_i,\ \Omega=dz_1\wedge dz_2\wedge dz_3$。形式在左，奇算符穿过 $p$ 次形式时乘 $(-1)^p$。令 $K=\sum_i\theta_iG_i$，$\mathcal U_z T$ 表示把有限展开 $e^K T$ 的各个分量平移到 $z$，下标表示反全纯形式次数。于是

$$
 (\mathcal U_z T)_2=-\tfrac12\sum_{i,j}\theta_i\wedge\theta_j (G_iG_j T)(z),\qquad
 [\mathcal Q+\bar\partial,\mathcal U_z]=0. \tag{11}
$$

这里 $\mathcal Q(\eta T)=(-1)^{\deg\eta}\eta\,QT$。第二式来自 $[\mathcal Q,K]=-\sum_i\theta_i\bar P_i$，它与 $K$ 对易并抵消平移场的反全纯微分。平移指局域场的位置变换，未在无限级数态上取指数。

对闭场 $T$ 和 $f=1,x_1,x_2,x_3$ 定义数值配对

$$
 \mathcal M_f(T)(l,b)=
 c\int_{|z|=a}\Omega\, f(-z)\wedge\langle l|(\mathcal U_z T)_2|b\rangle ,
 \qquad a>0 . \tag{12}
$$

取球的外向边界定向。$c$ 将由总流一次固定。由 (8)、(11) 和 $Ql=Q^\dagger l=Qb=0$，配对后的五形式在穿孔空间闭。确实，$\Omega$ 杀掉全纯微分，反全纯微分在配对中化为零。以 $\mathcal Q+\bar\partial$ 的边界代替 $\mathcal U_z T$ 时该积分为零，因配对后的相应分量为全微分。由 (7)、(8) 得

$$
 \mathcal L_{P_i}\mathcal M_f(T)=\mathcal M_{\partial_i f}(T),\qquad
 \mathcal L_{q_i(u)}\mathcal M_f(T)=\mathcal M_f(q_i(u)T). \tag{13}
$$

第一式中对闭五形式取 $\partial_{z_i}$ 的 Lie 导数，在闭球面的积分为零，且 $\partial_{z_i}f(-z)=-(\partial_i f)(-z)$。第二式用到 $q_i(u)$ 与 $G_j$ 反对易，以及 $2$ 次下降为偶。约定零多项式给零配对。

**引理 3（物理归一化）。** 可以选取一个 $c\ne0$ 使 $\mathcal M_1(J_A)(l,b)=\langle l|A|b\rangle$，同时适用于所有 $A,l,b$。

**证明。** 令 $E_\pm\in\mathfrak{sp}(U)$ 把 $v_\mp$ 送到 $v_\pm$ 且杀掉 $v_\pm$，$[E_+,E_-]=R$。写 $h_A=E_-J_A$，$U_{ab}=Q_a^-Q_b^-J_A$。后者在 $a,b$ 反对称，故为向量，且在第二因子为 $R=0$ 的三重态。由 (9) 和分支，记总流为 $j_A$，有

$$
 U_{ab}=a_0(j_A)_{ab}+b_0P_{ab}h_A .
$$

$E_+U_{ab}=P_{ab}J_A$，而 $E_+j_A=0,\ E_+h_A=2J_A$，故 $b_0=1/2$。

需证 $a_0\ne0$。模去平移后，向量投影在两超荷的 $R$ 指标上对称。由循环生成性，能量五的向量流必由两超荷产生，因为平移只能给 $\mathbf{14}$。所以有非零的 $\operatorname{Spin}(5)$ 等变映射 $\mathbf{10}\otimes\mathbf{14}\to\mathbf{10}$。写输入为五维正交空间上的反对称矩阵 $X$ 和无迹对称矩阵 $T$，这个映射正比于 $XT+TX$。为见唯一性，先对角化实对称的 $T$。$-\mathrm{id}$ 在这些张量上平凡，故也有 $\mathrm O(5)$ 等变性。对角符号变换使第 $ij$ 分量只能依赖 $X_{ij}$，再用置换对称和无迹性使其系数正比于 $T_{ii}+T_{jj}$，最后复线性延拓。在 $(U\otimes W)\oplus\mathbb C$ 中取 $X=E_-\otimes1$、$T=E_+\otimes A$ 并在末项补零，正对应于所取的两个负荷与最高权标量，均允许非零基底因子。两辛形式之积给出第一项的正交形式，$XT+TX=1\otimes A$ 在该项上非零（$A\ne0$）。故所取分量的流系数不消失。

对向量 $V$ 写 $V_{ij}=\sum_k\epsilon_{ijk}V_k,\ V_{0i}=V_{\bar i}$，以 $d\Sigma$ 表示球面测度，定义

$$
 \Phi_+(V)=\int_{|z|=a}\sum_i z_i V_i(z)\,\frac{d\Sigma}{a},
 \qquad
 \Phi_-(V)=\int_{|z|=a}\sum_i\bar z_i V_{\bar i}(z)\,\frac{d\Sigma}{a}.
$$

以下等式均在调和 $l,b$ 之间取矩阵元。两者之和为径向通量，统一度量因子吸收进 $j_A$ 的定标。在 (12) 中令 $c=1$，$f=1$，$T=J_A$，得到的只是 $\Phi_+(U)$ 的非零常数倍。对循环 $(i,j,k)$，$\Omega\wedge\theta_i\wedge\theta_j$ 与 $\iota_{\partial_{\bar z_k}}\operatorname{vol}_{\mathbb R^6}$ 成同一比例，后者在球面上正比于 $z_k\,d\Sigma/a$。

由 $Qh_A=-Q_0^-J_A$ 有

$$
 Q(G_i h_A)=\bar P_i h_A-U_{0i},\qquad
 a_0(j_A)_{0i}=\tfrac12\bar P_i h_A-Q(G_i h_A).
$$

最后的 $Q$ 边界在 (8) 中消失。另一方面，$\Phi_+(Ph_A)-\Phi_-(Ph_A)=0$，因差为同时相位旋转切向导数的积分，球面测度在该旋转下不变。因此

$$
 \Phi_+(U)=a_0\Phi_+(j_A)+\tfrac12\Phi_+(Ph_A)
          =a_0\big(\Phi_+(j_A)+\Phi_-(j_A)\big).
$$

由原理论的完整总流 Ward 归一化，取 $c$ 为以上共同非零系数的倒数即可。$\square$

## 6　从 Ward 等式推出配对判据

写 $\mathcal C_A(f)=\mathcal M_f(J_A)$，$\mathcal Y_i(u;f)=\mathcal M_f(\Psi_i(u))$。由 (10)、(13) 及引理 3，

$$
\begin{aligned}
 \mathcal C_A(1)&=\rho(A),&
 \mathcal L_{P_k}\mathcal C_A(x_a)&=\delta_{ka}\rho(A),\\
 \mathcal L_{q_i(u)}\mathcal C_A(x_a)&=-\mathcal Y_i(Au;x_a).
\end{aligned} \tag{14}
$$

**一次奇元的反对称部分。** 对 $s=s_j(v)$ 有 $B_r=\{s,G_r\}=\delta_{jr}\mu(v,v_-)$，且

$$
 \{s,Q\}=0,\qquad [s,\bar P_r]=-[Q,B_r],\qquad
 [s,P_k]=-\sum_i\epsilon_{ijk}q_i(v).
$$

$B_r$、$[s,\bar P_r]$、$[s,P_k]$ 均与 $G_i$ 超对易，由 (6)、(7) 可直接检验。令 $\mathcal S$ 按 (11) 中的形式约定作用。将 $s$ 移过平移与 $e^K$，得到

$$
\begin{aligned}
 \mathcal U_z^{-1}\mathcal S\mathcal U_z
 &=\mathcal S+\sum_k z_k[s,P_k]
    +\sum_r(\bar z_r[s,\bar P_r]-\theta_rB_r)\\
 &=\mathcal S+\sum_k z_k[s,P_k]
    -[\mathcal Q+\bar\partial,\sum_r\bar z_rB_r]_{\rm s}.
\end{aligned} \tag{15}
$$

第一行的 $-\theta_rB_r$ 来自奇荷穿过一形式。公式仅为平移场的有限伴随变换。作用于 $J_A$ 后，$\mathcal S J_A=0$ 因其为超共形初级场。最后一项乘回 $\mathcal U_z$ 后由 (11) 与 $QJ_A=0$ 成为总微分，其 (12) 积分为零。因此

$$
 \mathcal L_{s_j(v)}\mathcal C_A(1)
 =-\sum_{i,k}\epsilon_{ijk}\mathcal Y_i(Av;x_k).
$$

右侧的负号来自测试函数 $x_k$ 取值 $-z_k$。左侧由引理 3 为 $-\rho(s_j(Av))$。取遍 $Av$ 得

$$
 \sum_{i,k}\epsilon_{ijk}\mathcal Y_i(v;x_k)=\rho(s_j(v)). \tag{16}
$$

**一般混合括号。** 对 (14) 中的 $\mathcal C_A(x_a)$ 先后取两次常奇荷作用，交换次序后相加，利用 (2)，得到

$$
 \mathcal L_{q_i(u)}\mathcal Y_j(Av;x_a)+
 \mathcal L_{q_j(v)}\mathcal Y_i(Au;x_a)
 =-\omega(u,v)\epsilon_{ija}\rho(A).
$$

固定 $a$，置

$$
 T_{ij}(u,v)=\mathcal L_{q_i(u)}\mathcal Y_j(v;x_a)
              +\tfrac12\epsilon_{ija}\rho(\mu(u,v)).
$$

二维辛空间中有 $\mu(u,Av)-\mu(v,Au)=2\omega(u,v)A$，可在辛基上用任意无迹二阶矩阵核对。故 $T_{ij}(u,Av)+T_{ji}(v,Au)=0$。取 $u\ne0$、$v$ 与之独立，选 $Au=0,\ Av=u$ 得 $T_{ij}(u,u)=0$。极化后 $T_{ij}(u,v)=\omega(u,v)T_{ij}$。再用 $\omega(u,Av)=\omega(v,Au)$ 且可取非零，得 $T_{ij}=-T_{ji}$。于是存在配对 $Z_{ka}$ 使

$$
 \mathcal L_{q_i(u)}\mathcal Y_j(v;x_a)
 =\sum_k\epsilon_{ijk}
 \left(\omega(u,v)Z_{ka}-\tfrac12\delta_{ka}\rho(\mu(u,v))\right). \tag{17}
$$

对 (16) 施加 $\mathcal L_{q_i(u)}$ 并代入 (17)。由
$\sum_b\epsilon_{bjm}\epsilon_{ibk}=\delta_{jk}\delta_{mi}-\delta_{ji}\delta_{mk}$
及 (2)，流项恰好同为 $\delta_{ij}\rho(\mu(u,v))$。取 $\omega(u,v)=1$ 后得到

$$
 Z_{ji}-\delta_{ij}\sum_k Z_{kk}
 =\rho(x_i\partial_j-\delta_{ij}\mathsf e).
$$

取迹先得 $\sum_k Z_{kk}=\rho(\mathsf e)$，再得 $Z_{ka}=\rho(x_a\partial_k)$。所以 (17) 正是 (1) 在一个常奇元、一个一次奇元上的矩阵元等式。令

$$
 B_{Y_j(v;x_a)}(l,b)=\mathcal Y_j(v;x_a)(l,b)
$$

并线性延拓。这些奇配对满足 (3)。注意整个计算只将原超共形生成元作用到一个配对上，从未用两个三点积分之间的乘法。特别是，$q$ 和 $\mathcal Y$ 同为奇时 (8) 的第二项带正号，与 (3) 完全一致。

## 7　形式延拓与结论

应用引理 2 得物理 $M$ 上的多项式表示 $\rho_{\rm pol}$。在每个 $L(d)$ 上，$\mathfrak s$ 的限制经 $\pi$ 与原作用逐元相同。所有新算符的括号来自实际的 $E_{\rm pol}$ 诱导模及其稳定商，因此没有待定的标量对易项。

对 $v\in M_d$，将形式元按 $\operatorname{ad}\mathsf e$ 的权写为 $X=\sum_{\lambda\ge-1}X_\lambda$，定义

$$
 \rho_E(X)v=\sum_{\lambda\le d}\rho_{\rm pol}(X_\lambda)v .
$$

每个 $X_\lambda$ 都是多项式，且把 $M_d$ 送到 $M_{d-\lambda}$。右边有限，属于原来的物理上同调。计算两个输入的括号与两种次序的复合时，两个输入都可以截到 $d+1$，因为另一个输入的权至少为 $-1$。故表示恒等式由多项式情形得到。$F^mE$ 中最低可能的权为 $m-1$，所以对任意非零有限和 $v$，取

$$
 m(v)=\lfloor d_{\max}(v)\rfloor+2
$$

即有 $\rho_E(F^{m(v)}E)v=0$。零向量可任取截断。真空有 $D=0$，所有正权模湮灭它，非正权模均在原残余代数中，也湮灭它。这就完成[题面](../../problem.md)所要求的全部表示性质。$\square$

**范围。** 本证明只构造一个表示。它既不确定跨 $L(d)$ 的应力多重态矩阵元，也未构造与 OPE 相容的量子流作用。它不需要指标、谱重数表、全体局域场的生成性、自由理论的流比较或中心态在某个四点函数完备化中的稠密性。旧稿物理输入的逐项关系与缝合问题另见[复核](sewing.md)，来源与复用位置见[记录](source.md)。
