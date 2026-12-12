# 后验平方对模型形变的导数可局部化

沿用[错配后验平方](square.md)的记号。下文先处理任一固定实数 $\delta$ 和模型 $P_s=e^{\delta s}X(e^s\cdot)$。令

$$
 U^\delta(a,b;s)=U(a,b e^{\delta s};s),\qquad
 V^\delta(a,b)=\left.\partial_s U^\delta(a,b;s)\right|_{s=0}.
$$

真振幅 $a$ 与模型振幅 $b$ 独立。此页只需 [配对稿 (1)](pair.md) 及平移不变、翻号偶和中心化，无须先假设 $H$ 外相容。假设上游同 [配对稿](pair.md)。不需[协方差单腿稿](leg.md)。

## 结论

$U^\delta$ 关于 $s$ 连续可微，对固定 $a,b>0$ 和任意紧 $s$ 区间，

$$
 \left|\partial_s U^\delta(ae^{-w},be^w;s)\right|
     \le C_{a,b,\delta} A e^{-(3-\epsilon/(3/2-\gamma))w},
                     \qquad w\ge0 ,                              \tag{1}
$$

常数可依紧区间，$\epsilon,\gamma$ 如 [平方稿 (8)](square.md)。若 $H$ 外相容，则

$$
 \boxed{\displaystyle
                 H(\Theta_X)=\int_0^\infty
                         V^\delta(ae^{-w},ae^w)\,dw .}             \tag{2}
$$

因此当 $H(\Theta_X)\ne0$ 时，在每个固定 $\delta$ 下有某个 $w>0$ 使单个后验平方响应的模型伸缩导数非零。接着在[协方差表示](virial.md)用 $\delta=3/2$ 把该导数换成空间积分。

## 固定域

$Q$ 为单位立方，$f$ 为支在其内的光滑实窗，$\int f=1$。$D_R$ 为同心半宽 $2R$ 的大盒。$B_R$ 是给定模型在 $D_R$ 上的报告得分，$S_R=\partial_s\log p^R$ 为同一模型的参数得分，输入总是 $Y=W+aX$。记 $\mathbf D$ 为对白噪坐标的 Gaussian 导数，$\delta_W$ 为其在**真噪声 $W$** 上的伴随。先在给定 $X$ 后对 $W$ 操作。

$$
  \partial_s H\int f B_R^2
       =2 H\left(\int f B_R\,\mathbf D S_R\right)
       =2 H\left(S_R\ \delta_W(fB_R)\right).                     \tag{3}
$$

固定 $R$ 时，对模型密度与参数导数的混沌级数各作一次 Gaussian 导数，每阶只额外付 $\sqrt n$，t13t [局部微分][local] 首节的绝对收敛仍成立。用固定域的密度负矩，报告得分 $B_R$ 在固定 $L^p(Y;L^2(D_R))$ 下可微，导数为 $\mathbf D S_R$。对模型密度再加一阶导数亦可。$W$ 和输入坐标的 Gaussian 导数在此计算相同。为说明这一点，可先用有限个报告坐标的光滑柱函数逼近上述分子、分母及其坐标导数，将分母取正下截断，利用密度正负矩及 Hölder 取极限。给定 $X$ 的平移未必为 Cameron–Martin 向量，这里只用联合律下求导算子的闭性，不把固定 $X$ 的全份报告与白噪声作等价测度比较。

若 $C_R=\mathbf D B_R$，则

$$
 \|\delta_W(fB_R)\|_2^2\le
         E\|fB_R\|_2^2+E\|fC_R\|_{\rm HS}^2 .
$$

这是有限维两次 Gaussian 分部积分和 Cauchy，再取极限。为获得与 $R$ 无关的上盖，注意 $\delta_W$ 可以只对 $Q$ 内坐标取伴随。因此右侧第二项也只取 $Q\times Q$。由 [报告估计][input] 和[协方差比较][kernel]，两项均有固定上盖。对于两个嵌套盒的差也同理，使用[协方差比较 (4)][kernel]及完整壳估计，得

$$
 \|\delta_W(fB_{R'})-\delta_W(fB_R)\|_2
                       \le C_{N,f}R^{-N},\qquad R\le R'\le2R .     \tag{4}
$$

此处 $\mathbf D$ 在 $Q$ 内，系数 $f$ 确定。所引协方差比较只需保持到两端小盒的模型不变，取两端均在 $Q$，模型形变换坐标和错配输入的证明同 [配对稿](pair.md)。这些上盖允许 $a$ 在 $[0,a_1]$，$b$ 在正紧区间，$s$ 在紧区间。

## 去掉远速度

在 (3) 中，$\delta_W(fB_R)$ 可与任何给定 $X$ 后不读 $W|_Q$ 的可积平方读数配对为零。令 $\Delta_Q S_R$ 为 $S_R$ 在实际输入上的值减去将 $Q$ 上输入换为独立纯噪后的值。因而右侧可将 $S_R$ 换成 $\Delta_Q S_R$。尽管 $H$ 有号，它所读的权只在 $X$ 上，所述消去仍成立。

[单胞稿 (2)–(3)][cell]的局部微分证明逐个速度片适用，故 $\Delta_Q S_R$ 在 $L^2$ 有统一上盖，相邻盒间的差为任意 $O_N(R^{-N})$。不要求平均所有顺序。固定掩膜、仅中心 $Q$ 换为纯噪时，使用同一完整观测壳即可。由 (4) 和 Cauchy，(3) 的右端在 $H$ 作用前有任意幂的一次矩余项，作用后仍有任意幂余项。故 (3) 在紧参数区间一致收敛，所得为 $\partial_s U^\delta$。若把 $s=0$ 时的速度 $v(x)=x$ 和乘数 $\delta$ 均在半宽 $R/2$ 外截断，截断函数用 $R$ 的尺度，所得极限不变。实际上速度支撑改动处距 $Q$ 有 $cR$ 距离，逐片使用同一 $\Delta_Q$ 界，足以吸收速度及盒体积的幂。对于常速平移和零乘数，上述结论也成立，完整平移的导数恒为零。

## 弱真信号的常数

在模型振幅一时，$0<\rho\le 1$，对任意 $0<\eta<1$ 有

$$
        |\partial_s U^\delta(\rho,1;s)|
                              \le C_{\eta} A\rho^{2-\eta}.         \tag{5}
$$

证明时先取 $D_R$ 的有号报告密度 $P_\rho^H$，相对于白噪参照 $\gamma_{D_R}$。按[平方稿 (6)](square.md)，取 $\rho_0=\min(1,1/\zeta(2R))$。若 $\rho\le \rho_0/4$，有

$$
     \|P_\rho^H\|_{4,\gamma}+\|\mathbf D P_\rho^H\|_{2,\gamma}
                        \le C A R^{6+\epsilon}\rho^2 .             \tag{6}
$$

由 $\rho_0$ 的二阶密度界，零、一次混沌为零，再支付 $3^{n/2}$ 的超压缩或 $\sqrt n$ 的导数因子即可。

固定域内在 (3) 第一式改用参照 $\gamma$ 的伴随 $\delta_\gamma$，而非在真 $W$ 上取伴随。得到

$$
       2E_\gamma S_R
             \left(P_\rho^H\delta_\gamma(fB_R)
                     -\langle\mathbf D P_\rho^H,fB_R\rangle\right).
$$

纯噪参照下 $\|\delta_\gamma(fB_R)\|_2+\|fB_R\|_{4;L^2(Q)}\le C_f$。$S_R$ 在纯噪参照的四次范数至多 $C R^4$，将仿射速度分割到 $O(R^3)$ 枚单位盒，逐个用 [局部微分][local] 的单项界即可。因此 (6) 给出绝对值上盖 $C A R^{10+\epsilon}\rho^2$。取 $R\asymp\rho^{-\nu}$，$0<\nu<\eta/(10+\epsilon)$，再用上一节一致的任意幂尾估计，即证 (5)。

## 回到整条积分路径

按[平方稿 (7)–(8)](square.md)换模型单位，新的真振幅为 $(a/b)e^{-2w}$。对 $\partial_s$ 的换算与对 $U^\delta$ 完全相同，换单位时 $r_w$ 只取决于 $b e^w$，额外的 $e^{\delta s}$ 留在新模型中。用 (5) 取 $\eta=1/2$ 即得 (1)。

若 $H$ 外相容，[配对稿 (3)](pair.md) 亦可将 $P_s$ 换为 $e^{\delta s}X(e^s\cdot)$。该稿证明中把单格仿射速度的乘数改为 $\delta$，列和消去不变，最后用 t13t [接触式 (4)][contact] 的分离部分即可。故对[平方稿 (1)](square.md) 的积分应用 (1) 的可微支配即为 (2)。

[local]: ../../20261211-conformal-locality/stress/local.md
[cell]: ../../20261211-conformal-locality/stress/cell.md
[contact]: ../../20261211-conformal-locality/stress/contact.md
[input]: ../information/input.md
[kernel]: ../information/kernel.md
