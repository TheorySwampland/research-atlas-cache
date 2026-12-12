# 低质量端只付双对数

ising-02（t17d），Lacia。沿用[同频压力波 (1)–(5)](packet.md)的三维 Ising 模型、单条实际切线、光轴与候选前提。另用 t16w 的[双磁软输出 (2)–(4)](../../20261211-conformal-locality/light/vertex.md)、[双楔代表 (3)–(9)](../../20261211-conformal-locality/shellflux/twin.md)、[反向零旋转 (2)–(9)](../../20261211-conformal-locality/shellflux/turn.md)、[应力逼近 (3)–(7)](../../20261211-conformal-locality/shellflux/packet.md)及本端[双代表的 Tomita 图恢复 (7)–(13a)](../audit/disjoint.md)。本次所用前稿版本为 11b7f114，后五篇所读 Git blob 依次为 d1166313、527af81b、0fa62778、b58132cf、52af5bbc。本页不要求磁场或应力的标度律。

## 结论

[前稿 (1)、(5)](packet.md)中的有限消矩要求可以全部撤去，允许把 $\gamma$ 减小。横窗 $f$ 仍与磁窗 $I,J$ 分开。(1) 仍要求 $g$ 在两磁窗邻域为零。(5) 仍要求 $g'$ 在那里为零、$\int g=0$，且采用前稿的局部分离配对。

更一般地，在 t16w [同频测试 (1)–(2)](../../20261211-conformal-locality/shellflux/packet.md)和[旋转测试 (9)](../../20261211-conformal-locality/shellflux/turn.md)中，对任意 Schwartz 函数 $\varphi(k)$ 都可不加 $1-H(L/\tau)$，包括 $k=0$ 处各阶导数任意的情形。此结论无须 $f$ 与磁窗分开，因为高频截断 $H(e^2L)$ 仍在。常数对 $0<e\le1$ 至多按 $e^{-1}$ 的固定幂增长。

## 任意光滑输入的低纵频输出

用 $E=1+a+b$，$B_\eta$ 表在 $u=v=0$ 的分离双磁点乘积，$\eta\in C_c^\infty(I\times J)$。真空均值可减也可不减。$Z$ 表减去均值后的真空波。对任意翻号偶的平移光滑向量 $x$，存在固定整数 $m$，使
$$
  \boxed{\qquad
   \left\|\mathbf1_{\{0<b\le d,\ a\le D/d\}} B_\eta x\right\|
       \le C_\eta D^m(1+|\log d|)^2\|E^m x\|,
              \qquad 0<d\le1,\quad D\ge1 .
     \qquad}                                                        \tag{1}
$$
这里 $B_\eta x$ 只按有限输出带定义。与 t16w 的严格正幂相比，右边损失双对数，好处是只有输入态的图范数，没有局域支撑半径或算子范数。

具体沿用双磁软输出稿 (2) 后的分割。先取张量横窗。在 $b\le32d$ 的输入上作推进 $b'=b/d,\ a'=da$，两点位置不动，输出能量至多 $2+D$，输入图 $1+a'+b'\le33 E$。双磁软输出稿的固定带矩阵元上盖给所需界。在其余输入带用 $b\asymp R$，$R=16d\,2^j$，$j\ge0$，各带支在 $[R,4R]$，作推进 $b'=b/R,\ a'=Ra$。令 $\xi$ 为该带推进后的波，暂略撇号，$\tau=d/R$。有
$$
                    \|E^2\xi\|\le C (1+R)^{-1}\|E^5 x\| .
$$
右边是原单位。确实 $R\le1$ 时新能量受 $C E$ 控制，$R\ge1$ 时受 $C R E$ 控制，原输入又有 $E\ge R$。

在新单位中至少一枚纵向转移严格为负，按该稿 (2) 后的两种次序，把相应负频窗放在最右。它给出的中间波 $\psi$ 满足
$$
        \|E^r\psi\|\le C_\eta\|E^2\xi\|,
        \qquad (\beta-1/2)/2<r<(1-\beta)/2 ,
$$
且 $b\le4$。这里取自[负转移 (1)、(5)–(7)](../../20261211-conformal-locality/marginal/negative.md)，不使用紧局域输入的软输出改进。对 $b\le32\tau$ 的中间带再用 $\tau$ 作推进倍率，固定纵频盒内的第二磁窗从 $E^r$ 到 $a\le D,\ b\le1$ 输出只付 $C_\eta D^m$。这是双磁软输出稿中间频带节对任意转移窗的求和，低带用点型，高输入尾用 $r>(\beta-1/2)/2$。对中间带 $b\asymp T$，$16\tau\le T\le4$，第二磁窗严格降频。按该节在 $T$ 单位使用负转移稿 (5)，从 $E^r$ 到普通输出每带只付 $C_\eta$。带数至多 $C(1+\log(R/d))$。因此只须用
$$
     \sum_{R=16d\,2^j,\,j\ge0}
            \frac{1+\log(R/d)}{1+R}
                         \le C(1+|\log d|)^2.
$$
一般 $\eta$ 用固定紧盒上的 Fourier 展开。真空均值的标量项单独估即可。若 $1\le d\le D$，则直接由输出能量至多 $1+2D$ 得到 (1)，不需对数。

## 测试中暂时保留小平移

固定 $2\beta-1<s<1/2$。令 $A_*$ 是 t16w 双楔稿的实有界测试，已中心化，位于 $W=\{u<0,v>0\}$。下文允许它依赖于 $\epsilon\in(0,1)$，假设每个固定阶的 Poincaré 共轭导数及算子范数均至多按 $\epsilon^{-1}$ 多项式增长。记 $x_*=A_*\Omega$，$\xi$ 为按原点推进的固定 Gaussian 卷积真空向量。取充分大的固定整数 $m$ 并记
$$
       V=\|E^m x_*\|+\|E^m N x_*\| ,
$$
其中 $N$ 为保持 $v$ 的零旋转。只用位移式时可删除第二项。写 $H_g=bG_g$。分别按前述 $g$ 的两组条件，有
$$
 \boxed{\begin{aligned}
    |\langle \xi,H_g e^{-\epsilon a}Z\rangle|
           &\le C\epsilon(1+|\log\epsilon|)^2 V+O_n(\epsilon^n),\\
    |\langle ([N,H_g]-[a,H_l])\xi,e^{-\epsilon a}Z\rangle|
           &\le C(1+|\log\epsilon|)^2 V+O_n(\epsilon^n).
 \end{aligned}}                                                     \tag{2}
$$
第二行按反向零旋转稿 (2) 展开。这里 $n$ 任意固定，余项允许依赖测试族的多项式上盖。

先核对第一行。选固定指数
$$
         1/2+s<r_0<q_0<1,\qquad h=\epsilon^{r_0} .
$$
在作 Gaussian 卷积前，先将 $A_*$ 平移 $(-h,h,0)$。令 $\epsilon\le\delta\le\epsilon^{q_0}$。按本端双代表稿 (7) 用扩楔顶点 $(4\delta,-4\delta)$ 得 $A_\delta,D'_\delta$，在实推进参数上用该稿的 Gevrey 截断，下标加 $0$。截断半径改为
$$
                    T=\tfrac12\log(h/\delta).
$$
因 $he^{-T}=\sqrt{h\delta}\gg\delta$，$A_{0,\delta}$ 支在 $W(-\delta,\delta)$，模反射的 $D'_{0,\delta}$ 支在开对楔。$T\ge (q_0-r_0)|\log\epsilon|/2$，故 Gaussian 尾连同任意固定阶平移或群导数仍是 $O_n(\epsilon^n)$。所有后续用到的超多项式误差也有此界。具体在双代表稿 (11) 中，$\delta^{-p_0}$ 可换为 $\epsilon^{-p_1}$，指数固定且不随微分阶数而变，因为推进导数均落在核和薄流上。在该稿 (10) 低谱部分用 $\exp(-c\log^2(h/\delta))$，推进谱分割点取 $c\log^2(h/\delta)/(2\pi)$。Gevrey 阶小于二仍给任意幂。再按双楔稿 (5) 的平移图插值，涉及的固定阶导数只付假设的多项式。这个核对不需要 $A_*$ 原来距楔面有统一正余量。

在双楔稿 (5)、(7) 的每一项中保留移动截断代表。凡 $C=A_{0,\delta},A_{0,\delta}^*,(D'_{0,\delta})^*$，均能按[类空移序](../../20261211-conformal-locality/light/vertex.md#类空移序与使用范围)写成
$$
                   C Z=B_\eta^{\rm c} C\Omega
$$
于有限输出带，上标 $\rm c$ 表中心化。未截断代表可以先截断，差只付前述任意幂误差。由于 $A_*$ 自伴，$C\Omega$ 是 $x_*$ 或其模反射经平移、推进后以 Gaussian 或其固定虚移作积分。因此
$$
       \|E^m C\Omega\|\le C_m\|E^m x_*\|.
$$
平移不改变能量，反射保持能量，实推进只付 $C_m e^{m|t|}$。在使用 (1) 时可增加 $m$。对 $U=1,2,4,\ldots$ 取输出矩形 $b\le U\delta,\ a\le U/\delta$，在 (1) 中 $d=U\delta,\ D=U^2$。双楔稿 (4) 的真空尾在首段为 $O(\delta)$，其余段为 $O_j(\delta U^{-j})$。从而该稿 (8) 在保留移动代表时，所有配对的费用合计至多
$$
               C\delta(1+|\log\delta|)^2 V+O_n(\epsilon^n).          \tag{3}
$$
首段包含低纵频至零，真空分量不入真空尾。

将 $x_{0,\delta}=A_{0,\delta}\Omega$ 换回 $\xi$，在每个用到的固定阶平移图内差至多为 $C(h+\delta)V+O_n(\epsilon^n)$。实推进参数 $t$ 下的平移差至多 $C(h+\delta)e^{|t|}$，对平移算子用一次中值上盖即可。因 $H_g Z=0$，双楔稿 (9) 前的估计给替换费用
$$
            C(h+\delta)\delta^{1/2-s} V+O_n(\epsilon^n).
$$
在 $\delta\ge\epsilon$ 上，$h\,\delta^{-1/2-s}\le\epsilon^{r_0-1/2-s}$。把卷积中的 $e^{-ita}\xi$ 换成 $\xi$ 另付 $C\delta^{3/2-s}V$。故该稿 (9) 的左侧满足 (3)。

## 反向零旋转的图费用

在反向零旋转稿 (4)–(8) 用同样的代表。真空尾 $r^K_\pm,Nr^F_\pm$ 及局部推进 $P_\delta$、帽沿的真空波按该稿 (6) 只有共同常数，去掉矩形的尾仍任意幂快降。因此 (3) 右端去掉主项中的 $\delta$ 即为相应配对的上盖。这里 $g'$ 避开磁窗，使 $P_\delta$ 可以直接移序。

另有两种含 $N$ 的作用需要说明。首先对 $F_\delta N x_{0,\delta}$，把 $N$ 搬过推进，按该稿 (6) 后的证明采用原测试的群微分和 Gaussian 乘固定指数的核。其真空波由 $N x_*$ 和至多一次平移导数控制。其次对 $[N,C_\delta] r^F_\pm$ 与 $Z$ 的配对，不采用该稿的算子范数误差，而是仍按 (1) 估。确实先把 $C_\delta$ 换成 $C_{0,\delta}$，误差任意幂小；其群微分仍与 $B_\eta^{\rm c}$ 类空，因固定 $\epsilon,\delta$ 有严格余量。于是伴随交换子移序后，(1) 所用输入为 $N C_{0,\delta}^*\Omega$ 乘常数。模反射把保持 $v$ 的零旋转搬到同一零旋转至多差一个符号，若绕平移顶点则另有一次平移。推进也只给固定指数系数。故这些输入的固定能量图均受 $C V$ 控制，余下 $r^F_\pm$ 还有额外 $\delta$。这一论证也适用于分实虚后的微分代表。

最后在反向零旋转稿 (5) 的星号图中，$x_{0,\delta}-\xi$ 同样只付 $C(h+\delta)V+O_n(\epsilon^n)$，因为零旋转搬过小平移只增加与平移大小成正比的一次平移导数。因此配对误差为
$$
             C(h+\delta)\delta^{-1/2-s}V+O_n(\epsilon^n).
$$
按上述 $r_0$ 的选择，这被 $C V$ 吸收。

两行均用双楔稿末节的反演核
$$
        -\frac{(-2i)^j}{2\pi i(x+i)(x-i)^j}
$$
作二幂求和。$\delta=2^l\epsilon$ 的系数为 $2^{-lj}$，$\delta\le\epsilon^{q_0}$ 的部分已证。余下 $\delta\ge\epsilon^{q_0}$ 的部分用双楔稿 (3) 前后的图界和反向零旋转稿 (5)，粗略只需 $C\epsilon^{-1}V$，乘 $\sum 2^{-lj}\le C\epsilon^{j(1-q_0)}$，预先取 $j$ 足够大即可。由此得 (2)。

## 应力测试的低质量部分

置 $0<\tau'\le\tau\le1$。取 t16w 同频测试的割面函数 $H$，$q_c$ 为方差 $2c$ 的中心 Gaussian 密度。定义
$$
  P(L)=H(e^2 L)\left[H(L/\tau)-H(L/\tau')\right],\qquad
  x_*(b,k)=q_{d-c}(\log b-x_0)\varphi(k)P(L) Z_k,\qquad 0<c<d .
$$
$Z_k$ 是应力波，$Z$ 才是双磁真空波。此处假设 $\tau'^{-1}$ 至多按 $\epsilon^{-1}$ 多项式增长。$P(w)/w$ 在割面零端平坦、大端快降，闭割面两岸各固定阶加权半范数只付 $\tau'^{-1}$ 的固定幂，对 $0<e\le1$ 一致。这由因子 $H(w/\tau),H(w/\tau')$ 在大端的快降，以及 $H(e^2w)$ 和它的各阶导数在闭割面两岸的一致上盖可见。因此按同频测试稿 (7)，$x_*$ 是闭楔 Schwartz 应力测试的真空向量。在实、虚两份 Hermitian 测试上均有
$$
           \|E^m x_*\|+\|E^m N x_*\|\le C_{m,\varphi}\sqrt\tau .
                                                                    \tag{4}
$$
此式也指两份各自的真空向量。确实对负壳反取复共轭时，$2ab/b^2,k/b$ 两个系数不变，$\varphi(k)$ 改成 $\overline{\varphi(-k)}$，Gaussian 只多固定虚移。按 $J=MS$ 的两个应力偏振直接有
$$
    |Z_k|\le C,\qquad |\partial_k Z_k|\le C L^{-1/2},
       \qquad |J Z_k|\le C\sqrt L
$$
的系数上盖。$N=i(k\partial_b+a\partial_k)+b^{-1}J$，$a=L/(2b)$。正实轴上 $|P(L)|+|LP'(L)|\le C_j(1+L/\tau)^{-j}$，故 $a\partial_k$ 不产生低端损失。$E^m$ 和这些导数只在 $b,b^{-1}$ 付固定幂，Gaussian 均可支付。$dk\,d\rho_2(M)$ 在 $L\lesssim\tau$ 上的体积为 $O(\tau)$，外带作二幂求和即证 (4)。

为在 (2) 使用应力波，先按同频测试稿 (5)–(6) 作有界逼近。这里给出参数依赖。闭楔测试的每个固定 Schwartz 半范数只有 $\epsilon^{-1}$ 的多项式费用，幂次可随阶数增长。先在用到的有限组真空图上把目标误差定为 $\epsilon^4$。以 $R_1=\epsilon^{-p_1}$ 截去远处及距两面 $R_1^{-1}$ 内的部分，$p_1$ 充分大，因只需固定阶半范数而且边缘平坦，此步可使误差至多 $\epsilon^5$。得到的应力窗所有固定阶半范数仍为多项式。再对闭对称应力算子用该稿 (5) 的对称有界逼近，谱阈值 $R_2$ 独立选取。在 Poincaré 群上用半径 $\epsilon^{p_3}$ 的磨光，先取 $p_3$ 充分大，使磨光支撑留在开楔，并使作用于未截谱应力真空向量的磨光误差在所需图中至多 $\epsilon^5$。这只需一次群微分及相应平移图。对谱截断后的真空误差，图微分和一次 $N$ 全部移到磨光核，代价为 $\epsilon^{-1}$ 的固定幂。用该稿 (5) 证明中的固定次矩上盖，最后取 $R_2=\epsilon^{-p_2}$ 充分大即可。这样近似测试的全部固定阶共轭导数及算子范数为多项式，满足 (2)。中心化及取翻号偶部不改变估计。

以 $q_c$ 作推进平均，得到 $q_d$。由 (2)、(4) 及原稿的普通图粗界，两个热配对均可用未逼近的波读取。第一行为
$$
            O\!\left(\epsilon(1+|\log\epsilon|)^2\sqrt\tau
                          +\epsilon^2\right),
$$
第二行为
$$
            O\!\left((1+|\log\epsilon|)^2\sqrt\tau+\epsilon^2\right).
$$
反向零旋转内部式中另有 $iG_{g'}B$，$B=-ib\partial_b$。此项在 $Z$ 上为零，更换热波按该稿 (9) 的证明至多付 $C\epsilon^{1/2-s}\sqrt\tau$，因为 $B$ 只对 Gaussian 求导。

## 合并

取 $\tau=\epsilon^\lambda$，$\tau'=\epsilon^8$，$\lambda\in(0,1)$ 固定充分小。应力波乘 $1-H(L/\tau)$ 的高端用 t16w 原稿 (2)、(9)，按其固定半范数证明，只多付 $(e\tau)^{-m}$ 的某个固定幂。使 $m\lambda$ 小于两条严格增益的一半即可。中间的差由上一节得到严格增益。最后只乘 $H(e^2L)H(L/\tau')$ 的低端仍有 (4) 中 $\sqrt{\tau'}$ 的上盖，直接用双楔稿 (3) 前后及反向零旋转稿 (2)–(3) 的粗界，只需至多再付 $C(1+\epsilon^{-1})$。若担心未截低端的 $N$ 域，可在 $L=0$ 附近先用光滑小窗扣掉最底段，(4) 的同一计算保证图收敛。故撤低端后的两个结论成立，常数只依赖 $e^{-1}$ 的固定幂。

对于前稿的远离磁窗的 $f$，取 $\varphi=\widehat f$。用本页的上盖代替前稿小质量与消矩一节，令 $e=\epsilon^\sigma$，$\sigma>0$ 充分小，其余按前稿 (3)–(5) 即得开头两结论。这里没有把 $\epsilon$ 的幂增益传给不作推进平均的任意固定纵向动量，也没有给出二次角矩的符号。
