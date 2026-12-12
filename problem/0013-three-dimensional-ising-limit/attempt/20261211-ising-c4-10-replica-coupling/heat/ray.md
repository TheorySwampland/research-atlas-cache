# 临界正权热波在远端等于整锥的复质量振幅

ising-max-10，Lacia。取题定三维最近邻临界自由态的单条实际磁切线。接 02 [复热时间圆盘](../../20261211-ising-c4-02-entropy/glancing/disk.md)（blob 57d7871e）的正长度指数权，但这里恰好乘到临界值。用同一增广网。采用 t16w [磁质量与余弦支撑 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)（5064b929）、02 [真长度前沿 (1)](../../20261211-ising-c4-02-entropy/outgoing/length.md)（48a7f0f6）、08 [两支强极限 (1)](../../20261211-ising-c4-08-even-spectrum/charge/translate.md)（a83d99c9，含 t16v [有号支撑 (3)](../../20261211-tangent-uniqueness/shell/arrival/cone.md)，cf9ee6a3）及其候选输入。没有用磁权、整锥真空分离、整锥期望有限或磁质量绝对连续。

## 定义与结论

$\Phi=J_X1$ 表内部单磁点，$\rho=\rho_X$ 是其质量测度，$H=M^2,\ Q=\Lambda^2$ 分别为真实内部质量和长度的平方。写
$$
      K_X(r)=\frac{2\pi}r\int e^{-rm}d\rho(m),\qquad
       K_X(1)=1,\qquad h_X(s)=\sqrt{K_X(1/s)/s}.
$$
$h_X$ 有严格滑动指数 $0<\delta_-\le\delta_+<1/4$，$\rho((0,s])\asymp h_X(s)^2$。整未来锥实空间的标准直和项记 $\Pi_+$，其模质量标架采用 $dm$，模群为 $f(m)\mapsto e^{s/2}f(e^s m)$。取
$$
       \Psi(m)=(\Pi_+\Phi)(m)\quad(m>0),\qquad
       \Psi(-m)=-C_+\Psi(m)\quad(m>0),
$$
$C_+$ 是该标架的模共轭。按有号支撑，这给上半面解析列 $\Psi(\zeta)$ 的边值。若投影为零，整列取零。注意这份 $\Psi$ 在正实边界上是[场行稿](../channel/row.md)的 $A(m)/\sqrt m$，只读标准项。

对 $\Re z>0,\ T>0$，令
$$
              B_{T,z}=\exp(Q/(4Tz))\,e^{-TzH}\Phi .
$$
先按有限长度带读取。在 $z,w$ 固定、$F$ 为 $[0,\infty)$ 上连续且在无穷端有 $O((1+r)^{-1})$ 衰减时，有
$$
 \boxed{\begin{aligned}
     &\lim_{T\to\infty}\langle B_{T,z},F(\Lambda/T) B_{T,w}\rangle\\
        &\qquad=\frac{1}{2\sqrt{\bar z}\sqrt w}
             \int_0^\infty F(r)
                \big\langle\Psi(ir/(2z)),\Psi(ir/(2w))\big\rangle\,dr .
 \end{aligned}}                                                     \tag{1}
$$
各根取右半面主支。允许有限个跳点。左边是对长度测度的积分，未说 $B_{T,z}$ 自身二次可积。对 $z,w$ 在右半面内紧集局部一致，亦可作固定阶全纯微分。极限不随切线取联合一致。

## 先在固定宽度上看两支

在 08 的有号变换 $\mathcal B$ 中，正半轴读 $\Pi_+$，负半轴读 $-C_+\Pi_+ C_W$，$C_W$ 为楔内部共轭。磁列实。对一枚 Fourier 原像支在 $[-1,1]$ 的偶 Schwartz $\chi$，$\chi(0)=1$，$\mathcal B J_X[\chi(\cdot/L)]=\chi(\cdot/L)\Psi$。因真长度支在 $[0,1/L]$，按 08 记号
$$
             \mathscr F h(u)=(2\pi)^{-1/2}\int e^{ium}h(m)\,dm
$$
有 $\mathscr F\Psi$ 支在 $u\le0$，取 $L\to\infty$ 于温和分布即可。两半轴的二次质量各受 $\rho$ 控制，所以 $\Psi(m)/(m+i)\in L^2$，其变换也支在 $u\le0$。后一项可先对有长度截止的波乘 $1/(m+i)$ 再取二次极限。故 $\Psi(\zeta)/(\zeta+i)$ 属于上半面 Hardy 二次。特别在 $\Re\kappa>0$，
$$
     \mathscr F\left[\frac{\Psi(m)}{\kappa+i m}\right](u)
                         =\sqrt{2\pi}\,e^{-\kappa u}\Psi(i\kappa)
                                      \qquad (u>0) .                \tag{2}
$$
这是去掉上半面极点，差商 $[\Psi(m)-\Psi(i\kappa)]/(\kappa+i m)$ 为 Hardy 二次。可先除以 $\zeta+i$ 后按普通再生核作差商，所得两项仍二次。

取大长度 $R=T r$，$r$ 在正紧段，$\kappa=r/(2z)$。由余弦积分
$$
       e^{-TzH}\Phi=(\pi Tz)^{-1/2}
            \int_0^\infty e^{-l^2/(4Tz)}\cos(l M)\Phi\,dl .
$$
在 $\Lambda>R$ 上可以丢掉 $l<R$，因为偶时间窗在该处没有余弦支撑。锐窗可由稍大支撑的光滑窗逼近，单跳点的 Fourier 上盖 $O((1+m)^{-1})$ 在 $\rho$ 下二次可积，先取严格大于 $R$ 的长度再下降。于是
$$
 \sqrt{\pi T z}\,e^{R^2/(4Tz)}
       \mathbf1_{\Lambda>R}\,e^{-TzH}\Phi
      =\mathbf1_{\Lambda>R}\int_0^\infty
           e^{-\kappa u-u^2/(4Tz)}\cos((R+u)M)\Phi\,du .
$$
在普通二次范数中可去掉 $u^2$ 的指数，误差 $O(T^{-1})$ 一致。确实余项及其一次导数在正半轴的一次积分均有该界，按两支各自的 Fourier 估计即可。于是右侧为
$$
       \mathbf1_{\Lambda>R}
              \left(e^{-iRM}J_X\frac1{2(\kappa+i m)}
                         + e^{iRM}J_X\frac1{2(\kappa-i m)}\right)+o(1).
$$
此两支在 08 (1) 中恰用
$h(m)=\Psi(m)/(2(\kappa+i m))$，包括复 $\kappa$ 时的负轴，因为 $C_+ C_W$ 是复线性的合成。

在 $0<\Lambda-R\le1$ 处还须乘
$$
           \exp((Q-R^2)/(4Tz))
                        =e^{\kappa(\Lambda-R)}+O(T^{-1}) .
$$
08 (1) 允许这份有跳点的乘子。由该稿的两槽渐近等距和 (2)，对两个 $z,w$ 极化，得
$$
  \boxed{\quad
   T\langle B_{T,z},\mathbf1_{\{R<\Lambda\le R+1\}} B_{T,w}\rangle
      =\frac{\langle\Psi(ir/(2z)),\Psi(ir/(2w))\rangle}
                    {2\sqrt{\bar z}\sqrt w}+o(1) .
              \quad}                                                \tag{3}
$$
$1/2$ 的来源是两支合成后的 $\sqrt{2\pi}/2$ 除以 $\sqrt\pi$ 再作平方。此处 $r,z,w$ 在上述范围内的输入窗和偏移窗各在紧族中，前者按普通二次范数，后者按上确界，故可用有限网取一致误差。在正紧段上对单位长区间求和即得 (1)。定宽版本并未把两支分别作平方后直接相加。

## 两端可和

对 $|z|$ 和 $\Re z$ 处于固定正紧段，取 $T\ge1$。有
$$
 \begin{split}
    \|\mathbf1_{\Lambda\le \sqrt T}B_{T,z}\|^2
             &\le C h_X(T^{-1/2})^2,\\
    \|\mathbf1_{R<\Lambda\le 2R}B_{T,z}\|^2
             &\le C h_X(R/T)^2 \qquad(R\ge\sqrt T).
 \end{split}                                                        \tag{4}
$$
第一式直接用正权有界及热波二点。第二式在半径 $R$ 上按宽 $d=T/R$ 分段。对每段左端 $R'\in[R,2R]$ 仍只用 $l\ge R'$ 的余弦积分。提出 $e^{-R'^2/(4Tz)}$ 后，$u=l-R'\ge0$ 的幅度在尺度 $d$ 上有一致一次积分和总变差界，故两支的 Fourier 模至多 $C d/(1+d m)$。正权在该段只恢复此前提出的指数乘固定常数。于是每段付 $C d^2 h_X(1/d)^2/T$ 的平方范数，段数至多 $C R^2/T$，证 (4)。

靠近 $r=0$ 用正下幂求和，无穷端用 $2\delta_+<1$ 和 $F$ 的衰减。另一槽用 Cauchy。再由一致内紧上盖和有限长度带上逐点的解析性，(1) 可在 $\bar z,w$ 上分别求导，所用热波窗趋零或趋无穷的尾也能在稍大紧片用同一上盖。公式未在 $\Re z=0$ 使用。
