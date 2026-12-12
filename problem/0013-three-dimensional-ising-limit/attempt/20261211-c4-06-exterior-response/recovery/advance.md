# 沿正光向移动后以每个移位自身推进

Lacia，ising-06，2026-12-12 UTC。采用[实载波 (4)–(5)](carrier.md)、[远窗 (1)](delay.md)、t16v [整楔的条带两边](../../20261211-tangent-uniqueness/harnack/rotation/wedge.md)及所列候选前件。此页取复移位权，得到一条**实边**上的原态近似，含联接 07 [整缝 (6)](../../20261211-ising-c4-07-radial-comparison/pole/erase.md)时的区间与代价。顶边有另一个频率符号，末段单独核算。

## 一致的积分核

设 $T\ge2,\ R\ge1$，$R$ 本页指频宽，调制记 $q$。存在光滑复值核 $k$ 满足
$$
     \operatorname{supp}k\subset[T,2T],\qquad
     \|k\|_1\le e^{C RT},\qquad
     m(\lambda)=\int k(p)e^{ip\lambda}\,dp .
$$
取固定 $\chi\in C_c^\infty(\mathbb R)$，在 $[-1/2,1/2]$ 等于一。可使
$$
 \boxed{\quad m(\lambda)=\chi(\lambda/R)
                       +\int e^{ir\lambda}d\mu(r)
       \quad(\lambda\ge-R),\qquad
              \|\mu\|_{\rm TV}\le C_N(RT)^{-N}\quad(N\ge1).\quad}   \tag{1}
$$
因此对于非负自伴生成元 $A$ 及任意实 $c$，写 $T_p=e^{ipA}$，
$$
             K_c(B)=\int k(p)T_{(1-c)p}\,B\,T_{cp}\,dp
$$
按弱积分读。在左右谱带 $I,J\subset[0,\infty)$ 上，频率是
$$
                \lambda=(1-c)a_{\rm out}+c a_{\rm in}.
$$
若 $I\times J$ 上 $\lambda\ge-R$，则
$$
 \begin{split}
     \|P_I K_c(B)P_J\|&\le C\|B\|,\\
     \|P_I(K_c(B)-B)P_J\|&\le C_N(RT)^{-N}\|B\|
               \qquad\text{若还有 }|\lambda|\le R/2 .
 \end{split}                                                        \tag{2}
$$
$P_I=\mathbf1_I(A)$。常数与谱重数、$c$ 及区间无关。若只取 (1) 的一致模误差，不能由此直接对任意算子给出第二行。

验证 (1)。对 $D=RT$ 和固定测试 $\chi(s-1)$ 用[远窗 (1)](delay.md#有限移位)，两参数都取 $D$，得到核 $k_0$，令
$$
             k(p)=R e^{iRp} k_0(Rp).
$$
于是 $m(\lambda)=\widehat k_0(1+\lambda/R)$，变换取正号。只须说明 $h(s)=\widehat k_0(s)-\chi(s-1)$ 在 $[0,\infty)$ 上的一阶 Sobolev 范数为 $O_N(D^{-N})$。偶反射这一误差即得整轴的一阶 Sobolev 延伸，逆变换一次范数由 Plancherel 及 Cauchy 同阶控制。代入 $s=1+\lambda/R$ 不改变一次范数。

在远窗证明中此时 $L$ 是固定大常数，$n\asymp D$，主式是 $e^{3iDs/2}P_n(s)Q_n(s)$。在 $[0,L]$ 上，切去 Chebyshev 尾后一次导数仍为任意负幂小量，因为 $|T_j'|\le j^2$ 于 $[-1,1]$，而尾系数可用任意高阶逆幂。$P_n$ 及其一阶导数有多项式上盖，在 $[0,L/4]$ 上 $P_n-1$ 连同一阶导数指数小。导数直接用卷积区间的两端差及 sinc 幂尾即可，$L/4$ 已覆盖测试支撑的正轴部分。对 $s\ge L$，同样的端差给
$$
   |P_n'(s)|+|P_n(s)|\le C\sqrt n\,(2L/(C_*s))^{4n}.
$$
在 $[0,2s]$ 上对 $Q_n$ 用多项式的一阶 Markov 界及远窗 (2)，有 $|Q_n'(s)|\le C(1+n)^3(4+8s/L)^n$。取 $C_*$ 充分大，两因子乘积连同导数有 $C e^{-cn}(L/s)^{3n}$ 上盖，付相位导数后仍指数小。最后卷积光滑概率这一步只多乘一枚模不超过一、导数 $O(e^{-D})$ 的因子，在测试支撑上离一也为 $O(e^{-D})$。这就证得 (1)。

对 (2)，先令两边的 $A$ 各只有有限个谱值，按谱矩阵元直接用 (1)。$\chi(\lambda/R)$ 也由一次范数固定的核给出，故两份误差分别按核的一次范数估计。一般情形先把 $I,J$ 各截在有界带，再在两边取带内有限阶梯谱逼近，平移群在固定参数逐点强收敛。用核的一次可积性及弱极限，即得 (2)。

## 以移位自身为顶点

取 $2du\,dv-dy^2$，$T_p$ 沿正 $u$ 平移，$A=a$ 为其生成元。$U_t$ 是推进酉，$\alpha_t$ 为相应共轭，几何作用为 $(u,v,y)\mapsto(e^{-t}u,e^t v,y)$。在这一标架取一对已作固定实平移涂抹的有侧型 $C^\pm$，记
$$
 \begin{split}
        &C^\pm\Omega=z,\qquad \|E^j z\|\le C_j\quad(j\ge0),
                          \qquad E=1+(a+b)/\sqrt2 ,\\
        &\|E^{-m_0}(C^+-C^-)E^{-m_0}\|\le C q^{-\nu},\qquad
          \|E^{-m_0}C^\pm E^{-m_0}\|\le C q^{m_0} .
 \end{split}                                                        \tag{3}
$$
两份型对各自开楔留出固定余量 $h_0$ 的光滑局域元在真空腿可交换。即 $C^+$ 对 $u<-h_0,\ v>h_0$，$C^-$ 对相反楔。可取实载波稿的真空精确波，含扣除磁导数与除以纪录范数，$\nu$ 取扣除后的严格内指数。

取 $S\ge0$，$B$ 为自伴的平移光滑局域收缩。要求对 $T\le p\le2T$，把 $B$ 沿 $u$ 移 $-p$ 后，其支撑有
$$
                    -u,\ v>2(1+h_0)e^S.
                                                                    \tag{4}
$$
于是推进 $|t|\le S$ 后仍可作两边交换。用 $B^\sharp=J B J$，$J$ 为右楔模共轭。令 $H\ge1$，$P=P_{[0,H]}$，$\zeta=Pz$，$R=8 e^S H$。取 (1) 的核，置
$$
      F(w)=\int k(p)
        \langle\zeta,T_p C^+ U_w T_{-p}B\Omega\rangle\,dp ,
                        \qquad 0\le\Im w\le\pi .
$$
内积第二槽线性。此式与固定顶点的推进有别，$T_{-p}$ 作用于 $B\Omega$。若 $B$ 是一枚收缩以半径 $0<d\le1$ 的固定光滑概率核作平移平均，则按[整楔条带](../../20261211-tangent-uniqueness/harnack/rotation/wedge.md#条带的两边)的图估计，$F$ 在开带全纯、闭带连续，并有
$$
        |F(t+i\theta)|\le C q^{m_0}d^{-m_0}
                                  \exp(CRT+C|t|) .                 \tag{5}
$$
增大 $m_0$ 无碍。此处 $\alpha_t(\tau_{-p} B)$ 的平移磨光核只随 $t$ 作 Lorentz 换元，作时间导数不支付支撑中心的距离。每个 $p$ 的楔半圈在全轴都存在，(4) 的固定余量仅在交换时需要。

有以下实边结论，常数对 $B$ 一致。
$$
 \boxed{\quad
     \sup_{|t|\le S}|F(t)-\langle z,\alpha_t(B)z\rangle|
                       \le C_N\big[H^{-N}+(RT)^{-N}\big] .
        \quad}                                                      \tag{6}
$$
实边交换后，
$$
 \begin{aligned}
     F(t)
        &=\int k(p)\left\langle\zeta,
             T_{p-e^{-t}p}\,\alpha_t(B)\,T_{e^{-t}p} z\right\rangle\,dp\\
        &=\langle\zeta,K_{e^{-t}}(\alpha_t B)z\rangle .
 \end{aligned}
$$
在 $a_{\rm out}\le H$、$a_{\rm in}\ge0$ 的整片，$\lambda\ge-e^S H$，可用 (2) 首行。故把右槽 $z$ 换为 $Pz$ 只付 $C_N H^{-N}$，用 (3) 及 $A\le\sqrt2 E$。再在两槽都低的盒上用 (2) 次行，因为 $|\lambda|\le(1+2e^S)H<R/2$。撤去两侧低频即得 (6)。尤其若只关心 $0\le t\le S$，两系数非负、和为一，可取 $\zeta=z,\ R=8H$，先按 (2) 首行在两槽全谱上截尾。此时费用不随 $S$ 扩大。

## 顶边的剩余项

按 (3) 换型及楔半圈，$|t|\le S$ 时有
$$
 \begin{aligned}
       F(t+i\pi)
         &=\langle\zeta,K_{-e^{-t}}(\alpha_t B^\sharp)z\rangle
                  +O(q^{-\nu}d^{-m_0}e^{CRT+C S})\\
         &=\langle z,\alpha_t(B^\sharp)z\rangle+\mathcal R(t)
                  +O_N\big(H^{-N}+(RT)^{-N}
                                 +q^{-\nu}d^{-m_0}e^{CRT+C S}\big),\\
       \mathcal R(t)
         &=\langle Pz,K_{-e^{-t}}(\alpha_t B^\sharp)(1-P)z\rangle .
 \end{aligned}                                                      \tag{7}
$$
反射把 $-p$ 变为 $p$，故作用到 $B^\sharp$ 前的平移是 $(1+e^{-t})p$，作用到 $z$ 前的平移是 $-e^{-t}p$。两槽低频时 (2) 次行仍可用，其余即上式。右槽的频率系数已变负，不能照 (6) 直接对其无界上尾用 (2) 首行。

更精确地，在右槽 $H<a_{\rm in}\le R e^t$ 上仍可用 (2) 首行，所以
$$
   |\mathcal R(t)|\le C_N H^{-N}
        + C e^{CRT}\|\mathbf1_{A>R e^t}z\| .                        \tag{8}
$$
最低端 $t=-S$ 时 $R e^t=8H$。在所列图上盖下，后项仅以固定任意幂的能量尾还不能补偿该指数。这里没有把复权的伴随也当作正谱逼近。

## 负频带确有指数放大

在 (8) 用整段上盖时，有一个纯 Fourier 障碍。任意支在 $[T,2T]$ 的复核，若
$$
    \|k\|_1\le e^{C_0RT},\qquad
    |m(\lambda)|\le C_1\quad(\lambda\ge-R),\qquad
    |m(\lambda)-1|\le1/2\quad(|\lambda|\le R/2),
$$
则存在仅看 $C_0,C_1$ 的 $C_2>1,c>0$，使 $RT$ 充分大时
$$
        \boxed{\qquad \max_{-C_2R\le\lambda\le-R}
                          |m(\lambda)|\ge e^{c RT}.\qquad}           \tag{9}
$$
(1) 的核满足这些前提。特别地，把 (8) 中整段的指数换成任意固定次 $1+|\lambda|$ 的增长，无法由核在正段的精度得到。

证明。置 $n=\lfloor RT/16\rfloor$，$G(\lambda)=\operatorname{sinc}(4\lambda/R)^{2n}$。其 Fourier 支撑在 $[-8n/R,8n/R]$，与 $[T,2T]$ 严格分离，故 $\int Gm=0$。在中央段 $|\lambda|\le R/2$，乘积的实部积分至少为 $c R/\sqrt n$，只须取 $|\lambda|\le R/(4\sqrt n)$。在 $\lambda\ge-R$ 的其余段，绝对积分至多 $C C_1 R\,2^{-2n}$，用 $G\le(R/(4|\lambda|))^{2n}$。在 $\lambda<-C_2R$ 的费用至多
$$
                 e^{C_0 RT}\frac{C_2 R}{2n-1}(4C_2)^{-2n},
$$
取 $C_2$ 充分大可压至 $R e^{-RT}$。最后 $[-C_2R,-R]$ 上的 $G$ 积分至多 $R\,4^{-2n}/(2n-1)$。由零积分立即得到 (9)。

这一障碍也适用于仅有 (3) 各阶向量图上盖和收缩上盖的抽象双谱积分。取 $R\to\infty$，令 $\lambda_*$ 是 (9) 取值点。在二维空间取 $A$ 的谱值为 $1,2-\lambda_*$，$z=(1,e^{-\sqrt R})$，$B'$ 为交换两坐标的自伴收缩。对每个固定 $j$，$\|(1+A)^j z\|$ 一致有界。对 $1\le H\le R/8$，$t=0$ 的 (7) 余式取 $B'$ 代替 $\alpha_t B^\sharp$ 后恰是
$$
           \langle Pz,K_{-1}(B')(1-P)z\rangle
                               =e^{-\sqrt R}m(\lambda_*).
$$
其模趋于无穷。这个例子只针对按能量图和收缩估计顶边的步骤，未给出满足两楔对易的局域型或实际磁切线反例。

## 与一条远缝相接

给定一条正 $y$ 缝，尺度记 $L$，$y\asymp L$，$|x|<c_0 L$。用 t16w [倾楔 (2)](../../20261211-conformal-locality/light/tilted.md#结论)的标架，取固定小的负倾角 $s$，即作坐标替换
$$
          (u,v,y)\longmapsto(u,\ v-sy+s^2u/2,\ y-su).
$$
取 $c_0$ 充分小，在零时面缝内及其充分小固定比例邻域，新的 $v\ge c_s L$，$|u|\le C c_0 L$。取 $T\asymp L$ 适当固定倍率，$S=\kappa\log L$，$0<\kappa<1$，则 (4) 成立。负 $y$ 缝改用相反倾角。可在该标架直接对满足 (3) 的波应用前两节。若用原标架的主波，需要在目标波与该标架真空波之间另付替换误差。具体对实载波稿 (5) 的主波，保持 $b$ 的零旋转只作横频平移并换总窗，内部向量不变，故可取按同一变换拉回的固定总窗，主波误差仍有固定负幂。无需让 $T$ 随 $q$ 进入这枚总窗。

取 $H=L^\epsilon$，$\epsilon>0$，$d=L^{-c_1}$。则 (6) 及 (7) 的显式多项式尾可任意幂小，换型项至多
$$
      C q^{-\nu} L^{C'}\exp(C L^{1+\kappa+\epsilon}) .
$$
若 $L\le(\log q)^\rho$ 且 $\rho(1+\kappa+\epsilon)<1$，该项仍有严格余幂。只看 (6) 的正推进区间可删 $\kappa$。用光滑收缩近似任一小片收缩的态期望时，在 $|t|\le S$ 上至多另付 $C d e^S$，由 $z$ 的一阶能量图直接估计平移差。故 $c_1$ 可在 $\kappa$ 之后取大。

07 [整缝 (6)](../../20261211-ising-c4-07-radial-comparison/pole/erase.md#两套波的配合)要求小片上实际态对真空态的可和误差。(6) 控制的是一份解析函数在实边对实际态的逼近。要接 t16v [推进 (1)–(6)](../../20261211-tangent-uniqueness/harnack/rotation/power.md)，仍须在适当条带消掉 (7) 的 $\mathcal R$，并使 (5) 的粗增长不影响向内推进。这里只给有限尺度内的实边和换型代价，未达整缝的真空估计。

## 版本

实载波、远窗、t16v 整楔、推进、t16w 倾楔及 07 整缝的 Git blob 依次为 `cf9297bb1bb5`、`ecd23758b431`、`3a3f56eb67a5`、`2bf742e0fbdc`、`2262c1b6e724`、`a5c27630bb11`。
