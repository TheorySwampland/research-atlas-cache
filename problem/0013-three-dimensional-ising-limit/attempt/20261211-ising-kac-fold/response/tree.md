# 随机矩形树上的精确三次幂

本页使用[分组稿](packet.md)及[相对切胞](cut.md)的全部候选前提。思路取自 09 端的[三次幂交接][handoff]和[弱尺度稿][scale]。改变之处是不用外势停胞，逐层预留相对切胞的幂余量，最后才沿每条分支计算局部补偿。没有对子胞重用原场近极值性。

## 陈述

固定一条实际磁切线，最近邻、精确临界、零场、无限体积自由态，允许改磁单位。非负有界紧支密度 $h$ 质量 $M>0$，令 $Q=Q(h)$，$E=DQ(h)[h]$。取 $r_j=2^{-j}$（$j\in\mathbb Z$），固定 $p>0$ 及整数 $m\ge0$。记
$$
 q_j(x)=g(r_j)Q(h_{B_{r_j}(x)}),\qquad
 b_j(x)=b_x(h_{B_{r_j}(x)}),\qquad
 B(x)=\sum_j q_j(x)^p b_{j+m}(x).
$$
若 $e=\sup_{x,r>0}g(r)Q(h_{B_r(x)})$ 充分小，则
$$
      \boxed{\qquad E+\int B(x)h(x)\,dx\ \ge\ c\,Q^3/M^2 .\qquad}  \tag{1}
$$
这里 $c>0$ 与 $e$ 的阈值可依赖 $p,m$。$r_j$ 可改用固定 $B_0>1$ 进制，或通乘任意常数，证明不变。特别可取[弱尺度 (2)][scale]中的进制、$p>2$ 和 $m=4$。与[固定 $3+\kappa$ 的稿件][power]不同，这里的三次幂没有增量，代价是左侧另有局部梯度项。下文还可把 $B$ 的和换成上确界。没有声称 $E$ 单独有此下盖。

## 树的测度

从包住支撑的一枚立方开始。每个非空矩形 $C$ 按最长边垂直切开，若并列则依坐标顺序取一条。切点在该边中间三分之一内均匀，条件于已有树各自独立。记其子胞为 $D$，边长最大值为 $R_C$，长短比至多三。再下 $k$ 代，长度至少为 $3^{-k}R_C$，至多为 $(2/3)^{\lfloor k/3\rfloor} R_C$。记
$$
    S_C=\sum_{D\text{ 子胞}} Q_D,\qquad
       \lambda_C=Q_C/S_C,\qquad 1/2\le\lambda_C\le1 .
$$
沿枝以 $Q_D/S_C$ 分配条件概率，余下零荷胞不进入。记 $\nu$ 为根起的末端分布，$\nu_C$ 为从当前胞重新起步的分布。它们依赖整棵树。记 $T(x)=\sum_{C\ni x}-\log\lambda_C$，沿唯一路径求和。则
$$
                     d\nu(x)=Q^{-1}e^{-T(x)}h(x)\,dx .            \tag{2}
$$
事实上第 $n$ 代胞质量为 $Q_C/Q$ 乘严格祖先的 $\lambda$ 之积。当最大边长趋零时，$Q_C/\int_C h\to1$ 一致于非空胞，由小胞方差、$b\ge M(h_C)^{-2}$ 及 $b\le1$，这里 $M(\cdot)$ 指矩母函数。故对任意连续函数的积分按各胞内 $h$ 加权平均替换后取极限，得到 (2)。胞界由绝对连续性可忽略。固定密度时各极细层 $1-\lambda_C$ 由小胞方差上盖，用滑动幂可和；各对数及下文的熵均可先在这份固定密度下求和。

## 单胞上的粗估计

固定非空 $C$，以下期望 $\mathbb E$ 只对从 $C$ 开始的随机切面，其自身形状已给定。简记
$$
 R=R_C,\quad \theta=g(R) Q_C,\quad
 a(x)=\sup_{0<l\le R}(l/R)^\omega g(l)
                          Q(h_{C\cap B_l(x)}),\quad
       d\pi=d\mu_C/Q_C .
$$
$\theta\le a(x)\le e$。$\omega$ 取[切胞 (1)–(2)](cut.md)中允许的充分小常数，特别 $\omega<1/16$。各胞 $C$ 形状一致故以下常数统一。对给定 $x\in C$，以 $D_k(x)$ 表后 $k$ 代中包含 $x$ 的胞，$d_k(x)$ 为 $R$ 与到沿途新切面的最小距离两者中较小者。令 $z_k=d_k/R$。则
$$
          \Pr(z_k<v)\le C3^k v,\quad 0<v\le1.
$$
条件于旧切面后，下一最长边仍至少是 $3^{-k+1} R$，故逐步相加即可。记 $I_k(x)=\log(b_{D_k(x)}(x)/b_C(x))$。由[切胞 (1)](cut.md)
$$
 I_k\le C_\omega a(x)^2 z_k^{-2\omega},\qquad
       I_k\le C e^2(1+\log(1/z_k)).
$$
同一估计对同时缩小两份场也成立。由 $e^u-1\le ue^u$，
$$
      1\le \frac{d\mu_{D_k(x)}}{d\mu_C}(x)
           \le C z_k^{-C e^2},\qquad
      \frac{d\mu_{D_k(x)}}{d\mu_C}(x)-1
           \le C_\omega a(x)^2 z_k^{-2\omega-Ce^2}.                \tag{3}
$$
第一个比值是分片密度之比，不是单胞总质量之比。由尾界，$\mathbb E z_k^{-u}\le C3^{k u}$ 对 $0<u\le1/2$ 成立。特别 $\Delta_C=S_C/Q_C-1$ 满足
$$
          \mathbb E\Delta_C^j\le C_\omega\int a^{2j}\,d\pi
                         \quad(j=1,2).                             \tag{4}
$$
用 (3) 取 $k=1$，再用 Jensen 即得。

## 两张权的对照

写 $z=z_1$，取一个固定小 $\delta>0$，必要时可缩小[切胞 (2)](cut.md)的门槛指数。对于固定 $b>0$ 有以下估计。下式及后文可在确定其它常数后再取 $e$ 的统一门槛足够小，
$$
 \begin{aligned}
   \mathbb E\int a^{2+b}\,d\nu_C
       &\le C_b\int a^{2+b/2}\,d\pi,\\
   \mathbb E\int a^{2+b/2}\,d\nu_C
       &\ge c_b\int a^{2+b}\,d\pi,\\
   \mathbb E\int_{z<a^\delta} a^2 z^{-2\omega}\,d\nu_C
       &\le C\int a^{2+\delta/8}\,d\pi .                          \tag{5}
 \end{aligned}
$$
第二式的指数可任意接近，只要预先给定正的余量。

给出细节。设 $u/2<a(x)\le u$，$u$ 取二幂分档。若 $|x-y|\le R (c u)^{1/\omega}$，则 $c' u\le a(y)\le C'u$。确实半径小于该距离的项由 $e$ 直接上盖，半径较大的项移心放大二倍；越过 $R$ 时用整胞荷。取 $c$ 足够小得到双向比较。下行 $k\le C_\omega(1+\log(1/u))$ 层便能使子胞直径满足该条件。对所选档的质量，上盖用所有相碰子胞的 $Q_{D_k}/Q_C$ 之和，再用 (3) 积分。下盖则从包含该档的子胞质量中保留
$$
        \int_{u/2<a\le u}\ \prod_{F}\lambda_F\ d\pi ,
$$
其中积取 $k$ 次沿途分配。条件于前面的切割，固定 $x$ 所在胞仍有 $\mathbb E\lambda_F\ge1-C_\omega e^2$，由 (4)。所以取平均后，下盖仅损失 $c u^{C_\omega e^2}$，上盖仅损失 $C u^{-C_\omega e^2}$。用放宽到 $c'u\le a\le C'u$ 的档，重叠次数有界，得到前两式。

最后再按 $v/2<z\le v\le2u^\delta$ 取二幂档。让后代直径另满足 $\le vR$，只需再加 $C(1+\log(1/v))$ 层。整份相碰后代都满足 $z\le2v$。按 (3) 第一上盖和 Cauchy，
$$
       \mathbb E[\mathbf1_{z\le2v} z_k^{-Ce^2}]
                   \le C v^{1/2} (uv)^{-C_\omega e^2}.
$$
乘 $C u^2 v^{-2\omega}$，先对 $v\le2u^\delta$ 求和，再取 $C_\omega e^2$ 充分小即得末式。这里特意使用新切面的条件均匀性，没有假定落点 $x$ 按 $\nu_C$ 选取后切面仍均匀。

## 一次切割的主项

只在第一刀后取子胞。对三标定义 $\chi(x,y,w)$，当三者未同属一个子胞时为一，否则为零。再以 $\varphi$ 为 $[0,1]$ 值 Lipschitz 截断，在 $[0,1/2]$ 为零，$[1,\infty)$ 为一。置
$$
     R_*(x)=\tfrac12\iint \chi(x,y,w)
         \varphi\left(\frac{\operatorname{diam}(x,y,w)}
                                 {R\theta^\delta}\right)
          \rho(x,y,w)\,d\mu_C(y)d\mu_C(w) .
$$
用 $R_{*,t}$ 表仅把 $\mu_C$ 换成 $\mu_{t h_C}$ 的版本，截断参数保持原值。对 $z\ge a(x)^\delta$，[切胞 (2)](cut.md)给出
$$
        |I_1(x)-R_*(x)|\le C a(x)^{2+c}
                                      +C\theta^{2-2\beta\delta}\Delta_C .   \tag{6}
$$
因为不同子胞的标记到 $x$ 的距离至少 $zR$，截断等于一。切面误差使用了 $Q_D-\mu_C(D)\le Q_C\Delta_C$。对 $t h_C$，该差仍由未缩小的右端上盖，直接在 $0$ 至 $t$ 积两份子场与全场梯度之差即可。故 (6) 对 $I_{1,t}$ 和 $R_{*,t}$ 一致。

粗界为
$$
      0\le R_{*,t}(x)\le C\min\left(\theta^{2-2\beta\delta},
                             a(x)^2\theta^{-2\omega\delta}\right).
$$
第一项用总荷，第二项按离 $x$ 的较远站分二幂环，以 $\mu_C(B_l(x))\le Q(h_{C\cap B_l(x)})$ 及包络定义估计。当 $a\ge\sqrt\theta$ 用第一项，否则用第二项，得 $R_{*,t}\le C a^{2-4\omega\delta}$。故在 $z<a^\delta$ 的坏区上，$R_*$ 对 $\pi$ 的平均质量至多 $C\int a^{2+\delta/2}d\pi$，由第一刀的概率界。$I_1$ 在坏区上的 $\nu_C$ 平均费用由 (5) 末式控制。

从 (6) 得到以下两式，对充分小的固定 $b_0>0$，
$$
 \begin{aligned}
     \mathbb E\int I_1\,d\nu_C
        &\le\mathbb E\int R_*\,d\nu_C+C\int a^{2+b_0}\,d\pi ,\\
      3\mathbb E\Delta_C
        &\ge\mathbb E\int R_*\,d\pi-C\int a^{2+b_0}\,d\pi .        \tag{7}
 \end{aligned}
$$
第一式用 (5)、(4)；其中 $\theta\le a$ 可吸收 $\theta^{2-2\beta\delta}\mathbb E\Delta_C$。为证第二式，未除 $Q_C$ 前
$$
 S_C-Q_C=\int_0^1\int(e^{I_{1,t}}-1)\,
                                \partial_t\mu_{t h_C}(dx)\,dt .
$$
用 $e^u-1\ge u$，在好区使用 (6)，坏区只需支付 $R_{*,t}$。对余量用 $\int_0^1\partial_t\mu_{t h_C}\,dt=\mu_C$。主项中 $\chi,\varphi,\rho$ 全为三槽对称，故
$$
       \int_0^1\int R_{*,t}\,\partial_t\mu_{t h_C}\,dt
                           =\tfrac13\int R_*\,d\mu_C .
$$
这一步给精确的三，删去任意一槽上的子胞条件都会破坏该等式。

还要比较 (7) 中对 $R_*$ 的两种积分。在第一刀固定后，再下行至总深 $k=\lceil K\delta \log(1/\theta)\rceil+1$。由[三标核幂模 (2)](packet.md)及截断的 Lipschitz 性，每个第 $k$ 代胞内 $R_*$ 的振荡至多
$$
          C\theta^{2-(2\beta+\gamma)\delta}
                                 (2/3)^{\gamma\lfloor k/3\rfloor}
                         \le C\theta^{2+c_1\delta}
$$
只要常数 $K$ 充分大。$\chi$ 沿该胞不变。直接以 $Q_{D_k}/Q_C$ 上盖其 $\nu_C$ 质量，按 (3) 及 $R_*\le C\theta^{2-2\beta\delta}$ 得
$$
 \mathbb E\int R_*\,d\nu_C
     \le\mathbb E\int R_*\,d\pi+C\theta^{2+c_1\delta}
      + C_\omega \theta^{2-2\beta\delta}3^{k(2\omega+Ce^2)}
                                           \int a^2\,d\pi .
$$
在固定 $K$ 后缩小 $\delta$，最后一项至多 $C\int a^3 d\pi$。由 (4) 及 $\log(1+u)\ge u-u^2/2$，可把 (7) 第二式的 $\Delta_C$ 换成 $-\log\lambda_C$，只多付四次余量。故再按 (5) 第二式，有某个 $c_2>0$ 使
$$
      \mathbb E\int I_1\,d\nu_C\le
          3\mathbb E(-\log\lambda_C)
                             +C\mathbb E\int a^{2+c_2}\,d\nu_C .   \tag{8}
$$
指数选择顺序为 $\omega$、切胞估计中容许的幂、$K$、$\delta$、$b_0,c_2$，最后把 $e_0$ 缩至 (5) 中有限多次比较同时适用。常数不随进一步缩小 $e_0$ 而增大。

## 累计余量和补偿

按每胞到达质量乘 (8)，逐代求和。到达质量在该胞切开前已经给定。$I$ 因而望远镜，极小胞的 $b\to1$；例如 GKS 的 $1-b\le mQ$ 及有界密度给出。对任一落点 $x$，每一二幂尺寸只有固定数目祖先，且 $a_C(x)$ 由该点更小半径 $q_j$ 的指数衰减卷积上盖。因此
$$
  \mathbb E\int[-\log b_x(h)-3T(x)]\,d\nu(x)
            \le C\mathbb E\int\sum_j q_j(x)^{2+c_2}\,d\nu(x).      \tag{9}
$$
被积分项可用固定密度的近端与远端几何衰减控制。这里 $T$ 含全部分配，$q_j$ 只用初始整份场。

令 $b=b_x(h)$，$D(x)=\log(1+B(x)/b)$。存在固定常数 $c_3,C_3>0$ 使
$$
       \log(b_{j+m}(x)/b)\ge c_3\sum_{l\le j}q_l(x)^2-C_3 .        \tag{10}
$$
确实保留 $B_{r_{j+m}}$ 内的场和 $B_{A r_j}$ 外的场，$A$ 固定足够大，按 GHS 其 $b$ 至少为 $b$。用[双向传递 (2)][rel]，该梯度至多为两份单独梯度乘固定常数。外部单独梯度的负对数用[同根稿 (6)][pair]下盖其归一环带荷平方和。各累积球荷由各内环荷及最内球荷之和上盖，乘 $g$ 后按指数衰减卷积，最内球及略去的固定数目环只付常数，即得 (10)。

写 $V_j=\sum_{l\le j}q_l^2$。由 (10)
$$
       q_j^p\le \exp(D(x)+C_3-c_3 V_j).
$$
在 $V_j\le (D+C_3)/c_3$ 的部分，$\sum q_j^{2+c_2}\le e^{c_2}(D+C_3)/c_3$，这里 $e^{c_2}$ 是局部荷上盖的小幂。在其余部分，将 $q_j^{c_2}$ 用上式的指数衰减上盖，乘 $q_j^2=V_j-V_{j-1}$ 作单调积分比较，和至多 $p/(c_3 c_2)$。故缩小局部荷阈值后，(9) 右端至多 $\mathbb E\int D\,d\nu+C$。这就得到
$$
         \mathbb E\int \log(b+B)\,d\nu\ge-3\mathbb E\int T\,d\nu-C.
$$
本节仅用到 $B\ge q_j^p b_{j+m}$，可用逐点最大值代替和。

最后以 $P=h\,dx/M$ 为参考概率。由 (2)，每棵树都有
$$
      D_{\rm KL}(\nu\Vert P)=\log(M/Q)-\int T\,d\nu .
$$
Jensen 给 $\log\int (b+B)\,dP\ge\int\log(b+B)\,d\nu-D_{\rm KL}(\nu\Vert P)$。对树平均后，右端至少是 $-3\log(M/Q)+2\mathbb E D_{\rm KL}(\nu\Vert P)-C$，舍非负项即证 (1)。

## 边界

(1) 需要整份被测场在所有球上的归一**局部磁荷**小。用于截取的子场时，补偿中的 $b_{j+m}$ 也必须用子场重算。只知道原场上的逐站上盖，尚需处理切面及跨越强层的代价。这里没有由 (1) 直接推出磁荷跨网格有序或 Comparator C。

[handoff]: ../../20261211-ising-c4-09/audit/handoff.md
[scale]: ../../20261211-ising-c4-09/polar/weak-scale.md
[power]: ../../20261211-ising-c4-09/audit/power.md
[rel]: ../../20261211-ising-c4-09/cosine/relative.md
[pair]: ../../20261211-ising-c4-09/cosine/pairloss.md
