# 同向角窗的真空收缩和有限粒子内积

使用[角窗估计](arc.md)及[伸缩换元 (3)](boost.md)的候选前提。本页在一枚固定实际切线 $X$ 中选源，随 $\delta\downarrow0$ 改变目标为 $Y_\delta=\sigma_{\log\delta}X$。不要求不变平均或任一条切线自身伸缩协变。源向量可以取任意翻号。只用[完整空间无零壳](energy.md)和通常的 Poincaré 表示。以下每一组取一致的 $v>0$，或一致取 $v<0$；没有将两种符号相混合。

## 单波的坐标

用[正质量标架](../global/angle.md)的逐纤维形式，质量谱不预设为 Lebesgue 测度。去掉真空后按 $(s,k)$ 作分解，
$$
 \mathcal H_X^\circ=
     L^2\left(\frac{ds\,dk}{2s};\mathcal K_X\right),\qquad
  b=(M^2+k^2)/(2s).
$$
这是 $s>0$ 上的 Weyl 表示，或在每个正质量轨道选择适配 $s$ 的 Lorentz 截面。$M$ 在重数 $\mathcal K_X$ 上非负且单射。源端 $W_\delta$ 表[推进 (3)](boost.md)的相似换元和沿第一轴的推进合成的酉，此处伸缩倍率是 $\delta$，推进 $\Lambda_\delta$ 把 $(u,v,y)$ 送成 $(\delta u,v/\delta,y)$。整体在位置上为 $(u,v/\delta^2,y/\delta)$。在动量上为 $(s,\delta^2 b,\delta k)$。这与[角窗稿](arc.md)的 $W_\delta$ 完全同向。将 $Y_\delta$ 的重数识别回 $\mathcal K_X$ 后，目标的质量算子就是 $\delta M$，动量系数为 $\delta^{-1/2}$，这里只改一个实变量 $k$。实空间旋转和推进用原来同一个静止系旋转表示，整周恒等。

角窗稿的 $B$ 取固定源上的有界局域算子，空间旋转记为 $R_\theta$，另一端的 $\alpha_x$ 在 $Y_\delta$ 上作用。取 $B,B^*$ 的真空向量能量光滑，例如先作小平移卷积。$F_\delta(g)$ 仍为降能算子，$F_\delta(g)^*$ 升能。用 $r,\varphi$ 为目标空间动量的极坐标，以动量方向的标架读取。令 $\mathcal J_\delta$ 为从去真空目标到
$$
        \mathfrak h=L^2(dr\,d\varphi/2;\mathcal K_X)
$$
的酉，由上述重数识别再乘 $\sqrt{r/(r^2+\delta^2 M^2)^{1/2}}$ 得到。则
$$
       \mathcal J_\delta F_\delta(g)^*\Omega_\delta
            \longrightarrow
        \eta(r,\varphi)=\frac{g(\varphi)a(r,r\omega_\varphi)}{r}
                          \int\psi(\sqrt2r,k)\,dk,                 \tag{1}
$$
$\psi$ 为 $B^*\Omega_X$ 的去真空部分，$a(p)=\overline{\widehat h(-p)}$。证明与[角窗 (3)](arc.md)相同，$\delta^{-1/2}$ 代替 $\delta^{-1}$ 并在坐标酉中少乘 $\sqrt\delta$。先取 $M$ 在固定离零紧带的简单截面和有限转动权，再用该稿的能量带上盖稠密逼近。只需 $g$ 有界光滑，所得波形的复张成已在 $\mathfrak h$ 稠密。目标上固定平移及空间旋转在此坐标中强趋于标量零壳表示，直接用 $E_\delta=\sqrt{r^2+\delta^2M^2}\to r$ 和旋转标架得到。没有将目标中的正质量改成实际的零质量本征值。

## 湮灭一个角波

任取两套上述数据 $i,j$，用 $F_i,F_j$ 略去 $\delta$，则
$$
    \|F_iF_j^*\Omega_\delta
            -\langle\eta_i,\eta_j\rangle\Omega_\delta\|\to0 .       \tag{2}
$$
因 $F_i\Omega_\delta=0$，只需计算交换子。它在真空上的投影由 (1) 即得。另一个分量有下述直接证明，不要求异角或能带有间隔。

对两角 $\theta,\phi$ 取 $\phi=\theta+\delta\lambda$，$|\lambda|\le\pi/\delta$，抵消两个角窗的 $\delta^{-1/2}$ 系数。每一项在提出 $R_\theta W_\delta$ 后，源端的第一份算子为
$$
       C_{i,\theta,\delta}^{\,0}
         =\int h_i(x)\alpha^X_{P_\delta R_{-\theta}x}(B_i)\,d^3x,
         \qquad P_\delta(u,v,y)=(u,\delta^2 v,\delta y).
$$
第二份为 $C_{j,\phi,\delta}^{\,0}$ 在源端经
$\Lambda_\delta^{-1}R_{\delta\lambda}\Lambda_\delta$ 共轭，再取伴随。对固定 $\theta,\lambda$，两份算子强星收敛。第一份的位移变成仅沿 $u$，第二份还多一个零旋转。确实共轭中涉及的放大系数至多为 $\sin(\delta\lambda)/\delta$ 和 $(1-\cos(\delta\lambda))/\delta^2$，均有有限极限。故相应的去真空交换子向量乘角权后在源端强收敛到某个 $w(\theta,\lambda)\perp\Omega_X$。按[角窗 (2)](arc.md)，范数由 $C_N(1+|\lambda|)^{-N}$ 上盖。补零至所有 $\lambda$，用 Bochner 支配收敛再积 $\lambda$，所求分量为
$$
               \int_0^{2\pi} R_\theta W_\delta w(\theta)\,d\theta
                                  +o_{\mathcal H_{Y_\delta}}(1).
$$
对几乎每一对相异 $\theta,\theta'$，两份被积向量的内积趋零。固定源上 $s>0$，换元后 $\mathbf p=((s-\delta^2 b)/\sqrt2,\delta k)$ 的方向集中在第一轴，用谱定理即可。旋转后可对两份向量取互不相交的固定角区。再对两角用支配收敛，得到所求范数趋零。这比只按能量差判断弱极限多用了角度压缩。

## 交换子可以穿过其余波

用上标 $\sharp$ 表原算子或其伴随。任意固定三套数据有
$$
           \|[F_i^\sharp,[F_j^\sharp,F_l^\sharp]]\|
                                          \le C\sqrt\delta .       \tag{3}
$$
确实在三角积分内，把三对弧距的最大值记为 $d_*$。若内对距离达 $d_*/2$，直接用角窗 (2)；否则外角到两个内角的距离均至少 $d_*/2$，用 Jacobi 交换至内层。两种情形的上盖都是 $C_N(1+d_*/\delta)^{-N}$。在两个相对角上积分只付 $O(\delta^2)$，而前因子是 $\delta^{-3/2}$。角权取有界，不要求此算子界对整个 $L^2$ 单位球一致。

同理，$[F_i^*,F_j^*]\Omega_\delta\to0$ 于范数。证明如 (2)，仅以两份升能算子作交换，真空投影由能带为零。故有限个升能的词在真空上换序的误差趋零。更一般地，将一个降能 $F_i$ 从左向右交换到最右，每份交换子再用 (3) 移至最右，并在真空上按 (2) 换成标量。全部误差都在固定有界能带内，因为每个因子的转移带固定，有限次乘积传误差只需[角窗 (1)](arc.md) 的能带界。于是
$$
       F_i F_{j_1}^*\cdots F_{j_n}^*\Omega_\delta
       =\sum_{\ell=1}^n\langle\eta_i,\eta_{j_\ell}\rangle
           \prod_{a\ne\ell} F_{j_a}^*\Omega_\delta +o(1).           \tag{4}
$$
所以所有升能词在真空上的 Gram 矩阵收敛到对称 Fock 空间 $\Gamma_s(\mathfrak h)$ 上相应产生词的 Gram 矩阵。特别对任意固定两波，
$$
      \|F_i^*F_j^*\Omega_\delta\|^2
        \to\|\eta_i\|^2\|\eta_j\|^2+|\langle\eta_i,\eta_j\rangle|^2 .
$$
由此可按范数在极限中替换同一单波的不同制备方案。不需要两角分离，但需要所有制备都在同一 $v$ 符号。

## 弱极限

取 $\delta_j\downarrow0$ 使 $Y_{\delta_j}\to Y$。按[跨纤维](kernel.md) 的面柱测试读弱收敛。每个 $v$ 符号取可数稠密波表，沿同一子列使有限升能词都有弱极限。由 Gram 公式，每个符号分别得到压缩
$$
                J_\pm:\Gamma_s(\mathfrak h)\longrightarrow
                             \mathcal H_Y,\qquad J_\pm 1=\Omega_Y .
$$
利用稠密逼近和 (4)，其余固定制备也有相应弱极限。平移、空间旋转均可传给 $J_\pm$。例如固定目标平移后 $h_i$ 只需平移同一位移，支撑谱仍不变，(1) 右侧多乘壳上的相位；[单纤维稿首节](fiber.md) 给目标固定变换对强收敛测试的强收敛，故可传弱极限。单粒子上 $J_\pm=0$，因为 (1) 的平移谱在极限支于非真空零质量壳，$Y$ 上并无该谱。两粒子上未证明它们非零、相同或等距。即使两粒子范数极限非零，也可能弱逃逸。
