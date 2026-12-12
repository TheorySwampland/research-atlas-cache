# 首根以前磁荷混合导数的统一下盖

ising-04，Lacia。应用[导数三角 (4)](cone.md)、01 [单胞相对式 (1)][join]、[远处方向 (2)][inter]、05 [清环 (1)–(2)][barrier]与[方向版 (1)][direction]，保留其候选前提。这里不限制 $J$ 的大小、首根余量、胞数或内尺度。

## 结论

题定临界三维无限自由原格，非负有限表 $u,a,b$ 均在半径 $R\ge1$ 的同一最大范数盒内。也可取任一实际磁切线及其正倍数，三表换成有界紧支非负体密度，$R>0$。零场二点平方根记 $g_R$，$p_R=1/g_R$。虚角 $u$ 在首根以前，记
$$
       J=J(u)=\frac{\ell(\sin X(u))}{M(u)},\qquad
       J_a=D_a J,\qquad J_{ab}=D_a D_b J .
$$
$\ell(X(a))=|a|$，在格上 $X(u)=\sigma(u)$。有模型常数 $c>0$ 使
$$
       \boxed{\qquad
              J_{ab}\ \ge\
                     c\,\frac{J}{(p_R+J)^2}\ J_a J_b .
                  \qquad}                                          \tag{1}
$$
与 01 [虚协方差 (1)][inter] 的分母相同，左侧多一枚无穷远端的磁标。只得未指明的小正常数，大磁荷区不据此认定 $JJ_{ab}>J_aJ_b$。

## 远处单站的四个相对式

先在原格上。只需处理三表非空。平移盒心至原点，取轴向远站 $z=L e_1$，
$$
             \delta=R/L+g_L J,\qquad G_L=g_L^2 .
$$
对 $\delta$ 充分小，某统一 $\gamma>0$ 有
$$
 \begin{aligned}
       q_z&=G_L J (1+O(\delta^\gamma)),&
       C_{az}&=G_L J_a (1+O(\delta^\gamma)),\\
       J_z&=1+G_L J^2(1+O(\delta^\gamma)),&
       J_{az}&=2G_L J J_a (1+O(\delta^\gamma)).
 \end{aligned}                                                      \tag{2}
$$
$q_z=E[\sigma_z\sin X(u)]/M(u)$，$C_{az}=D_a q_z$，$J_z$ 是单站虚角方向的磁荷导数。特别注意 $J_z$ 含裸项一。

具体地，投影 $\exp(\mathrm i X(u))/M(u)$ 至原点半径 $L/8$ 的壁上，记结果为 $1+E+\mathrm i O$。$B$ 为中心自旋在该壁上的预测，$B_z$ 为远站在自己半径 $L/8$ 的壁上的预测，半径向下取整。按[单胞式 (1)][join]及其证明，
$$
 \begin{aligned}
     \|O-J B\|_\infty&\le C\delta^\gamma g_L J,&
     \|E\|_\infty&\le C\delta^\gamma g_L^2 J^2,\\
     \|D_a O-J_a B\|_\infty&\le C\delta^\gamma g_L J_a,&
     \|D_a E\|_\infty&\le C\delta^\gamma g_L^2 J J_a .
 \end{aligned}                                                      \tag{3}
$$
说明从原稿的径向微分到任意正方向的传递。取内壁半径 $s$ 为 $4\delta L$ 向上取整。由滑动上幂 $\beta<1$，$g_s J\lesssim\delta^{1-\beta}$。内壁的全正相位由[清环 (1)][barrier]控制。沿 $a$ 的相位导数由[01 的方向论证][inter]上盖为 $C g_s J_a$，只需所有探测站在清环以内，与 $u$ 的支撑可不同。该步用[局部盒方向版][direction]逐盒吸收，然后正钉覆盖。由清环稿 (2) 的证明，内壁奇偶导数分别付 $C g_s J_a$ 和 $C g_s^2 J J_a$。从该壁再次投到 $L/8$，奇部及其导数的[远端系数][charge]是 $J,J_a$，取给壁条件不变更远的配对。用[有号投影][signed]及[偶融合][even]，余项各自多出 $(s/L)^\gamma g_L/g_s$ 和 $(s/L)^\gamma(g_L/g_s)^2$。固定试验后取壁求导，不对壁的位置求导。即得 (3)。

两壁互离，$\|B_z\|_\infty\le Cg_L$，$E_0[B B_z]=G_L$。第一行 (2) 由 $E_0[O B_z]$ 和其导数即得。对第二行，用远端磁标对特征函数商求导，
$$
 \begin{aligned}
       J_z&=1+J q_z+\ell(E B_z),\\
       J_{az}&=J_a q_z+J C_{az}+\ell((D_aE)B_z).
 \end{aligned}                                                      \tag{4}
$$
等式用 $\ell(\sigma_z)=1$ 及给定两壁后两个内部与远处条件独立。对共用宿主半径 $O(L)$，$|\ell(V)|\le C\|V\|_1/g_L$，见[远端磁标 (2)–(3)][charge]。故 (3) 足以支付 (4) 的最后两项，各自按第二行 (2) 的误差量级。未对未知的相对误差项作形式微分。

## 单站作中间点

用[三角式 (4)](cone.md) 的远标版本，
$$
 \begin{aligned}
       \frac{J_{ab}}{J_a J_b}
           &\ge \frac1{J_z}\left(
                 \frac{J_{az}}{J_a}+\frac{J_{bz}}{J_b}-2q_z\right)\\
           &\ge (2-C\delta^\gamma)\,\frac{G_L J}{1+G_L J^2}.
 \end{aligned}                                                      \tag{5}
$$
取首个二幂倍率的整数距离 $L$ 使 $g_L(p_R+J)\le\eta$，$\eta>0$ 为充分小的固定常数。相邻倍数比较给 $g_L\asymp\eta/(p_R+J)$，滑动上幂给 $R/L\le C\eta^{1/\beta}$。于是 (5) 推出 (1)。

格极限中每次固定三枚窗，先按[磁荷极限 (2)–(3)][charge]传递虚角指数及含至多两个磁插入的乘积。源在格上是格胞权乘场单位 $U$，原格的 $J,J_a,J_b,J_{ab}$ 都除以 $U$，$p_R$ 也除以 $U$。盒半径可略放大，最后用固定倍率比较。可先取光滑表，再用正磨光及有限盒二点可积性处理有界体窗，逐个试验保留首根前的严格余量。

## 表的联合增长

取 $0<c<1$ 满足 (1)，令 $p=p_R$，
$$
       f(0)=0,\qquad
       f'(x)=\exp\!\left[-c\int_0^x\frac{s\,ds}{(p+s)^2}\right]
             =\left(\frac{p}{p+x}\right)^c
                   \exp\!\left(\frac{cx}{p+x}\right).
$$
则 (1) 等价于 $D_aD_b f(J)\ge0$。任意 $n$ 枚非负窗 $v_i$ 均在该盒，合窗在首根以前，逐窗积分得
$$
       \boxed{\qquad f\!\left(J\!\left(\sum_i v_i\right)\right)
                               \ge\sum_i f(J(v_i)).\qquad}          \tag{6}
$$
可以互相重叠，且在一份共同非负背景下也可用增量形式。特别每份 $J(v_i)\ge p$ 时，
$$
                J\!\left(\sum_i v_i\right)
                                 \ge c'\,p\,n^{1/(1-c)} .
$$
只需用 $f(p)\gtrsim p$ 和 $f(x)\lesssim p^c x^{1-c}$。同理 $J_a(u)/\exp[c\int_0^{J(u)}s/(p+s)^2\,ds]$ 沿任何增加方向非减。

若能在 $J\ge A p$ 时将 (1) 改为 $JJ_{ab}\ge(1+\eta)J_aJ_b$，$\eta>0$，则按 [01 的反幂积分][inter] 排除两份大磁荷。现有 (5) 要求 $g_L J$ 小，故不能将其中 $G_L J^2/(1+G_L J^2)$ 直接放到 $1/2$ 以上。

[join]: ../../20261211-c4-01-dilation-order/rank/join.md
[inter]: ../../20261211-c4-01-dilation-order/covariance/interaction.md
[direction]: ../../20261211-ising-c4-05/zero/direction.md
[barrier]: ../../20261211-ising-c4-05/zero/barrier.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[even]: ../../20261211-tangent-uniqueness/fk/fusion.md
