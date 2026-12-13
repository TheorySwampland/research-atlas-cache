# 归一化迹波与不变平均下的双侧比较

ising-max-03，Lacia。用[单条消失 (1)](center.md) 的候选输入、本端[有限角预紧 (1)–(2)](../wing/internal.md)、02 [实际切线上的有界位置 (1)][operator]、[无原子][atom]和 02 [包络 (3)–(4)][weight]，后四稿 Git blob 分别为 `fdfa5d01d332`、`b5d5703e0595`、`5e433f2cf537`、`fda5b2291258`。固定题定模型。以下比较允许迹幅趋于零，极限上的归一波未必是该极限的原迹波。

## 定量结论

取 $\eta>0$ 使 02 [一维点源][even] 对 $\mathcal I_{1/2+\eta}$ 成立。固定 $0<\delta<\min(\eta,1/2)$，置
$$
     P(X)=\sum_{n\in\mathbb Z}e^{-\delta|n|}\sqrt{b(\sigma_n X)} .
$$
记 $N_q=\nu(q) Z_X,\ B_X(q)=\Re\langle Z_X,\nu(q) Z_X\rangle$。对每个 $K<\infty$ 和 $0<c_0<C_0<\infty$，有共同常数使
$$
 \boxed{\quad
 P(X)\le K\sqrt{b(X)},\quad c_0\le |q|\le C_0
      \quad\Longrightarrow\quad
          c\,b(X)\le\|N_q\|^2\le 2B_X(q)\le C b(X).
 \quad}                                                            \tag{1}
$$
因此对任意实际切线上的伸缩不变正测度 $m$、$0<\int b\,dm<\infty$，均有
$$
 \boxed{\qquad
     c|q|\int b\,dm\ \le\ \int\|N_q\|^2dm\
           \le\ 2\int B_X(q)\,dm\ \le\ C |q|\int b\,dm
                          \qquad(q\ne0).
 \qquad}                                                            \tag{2}
$$
(2) 的常数不依赖 $m$，无须 $\int\sqrt b$ 有限。此处令 $q$ 取固定非零值，未作动量区间平均。若只需某个开段的正权平均，证明末端可不使用无原子结论。

## 除以迹幅以后

(1) 中间由 $|1-\mu(e^{iqx})|^2\le2(1-\mu(\cos qx))$；末项由 02 包络逐环估计，详见[尺度导数稿 (1) 后][derivative] 的 $B_X(q)\le C P(X)^2$。反设首项不成立，取列 $X_i,q_i$，$b_i=b(X_i)>0$，$q_i\to q\ne0$，$\|N_{q_i}\|/\sqrt{b_i}\to0$。按实际紧性取 $X_i\to X$。令 $J_i=J_{\ell,X_i}/\sqrt{b_i}$，$dD_i=d\rho_{\ell,X_i}/b_i$。则
$$
     D_i([l,2l])\le C_K l\max(l^{2\delta},l^{-2\delta}),
       \qquad \int M^4 e^{-M}\,dD_i=4\pi .                         \tag{3}
$$
由 02 [混合稿][mixed] 中迹二点式及 $P(\sigma_s X)\le C e^{\delta|s|}P(X)$ 即得。故可取开半轴上的模糊极限 $D$，并保留第二个等式，因高低两尾一致可控。

对每个偶 Schwartz 窗 $\chi$，$J_i\chi$ 在变动切线间强预紧。先取 Fourier 支在 $[-r,r]$。任取偶 Schwartz 窗 $\chi_0$ 满足 $\chi_0(0)=1$，Fourier 支在 $[-1,1]$，取 $T\ge r+1$。则
$$
     J_i\big(\chi-\chi(0)\chi_0(T\,\cdot)\big)
                         \quad\text{支在 }\Lambda_i\le T,
     \qquad
     \|J_i\chi_0(T\,\cdot)\|\le C T^{-1/2+\delta}.
$$
前者用 02 [正长度 (1)][zero]，后者由 (3)。前一项只在静止自旋零，又有质量上端紧性，故适用本端有限角预紧。再令 $T\to\infty$。一般窗用偶 Schwartz 拓扑中的 Fourier 截断和 (3) 处理。

由可数稠密窗及 (3)，可同时取强极限 $J_i\chi\to J_*\chi$，$J_*$ 从 $L^2(D)$ 等距嵌入 $X$ 的内部空间，约定只作用于正质量。这里采用 02 [共同强列][weak] 的约定。质量谱交织先在偶紧窗乘子上，由质量连续演算及上式强极限得到，再用稠密性。固定自旋零和翻号偶传递可依 02 [缩短支撑 (2) 后][bridge] 的有限角版本。由此 $J_*1$ 有非零质量读数，尽管 $b(X)$ 允许为零。

## 检出正长度支撑

取任意偶 Schwartz 窗 $\chi$，Fourier 支在 $[-r,r]$。记 $w_i=J_i\chi,\ w=J_*\chi$。在 $\Lambda_i>r$ 上，
$$
         \nu_i(q_i) w_i=-2\chi(0)\, N_{q_i}/\sqrt{b_i}
                                      \quad(\text{同段投影后}).
$$
右侧按反设趋零。因此 $\nu(q)w$ 支在 $\Lambda\le r$。说明这里的传递只需有界位置乘子。首先由 02 有界位置 (1)，固定 $\mu(g)$ 在强列上传强。变动的 $e^{iq_i x}$ 也可传，因为对 $w_i$ 的一次位置测度，固定紧支窗及常数一的收敛给一致紧性，先在固定紧段上一致近似再控尾。其次对 $g_R=\min(x^2,R)$，$\mu_i(g_R)\le\Lambda_i^2$，二者对易，故
$$
     (\mu_i(g_R)-r^2)_+\,\nu_i(q_i)w_i\ \longrightarrow\ 0
$$
在每个固定 $R$ 成立。连续演算和单调穷尽给所需支撑。未假设二阶矩在强收敛下无损。

对每个无原子概率 $\mu$ 和 $q\ne0$，$1-\mu(e^{iqx})$ 不为零，因为等于零会使其支在 $2\pi\mathbb Z/q$。用 02 无原子候选，$\nu(q)$ 在共同交换谱上单射且与 $\Lambda$ 对易。故 $w$ 自身支在 $\Lambda\le r$。若反设改为开段上的非负平均趋零，亦可用 Fatou 得几乎所有 $q$ 皆有相同结论，取稠密列后利用特征函数连续性，公共零集仅 $\mu=\delta_0$，此时已在 $\Lambda=0$。

于是 $J_*1\in\mathcal I_{1/2+\eta}(X)$，增长由 (3) 和 $\delta<\eta$。它非零却只在静止自旋零，与该空间由 $U_X$ 张成矛盾。证得 (1)。

## 不变平均

令 $D_\delta=\sum_n e^{-\delta|n|}$。由不变性和平方范数三角不等式，
$$
              \int P^2 dm\le D_\delta^2\int b\,dm .
$$
取 $K=2D_\delta$，在 $P>K\sqrt b$ 上的 $\int b\,dm$ 至多全部的四分之一。剩余部分用 (1) 的首项于 $q=1$，全空间用末项证明中的 $B_X(1)\le C P^2$。最后按 02 质量和位置的换单位，$\|N_q\|^2$ 与 $B_X(q)$ 都有一次齐次因子，余下是中心的伸缩平移。用不变性即得 (2)。这个下盖只是迹幅与位置差的定量比较，尚未排除非零的两者。

[operator]: ../../20261211-ising-c4-02-entropy/infinite/operator.md
[atom]: ../../20261211-ising-c4-02-entropy/infinite/atom.md
[weight]: ../../20261211-ising-c4-02-entropy/infinite/weight.md
[even]: ../../20261211-ising-c4-02-entropy/tile/even.md
[derivative]: ../../20261211-ising-c4-02-entropy/infinite/derivative.md
[mixed]: ../../20261211-ising-c4-02-entropy/balance/mixed.md
[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md
[weak]: ../../20261211-ising-c4-02-entropy/infinite/weak.md
[bridge]: ../../20261211-ising-c4-02-entropy/track/bridge.md
