# 高频边界的非消失读数

沿用[任意有限谱宽](width.md)的实际切线、图及候选前提。这里 $R_\lambda$ 可随 $\lambda$ 各取任意一枚真实缩盘弱极限，或取[共同谱带投影](band.md)。用辅助 Fourier 半径 $b=2\sqrt\lambda$，而非 $\lambda$ 来表示带宽。

若该切线的二点不是幂，则给定任意固定 $L\ge0$，有
$$
      \liminf_{b\to\infty}
             \big\|(1-E_{(b+L)^2/4}^S)\Pi_t R_{b^2/4}\big\|>0 .     \tag{1}
$$
下盖可依赖切线和 $L$。会给出固定形状的时间轴测试，因而不要求对任意测试估计算子范数。这里是以同一切线上的门槛趋于无穷。另有[有限门槛](width.md)上的精确支撑判据，两者不需假定轨道上一致。

## 边界测试

取任意 $f,g\in C_c^\infty(\mathbb R)$，分别支在 $(-\infty,0)$ 与 $(L,\infty)$。对 $b$ 充分大，令
$$
 \begin{aligned}
  f_b(x)&=(2/\kappa)^{1/2} f(\kappa-b),\qquad \kappa=2\sqrt x,\\
  F_b(E)&=\mathcal A f_b(E),\qquad
  G_b(E)=\mathcal A g_b(E),\qquad v_b(E)=G_b(E)/S(E).
 \end{aligned}
$$
$g_b$ 用同一变换。令 $k\ge1$，$Y_b=m^{2k}F_b(E)$ 是完整单磁空间中的向量。由[局域波算子 (2)](width.md)及常权下 Hankel 酉性，
$$
       R_{b^2/4}Y_b=Y_b,\qquad E_{(b+L)^2/4}^S v_b=0.                \tag{2}
$$
后式使用 $v_b$ 在时间轴磁空间中的真实内积，$S$ 被分母消去。

写 $\check f(r)=(2\pi)^{-1/2}\int e^{ipr}f(p)\,dp$。则
$$
 \begin{split}
   &\sup_{b\gg1}\big(\|v_b\|+\|Y_b\|\big)<\infty ,\\
   &\lim_{b\to\infty}\langle v_b,Y_b\rangle
               =\int_{\mathbb R}\theta_k(r^2)
                                     \overline{\check g(r)}\check f(r)\,dr .
 \end{split}                                                        \tag{3}
$$
证明如下。$r>0$ 时，
$$
 \begin{split}
 \sqrt{2r} F_b(r^2)
    &=\int_0^\infty \sqrt{r\kappa}\,J_0(r\kappa) f(\kappa-b)\,d\kappa\\
    &=e^{i(br-\pi/4)}\check f(r)
               +e^{-i(br-\pi/4)}\check f(-r)+o(1)
 \end{split}
$$
由零阶 Bessel 的实轴渐近，逐 $r$ 成立。第一行绝对值有 $C_{N,f}(1+r)^{-N}$ 的一致上盖。事实上 $\sqrt x J_0(x)$ 在正轴有界，对 $r\ge1$ 再用 $-\partial_\kappa^2-\kappa^{-1}\partial_\kappa$ 在 $\kappa\,d\kappa$ 下反复分部，作用在 $\kappa^{-1/2} f(\kappa-b)$ 上的各项在支撑上均为 $O_{N,f}(b^{-1/2})$。$g$ 同理。因 $S(r^2)^{-1}\le C(1+r^{-(4\beta-2)})$，$4\beta-2<1$，且 $S$ 至多多项式增长，$m\le E$，范数界成立。配对正是
$$
        \int_0^\infty \theta_k(E)\overline{G_b(E)}F_b(E)\,dE .
$$
用 $E=r^2$ 展开后，两项交叉振荡由 Riemann–Lebesgue 引理消去，另外两项合成 (3)。

## 非幂情形

由[有限谱宽 (3)–(5)](width.md)，存在 $k\ge1$ 使 $\theta_k(r^2)$ 的 Fourier 支撑越出 $[-L,L]$。分布为偶，故可取上述 $g$ 使之与 $\overline g$ 配对非零。再取 $f$ 在零点左侧逼近单位点质量，即有固定一对 $f,g$ 使 (3) 右边非零。由 (2)
$$
  \|Y_b\|^2\langle v_b,R_{b^2/4}v_b\rangle
                       \ge|\langle v_b,Y_b\rangle|^2 .              \tag{4}
$$
于是连 $\liminf_{b\to\infty}\langle v_b,R_{b^2/4}v_b\rangle$ 也严格正。结合 (2) 和范数界得到 (1)。

反过来，若对某个固定 $L$，上述每一枚 $g$ 有各自的 $b\to\infty$ 子列使这一非负读数趋零，便给该切线二点幂。由 (3) 的连续性，$g$ 取可数稠密族已足够。若整场已伸缩固定，则[单磁反演](inversion.md)和[一枚缩盘](test.md)给真实 $R_{b^2/4}$ 在时间轴磁空间上压缩恰为 $E_{b^2/4}^S$，故全部读数恒为零。未证真实的子列消失，也没有从单独的二点幂推断全场固定。
