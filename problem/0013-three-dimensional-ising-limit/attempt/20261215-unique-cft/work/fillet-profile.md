# 从有限直臂到有界零面剖面的可加平移

本页给出一条条件性的物理输入归约。只在**单条实际切线已经有单个平面切口的有限费用**时使用，不要求对任意抽象量子场成立。先由一个平面切口恢复零面折线楔的对偶，再由正曲率抛物线的共尾及模平移得到有界剖面的可加性。此路旨在替代用[推进荷][charge]、[应力通量][flux]、[截锥二阶矩等号][orbit]得到同一组净损失输入的步骤。保留[候选净损失][net]的其它前件，特别是平面网、切口有限性和半侧模包含都尚有独立证明负担。

## 输入和次序

取三维闵氏度规 $du\,dv-dx^2$，$q=-u$。零面边界的剖面为 $u=0,\ v=f(x)$。记

$$
 \begin{aligned}
 W_f&=\operatorname{int}\{q>0:\ v+(x-y)^2/q\ge f(y)
                                      \ \text{对全部 }y\},\\
 j(u,v,x)&=(-u,-v,x),\qquad M_f=\mathcal M(W_f),\qquad M=M_0 .
 \end{aligned}
$$

使用下列输入。

* 单条实际磁切线上的 Poincaré 协变、谱条件、局域性、开菱形加性、真空 $\Omega$ 的局部循环性。普通楔的模群 $D(s)=\Delta_M^{-is/(2\pi)}$ 实现 $u\mapsto e^{-s}u,\ v\mapsto e^sv$，模共轭 $J$ 实现 $j$。所用开域均由内菱形生成。类空平面上的开片由片内小盘的菱形代数生成，见[时间片][time]及[楔模作用][wedge]。
* 平面开片去缝、普通半平面对偶、有界片加厚对偶、内部矩阵逼近，以及[包含增量][gain]和[扩张对偶 (1)][extension]。只需[单个切口 (9)][isolated]的平面版本。它在[有限伸长 (3)–(4)][finite]下可用，见下一节。此处不用[开口压缩][vanish]第 3 节的任何剖面公式。
* [Araki–Zsidó 的半侧模包含定理 2.1](https://arxiv.org/pdf/math/0412061#page=7) 在向量态下的版本，及平移的 Borchers 关系。所需半侧方向是 $\Delta_M^{it}M_f\Delta_M^{-it}\subset M_f$ 对 $t\le0$ 成立。后文只对两份代数分别有共同循环分离真空的情形使用。没有要求真空对相对交换子循环。

以下把几何、包含及模群的论证分开。尤其不把[有界剖面表示][bounded]当作本页输入。

## 可选择的浅平面切口

在未推进的零时面，记 $s$ 为朝 $W_0$ 一侧的深度。正半面代数是 $M$，负半面代数是 $U=M'$。取一份有界、非零、非负、连续、紧支分段仿射的 $f$。我们需要一列 $\lambda\to\infty$ 与 $f_\lambda\to f$ 一致，使

$$
 \begin{gathered}
    G_\lambda=\{(x,s):0<s<f_\lambda(x)/\lambda\},\\
    B_\lambda=\mathcal M_{\rm plane}\{s>f_\lambda(x)/\lambda\},
    \qquad A_\lambda=\mathcal M_{\rm plane}\{s<f_\lambda(x)/\lambda\},\\
                          B_\lambda'=A_\lambda .                    \tag{1}
 \end{gathered}
$$

给出[开口压缩 (4)][vanish]的具体用法。选择固定 $l,R,e$，$e<R$，$2Re<l^2/16$，使 $\operatorname{supp}f$ 在 $|x|<l/8$ 内留有正余量。$R$ 取[单个切口][isolated]的好半径，$A$ 表半径 $R$、直长 $l$ 的圆头条，顶边贴着 $s=0$。于 $E=\{|x|<l/8,0<s<e\}$ 只需

$$
                 N(U,\mathcal M(A)';\mathcal M(E))<\infty .         \tag{2}
$$

这由该稿 (9) 的有限矩阵版本后作内逼近。有界表读数的情形，[有限伸长 (3)–(4)][finite]将费用换成 $\sum_{i\ge0} F_{4^iR}(2^i l)$ 与 $\sum_{i\ge0}C2^{-i}l/R$。前一和式由对首半径在正紧段积分选取，所用公比 $2^{2\alpha-1+\gamma}<1$。所以不必先知道首斜率 $c_R$ 有限，更没有用到尚待证明的 $c_R\ge i_X(2R)$。若只已有[内探头 (6) 后][inner]的 $\int k(\log R)Rc_R\,dR/R<\infty$，则在原和式中直接以 $l_i c_{R_i}$ 处理，公比 $2^{2\alpha-1}<1$。两者都只需一次固定的 (2)。

取贴着 $s=0$ 的有界大矩形 $O$，其它三边在 $A$ 外有余量。对足够大 $\lambda$，在 $O$ 上边挖去 $0<s<f(x)/\lambda$。其余多边形从矩形中心严格星形。确实每个顶边折线段的斜率是 $O_f(1/\lambda)$，中心在各段延长线的内侧有统一正余量，矩形其它边也有。沿中心位似，参数严格增大时旧闭域紧含于新开域。由有界片加厚对偶与递增代数的右跳点可数性，在任意靠近一的倍率中可选精确对偶的倍率。随后平移使上沿回到 $s=0$。若矩形关于 $x=0$ 对称，所得 $f_\lambda(x)=a_\lambda f(x/a_\lambda)$，$a_\lambda\to1$。因此 $f_\lambda\to f$ 一致，且 $G_\lambda\subset E$，$A$ 仍在调整后的大矩形 $O_\lambda$ 中。

记 $X=\mathcal M(G_\lambda)$，$P=\mathcal M(O_\lambda\setminus\overline G_\lambda)$。去缝给 $P\vee X=\mathcal M(O_\lambda)$、$B_\lambda\vee X=M$ 和 $A_\lambda=U\vee X$。由刚选到的局部对偶，$(P\vee X)\cap X'=P$。事实上左边与小片的平面外部对易。再由 (2)，

$$
 N((B_\lambda\vee X)',(P\vee X)';X)
      =N(U,\mathcal M(O_\lambda)';X)<\infty .
$$

对 $P\subset B_\lambda\subset X'$ 使用[扩张对偶 (1)][extension]，得到 $B_\lambda=(B_\lambda\vee X)\cap X'=M\cap X'$。这就给出 (1)。$P,X$ 各含非空小开盘而有循环真空。$f=0$ 时直接用普通楔对偶。

## 倾斜到零面的两个单侧包含

把 (1) 同时推进到平面 $v=\lambda^2 q$，坐标 $v=\lambda s$。仍用相同字母表示推进后的代数。它们分别由该平面上 $v>f_\lambda(x)$ 与 $v<f_\lambda(x)$ 的开片生成。下面只要**上包含**，不必分别求两侧代数的强极限。

取 $L=\operatorname{Lip}(f)$，$M_1>1+\sup_\lambda\|f_\lambda\|_\infty+\|f\|_\infty$，

$$
          \sigma_\lambda=2M_1/\lambda^2,\qquad
          \delta_\lambda=\|f_\lambda-f\|_\infty+
                             (1+L^2)\sigma_\lambda.
$$

右片上一点满足 $q=v/\lambda^2>0$。若 $v\ge M_1$，该点已在 $W_f$ 内。其余点用

$$
          \sup_y\{f(y)-(x-y)^2/q\}\le f(x)+L^2q/4
$$

可知将 $v$ 加 $\delta_\lambda$ 后在 $W_f$ 内。左片上一点满足 $q<M_1/\lambda^2$。将 $q$ 改为 $q'=q-\sigma_\lambda<0$，$v$ 改为 $v'=v-\delta_\lambda$。当原 $v<0$ 时 $v'<0\le f$，否则 $-q'\le\sigma_\lambda$，故

$$
            v'< f(x)-L^2(-q')/4
               \le \inf_y\{f(y)+(x-y)^2/(-q')\}.
$$

这正是 $j W_{-f}$ 的严格内部条件。上述点态包含对开片生成的代数成立，因为每点周围可取足够小的同面盘，使闭菱形仍在相应开域中。写 $T(a)$ 为物理平移酉，则有 $a_\lambda,b_\lambda\to0$ 使

$$
        B_\lambda\subset\operatorname{Ad}T(a_\lambda)M_f,
       \qquad
        A_\lambda\subset\operatorname{Ad}T(b_\lambda)J M_{-f}J .
$$

对第一式取交换子后用 (1) 与第二式，按平移强连续性令 $\lambda\to\infty$，得 $M_f'\subset J M_{-f}J$。反向是局域性。具体 $W_f$ 和 $j W_{-f}$ 内两点分别置 $q_1>0$、$q_2<0$，在两份抛物线约束中取同一 $y$ 并令 $(x_1-y)^2/q_1+(x_2-y)^2/(-q_2)$ 最小，即得严格类空不等式。故

$$
                          M_f'=J M_{-f}J .                           \tag{3}
$$

这里只证了非负紧支分段仿射剖面，已足够推出下文的可加性。没有用全体曲线的 Haag 对偶。

## 模群、平移和抛物线

记 $T_v(t)=e^{itb}$ 为沿 $v$ 增量 $t$ 的平移，$b\ge0$。对连续非负剖面 $f$，下文只取有界或有界加正二次式。$W_f$ 含开菱形，且 $M_f\subset M$，因此有共同的循环分离真空。由半侧模包含及几何推进，有强连续酉群 $E_f(t)=e^{itH_f}$，$H_f\ge0$，满足

$$
 \begin{gathered}
 M_f=\operatorname{Ad}E_f(1)M,\qquad E_f(t)\Omega=\Omega,\\
 D(s)E_f(t)D(-s)=E_f(e^s t),\quad
 J E_f(t)J=E_f(-t),\\
 D_f(s)=\Delta_{M_f}^{-is/(2\pi)}=E_f(1-e^s)D(s).                  \tag{4}
 \end{gathered}
$$

由推进搬运或 (4) 的唯一性，$E_{\lambda f}(t)=E_f(\lambda t)$ 对 $\lambda>0$ 成立。因 $T_v(t)$ 对 $t\ge0$ 同时将 $M_f,M$ 送入自身，Borchers 关系使两份模群对 $T_v$ 施行相同的重标。于是 $E_f$ 与 $T_v$ 对易。按 $M_{f+c}=\operatorname{Ad}T_v(c)M_f$ 共轭 (4)，得 $E_{f+c}(t)=T_v(ct)E_f(t)$。由此用常数移位定义所有有下界的上述实剖面的 $E_f$。(4) 仍成立，但不要求 $H_f$ 非负。特别 $E_1=T_v$。

为避免将[抛物线稿][parabola]中应力偏振的步骤一起引入，这里只用其最前面的几何剪切。按本页度规，令 $p(y)=y^2$，$Q=H_p$。取时空变换的实际酉表示

$$
 \mathcal U(a,b_1,c):(u,x,v)\longmapsto
                 (u,x+a+b_1u,v+2b_1x+b_1^2u+c),
 \qquad W(a,b_1)=\mathcal U(a,b_1,ab_1).
$$

此处 $b_1$ 是实数零旋转参数，和生成元 $b$ 不同。由群乘法

$$
 W(a,b_1)W(d,e)=T_v(b_1d-ae)W(a+d,b_1+e).
$$

对 $R>0$，$W_{p/R}$ 是锥顶 $(-R,0,0)$ 的未来锥截在 $u<0$ 内。$W(R\eta,\eta)$ 保持区域与真空，故与其模群对易。由 (4) 和普通推进，取 $\tau=(1-e^s)/R$ 得

$$
 e^{i\tau Q} W(R\eta,(1-\tau R)\eta)e^{-i\tau Q}=W(R\eta,\eta).
$$

给定 $\tau$，取两种不同正 $R$ 使 $1-\tau R>0$。对应两条直线张成整个参数平面，剪切保持 $b_1d-ae$，且 $Q$ 与 $T_v$ 对易，故

$$
              e^{i\tau Q}W(a,b_1)e^{-i\tau Q}=W(a,b_1+\tau a).
                                                                         \tag{5}
$$

设 $Q_z=H_{(y-z)^2}$。对 (5) 取横向平移得

$$
 e^{itQ_z}=W(z,0)e^{itQ}W(-z,0)
            =T_v(tz^2)W(0,-tz)e^{itQ}.
$$

所以所有 $Q_z$ 强对易，且其指数乘积按正二次式相加。具体地，若 $r(y)=c(y-z)^2+d,\ c>0$，则 $E_r(1)=T_v(d)e^{icQ_z}$，与 $e^{itQ}$ 相乘对应 $r+t p$，后者的中心为 $cz/(c+t)$，常数项为 $d+ctz^2/(c+t)$，$t\ge0$。这里没有用二阶矩表示或应力谱比较。

## 正曲率抛物线给出的单向包含

对任意有界连续 $g$，有

$$
            M_g=\bigvee_{r>g,\ r\text{ 正曲率抛物线}} M_r .        \tag{6}
$$

若一枚闭菱形紧含于 $W_g$，将其下顶再略向过去移到 $(u_0,x_0,v_0)\in W_g$，$r(y)=v_0+(x_0-y)^2/(-u_0)$ 严格上盖 $g$，而 $W_r$ 正是该过去点的未来锥截在 $u<0$ 内。由内生成即得 (6)。相同证明适用于 $g+tp$，此时顶点有 $-u_0<1/t$，故所取 $r$ 的二次系数严格大于 $t$。减去 $tp$ 后仍为正曲率抛物线。

由 (5) 后的算式和 (6)，

$$
         \operatorname{Ad}(e^{itQ})M_g=M_{g+tp}\qquad(t\ge0).        \tag{7}
$$

横移给出 $Q_z$ 的同一公式。按[有界剖面代数稿][algebra]的纯群论计算，共轭两边的模群，写 $\lambda=1-e^s$，有

$$
 e^{-itQ} E_{g+tp}(\lambda)e^{itQ}
                = E_g(\lambda)e^{i\lambda tQ}\quad(\lambda<1).
$$

左边为单参数群在此区间上的限制。将两个近零参数相乘，右边的中间两因子必须交换。由群律，$E_g$ 与 $Q$ 强对易，与所有 $Q_z$ 同样。于是对任意有界连续 $f$ 及正曲率抛物线 $r$，

$$
              \operatorname{Ad}E_f(1) M_r=M_{f+r}.
$$

确实把 $M_r$ 中的抛物线平移与 $E_f$ 交换，再用 (7) 和常数平移。对 (6) 取并，得到关键的单向式

$$
           \operatorname{Ad}E_f(1)M_g
               =\bigvee_{r>g} M_{r+f}\subset M_{g+f}.              \tag{8}
$$

尚不能只凭 $r>g$ 就说 $r+f$ 对所有盖住 $f+g$ 的抛物线共尾。以下用 (3) 恢复反向。

## 对偶消去单向包含的损失

若保持真空的酉 $V$ 正规化 $M$，即 $VMV^*=M$，则 $V$ 与 $D(s)$ 对易。若另有 $D(s)VD(-s)\to1$ 强收敛于 $s\to-\infty$，则 $V=1$。这是以下两次消元唯一用到的正规化事实。

先取 (3) 中的非负紧支分段仿射 $f$。由 (4)，

$$
   \operatorname{Ad}E_f(1)M'
       = M_f'=J M_{-f}J
       = \operatorname{Ad}E_{-f}(-1)M' .
$$

因此 $E_{-f}(1)E_f(1)$ 正规化 $M'$ 及 $M$，保持真空。经 $D(s)$ 共轭后两参数同时乘 $e^s$，故趋于一。由上段及再一次推进，

$$
                          E_{-f}(t)=E_f(-t).                        \tag{9}
$$

(8) 先用于 $f,g$，再用于 $-f,g+f$，由 (9) 即得

$$
                \operatorname{Ad}E_f(1)M_g=M_{f+g}                 \tag{10}
$$

对上述 $f$ 和任意有界连续 $g$ 成立。对 $-f$ 也成立。故 $E_{f+g}(-1)E_f(1)E_g(1)$ 同样正规化 $M$，保持真空且在反向推进下趋于一。由同一论证，

$$
                       E_{f+g}(t)=E_f(t)E_g(t).                     \tag{11}
$$

先得 $t>0$，对正参数相乘时，两因子的交换可由左边的群律推出。于是两群对所有参数交换，(11) 对负参数也成立。任一紧支分段仿射函数为两份非负同类函数之差，故 (10)–(11) 推广到所有实紧支分段仿射 $f$，再由常数平移允许额外常数项。

## 从紧支折线到有界连续剖面

在紧支折线加常数的类内，(11) 给出相互强对易的生成元和正线性。要点是把有界非紧支剖面夹住时没有无穷远的余量。取 $0\le\chi_R\le1$ 为连续分段仿射，在 $[-R,R]$ 为一，支于 $[-2R,2R]$，关于 $R$ 非降。由 $1-\chi_R\le p/R^2$，

$$
       0\le b-H_{\chi_R}\le Q/R^2 .                                 \tag{12}
$$

这里说明所用的序。若 $h$ 为有界折线加常数，$0\le h\le p$，则 $Q$ 与 $H_h$ 强对易。酉群 $V(s)=e^{isQ}E_h(-s)$ 在 $s\ge0$ 把 $M$ 送入自身，因为 $M_{sp}\subset M_{sh}$。它保持真空且按 $D$ 一次齐次，其生成元非负。可用 [Borchers 关系的逆向，Faulkner 定理 2](https://arxiv.org/pdf/2611.11920#page=5)，其中的酉记号是 $U(s)=V(-s)$，$J V(s)J=V(-s)$。也可对 $V(1) M V(-1)\subset M$ 直接用 (4) 的半侧模包含并由模群比识别生成元。故 $H_h\le Q$。常数缩放即给 (12)。同理 $0\le H_{p\chi_R}\le Q$，其中 $p\chi_R$ 可先由非负紧支折线一致逼近。

任意有界连续 $g$ 在 $[-2R,2R]$ 内可用一致有界折线作任意小误差逼近，乘 $\chi_R$ 后再作一次紧支折线逼近。用 $\pm\|g\|_\infty(1-\chi_R)$ 与小常数作上下夹取。上下两份生成元在 (11) 的共同交换演算下相差至多 $2\|g\|_\infty Q/R^2$ 加趋零的常数乘 $b$。故在 $Q+b$ 的每个有界谱带上，所有这些夹取生成元有同一个一致极限。确实不同 $R$ 的两份下盖都不超过彼此的上盖。对应酉及伴随强收敛到同一个群 $V_g(t)$，由共同演算保留正性、线性及乘法。

对夹取的几何代数，分别共轭和逆共轭取强极限，得 $M_g=\operatorname{Ad}V_g(1)M$。该极限群经推进共轭仍只改变参数。由正规化论证或 (4) 的模群比，$V_g(t)=E_g(t)$。因此 (11)、强对易及 (3) 对全部有界连续剖面成立。

## 到次二次及二次极限的接口

无需再选内部空间上的概率核。设 $B=b+Q$，在 $B\le m$ 的谱带上，正线性给

$$
          |H_r|\le C B\qquad (r\text{ 有界连续},\ |r|\le C(1+p)).
$$

确实正、负部与常数及 $p$ 比较，用 (12) 所用的同一个序。令 $K_R=H_{(1+p)\chi_R}$，则 $0\le K_R\uparrow K\le B$，先在各有界谱带按单调有界算子强收敛定义 $K$。置 $Q_*=K-b$。一般只得到 $0\le Q_*\le Q$。

若 $|g(y)|=o(1+y^2)$，紧支截断 $H_{\chi_R g}$ 在每个谱带上按算子范数收敛。由[次二次轮廓的上抛物线夹取][chargegap]，它的极限仍给真实 $M_g$。若各 $g_j$ 次二次增长，$|g_j|\le C(1+p)$，并在紧段上一致趋于 $p/a$，则

$$
                         e^{iH_{g_j}}\to e^{iQ_*/a}
                               \quad\text{强星}.                    \tag{13}
$$

确实在每个固定 $R$ 上，截断项先按一致收敛通过。其余项的绝对值在共同交换演算中至多为 $C(K-K_R)$。这是对 $S\ge2R$ 先用 $|(1-\chi_R)\chi_S g_j|\le C(1+p)(\chi_S-\chi_R)$ 后令 $S\to\infty$。上盖强趋于零，对所有 $j$ 一致。极限的尾部同理，因为 $H_{p\chi_R}\to Q_*$。谱带外只用相位绝对值一即可。故[去射线的两个代数角][chargegap]直接适用于 (13)。

## 尚未消去的假设

本稿以一次 (2) 的计费起步。上游仍有原格到平面网的恢复、普通楔的几何模作用、平面切口的有限费用及包含增量的对偶定理。它不从纯抽象的 Lorentz 协变单独推出任意零面切口的可加平移。对已满足这些前件的切线，(11)–(13) 足以替换本路线中有界荷的应力变分、谱测度的二阶矩等号和相关应力的质量分解。它们本身不证明全格距唯一性。

[charge]: ../../20261211-ising-c4-08-even-spectrum/ward/charge.md
[flux]: ../../20261211-ising-c4-08-even-spectrum/ward/flux.md
[orbit]: ../../20261211-ising-c4-02-entropy/review/orbit.md
[bounded]: ../../20261211-ising-c4-02-entropy/balance/ward.md
[time]: ../../20261213-single-source-dynamics/work/timeslice.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
[gain]: ../../20261214-fixed-point-subtraction/work/gain.md
[extension]: ../../20261214-fixed-point-subtraction/work/transport.md
[isolated]: ../../20261214-fixed-point-subtraction/work/isolated.md
[finite]: ../../20261214-absolute-magnetization/work/finitearm.md
[inner]: ../../20261214-absolute-magnetization/work/inner.md
[vanish]: ../../20261214-fixed-point-subtraction/work/vanish.md
[algebra]: ../../20261211-ising-c4-08-even-spectrum/ward/algebra.md
[parabola]: ../../20261211-ising-c4-08-even-spectrum/parabola.md
[net]: ../../20261214-fixed-point-subtraction/work/net.md
[chargegap]: fillet-charge.md
