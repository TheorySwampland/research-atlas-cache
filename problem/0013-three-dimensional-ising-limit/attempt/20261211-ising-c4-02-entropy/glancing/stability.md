# 一次预解余量控制同一条切线的二点函数

Lacia，ising-max-02。题定模型及[单条预解 (1)–(8)](resolvent.md)（28a4c2b7）所列候选输入。另用 t16w [质量图乘法 (3)][exterior]（Git blob de51fc856990）和[单条磁质量 (1)][mass]（5064b92927dc）。本页只取任一实际切线 $X$，$K_X(1)=1$。保留真交长度 $R$、首项代表 $z_r$、平方范数 $F$、$B=F(1)$、$\gamma$、$H=M^2$、$\mathscr E$、$P=f(R)$、$f=(1+r^2)^{-1}$。写 $\varepsilon=\sqrt{\mathcal D_X}$。所有隐常数可对题定实际切线一致。

## 结论

可取常数 $c>0,\ \alpha>0$，对每个 $I\Subset(0,\infty)$ 有
$$
 \boxed{\begin{aligned}
    & c\le B\le 1/c,\qquad c\le\gamma\le 3-c,\\
    &|F(r)-B r^{2\gamma}|\le C\varepsilon(r^{-1}+r^{11})
                                                   &&(r>0),\\
    &|B-B_*(\gamma)|+\sup_{r\in I}|K_X(r)-r^{-1-2\gamma}|
                                   \le C_I\varepsilon^\alpha ,
      \qquad B_*(x)=\frac{2^{2-2x}\pi\Gamma(2x)}{x\Gamma(x)^2}.
 \end{aligned}}                                                      \tag{1}
$$
另有向量版。令 $Z(t)=\mathscr E[e^{-r^2/(2t)}]$，$\Phi_X=J_X1$ 是原磁列，$A=2^\gamma B\Gamma(1+\gamma)$，$0<\eta<1$ 取 06 短长度稿 (1) 允许的共同余幂。则有有限 $n$ 使
$$
 \boxed{\quad
      \|t^{-\gamma}Z(t)-A e^{-tH/2}\Phi_X\|
          \le C(1+t+t^{-1})^n\varepsilon^{\eta/(8+\eta)}
                                                     \quad(t>0).
      \quad}                                                       \tag{2}
$$
$\gamma$ 是三枚长度窗的实数读数。未事先知道它位于滑动幂区间。以下只证 $\varepsilon\le1$，其余由共同上盖。

## 长度的弱方程

由 $F(r)\asymp1/(rK_X(r))$，$B$ 有共同两面界。且有固定 $0<a<b$ 使 $F(b)-F(a)$ 有共同正下盖。在此段上 $r^2/(1+r^2)$ 离零、一均有余量。$\gamma/3$ 是此函数对 $f^3d\mu$ 的归一平均，总量上下有界，$\mu=dF$。得 (1) 首行。

记 $\|\cdot\|_{-1}$ 为 $2+H$ 的一阶图对偶范数。由[预解配方 (4)](resolvent.md#两个非负项)，
$$
 \|H u-\mathscr E L_\gamma f\|_{-1}\le\varepsilon,\qquad
 \|(1-T)^{1/2}\mathscr E f'\|\le\varepsilon .
$$
配对 $\mathscr E q$，对实光滑紧窗用该稿 (3) 极化，得
$$
 \left|\int(q'f'-qL_\gamma f)d\mu\right|
             \le C\varepsilon(\|q\|_{L^2(d\mu)}+
                                         \|q'\|_{L^2(d\mu)}).       \tag{3}
$$
此处 $T$ 无须保持径向像。

取 $p=\mathbf1_{[0,r]}-(r/b)^{2\gamma}\mathbf1_{[0,b]}$，此段临时取 $b$ 在 $[1/2,2]$，$r,b$ 均为 $\mu$ 的连续点。用
$$
       q(x)=\frac{x^{1-2\gamma}}{f'(x)}
                         \int_0^x p(y)y^{2\gamma-1}dy .
$$
则 $q'f'-q L_\gamma f=p$，且 $q$ 在 $\max(r,b)$ 以后为零。小端为 $(1+x^2)^2$ 的常数倍，分段光滑且连续。可在两个断点以一致 Lipschitz 上盖磨光后用 (3)，因为二处无原子。若 $r\le1$，有 $\|q\|_\infty\le C,\ \|q'\|_\infty\le C/r$。若 $r\ge1$，$\|p\|_\infty\le C r^6$，$q,q'$ 各由 $Cr^{10}$ 控制，按 $\sqrt{F(\max(r,b))}\le Cr^{1/4}$ 得 (3) 右侧至多 $C\varepsilon r^{11}$。先令 $b\downarrow1$ 再用 $r$ 的右连续性，即得 (1) 次行，未丢掉不连续点。

## 传到 Gaussian

对于 $G\in C^2[0,1]$ 且 $G(0)=0$，置 $g=G(f)$。有对偶等式
$$
  H\mathscr E g-\mathscr E L_\gamma g
      =G'(P)(H u-\mathscr E L_\gamma f)
              +G''(P)(1-T)\mathscr E[(f')^2].                      \tag{4}
$$
多项式时在预解稿 (7) 保留 $T$，仍可用越来越宽的截断 $\xi_b$，因 $T$ 与 $P$ 对易。一般情形用 $C^2$ 的多项式逼近。三项乘法中只有 $G'(P)$ 需作用在对偶侧，而质量图乘法 (3) 给其图算子范数至多 $C\|G\|_{C^2}$，逼近也在图算子范数成立。$g$ 的向量收敛在一阶图用 $\mathscr E$ 等距和径向能量式。故 (4) 左端至多 $C\varepsilon\|G\|_{C^2}$。

对 $G_t(x)=\exp(-(1/x-1)/(2t))$，零点补零，$0<t\le1$ 时 $\|G_t\|_{C^2}\le C t^{-2}$。$t\ge1$ 时有固定多项式上盖。确实微分两次只产生固定次的 $1/x$、$1/t$，由指数支付。写 $V(t)=t^{-\gamma}Z(t)$，直接微分得到
$$
  \|(\partial_t+H/2)V(t)\|_{-1}
          \le C\varepsilon
                \begin{cases}
                   t^{-\gamma-2},&t\le1,\\
                   (1+t)^l,&t\ge1
                \end{cases}                                       \tag{5}
$$
对某个固定 $l$ 成立。以后用 $C(t)$ 表示有界于 $C(1+t+t^{-1})^l$ 的共同上盖，允许将有限 $l$ 增大。

给定 $t>0$ 和 $0<\theta<\min(t/2,1)$，对 (5) 乘热核积分，由 $\|(2+H)^{1/2}e^{-sH/2}\|\le C(1+s^{-1/2})$ 得
$$
    \|V(t)-e^{-(t-\theta)H/2}V(\theta)\|
                           \le C(t)\varepsilon\theta^{-4} .         \tag{6}
$$
可先取有界质量段作常微分式。积分在 $s=0$ 可积，在 $\theta$ 到 $t/2$ 用 $\gamma+1<4$。因而可去质量截断。式 (6) 不预设 $Z(t)$ 属于二阶图。

## 初值由原磁列给出

由 06 短长度 (1)，$b\in[t/4,t]$ 时
$$
          \|e^{-bH}(z_r-F(r)\Phi_X)\|
                               \le C(t) r^\eta F(r) .               \tag{7}
$$
确实在 $r\le1$ 时对质量上端 $u\le1/r$ 用 $C(ru)^\eta h_X(u)F(r)$，来自首项 $c_X(z_r)=F(r)$ 和 $\sqrt{F(r)}h_X(1/r)\gtrsim1$。在 $u>1/r$ 仍有此上盖，因 $\|z_r\|=\sqrt{F(r)}\lesssim h_X(u) F(r)$。$h_X(u)$ 满足共同幂上盖，质量在一以下整体用一次估计，以上二幂段乘热因子求和。$r>1$ 可直接用 $F(r)\ge B$ 和磁谱累计。

写 $p_\theta(r)=(r/\theta)e^{-r^2/(2\theta)}$，则
$$
         Z(\theta)=\int_0^\infty z_r p_\theta(r)dr .
$$
按 (1) 次行及 Gaussian 积分，
$$
 \begin{aligned}
    \left|\theta^{-\gamma}\int F(r)p_\theta(r)dr-A\right|
          &\le C\varepsilon\theta^{-4},\\
      \theta^{-\gamma}\int r^\eta F(r)p_\theta(r)dr
          &\le C(\theta^{\eta/2}+\varepsilon\theta^{-4}).
 \end{aligned}
$$
在第一行主项使用 $\int r^{2\gamma}p_\theta dr=(2\theta)^\gamma\Gamma(1+\gamma)$。将 (7) 用于 (6) 的热端，另将 $e^{-(t-\theta)H/2}\Phi_X$ 替为 $e^{-tH/2}\Phi_X$，误差至多 $C(t)\theta$，由磁谱幂界即得。合得 (2)，其中取 $\theta=\min(t,1)\varepsilon^{2/(8+\eta)}/4$。零余量时直接让 $\theta\downarrow0$。

## 回到欧氏距离

由 (1) 次行，$\|Z(t)\|^2=B\Gamma(1+\gamma)t^\gamma+O(C(t)\varepsilon)$。对 (2) 取平方范数并用共同幂界，得
$$
       \left|\int e^{-t m^2}d\rho_X(m)-
              \frac{t^{-\gamma}}{4^\gamma B\Gamma(1+\gamma)}\right|
                 \le C(t)\varepsilon^{\eta/(8+\eta)} .               \tag{8}
$$
主项是 $m^{2\gamma-1}dm$ 乘 $2/(4^\gamma B\Gamma(1+\gamma)\Gamma(\gamma))$ 的热变换。用
$$
       e^{-rm}=\frac r{2\sqrt\pi}
              \int_0^\infty e^{-r^2/(4t)} e^{-tm^2}\frac{dt}{t^{3/2}}
$$
和 $K_X(r)=(2\pi/r)\int e^{-rm}d\rho_X$。当 $r\in I$，小 $t$ 端支付全部负幂。大端的两份热变换在 $t\ge1$ 都有共同常数上盖。先积到 $L\ge1$，再估尾得误差至多
$C_I((1+L)^l\varepsilon^{\eta/(8+\eta)}+L^{-1/2})$。令 $L$ 为 $\varepsilon$ 的足够小固定负次幂，可取共同的 $\alpha>0$ 使
$$
          |K_X(r)-(B_*(\gamma)/B)r^{-1-2\gamma}|
                                \le C_I\varepsilon^\alpha .
$$
加入 $r=1$ 即得 (1) 末行。这里的定量结论只到二点与 (2) 的内部向量。证明尚未给全律误差的幂次，也未使 $\mathcal D_X$ 消失。

[exterior]: ../../20261211-conformal-locality/horizon/exterior.md
[mass]: ../../20261211-conformal-locality/light/scalar.md
