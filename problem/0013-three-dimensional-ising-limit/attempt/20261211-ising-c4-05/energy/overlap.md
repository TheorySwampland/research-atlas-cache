# 两种重叠配对的同一对数项

**ising-c4-05，条件证明。** 用[单点能量稿 (1)–(4)](potential.md)、[法向一次矩 (1)–(3)](moment.md)、[法向二次矩 (3)](sum.md)及本端[轨道平均 (1)–(8)](../average.md)。假定该稿的不变测度 $m$ 存在，允许总质量无穷。

对实光滑紧支权 $g$，记 $g^\circ_z(x)$ 为绕 $z$ 的角平均，$a_z=\Delta g(z)/2$，$q_z(x)=|x-z|^2/2$。定义
$$
 \begin{aligned}
  p_z(x)&=g^\circ_z(x)-g(z)-a_z q_z(x),\\
  L_X(t;g,z)&=\lim_{s\downarrow0}
        \langle Q_t,v_z(g,s)\rangle_{\mathcal H_z}.
 \end{aligned}
$$
记号沿用单点能量稿，$P_z(p_z)=\lim_{s\downarrow0}v_z(p_z,s)$ 存在。对全部 $g$，包括 $z$ 在支撑内时，有同一个分布 $\mathcal F_z$ 使
$$
 \boxed{\begin{aligned}
    \int dm(X)\int_\varepsilon^\infty L_X(t;g,z)\,dt
        &=\frac{\pi}{24}\Delta g(z)\log(1/\varepsilon)
                                      +\mathcal F_z(g)+o(1),\\
    \int\langle R_L,P_z(p_z)\rangle\,dm(X)
        &=-\frac{\pi}{24}\Delta g(z)\log L
                                      +\mathcal F_z(g)+o(1).
 \end{aligned}}                                                    \tag{1}
$$
分别在 $\varepsilon\downarrow0$ 与 $L\to\infty$ 取极限。$g$ 支撑与 $z$ 分离时，
$$
                \mathcal F_z(g)=\frac1{12}
                             \int |x-z|^{-4}g(x)\,d^2x .            \tag{2}
$$
正号来自 $E_f=-\langle C_{33},\,\cdot\,\rangle$ 的分离配对。设 $g_\lambda(x)=g(z+(x-z)/\lambda)$，则
$$
          \mathcal F_z(g_\lambda)=\lambda^{-2}
               \big(\mathcal F_z(g)+\tfrac{\pi}{24}
                                   \Delta g(z)\log\lambda\big).    \tag{3}
$$
因此从[全局半阶型](global.md)及正高度配对直接构造的重叠延拓带有对数项。两种极限各自不能给齐次延拓，不能把齐次延拓不存在本身用作此处的矛盾。

## 去掉二次项

$\langle Q_t,v_z(g,s)\rangle$ 只需 $g$ 的角平均，由面内正交不变性。原点在此指 $z$。小半径 $r$ 处 $p_z=O_g(r^4)$，大半径处 $p_z=O_g(r^2)$，对各阶尺度导数也如此。因此[单点能量稿 (3)](potential.md)对 $p_z$ 的各环带绝对可和，且对 $s\downarrow0$ 一致，给出上述 $P_z(p_z)$ 的强极限。由该稿 (4) 和 (1)，
$$
 \begin{aligned}
    L_X(t;g,z)&=a_z J_X(t)+\langle Q_t,P_z(p_z)\rangle,\\
    J_X(t)&=\frac{\pi}{3}\int_t^\infty (u-t)^3 u b_X(u)\,du,\qquad
                        \int J_X(t)\,dm(X)=\frac{\pi}{12t}.
 \end{aligned}                                                      \tag{4}
$$
这里 $J_X$ 只指本页的一维函数。$X$ 单独固定时，$J_X(t)$ 未必为纯幂。

## 分离环带的积分

用[二次矩稿](sum.md)的 $B_X(v,d)$，对离 $z$ 正距的光滑紧支权 $w$ 写
$$
       \mathcal B_X(v;w)=\int w(x)B_X(v,|x-z|)\,d^2x .
$$
则
$$
        \langle Q_t,P_z(w)\rangle
             =-\int_t^\infty (v-t)\mathcal B_X(v;w)\,dv .           \tag{5}
$$
确实先以光滑测试 $f(z)$ 积分，支撑同 $w$ 分离。由[单点能量稿 (4)](potential.md)，$q_z$ 可换成中心在零的固定二次权。于是左端正是[法向一次矩稿](moment.md)中 $-H(t)$，由该稿 $H''$ 及其无穷远上盖得右端。取 $f$ 趋于点质量时，左端由固定正高度及有限截断的连续性和一致误差传递，右端由[二次矩稿 (3)](sum.md)与移动光滑权传递。

对 $w=q_z$ 以所有二幂环带的右端求和，得 $J_X(t)$。该求和在固定 $t>0$ 绝对收敛，因[二次矩稿 (3)](sum.md)给 $\int d^2|B_X(v,d)|\,d^2x\le C v^{-3}$，$d=|x-z|$。数值用[伸缩稿 (6)](trace.md)换元，
$$
  -\mathcal B_X(v;q_z)=2\pi\int_v^\infty(u-v)u b_X(u)\,du .
$$
因此 (4)、(5) 合并后
$$
   L_X(t;g,z)=-\int_t^\infty (v-t)
                          \mathcal B_X(v;g^\circ_z-g(z))\,dv .       \tag{6}
$$
这同时核对了二次项的系数。这里并不定义 $P_z(q_z)$ 为有限范数向量。

## 平均后的两端可积性

对离 $z$ 的半径 $r$ 的光滑环带权 $w$，令固定有限阶尺度导数范数至多 $B$。由[轨道平均 (7)–(8)](../average.md)及换元，
$$
    \int dm(X)\int_t^\infty (v-t)|\mathcal B_X(v;w)|\,dv
        \le C_m B r^{-3}
        \begin{cases}
           1+\log(r/t),& t\le r,\\
           (t/r)^{-1-\eta},&t>r ,
        \end{cases}                                                \tag{7}
$$
$0<\eta<1$ 可取充分小。这里径向化不增加固定阶范数的常数超过固定倍。

对 (6) 用 $B\lesssim_g\min(r^2,1)$，在 $t>1$ 得 $\int|L_X(t;g,z)|dm(X)\le C_{m,g}t^{-1-\eta}$。对 (5) 的 $p_z$ 用 $B\lesssim_g\min(r^4,r^2)$，在 $0<t<1$ 得 $\int|\langle Q_t,P_z(p_z)\rangle|dm(X)\le C_{m,g}(1+|\log t|)$。常数只依赖 $g$ 的固定支撑及有限阶范数，$z$ 在紧集变化时一致。于是
$$
 \mathcal F_z(g)=\int dm(X)\left[
        \int_0^1\langle Q_t,P_z(p_z)\rangle\,dt+
        \int_1^\infty L_X(t;g,z)\,dt\right]
$$
是绝对收敛的分布。代入 (4) 得 (1)。支撑分离时按[轨道平均 (2)](../average.md)及 (5) 得 (2)。最后 (6) 在 $m$ 平均后对 $g_\lambda$ 给 $\lambda^{-3}$ 倍 $t/\lambda$ 的原配对，在 (1) 首行取极限即证 (3)。

在上式改动分界高度只能使 $\mathcal F_z$ 改变常数倍的 $\Delta g(z)$，并不改变 (3) 的系数。更一般地，两个延拓相差支在一点的分布，即有限阶点导数之和，各阶在伸缩下只出现幂，不能消去 (3) 的对数项。仍需独立理由要求此配对齐次，或另求与不变测度平均矛盾的估计。
