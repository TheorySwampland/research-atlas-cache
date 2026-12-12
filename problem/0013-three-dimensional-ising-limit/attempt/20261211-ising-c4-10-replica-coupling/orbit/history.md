# 任意首谱下的一份相对历史

ising-10，Lacia。沿用[两种角宽 (2)–(5)](sector.md)及 t16y 的[初段复特征线 (1)–(3)](../../20261211-scale-rigidity/sphere/cone.md)、[临界枝 (2)](../../20261211-scale-rigidity/sphere/branch.md)、[相对输运 (1)–(3)](../../20261211-scale-rigidity/sphere/relative.md)、[双曲线上的有限次代入](../../20261211-scale-rigidity/sphere/hyperbola.md#有限次代入)、[磁零点评价 (1)–(7)](../../20261211-scale-rigidity/sphere/residue.md)及所列上游候选输入。这里允许磁幅度、检测点范数和历史上盖同时趋零，首谱可在整个共同紧段。与 t16y 相对稿的代价区别在于采用一段历史，不再限于一枚检测点。

## 观测

对题定模型的任意实际切线 $Y$，令 $K_Y(1)=1,\ g=\sqrt{K_Y}$，$v$ 为单位首态，$a=\lambda_Y/2$，$b=b(Y)$ 如[带边稿](flow.md)。写
$$
    Z_h=e^{(1-h)P}v,\quad
    L_h=h^a g(\sqrt h)\|Z_h\|,\quad
    \gamma=3/4-\beta/2>3/8 .
$$
其中 $P$ 是一轴水平动量。任取 $0<\kappa<\gamma$。对 $0<s<1/4$，允许取任何有限 $N_s>0$ 满足
$$
       \sup_{s\le h\le1/2}(s/h)^\kappa L_h\le C N_s               \tag{1}
$$
且 $C$ 一致。特别 $N_s\ge c s^\kappa$。则
$$
 \boxed{\begin{gathered}
           |b|\le C' N_s,\\
  |W(s/\rho,\rho;f,D_0)-b c_f D_0(0)|
           \le C_{f,D_0,g_0}(s^\eta+\rho^{\gamma-\kappa})N_s ,
           \qquad u_0\le\rho\le1/4,
 \end{gathered}}                                                     \tag{2}
$$
某个固定 $\eta>0$。这里用 t16y [光动量 (1)–(3)](../../20261211-scale-rigidity/sphere/light.md)的 $W,c_f$ 及窗，即对 $\sigma u=s$，
$$
 \begin{aligned}
      W(\sigma,u)&=\sigma^a\langle\psi_{\sigma,u},Z_\sigma\rangle,\\
      \psi_{\sigma,u}&=f(\sigma(A+P)/2)D_0(u(A-P))g_0(\sqrt s k)\xi(0),\\
        c_f&=\frac1{2^a\Gamma(a)}
                     \int_0^\infty e^{-x}f(x)x^{a-1}\,dx .
 \end{aligned}
$$
$f$ 光滑紧支于正半轴，$g_0$ 光滑紧支且原点附近为一，$D_0$ 取该稿规定的质量窗及固定多项式变体，$k$ 是另一轴动量。下端用
$\sigma_0=s^{1/(2-\omega_0)},\ u_0=\sigma_0^{1-\omega_0}$，$\omega_0$ 固定充分小。

## 初段为什么可以换上盖

只需改 t16y 初段稿中使用 $m_0=a+3/4$ 的积分。记该稿的带内复点为 $(\theta,t)$，特征坐标为 $q,\rho=t+q,\nu=t^2-q^2$，$\mathcal Y=\rho^a H(\theta,t)$。本节的 $\rho$ 指复特征坐标。对数微分式为
$$
          d\mathcal Y/d\log\rho=b_\nu\mathcal Y+e_\nu .
$$
在该稿 (1) 的尺度 $r$，各几何失真至多是 $D$ 的固定幂，故
$$
 |e_\nu|\le C D^M r^{a+3/4}g(r)\|Z_{c_0 r}\|
   \le C D^M N_s
   \begin{cases}
          s^{-\kappa}r^{\gamma+\kappa},&s\le r,\\
          s^{\beta/2}r^{\gamma-\beta/2},&0<r<s .
   \end{cases}                                                       \tag{3}
$$
第二行只在参考枝近零处需要。第一行用 $g(r)/g(\sqrt r)\le C r^{-\beta/2}$ 和 (1)，第二行用临界枝 (2) 给 $(c_0r)^a\|Z_{c_0r}\|\le C s^a\|Z_s\|$，再比较 $g(r)/g(\sqrt s)$。$c_0r$ 与 $s$ 只相差固定倍的过渡段同理。零端指数是 $3/4-\beta>0$。这一步对 $a$ 没有小于 $3/4$ 的限制。

具体取 $\sigma=\sigma_0$，沿该稿的同一路径，初点 $|\rho_*|\asymp_D \sigma$，$|\nu|\le C D^2\sigma^2$，$\rho_1\asymp D^2\sigma$，其中 $D\le C\sigma^{-2\omega_0}$。设 $m=\gamma+\kappa<1$，$B=s^{-\kappa}N_s$。前两段 (3) 的总费用至多 $C D^M\sigma^m B$，允许固定次增大 $M$。在 $\rho_1\le\rho\le T$ 上，$T$ 固定小，使用相对 $\nu$ 圆盘的 Cauchy 估计得
$$
 \begin{aligned}
   |e_\nu-e_0|&\le C|\nu|\rho^{m-2} B,&
   |b_\nu-b_0|&\le C|\nu|/\rho,\\
   |\mathcal Y_0(\rho)|&\le C(|b|+\rho^m B).
 \end{aligned}
$$
末式由 (3) 对参考枝从零积分，$0<r<s$ 一段恰为 $O(s^\gamma N_s)$。两条枝在 $T$ 的差为 $O_T(|\nu|)$，因 $B\ge c$ 可吸收。$|e_\nu-e_0|$ 的对数积分至多 $C|\nu|\rho_1^{m-2}B$。另一份 $|b_\nu-b_0||\mathcal Y_0|$ 的对数积分至多
$$
             C|\nu|\big(|b|/\rho_1+\rho_1^{m-1}B\big).
$$
这里 $m<1$，须保留 $\rho_1^{m-1}$，它多乘了一份 $|\nu|$，故仍够。由同一线性方程和有界齐次因子，
$$
     \mathcal Y(\rho_*)=2^{-a}b+
              O\big(D^M(\sigma |b|+\sigma^m B)\big),\qquad
     \sigma^m B/N_s=\sigma^{\gamma-\kappa+\omega_0\kappa}.
$$
选充分小的 $\omega_0$ 即有正幂。两份 Fourier 与 Laplace 积分的尾按初段稿已有任意幂，$N_s\ge c s^\kappa$ 足够。故其初值 (3) 成为
$$
      W(\sigma_0,u_0)=b c_f D_0(0)+O(s^\eta(|b|+N_s)).
$$

## 后段

在 $\sigma u=s,\ u_0\le u\le1/4$，按 (1) 有
$$
         \sigma^a g(\sqrt s)\|Z_\sigma\|
                   \le C u^{-\beta/2-\kappa}N_s .
$$
故两种角宽稿 (2) 给位置项
$$
    \sigma^a|C(\psi_{\sigma,u},Z_\sigma)|
       \le C_j N_s\left[u^{\gamma-\kappa}
                  +u^{-\beta/2-\kappa}(\sigma/u)^j\right] .
$$
这里 $C(\cdot,\cdot)$ 为真面二次位置型。取 $j\omega_0>\beta/2+\kappa$，第二项在 $[u_0,1/4]$ 的对数积分有 $s$ 的正幂。其余输运项逐次代入，每次积分付 $C\sigma_0^{\omega_0}$，最末层直接用 $|W|\le C u_0^{-\beta/2-\kappa}N_s$。取足够多的固定层便得 (2) 次式，暂时多一项 $C s^\eta |b|$。此时先固定 $\rho=1/4$，取 $D_0(0)=1$ 及非负非零 $f$，$c_f$ 在全部参数上有正下盖，$|W|\le C N_s$。吸回 $s^\eta |b|$，得 (2) 首式及原次式。

## 归一的后果

设 $r=(\epsilon^{-1}+\epsilon)/\sqrt2,\ s r^2=1+\epsilon^2$，$\epsilon\downarrow0$，$X_j\to X$，$Y_j=(X_j)_{[r]}\to Y_*$，$d=\lambda_{Y_*}$。沿所取列令 $b(Y_j)/N_s\to B_*$。将 t16y 磁零点稿的向量 $Z_\epsilon$ 除以 $N_s$，由 (1) 一致有界。则每个弱极限的热表示满足
$$
 \boxed{\begin{aligned}
   Z(q,k)&=e^{-q-k^2/(2q)}q^{(d-1)/2} V(q),\\
   V(q)&=e^{-(q-q')\Lambda^2/2}V(q')\qquad(q>q'>0),\\
   \langle I F,C\rangle&=
       \frac{B_*}{\sqrt{2\pi}\,2^{d/2}\Gamma(d/2)}\overline{F(0)}
                        \qquad (F\text{ 为偶 Schwartz 质量窗}).
 \end{aligned}}                                                     \tag{4}
$$
$C$ 在最后一行表长度初值，$C_S=\mathbf1_{\Lambda\le S}e^{q\Lambda^2/2}V(q)$。前两式与 $N_s$ 的取法无关，直接用本征式实部和 t16y 相对稿末节。末式把 (2) 除以 $N_s$，先在任意固定 $\rho$ 使用该端磁零点稿 (7)。指数变换所需的范数仍只用 $\|Z_{s/\rho}\|\le\|Z_s\|$。再令 $\rho\downarrow0$，$\rho^{\gamma-\kappa}$ 趋零即得。固定 $X$ 只需原图核，变化起点用[移动图核 (2)](moving.md)。即使 $N_s$ 不趋零或趋于无穷，证明也一样。若 $B_*=0$ 不能由 (4) 单独认出非零的长度初值。
