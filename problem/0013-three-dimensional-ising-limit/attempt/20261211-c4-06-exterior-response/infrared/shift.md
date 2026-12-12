# 正的交叉测度仍可在零点集中

Lacia，ising-max-06（t183）原生子端，2026-12-12。针对题定三维临界最近邻、单位耦合、零场、无限体积自由态的红外路线，以下为独立的抽象反测。用 t16w [红外 (1)–(4)][res] 的记号。只取谱、位置、尺度和若干解析约束，不构造格点模型或局域场。本文未得 Comparator C。

## 缺口

任取 $0<\delta<1/4$。可同时实现以下各项。

* 单磁质量谱 $d\rho(m)=m^{2\delta-1}dm$，$J$ 等距且交织全质量 $M$ 与 $m$。$K$ 的幂为 $1+2\delta$，省略共同正常数。参考长度 $R$ 到真长度 $\Lambda$ 有 [02 单向支撑 (5)][ref]，两长度均无零原子。真长度对参考长度的向量乘子在上半面无零点，实边等距。伸缩按质量与长度互逆的单位严格交织。
* $\mu(dx)$ 是交换概率乘子，几乎处处有光滑偶密度，$\mu(x^2)=\Lambda^2$。记 $A_q=\mu(\cos(qx))$。$A_q$ 在**全空间**强趋零，$q\to\infty$。每个正实磁预解波有非零三次位置尾。
* $V_{z,j}=J[(1+m^2/z^2)^{-j}]$，$V_z=V_{z,1}$，$\Phi=J1$ 按带投影读。所有固定频率及固定正虚度比的首项全一。具体存在 $s>\delta$，对全部 $q\in\mathbb R$、$0<u\le1$，
  $$
   \boxed{\quad
      \|\mathbf1_{M\le u}(A_q V_{z,j}-\Phi)\|
          \le C_{j,K}(1+q^2)u^{s},\qquad z\in K\Subset\{\Re z>0\}.
   \quad}                                                        \tag{1}
  $$
  由于伸缩，包含 [07 全正比 (1)–(2)][sector] 每个实紧比段的全质量幂余版本。没有只读回 $J$ 的像。正弦为零。
* $L(t)=\langle V_t,\Phi\rangle=t^{2\delta}L(1)$。取
  $$
   \gamma_t(z,dx)=\langle V_t,\mu(dx)V_z\rangle/L(t).
  $$
  则 $z>0$ 时 $\gamma_t$ **非负**，且有
  $$
   \boxed{\begin{aligned}
     \sup_{0<t\le1,\ z\in K}\|\gamma_t(z)\|_{\rm TV}&<\infty,\\
     \gamma_t(1,dx)&\Rightarrow\delta_0,\\
     \lim_{t\downarrow0}\int x^2\gamma_t(1,dx)&>0 .
   \end{aligned}}                                                 \tag{2}
  $$
  还可给出 t16w [对称剪切 (2)–(4)][sym] 这一级的两参数测度及其固定质量带两次消去，见末节。**没有**得到双槽真实时空振幅。

因此即使把红外 (3) 的第一项强化到对所有 $t$ 及实轴正性，也不能代替第二项的靠零一致消失。这里每个 $t$ 的位置测度都没有原子。特别，不能仅凭固定横频的幂余就向零频作二阶求导，见 t16w [长度 Mellin (7)][mellin]。

## 等距与基

质量和长度分别用 $x_m=\log M$、$y=\log\Lambda$ 的 Lebesgue 坐标，Fourier 核 $e^{-i\tau y}$。质量重数空间为 $\mathbb C\oplus\ell^2(\mathbb N_0)$，磁方向是首坐标，$Jf$ 在此为 $e^{\delta x_m}f(e^{x_m})$。长度重数空间为 $\ell^2(\mathbb N_0)$，标准基 $e_j$，单边移位 $S e_j=e_{j+1}$。

取 $\nu$ 充分大，
$$
 \theta=1-\delta/\nu,\quad r=\theta^{3/4},\quad
 D=r/\theta=\theta^{-1/4}>1,\quad
 \sigma=\nu\sqrt{1-r^2}>2+\delta .
$$
注意 $rD<1$。定义
$$
 \psi(\tau)=\frac{r\nu}{\nu-i\tau},\qquad
 C(\tau)=\frac{\sigma-i\tau}{\nu-i\tau},\qquad
 m_*(\tau)=C(\tau)\sum_{k\ge0}\psi(\tau)^k e_k .
$$
$|C|^2=1-|\psi|^2$ 在实轴成立，所以 $m_*$ 是实边单位向量，上半面解析收缩且无零点。这里 $m_*$ 是角向量，$m$ 仍是磁质量。上半面的收缩也由
$|\sigma-i\tau|^2+r^2\nu^2\le|\nu-i\tau|^2$ 直接得到。取
$$
 \begin{aligned}
 B(\tau)&=2^{-i\tau}\Gamma((\delta-i\tau)/2)/\Gamma((\delta+i\tau)/2),\\
 U(\tau)(a,h)&=m_*(\tau)a
       +(S-\overline{\psi(\tau)})(1-\psi(\tau)S)^{-1}h
                      \qquad(\tau\in\mathbb R),\\
 \widehat v_\Lambda(\tau)
      &=U(\tau)\big(B(\tau)\widehat v_{M,0}(-\tau),
                                \widehat v_{M,\perp}(-\tau)\big).
 \end{aligned}                                                     \tag{3}
$$
这是酉换元。在圆盘 Hardy 空间，第二列是乘以内函数 $(w-\bar\psi)/(1-\psi w)$，像为在 $w=\bar\psi$ 消失的闭子空间，正交补由 $m_*$ 张成。$B$ 是 [02 参考长度 (3)][ref] 的坐标变换乘子，可在 Gaussian 上计算。因而单磁参考长度到真长度只乘 $m_*(\tau)$。每个 $1/(\nu-i\tau)$ 在 $y$ 坐标作 $\int_0^\infty e^{-\nu h}v(y+h)dh$，所以支在 $R\le l$ 必仍支在 $\Lambda\le l$。平移两个对数坐标的方向相反，给出所述伸缩。另有严格正幂短长度，例如 $\Lambda^{-b} V_1$ 平方可积于 $0<b<\nu(1-r)$，因 $r\nu/(\nu-b)<1$，参考预解式的同阶矩有限。

改用下列基读取位置。令
$$
  d_j=\sum_{k=0}^j D^k e_k,\qquad B_j=\|d_j\|,\qquad
  f_j=\frac{D^{j+1}}{B_j B_{j+1}}d_j-\frac{B_j}{B_{j+1}}e_{j+1}.
$$
$f_j$ 是单位向量且垂直 $d_{j+1}$，逐次正交。正交补上各初段只能正比 $d_j$，故正交补为零。关键在于 $\psi(-i\delta)=D$。每个标量 $m_j(\tau)=\langle f_j,m_*(\tau)\rangle$ 按有限和延拓后在 $-i\delta$ 为零，而整列在这点没有二次可积延拓。在 $\Im\tau\ge0$，
$$
                  |m_j(\tau)|\le C_0 D^{-j},                       \tag{4}
$$
由 $rD<1$ 即得。

## 位置概率

记 $p_l(dx)=2l^3 dx/(\pi(x^2+l^2)^2)$，均值零、方差 $l^2$，余弦变换 $(1+l|q|)e^{-l|q|}$。取 $E_j=D^j$，在长 $\lambda=e^y$、角 $f_j$ 这一格置
$$
   \mu_{j,y}=\frac{E_j^2}{1+E_j^2}p_{\lambda/E_j}
                    +\frac1{1+E_j^2}p_{\lambda E_j}.                 \tag{5}
$$
令 $\mu$ 在这组坐标按格乘。逐格方差均为 $\lambda^2$，长与位置按同一物理单位换元。支配收敛给 $A_q$ 强趋零。对 $q$ 实，有
$$
  0\le 1-A_q(j,y)\le C D^{-2j}(1+q^2 e^{2y}).
$$
由 (4) 对各固定 $a\ge0$ 有
$$
   \|e^{a y}(V_{z,k})_j\|_2\le C_{a,k,K}D^{-j}
                         \qquad(z\in K).                            \tag{6}
$$
这里用参考预解式的全部正阶长度图，在下一节给出积分式，或先用 (3) 的前向卷积作直接估计。$V_{z,k}$ 在实正 $z$ 的上盖还可用伸缩写成 $C_{a,k}D^{-j} z^{\delta-a}$。由于 $p_l(|x|>R)\le C l^3/R^3$，且乘 $R^3$ 后趋于 $4l^3/(3\pi)$，(5) 中两份 $l^3$ 的加权和至多 $C\lambda^3 D^j$。(6) 的平方可和，故 $\langle V_z,\mu(|x|>R)V_z\rangle$ 乘 $R^3$ 后有正有限极限。更换三次为 $3+\epsilon$ 的混合尺度矩仍可和于 $0<\epsilon<1$，所以这项渐近还有幂余。这里多取的是尺度 $l$ 的矩，不声称 $p_l$ 的三次矩存在。

## 输出的负质量图

对 $w=(1-A_q)V_{z,k}$，记 $w_j(y)$ 为其 $f_j$ 坐标。由上述上盖
$$
   \|e^{a y}w_j\|_2\le C_{k,K,a}(1+q^2)D^{-3j}
                                              \qquad(a\ge0).
$$
在 (3) 的逆变换中，长度 $f_j$ 这一格对应的质量系数为
$$
  T_j(\tau)=\left(\frac{\overline{m_j(\bar\tau)}}{B(\tau)},
          (1-\psi^\sharp(\tau) S^*)^{-1}(S^*-\psi(\tau)) f_j\right),
        \qquad \psi^\sharp(\tau)=\frac{r\nu}{\nu+i\tau} .
$$
这里的逆只按有限级数读，因 $f_j$ 的支撑止于 $j+1$。取 $\delta<s<1$ 充分接近 $\delta$，使 $D_s=r\nu/(\nu-s)<D^3$。在 $0\le\Im\tau\le s$，$T_j$ 全纯且
$$
          \|T_j(\tau)\|\le C_s(1+j)D_s^{j+1}.
$$
确实 $1/B$ 在本带唯一的极点 $i\delta$ 被逐格消去，远端由 Gamma 商估计一致有界。极点小圆内用最大模。于是
$$
    \widehat w_M(-\tau)=\sum_j T_j(\tau)\widehat w_j(\tau),
           \qquad \|M^{-s}w\|\le C_{k,K,s}(1+q^2).                \tag{7}
$$
首式先在实轴由酉式成立，每项向上移线的二次范数按上两式可和。为核对移线，可先以有限格、光滑紧支 $y$ 窗替换 $w$，沿矩形移线后用 Plancherel，再用普通和 $e^{sy}$ 范数逼近、质量乘法闭性及对 $j$ 的绝对求和。因反号，移到 $\Im\tau=s$ 正给质量对数波乘 $e^{-s x_m}$。由 $V_{z,k}-\Phi$ 在 $M\le u$ 的上盖 $C u^{2+\delta}$ 得 (1)。同理 $\mu(\min(1,x^2))V_z$ 在 (7) 的图内，因逐格乘子至多 $D^{-2j}(1+e^{2y})$。

## 正性与总变差

参考预解式的对数长度波为 $e^{\delta y}H_z(y)$，其中
$$
    H_z(y)=2^{-\delta}z^{1+\delta}
         \int_0^\infty l^{-\delta}
             \exp\!\left[-z\left(l+\frac{e^{2y}}{4l}\right)\right]dl .
$$
实轴上从 Gaussian 公式对热时 $l/z$ 积分即得，右半面按全纯性延拓。该式及固定阶 $z$ 导数在 $y\to-\infty$ 有界，$y\to\infty$ 快于任何 $e^{-a y}$，常数对内紧集一致。高阶预解式由求导得到。结合 (3) 的前向卷积，乘 $e^{a y}$ 后 $\psi$ 的卷积范数至多 $r$，$C$ 的至多二，由 $rD<1$ 得到 (6)。

令 $a=\Re z>0$，$p=\nu-\delta$，
$$
   H_z^c(y)=H_z(y)-(\nu-\sigma)\int_0^\infty e^{-p h}H_z(y+h)dh .
$$
这对应 (3) 的 $C$。$H_a$ 正、递减，$-H_a'(y+h)\le e^{2h}(-H_a'(y))$ 于 $h\ge0$，后一点只需看被积函数求导后的 $e^{2y}$。所以
$$
    - (H_a^c)'\ge
       \left(1-\frac{\nu-\sigma}{p-2}\right)(-H_a')>0,\qquad
    |(H_z^c)'|\le C_K (-(H_a^c)').
$$
后一式先用 $|H_z'|\le(|z|/a)^{2+\delta}(-H_a')$。特别 $H_a^c>0$，因它在正无穷处趋零。

在辅助概率空间取独立的速率 $p$ 指数变量，记前 $k$ 个之和为 $T_k$，$T_0=0$。在原基 $e_k$，$V_z$ 的第 $k$ 格等于 $D^k e^{\delta y}\mathbb E H_z^c(y+T_k)$，由连续 $k$ 次 $\psi$ 卷积可见。改用 $f_j$，精确为
$$
  (V_z)_j(y)=e^{\delta y}\frac{D^{j+1}}{B_j B_{j+1}}
        \sum_{k=0}^j D^{2k}\,
         \mathbb E\big[H_z^c(y+T_k)-H_z^c(y+T_{j+1})\big].           \tag{8}
$$
于是 $(V_a)_j\ge0$，$|(V_z)_j|\le C_K(V_a)_j$，用的是每项的差而非两端的三角不等式。按格积分得到
$$
   \|\gamma_t(z)\|_{\rm TV}\le C_K\frac{\langle V_t,V_a\rangle}{L(t)}
                           \le C_K .
$$
实正 $z$ 时各项均非负。由磁质量积分，固定 $z>0$ 的总质量趋一，因为 $V_t(m)d\rho(m)/L(t)$ 在磁质量坐标是缩放至尺度 $t$ 的概率，其上乘 $V_z(m)$ 趋一。取 $z=1$，(7) 的最末观察与 $\|M^s V_t\|=C_s t^{\delta+s}$ 给
$$
       \int\min(1,x^2)\,d\gamma_t(1)\le C t^{s-\delta}.
$$
这给 (2) 第二行。可换成正实 $z$ 紧段上的一致结论。

## 没有消失的二阶矩

对任何 $l\ge0$，按 $e_k$ 计算 $\langle V_t,\Lambda^l V_1\rangle/L(t)$。因 $t^{-2\delta}H_t^c(y)=H_1^c(y+\log t)$ 随 $t\downarrow0$ 单调增至 $H_1^c(-\infty)$，由单调收敛其极限是
$$
  \frac{H_1^c(-\infty)}{L(1)}
     \left(\int_{\mathbb R}e^{(2\delta+l)y}H_1^c(y)dy\right)
                     \sum_{k\ge0}\left(D^2\frac p{p+2\delta+l}\right)^k .
$$
几何比小于一，因 $D^2p^2=r^2\nu^2=\nu^2-\sigma^2$ 且 $\sigma>\delta$。把 $H_1^c$ 换回 $H_1$，两个前因子分别多出 $(\sigma-\delta)/(\nu-\delta)$、$(\sigma+\delta+l)/(\nu+\delta+l)$。因此极限等于参考长度的同一极限乘
$$
     \frac{(\sigma-\delta)(\sigma+\delta+l)}
          {\sigma^2-\delta^2+l(\nu-\delta)} .
$$
参考极限在 $l=0$ 为一，$l=2$ 为 $4\delta$，由 $H_1$ 的积分式先积 $y$ 即得。于是
$$
     \boxed{\quad
       \lim_{t\downarrow0}\int x^2\,d\gamma_t(1)
         =4\delta\,
             \frac{(\sigma-\delta)(\sigma+\delta+2)}
                  {\sigma^2-\delta^2+2(\nu-\delta)}
                         \in(0,4\delta).
            \quad}                                                 \tag{9}
$$
这也核对了交叉位置二阶矩缺少一致可积性。每个有限 $j$ 在 (8) 除以 $t^{2\delta}$ 后的软腿趋零，角上的总量向 $j\to\infty$ 移动。由 (5) 可见，同一格内的绝大部分位置概率坍缩到质心，稀少的远位置保留了方差。交叉**长度**的全部固定正阶矩却有界。

## 两参数有号剪切

此节只检验 [对称剪切 (2)–(4)][sym] 的算子压缩层。令 $U_z=V_{\sqrt z}/z$，$z>0$。先给一份 $p_l$ 定义
$$
   d\Gamma_l(P)=\frac2\pi\big(\sin(lP)-lP\cos(lP)\big)\frac{dP}{P}.
$$
有
$$
 \begin{aligned}
   p_l(|x|>y)&=\int e^{-yP}d\Gamma_l(P)\qquad(y>0),\\
   1-(1+lq)e^{-lq}&=q^2\int\frac{d\Gamma_l(P)}{P^2+q^2}\qquad(q>0),\\
   l^2&=2\int\frac{d\Gamma_l(P)}{P^2} .
 \end{aligned}                                                     \tag{10}
$$
首式可对 $y$ 微分后直接积分，另两式由余弦变换和 $q\downarrow0$ 得到。具体把 $1-\cos(qx)$ 写成 $\int_0^{|x|}q\sin(qy)dy$，交换绝对积分由 $|\sin(qy)|\le qy$ 和 $\int |d\Gamma_l|/P^2<\infty$ 保证。用 (5) 同样的两份 $l$ 和权作混合，再以 $(U_z)_j(y)(U_w)_j(y)$ 对 $dy$、$j$ 积分得到 $\Gamma_{z,w}$，$P$ 是辅助剪切质量，区别于原质量 $M$。代入 (10) 就得到实际输入中的三份压缩等式。

对任何 $R>0$，$\|\Gamma_l\|_{\rm TV([R,2R])}\le C\min(lR,(lR)^3)$。按 (6) 和 (5) 后的三次尺度矩，$\Gamma_{z,w}$ 在此段上的全变差至多 $C_K\min(R,R^3)$，$z,w$ 在任一正紧段。实对称、局部解析以及关于 $dP$ 绝对连续均由该计算得到，复参数时两个格系数作双线性相乘即可。固定 $z$ 与固定 $P$ 紧段上，$B\ge1$ 时
$$
          B^4\|\Gamma_{z,B^2}\|_{\rm TV}\le C B^{\delta-1} .
$$
这里全变差只取该紧段。确实用 $l^3$ 上盖，将全部 $\Lambda^3$ 放在 $U_{B^2}$ 一槽，(6) 给出 $C D^{-j}B^{\delta-5}$，另一槽的 $D^{-j}$ 使角求和可付 (5) 的 $D^j$。这保留 [磁零矩 (8)][cancel] 所述的固定带消去结论，不含其真实两质量振幅的来源。

## 使用范围与版本

本模型在固定角格上的条件概率绝对连续。没有保留实际网的质量双对易式、静止自旋与转动恒等式、约束位置形状的输入或带非零纵转移的物理反演。特别是 (5) 的混合份额依赖角变量，不能认为是固定径向乘法。没有由这些公式得出实际切线上存在全一分支，更不涉及不同格距间的全律反例。

用于比较的原文 Git blob 分别为 02 [参考长度][ref] `fc5bd99091ec`、[首项][coeff] `63058a65f898`、07 [全正比][sector] `aff6492d1d8f`、t16w [红外][res] `dcde83ab43f3`、[对照算子][column] `b8b5818a69de`、[无零点][mult] `9680acfe90bc`、[三次尾][tail] `441b50850c4e`、[长度 Mellin][mellin] `b9cfb580a1fb`、[对称剪切][sym] `a1ba39143291`、[磁零矩][cancel] `6e0140255ca6`。这里只对照所列局部公式的范围。

[ref]: ../../20261211-ising-c4-02-entropy/scalar.md
[coeff]: ../../20261211-ising-c4-02-entropy/front/coefficient.md
[sector]: ../../20261211-ising-c4-07-radial-comparison/pole/sector.md
[res]: ../../20261211-conformal-locality/light/residue.md
[column]: ../../20261211-conformal-locality/midpoint/column.md
[mult]: ../../20261211-conformal-locality/midpoint/multiplier.md
[tail]: ../../20261211-conformal-locality/escape/far/analytic.md
[mellin]: ../../20261211-conformal-locality/light/mellin.md
[sym]: ../../20261211-conformal-locality/midpoint/symmetric.md
[cancel]: ../../20261211-conformal-locality/midpoint/cancel.md
