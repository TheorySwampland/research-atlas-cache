# 位置乘子在物理能带上的代价

固定任一实际切线，沿用[联合入域](domain.md)、[标记运动](motion.md)和[小时条件矩 (1)、(6)](../path/clock.md)。上游保持候选状态。物理空间为 $L^2(\pi)$，$P_t=e^{-tA}$，$D^*D=A$。标记空间 $\mathscr E=L^2(\mu)$，$\mu=\pi M$，$M=M^H$ 用正高度磁窗 $H$ 为参考，$K$ 的型 $\mathfrak h$ 和域 $\mathscr V$ 取自 07 [联合闭型 (1)–(2)][form]。由[交织][transfer]，$\mathfrak h(Du,Du)=\|Au\|^2$，$u\in\operatorname{Dom}A$。取
$$
    \rho=3-2p\in(0,1),\qquad
        r=\frac{1+\rho}2<1,\qquad E_N=\mathbf1_{[0,N]}(A),\quad N\ge1 .
$$
$p>1$ 沿用条件矩稿的严格壁臂幂。$f$ 为光滑紧支实面权，$L_f=D^* fD$ 起初按型解释。内积对第一槽共轭。

## 结论

对 $u=E_N u$，有 $fDu\in\mathscr V$，$L_f u$ 是二次向量。存在统一 $\delta>0$，使
$$
 \boxed{\begin{aligned}
    \|L_f E_N\|&\le C_f N,\\
    \|\mathbf1_{[R,\infty)}(A)L_f E_N\|
                    &\le C_f N R^{-\delta}\qquad(R\ge 2N).
 \end{aligned}}                                                     \tag{1}
$$
每个有限正能带上的输入，经 $L_f$ 后都还有严格正的附加能量幂。第二行在 $R=2N$ 已有严格改进。(1) 暂限于上述光滑紧支权。

写 $v=Du$。对 $0<l\le1$，有
$$
 \begin{aligned}
 J_f(v)&= E\iint k(y,z)|f(y)-f(z)|^2 |v(y)|^2 M(dy)M(dz)
                                     \le C_f N^{2r}\|u\|^2,\\
 J_f^{<l}(v)&\le C_f l^{1/4} N^{2r}\|u\|^2 .                     \tag{2}
 \end{aligned}
$$
上标表示加上 $|y-z|<l$。这两式用绝对值，允许 $v$ 为复数。在每个固定支撑上常数可取为共同常数乘 $\|f\|_{C^1}^2$。关键是 $2r<2$。下文证明只用物理时间的谱，不给 $K$ 的整个空间加动量锥假设。

## 随机乘子

设 $B$ 为边长和 $d\le 1$ 同阶的方片。取片心正高度磁平均 $H_B$，高度和宽度同阶为 $d$，磁单位取 $g(d)$，见[片参考](reference.md)。令
$$
       h_B=Du_{H_B},\qquad M^B=h_B^2 M,\qquad m_B=M^B(\mathbb R^2).
$$
$m_B$ 在整面取总量。对任一有限次 $q\ge1$、$s>0$，
$$
 \boxed{\begin{aligned}
   \|P_s(m_B^q)\|_\infty^{1/q}
        &\le C_q d^{-1}\max(1,d/s)^\rho,\\
   \|P_s(\Gamma(m_B)^q)\|_\infty^{1/q}
        &\le C_q d^{-3}\max(1,d/s)^{3\rho},\qquad
          \Gamma(w)=\int|Dw|^2\,dM .
 \end{aligned}}                                                     \tag{3}
$$
在 $d$ 单位下，$d\,m_B$ 变成单位参考的总量，$d^3\Gamma(m_B)$ 是该总量的平方场。尺度和参考换元见[谱带稿](band.md)。单位坐标下用[条件矩 (1)、(6) 及末式](../path/clock.md)，第二行按 $\Gamma(m_B)\lesssim L_*^2 m_B$ 在单位坐标下用条件 Hölder。$s/d>1$ 用保正压缩。入型由 03 [积分梯度 (1)][reg]和本端[全平面积分 (1)–(3)](../path/smooth.md)。

给定至多 $C_0d^{-2}$ 张这样的片，取 $Z=\max_B m_B$。在 $Z$ 的链式法则中梯度只取达到最大值的一项。也可用平滑最大值及弱闭性，得 $\Gamma(Z)\le\max_B\Gamma(m_B)$。取足够高阶的 (3)，按片数求和后再降矩，给任意 $\nu>0$，
$$
 \begin{aligned}
    \|Zu\|&\le C_\nu d^{-1-\nu}N^\rho\|u\|,\\
    \|u DZ\|_{\mathscr E}
        &\le C_\nu d^{-3/2-\nu}N^{3\rho/2}\|u\| .
 \end{aligned}
$$
确实 $u=P_{1/N}u'$，$\|u'\|\le e\|u\|$，故 $|u|^2\le P_{1/N}|u'|^2$。再按 $P_{1/N}$ 对称性把条件矩用在乘子一侧。常数可依赖 $C_0$。

用 $Zu$ 与 $Au$ 配对，得到
$$
 \begin{split}
   \int Z|Du|^2\,d\mu
       &\le\|Zu\|\,\|Au\|+\|uDZ\|_{\mathscr E}\|Du\|_{\mathscr E}\\
       &\le C_\nu d^{-3/2-\nu}N^{2r}\|u\|^2 .                    \tag{4}
 \end{split}
$$
末式用 $(1+3\rho)/2\le1+\rho$。为免预设 $Zu$ 入型，先以 $Z\wedge L$ 替换 $Z$。$u$ 亦可先在乘积中对实虚部作有界截断，再按 $u DZ$ 的二次可积性和物理型范数逼近撤去。最后对左边用单调收敛。$Z=M(\mathbb R^2)$ 亦有 $d=1$ 的 (4)。

## 乘子和联合型

当 $|y-z|\asymp d\le1$ 且其中一点在 $f$ 的支撑内，取至多 $C_f d^{-2}$ 片，每一对同落某张片内，每点有界重叠。按[两根 (4)][kernel]的两段比较，
$$
          k(y,z)\le C h_B(z)^2,\qquad k(y,z)\le C h_B(y)^2 .
$$
确实两根到 $d$ 尺度的振幅在商中消去，$k$ 可比于该尺度至 $H$ 的共同外段振幅负二次幂，而 $h_B$ 与外段振幅倒数可比。若 $d$ 有固定下界，所有位置在固定紧集，直接用确定上盖即可。$|y-z|\ge1$ 且其中一点在固定紧集时，$k(y,z)\le C_f$ 由[行和稿 (4)](../path/smooth.md)在有界位置端换参考得到。取 (4) 中 $\nu=1/4$，每一小档在 (2) 中只花
$$
              C_f d^2\int Z |v|^2d\mu
                              \le C_f d^{1/4}N^{2r}\|u\|^2 .
$$
大档合用 $M(\mathbb R^2)$ 的估计即得 (2)。

于是 $fv$ 属于联合型域。具体可在 07 的闭型上先取 $v$ 的有界截断；$f$ 为有界型域乘子，两个有界型域元素之积入型。有界截断趋于 $v$ 时，记录微分的差乘有界 $f$，跳差另付 (2) 中相应截断尾，按支配收敛趋零。这里 $v\in\mathscr V$ 由交织已知。按型相减，
$$
 \begin{split}
    \mathfrak h(fv,fv)
       &= \Re\langle K v,f^2 v\rangle+
          E\iint k(y,z)(f(y)-f(z))^2
                      \Re(\bar v(y)v(z))\,M(dy)M(dz) .            \tag{5}
 \end{split}
$$
首项用 $Kv=DAu$，第二项由 (2) 支付，因而总量至多 $C_f N^2\|u\|^2$。07 [闭型 (2)][form] 的散度平方给出 (1) 首行。

## 两个物理能带间

对 $w=E_T w,\ T\ge N$，令 $a=Dw,\ v=Du$。有
$$
 \boxed{\quad
   |\langle Aw,L_f u\rangle-\langle L_f w,Au\rangle|
                               \le C_f T^{1-\delta} N\|w\|\|u\|.
 \quad}                                                             \tag{6}
$$
确实此差为 $\mathfrak h(a,fv)-\mathfrak h(fa,v)$。只余位置跳项，绝对值由以下两种估计相接。以下将两个输入范数取一。

* 在 $|y-z|<l$，将跳项展开，每项含 $f(y)-f(z)$ 及一个向量的跳差。对另一个向量用 (2) 第二行。按[联合闭型 (1)–(2)][form]去掉有界势，两个向量的跳能分别至多 $C T^2,C N^2$。由 Cauchy，费用至多 $C_f l^{1/8}(T N^r+T^r N)$。
* 在其余部分先展开向量差，留下 $k(y,z)(f(y)-f(z))$ 乘两种跨位置乘积。$d$ 档用 Cauchy 分给两端及 (4)，只需一次位置差，费用至多 $C_f d^{-3/4}T^r N^r$。加上 $d\ge1$ 的总量后，合计至多 $C_f l^{-3/4}T^r N^r$。

取 $l=T^{-(1-r)}$ 可用 $\delta=(1-r)/8$。同样的 (6) 对 $N,T$ 互换后以较大者承担幂次损失。若 $T\ge 2N$，把 $L_f$ 限在输入 $E_N$ 与输出 $\mathbf1_{[T,2T]}(A)$ 之间。对 (6) 中该块的有界交换差 $C_{T,N}$，有
$$
        \mathbf1_{[T,2T]}(A)L_f E_N
                       =\int_0^\infty e^{-sA} C_{T,N} e^{sA}ds .
$$
只在两段有界谱上用微分，积分范数花 $(T-N)^{-1}$。于是该块范数至多 $C_f T^{-\delta}N$。对 $T=2^jR$ 求和便是 (1) 第二行。全过程不要求给 $L_f u$ 先施加物理时间导数。

[form]: ../../20261211-ising-c4-07-radial-comparison/shell/form.md
[transfer]: ../../20261211-ising-c4-07-radial-comparison/shell/transfer.md
[reg]: ../../20261211-ising-c4-03-even-channel/regular.md
[kernel]: ../../20261211-ising-c4-05/energy/kernel.md
