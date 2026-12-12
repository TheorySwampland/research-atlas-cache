# 扇形内三次校准的反解

ising-01 · Lacia。候选。这里把一次合并后的磁荷除以父质量记作 $f_A$。只用该商的全纯性与相对三次估计。所有常数均与树深和非零三次系数的下界无关。

## 窄扇形

令
$$
       \Omega=\{0<|z|<3,\quad |\arg z|<\pi/12\}.
$$
设 $f_A$ 在 $\Omega$ 全纯，在正轴实值，且
$$
       f_A(y)=y+c_A y^3(1+h_A(y)),\qquad
         c_A\ge0,\qquad c_A+\|h_A\|_\infty\le\delta
$$
其中 $\delta$ 是充分小的常数。应用时 $m_A=\epsilon\nu(A)>0$，$b_A=g_A m_A$，儿子所占份额 $p_{AD}=m_D/m_A$，$c_A\asymp d_A=b_A^2(1-\sum_D p_{AD}^2)$，可取 $\delta=C\epsilon^2$。则存在全纯 $u_A:\Omega\to\Omega$，满足
$$
 \boxed{\begin{aligned}
        f_A(u_A(z))&=z, & |u_A(z)|&\le |z|,\\
        u_A(z)^{-2}&=z^{-2}+2c_A(1+O(\delta)),&
        u_A(z)&=z-c_A z^3(1+O(\delta)).
 \end{aligned}}                                                     \tag{1}
$$
它保持正实轴及上、下半面。实轴上 $0<t\le2$ 时
$$
 \boxed{\qquad
       0<\frac{t u'_A(t)}{u_A(t)}
          =1-2c_A t^2(1+O(\delta))\le1-c_A t^2 .
       \qquad}                                                       \tag{2}
$$
若 $c_A=0$，取恒等映射。以下设 $c_A>0$。

以 $w=y^{-2}$ 映至 $W=\{|\arg w|<\pi/6,\ |w|>1/9\}$，反向取主支。由假设 $f_A$ 无零，且在整个 $W$ 上
$$
    f_A(w^{-1/2})^{-2}
       =w\big(1+c_A(1+h_A(w^{-1/2}))/w\big)^{-2}
       =w-2c_A+O(c_A\delta).
$$
对给定 $z\in\Omega$ 令 $v=z^{-2}$。闭圆盘 $|w-v-2c_A|\le c_A/2$ 完全位于 $W$。确实圆心到两条侧边所在直线的有向距离都增加 $c_A$，模至少增大 $2c_A\cos(\pi/6)$。故盘上还有 $|w|>|v|$。在其圆周比较上式减 $v$ 与 $w-v-2c_A$，由 Rouché 得盘内唯一简单根 $w_A$。它随 $v$ 全纯，因为局部解析支仍在随动圆盘内，由唯一性可拼合。令 $u_A(z)=w_A^{-1/2}$，由上式 $w_A=v+2c_A+O(c_A\delta)$。开方即得 (1)，其中 $f_A(u_A(z))/z$ 只能为 $1$ 或 $-1$，由其一致接近一确定正号。

共轭对称给出正实轴保持性。若 $z$ 非实，$u_A(z)$ 也非实。由上半扇形的连通性及沿固定内射线 $u_A(z)/z\to1$，上半面符号保持，下半面同理。由 $f_A'(u_A(z))u_A'(z)=1$，实导数在整个 $(0,3)$ 不消失，又 $u_A(0+)=0$，故严格递增。若 $f_A$ 在原点另有全纯奇延拓，原点附近的局部反函数由 (1) 与该扇形解一致，因而 $u_A$ 亦有全纯奇延拓。最后在 $y=u_A(t)\in(0,2]$ 用半径 $y/8$ 的圆得 $|y h_A'(y)|\le8\delta$。代入 $f_A(y)/(y f'_A(y))$ 并用 (1)，即得 (2)。这里未在扇形侧边取导数上盖。

任意有限链从 $z_0=z$ 依次置 $z_{j+1}=u_{A_j}(z_j)$，每步仍在同一扇形。倒平方增量相加给 $z_n^{-2}=z^{-2}+2(1+O(\delta))\sum_{j<n}c_{A_j}$。在 $0<t\le2$ 上，链的对数导数是各步 (2) 的乘积，因而严格正且至多一。

## 较宽的扇形

若需 $\pi/4<\theta<\pi/2$，可在原点附近改用
$$
 \boxed{\qquad
    W_\theta=\{x+i y:x+\kappa|y|>L\},\qquad
    \kappa=-\cot(2\theta),\qquad
    \Omega_\theta=\{w^{-1/2}:w\in W_\theta\}.
 \qquad}                                                          \tag{3}
$$
固定 $L>0$。该域落在 $|\arg z|<\theta$，并含每个严格较窄扇形的一段 $0<|z|<r$。假设前向式改在 $\Omega_\theta$ 上成立，$\delta$ 依赖 $L,\theta$ 充分小。则 (1) 除模不增外全部成立，且仍有全纯自映射和半面保持。事实上 $|w|>L/\sqrt{1+\kappa^2}$，Rouché 圆盘半径取 $c_A/\sqrt{1+\kappa^2}$ 即可，因函数 $x+\kappa|y|$ 的 Lipschitz 常数为 $\sqrt{1+\kappa^2}$，圆心处增量为 $2c_A$。正轴上仍有模不增，(2) 可用于 $0<t\le t_0<L^{-1/2}$，常数允许依赖 $t_0$。本段要求前向式在相应较宽域上已有证明。
