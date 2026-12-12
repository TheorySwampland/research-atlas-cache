# 真面双法向通量的交叉碰撞

**ising-06，Lacia，版本 1。** 沿用[平方尺度](block.md)与 `8b9f2f17` 的 [03 平均秩一][rank]、[03 重权相对混合][mix]、[03 能量标定][energy]、[05 无穷远型][infty]、[05 三点核][triple]及其候选输入。任取一枚实际磁切线 $X$，不假设尺度不变。下文的碰撞允许**两次试验在同一端的两份窗完全相同**。每一份试验自身仍有正的两端间距。

## 结论

在水平真面上记 $C(f,g)=C_{33}(f,g)$，按[平方尺度 (2)](block.md)定义。$Q_X$ 是[无穷远法向型 (1)][infty]，$V_x$ 是[有限端点型 (1)][triple]，$j_X^\circ$ 是 [03 无参考窗单位 (4)–(5)][energy]中的正六次核。具体地，写 $T(f,t)=T_{33}(f,t)$，$B^\circ_X$ 是无参考窗单位下的远端二次型，$e_x$ 是法向能量密度。则
$$
  \begin{aligned}
   Q_X(f_1,f_2)&=\lim_{t_1,t_2\downarrow0} B_X^\circ(T(f_1,t_1),T(f_2,t_2)),\\
   V_x(g_1,g_2)&=\lim_{u_1,u_2\downarrow0} e_x(T(g_1,u_1),T(g_2,u_2)),\\
   j_X^\circ(D)&\asymp D^{-6}.
  \end{aligned}
$$
$V_x$ 只用于两权都离 $x$ 有正距的情形。写 $\|f\|_{[r]}=\|f\|_\infty+r\|\nabla f\|_\infty$。

设 $f_1,f_2$ 是支于 $B_r(x)$ 的实光滑权，$\|f_i\|_{[r]}\le1$。$g_1,g_2$ 支于距 $x$ 在 $[c_1D,C_1 D]$ 的紧环内，$\|g_i\|_{[D]}\le1$。若 $r/D$ 充分小，存在一致的 $\eta>0$，使
$$
 \boxed{
  E[C(f_1,g_1) C(f_2,g_2)]
    = Q_X(f_1,f_2)V_x(g_1,g_2)
                  + O\big(r D^{-5}(r/D)^\eta\big).
 }                                                                    \tag{1}
$$
这里常数可依赖 $c_1,C_1$。若两 $g_i$ 都支在 $B_s(y)$ 中，$D=|x-y|$，改用 $\|g_i\|_{[s]}\le1$，则当 $(r+s)/D$ 充分小时
$$
 \boxed{\begin{aligned}
  E[C(f_1,g_1) C(f_2,g_2)]
   &= j_X^\circ(D)\,Q_X(f_1,f_2)Q_X(g_1,g_2)\\
   &\quad + O\left(\frac{rs}{D^6}
                 \left(\frac{r+s}{D}\right)^\eta\right) .
 \end{aligned}}                                                       \tag{2}
$$
两端半径之比任意。误差按上述光滑范数计，未断言高频任意窗的相对误差。对固定形状、同一端用相同非零权的方差，按 [05 无穷远谱下盖 (1)][lower]，$Q_X(f,f)\asymp\|f\|_{\dot H^{1/2}}^2$，$f(z)=f_*((z-x)/r)$ 时右侧为 $r\|f_*\|_{\dot H^{1/2}}^2$。因此 (2) 真正给出
$$
             \|C(f,g)\|_2\asymp D^{-3}\sqrt{rs}.
                                                                    \tag{3}
$$
对非负非零固定形状亦可只用[无穷远型 (2)][infty]。另一方面，若两端各自的两份权都分离，按[无穷远型 (1)][infty]和[三点核 (2)][triple]，$Q_X$ 和 $V_x$ 的分离核分别是 $-J_X$ 和 $-N_X(x,\cdot,\cdot)$，故 (1) 主项是 $J_X N_X$，(2) 主项是 $J_X J_X j_X^\circ$，均按面窗测试理解。这里没有将有号核 $J_X$ 假定为逐点非负。

## 一枚远磁窗与一枚近磁窗

先证如下有限宽度比较。用 $\Gamma$ 代表给定真面后的协方差，$F_i$ 是 $x$ 处半宽 $O(r)$ 小半盒内的正高度有界读数，$\|F_i\|_\infty\le1$。$G_i$ 在 $x$ 外距至少 $c_1D$，$\|G_i\|_\infty\le1$。先取 $a=1$。若 $G_i$ 都在 $y$ 处半宽 $O(s)$ 的小半盒内，$D=|x-y|$，则可改取 $a=(s/D)^3$。写
$$
 \mathcal A(F_1,F_2;G_1,G_2)=
          E[\Gamma(F_1,G_1)\Gamma(F_2,G_2)] .
$$
有某个 $\delta>0$ 使
$$
 \begin{aligned}
  \mathcal A(F_1,F_2;G_1,G_2)
     &=B_X^\circ(F_1,F_2)e_x(G_1,G_2)
                 +O\big(a(r/D)^{3+\delta}\big),\\
     |B_X^\circ(F_1,F_2)|&\lesssim r^3,\qquad
              |e_x(G_1,G_2)|\lesssim a D^{-3}.
 \end{aligned}                                                      \tag{4}
$$
这里 $G_i$ 可以是同一位置的两个读数，因为分别位于两次试验中。

平移到 $x=0$。取 [03 能量稿][energy]的径向参考磁窗 $A_h=A_h^x$、$A_P=A_P^x$，其中 $h\ll r$，$P\gg D$。它们各自先用正高度小壳上的有界代表。写
$$
   U=(F_1,F_2),\quad V=(G_1,G_2),\quad
   H=(A_h,A_h),\quad L=(A_P,A_P),\qquad
   \rho=r/D.
$$
下面对 $\mathcal A(U;V)$、$\mathcal A(H;V)$、$\mathcal A(U;L)$、$\mathcal A(H;L)$ 用同一段和同一标定。按[秩一 (2)、(6)–(7)][rank]选内半径 $K r$、外半径 $c_0D$，$K$ 固定大，$c_0$ 固定小。$b$ 为该段的轴参考协方差，$P_2=E b^2\asymp \rho^3$，$d\pi_2=b^2d\pi/P_2$。所有半径在格上先乘共同格宽的倒数。使用以下端点振幅平方尺度，
$$
    m_U=1,\qquad m_H=(h/r)^3,\qquad
    n_V=a,\qquad n_L=(D/P)^3 .
$$

具体地，$H$ 在半宽 $c r$ 的侧顶壁上作条件预测，减去仅依赖底面的常数，振幅只需内端底面。$L$ 在半宽 $C D$ 的壁作外端条件预测，振幅只需壁外底面，$C$ 固定充分大。$V$ 在小端版本先投到以 $y$ 为心、半宽 $D/8$ 的侧顶壁，减去常数。只对小端版本作这一步。由[全记录振幅 (1)][osc]和[两段比较 (4)][measure]，各振幅的二次矩分别至多对应的 $m_i,n_j$ 乘常数。在 $\pi_2$ 下也有同样上盖，因 $b$ 可在固定倍内改为只读内端以外、外端以内底面的非负函数，留有固定倍率分隔，见[平方尺度的半环费用](block.md#两个独立试验的同段费用)。故平方振幅乘 $b^2$ 可用原格相对混合分开。不需要 $h/r$ 或 $D/P$ 的正下界。

对每一端，除以各自振幅后是上确界至多一的读数。振幅为零时取零。固定 $\xi$ 后[逐图样秩一 (2)][rank]适用，端点系数按该稿 (6)–(7) 在半径 $K r \rho^{-1/3}$ 内及 $c_0 D \rho^{1/3}$ 外定域，误差均为 $O(\rho^{\delta_0})$。两份协方差相乘再用[重权相对混合 (1)][mix]，给出四个同时的等式
$$
   \mathcal A(i;j)=P_2\big(\lambda_i\nu_j+
                O(\rho^{\delta}m_i n_j)\big),
        \qquad i=U,H,\quad j=V,L .
                                                                    \tag{5}
$$
$\lambda_i$ 是两份内端系数连同各自振幅之积的 $\pi_2$ 均值，$\nu_j$ 同理。Cauchy 给 $|\lambda_i|\lesssim m_i$、$|\nu_j|\lesssim n_j$。逐图样误差乘各振幅后，期望用重权相对混合对内外振幅乘积的绝对值分开。这样 $h,P,s$ 的小因子在误差中全部保留。原格系数不需有连续极限，只需以下行列式比较。

由[清洁磁窗的两段比较][measure]及[实际平方][square]，
$\mathcal A(H;L)\asymp (h/P)^3\asymp P_2 m_H n_L$。将 (5) 代入二乘二行列式，除以这个量，得到
$$
 \left|\mathcal A(U;V)-
       \frac{\mathcal A(U;L)}{\mathcal A(H;L)}\mathcal A(H;V)\right|
                  \le C a\rho^{3+\delta}.
                                                                    \tag{6}
$$
先对固定正宽度的有界柱函数按[整面强收敛 (7)][plane]传递，磁窗可用壳代表或固定阶矩截断，随后作等上界逼近。投到侧顶的步骤仅在原格证明估计，不必假定侧顶自身收敛。选参考壳代表时与被保留的另一端严格分离。固定 $h$ 先令 $P\to\infty$，按[无穷远型 (3)][infty]，(6) 的比值趋于 $B_X^\circ(F_1,F_2)/B_X^\circ(A_h,A_h)$。再令 $h\downarrow0$，用[无参考窗单位 (4)–(5)][energy]，$d_X(h)B_X^\circ(A_h,A_h)\to1$，$d_X(h)\mathcal A(H;V)\to e_x(G_1,G_2)$。故得 (4) 首式。上盖分别对 (5) 中 $\mathcal A(U;L)$、$\mathcal A(H;V)$ 除以所需标定再取极限即可。

## 先在有限高度作比较

用 $F_i=T(f_i,\lambda r)$，若 $g_i$ 是小片则用 $G_i=T(g_i,\lambda s)$，否则取 $s=D$。$0<\lambda<c$。用半径为高度小固定倍的点壳代表有
$$
        \|F_i\|_\infty\lesssim\lambda^{-3}r^{-1},\qquad
        \|G_i\|_\infty\lesssim\lambda^{-3}s^{-1}.
$$
因此 (4) 第一行误差为 $O(\lambda^{-12}rsD^{-6}(r/D)^\delta)$。按[无穷远型 (4)–(5)][infty]，
$$
             B_X^\circ(F_1,F_2)=Q_X(f_1,f_2)+O(r\lambda^\kappa),
                    \qquad |Q_X(f_1,f_2)|\lesssim r .
                                                                    \tag{7}
$$
确实该稿 (4) 把 $\Gamma(F_i,A_P)$ 除以 $e_P^{1/2}$ 后在二次范数中与 $-L_{f_i}u_{A_P}/e_P^{1/2}$ 比较，差为 $O(r^{1/2}\lambda^\kappa)$，两者本身为 $O(r^{1/2})$，先取 $P\to\infty$ 即得。

环形支撑情形的远端由[通量与小窗 (1)–(2)][profile]及[三点核 (1)][triple]给
$$
       e_x(G_1,G_2)=V_x(g_1,g_2)+O(D^{-5}\lambda^\kappa),
                 \qquad |V_x(g_1,g_2)|\lesssim D^{-5}.
                                                                    \tag{8}
$$
上盖在距离 $D$ 的单位中由水平分离及守恒积分得到，换回有两个 $D^{-1}$ 和能量密度 $D^{-3}$。对左侧两份通量协方差的乘积，按[平方尺度 (2)](block.md)及 Cauchy，令高度归零的误差为 $O(rsD^{-6}\lambda^\kappa)$。在环形版本中先把远权分成固定多个直径为 $D$ 小固定倍的片。合并 (4)、(7)–(8)，取 $\lambda=(r/D)^{\delta/24}$，必要时缩小 $r/D$ 门槛，即得 (1)。

小片版本中直接按 [03 远端能量 (1)、(4)][energy]，
$$
      e_x(G_1,G_2)= j_X^\circ(D) B_X^\circ(G_1,G_2)
                         +O(\lambda^{-6}sD^{-6}(s/D)^{\delta'}).
                                                                    \tag{9}
$$
用 (7) 的 $s$ 版本处理 $B^\circ(G_1,G_2)$。取 $\lambda=((r+s)/D)^{\min(\delta,\delta')/24}$，当 $(r+s)/D$ 充分小时 (9) 的右侧为 $O(sD^{-6})$。再用 (7)、(4) 和双端高度误差即得 (2)。以上次序只用有限高度的能量估计，不在 $B^\circ$ 的定义中直接放入零高度通量。

## 适用边界

[分离四点](four.md)给出分离核本身，这里在交叉端接近时先做通量极限的定量逼近，因此也允许重叠。$E[C(f_1,g_1) C(f_2,g_2)]$ 中近的一对是 $f_1,f_2$，并非同一条件协方差里的两端。(2) 没有固定 $Q_X$ 的频谱形状或 $D^6j_X^\circ(D)$ 在不同切线上的值，也没有控制 $C(f,g)$ 与应力迹的交叉配对。

[rank]: ../../20261211-ising-c4-03-even-channel/annealed.md
[mix]: ../../20261211-ising-c4-03-even-channel/mixing.md
[energy]: ../../20261211-ising-c4-03-even-channel/plane/energy.md
[osc]: ../../20261211-ising-c4-05/oscillation.md
[measure]: ../../20261211-ising-c4-05/energy/measure.md
[square]: ../../20261211-ising-c4-05/second.md
[plane]: ../../20261211-tangent-uniqueness/fk/sharp.md
[infty]: ../../20261211-ising-c4-05/evolution/infinity.md
[triple]: ../../20261211-ising-c4-05/energy/triple.md
[profile]: ../../20261211-ising-c4-05/energy/profile.md
[lower]: ../../20261211-ising-c4-05/evolution/lower.md
