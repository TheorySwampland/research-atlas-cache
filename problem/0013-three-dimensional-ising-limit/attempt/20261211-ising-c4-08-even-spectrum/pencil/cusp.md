# 反向零面二磁词的剪切接触

本端 Lacia，条件证明。使用 t16x [点源 (2)–(4)](../../20261211-ising-kac-fold/mellin/source.md)、02 [一般自旋的一侧实性](../../20261211-ising-c4-02-entropy/front/source.md#一侧实性与开弧)、t16w [双磁波 (2)](../../20261211-conformal-locality/shellflux/pair.md)、[端点剖面 (1)–(3)](../../20261211-conformal-locality/shellflux/profile.md)、[换轴与不同纵坐标 (1)](../../20261211-conformal-locality/shellflux/shift.md)、02 [整函数与换轴 (4)–(5)](../../20261211-ising-c4-02-entropy/glide/edge.md#整函数与换轴)、[低频圆盘 (3)–(4)](../../20261211-ising-c4-02-entropy/front/thin.md#低频圆盘中的指数衰减)及各自候选上游。重点是对源的自旋不作截断，只在双磁测试波上使用角尾。结论给出混合实性必须满足的一族接触等式。

## 约定和可测的量

在指定实际磁切线或 [Mellin 核 (3)–(5)](../../20261211-ising-kac-fold/mellin/kernel.md#从对照到正长度带)的直积分中取实 $w$，满足
$$
 \|\mathbf1_{M\le L} w\|\le C L^\sigma,\qquad
              0<\sigma<1/2,\qquad
 \langle z,w\rangle=0
       \quad(z\in\operatorname{Dom}M,\;
                    \operatorname{supp}_\Lambda z\Subset(0,\infty)).
$$
$M$ 为内部质量，$S$ 为有号静止自旋，$\Lambda^2$ 为内部位置方差。$W$ 在 $b$ 标架有常值外波 $w$，相位 $au+bv-ky$，$K_*^2=M^2+k^2=2ab$。采用外谱 $da\,dk/(8\pi^2a)$，内积第二槽线性。二磁词只检验 $w$ 的翻号偶部分。取实光滑紧窗 $\eta(y,z)$ 支于有正距的两横区间 $I<J$，$\zeta=\zeta_\eta$ 表共同 $u=v=0$ 的去真空磁波。置
$$
        Y=i\partial_k,\qquad
        \mathscr R(k)=
             \left(\frac{k-iM}{k+iM}\right)^S\mathfrak r ,
        \qquad d(k)=\frac{2MS}{M^2+k^2}.
$$
$\mathfrak r$ 保质量并交换两个自旋符号，$\mathscr R^2=1$。在 $Y$ 表示取 Fourier 核 $e^{-ikY}$，$\widehat\zeta(k)$ 为内部向量值分布。设 $[y_-,y_+]$ 为两端横支撑的闭凸包，则
$$
       \operatorname{supp}_Y\zeta\subset [y_-,y_+],\qquad
                    \mathscr R(k)\widehat\zeta(k)=\widehat\zeta(k).
                                                                    \tag{1}
$$
第一式来自端点仿射插值，第二式是共同零位移的换轴。两者先在有限质量带上读，支撑亦可用负质量图。

取实光滑紧窗 $h$ 支在 $[y_-,y_+]$ 外并有正距。对整数 $l\ge1$ 定义
$$
  T_l(h,\eta)=
    \int_{\mathbb R}\!
       \big\langle\widehat h(k) w,\
              \mathscr R(k)(i\partial_k)^l\widehat\zeta(k)\big\rangle
                                                   \frac{dk}{2\pi}. \tag{2}
$$
定义的顺序是先在共同质量带内积 $k$，再加质量带。本页证明大质量带的结果任意逆幂可和，低端不需负质量幂。在直积分中可以插入任意有界实中心乘子，以下不重复写。

## 剪切公式

取实 $q,\theta\in C_c^\infty(\mathbb R)$，$\int\theta=1$，$\theta_\epsilon(v)=\epsilon^{-1}\theta(v/\epsilon)$。源用
$f_\epsilon(u,v,y)=q(u)\theta_\epsilon(v)h(y)$ 涂抹。令 $Z_t$ 是两个磁点
$$
          (u,v,y)=(t y,0,y),\qquad(t z,0,z)
$$
按 $\eta$ 的去真空乘积。其在 $a$ 标架的波是 $e^{itaY}\zeta$，按[换轴稿](../../20261211-conformal-locality/shellflux/shift.md)的能带意义。把 $t$ 作为外参数，在 $t=0$ 取导数。以
$\widehat q(a)=\int e^{iau}q(u)du$、$\widehat\theta(b)=\int e^{ibv}\theta(v)dv$ 记两个光向变换。则
$$
 \boxed{\quad
  \lim_{\epsilon\downarrow0}
     \left.\partial_t^l \langle W(f_\epsilon),Z_t\rangle\right|_{t=0}
       =\frac{i^l}{4\pi}\!
            \left(\int_0^\infty a^{l-1}\overline{\widehat q(a)}\,da\right)
                                                         T_l(h,\eta).
       \quad}                                                       \tag{3}
$$
限制次序很重要。保持 $\epsilon>0$ 取剪切导数，最后才撤去源的法向平滑。

对于每一 $l\ge1$，
$$
       T_l(h,\eta)\in\mathbb R,\qquad
       \lim_{\epsilon\downarrow0}\left.
          \partial_t^l\Im\langle W(f_\epsilon),Z_t\rangle
                       \right|_{t=0}
              =\tfrac14 q^{(l-1)}(0)T_l(h,\eta).                    \tag{4}
$$
第一项只用同一 $u$ 符号的一侧实性。若另有该源对任意混合两侧的严格类空磁词的实性，则 (4) 迫使每一 $T_l(h,\eta)=0$。这里的混合实性可以由 07 [平直双楔 (4)](../../20261211-ising-c4-07-radial-comparison/pole/profile.md#平直双楔) 的精确点源版本、其剖面搬运和 11 [接触排除 (2)](../../20261212-ising-11-scale-rigidity/contact.md)得到，仍须另证这份平直双楔输入。

## 第一阶的两个自旋符号

若 $h$ 在左外侧，则
$$
 \boxed{\quad
   T_1(h,\eta)=
        \int h(y_0)
          \big\langle w,\mathbf1_{\{S>0\}}
                           S e^{M y_0}\widehat\zeta(-iM)\big\rangle
                                                   dy_0 .
       \quad}                                                       \tag{5}
$$
若 $h$ 在右外侧，换为
$$
        \int h(y_0)
          \big\langle w,\mathbf1_{\{S<0\}}
                           S e^{-M y_0}\widehat\zeta(iM)\big\rangle
                                                    dy_0 .
$$
变质量点 $\widehat\zeta(\pm iM)$ 在有限质量带内按 $Y$ 的有限区间 Fourier 展开读。两式大质量端绝对收敛，允许在外侧任一紧子段上求 $y_0$ 的任意固定阶导数。因而如果混合实性成立，对每对分离横窗有
$$
  \boxed{\begin{aligned}
       \big\langle w,\mathbf1_J(M)\mathbf1_{\{S>0\}}
                                      S\widehat\zeta(-iM)\big\rangle&=0,\\
       \big\langle w,\mathbf1_J(M)\mathbf1_{\{S<0\}}
                                      S\widehat\zeta(iM)\big\rangle&=0
  \end{aligned}}                                                     \tag{6}
$$
对任一正紧质量 Borel 集 $J$ 成立。此处 $J$ 只记质量窗。不能把第一行中的 $\widehat\zeta(-iM)$ 换成 $\widehat\zeta(iM)$，后者在对应正自旋行本来就为零。

## 大质量端

先说明 (3) 的高质量交换。由 (1)，在正紧质量和有限自旋上
$$
  \mathscr R(k)(i\partial_k)^l\widehat\zeta(k)
                =(i\partial_k+d(k))^l\widehat\zeta(k).              \tag{7}
$$
确实 $\mathscr R'(k)= i d(k)\mathscr R(k)$，故
$\mathscr R (i\partial_k)\mathscr R=i\partial_k+d$。设 $T\ge1$，$P_T=\mathbf1_{\{T\le M<2T\}}$。对任意固定 $j,m$ 有
$$
      \|P_T S^j\partial_k^m\widehat\zeta(k)\|
                           \le C_{j,m}(1+T+|k|)^{j+c_0}             \tag{8}
$$
其中 $c_0$ 可固定。事实上先由[双磁波 (2)](../../20261211-conformal-locality/shellflux/pair.md)和 (1) 的紧支撑，在复平面有
$$
    \|P_T\widehat\zeta(q)\|
          \le C (1+T+|q|)^{c_0}
               \exp\big(\sup_{Y\in[y_-,y_+]}Y\Im q\big).
$$
把原分布乘上紧支撑稍外 $1/(1+T+|q|)$ 的光滑截断，用负图和对偶正图即可，亦见 [02 整函数稿 (4)](../../20261211-ising-c4-02-entropy/glide/edge.md#整函数与换轴)。再用 [02 低频圆盘 (4)](../../20261211-ising-c4-02-entropy/front/thin.md#低频圆盘中的指数衰减)，在 $|q|\le c_1 n$、$n\ge C_1 T$，$|S|\ge n$ 部分有 $C e^{-c_2n}$ 上盖。直接用于 $\widehat\zeta$ 时可先以固定横坐标将支撑平移至 $[0,y_+-y_-]$，平移相位不改变实轴估计。圆盘证明只用 (1) 和整函数上盖。于实 $k$ 的单位圆盘作 Cauchy 估计，先在 $|S|\le C(1+T+|k|)$ 上使用整函数界，再对其余自旋按指数尾求和，得 (8)。同一式在 $M\le1$ 上以 $T=1$ 成立，不用在小端逐个质量带放大常数。

固定 $a>0$。在 (2) 右槽中还可乘 $\overline{\widehat\theta(\epsilon (M^2+k^2)/(2a))}$，记相应单带积分为 $T_{l,T}(\epsilon,a)$。对每个 $N$，
$$
       |T_{l,T}(\epsilon,a)|\le C_{l,N} T^{-N}
                 \qquad(T\ge1,\ \epsilon\ge0,\ a>0).                \tag{9}
$$
先在紧质量带用 (8) 去掉 (7) 的有限角截断。将 (7) 右边展开成项目，每项由 $S^j \partial_k^m\widehat\zeta$ 乘 $\prod_{\nu=1}^j\partial_k^{i_\nu}(2M/(M^2+k^2))$ 及固定常数组成。把后者连同 $\theta$ 的乘子写成 $k$ 的一个算子值系数 $A(k,M)$。其任一 $d$ 阶导数于实轴至多 $C_{d,l}T^{-j-d}$。这是将 $k$ 换成 $k/T$ 后的估计，$\epsilon T^2/(2a)$ 任大由 $\widehat\theta$ 的各阶迅降支付，任小时直接用 $M/T\ge1$。对 $A$ 在 $k=0$ 展开到 $d-1$ 阶，所有多项式项与 $\widehat h$ 配对为零，因为 $Y$ 端支撑始终在 $[y_-,y_+]$，而 $h$ 与该段有正距。余项至多 $C T^{-j-d}|k|^d$。用 (8)、$w$ 的质量上盖和 $\widehat h$ 的迅降，取 $d$ 足够大即得 (9)。这里没有给 $S^j w$ 赋予底空间范数。

低质量 $M\le1$ 时直接用 (7) 的左边和 $\mathscr R$ 酉性，$k$ 积分由 $\widehat h$ 的迅降及未乘 $S$ 的 (8) 控制。于是全质量和对 $a,\epsilon$ 有共同上盖。每枚质量带中先在 $k$ 上作支配收敛，再按带求和，给 (2) 的定义以及 $\epsilon\downarrow0$ 的逐 $a$ 极限。

## 撤源窗和读出接触

对固定 $\epsilon>0$，源波在全部普通能量图中。按[反轴两点稿](../../20261211-conformal-locality/shellflux/shift.md)，在共同紧能带上可以在 $t=0$ 求导，因 $Y$ 支撑有界。增长只付能量的固定幂。如需在 $a$ 近零处直接使用外谱，$l\ge1$ 时 $a^l da/a$ 已可积。未微分的两磁词在每个严格类空紧片上与任意全能量图向量的配对光滑，该稿的紧带证明可按能量带求和。具体地，两种次序的平移谱在总能量 $\le L$ 上都受正能条件限制。在总频率或各自频率大于 $C(1+L)$ 的外段，分割频率方向，总有一种次序离开本次序的两槽谱支撑，间隔为频率的固定正倍。用严格分离片的光滑截断卷积后即为任意逆幂，所需有限阶分布半范数由磁场图界给出。内段各阶导数至多付 $1+L$ 的固定幂。因此也可用独立小磁窗逼近这些剪切曲线，再在固定源窗下撤磁窗。

将输出从 $a$ 标架换回 $b$ 标架，$da/a$ 和 $db/b$ 的测度相同，测试侧的波多乘 $\mathscr R(k)$。故导数就是
$$
        \frac{i^l}{4\pi}\int_0^\infty
          a^{l-1}\overline{\widehat q(a)}
                 \sum_T T_{l,T}(\epsilon,a)\,da ,
$$
和式含一份 $M\le1$ 的低端，高端取二倍壳并将公共边界只分配一次。用 (9) 即得 (3)。

若 $q$ 支在任一避零开半轴，在 $t=0$ 的邻域中两点相对整个源窗的 $u$ 差同号。两点彼此类空，且因横向正距，当 $\epsilon$ 充分小时也都与源窗类空。故一侧实性给出左端为实数。另一方面
$$
   i^l\int_0^\infty a^{l-1}\overline{\widehat q(a)}\,da
       =\int q^{(l-1)}(u)
                       \left(\operatorname{pv}\frac1u+i\pi\delta_0(u)\right)du .
$$
这由 $e^{-\lambda a}$ 衰减后令 $\lambda\downarrow0$ 得出。对某份支在正半轴的 $q$，实部非零，故 $T_l$ 实。一般 $q$ 即给 (4)。若另有混合实性，在所有固定 $q$ 上仍可先作分离片测试，源窗及两磁端彼此的类空间隔由横距保证。此时左端的虚部导数为零，故 $T_l=0$。这里仅用到两端互相类空的版本。

## 外侧取值

在正紧质量及有限自旋上用 (7) 的 $l=1$ 式。$Y\zeta$ 项与 $h$ 配对为零，余下用
$$
      \int e^{-ik(Y-y_0)}
            \frac{2M}{M^2+k^2}\frac{dk}{2\pi}=e^{-M|Y-y_0|}.
$$
当 $y_0<y_-$ 即得 $S e^{M y_0}\widehat\zeta(-iM)$，另一侧用相反号。由 (1)，正自旋 $j$ 上的 $\widehat\zeta(k)$ 在 $k=iM$ 至少有 $j$ 阶零点，负自旋在 $-iM$ 有相应零点，故只余 (5) 对应的自旋符号。

说明变质量取值和高端的收敛。在 $T\le M<2T$，固定单带的负图估计允许把 $Y$ 测试换成取值于内部空间的函数。以 $y_0<y_-$ 为例，对任一单位向量 $u$ 在带中作
$$
         Y\longmapsto \chi(Y)e^{-M(Y-y_0)}u ,
$$
其中 $\chi$ 支在 $Y-y_0\ge d>0$，在 $[y_-,y_+]$ 邻域为一。正阶图至多 $C (1+T)^C e^{-dT}$，给出不带 $S$ 的变质量取值范数。要放入 $S$，可将 (8) 在实轴上的证明用于整个分布的有限负图。具体地反演上述 $Y$ 测试，其任意固定次 $k$ 衰减都只多花 $T$ 的固定幂，故按 (8) 积分仍有指数小量。对低带用同一测试、(8) 在 $T=1$ 的版本即可。$y_0$ 导数只增加质量幂。有限角截断后逐带恢复即证 (5)。这些计算同时说明变质量取值不要求任何质量密度。

若混合实性成立，左外段的 (5) 对任意实 $h$ 为零，故连续函数
$\langle w,\mathbf1_{\{S>0\}}S e^{M y_0}\widehat\zeta(-iM)\rangle$
在整段为零。在固定 $y_0<y_-$ 处定义相应的质量复测度，按上面的指数界其总变差有限。向左再移动任意 $d>0$ 即知它的 Laplace 变换为零，故测度为零。在正紧质量段内去掉 $e^{M y_0}$ 得 (6)。右外段同理。

## 尚余的限制

这里得到的是穿过 $u=0$ 时所有有限剪切阶的接触读数。只知道共同轴的同号实性时，(4) 的 $q^{(l-1)}(0)$ 系数仍可能非零。本页没有把 (6) 的两磁测试认作对应符号上稠密，也没有把 (4) 的全部 Taylor 数据当作一般混合词的解析延拓。
