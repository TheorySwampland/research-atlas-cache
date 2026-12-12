# 离开横窗的真面梯度在推进后读出光面接触波

采用[双楔误差 (1)](boost.md)、05 [逆质量余项 (1)–(2)](../../../20261211-ising-c4-05/evolution/defect.md)、[应力标架 (1)、(4)](../../../20261211-ising-c4-05/evolution/frame.md)、[远环响应 (2)](../../../20261211-ising-c4-05/energy/profile.md)、t16w [线段配对 (1)–(4)](../../../20261211-conformal-locality/shellflux/bridge.md)、[剖面作用 (3) 前](../../../20261211-conformal-locality/shellflux/profile.md)及各自候选输入。固定一枚实际磁切线。以下 $\mathcal D$ 表 05 的逆质量余项作用在面窗上的向量值 Fourier 乘子，真面梯度为 $\nabla$。光向位置与推进按[本目录双楔稿](boost.md)的约定。

## 横向有固定间隔

写
$$
      R=(\sqrt2\epsilon)^{-1},\quad
      b=(E+n)/\sqrt2,\quad a=(E-n)/\sqrt2,\quad
      E=\sqrt{n^2+k^2+M^2}.
$$
时空相位为 $Es+nx-ky$，$M$ 为内部质量。取
$$
 \begin{gathered}
     f(x,y)=\chi(x)c(y),\qquad g_R(x,y)=h(Rx)g(y),\\
     h_+(v)=\int e^{ivx}h(x)dx,\qquad
     \widehat g(k)=\int e^{-iky}g(y)dy .
 \end{gathered}
$$
$\chi,c,g$ 实光滑紧支，$\chi$ 在零邻域恒为一，$c,g$ 支撑相离正距。$h_+$ 光滑紧支在 $v>0$。取任意固定的平移光滑左右楔双代表 $\psi$，令 $u_R=B_\epsilon^*\psi$。内积对第一槽共轭。则
$$
 \boxed{\quad
        \lim_{R\to\infty}\langle\nabla u_R,f\mathcal Dg_R\rangle
         =-2\langle\psi,b h_+(b)g(Y)G_c Z\rangle .
 \quad}                                                            \tag{1}
$$
右侧空间的测度为 $db/(4\pi b)$ 乘横向 $dY$ 及内部空间，$Z$ 是 t16w 线段配对稿的正长度接触波。约定 $G_c=\int c(Y+z)\mu(dz)$。因为 $g c=0$，$g(Y)G_c Z$ 是普通向量。式 (1) 所测的 $\mathcal Dg_R$ 没有质量截断。

## 只留大于纵窗宽度的高度

先在 $k$ 上将 $\widehat g$ 乘一枚平滑截断 $\gamma(k/\sqrt R)$，在 $[-1,1]$ 等于一，支在 $[-2,2]$，所得面窗记作 $g_R^0$。由余项稿 (2) 得
$\|\mathcal D(g_R-g_R^0)\|=O_N(R^{-N})$ 对所有固定 $N$。在实时间标量迹槽 $J_\ell$ 中，取向量
$$
 \begin{aligned}
      v_R(n,k)&=R^{-1}h_+(n/R)\widehat g(k)\gamma(k/\sqrt R)
                                    J_\ell[\Psi_R(E,l)],\\
      l&=\sqrt{n^2+k^2},\\
      \Psi_R(E,l)&=e^{-E/R}\left(\cosh(l/R)+(E/l)\sinh(l/R)\right).
 \end{aligned}
$$
槽及正号按 t16w 线段配对稿，即欧氏 $M^{-2}\Theta$。动量测度为 $dn/(4\pi E)\cdot dk/(2\pi)$ 配合 $J_\ell$ 的质量谱 $d\rho_0(M)$，也可由 [05 固定质量条带](../../../20261211-ising-c4-05/evolution/beam.md)取此标架。由
$$
     M^2\int_{1/R}^\infty e^{-tE} \frac{\sinh(tl)}{l}dt=\Psi_R(E,l)
$$
和应力标架 (1)，$\nabla v_R$ 是逆波的梯度积分在 $t\ge1/R$ 的部分。每个固定 $R$ 时在所用动量带上绝对收敛，依应力标架 (4) 后的 $t^{-5/4}$。有某个 $\kappa>0$ 使
$$
             \|f(\mathcal Dg_R-\nabla v_R)\|
                               \le C R^{-1-\kappa}.                 \tag{2}
$$

为证 (2)，记 $V(0,t)$ 为迹点单点梯度的零水平动量。其范数至多 $Ct^{-5/2}$。余项中 $t\ge1/R$ 的减项是
$-g_R^0(w)\int_{1/R}^\infty tV(0,t)dt$。积分至多 $C\sqrt R$，窗在 $f$ 支撑上对 $R$ 任意逆幂小。对 $0<t<1/R$ 令 $H_{R,t}$ 为在 $g_R^0$ 的动量上乘 $\sinh(tl)/(tl)$。按 05 余项的平移表示，在标记点 $w\in\operatorname{supp}f$，这一段精确为
$$
  \int_0^{1/R}\! t\,dt\int d^2z\
         [H_{R,t}(w+z)-g_R^0(w)]\, v_0(\Theta(z,t)).
                                                                    \tag{3}
$$
可先令 $t$ 除去零邻域，$v_0$ 是原点单点能量映射。下面的界允许在 (3) 中撤去该截断。

$H_{R,t}$ 一致有界。选 $d>0$ 小于横向间隔的四分之一。$|z|\le 2d$ 时，
$$
      |H_{R,t}(w+z)-g_R^0(w)|
         \le C_N R^{-N}(|z|+R^2t^2).
$$
确实对 $n/R$ 在固定紧带，把 $\sinh(tl)/(tl)$ 按 $k/R$ 在零展开。任意固定阶的截断都是横窗的常系数导数，换回原 $g$ 后在该区全零。Fourier 尾和余项用 $\widehat g$ 的迅降做到任意逆幂，亦可先取一阶位置导数。估计 $H_{R,t}-g_R^0$ 时用 $(\sinh(tl)/(tl)-1)/(Rt)^2$ 作同一展开，其各阶上盖在这里一致。由应力标架正则性证明中单点范数和远环估计，近部在 (3) 内按光滑环分割的费用至多
$$
      C_N R^{-N}\int_0^{1/R} t\big(t^{-3/2}+R^2t^2 t^{-5/2}\big)\,dt .
$$
具体地，$|z|\lesssim t$ 时单点范数至多 $Ct^{-9/2}$，半径 $s\gg t$ 的环上权上确界一时整环积分范数至多 $Ct^{\kappa-1}s^{-3/2-\kappa}$，权 $|z|$ 至多多一份 $Cs$。对 $|z|\ge d$ 的远部，后一项的无权上盖直接按环求和，得 $C_d t^{\kappa-1}$。再乘 $t$ 积到 $1/R$ 正好给 (2)。横纵坐标在各稿的 Fourier 符号可对照物理平移读取，(3) 按中心从 $w$ 指向源点 $w+z$。

## 去掉高质量余项

记 $\omega_R=R B_\epsilon v_R$。在推进后的 $b,k$ 表示中，
$$
 \begin{gathered}
       a=(k^2+M^2)/(2b),\quad n/R=b-\epsilon^2 a,\quad E/R=b+\epsilon^2 a,\\
       \omega_R=h_+(n/R)\widehat g(k)\gamma(k/\sqrt R)
                                      J_\ell[\Psi_R(E,l)] .
 \end{gathered}
$$
此处乘子中所有依质量的因子均在 $J_\ell$ 内取。标量槽无额外自旋相位。由 $n/R$ 的正紧支和质量累计至多线性，
$$
                         \|N_\epsilon^{1/2}\omega_R\|\le C\sqrt R .
                                                                    \tag{4}
$$
可直接回到 $dn/(4\pi E)$，$n\asymp R$，$l/R$ 有界，$(1+E/R)|\Psi_R|^2\le C e^{-E/R}$，质量积分至多 $C R$。又 $b$ 在 $\omega_R$ 的支撑上有固定正下界。对固定 $b,k,M$，系数趋于 $h_+(b)\widehat g(k)$，因为 $\Psi_R$ 趋于一。

由 (2) 和 $\|\nabla u_R\|\le C_\psi\sqrt R$，
$$
 \begin{aligned}
   \langle\nabla u_R,f\mathcal D g_R\rangle
        &=\langle R^{-1}B_\epsilon L_f B_\epsilon^*\psi,\omega_R\rangle
                                                     +o(1)\\
        &=\langle H_c\psi,\omega_R\rangle+o(1).
 \end{aligned}                                                      \tag{5}
$$
第二步是[双楔误差 (1)](boost.md)与 (4)。这里 $L_f$ 只需按型使用，$\omega_R$ 恰为能量图向量。故另一槽虽增长仍只花 $O_\psi(R^{-1/2}\log R)$。

令 $K_*=\sqrt{k^2+M^2}$。对任何 $1/2<s<1$，$\omega_R$ 在
$(1+b)^{-1}(1+K_*)^{-s}$ 加权的二次范数中趋于
$h_+(b)\widehat g(k)J_\ell1$。确实支撑 $b\ge c_*>0$，系数至多 $C|\widehat g(k)|$，加权后可对 $db/b,dk,d\rho_0$ 用支配收敛。另一方面 $(1+b)(1+K_*)^s H_c\psi$ 是普通向量，因为 $\psi$ 平移光滑，$G_c$ 保持 $K_*$ 一阶图并与 $b$ 对易。故 (5) 允许取此极限。最后可用 $J_\ell[H(eM)]$ 逼近 $J_\ell1$，$H$ 是紧支偶光滑窗的 Fourier 变换，$H(0)=1$。在 $g(Y)$ 支撑上 $c(Y)=0$，t16w 线段配对稿 (2)–(4) 直接给
$$
                g(Y)G_c J_\ell[H(eM)]\ \longrightarrow\
                                    -2g(Y)G_c Z
$$
于普通空间。这证明 (1)。

**边界。** (1) 只测双代表类中的固定输入。本文未证明能将两槽都换成无截断的逆波，也未断言从 (1) 有范数收敛。
