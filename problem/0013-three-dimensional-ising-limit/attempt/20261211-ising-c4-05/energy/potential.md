# 二次法向通量在单点能量空间中的精确核

**ising-c4-05，条件证明。** 用[正性 (1)–(2)](normal.md)、[局部通量 (1)–(2)](profile.md)、[平方标定 (1)、(8)](square.md)、[三点稿 (1)](triple.md)，以及 t13t 的[质量谱 (5)–(7)](../../20261211-conformal-locality/choice/comparison/mass.md)与[分离守恒](../../20261211-conformal-locality/stress/separated.md)。可单独在任一实际切线 $X$ 上使用。取底面位置 $z$，由 $e_z$ 定义实 Hilbert 空间 $\mathcal H_z$，即有界正高度紧支读数对半内积极化取商再完备。写 $v_z(F)$ 为读数的像。置
$$
 \begin{aligned}
    v_z(g,t)&=v_z\!\left(\int g(x)T_{33}(x,t)\,d^2x\right),\\
    q_z(x)&=|x-z|^2/2,\qquad Q_t=v_z(q_z,t),\qquad
    R_L=\int_0^L Q_t\,dt,\\
    k_X(t)&=2\pi\int_t^\infty r b_X(r)\,dr,\qquad
       b_X(r)=\langle\Theta(0)\Theta(r e_3)\rangle .
 \end{aligned}
$$
此处 $Q_t$ 是向量，区别于[镜奇消去稿](cancellation.md)的双点密度 $Q_F$。$R_L$ 是 $A^{-1}$ 正时间积分截至高度 $L$ 的局部法向梯度。无穷面权用平滑二幂截断。则
$$
 \boxed{\quad
 \langle Q_s,Q_t\rangle_{\mathcal H_z}
     =\frac12\int_{s+t}^\infty (r-s-t)^2 k_X(r)\,dr
     =\frac{\pi}{3}\int_{s+t}^\infty (r-s-t)^3r b_X(r)\,dr .
 \quad}                                                            \tag{1}
$$
特别在[本端轨道平均 (1)](../average.md)的前提下，
$$
 \boxed{\quad
  \int \langle Q_s,Q_t\rangle\,dm(X)=\frac{\pi}{12(s+t)},\qquad
  \int \|R_L\|^2\,dm(X)=\frac{\pi\log 2}{6}L.
 \quad}                                                            \tag{2}
$$
没有用 $m$ 总质量有限。在这种平均下，$R_L$ 在大高度没有有界的二阶极限。

## 无穷面权与仿射项

若 $g$ 支在距 $z$ 约 $r$ 的固定倍环带，$\|g\|_\infty+r\|\nabla g\|_\infty\le B$，由[局部通量 (1)](profile.md)与平方标定有
$$
       \|v_z(g,t)\|\le C B
        \begin{cases}
             r^{-5/2}, & t\le r,\\
             r^2 t^{-9/2}, & t>r .
        \end{cases}                                                \tag{3}
$$
第二行直接用正高度点壳，半径 $c t$，应力幅度 $O(t^{-3})$，近面小窗到该壳二阶因子为 $O((h/t)^{3/2})$。固定平滑权 $t\downarrow0$ 时，若支撑离 $z$ 正距，向量本身有极限 $P_z(g)$，由[局部通量 (2)](profile.md)和守恒积分可得差上盖 $C B r^{-5/2}(t/r)^\kappa$。于是 $\|P_z(g)\|^2=V_z(g,g)$。紧支正高度的积分与微分可在 $\mathcal H_z$ 处理，点的各阶微分在共同小壳上有相应一致上盖，读数变化的能量范数由平方标定及两端小窗界控制。

对增长不超过二次的光滑权且一阶导至多一次增长，(3) 给固定 $t$ 的远尾绝对可和，局部一致于 $z$。特别 $\|Q_t\|\le C t^{-1/2}$。先证明
$$
                         v_z(1,t)=v_z(x_i,t)=0 .                    \tag{4}
$$
取 $g_R(x)=R^k \psi(x/R)$，$k=0,1$，$\psi$ 为常权或坐标权乘一枚固定光滑截断。按正性稿及质量谱，$\int \|v_z(g_R,t)\|^2\,d^2z$ 等于 $W_3(g_R,t)$ 的总法向能量，至多
$$
 C\int |\widehat g_R(p)|^2 |p|^4\,d^2p
                 \int_0^\infty e^{-2t u}\,(d\rho_2(u)+d\rho_0(u))
             \le C_t R^{2k-2}.
$$
对 $k=0$，由 Fatou 与平移不变性，常权的单点范数为零。故 $k=1$ 时极限范数同样平移不变，积分有限，只能为零。证 (4)。因而 $Q_t=v_z(|x|^2/2,t)$，与权的中心选择无关。

## 两端分别微分

令 $D_t=\int v_z(\Theta(x,t))\,d^2x$。由[平方标定 (8)](square.md)及同一切线的尺度换元，
$$
     \|v_z(\Theta(x,t))\|\le C t^{-9/2}(1+|x-z|/t)^{-3},
                \qquad \|D_t\|\le C t^{-5/2}.
$$
同一上盖允许 $\Theta$ 换作任一应力分量。由两次守恒，$\partial_t^2 Q_t=D_t$。确实对 $q_z$ 在半径 $R$ 处截断后，二次导数给 $T_{ab}$ 配 $\partial_a\partial_b q_z$，$a,b=1,2$，截断误差在远环且权一致有界，用上式支付。两个切向分量之和按 (4) 可换成迹。先在正时间分布意义取极限即可。由 $Q_t\to0$ 及上述 $D_t$ 上盖，得
$$
                   Q_t=\int_t^\infty (u-t)D_u\,du .
$$
这里两边有同一二阶导数并在无穷远趋零，故仿射差为零。

由平移换元及总能量公式，
$$
 \begin{aligned}
 \langle D_s,D_t\rangle
    &=\iint e_z(\Theta(x,s),\Theta(y,t))\,d^2x\,d^2y\\
    &=\int\langle u_{\Theta(0,s)}, A u_{\Theta(y,t)}\rangle\,d^2y
      =-k_X'(s+t).
 \end{aligned}
$$
第一行绝对可积由单点上盖和 Cauchy 得到。最后一步用分离反射和半群微分，反射距离为 $s+t$，对水平位置积分后得 $k_X$，求导由点壳导数远尾保证。代入 $Q_t$ 的表示，两份一次核的卷积为三次核除以六，再分部积分，证 (1)。若满足轨道平均假设，$\int b_X(r)dm(X)=r^{-6}$。用非负性换序并计算 $\int_1^\infty(u-1)^3u^{-5}du=1/4$，得 (2) 首式。积分 $0<s,t<L$ 得其末式。

特别即使给出[零高度全局半阶双侧界 (1)](global.md)，高度积分的单点能量仍可能存在红外问题。与零高度非分离权的精确配对见[重叠稿](overlap.md)。
