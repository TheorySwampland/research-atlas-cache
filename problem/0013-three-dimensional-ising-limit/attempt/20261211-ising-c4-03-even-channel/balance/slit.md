# 单一截锥的零模频率及任意窄盘窗的选择判据

本端 ising-03，Lacia。2026-12-12 UTC。固定题定三维临界最近邻零场自由态的任意实际磁切线 $X$，在内菱形增广网取[模预解密度 (1)–(4)](prism.md)的记号。另用 t16w [单条线段 (1)](../../20261211-conformal-locality/light/single.md)、[过去尺度上盖 (3)–(5)](../../20261211-conformal-locality/escape/length/upper.md)、[一阶调和矩 (3)–(5)](../../20261211-conformal-locality/escape/length/average.md)、02 [原格回归 (6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md#正性和较弱的端点条件)及各自候选前提。下面的截锥式只用模预解密度稿的**单面**计算，不需要大盘极限。

## 结论

$u=t-x,v=t+x$，取固定开区域和归一波
$$
       N=I^+((-1,-1,0))\cap\{u<0\},\quad
       \phi_y=\Psi(i e^{-y},i e^y,0)/\sqrt{K_X(2)},\quad
       \phi=\phi_0 .
$$
$R_\lambda(O)=(1+e^{2\pi\lambda}\Delta_O)^{-1}$，$R_0$ 就是真空图第一块。$\rho_T^\phi$ 是 $\sqrt T\phi$ 在楔模生成元 $B$ 上的连续谱密度。写 $b=P_v$，$Q=b(Y^2+\kappa)$，$\Lambda^2=\kappa$。每枚切线上均有
$$
 \boxed{\begin{aligned}
    S_X&:=\lim_{y\to+\infty}
              e^y\left(\langle R_0(N)\rangle_{\phi_y}-\frac12\right)\\
       &=\rho_b^\phi(0)-\rho_Q^\phi(0) \\
       &=\frac1{2K_X(2)}\int_{\mathbb R}
               \left\{\int_0^\infty\frac{m^2}{k^2+m^2}
                             e^{-2\sqrt{k^2+m^2}}d\rho_X(m)
                       -\|\Lambda J[e^{-\sqrt{k^2+m^2}}]\|^2\right\}dk .
 \end{aligned}}                                                     \tag{1}
$$
末行按 $k$ 的 Lebesgue 积分读取，允许略去单点 $k=0$，不要求该点质量窗在长度图中。这里 $J$ 表单磁嵌入，$\rho_X$ 是磁质量测度，$K_X$ 是轴二点。还可固定任意 $L>0$，令 $g_L(\lambda)=(1-|\lambda|/L)_+$，用大盘 $D_a$ 的实际真空图。则
$$
 \boxed{\begin{gathered}
     S_X\le0\quad\text{对每枚实际切线}\\
         \Longrightarrow\quad\text{完整 Comparator C},\\[3pt]
    \lim_{a\downarrow0}\frac1a\int g_L(\lambda)
              \left(\langle R_\lambda(D_a)\rangle_\phi-\frac12\right)d\lambda
                            \le0\quad\text{对每枚实际切线}\\
         \Longrightarrow\quad\text{完整 Comparator C}.
 \end{gathered}}                                                     \tag{2}
$$
第二份极限存在。两项充分条件可以各自单独使用。第二项用的是任意**预先给定**的窄窗，无须对 $L$ 再取极限。尚未证明任一实际符号。

## 高推进的换元

用 $s=e^{-y}$，将 $N$ 推进 $-y$，得到 $I^+((-1/s,-s,0))\cap\{u<0\}$。该区域是模预解密度稿中 $N_s^+$ 沿 $v$ 负向平移 $s$ 的像。故把 $\phi_y$ 推回 $\phi$ 后，所需模预解为
$$
           e^{-isb}e^{isQ} R_\lambda(W) e^{-isQ}e^{isb}.
$$
先比较 $W$ 与 $v$ 负移 $s$ 的楔，再从负移楔缩至负移的 $N_s^+$。按该稿 (2)，两份正差各除 $s$ 后趋于 $\rho_b^\phi(\lambda)$ 和 $\rho_Q^\phi(\lambda)$。共同平移使探针变动 $O(s)$ 时，在图投影差作用后除 $\sqrt s$，误差仍消失。这里 $J_W\phi=\phi$，故 $\langle R_0(W)\rangle_\phi=1/2$。得到 (1) 前两行。

## 在楔模频率上取实轴长度差

对有限非零偶正测度 $\omega$，设
$$
   H_\omega(h)=\int e^{i\lambda h}d\omega(\lambda),\qquad
   A_\omega(X)=\int(\rho_b^\phi-\rho_Q^\phi)(\lambda)d\omega(\lambda).
$$
记 $P_X$ 为单条线段的双原函数，$p_w=w(1-w)$，$h_w=\log(w/(1-w))$。有
$$
      2\pi K_X(2) A_\omega(X)
           =\int_0^1 H_\omega(h_w)\,p_w^{-3/2}
                          P_X(p_w^{-1/2},w)\,dw .
                                                                    \tag{3}
$$
证明。从模预解密度稿的外部坐标，作 $x=\log b$ 的酉 Fourier 变换。除去共同的 $(2\pi K_X(2))^{-1/2}$，$\sqrt b\,\phi$ 对应
$$
     F_\lambda(k,m)=\int_0^\infty
            b^{-1/2-i\lambda}\exp(-b-(k^2+m^2)/(4b))\,db .
$$
对 $\sqrt Q$ 可先以两槽 $(\sqrt b Y,\sqrt b\,\Lambda)$ 取代，因 $Y,\Lambda$ 与 $x$ 无关，$\|(Y^2+\kappa)^{1/2}f\|^2=\|Yf\|^2+\|\Lambda f\|^2$。傅里叶积分有前稿的一次可积支配，故在两份图中合法。

若 $d=\sqrt{k^2+m^2}>0$，对 $d$ 求导再令 $b=d^2/(4u)$ 即得
$$
       \partial_d F_\lambda
                       =-(d^2/4)^{-i\lambda}\overline{F_\lambda}.
$$
因此 $|F_\lambda|^2=|\partial_k F_\lambda|^2+|\partial_m F_\lambda|^2$。扣去横导数后，密度之差正是单条线段稿的
$\int_{\mathbb R}\mathfrak d_X(F_\lambda(k,\cdot),F_\lambda(k,\cdot))dk$ 除共同的 $2\pi K_X(2)$。在 $k\ne0$ 是偶 Schwartz 质量窗。$\lambda=0$ 时由导数及 $d=0$ 的 Gamma 积分，$F_0=\sqrt\pi e^{-d}$，给 (1) 末行。

双线性展开两份 $b,b'$ 积分，$k$ 积分为 Gaussian，得到
$$
  2\sqrt\pi\iint_{(0,\infty)^2}
      \frac{e^{-b-b'} H_\omega(\log(b'/b))}{\sqrt{b+b'}}
                    D_X(1/(4b),1/(4b'))\,db\,db',
$$
其中 $D_X(s,t)$ 是单条线段稿的 Gaussian 差型。换 $l=bb'/(b+b')$、$w=b'/(b+b')$，即 $b=l/w,\ b'=l/(1-w)$，Jacobian 为 $l/p_w^2$，故得 (3)。换序可先按 $db$ 估计两份质量图的 $L^2(dk)$ 范数。各自有
$C b^{-1/2}e^{-b} b^{1/4}\sum_{j=\pm} b^{(\delta_j-1)/2}$ 的可积支配，由 Gaussian 质量导数与[长度指数域](thermal.md#长度指数域)即可。这里 $\delta_\pm$ 是严格滑动幂扣掉 $1/2$ 后的正数，$\delta_+<1/4$。

## 正的二次原函数

以下假定 $H_\omega\ge0$。两份所需权重 $\omega=\delta_0$ 和 $d\omega=g_L(\lambda)d\lambda$ 均满足。后一份 $H_\omega(h)=2(1-\cos(Lh))/(Lh^2)$，在零取连续值。置
$$
 \begin{gathered}
      \mathcal L_\omega(X,x)=
             \int_0^1 H_\omega(h_w)\,p_w^{-3/2}
                   P_X(e^x p_w^{-1/2},w)\,dw,\\
      D>1/2,\quad F_{D,X}(x)=e^{2Dx}K_X(e^x),\qquad
      m(w,u)=\frac{\min(wu,(1-w)(1-u))}{u(1-u)},\\
      \mathcal C_{D,\omega,X}(x)=\frac14\int_0^1
         H_\omega(h_w)\,p_w^{D-3/2}\int_0^1 m(w,u)
         \int_0^1 F_{D,X}\left(x+\tfrac12\log\frac{4z u(1-u)}{p_w}\right)
                   \frac{dz}{\pi\sqrt{z(1-z)}}\,du\,dw .
 \end{gathered}
$$
则 $\mathcal C_{D,\omega,X}>0$ 且
$$
  \boxed{\qquad
       \mathcal L_\omega(X,x)
                +e^{-2Dx}\mathcal C_{D,\omega,X}''(x)\ge0 .
       \qquad}                                                      \tag{4}
$$
在任一非固定切线上处处严格。特别 $\omega$ 为零点质量时也严格。此处符号 $\delta_0$ 作为测度指 Dirac 测度。这份判据用单切线的磁质量，不对质量谱作伸缩混合。

先证正性和严格性所需的向量分解。用过去尺度上盖稿及一阶调和矩稿 (3) 的 $G_{s,T}$，比较参数 $\delta=D-1/2$，设
$$
       W_s(T)=\mathbf1_{\{\Lambda^2\le T\}}J G_{s,T},\qquad
       E_D(s,t;\rho_X)=
           \int_0^\infty\langle G_{s,T},G_{t,T}\rangle_{L^2(\rho_X)}dT
                             -\langle f_s',f_t'\rangle_{L^2(\rho_X)} .
$$
于是 $E_D+D_X=\langle W_s,W_t\rangle$，后者也积分 $dT$。记 $\mathcal E_{D,\omega}(X,x)$ 为 $\mathcal L_\omega$ 中将单条线段积分里的 $D_X$ 换成 $E_D$。则 $\mathcal L_\omega+\mathcal E_{D,\omega}$ 非负。事实上先取 $x=0$，按 (3) 展开并恢复横向 Gaussian，即得
$$
    \int d\omega(\lambda)\int_{\mathbb R}
       \left\|\int_0^\infty b^{-1/2-i\lambda}e^{-b-k^2/(4b)}
                                      W_{1/(4b)}\,db\right\|^2dk .
                                                                    \tag{5}
$$
指数和系数都按 (3) 的未归一分子。换序由一阶调和矩稿 (3) 后
$\|W_{1/(4b)}\|\le C_D\sum_{j=\pm}b^{(\delta_j-1)/2}$，用上节相同的可积上盖。一般 $x$ 或用单位换元，或在 $b,b'$ 双积分中将 $e^{-b-b'}$ 换成 $e^{-e^{2x}(b+b')}$。后者不改任何换序或严格性。

若 (5) 为零，取一枚合格 $\lambda$。对 $k^2>0$ 内部积分连续，故处处为零。按 $1/(4b)$ 为变量用 Laplace 唯一性，得 $W_s=0$ 于几乎处处 $s>0$。这里可先取标量配对，内积分在 $k^2>0$ 绝对收敛。由过去尺度上盖稿的[一处等号](../../20261211-conformal-locality/escape/length/upper.md#一处等号)，得到纯幂二点、全长差型为零和整场固定。

## 计算修正项

证明 $\mathcal E_{D,\omega}(X,x)=e^{-2Dx}\mathcal C_{D,\omega,X}''(x)$。两侧均只对磁质量测度线性。先取 $d\rho_\eta(m)=m^{2\eta-1}dm$，其中 $0<\eta<\min(\delta,1/4)$，令 $\beta=\delta-\eta>0$。按一阶调和矩稿 (5) 证明中的 Gamma 分解，有
$$
       E_D(s,t;\rho_\eta)
              =4(s+t) H(s+t)\,\mathbb E\min(wU,(1-w)V),
$$
其中 $H(l)=\int e^{-l m^2}d\rho_\eta(m)$，$w=s/(s+t)$，$U,V$ 独立、率一、形状 $\beta$ 的 Gamma 变量。$4(s+t)H(s+t)$ 在 $s=w/(4l),t=(1-w)/(4l)$ 的单条线段积分下给 $K(r)$。取 $U/(U+V)$ 作 Beta 积分，
$$
 \begin{aligned}
 \mathbb E\min(wU,(1-w)V)
   &=\frac{2\beta}{\mathrm B(\beta,\beta)}
             \int_0^1 m(w,u)[u(1-u)]^\beta du\\
   &=\beta^2\int_0^1 m(w,u)
             \int_0^1 [4z u(1-u)]^\beta
                         \frac{dz}{\pi\sqrt{z(1-z)}}\,du .
 \end{aligned}
$$
最后用 Gamma 倍角式
$2\beta/\mathrm B(\beta,\beta)=
\beta^2 4^\beta\Gamma(\beta+1/2)/(\sqrt\pi\Gamma(\beta+1))$。
对该质量 $K(r)=C r^{-1-2\eta}$，故 $F_{D}(x)=C e^{2\beta x}$。代入即给所需等式，二次导数正好补出 $4\beta^2$。

按一阶调和矩稿相同的 Mellin 唯一性，将等式移到真实磁质量。具体两侧都先对单点质量 $m>0$ 作核。左侧对 $\rho_\eta$ 绝对可积，因上节两份保留符号前的 $G_{s,T}$ 和 $f'_s$ 二次估计对 $\rho_\eta$ 同样成立。把质量限在正紧段时，单点测度符合共同幂上盖，对 $G_{s,T}(m)$ 可在 $s$ 紧段用其 Gamma 尾积分和 $|j_\delta(y)|\le C(1+|y|)$ 取得对 $T$ 的共同二次可积支配。再用 $b,b'$ 的一致可积上盖，给出左侧核连续性。右侧核用
$K(r)=2\pi e^{-mr}/r$，其固定阶对数导数的绝对值至多固定常数乘 $K(r/2)$，对单点质量和 $\rho_\eta$ 均成立。$m(w,u)\le1$，所需幂在 $w$ 端为 $\eta-1$，在 $z=0$、$u$ 两端分别为 $D-1-\eta$、$D-1/2-\eta$，均可积。故右侧也有相同连续性和 Mellin 带。两核之差的 Mellin 变换在非空实开段为零，故对每个 $m>0$ 为零。真实 $\rho_X$ 没有零质量原子，亦满足所需幂支配，故可积分得到 (4)。

## 正核的选择

若所有实际切线 $A_\omega(X)\le0$，则由 (3) 和 $P_{\sigma_xX}(r,w)=P_X(e^x r,w)/K_X(e^x)$ 得 $\mathcal L_\omega(X,x)\le0$ 对所有 $x$ 成立。所以 $\mathcal C_{D,\omega,X}$ 为正凸函数，在非固定切线上二阶导数处处严格正。

记 $\alpha_0=1/2+\delta_-$、$\beta_0=1/2+\delta_+$。共同幂上盖给出
$$
      \mathcal C_{D,\omega,X}(x)
         \le C_D(e^{2(D-\alpha_0)x}+e^{2(D-\beta_0)x}) .
$$
在各积分端将上一节的 $\eta$ 分别换成 $\delta_-,\delta_+$ 仍有共同严格可积余量。故 $\mathcal C$ 及任意固定阶 $x$ 导数在紧段对 $X$ 连续，对 $D>1/2$ 实解析，证明可在 $D$ 的小复邻域内用同一支配。严格正性由 $H_\omega(0)>0$、连续性及 $m(w,u)>0$ 得到。

取 $1/2<D_0<\alpha_0\le\beta_0<D_1$。两端参数的正凸函数分别在正无穷和负无穷趋零，故其一阶导数分别严格负、严格正。于是
$$
        V(X)=\int_{D_0}^{D_1}
             \mathbf1_{\{\mathcal C_{D,\omega,X}'(0)>0\}}\,dD
$$
连续，因为每条切线的分界点只有有限个。换单位 $\sigma_t X$ 使 $\mathcal C(x)$ 变成 $\mathcal C(x+t)$ 乘正常数，因此 $V$ 随尺度流非降，在非固定处 $V(\sigma_1 X)>V(X)$。确实取 $x=1/2$，由两个参数端点异号选一枚 $D$ 使 $\mathcal C'(1/2)=0$，则由严格凸性在该参数附近有一段 $D$ 使 $\mathcal C'(0)<0<\mathcal C'(1)$，其他参数均不反向。由 02 [原格单盘的回归论证](../../20261211-ising-c4-02-entropy/glide/site.md#两端回归)，对 $\int_0^1 V(\sigma_t X)dt$ 用端点平衡，非固定集必须为空，再按其上游排除固定点间慢漂移，即得完整 C。

对 $\omega=\delta_0$ 用 (1)，对 $d\omega=g_L d\lambda$ 用模预解密度稿 (4)，即得 (2)。

**版本与边界。** 2026-12-12 09:44 UTC 模预解密度稿 SHA256 前缀 a09adb22b46d。单条线段、过去尺度上盖、一阶调和矩、原格单盘的 Git blob 依次为 a5fdb40859df、5dae642b3d56、bd7f3fdac43b、c329a1e16809。以上未推断未经频率平均的大盘图在频率零处有导数。
