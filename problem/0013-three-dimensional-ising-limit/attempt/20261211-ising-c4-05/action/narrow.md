# 推进后收缩纵条中的真实能量

**ising-05，条件证明。** 用[真空势 (1)–(8)](../boost/potential.md)、[推进弱式 (1)–(7)](../boost/limit.md)、[双楔表示与强极限 (1)–(8)](../boost/strong.md)、t16x [零时半面与楔对偶 (1)](../../20261211-ising-kac-fold/modular/wedge.md)、t16w [远面资料 (3)](../../20261211-conformal-locality/choice/comparison/remote.md)、[点插入 (1)–(2)](../../20261211-conformal-locality/local/point.md)及其输入。固定任一实际磁切线。$x$ 为面内纵坐标，$y$ 为横坐标，$\tau=\sqrt2\epsilon$。以下取任意
$$
        r=r_\epsilon\downarrow0,\qquad \tau/r^2\longrightarrow0 .
$$

## 结论

记 $J_\epsilon=I B_\epsilon^*$，$I=D A^{-1/2}$ 在真空上补零。对每个固定 Hilbert 向量 $\psi$，
$$
 \boxed{\qquad
      \|\mathbf1_{\{|x|>r\}}J_\epsilon\psi\|\longrightarrow0 .
 \qquad}                                                            \tag{1}
$$
因此对 $u_\epsilon=B_\epsilon^*\psi$，当 $\psi\in\operatorname{Dom}\sqrt A$ 时，
$$
       \tau E_\pi\!\int_{|x|>r}|D_{x,y} u_\epsilon|^2 M(dx\,dy)
                                             \longrightarrow0 .     \tag{2}
$$
任意 $g\in C_b(\mathbb R)$、有界 Borel 权 $f_\epsilon$ 若一致有界，且对每个固定 $L$ 有
$$
        \sup_{|x|\le r,\ |y|\le L}|f_\epsilon(x,y)-g(y)|
                                               \longrightarrow0 ,
$$
则有 $B_\epsilon Q_{f_\epsilon}B_\epsilon^*\to G_g$ 强收敛。特别对 $f_\epsilon(x,y)=\chi(x/r_\epsilon)g(y)$，有界 $\chi$ 在零连续即可，极限为 $\chi(0)G_g$。最后一种情形在 (1) 取更小的 $r$，例如 $\sqrt{r_\epsilon\sqrt\tau}$。

## 双楔向量给出的单侧上盖

先取[推进强极限稿双楔节](../boost/strong.md)的图稠密向量 $\psi=J\Omega=C\Omega$。$J,C$ 分别是右、左楔的有界平移光滑算子，不要求 Hermitian。$u_\epsilon$ 仍可用左右楔算子表示，范数分别为 $\|J\|,\|C\|$，因推进保持该对楔。记 $P_\pm$ 为给出零时面上 $\pm x>0$ 处磁迹的条件期望，则
$$
       \|P_\pm |u_\epsilon|^2\|_\infty\le C_\psi .                   \tag{3}
$$
例如任一非负的右半面有界乘子 $F$ 与 $B_\epsilon^* C B_\epsilon$ 交换，故
$\langle u_\epsilon,F u_\epsilon\rangle\le\|C\|^2 E_\pi F$。
另一侧交换 $J,C$。这不要求 $u_\epsilon$ 本身一致有界或有统一四次矩。

令 $f(x,y)=\chi(x/r)g(y)$，$\chi,g$ 为固定实光滑紧支窗，$\chi$ 在零附近恒定。主估计是
$$
 \boxed{\qquad
            \tau\langle u_\epsilon,\mathcal U_f u_\epsilon\rangle
                       \longrightarrow0 .
 \qquad}                                                            \tag{4}
$$
按[势稿 (8)](../boost/potential.md)，计算每个 $q=\partial_i\partial_j f$ 的
$\tau\int_0^\infty h\langle u_\epsilon,U_{ij}(q,h)u_\epsilon\rangle dh$。
若 $q=\partial_y^2 f$，则 $\|q\|_1\le C r,\ \|q\|_2\le C \sqrt r$，势稿在单位处分段即给 $O_\psi(\tau r+\sqrt r)$，因为 $\mathcal E(u_\epsilon)\le C_\psi/\tau$。

其余 $q$ 支在 $c r\le|x|\le C r$，分为正、负两块。逐块仍记为 $q$，有 $\|q\|_1\le C/r$、$\|q\|_2\le C r^{-3/2}$。取 $l=\tau^2$，$d=c_0 r$，$c_0>0$ 充分小。$0<h<l$ 的贡献由势稿 (7) 至多
$$
       C_\psi r^{-3/2}\big(l+\sqrt{\tau l}\big)=o(1).
$$
$h>d$ 的部分用点壳 $C h^{-3}\|q\|_1$，积分后至多 $C_\psi\tau/r^2$。

在 $l\le h\le d$，$P$ 为给出 $q$ 同侧的半面投影，则
$$
 \begin{aligned}
       \|U_{ij}(q,h)\|_2&\le C h^{-2}\|q\|_2,\\
       \|(1-P)U_{ij}(q,h)\|_\infty
           &\le C h^{-3}(h/r)^p\|q\|_1,\qquad p>1 .
 \end{aligned}                                                       \tag{5}
$$
第一式按真实面反射与条件独立，其平方为两点应力在相隔 $2h$ 的面上与 $q\otimes q$ 的配对。对应力各取与互距成固定小比例的壳，得卷积核上盖 $C(h+|z|)^{-6}$，一次范数为 $O(h^{-4})$。允许用大于 $h$ 的壳，因为反射合并后只需分离两点配对。第二式以每个源的水平位置为心先仅给半宽 $c_1r$ 的面片，片仍在同侧。给定底面外部改变，$O(h)$ 的有界壳读数预测只变其上确界乘 $C(h/r)^p$，由[远面资料 (3)](../../20261211-conformal-locality/choice/comparison/remote.md)的点壳证明，适用于所有分量。再给同侧半面只会使残差上确界至多多一个二。积分给 (5)。

由 (3)，$P U_{ij}(q,h)$ 的配对绝对值至多 $C_\psi\|U_{ij}(q,h)\|_2$，另一项直接用上确界。故中段贡献至多
$$
       C_\psi\left(\tau r^{-3/2}\log(d/l)
              +\tau r^{-1-p}\int_l^d h^{p-2}dh\right)
          \le C'_\psi\left(\tau r^{-3/2}\log(1/\tau)+\tau/r^2\right)
             \longrightarrow0 .
$$
这证明 (4)。第二项使用 $p>1$，而第一项即使在 $r=\sqrt\tau$ 时也趋零。

## 收缩实时间积分和真实梯度

将[推进强极限稿 (4)](../boost/strong.md)的正、负硬切片换为 $\chi(\tau v/r)$。只需在固定足够高阶图对偶中取极限。记 $\lambda=\tau/r$，$w=b-\epsilon^2 a$。正段变换 $\int_0^\infty\chi(\lambda v)e^{iwv}dv$ 的绝对值受 $C/(\lambda+|w|)$ 控制，整段亦然。$\lambda\to0$ 且 $\lambda\ge\epsilon$，所以与[弱极限稿 (7)](../boost/limit.md)完全相同的高阶对偶上盖适用。对 $b>0$，整段变换趋零，正段趋 $i\chi(0)/b$。因而正段真空像趋于 $\chi(0)Z_v$，整段真空像趋零。用双楔向量分解，所得极限正是原固定窗的极限 $\chi(0)\langle\psi,H_g\psi\rangle$。这里没有对随 $\epsilon$ 变窄的窗套用原稿固定窗的低阶误差常数。

合 (4) 得
$$
       \tau\langle u_\epsilon,L_f u_\epsilon\rangle
                   \longrightarrow\chi(0)\langle\psi,bG_g\psi\rangle .
                                                                    \tag{6}
$$
左侧由位置型及 $\tau B_\epsilon A B_\epsilon^*=E_\epsilon$ 在 $\operatorname{Dom}\sqrt A$ 中有共同上盖，按图稠密传到全部该域。取 $0\le\chi\le1$ 支在 $[-1,1]$，原点附近为一。令 $0\le g\le1$ 的紧支窗递增至一。总量极限是 $\langle\psi,b\psi\rangle$，故得 (2)。

因 $\sqrt\tau D B_\epsilon^*\psi=J_\epsilon\sqrt{E_\epsilon}\psi$ 且 $\sqrt{E_\epsilon}\psi\to\sqrt b\psi$，(2) 先给 (1) 于 $\sqrt b\,\operatorname{Dom}\sqrt A$，再用其在真空外稠密和一贯收缩得全空间版。变化位置权的声称按
$$
     \|J_\epsilon^*(f_\epsilon-g)J_\epsilon\psi\|
                             \le\|(f_\epsilon-g)J_\epsilon\psi\|
$$
以及 (1)、原固定窗的横向紧性和强极限即得。
