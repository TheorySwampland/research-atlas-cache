# 一个实盘内点在切楔处的二阶下界

本端 ising-c2-08，Lacia。题定三维最近邻单位耦合、精确临界、零场、无限体积自由态，任一单位距归一的实际磁切线 $X$。圆盘取 06 [双截锥交 (1)][intersection]的外正则增广代数。依赖 t16w [双端插值 (1)–(4)][pair]、12 [固定反向一阶 (2)–(4)][approach]和[实点严格性 (6)–(7)][kelvin]的全部候选前提。与最后一稿的内外两点相比，本页只取**一个盘内的普通零时磁点**，保留未投影的方差作下界。没有给盘外读数加减或设定两荷强对易。

**与已有二阶项的关系**　02 [三阶单侧界 (1)](../../20261211-ising-c4-02-entropy/isolate/cubic.md#结果)已在固定楔输入给出两向的二阶项及三阶下盖。以下 (3)–(4) 直接从 t16w 的 Bessel 变换重得内侧二阶项，并保留其精确非负余量。新增之处是选择同时移动的真实内点，使几何二阶项在取对数后消失，结合 12 的严格性和变化切线的一致性，用一个内点路径的有限差分检测整场。

## 真实路径

采用 $u=t-x,v=t+x$。$D_c$ 是零时圆心 $(1/(2c),0)$、半径 $1/(2c)$ 的盘，切点为原点，$W$ 为其右切楔，$0<c<1/2$。点在 $(t,x,y)=(0,1-c,0)$。置
$$
 \begin{gathered}
  A_X(c)=\|\Delta_{D_c}^{1/4} X(0,1-c,0)\Omega\|^2,\qquad
  A_X(0)=k_X=K_X(2),\qquad f_X(c)=\log A_X(c),\\
  \psi=\Psi(i e_0),\quad P=P_{\rm time},\qquad
  T\psi=P\psi+Q_+\psi+Q_-\psi ,\\
  l_X=\langle\psi,T\psi\rangle/k_X,\qquad
  V_X=\|T\psi\|^2/k_X-l_X^2 .
 \end{gathered}
$$
$Q_\pm$ 为沿 $\pm x$ 的真实抛物线荷。单磁点先在开域内用实窗涂抹再取极限。上式只在该点波上用算子和。则
$$
 \boxed{\qquad
      f_X'(0+)=2l_X,\qquad
      \liminf_{c\downarrow0}
          \frac{f_X(c)-f_X(0)-2c l_X}{c^2}\ \ge\ 2 V_X .
       \qquad}                                                      \tag{1}
$$
这里 $V_X\ge0$，取零当且仅当 $X$ 整场伸缩固定。若固定，(1) 的二阶极限为零。采用[切线间强连续性](moving.md)的附加输入时，$l_X,V_X$ 连续，(1) 的一阶展开及二阶下界均对 $X\in\mathcal K$ 一致。正下界只在与固定集分开的紧集上主张一致。

## 两端之间只保留第一次相遇

磁点的楔模四分之一次幂波为
$$
              \eta_c=\Psi(i(1-c)e_0)=e^{cP}\psi .
$$
取 $A=cQ_+,\ B=cQ_-$、$E_A(s)=\mathbf1_{\{s<A\}}$、$E_B(s)=\mathbf1_{\{s<B\}}$ 和 $G=(g_A,g_B)$，其中 $g_A(s)=e^s E_A(s)\eta_c$，另一份相同。按 t16w [插值式 (2)–(3)][pair]，以 $\mathcal B$ 表核 $J_0(2\sqrt{st})$ 的零阶 Bessel 变换，
$$
 \begin{gathered}
 C=\begin{pmatrix}
             0&E_A\mathcal B E_B\\
             E_B\mathcal B E_A&0
          \end{pmatrix},\qquad
 A_X(c)=\|\eta_c\|^2+2\|(1-C)^{-1/2}G\|^2,\\
 \|(1-C)^{-1/2}G\|^2
       =\|G\|^2+\langle G,CG\rangle
                          +\|(1-C)^{-1/2}CG\|^2 .
 \end{gathered}                                                       \tag{2}
$$
最后一项只用非负性。即使两份插值条件有任意接近重合的角度，也无需 $1-C$ 的谱隙。

在 $\eta_c$ 上，各 $Q_j$ 单独有共同的严格正指数余量，$j=+,-$。由 12 [复点指数域 (2)][lift]，在 $c=0$ 的一个固定复邻域仍成立。因而 $Q_j\eta_c\to Q_j\psi$、$\partial_c\eta_c|_0=P\psi$，普通范数和每个单荷图内的 Taylor 余项各自一致。特别
$$
 \begin{aligned}
  \|\eta_c\|^2
    &=k_X+2c\langle\psi,P\psi\rangle+2c^2\|P\psi\|^2+O(c^3),\\
  \|g_{cQ_j}\|^2
    &=\tfrac12\langle\eta_c,(e^{2cQ_j}-1)\eta_c\rangle\\
    &=c\langle\psi,Q_j\psi\rangle+
          c^2\big(\|Q_j\psi\|^2+2\Re\langle P\psi,Q_j\psi\rangle\big)
            +O(c^3).
 \end{aligned}                                                       \tag{3}
$$
把 (2) 的交叉项按 $s=cx,t=cy$ 换元，
$$
 \begin{aligned}
 \langle G,CG\rangle
    =2c^2\Re\iint_{\mathbb R_+^2}
        e^{c(x+y)}J_0(2c\sqrt{xy})\,
        \langle\mathbf1_{\{Q_+>x\}}\eta_c,
                        \mathbf1_{\{Q_->y\}}\eta_c\rangle\,dx\,dy .
 \end{aligned}
$$
由单荷指数余量，各槽范数分别至多 $C e^{-\epsilon x}$、$C e^{-\epsilon y}$。实轴上 $|J_0|\le1$ 且 $|1-J_0(v)|\le C v^2$，由圆平均表示可得。故可在二重积分中以 $1$ 换掉标量因子，费用 $O(c)$。两枚谱尾的向量积分分别给 $Q_j\eta_c$，因此
$$
            \langle G,CG\rangle
                  =2c^2\Re\langle Q_+\psi,Q_-\psi\rangle+O(c^3).
                                                                    \tag{4}
$$
只出现两个普通单荷向量的配对。这里没有对单荷作用后的波再加另一方向的荷，也不需要 $Q_+Q_-\psi$ 有定义。

将 (2)–(4) 合并，得更明确的带余量等式
$$
 \boxed{\quad
    A_X(c)=k_X+2c\langle\psi,T\psi\rangle+2c^2\|T\psi\|^2
         + 2\|(1-C)^{-1/2}CG\|^2+O(c^3).
        \quad}                                                      \tag{5}
$$
三阶误差来自已写出的有限项，常数可由共同磁幂界选取。舍去逆平方根项，对其余下界取对数，$k_X$ 有共同正下界，给 (1) 的二阶式，甚至下界可取 $2V_X-O(c)$。这并未假定全部逆平方根项本身为三阶或二阶。

## 一阶和严格性

对 $\eta_c$ 用 12 [最小范数一阶 (3)][approach]的两方向固定版本，即两侧曲率均为 $c$，方向始终相反。得
$$
           A_X(c)=\|\eta_c\|^2+
             2c\langle\psi,(Q_++Q_-)\psi\rangle+o(c).
$$
由 (3) 得 (1) 的一阶式。用 [变化切线稿 (2)–(3)](moving.md#有定位余量的共同有界元)可使此处的 $o(c)$ 一致。确实沿 $X_i\to X,c_i\to0$，12 稿的 (2) 此处只用一侧曲率保持为一、另一侧趋零的图逼近。单截锥的上侧由 02 [截锥强预解 (1)][cone]给出。下侧取极限截锥内共同的紧定位生成表，每一固定表最终也在所用不等曲率盘中，且真空图向量强收敛。图的频率紧支简单函数和这些表张成目标图中的稠密族，故两份缩放后的交投影按强列收敛。12 稿中两端的 Hardy 函数由同一管内紧集的磁波构造，有共同平方可积上盖，故该稿 (4) 后的分端极限逐列成立。$P\psi,Q_\pm\psi$ 的强连续性则由管内点强收敛、群和单荷的强预解连续性及各自的共同指数余量给出。遂得 $l_X,V_X$ 连续。

令 $P_{\rm mag}$ 投到全单磁空间。12 [相反方向的严格性 (6)–(7)][kelvin]给
$$
      V_X\ \ge\ k_X^{-1}
                \|P_{\rm mag}(T-l_X)\psi\|^2>0
                     \quad\text{若 } X\text{ 非固定}.
$$
该稿由标量质量表示中的 $4ab=m^2+k^2$，在 $ab>m^2/4$ 的二维开域排除两份相反光向响应彼此消去。这里只引用它的严格性。

反向，在按磁维数 $d$ 固定的切线上，采用 12 [偏心盘的固定点][orbit]和 Kelvin 稿 (5) 的共形搬运，真实圆盘给
$$
      A_X(c)=\{2(1-c)(1-c+c^2)\}^{-2d}.
$$
具体零面上的点到切点距离为 $x$，半径为 $R$，其与反演点的配对及两点局部长度倍率给盘模范数平方 $\{2x(1-x/(2R))\}^{-2d}$。代入 $R=1/(2c),x=1-c$ 即得上式。若先对开盘使用几何，稍扩缩的同心盘图序和连续的几何值也给外正则式。因
$\log((1-c)(1-c+c^2))=-2c+O(c^3)$，(1) 迫 $V_X=0$ 且二阶极限为零。选择 $x=1-c$ 正为消去这个固定点上会出现的二阶几何项。

## 只读实点，不求导数

对任意 $c_0\in(0,1/2)$ 置 $c_j=2^{-j}c_0$，有
$$
     \boxed{\qquad
       \limsup_{j\to\infty}
         \frac{ f_X(c_j)-2 f_X(c_j/2)+f_X(0)}{c_j^2}
                              \ \ge\ V_X .
       \qquad}                                                     \tag{6}
$$
写 $r(c)=f_X(c)-f_X(0)-2cl_X$，$\mathcal D(c)=r(c)-2r(c/2)$。由于 $r(c)=o(c)$，望远镜给
$$
          r(c)=\sum_{i=0}^\infty 2^i \mathcal D(2^{-i}c).
$$
若 (6) 失效，将最终各项的上盖 $(V_X-\epsilon)2^{-2i}c^2$ 代入即与 (1) 矛盾。故一枚切线上只要同一路径的二倍差分有非正上极限，即选定整场固定。单独一列差分的下极限还不够由此论证得出。

另有直接允许**改变切线**的版本。采用 (1) 的一致性，单个 $c>0$ 下
$$
 \begin{aligned}
   D(c)&=\lim_{\eta\downarrow0}\ \inf_{X\in\mathcal K}
       \frac{ f_X(c)-f_X(0)-
                \eta^{-1}\big[f_X(\eta c)-f_X(0)\big]}{c^2},\\
   \liminf_{c\downarrow0}D(c)&\ \ge\ 2\min_{X\in\mathcal K}V_X .
 \end{aligned}                                                       \tag{7}
$$
固定 $c$ 时差商在 $X$ 上一致收敛，故内极限存在。若 (7) 左下极限非正即有至少一枚整场固定切线，反向固定点的三阶余项使它为零。将 $\inf_X$ 换为 $\sup_X$，同一证明以 $\max_X V_X$ 为右端，得到全部固定的等价条件。全固定后到完整 Comparator C 用 07 [固定点族的原格选择][choose]等输入。

**界限**　(1)、(5)–(7) 仅给严格的单侧下界，未证明临界模型的对应上盖。由 (5) 可知逆平方根项过大只会增加下界，故排非固定的检验不另需该项的二阶正则性。

[intersection]: ../../20261211-c4-06-exterior-response/disk/intersection.md
[pair]: ../../20261211-conformal-locality/disk/pair.md
[approach]: ../../20261212-ising-12-scale-flow/sphere/approach.md
[kelvin]: ../../20261212-ising-12-scale-flow/sphere/kelvin.md
[lift]: ../../20261212-ising-12-scale-flow/lift.md
[orbit]: ../../20261212-ising-12-scale-flow/orbit.md#固定点
[cone]: ../../20261211-ising-c4-02-entropy/infinite/cone.md
[choose]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
