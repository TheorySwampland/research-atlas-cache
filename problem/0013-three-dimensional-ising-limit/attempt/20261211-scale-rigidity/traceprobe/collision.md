# 同一报告中的两根分别靠拢

承接[镜奇精度微分 (1)–(4)](marked.md)的原格设定和全部候选输入，另用 05 的[两端比较][wall]、[内外振幅][second]及 t13s [实场赔率 (3)][odds]。以下固定一个有界的面报告区 $D$，$1/2<\alpha\le\beta<3/4$ 为滑动磁幂。取
$$
               \tfrac12<\gamma<\min(\alpha,\,2-2\beta).
$$
原格站距仍按格计。对于 $A=A_{io}$，写 $\delta=1\wedge((1\vee|i-o|_\infty)/n)$。对于 $L$，先取 $W=\Gamma_\xi(\sigma_u,\sigma_w)$，两端在开上半空间，$u',w'$ 为水平投影。写
$$
        \rho=1\wedge\frac{1\vee u_3\vee w_3\vee|u'-w'|_\infty}{n}.
$$
$\delta$ 与 $\rho$ 是两对根各自的大小，**不要求彼此有任何相对位置关系**。$D^m$ 只表报告坐标微分。

## 两次微分的增益

对任意确定实场坐标 $v$，有
$$
        \boxed{\qquad
       \|D^2 A(v)\|_2\le C\delta^\gamma,\qquad
       \|D^2 L(v)\|_2\le C\rho^\gamma L(v).
        \qquad}                                                     \tag{1}
$$
张量取全部坐标的平方和范数。对普通报告 $v_t=tR+B_t$，在 $0\le t\le T<\infty$ 上，
$$
 \boxed{\begin{aligned}
   \|D A(v_t)\|_{L^2(\ell^2)}
        &\le C_T\sqrt t\,\delta^\gamma,&
   \|A(v_t)-1\|_2&\le C_Tt\,\delta^\gamma,\\
   \|D L(v_t)\|_{L^2(\ell^2)}
        &\le C_T\sqrt t\,\rho^\gamma,&
   \|L(v_t)-1\|_2&\le C_Tt\,\rho^\gamma .
 \end{aligned}}                                                     \tag{2}
$$
特别地，$0\le j<\infty$ 为任意固定整数时，
$$
 \boxed{\begin{aligned}
 |E[A(v_t)(L(v_t)-1)]|&\le C_T t^2 (\delta\rho)^\gamma,\\
 |\partial_t^j E[A(v_t)(L(v_t)-1)]|
               &\le C_{T,j,\gamma'}(\delta\rho)^{\gamma'}
                          \qquad (0<\gamma'<\gamma).
 \end{aligned}}                                                     \tag{3}
$$
$W$ 为非负组合时，可对各项保留原来的 $\rho$ 并用各零场均值在总均值中的份额求和。此处允许 $T$ 任意，无小精度限制。

## 普通两根

只须考虑 $\delta\ll1$。以 $i$ 为心，按两枚导数标签距它的最大物理距离分二幂档 $s$，下截在 $2\delta$，上截在一。先看 $s<1$。按[镜奇微分稿](marked.md#两份外顶点的张量)的摘边法，树上去掉的边长给 $C g_{\lfloor n\delta\rfloor}$，直径另给 $C g_{\lfloor ns\rfloor}$。与 $G(i,o)$ 相除，保留 $C(\delta/s)^\alpha$。两枚附加标签在半宽 $C n s$ 的盒内，叶积分各付平方根费用 $C s^{1-\beta}$。故本档的平方和范数至多
$$
                    C(\delta/s)^\alpha s^{2-2\beta}.
$$
最外档用全部 $D_n$ 的行和及直径 $\gtrsim n$ 给同一式。求和给 (1) 第一项。

还需[镜奇微分 (4)](marked.md)的漂移权改进，
$$
                 \sum_j\omega_{io}(j)\lesssim\delta^{2-2\beta}.
                                                                    \tag{4}
$$
在两端距 $C n\delta$ 内，分到较近的端，用另一端的二点至多为 $C G(i,o)$ 和短距行和。更远档 $s$ 两项都至多 $C g_{\lfloor ns\rfloor}^2$，费用相对首档至多 $C(s/\delta)^{2-4\alpha}$，最外档把站数截在 $C_D n^2$。因 $\alpha>1/2$ 可求和。$\delta$ 有正下盖时直接用原来的行和。

## 镜奇权的外部依赖

只须处理 $\rho\ll1$。若改变 $u'$ 旁半宽 $n l$ 以外的任意底面图样，$C\rho\le l\le1$，则
$$
            W(\widetilde\xi)=W(\xi)
                                [1+O((\rho/l)^p)],\qquad p>1 .      \tag{5}
$$
为核对相对误差，令 $d=1\vee |u-w|_\infty$，小于 $\rho n$ 时仍用其自身的尺度。在两端取不交的预测壁，半宽为 $d$ 的小固定倍，贴壁时取侧顶壁，清洁内点取完整小盒壁。两预测分别减去一枚固定壁记录上的值，它们的绝对值由对应振幅上盖，振幅乘积至多 $C W(\xi)$，见[贴壁稿][wall]和[两段稿末段][second]。两预测作为所用壁的函数没有因补表改变。变动只影响这些壁的联合边际，双向相对误差至多 $C(\rho/l)^p$，把它们包入半宽 $C n\rho$ 的半盒，按[实场赔率][odds]及[严格壁臂][arm]。因此协方差之差至多振幅乘积乘该误差。若 $d$ 有界，直接用原自旋及有限能给 $W$ 的下盖，允许两站重合。若两端都在深内区且 $d\ll n\rho$，完整小盒仍在上半空间，清洁内点比较用 $g_d^2$，同一论证成立。$l/\rho$ 在固定充分大常数以上取 (5) 即够。

下文先用物理长度标面块，半宽小于格距时截底。令 $\pi_v$ 为普通共同实场下的面律，$P_E$ 为给定底面 $E$ 内记录的条件期望，$Z=W/E_v W$。在距 $u'$ 为 $r\gtrsim\rho$ 的档取一组面记录 $E$，其最近距离至少 $c r$，最远距离不限。则
$$
                 \|P_E Z-1\|_\infty\le C(\rho/r)^\alpha
                                      \qquad(r\ge C_0\rho).       \tag{6}
$$
具体把 $W$ 在半宽 $l$ 外填成固定图样得 $W^{[l]}$。从 $l=C\rho$ 开始，二幂增加至 $c' r$，$c'$ 足够小固定。首项除以 $E_v W$ 的一次范数有界；相邻差除以后一次范数至多 $C(\rho/l)^p$，由 (5)。每一内项在给定 $E$ 后相对其无条件均值的**绝对偏差**由其一次范数乘 $C(l/r)^\alpha$ 控制，用[任意实场赔率][odds]。最末剩余项由 (5) 至多 $C(\rho/r)^p Z$，给定 $E$ 后可吸收或用末档 $W^{[l]}$ 直接上盖。$p>\alpha$，故 (6) 成立。该估计不要求 $\pi_v$ 无外场。

另需带一份内资料。取 $B$ 支在距 $u'$ 至多 $C l$ 的区内，$\rho\le l\ll r$。若 $\|P_B Z\|_\infty\le C_1$，则
$$
                \|P_{B\cup E}Z-P_B Z\|_\infty
                            \le C(1+C_1)(l/r)^\alpha .             \tag{7}
$$
确实上段改为先在给出 $B$ 后计算，从半宽 $C' l$ 的填表开始。每档的条件一次范数分别由 $C P_B Z$ 或 $C(\rho/s)^p P_B Z$ 上盖，$s$ 是该档半宽。赔率估计可先把给出的 $B$ 删站留场。末档按同一步吸收，得 (7)。当 $B$ 是[两外顶点稿](marked.md#两份外顶点的张量)的任一小覆盖盒时，前提自动成立。

## 镜奇张量的平方和

在 $v$ 下写 $R_j^\circ=R_j-E_v R_j$。则
$$
         (D^2L/L)_{jk}=E_v[(Z-1)R_j^\circ R_k^\circ].
$$
将两个标签按距 $u'$ 的较大物理距离分档 $r$，小于 $C_0\rho$ 时合为首档，超过一时合为末档。对物理半宽 $r\le1$ 的盒内任意测试 $F$，有
$$
     \left\|\big(E_v[(F-E_v F)R_j^\circ R_k^\circ]\big)_{j,k\text{ 在盒内}}\right\|_2
                 \le C r^{2-2\beta}\|F\|_{L^2(\pi_v)} .            \tag{8}
$$
这是[附根 (5)](../screen/tree.md#任意二次目标的附根核)用半宽 $r$ 作单位，两枚坐标各付 $r g_{\lfloor nr\rfloor}/g_n$；任意一枚标签再限到半宽 $l\le r$ 的小盒，按[小集增益](../screen/small.md#一次小集)还可付 $(l/r)^\theta$。只对格胞的并应用，取整常数统一。整张 $D$ 用 $r=1$ 和相应 $D$ 常数。

* 首档将两标签分到[镜奇微分稿](marked.md#两份外顶点的张量)的小覆盖盒。给定这两盒，$Z$ 的条件平均有统一上盖。按 (8) 取该平均作 $F$，再用最小覆盖盒的面积增益，和该稿同样的求和得到 $C\rho^{2-2\beta}$。允许将首档扩大任意固定倍。
* 非首档中，若较小距离也至少为 $c r$，两标签的合并区域避开内盒，用 (6) 取 $F=P_E Z-1$，再按 (8) 得 $C(\rho/r)^\alpha r^{2-2\beta}$。
* 剩下的情形，外标签在 $E$，内标签在距 $u'$ 至多 $C l$ 的一枚较小盒 $B$，$\rho\le l\ll r$。若 $l\gg\rho$，可按二幂档直接取半径可比于 $l$ 的内环带为 $B$，由 (6) 得 $\|P_B Z-1\|_\infty\lesssim(\rho/l)^\alpha$。若 $l\asymp\rho$，细分为前述小覆盖盒，设实际半宽 $a\le C l$。远标签区域与 $B$ 的联合律对两边际乘积的相对误差至多 $C(l/r)^\alpha$。在该乘积律下，单独的 $P_B Z-1$ 项因远标签中心化而给零。因此用 (7) 后，矩阵的每项都可写成乘积律下 $R_j^\circ R_k^\circ$ 乘一份有界密度之积分。该密度的上盖还可取
$$
                         C(\rho/r)^\alpha .
$$
这里需在 $l\gg\rho$ 时保留 (7) 中填表差的大小。具体从 $C'l$ 的填表起，首项改为 $W^{[C'l]}/E_v W-1$，但其在整个内盒的一次范数未必小。以下对这一步给出单独处理。

若 $l\gg\rho$，因 $B$ 自身在小环带上，先用从 $C\rho$ 到 $c'l$ 的内档项。给定一份 $B$ 图样后，这批内档项和远端 $E$ 之间仍可按它们自己的半宽 $s$ 使用 $C(s/r)^\alpha$ 的实场赔率，且其条件一次范数仍分别至多 $C$ 和 $C(\rho/s)^p$，由它们距 $B$ 的间隔。后续从 $c'l$ 到 $c'r$ 的档，条件一次范数由 $C(\rho/s)^p P_B Z$ 上盖，照样只付 $C(s/r)^\alpha$。故 (7) 在这种几何下的右边可改为 $C(\rho/r)^\alpha$。乘积律替换中还有 $(P_B Z-1)$ 乘相对密度误差，由 (6) 和 $C(l/r)^\alpha$ 相乘也给相同上盖。$l\asymp\rho$ 时直接用 (7)。这就核实了所需密度界。

最后，在两边际乘积律下，将一个有界测试送到所有 $E_v[F R_j^\circ R_k^\circ]$ 的矩阵，是两份一次相关算子的张量积。每份一次算子的范数至多为该片信号协方差算子范数的平方根，由面内行和，半宽 $l$ 的盒给 $C l^{1-\beta}$。故本项的平方和范数至多
$$
                C(\rho/r)^\alpha r^{1-\beta} a^{1-\beta},
$$
$l\gg\rho$ 时取 $a=l$。对近区的小覆盖盒先按 $a$ 求和，再按 $l\le r$ 的二幂档求和，总计仍至多 $C(\rho/r)^\alpha r^{2-2\beta}$。对 $r$ 求和得 (1) 第二项。若根离 $D$ 很远，末档的远端不必落在以 $u'$ 为心的单位盒内，(6)–(7) 仍用距离下盖，(8) 对该档改用整张 $D$。

## 从二次导数到似然本身

沿[精度微分稿 (4)](marked.md)的报告过程，令 $H=D m$ 为信号后验协方差矩阵，$a=\mathcal A A$ 为普通两根漂移。$H$ 半正定且算子范数一致有界。由 (4) 和[外顶点 (1)](marked.md)，
$$
                  |a|+\|Da\|\le C\delta^{2-2\beta}.
$$
换序给
$$
           \mathcal A D A=Da-H D A,\qquad
           \mathcal A D L=-H D L .
$$
$DA,DL$ 初值为零。对平方范数用 Itô，噪声二次变差分别是 $\|D^2 A\|_2^2,\|D^2 L\|_2^2$。用 (1)、[似然二次矩 (2)](channel.md)以及 Cauchy 或 Gronwall 得 (2) 的导数两式。再用原函数的漂移和新息鞅等距即得 (2) 其余两式。$E L=1$，所以 (3) 第一行由 Cauchy 得到。对第二行用[精度微分 (2)](marked.md)的任意阶上盖，在 $[0,T+1]$ 上取整数 $m>j$，用步长 $h=(\delta\rho)^{\gamma/m}/m$ 的前向插值微分。前 $m$ 个点的值付 $C_m h^{-j}(\delta\rho)^\gamma$，Taylor 余项付 $C_m h^{m-j}$。取 $m$ 足够大即得。

[wall]: ../../20261211-ising-c4-05/wall.md
[second]: ../../20261211-ising-c4-05/second.md
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
[arm]: ../../20261211-conformal-locality/surface/arm.md
