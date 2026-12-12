# 固定质量窗的左磁腿

Lacia。输入为[共同坐标 (1)–(4)](axis.md)、[负转移 (5)](negative.md)、[内段 (2)–(3)](interior.md)、[线段配对 (1)–(4)](../shellflux/bridge.md)，以及 02 [单磁真空腿 (1)–(3)][face]、[全自旋磁首项 (1)][uniform]及其候选前提。逐条实际切线。先在只移动左端的谱算子上计算，[总量稿](total.md)再算总法向动量。本页不需要把真实质量和光面剖面对易。

## 记号和配对

两横段 $I<J$，$f,j$ 分别在两段光滑紧支，$g$ 光滑紧支于 $I$，实值。$i$ 是开隙内的光滑紧支窗，$\gamma\in C_c^\infty(0,\infty)$。为方便可把各窗分小，留共同余量。取实窗，复情形按线性或反线性读。写
$$
 \begin{gathered}
   \eta=f\otimes j,\quad \eta_q(y,z)=e^{iqy}\eta(y,z),\qquad
   \xi_q=\gamma(b)i(Y)Z^{(e)},\quad
      Z^{(e)}=-J_\ell[F(eM)]/2,\quad e=q^{-2},\\
   H_+=H_{g(t)e^{iqt}},\qquad H_-=H_+^*,\qquad
   X_q=\sigma_{-\log q}X,\qquad r=z-y,\quad w=\ell/r .
 \end{gathered}
$$
$F$ 是线段配对稿 (3) 的稳定窗，$Z^{(e)}=Z$ 于 $\Lambda>C e$。$a_y,a_z$ 是分别推动两端 $u$ 的正荷，$a=a_y+a_z$。物理内积用 $db\,dY/(4\pi b)$，第二槽线性。$m\in C_c^\infty((0,\infty))$，定义
$$
 \mathcal A_U(m;b')=
       c_U\!\left(\mu_U(e^{-ix})J_U
                        \left[m\!\left(\frac{1+n^2}{2b'}\right)\right]\right).
$$
这是 02 单磁真空腿稿 (1)，$n$ 是单位切线 $U$ 上的单磁质量，$c_U$ 是全自旋首项泛函。写 $\mathcal L_X(r,\ell)=\Lambda_{X,a_0}(r,\ell)$，仅在开段用。则
$$
 \boxed{\begin{aligned}
 &\langle H_+\xi_q, m(a_y/q^2)\Psi_{\eta_q}\rangle\\
 &=\frac12\int\gamma(b)\frac{db}{4\pi}
         \int \eta(y,z)g(y)\int_0^r i(y+\ell)(1-w)
             \mathcal A_{X_q}(m;(1-w)b)
                     \mathcal L_X(r,\ell)\,d\ell\,dy\,dz+o(1).
 \end{aligned}}                                                     \tag{1}
$$
误差可取负幂。常数对固定支撑上有界的光滑族一致。式中 $b'$ 为左磁腿的纵动量，$b'/b=1-w$。不要求 $X_q$ 收敛。

## 只保留真正负转移

记 $\Xi_{f_q}=\phi(e^{iqy} f)\Omega$，$P_y=H_\theta$，$\theta$ 在 $I$ 邻域为一，在 $J$ 邻域为零。取 $\rho$ 为光滑紧支窗，在 $[0,2\sup\operatorname{supp}\gamma]$ 邻域为一。由共同坐标稿 (2) 交换两端，(1) 左侧为
$$
      \left\langle \phi(j)\xi_q,\
                   H_-\rho(P_y)m(a/q^2)\Xi_{f_q}\right\rangle .     \tag{2}
$$
因 $g$ 在 $J$ 恒零，左右用[磁点共轭](../shellflux/point.md)即可把 $H_+$ 过点。先在 $b$ 紧带上对两个实剖面分别求导，再用共同坐标稿的图上盖撤截断。输出 $b$ 离零且有上端，故没有真空项。第一槽只经磁点型解释，在任一固定的 $s\in(\beta/2,1/2)$ 下，用右槽 $\mathcal E_s$ 和足够多的 $1+b$ 权即可。$\xi_q$ 每个固定能量图至多多项式增长。

说明可以把右槽限制到
$$
 b'\in[c_1,c_2]\Subset(0,\infty),\quad Y'\in I^+,\quad
         0<c_3\le b'/b\le1-c_3,                                   \tag{3}
$$
其中 $I^+$ 是在开隙前截止的稍大横段，$Y'$ 是右槽外横坐标。各处使用光滑窗，误差任意次逆幂。

未作用 $H_-\rho(P_y)$ 的磁波在右槽为
$$
    \widehat f(k'-q)J_X
             \left[m\!\left(\frac{(k')^2+n^2}{2b'q^2}\right)\right] .
$$
$b'$ 充分小时 $|k'|<q/2$，故有任意次 $q$ 快降和额外 $h_X(C q\sqrt{b'})$，其中 $h_X(T)=\sqrt{K_X(1/T)/T}$。该因子在 $db'/b'$ 下的零端由正下幂支付。$\mathcal E_{1/2}$ 只多付 $Cq$，因 $a\le C q^2$。两乘子在 $b'$ 每带的半阶图上只付 $q,1+b'$ 的固定幂，由 $K_*^2=2ab'$ 及 $H_l=b'G_l$ 的平方梯度 $\le (b')^2\|l'\|_\infty^2$，无 $1/b'$ 损失。

对 $b'\ge c_1$，在普通范数可以把 $Y'$ 限于 $I^+$ 且 $\Lambda'$ 限于任一小固定正上端，付任意次 $(q\sqrt{b'})^{-1}$。为证该点，记 $L=q\sqrt{b'}$，把偶 Schwartz 窗 $m(t^2/2)$ 在余弦时间作 $|t^\vee|\lesssim1$ 和 $|t^\vee|\sim2^n$ 分割。每片作用为 $\cos(t^\vee K_*/L)$ 的积分。可先取真空磁点 $\Phi_X$ 的近似 $J_X F(\epsilon M)$，支在 $\Lambda'\le C\epsilon$。因 $K_*^2=M^2-\partial_{Y'}^2$，余弦群在 $Y'$ 有传播速度一，在 $\Lambda'$ 也有速度一，后者可用内部质量传播于每个 $k'$ 并加常势，或直接用共同平方梯度。故极限每片只留 $Y'$ 距 $\operatorname{supp} f$ 及 $\Lambda'$ 均 $\le C2^n/L$。按分片逆变换的快降和单磁谱上盖，任意固定 $K_*/L$ 次数下，远片范数为 $O_N(2^{-Nn}h_X(L))$。由此得所述普通范数。若 $b'$ 充分大，在留下的区域 $G_\theta\ge1/2$，$\rho(P_y)$ 恒零。以上尾在半阶图只需多项式上盖，故插值到 $s<1/2$ 仍付任意次快降，允许任何固定的外权。这里在图中只使用光滑 $Y'$ 窗，锐 $\Lambda'$ 窗只为普通范数估计。

在 $b'$ 有界且 $Y'\in I^+$ 时，右磁点 $z\in J$ 固定 $b(Y-z)$，故只需
$$
                  b'(Y'-z)=b(Y-z).
$$
由 $Y$ 在开隙内即得 (3)。如内段稿 (3)，可先把外窗及 $z$ 分成有限个小盒，每盒的右槽 $b'$ 上端与左槽 $b$ 下端严格分开，取在需要的区间恒一的光滑 $b'$ 窗 $\omega$。于此 $\rho(P_y)$ 恒一，可删。另取一个固定光滑剖面 $\alpha$，在 $J$ 为一，在 $Y$ 的支撑邻域为零。磁点还固定 $b-H_\alpha$，故左槽 $G_\alpha\ge 1-b'/b\ge c_3$。这在左槽要求 $\Lambda\ge c_4>0$，因为 $Y$ 与 $\operatorname{supp}\alpha$ 分离。按[四读数的移槽](capture.md#将四枚读数移到输出)可在左边先插光滑平台。于是将 (2) 第一槽中的 $e$ 改为**固定**充分小的 $e_0$ 不变。确实两份之差乘平台恰为零，平台保一次图。这一步在所有只用普通点型的尾估计之后进行。

## 换回单磁首项

写 $\xi_*=\gamma(b)i(Y)Z^{(e_0)}$。在上述每个小盒上，$\omega(b')\phi(j)\xi_*$ 属于 $\mathcal E_p$，其中
$$
                 \delta_+/2<p<(1-\beta)/2 .
$$
这是[严格负转移 (5)](negative.md)，转移窗取覆盖该差集的紧负平台。对 $b'$ 正紧带，02 单磁真空腿稿 (2) 可在这里加强为
$$
       H_-m(a/q^2)\Xi_{f_q}
          =b'g(Y')f(Y')\mathcal A_{X_q}(m;b')\Phi_X
                               +O(q^{-\epsilon_1})\quad
                               \text{于 }\mathcal E_{-p} .          \tag{4}
$$
确实该稿证明中，换 $k'/q$ 为一及横位置的误差在通常范数已是 $O(q^{-1+\delta_+})$。剩下的内部误差在质量 $\le L$ 的范数至多 $C(L/q)^\eta h_X(L)$，缩小余幂 $\eta$ 使 $\eta+\delta_+<2p$，即可从 $L=1$ 起二幂相加。输出低于一并入首段，$E^{-p}\le C(1+M)^{-2p}$。固定的 $Y'$ 窗保持这个负图。该证法不要求 $\phi(j)\xi_*$ 有任何更高图。

现在可代入裸磁腿。用 $b'(Y'-z)=b(Y-z)$ 把 $b'$ 乘子换到外参数，值为 $b(1-w)$，因为 $Y'=y$。具体在各盒上将两端乘子的差按 $b'(Y'-z)-b(Y-z)$ 提出，余系数为联合光滑窗，采用内段稿 (2)–(3) 的张量展开和群等式。$\mathcal A_{X_q}$ 的所需有限阶导数一致有界。再用同一公式去掉 $\omega$ 和负转移平台，还原为 $\Psi_\eta$ 与稳定迹波的配对。由于 $Y$ 在内段，可用线段配对 (1)–(3)，$Z^{(e_0)}$ 的系数为 $+1/2$。外测度 $db/(4\pi b)$ 中的 $b$ 正由 $b'$ 的第一因子抵消，得到 (1)。

[face]: ../../20261211-ising-c4-02-entropy/vertex/face.md
[uniform]: ../../20261211-ising-c4-02-entropy/glancing/uniform.md
