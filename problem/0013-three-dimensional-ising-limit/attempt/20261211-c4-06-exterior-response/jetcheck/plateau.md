# 两个不同常值上的热交换子

Lacia，ising-06，2026-12-12 UTC。沿用[正阶图](energy.md)、[局部推进图阶](regularity.md)和各自所列的单枚实际切线候选输入。这里撤掉[正阶图末节](energy.md#对局部推进的应用)在 $\alpha=1$ 时的积分约束。证明只需同斜率，截距在两枚横窗可以不同。

## 结论

令 $m_j(x)=x^j e^{-x}$，$Z_j(t)=m_j(tL)\zeta_\eta$，$L=M^2+k^2$，$Y=i\partial_k$，$D_M=(1+M^2)^{1/2}$。$I,J$ 是两枚相距正的有界磁横窗。设 $g\in C_b^\infty(\mathbb R)$ 实，包含全部导数有界，并在两窗邻域分别为 $c_y+dx,c_z+dx$。沿用[两热时](../jet/affine.md)的端点插值 $A_g=c_g+d_gY$，$\Delta_g=G_g-A_g$。则在**全横轴**有
$$
 \boxed{\quad
    \|(1+tL)^{1/2} k^p\Delta_g Z_j(t)\|
        \le C_{p,j}t^{1-\delta},
       \qquad p,j\in\mathbb N_0,\qquad 0<t\le1 .
 \quad}                                                            \tag{1}
$$
这给出 $\|D_M^q(1+k^2)^{p/2}\Delta_g Z_j(t)\|\le C t^{1-\delta-q/2}$，$0\le q\le1$。特别 $q=1$ 时有严格正幂。公式 (1) 的 $A_g$ 中，$d_g$ 一般不等于 $d$，$Y$ 仍在热乘子左边。

## 低梯度处的分割

先取 $f$ 实光滑有界，在两横窗各自为常数。记 $F=G_f$，$K=[L,F]$ 为 $\mathcal H^1\to\mathcal H^{-1}$ 的型。假定有固定非负光滑有界 $h$ 在两窗邻域为零，且 $|f'|\le C h$。置 $Q=G_{h^2}$。二次型按 t16w [乘子公式 (3)–(4)](../../20261211-conformal-locality/midpoint/arc.md#乘子的图估计)给
$$
 \begin{aligned}
    \Gamma(F)&=\tfrac12[F,[L,F]]=G_{(f')^2}\le C^2 Q,\\
    \Gamma(Q)&=G_{4h^2(h')^2}\le 4\|h'\|_\infty^2 Q .
 \end{aligned}
$$
由实参数共轭的非负二次式，对 $z\in\mathcal H^1$ 有
$$
        |\langle z,K z\rangle|
                 \le 2\|\sqrt L z\|\,\|\sqrt{\Gamma(F)}z\| .
$$
以下估计只依赖 $h,C$ 与既定双磁窗和阶数，不要求一族 $f$ 有共同的振幅上盖。

声称
$$
    \boxed{\quad
       \|(1+sL)^{-1/2}K Z_j(s)\|\le C_j s^{-\delta},
                     \qquad 0<s\le1 .
    \quad}                                                         \tag{2}
$$
先对 $Q/s$ 作光滑二幂单位分割，得到 $\chi_n=\alpha_n(Q)$，$n\ge0$。令 $r_n=2^n s$。首片在 $Q\le2s$，其它片在 $r_n/2\le Q\le2r_n$。取 $\widetilde\chi_n=\widetilde\alpha_n(Q)$ 在该片支撑邻域为一，支在 $Q\le4r_n$。所有标量窗的一阶导数至多 $C/r_n$，因而 $\Gamma(\chi_n),\Gamma(\widetilde\chi_n)\le C/r_n$。对每个固定 $s$ 只有有限个非空片。由[正阶图的精确距离上盖](energy.md#全横轴和精确上幂)，
$$
           \|\exp(\sqrt{Q/s}) Z_j(s)\|\le C_j s^{-\delta}.
$$
在 $\chi_n$ 的支撑内，除首片外多得 $e^{-c2^{n/2}}$ 的小量。用 $L Z_j(s)=s^{-1}Z_{j+1}(s)$ 及平方乘子公式，
$$
 \begin{aligned}
   \|(1+sL)^{1/2}\chi_n Z_j(s)\|^2
      &=\|\chi_n Z_j(s)\|^2
          +\Re\langle\chi_n Z_{j+1}(s),\chi_n Z_j(s)\rangle\\
      &\qquad +s\langle Z_j(s),\Gamma(\chi_n)Z_j(s)\rangle
             \le C_{j,A}2^{-2nA}s^{-2\delta}
 \end{aligned}                                                     \tag{3}
$$
对任意固定 $A>0$ 成立。末项用到 $\Gamma(\chi_n)$ 也只在该片内且 $s/r_n\le1$。对测试 $v$，同一乘子与互补平方根的图上盖给
$$
     \|(1+sL)^{1/2}\widetilde\chi_n v\|
                         \le C\|(1+sL)^{1/2}v\| .
$$

这两份光滑分割在型内配合使用。确实 $[\widetilde\chi_n,K]=2\widetilde\alpha_n'(Q)\Gamma(Q,F)$ 是共同乘子，乘 $\chi_n$ 后为零。因此
$$
       \langle v,K\chi_n Z_j(s)\rangle
        =\langle\widetilde\chi_n v,K\chi_n Z_j(s)\rangle.
$$
后两槽的任意线性组合均支在 $Q\le4r_n$。在其张成中，$K$ 的对角上盖至多 $C\sqrt{r_n/s}\,\|(1+sL)^{1/2}z\|^2$。按这个图范数归一后极化，结合 (3)，第 $n$ 项最多为
$$
             C_{j,A}\,2^{n/2-nA}s^{-\delta}\|(1+sL)^{1/2}v\| .
$$
取 $A>1/2$ 求和即得 (2)。没有对锐 $Q$ 谱投影使用保图性。

## Duhamel 的热时端点

先证明
$$
       \|(1+tL)^{1/2}[F,m_j(tL)]\zeta_\eta\|
                                 \le C_j t^{1-\delta}.              \tag{4}
$$
对 $j=0$ 由 Duhamel，
$$
 [F,e^{-tL}]\zeta_\eta
        = t\int_0^1 e^{-(1-u)tL}K e^{-utL}\zeta_\eta\,du .
$$
在 $0<u<1$ 用强热平滑后配对微分。积分端点先在 $\mathcal H^{-1}$ 读取，$F$ 保持 $\mathcal H^{-1}$，(2) 给可积上盖。施以任意固定次 $t\partial_t$ 后，右边只须处理有限个
$$
      t\int_0^1 m_a((1-u)tL) K Z_b(ut)\,du ,
                           \qquad a,b\in\mathbb N_0 .               \tag{5}
$$
这里 $a,b$ 只标多项式次数。可先在固定 $t$ 的紧邻域用 (2) 在 $\mathcal H^{-1}$ 微分，再由下面的估计提升到正图。各 $m_j$ 是对数导数的三角组合。

在 $0<u\le1/2$，$\|(1+tL)^{1/2}m_a((1-u)tL)(1+utL)^{1/2}\|\le C_a$，由 (2) 积分得 $C_{a,b}t^{1-\delta}$。在 $1/2\le u<1$，先减去 $K Z_b(t)$。由 $s\partial_s Z_b(s)=b Z_b(s)-Z_{b+1}(s)$ 和 (2)，
$$
       \|(1+tL)^{-1/2}K(Z_b(ut)-Z_b(t))\|
                           \le C_b(1-u)t^{-\delta}.
$$
因 $\|(1+tL)m_a((1-u)tL)\|\le C_a/(1-u)$，相减后的 (5) 在目标图中绝对可积。补回的常数项先积分标量乘子，使用
$$
           \sup_{x\ge0}(1+x)
                 \left|\int_0^{1/2}m_a(vx)\,dv\right|<\infty .
$$
按谱定理，上端趋一的截断亦强收敛。故 (5) 具有所需上盖，证明 (4)。这一步需先相减，若直接在正图积分会遇到 $(1-u)^{-1}$。

## 两端斜率相等

取 $f_R(x)=g(x)-dx\,\omega(x/R)$，$\omega$ 是在零附近为一的光滑紧支截断。对所有充分大 $R$，$f_R$ 在两窗邻域分别为常数，且 $\|f_R'\|_\infty$ 一致。可取同一 $h$，在两窗的更小邻域为零，在所有 $f_R'$ 的支撑上为一。因此 (4) 对 $R$ 一致。由端点插值，
$$
      G_{f_R}\zeta_\eta=\zeta_{c_g\eta}+Y\zeta_{(d_g-d)\eta}.
$$
右边与 $R$ 无关。$G_{f_R}Z_j(t)$ 由 (4) 及上式有一致的正一阶图界，且在共同乘法谱上逐点趋于 $(G_g-dY)Z_j(t)$，因位置概率一阶矩存在且质心为零。由普通范数有界和逐点收敛识别弱极限，再用图的弱下半连续性可在 (4) 取极限。于是
$$
 \Delta_g Z_j(t)
   =\lim_{R\to\infty}[G_{f_R},m_j(tL)]\zeta_\eta
                 -[Y,m_j(tL)]\zeta_{(d_g-d)\eta}
$$
按弱图理解。末项由 $[Y,m_j(tL)]=2it k m_j'(tL)$ 和共同横移的 $k$ 导数界，在 $(1+tL)^{1/2}$ 图中同样为 $O(t^{1-\delta})$。这里 $m_j'$ 仍是多项式乘热核。

对任意固定 $p$ 先在有限 $R$ 将 $k^p$ 穿过 (4) 的交换子，只多出以 $f_R^{(i)}$ 代替 $f_R$ 的同类交换子，及将 $k$ 权加在初始 $\zeta_\eta$ 上。$f_R^{(i)}$ 的一阶导数均由同一个 $h$ 乘依赖 $i$ 的常数上盖。因 $k^p\zeta_\eta=(-i)^p\zeta_{(\partial_y+\partial_z)^p\eta}$，仍可用 (4)。最后按上述图的弱下半连续性取极限，得到 (1)。

## 推进测试

若 $g$ 在两窗为同一条直线 $c+dx$，令 $l(x)=xg(x)-2\int_{-\infty}^x g(v)\,dv$，这里取 $g$ 紧支。则 $l'$ 在两窗均为 $-c$。所以 (1) 可用于 $R_g$ 和 $R_l$，尽管 $l$ 在两窗的截距可能不同。按[局部推进图阶 (9)](regularity.md#降低交换子的测试阶数)，对固定开间隙内段支撑的 $\psi$，
$$
       |\langle D_g^0\psi,E_t\zeta_\eta\rangle|
          \le C t^\gamma
                    \left(\|D_M\psi\|+\|D_M^{-1}J\psi\|\right)       \tag{6}
$$
有某个 $\gamma>0$。此处 $J$ 为真实静止转动乘质量，沿用所引稿的算子域输入。特别对任意紧支远剖面，无须在两磁窗间或各外侧再假设积分为零。式 (6) 的测试仍必须支在横质心内段，未由此撤去端点限制。若 $g$ 在两窗只有斜率相等而截距不同，$R_g$ 仍有 (1)，$l$ 却未必有相等的两端斜率，此时 (6) 的 $D_M\psi$ 项可改用[分别仿射的阶数](energy.md#对局部推进的应用)，$J$ 项仍只需 $D_M^{-1}J\psi$。
