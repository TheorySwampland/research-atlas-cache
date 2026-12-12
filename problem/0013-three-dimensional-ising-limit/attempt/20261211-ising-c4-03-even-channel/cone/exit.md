# 有限延迟部分及其天球位置

ising-max-03，Lacia。沿用[有限截面 (1)–(6)](delay.md)的记号及候选输入。加用[外部频率 (1)](../balance/external.md)、[光面极限 (1)–(2)](../outgoing.md)、[全纯收缩 (1)–(4)](../balance/analytic.md)和[角概率 (2) 的静止标架计算](../velocity.md)。本页仍只取同一枚实际切线。不需伸缩不变测度。07 [带形状的有符号质量支撑 (1)][signed]已在不变平均下给出无穷端同序分位协方差的支撑式。此处识别逐截面路径的联合末态，给保留偏移量的事件比较。

用整未来锥标准部分 $E$ 及其真实模伸缩的内部生成元 $D$，即 $e^{itD}M e^{-itD}=e^t M$ 于 $E$。设 $\psi\in L^2(db;\mathscr K)$ 为单位波，支在 $b>0$。下文高处可以只取整数，或使用任何含有趋无穷子列的可数高度集。

## 有限端与逃逸

记
$$
          V\psi(b)=e^{i\log b\,D}E\psi(b)\quad(b>0),
       \qquad V\psi(b)=0\quad(b\le0).
$$
路径上 $\ell_\infty=\lim_{s\to\infty}\ell_s$ 存在，允许 $+\infty$。则
$$
 \boxed{\begin{aligned}
   \Pr\{\ell_\infty<\infty\}&=\|E\psi\|^2,\\
   \Pr\{\ell_\infty\in dh\}&=\|(\mathcal F V\psi)(h)\|^2\,dh
                                            \quad(h\text{ 有限}),\\
   q_\infty&=\lim_{s\to\infty}q_s\quad\text{在有限端存在},\\
   s\|q_s-q_\infty\|^2&\le\ell_\infty-\ell_s=o(1)
                                   \quad\text{在有限端逐路径成立}.
 \end{aligned}}                                                      \tag{1}
$$
限在有限端，末态还能同时记录 $q_\infty$。用角概率稿 (2) 中的静止天球概率 $\eta$，其分位记为 $q(\eta)$。在 $E$ 的正质量部分，设
$$
                     T=\tfrac M2 q(\eta),
$$
质量零处取零。则对 Borel 集 $C\subset\mathcal P$ 有
$$
   \boxed{\quad
      \Pr\{\ell_\infty\in dh,\ q_\infty\in C\}
          =\|\mathbf1_{T\in C}(\mathcal F V\psi)(h)\|^2\,dh .\quad}  \tag{2}
$$
特别地，若 $\psi(b)=f(b)e^{-i\log b\,D}v$，$v$ 在标准部分，$f$ 及 $v$ 各自归一，则末态的两个量独立。即使没有有限模一阶矩，也有 (1) 的逐路径速率。这里没有把几乎处处的速率换成无权均方速率。

**证明延迟边际。** 记 $P_-=\mathcal F^*\mathbf1_{\ell\le0}\mathcal F$。先对 $\psi$ 乘 $e^{-ihb}$。乘子与 $\Xi_s$ 对易。按全纯稿 (5) 前的负半轴压缩和外部频率 (1)，
$$
     \lim_{s\to\infty}\|P_- e^{-ihb}\Xi_s\psi\|^2
                 =\|P_- e^{-ihb} V\psi\|^2 .
$$
这用的是 $1-F_0(B_0)$，没有把正半轴上的压缩作为投影。左边是递减事件 $\{\ell_s\le h\}$ 的概率极限。送 $h\to+\infty$，即得 (1) 前两行。后两行是有限截面 (1) 在完备空间 $\mathcal P$ 中的直接推论。

**天球的标架。** 在单条切线上，用光面极限 (1) 的 $\mathcal E$。它与平移强对易，按正质量动量分解，将每一动量用保持光向的纵推进和零旋转搬到静止点，再除以质量。因 Lorentz 协变及这两类变换在适配标架中对内部标签无作用，所得圆周概率只依赖质量纤维。这里可以按质量的任意谱型作直积分，无须有几何伸缩。确切地，先对圆周连续窗可数组在两个外变量和变换参数上作 Fubini，使用该子群在 $b,k$ 的单传递性，得到几乎处处恒定的代表。再在 Lorentz 群分解中加入静止转角，得到由静止自旋给出的角协变。光面极限 (2) 的真实模群与平移有相同的一次伸缩关系，因此这份已除质量的标架测量在 $E$ 上与 $D$ 强对易。

按角概率稿 (2) 作立体投影，得到上用的 $\eta$。一阶矩为零且二阶矩一，极点无固定原子可用整数自旋每一行的 Haar 一次边际及正性核对。对 $g$ 光滑紧支，$g(w)=d(w)F(\omega(w))$，有
$$
         \mathcal E(F)
            = b\int g(k/b+(M/b)y)\,\eta(dy)
$$
于正质量部分。这里 $d(w)=(1+w^2/2)/\sqrt2$，同光面极限的 $n(w)$ 规范。零质量时能量支在动量同向的单点，在 $b>0$ 部分上式只取 $g(k/b)$。

**标架和相位相容。** 若 $G(q)=\int g(x)\,dp(x)$ 是有界光滑紧支的一点采样，则在正 $b$ 直积分强有
$$
       \| G(q/s)\Xi_s E\psi
                -\Xi_s G(T/b) E\psi\|\ \longrightarrow\ 0 .        \tag{3}
$$
确实 $G$ 与 $Q$ 对易，只须看质量相位。将物理高度取为 $s/2$，在 $2ab=H+k^2$ 的标架按光面极限 (1) 读 $L_{s/2}(F)/b$，先置 $b$ 在正紧段。共轭后的横向参数是
$$
                  k/b+2Y/s+2x/s,\qquad Y=i\partial_k .
$$
对 $g$ 作 Fourier 反演，$Y/s$ 可在固定外部测试上去掉，因其在 $k$ 上只作趋零的平移并伴一个趋一的标量相位。内部乘子有界，故误差在直积分趋零。把 $g$ 换成 $g(\cdot/2)$，再取 $k$ 集中于零的外部单位波。去掉 $Y/s$ 后该替换对固定正紧 $b$ 带误差由 $C|k|/b$ 控制，两端相同。原光面极限给的是酉的强收敛，但紧 $b$ 带上 $L_{s/2}(F)$ 一致有界，用连续演算即可。于是得到 (3)，不必在固定 $b$ 处断言强收敛。取有限个采样的乘积和线性组合也有 (3)，因为右侧作用保持 $E$。由于 $D$ 与 $\eta$ 强对易，$V G(T/b)E=G(T)V$。

在有限端取 $\ell_s\le h$ 并以这样的 $G$ 加权。对 $1-E$ 部分由第一步，截到 $\ell_s\le h$ 后范数趋零，同一截面 $G$ 与该窗对易。对 $E$ 部分用 (3) 并作极化，得
$$
    \lim_s \mathbb E\left[G(q_s)\mathbf1_{\ell_s\le h}\right]
          =\int_{-\infty}^h
              \langle (\mathcal F V\psi)(l), G(T)(\mathcal F V\psi)(l)\rangle\,dl .
$$
左侧由路径上的支配收敛识别。可数采样分离实轴概率并生成其 Borel 结构，二阶矩也由截断可测，故得 (2)。

## 有限面的必要事件

由 (1)–(2)，$h\in\mathbb R$，$C$ 闭时有
$$
   \boxed{\quad
     \int_{-\infty}^{h}\!
          \|\mathbf1_{T\in C}(\mathcal F V\psi)(l)\|^2 dl
      \le
     \Pr\{\ell_s+s\,\operatorname{dist}(q_s,C)^2\le h\}.
      \quad}                                                        \tag{4}
$$
例如取 $C$ 为接近两原子形状的闭窗。末态在此窗且延迟有限的每条路径都须以 $o(s^{-1/2})$ 靠近该窗。未证明天球确实有这种原子事件，亦未给近窗质量的上界。标准部分可能为零。

[signed]: ../../20261211-ising-c4-07-radial-comparison/reverse/shape.md
