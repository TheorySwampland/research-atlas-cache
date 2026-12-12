# 紧横窗高自旋尾的参数平均

这里只取**伸缩不变概率**，采用 02 [固定压力 (1)–(3)](../../20261211-ising-c4-02-entropy/audit/fixed.md)、[七次尾 (1)–(6)](../../20261211-ising-c4-02-entropy/audit/moment.md)、[移频 (3)–(5)](../../20261211-ising-c4-02-entropy/spin.md)及各自的候选输入。另用[高自旋稿](spin.md)从固定物理源到零旋转谱投影的论证。本页的结论无需先假设非零迹损失，也不自动用于总质量无穷的测度。

## 结论

沿用[高自旋稿](spin.md#结论)的 $I,J,P_R,\chi,N,L_q$ 和 $Z_q=Z-v_q$。取实 $g\in C_c^\infty(\mathbb R^\times)$，$m_i=\int y^i g(y)\,dy$，$m_0=\cdots=m_{l-1}=0$，$l\ge0$，令 $n=3+l$。$G(g)=\int g(x)\mu(dx)$ 是内部乘子。设
$$
          F_R(q)=R^{n+1/2}\chi(q)P_R G(g) Z_q .
$$
则在同一内部直积分空间中
$$
 \boxed{\begin{aligned}
    &\sup_{\tau\in\mathbb R}
       \left\|\int e^{i\tau\log(q^2+M^2)} F_R(q)\,dq\right\|
                                           \longrightarrow0,\\
    &\int_{|\ell|\ge K\log R}\|\widehat F_R(\ell)\|^2d\ell
                                           \longrightarrow0
                          \qquad\text{对某个 }K<\infty .
 \end{aligned}}                                                       \tag{1}
$$
若 $m_l\ne0$ 且 02 [固定压力稿的 $\beta_n$](../../20261211-ising-c4-02-entropy/audit/fixed.md#结论) 在 $(0,1)$ 有正质量，则可选 $I,J,c,C,\chi$ 使
$$
   \boxed{\qquad
          \liminf_R\|F_R\|_{L^2(dq)}>0,\qquad
          \|\partial_q F_R\|_{L^2(dq)}\longrightarrow\infty .
        \qquad}                                                       \tag{2}
$$
这给每一阶 $n\ge3$ 的必要增长式。$q$ 始终是目标横动量，固定 $G(g)$，不作 $q$ 依赖的横窗换元。

## 窄角源允许任意位置膨胀波

给膨胀空间中的任一向量 $H$，位置为 $X$，在共同谱上按 $\rho(dx)$ 积分，记
$$
        P_v^\circ H=\int e^{ivx}H(\rho,x)\rho(dx),\qquad
        V_R(b,q)= b\alpha(b)\chi(q)U_R P_{Rq}^\circ H .
$$
$\alpha$ 为固定正紧带光滑窗，$U_R$ 是内部长度放大 $R$ 的换元。$V_R$ 有[高自旋稿 (3) 前](spin.md#从固定物理源取标记读数)的两项谱窗结论。此处 $H$ 不必取该稿的 $f(X)\iota Z$。先用有限和 $f(X)\iota u$ 逼近，$f$ 光滑紧支、$u$ 为通常内部向量。这些波的稠密性由膨胀空间定义，若使用大于最小膨胀的空间，只取上述共同谱表示。每一项均用源 $\alpha(b) f(-Y) u$，按该稿的 Fourier 计算和图逼近即可。一般情形只用 $P_v^\circ$ 收缩，故逼近误差对全部 $R$ 一致。

## 固定角窗下的强近似

置 $T_V(a)=-V^2G(a)Z_V$，$a$ 在本节是横窗，$V>0$。令 $A(a)$ 为 02 [高横动量 (1)–(2)](../../20261211-ising-c4-02-entropy/high.md#结论)的膨胀向量。给定 $f\in C_c^\infty(\mathbb R^\times)$，对每个固定光滑离零紧窗 $a$ 有
$$
     \mathscr R(V) f(L_V) T_V(a)
                   =-P_V^\circ(f(X) A(a))+o(1)
                   \quad\text{在普通范数中}.                        \tag{3}
$$
这是 02 [联合谱 (7) 的证明](../../20261211-ising-c4-02-entropy/review/joint.md#概率下的剖面混合)中的向量式，亦可用 02 [远位置强近似 (3)–(4)](../../20261211-ising-c4-02-entropy/front/flux.md#强近似)。此处 $T_V$ 含负号，$A(a)$ 的 $Z$ 项为 $-a''(-X)\iota Z$。确切地，先对 $a$ 的 Fourier 窗应用两光线式，得 $\mathscr R(V)T_V(a)=-P_V^\circ A(a)+o(1)$。再按[移频 (3)–(5)](../../20261211-ising-c4-02-entropy/spin.md)把左端的 $\mathscr R(V)f(L_V)$ 换为 $\mathscr R(V+s)$ 的加权积分，将 $T_V(a)$ 换为 $T_{V+s}(a)$，即在 $P_V^\circ$ 内乘上 $f(X)$。

现取 $g_R(y)=R^{l+1}g(Ry)$，$V=Rq$，$q$ 留在正紧段。令
$$
    K_n(x)=
      \left[\iota\big(J_t-i\operatorname{sgn}(x)J_w\big)
                                 (M^n e^{-|x|M})\right](x),\qquad
    H_n(x)=-\frac{(-\operatorname{sgn}x)^l m_l}{2 l!}\,K_n(x).
$$
这里 $M$ 在 $K_n$ 中为剪切输入质量自变量，对角取值用 02 [半轴位置式 (3)](../../20261211-ising-c4-02-entropy/side.md#位置侧)。则
$$
        \mathscr R(V) f(L_V) T_V(g_R)
                      =-P_V^\circ(f(X)H_n)+o(1).                    \tag{4}
$$
不能把 (3) 的固定窗误差直接用于 $g_R$。先取固定大 $D$，以 $g_D$ 代 $g_R$，由 02 [固定压力 (3)](../../20261211-ising-c4-02-entropy/audit/fixed.md#两个尺度的替换)，
$$
       \lim_{D\to\infty}\limsup_{R\to\infty}
          \|f(L_V)(T_V(g_R)-T_V(g_D))\|=0 .
$$
核验该处 $V$ 与 $R$ 可比的变更。低频段上 $p^2\widehat{g_R}(p)$ 与 $p^2\widehat{g_D}(p)$ 都按首个未消矩收敛。高频分部积分中，对 $R\le C_J V$，原来的 $(1+|p|/V)$ 仍可由 $C'_J(1+|p|/R)$ 支配，全部固定阶的上盖不变，且 $D\le V$ 对充分大 $R$ 成立。故结论对 $q$ 在所取正紧段内一致。对 $g_D$ 先用 (3)，再用该端的[固定角窗展开](../../20261211-ising-c4-02-entropy/audit/fixed.md#固定角窗) $f(X)A(g_D)\to f(X)H_n$。$P_V^\circ$ 的收缩给 (4)。

## 换回目标

内部换元给
$$
   U_R T_{Rq}(g_R)=-q^2 R^{n+1/2}G(g)Z_q,\qquad
       U_R L_{Rq} U_R^*=L_q/R,\qquad
       U_R\mathscr R(Rq)U_R^*=\mathscr R(q).
$$
取固定 $f$ 在 $q\in J,\ P_R$ 所涉及的全部 $L_q/R$ 上恒一。将 (4) 搬到目标，$V_R$ 中用 $H=f(X)H_n$ 且将 $\chi(q)$ 换为 $\chi(q)/q^2$，再投到 $P_R$，所得正是
$$
                 b\alpha(b)\mathscr R(q)F_R(q)+o(1).
$$
按[反向零旋转的换标架证明](spin.md#高自旋和换轴)，限 $1\le a=(q^2+M^2)/(2b)\le2$，令 $b\alpha(b)$ 在所需紧带为一，再用 $b^{i\tau}$ 和未校正两份上盖，得 (1)。

若 $m_l\ne0,\ \beta_n((0,1))>0$，取一枚离零紧支角窗和一枚 $\psi$，后者在 $(0,1)$ 内紧支且 $\int|\psi|^2d\beta_n>0$。按 02 [固定压力 (1)](../../20261211-ising-c4-02-entropy/audit/fixed.md#结论)，$D_V f(L_V)\psi(r_V)T_V(g_R)$ 的范数有严格正的下极限，$D_V=(1+M^2/V^2)^{1/2}$，$r_V=D_V^{-2}$。这里 $R$ 与 $V$ 可分开仍由上节同一替换给出。$\psi$ 把 $M/V$ 限在离零紧段，故 $D_V$ 可去掉。换回目标再选一枚覆盖这些谱窗的 $I,c,C$，对 $q$ 在任一给定正开段的内部紧段上成立。取非零 $\chi$ 得 (2) 首式。(1) 对 $\tau=0$ 和 $\chi(q)e^{-i\ell q}$ 给每个固定 $\ell$ 的 Fourier 值趋零，故有界频段的总质量趋零，而 (2) 首式给全范数下盖，得次式。导数存在由固定 $g$、$q\in J$ 的[调和波参数导数](../../20261211-ising-c4-07-radial-comparison/wave/regular.md#绕开真实应力余项求导)即可。

## 同时检验各阶的范围

若对所有 $n\ge3$，各自选一枚 $m_l\ne0$ 的实窗，且每个 $I,J,c,C,\chi$ 在某一列上都有 (2) 次式左侧有界，则
$$
   \mathbf1_{\{X>0,\,W>0\}}\iota(J_t-iJ_w)=0,\qquad
   \mathbf1_{\{X<0,\,W>0\}}\iota(J_t+iJ_w)=0,                        \tag{5}
$$
其中 $W=\rho(\{X\})$。确实 (2) 会令 $\beta_n((0,1))=0$，而 $W=1$ 不允许 $X\ne0$。故各 $K_n$ 在同侧的这份投影上为零。以正侧为例，在正距紧环内作 $\iota(J_t-iJ_w)e^{-zM}$ 的逐谱点全纯代表，$\Re z>0$，见 02 [七次尾末节](../../20261211-ising-c4-02-entropy/audit/moment.md#有些阶数确实取到)。在 $z=X$ 的三阶及以上导数全零，故限制在该投影上是一份至多二次多项式。用三个正实点插值可将系数读作该环上的普通向量。在正实无穷端其范数为 $O(z^{-1/2})$，只能为零。真实剪切质量空间中指数函数的全系性和紧环穷尽给 (5)，负侧同理。

(5) 是条件推论，只有指明的一份螺旋在对应位置半轴上受限。没有将同一半轴上另一份螺旋也置零，亦未证明所有 $n$ 都有该导数上盖。
