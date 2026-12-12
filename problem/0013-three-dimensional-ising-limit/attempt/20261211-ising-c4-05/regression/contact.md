# 逐槽修正与短时间磁增量的接触系数

**第二批，候选条件证明。** 用[一阶项 (1)–(8)](drift.md)、[二阶差 (3)](taylor.md)、[偏移扣除 (1)](compensate.md)、[时间两腿 (3)](expansion.md)、本端[随机测度 (4)](../energy/measure.md)、[任意底面相对影响](../oscillation.md)及 t16x [面谱 (1)–(3)](../../20261211-ising-kac-fold/generator/spectrum.md)。记 $a_X(t)=2\pi\int_0^t rK_X(r)\,dr$，本页简写为 $a(t)$，故 $a(t)\asymp t^2g(t)^2$。固定实际切线，$u_t(f)=P_t\xi(f)$，$\partial_i\xi(f)=\xi(-\partial_{x_i}f)$，$T_i(f)=\delta B_i f-\partial_i\xi(f)/2$。

## 结论

存在一致有界的实数 $h(X)$，使对任意固定实光滑紧支面窗 $f,g_0$，$0<t\le1$，
$$
 \boxed{\begin{aligned}
 \langle V(f),(I-P_t)\xi(g_0)\rangle
      &=a(t)\,h(X_{[t]})\int f g_0 + O_{f,g_0}(t^{3/2}g(t)),\\
 \langle N(f),(I-P_t)\xi(g_0)\rangle
      &=a(t)\int\big(h(X_{[t]})-v_X(p)\big)
           \overline{\widehat f(p)}\widehat g_0(p)\frac{d^2p}{(2\pi)^2}
                  +O_{f,g_0}(t^{3/2}g(t)).
 \end{aligned}}\tag{1}
$$
$N=(1-\Pi)V$，$v_X=1+\tfrac12(p\cdot\nabla)\log c_X$。误差相对 $a(t)$ 至多 $C_{f,g_0}t^{\alpha-1/2}$。这里 $h$ 由下一节的绝对可和位置矩定义，不预设取值或 $t\downarrow0$ 的极限。

若 $X$ 已有尺度律，则 $h(X)=\Delta_X$，由 $V=\Delta_X\xi$ 及两腿式。下面另给一个在二点未成纯幂时对 $N$ 的物理时间粗糙性的下界。该结论和[平均谱稿](white.md)的水平动量谱下界是不同方向。

## 一阶项的跨面配对

用 $r=y-x$，定义平移不变配对的核 $J_{i,t}$，
$$
       \langle T_i(f),u_t(g_0)\rangle=
          \left\langle J_{i,t},\int f(x)g_0(x+\cdot)\,d^2x\right\rangle .
$$
这是普通分布，由[一阶稿 (8)](drift.md)和磁窗连续性可知。亦可先按平移交织的两个向量谱作交叉谱密度。下面取分离环上的光滑模板 $\psi$，支于 $1\le |r|\le4$，有
$$
 \begin{aligned}
  \big|\langle J_{i,t},\psi(\cdot/d)\rangle\big|
     &\le C\,d\,g(d)^2\,\frac{g(t)}{g(d)}
                     (t/d)^{3/2}\|\psi\|_{C^m}\qquad(d\ge t),\\
  \big|\langle J_{i,t},\psi(\cdot/t)\rangle\big|
     &\le C\,t\,g(t)^2\|\psi\|_{C^m}
                      \qquad(\operatorname{supp}\psi\subset B_4).
 \end{aligned}\tag{2}
$$
$m$ 为一枚固定足够大的整数。第二式允许中心盘。

确实，可先取 $d=1$，恢复单位时由[一阶稿 (3)](drift.md)得乘子 $d g(d)^2$。在单位尺度插入任一面积积分一的固定光滑 $x$ 窗，把模板写成它乘 $\psi(y-x)$。用有限个直径充分小的方片覆盖两变量支撑，再作光滑分割。对首式，各有效片对互隔固定正距。每对分别在稍大方片内以 Fourier 级数分离后再乘局部截断，所得张量测试的固定低阶导数范数乘积之和受 $\|\psi\|_{C^m}$ 控制，取 $m$ 充分大即可。第二式直接用 Cauchy、磁二点和[一阶稿 (8)](drift.md)。

对第一式，设 $\phi,\chi$ 是这样的互隔两窗。取包含 $\chi$ 支撑的固定正余量小域 $O$，离 $\phi$ 支撑有正距。由[一阶稿 (2)](drift.md)，
$$
      |\langle T_i(\phi),u_s(\chi)\rangle|
       \le \|T_i(\phi)\|_2\,
             \|u_s(\chi)-E[u_s(\chi)\mid\xi_O]\|_2 .
$$
右侧第二因子至多 $C g(s)s^{3/2}\|\chi\|_1$，$0<s\le1$。为此对每枚 $\chi$ 位置 $y$，在原格给定该点旁固定小半盒的内底面，所用半盒完全在 $O$ 上方。补全其余底面时，高为 $s$ 的磁点的预测只通过侧顶壁边际改变。其振幅在除以 $g(s)$ 后由点到固定尺度的壁振幅上盖，按[随机测度 (4)](../energy/measure.md)及紧接的局部替身，该上盖二次均值至多 $C s^3$。先对固定 $s$ 以正小窗替点，清洁 Harnack 使常数一致，再按[片迹预测](../../20261211-tangent-uniqueness/fk/subplane.md)与整面强收敛传递两份预测差，最后用[磁点壳代表](../../20261211-conformal-locality/local/point.md)送窗宽趋零。$s$ 有固定下界时直接用磁点壳的范数上盖。这证明 (2)。

## 位置一阶矩与强扣除

按水平正交协变性，$J_t$ 为奇向量分布，且
$$
        \langle J_{i,t},r_j\rangle=\delta_{ij} b_X(t),\qquad
        b_X(t)=t^2 g(t)^2 b_{X_{[t]}}(1).
 \tag{3}
$$
左侧先在中心盘和外环上用径向光滑分割。由 (2)，半径 $d\ge t$ 的单环绝对配对费用至多
$$
                       C t^{3/2}g(t)\sqrt d\,g(d).
$$
因 $\alpha>1/2$，对外可和，总费用 $C t^2g(t)^2$，且径向截断方式无关。由此也可按普通尺度换元得 (3)。对任一固定光滑紧支 $\Psi$，在中心盘和小环扣去 $\Psi(0)+r\cdot\nabla\Psi(0)$，代价按 (2) 比一次矩再多一倍 $d$。大环 $d\ge1$ 仍用一次矩费用，故
$$
      \langle J_{i,t},\Psi\rangle
          =b_X(t)\partial_i\Psi(0)+O_\Psi(t^{3/2}g(t)).             \tag{4}
$$
中心盘的余项至多 $C t^3g(t)^2$，小环需 $\sum_{t\le d\le1}d^{3/2}g(d)\le C$，均由现有滑动幂满足。

按[二阶差 (3)](taylor.md)，$Y_i D u_t(g_0)=D u_t(x_i g_0)+2t E_{i,t}(g_0)$，其中 $E_{i,t}$ 见[扣除稿](compensate.md)。因此
$$
 \begin{aligned}
   \langle V(f),u_t(g_0)\rangle
      =\sum_i\big(&\langle\delta B_i f,u_t(x_i g_0)\rangle
                  -\langle\delta B_i(x_i f),u_t(g_0)\rangle\big)
                   + O_{f,g_0}(t^{3/2}g(t)).
 \end{aligned}\tag{5}
$$
误差由 $\|E_{i,t}(g_0)\|\lesssim\sqrt t\,g(t)\|g_0\|_2$ 及 $B_i f\in\mathcal E$。这里 $u_t(g_0)$ 作为正高度磁窗可用其有界壳代表。将 $\delta B_i$ 拆为 $\partial_i\xi/2$ 及 $T_i$，后者按 (4) 给每个 $i$ 一份 $b_X(t)\int f g_0$ 加同阶误差。前者将 $t$ 换成零时，(5) 按强连续性给 $\langle V(f),\xi(g_0)\rangle$，因为 (4) 的贡献趋零。由[时间两腿 (3)](expansion.md)，其零时减正时的差为每个 $i$ 一份 $a(t)\int f g_0/2+O_{f,g_0}(t^2)$，只须用
$$
            -(\partial_i f)x_i g_0+\partial_i(x_i f) g_0=f g_0 .
$$
取
$$
                       h(X)=1-2 b_X(1)/a_X(1)
$$
即得 (1) 首式。扣去磁投影时，对面积窗 $v_X(D)f$ 仍有两腿式的 $O(t^2)$ 余项。可以用磁质量谱直接证明，令 $a_m=\sqrt{|p|^2+m^2}$，则
$$
 \left|\frac{1-e^{-t a_m}}{2a_m}-\frac{1-e^{-tm}}{2m}\right|
        \le C t^2(a_m-m).
$$
积分中首项给实际差，第二项按质量积分正是 $a(t)$，由 $K(r)=(4\pi r)^{-1}\int e^{-mr}d\rho(m)$。余项用 $\int(a_m-m)d\rho(m)=4m_X(p)$ 及[磁差型 (8)](form.md)，$v_X$ 有界，故可按两窗 Fourier 乘积积分。证明 (1)。

## 对非纯幂二点的后果

若 $K_X$ 不是纯幂，则每枚非零实光滑紧支窗 $f$ 都满足
$$
 \boxed{\qquad
   \liminf_{t\downarrow0}
      \frac{\langle N(f),(I-P_t)N(f)\rangle}{a(t)}>0,
         \qquad N(f)\notin\operatorname{Dom} A^{1-\alpha}.
 \qquad}\tag{6}
$$
确实，$v_X$ 不为常数，否则由径向微分方程及 Fourier 反演，二点必为纯幂。由于 $\widehat f$ 实解析且非零，$v_X(D) f$ 不在面积空间的 $\mathbb R f$ 内。取实光滑紧支 $g_0$ 使 $\int f g_0=0$ 但 $\langle v_X(D)f,g_0\rangle_2\ne0$。由 (1) 第二式，混合配对除以 $a(t)$ 的极限非零。对 $I-P_t$ 作二次型 Cauchy，再用[时间两腿 (3)](expansion.md)即得 (6) 首式。进一步对全部满足面积正交条件的 $g_0$ 优化可得
$$
     \liminf_{t\downarrow0}
      \frac{\langle N(f),(I-P_t)N(f)\rangle}{a(t)}
            \ \ge\ \inf_{b\in\mathbb R}\|(v_X(D)-b)f\|_2^2 .
$$
若 $N(f)\in\operatorname{Dom} A^{1-\alpha}$，则 $0<2(1-\alpha)<1$，由谱支配收敛有 $\langle N(f),(I-P_t)N(f)\rangle=o(t^{2-2\alpha})$。而 $a(t)\gtrsim t^{2-2\alpha}$，矛盾。若 $K_X$ 是纯幂，维数记为 $\Delta_2$，则 (1) 同样给
$$
       \frac{\langle N(f),(I-P_t)N(f)\rangle}{a(t)}
              \ \ge\ \|f\|_2^2 |h(X_{[t]})-\Delta_2|^2+o(1).
$$
这只须在二次型 Cauchy 中用 $g_0=f$，并用 $h$ 有界。不能由 $K_X$ 是纯幂直接令 $h(X_{[t]})=\Delta_2$。
