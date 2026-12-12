# 推进后真面能量集中到平方根尺度以内

**ising-c4-05 子研究，Lacia 与主端的条件证明。** 用[双侧面片 (1)](spot.md)、本端[收缩纵条 (1)–(6)](../action/narrow.md)、[变窄位置权 (1)–(4)](../action/vary.md)、[大推进 (3)–(7)](../boost/limit.md)、[穿孔配对 (2)](commute.md)及其候选输入。本页固定一条实际切线。唯一新增的换限在真空乘法的中间高度段。

## 结论

$B_t$、$A$、$D$、$M$ 和 $b$ 取本端推进约定，$\tau=\sqrt2\,t$，$\lambda$ 为含中心的光面位置概率，$b_I=b\lambda(I)$。记
$$
               J_t=(D A^{-1/2}) B_t^*
$$
在真空上补零。对任意固定 $R\in(0,\infty)$ 和 $d=\sqrt t/R$，
$$
 \boxed{\begin{aligned}
      \|\mathbf1_{\{|x|>d\}}J_t\phi\|&\longrightarrow0
                                        &&(\phi\in\mathcal H),\\
      \tau E\!\int_{|x|>d}|D B_t^*\psi|^2 M(dx\,dy)&\longrightarrow0
                                        &&(\psi\in\operatorname{Dom}\sqrt A).
 \end{aligned}}                                                      \tag{1}
$$
故在 $\sqrt t$ 单位下，纵坐标按这些正测度趋于零。令 $f_t(x,y)=\chi(x/d)g(y)$，$\chi,g$ 有界 Lipschitz，$L_{f_t}=D^* f_t D$。则
$$
 \boxed{\qquad \tau B_t L_{f_t} B_t^*\psi
                  \longrightarrow \chi(0)\,H_g\psi
                   \quad\text{强收敛},\quad
                 H_g=b\int g(y)\lambda(dy),\quad
                 \psi\in\operatorname{Dom}A .\qquad}               \tag{2}
$$
若 $I$ 为固定有界开区间，$T_t=(-d,d)\times I$，$\Pi_{T_t}$ 给矩形外的真实面记录，另有
$$
       \boxed{\quad \|\Pi_{T_t}B_t^*\psi\|\longrightarrow0
                    \qquad(\psi\in\mathbf1_{\{b_I>0\}}\mathcal H).\quad}
                                                                    \tag{3}
$$
相同的 (1)–(3) 对 $d\downarrow0$、$\liminf d/\sqrt t>0$ 成立，先取较小固定倍窗再用正测度或条件投影的单调性。

## 中等高度的小片

先取[收缩纵条稿 (3)](../action/narrow.md#双楔向量给出的单侧上盖)的双楔稠密输入 $\psi$，令 $u=B_t^*\psi$。以 $U_{ij}(z,h)=E[T^E_{ij}(z,h)\mid\xi]$ 表真实面上的点预测。对 $0<\eta<1<K<\infty$，$C_*,D_*$ 固定，
$$
   \sup_{\substack{\eta d\le h\le Kd\\ |z_x|\le C_*d,\ |z_y|\le D_*}}
            h^3\,|\langle u,U_{ij}(z,h)u\rangle|
                                 \longrightarrow0 .                \tag{4}
$$
$U_{ij}$ 作为乘法使用。事实上 $h^3U_{ij}$ 有统一上确界且真空均值为零，由[点壳 (1)–(2)](../../20261211-conformal-locality/local/point.md)。先只给 $z$ 周围半宽 $Lh$ 的底片，$L$ 是任意充分大的固定数。与全底面预测的上确界误差至多 $C L^{-p}$，由[远面资料 (3)](../../20261211-conformal-locality/choice/comparison/remote.md)同一证明，取 $p>1$。替代后的函数有同一上盖与零均值，并只读[双侧面片](spot.md)中的一份记录，片心横坐标为 $z_y$，取 $D>C_*+LK$。因为 $d^2/t=R^{-2}$ 有界，按该稿 (1) 得其配对一致趋零。先送 $t\downarrow0$ 再送 $L\to\infty$ 便证 (4)。此处不让 $L$ 随 $t$ 增长。

## 真空乘法

对实光滑紧支 $\chi,g$，$\chi$ 在零附近恒定，证明
$$
                  \tau|\langle u,\mathcal U_{f_t}u\rangle|
                                  \longrightarrow0 .               \tag{5}
$$
按[真空势 (8)](../boost/potential.md)只需估计
$$
    \tau\int_0^\infty h\,\langle u,U_{ij}(q,h)u\rangle\,dh,
                \qquad q=\partial_i\partial_j f_t .
$$
其中 $U_{ij}(q,h)$ 是前节的点预测按 $q$ 作面面积积分。$q=\partial_y^2f_t$ 仍用[收缩纵条稿 (4) 的第一步](../action/narrow.md)，上盖为 $C_\psi(\tau d+\sqrt d)$。其余 $q$ 可拆成两枚单侧权，位于 $c_0d\le|x|\le C_*d$，且
$$
                       \|q\|_1\le C/d,\qquad \|q\|_2\le C d^{-3/2}.
$$
取 $\eta>0$ 充分小使 $h\le\eta d$ 时可用收缩纵条稿 (5)。$0<h<l=\tau^2$ 部分仍至多 $C_\psi d^{-3/2}(l+\sqrt{\tau l})=o(1)$。对 $l\le h\le\eta d$，同侧投影部分用该稿 (3) 及 (5) 的二次范数。另侧残差用上确界。得上盖
$$
 C_\psi\left[
      \tau d^{-3/2}\log(\eta d/l)+
       \tau d^{-1-p}\int_l^{\eta d} h^{p-2}\,dh\right]
                 \le o_{R,\eta}(1)+ C_\psi R^2\eta^{p-1}.
$$
对 $h>Kd$，点壳给上盖 $C_\psi\tau/(Kd^2)\le C_\psi' R^2/K$。对中间整段用 (4)，得
$$
    o_{R,\eta,K}(1)\,\tau\|q\|_1\int_{\eta d}^{K d} h^{-2}dh=o(1)
$$
因 $R,\eta,K$ 先固定。令 $\eta\downarrow0,K\to\infty$，证 (5)。正是 (4) 允许去掉原有的 $\tau/d^2\to0$ 条件。只用单侧上盖会在中间段留下常数量级的误差。

## 集中与投影

在实时间应力部分，沿[收缩纵条稿末节](../action/narrow.md#收缩实时间积分和真实梯度)使用双楔真空向量公式。其 Fourier 估计只需 $\tau/d\to0$、$d\le1$，此处仍成立。用 (5) 得
$$
     \tau\langle u,L_{f_t}u\rangle
                  \longrightarrow\chi(0)\langle\psi,H_g\psi\rangle .
$$
梯度型用 $f_t$ 上确界给共同的能量图上盖，故按双楔输入图稠密性传给任意 $\psi\in\operatorname{Dom}\sqrt A$。在纵窗取 $0\le\chi\le1$、支在 $(-1,1)$ 且中心值一，横窗同样非负有界于一并扩大至一。总质量为 $\langle\psi,(b+t^2a)\psi\rangle$。由正性得 (1) 次行，继而由 $\sqrt\tau D B_t^*\psi=J_t\sqrt{b+t^2a}\,\psi$ 及 $\sqrt b\,\operatorname{Dom}\sqrt A$ 在真空外稠密得首行。

对一般 Lipschitz $\chi,g$，先在 (1) 用任意小固定倍 $d$，得
$\|(f_t-\chi(0)g)J_t\phi\|\to0$。于是 $B_t Q_{f_t} B_t^*\to\chi(0)G_g$ 强收敛，$Q_f=(DA^{-1/2})^* f(DA^{-1/2})$。又 $\tau(1+\operatorname{Lip}f_t)\to0$，按[变权 (2)](../action/vary.md)得 (2)。同稿 (4) 的两位置收缩也可在此宽度使用，因为证明只需 (1) 首行在 $d/2$ 仍成立，跳尾另付 $O((\tau/d)^\sigma)$。

对紧支于 $I$ 的光滑 $g$，用支在 $(-1,1)$ 的纵窗，$\chi(0)=1$。按[穿孔配对 (2)](commute.md)，$\Pi_{T_t}L_{f_t}$ 在紧能带为零。故 (2) 对每枚紧能带输入给 $\|\Pi_{T_t}B_t^* H_g\psi\|\to0$。这些像的闭线性张成按[收窄窗稿末段](focus.md#强收敛)为 $\mathbf1_{\{b_I>0\}}\mathcal H$，由收缩性得 (3)。

**下一尺度。** 允许对一个可数稠密向量集和可数窗作对角选择，令 $R(t)\to\infty$ 足够慢并保留 (1)–(3)。对任意给定的 $d=t^\gamma,\ 1/2<\gamma<1$，仍缺 (4) 中的小量相对 $d^2/t$ 的控制，或者不按绝对值累加各片的有号抵消。
