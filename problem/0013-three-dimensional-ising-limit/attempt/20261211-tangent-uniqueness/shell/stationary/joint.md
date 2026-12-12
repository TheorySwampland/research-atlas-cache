# 双楔测试同时逼近两根光动量与二次位置

沿用[双楔图核 (1)–(3)][core]和 02 [几何热核 (1)][heat]、[内部传播][threshold]及所列候选输入。固定一枚实际切线，去掉真空。光坐标为 $u=(t-x)/\sqrt2,\ v=(t+x)/\sqrt2$，相位为 $au+bv-ky$。用
$$
   2ab=M^2+k^2,\qquad \mathcal H=L^2(db\,dk/b;\mathcal K),
   \qquad Q=b(Y^2+\Lambda^2),\quad Y=i\partial_k,\quad J=-i b\partial_b .
$$
$M$ 与 $\Lambda$ 是内部质量及长度，不预设对易。$U_\epsilon=e^{i\eta J}$，$\epsilon=e^{-\eta}$。真面二次位置型为 $C=D^*|\,\cdot\,|^2D$，置 $C_\epsilon=\sqrt2\epsilon\, U_\epsilon C U_\epsilon^*$。$\mathcal D$ 取[图核稿][core]的双楔 Gaussian 测试复线性张成。先取紧局域于右楔内的有界自伴算子，以小紧支光滑 Poincaré 群核磨光，取真空向量，沿推进作任意正宽度的实 Gaussian 卷积。各向量可减去真空分量。

## 同时逼近

在下列两个空间各自的和图范数中，$\mathcal D$ 都稠密，
$$
  \boxed{\begin{aligned}
      &\operatorname{Dom}J\cap\operatorname{Dom}\sqrt Q
                      \cap\operatorname{Dom}\sqrt{a+b},\\
      &\operatorname{Dom}\sqrt Q\cap\operatorname{Dom}\sqrt a .
  \end{aligned}}                                                     \tag{1}
$$
也允许第二行再加 $\sqrt b$ 图。第一行是[原图核 (1)][core]增加 $\sqrt a$。在 $\mathcal D$ 的每个固定向量 $\phi$ 上 $C_\epsilon[\phi]\to Q[\phi]$，见 05 [二次尾 (1)][tail]。这里 $Q[\phi]=\|\sqrt Q\phi\|^2$。后续使用时先让 $\epsilon\downarrow0$，再改善对目标向量的逼近。

## 一侧的真实平移

取 $\rho\ge0$ 为实光滑概率密度，紧支于 $(-2,-1)$，$h(z)=\int\rho(s)e^{isz}ds$。在 $u<0,\ v>0$ 的右楔，令
$$
                R_\delta=h(\delta a),\qquad 0<\delta\le1 .
$$
它将紧局域于右楔内的群光滑自伴测试的真空向量送到同类向量。确实这是沿 $u$ 负向的紧支实平移平均，楔内各紧集移动后仍紧含于该楔。平移平均同先前的群磨光合并给光滑紧支群核。若需保持小支撑，可将平移平均按紧区间分片、先确定性平移再用小核，或在最后补一层任意窄的群卷积。使用分片时原小磨光核经固定平移的共轭仍光滑紧支，各个位置至楔边界有共同正余量。右楔若采用反方向坐标，只须换用相反方向的 $\rho$。

此算子有
$$
 \boxed{\begin{aligned}
   \|\sqrt a R_\delta\| &\le C\delta^{-1/2},\\
   \|[J,R_\delta]\| &\le C,\qquad [J,R_\delta]\to0\quad\text{强},\\
   \|\sqrt b\,[Y,R_\delta]\|+\|\sqrt b\,[\Lambda,R_\delta]\|
                                     &\le C\sqrt\delta .
 \end{aligned}}                                                     \tag{2}
$$
全部交换差先在相应图上理解。首行直接用 $h$ 快降。次行乘子为 $i\delta a\,h'(\delta a)$，故有界并强趋零。末行的 $Y$ 乘子是 $i\sqrt b\,\delta(k/b) h'(\delta a)$，由 $k^2\le2ab$ 即得。

对最后的 $\Lambda$，由 02 的内部传播，$\cos(sM)$ 在 $\Lambda$ 上传播至多 $|s|$。即当两段长度谱的距离大于 $|s|$ 时其间的块为零。特别
$$
                       \|[\Lambda,\cos(sM)]\|\le C|s|.
$$
确实将 $\Lambda$ 的非负半轴分成宽 $|s|$ 的半开段，只剩距离至多两格的块，在每个块两侧同时减去第一段的左端点，得块范数 $O(|s|)$，每条副对角以块范数上确界控制。先在有界谱段验证，闭性给出保图及一般交换差。$s=0$ 直接成立。固定 $b,k$，在偶函数
$$
           g_\tau(z)=h(z^2+\tau),\quad
           \tau=\delta k^2/(2b)\ge0
$$
上作余弦变换。其 Schwartz 半范数对 $\tau$ 一致有界，故余弦系数的绝对一次矩有共同上盖。代入 $z=\sqrt{\delta/(2b)}M$，所用交换差范数至多 $C\sqrt{\delta/b}$。乘回 $\sqrt b$ 得 (2)。特别 $R_\delta$ 在 $\sqrt Q$ 图上一致有界并趋于恒等，也在 $\sqrt b$、$\sqrt a$ 图上趋于恒等。

## 保持双楔测试

给定第一行目标 $\psi$，先用 $R_\delta\psi$ 逼近。固定 $\delta$，根据[图核 (1)][core]取 $\phi_n\in\mathcal D$ 在 $J,\sqrt Q,\sqrt b$ 共同图上逼近 $\psi$。按 (2)，$R_\delta\phi_n$ 在增加 $\sqrt a$ 后的共同图逼近 $R_\delta\psi$。

为说明 $R_\delta\phi_n$ 也在所求闭包中，先处理单个 Gaussian 卷积。它的原始右楔输入在 $J,\sqrt Q,\sqrt b$ 图上，由[图核 (2)][core]和群光滑性。实推进在此图上强连续，图算子范数至多 $Ce^{|s|/2}$，可将卷积用有限个紧局域右楔群光滑输入的和逼近。对有限和用 $R_\delta$，得到上节的同类输入，现有四份图界。再沿推进卷积一次宽度趋零的 Gaussian，进入 $\mathcal D$，按四份图范数同时收敛，因为 $\sqrt a$ 在实推进下也只乘一个指数因子。这种次序允许在真实平移以后重新得到双楔表示，无须沿一根光轴平移原来的双楔等式。

最后对 (1) 第二行，先限 $b$ 于紧正段，再以实推进紧支光滑卷积趋于恒等。前一步与 $Q,a$ 强对易，后一步在两图中强连续，并给 $J$ 图和 $\sqrt b$ 图，故归于第一行。有 $\sqrt b$ 时同理。

## 光向极限的变分

在去真空空间有
$$
 \boxed{\quad
   C_\epsilon + 2a\ \longrightarrow\ Q+2a
                       \qquad\text{按 Mosco 意义}.
 \quad}                                                              \tag{3}
$$
右端取非负闭型之和。左端先在 $\sqrt{a+b}$ 与真面二次位置的共同型域上取和，再取下半连续包络。无需预设去掉 $b$ 后原型域仍完备。对该包络证明弱下界，只须对原型域中的弱列证明。事实上可逐项选普通范数相差至多 $\epsilon$、原型值不超过包络加 $\epsilon$ 的元素。若采取未闭的原型为扩展实值泛函，下面的弱下界及恢复列仍同时成立。恢复列由 (1)、(1) 后的二次尾及对角选取立即得到。弱列 $\psi_\epsilon\rightharpoonup\psi$ 若左端一致有界，**未必**有共同 $\sqrt b$ 图。为取得下界，用真面水平动量截断。令 $P=(b-a)/\sqrt2$，$\chi$ 为紧支于 $[-2,2]$ 的实光滑截断，在 $[-1,1]$ 为一，$0\le\chi\le1$。置
$$
    Z_{\epsilon,L}
       =U_\epsilon\,\chi(\sqrt2\epsilon P/L)\,U_\epsilon^*\psi_\epsilon
       =\chi((b-\epsilon^2 a)/L)\psi_\epsilon ,\qquad L\ge1 .
$$
固定 $L$ 时弱趋 $\chi(b/L)\psi$，且
$$
   \langle Z_{\epsilon,L},(b+\epsilon^2a) Z_{\epsilon,L}\rangle
       \le 2L\|\psi_\epsilon\|^2+2\epsilon^2\langle\psi_\epsilon,a\psi_\epsilon\rangle .
$$
真面梯度的水平 Fourier 表示中，位置平方就是两份动量导数的平方和，见 07 [水平乘子 (2)][profile]。因此由乘积律
$$
  C_\epsilon[Z_{\epsilon,L}]^{1/2}
    \le C_\epsilon[\psi_\epsilon]^{1/2}
       +\frac{C\epsilon}{L}
        \left(2L\|\psi_\epsilon\|^2+
                      2\epsilon^2\langle\psi_\epsilon,a\psi_\epsilon\rangle\right)^{1/2}.
$$
确实导数项只在 $|b-\epsilon^2a|\le2L$ 支付，乘 $\sqrt2\epsilon$ 后的无位置梯度平方正是 $b+\epsilon^2 a$ 的积分。在原型域中每个固定 $\epsilon$ 的该梯度存在，毋须它一致有界。截断不增 $a$ 型。

此时 $Z_{\epsilon,L}$ 有固定 $L$ 的共同 $\sqrt{a+b}$ 界，可应用[图核 (3)][core]。沿达到下极限的子列，用 $a$ 的弱下半连续性，得到
$$
        (Q+2a)[\chi(b/L)\psi]\le
                     \liminf_{\epsilon\downarrow0}
                               (C_\epsilon+2a)[\psi_\epsilon].
$$
令 $L\to\infty$，由闭性得 (3)。同法还允许 $2a$ 换成 $c a+\eta b$，其中 $c>0,\eta\ge0$ 固定。该结论不含谱底收敛，变动的单位试探仍可能弱趋零。

[core]: ../ground/core.md
[heat]: ../../../20261211-ising-c4-02-entropy/heat.md
[threshold]: ../../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试
[tail]: ../../../20261211-ising-c4-05/energy/tail.md
[profile]: ../../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md
