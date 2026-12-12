# 用条件对数密度恢复法向真空预测

**ising-05，条件证明。** 沿用[单次重采样 (1)–(3)](sample.md)的设定及输入。另用本端[法向正性 (1)–(2)](../energy/normal.md)、[链式 (1)–(2)](../energy/chain.md)、[随机测度 (1)](../energy/measure.md)、[分离影响 (3)](../information/pair.md)、03 端[真空外部 (1)、(6)–(8)](../../20261211-ising-c4-03-even-channel/plane/vacuum.md)与所引的通量估计。$\Gamma_\xi$ 专表给定 $\xi$ 的上侧协方差。

## 结论

$f\ge0$ 光滑紧支在 $U$ 内，$L_f$ 为 $-\mathcal R_3(f)$ 在有界正高度紧支读数的预测域 $\mathcal D$ 上的 Friedrichs 扩张。即先闭合非负型再取生成元。$A_h^x,d(h)$ 取[平方稿](../energy/square.md)的近面磁窗及单位。定义
$$
 \begin{aligned}
 S&=\log r,\quad \Pi=E[\cdot\mid a,o],\qquad U_f(t)=u_{T_{33}(f,t)},\\
 Z_f&=\lim_{t\downarrow0}(1-\Pi)U_f(t),\\
 Y_h(x)&=u_{A_h^x},\\
 I_{f,h}&=d(h)\int f(x)\,(Y_h(x)-\Pi Y_h(x))^2\,d^2x .
 \end{aligned}
$$
$Z_f$ 的二阶极限见 03 端真空外部稿。事实上 $\Pi$ 比投影至 $U$ 的资料更细。则 $I_{f,h}\to I_f$ 于各有限阶空间，$I_f\ge0$。$S,S^2$ 属于 $\operatorname{Dom}L_f$，且
$$
 \boxed{\begin{aligned}
  \gamma_f(S)&:=S L_f S-\tfrac12 L_f(S^2)=4 I_f,\\
  L_f S&=-2 Z_f-2(1-\Pi) I_f,\\
  Z_f&=-\tfrac12 L_f S-\tfrac14(1-\Pi)\gamma_f(S).
 \end{aligned}}                                                     \tag{1}
$$
例如对仅依赖 $a,o$ 的二阶函数 $H$ 有 $\langle H,L_f S\rangle=0$。$I_f$ 测量在给出除 $B$ 以外整面后，远处 $B$ 对近面磁窗预测所造成的平方变化。式 (1) 用同一面律上的生成元；它不要求 $U_f(t)$ 在整个二阶空间中有边界值。有号光滑权可用非负权之差按上述等式解释。

## 离开支撑的链式

取[单次重采样](sample.md)小半盒使 $f$ 支在其底面内部。下文的远读数 $J$ 均在该半盒外、开正侧，带共同确定上盖，允许支撑无界或最低高度为零。先有
$$
       u_J\in\operatorname{Dom}\overline{L_f|_{\mathcal D}},\qquad
       L_f u_J=-\lim_{t\downarrow0}\Gamma_\xi(T_{33}(f,t),J)
                        \quad\text{于 }L^2.                         \tag{2}
$$
确实用等上盖、紧支、严格正高度的同域柱函数 $J_n$ 逼近。由[真空外部 (7)](../../20261211-ising-c4-03-even-channel/plane/vacuum.md)的证明，右端误差 $O(t^\kappa)$ 一致。此处[通量 (4)–(5)](../../20261211-conformal-locality/choice/comparison/flux.md)的近区偶块只需 $J_n$ 与 $f$ 所在小格的距离及上确界，$f$ 紧支无需求远环。固定小 $t$ 的协方差按有界壳代表连续传递，故图收敛。特别 $\|L_f u_J\|_2$ 有共同上盖。

令
$$
 B_h(J;x)=\Gamma_\xi(A_h^x,J),\quad
 G_h(J,K)=d(h)\int f(x) B_h(J;x)B_h(K;x)\,d^2x .
$$
则 $G_h(J,K)$ 在所有有限阶空间中收敛至 $G(J,K)$。若 $J,K$ 紧支正高度，即[随机测度 (1)](../energy/measure.md)。一般情形由[分离影响 (3)](../information/pair.md)，写 $w_h(x)=\Gamma_\xi(A_h^x,H_*)$，有
$$
 |G_h(J-J_n,K)|\le C E[|J-J_n|\mid\xi]\ d(h)\int f(x)w_h(x)^2\,d^2x .
$$
末因子各有限阶范数一致有界，$H_*$ 可换为离开小窗的固定有界壳代表。由 Hölder 得所需延拓，也得 $G_h,G$ 对远读数的同上盖逼近一致连续。

对有限个远读数，记 $\mathbf u=(u_{J_i})$，$\psi$ 为在共同值域的紧长方体邻域上 $C^2$ 的实函数。则
$$
 L_f\psi(\mathbf u)=
       \sum_i \partial_i\psi(\mathbf u)L_f u_{J_i}
       -\sum_{i,j}\partial_{ij}\psi(\mathbf u)G(J_i,J_j).            \tag{3}
$$
这里需验证算子域。若全部读数紧支正高度，按[链式 (2)](../energy/chain.md)，$\psi(\mathbf u)\in\operatorname{Dom}A$，$A$ 为总法向生成元。$\mathcal D$ 是 $A$ 的核，且在此域 $0\le L_f\le\|f\|_\infty A$ 按型成立。因此 $\psi(\mathbf u)$ 在 $L_f$ 的闭型域。对测试 $u_H\in\mathcal D$，以 $\psi$ 和 $u_H\partial_i\psi$ 分别使用[链式 (1)](../energy/chain.md)，得 (3) 的弱等式。右边在二阶空间，$\mathcal D$ 依定义为型核，故 $\psi(\mathbf u)\in\operatorname{Dom}L_f$ 且 (3) 成立。一般远读数按 (2) 和 $G$ 的连续性传递，乘子一致有界，故由闭图得证。

## 先平方再取对数

取[单次重采样 (1)](sample.md)的 $J_\zeta,v_\zeta$。由 (2) 和单次重采样用于 $T_{33}(f,t)$，
$$
         L_f v_\zeta=v_\zeta(Z_f-Z_f').
                                                                    \tag{4}
$$
这是在 $L^2(d\pi\,d\zeta)$ 的等式。对每个固定小高度，选完全在大半盒内部的壳，$\Gamma_\xi(T_{33}(f,t),J_\zeta)=v_\zeta(U_f(t)'-U_f(t))$。差中可先去掉 $\Pi U_f(t)$，再按 $Z_f$ 的二阶极限和 $\xi_\zeta$ 的有界相对密度传递。按同一式，
$$
                B_h(J_\zeta;x)=v_\zeta(Y_h'(x)-Y_h(x)).
                                                                    \tag{5}
$$

置 $R=\int v_\zeta^2\,d\zeta=1/r$。定义
$$
 \begin{aligned}
 D_h&=\int G_h(J_\zeta,J_\zeta)\,d\zeta,\\
 E_h&=4\iint v_\zeta v_\eta G_h(J_\zeta,J_\eta)\,d\zeta\,d\eta .
 \end{aligned}
$$
记其各有限阶极限为 $D,E_*$。由 (3)，$R,\log R,(\log R)^2$ 均在 $\operatorname{Dom}L_f$，且
$$
 \begin{aligned}
    L_f R&=2\int v_\zeta L_f v_\zeta\,d\zeta-2D,\\
    L_f\phi(R)&=\phi'(R)L_f R-\phi''(R) E_* ,
                 \qquad \phi=\log,\ (\log)^2 .                    \tag{6}
 \end{aligned}
$$
具体可将 $\zeta\mapsto J_\zeta$ 先取有限二幂分割的格均值，仍是同一区域、同样上下盖的远读数。$J_\zeta$ 的这些近似在联合律下各有限阶收敛。对 $L_f v_\zeta$ 按 (2) 固定 $t$ 再送 $t\downarrow0$ 得二阶收敛，对 $G_h$ 按前述 Hölder 估计一致传递。有限和时 (6) 即 (3) 对 $\phi(\sum_i p_i u_{J_i}^2)$ 的直接求导，所有内和保有固定正下盖。闭图给出积分版。

最后用 (4) 与 $\int v_\zeta^2 Z_f'\,d\zeta=R\Pi Z_f=0$ 得 $\int v_\zeta L_f v_\zeta\,d\zeta=R Z_f$。对 (5) 用同一换元，
$$
 \begin{aligned}
     D_h&=R(I_{f,h}+\Pi I_{f,h}),\\
     E_h&=4 R^2 I_{f,h}.
 \end{aligned}
$$
首式是将条件平方差按条件均值展开，次式是先平均后平方。因此 $I_{f,h}\to E_*/(4R^2)$ 于各有限阶空间。代入 (6)，
$$
 L_f\log R=2Z_f-2(I_f+\Pi I_f)+4 I_f,\qquad
 \gamma_f(\log R)=4I_f .
$$
取 $S=-\log R$ 即 (1)。

## 与双法向核核对

取非负光滑 $g$ 紧支在 $B$ 内，$Q=E[\cdot\mid b,o]$，$\widehat Z_g=\lim_{s\downarrow0}(1-Q)U_g(s)$。由[真空外部 (8)](../../20261211-ising-c4-03-even-channel/plane/vacuum.md)，$L_f\widehat Z_g=-C(f,g)$，其中 $C=C_{33}$。于是[双法向配对 (1)](../information/pair.md)和 (1) 给
$$
 \boxed{\quad
   \langle \widehat Z_g,Z_f+(1-\Pi)I_f\rangle
      = \iint f(x)g(y)j_X^\circ(|x-y|)\,d^2x\,d^2y .
 \quad}                                                            \tag{7}
$$
这里只对两种不同的外投影作配对。若直接换成两份完整的真空法向应力，会漏掉先删远面再投影的贡献。特别 (7) 并未给[轨道平均 (2)](../average.md)所需的全高度符号。
