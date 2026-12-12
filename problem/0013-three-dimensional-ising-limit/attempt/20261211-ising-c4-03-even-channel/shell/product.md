# 定性紧尾投影的乘积与远参考列的全量逃逸

ising-max-03，Lacia。2026-12-12 UTC。题定模型的实际磁切线增广网。沿用[交空间 (1)–(4)](strong.md)的候选输入。另用 07 [剖面保持连续部分 (2)][whole]（Git blob `94bf0417f3cd`）、[异轴 (1)–(3)][axis]（`a12ed6fef33f`）。最后一节有额外的磁权前提。

## 交换两个投影

在物理能量谱紧超积 $\mathcal L$ 上，令 $P_n$ 投到原列 $Q_n$ 谱紧部分，$R_{\rm c}$ 投到原列 Lorentz 连续部分。对一枚固定切线，$p$ 投到其物理强副本。则
$$
     \boxed{\qquad R_{\rm c}P_n=P_n R_{\rm c}=p,\qquad
                      P_mP_n=p\quad(m\ne n).\qquad}                 \tag{1}
$$
前式需要对**乘积**作判断，不能直接由交空间等于原副本得到。对变动切线，只要原列各自具有已用输入，则 $R_{\rm c}P_n$ 的像落在强副本中。以下对该包含不必预设目标网的极限剖面等于超积的剖面。

确实，固定 $r,t$ 时 (a) 逐项零旋转 $e^{itG_n}$ 保持全群连续部分，(b) 同一光轴有限剖面的 $V_{n,r}(t)$ 也约化该部分，由 07 全轴稿 (2) 及其前后的 $b$ 带证明。特别 (b) 只用光线荷本身的角频尾与协变，在变动切线上相同，因为先在每一原网作共轭，再以共同常数估角差。这里附上实现细节。先将连续部分中的输入用连续紧支能量乘子磨到有界带，前向谱保证其仍有全群小角模。对固定的 $g_r$，07 的角平均差与协变式使 $H_{n,g_r}$ 的作用连续到原轴，再按全 Lorentz 共轭读出像的一致小群模。它保能量紧性由半阶图上盖给出。固定 $b$ 带中 $H_{n,g_r}$ 有界，自伴给约化，$b$ 带由连续乘子强逼近，最后取指数并穷尽 $b$ 带。未使用 $Q_n$ 自身约化该部分。

令 $\zeta=P_n\zeta$。在 $\mathcal L$ 中
$$
      \|(e^{itG_n}-V_{n,r}(t))R_{\rm c}\zeta\|
                    \le\|(e^{itG_n}-V_{n,r}(t))\zeta\| .
$$
右边对 $|t|\le r^\alpha$，$0<\alpha<1$，至多
$$
    C L r^{\alpha-1}
                +2\lim_{\mathcal U}\|\mathbf1_{Q_n>L}\zeta_i\| .
$$
先送 $r$ 再送 $L$，得[交空间 (4)](strong.md#只在每个固定尺度上比较)。归一后其证明适用于 $R_{\rm c}\zeta$。故 $R_{\rm c}P_n$ 的像落在强副本。在固定切线上，强副本在两投影的像中，故它们的乘积就是 $p$，伴随同理。异轴用 07 的 $P_m P_n=P_m R_{\rm c}P_n$ 即得。对变动切线，若 $\zeta$ 本身正交强副本，则 $R_{\rm c}\zeta=0$，因为 $\|R_{\rm c}\zeta\|^2=\langle\zeta,R_{\rm c}\zeta\rangle$。

## 内部低质量、低角速率与真长度的乘积

取[内部紧性](../wing/internal.md)的正质量空间，$J=MS$。在任一固定切线上，对每个有限的 $r,T,K$
$$
       \boxed{\qquad
     \mathbf1_{M\le T,\,|J|\le K}\ \mathbf1_{\Lambda\le r}
                          \quad\text{是紧算子。}
             \qquad}                                                \tag{2}
$$
证明一个变动切线的消失版本。设 $w_i$ 的 $\Lambda$ 高端紧、范数有界，对每个固定的光滑外波包 $\varphi$，$\varphi\otimes w_i$ 在跨切线强副本上弱零。则
$$
                  \|\mathbf1_{M\le T,\,|J|\le K}w_i\|\to0 .
                                                                    \tag{3}
$$
以实偶光滑紧支 $h$ 在 $[-T,T]$ 上恒一。按[内部稿](../wing/internal.md#证明)的质量余弦传播，$h(M)w_i$ 仍有定性长度紧尾。取 $\varphi$ 紧支在 $b>0$ 的固定光滑单位波包。$\xi_i=\varphi\otimes h(M)w_i$ 有固定能带，真实 $Q_n=b(Y^2+\Lambda^2)$ 谱紧。它在物理强副本上弱零，因为 $h(M)$ 作为连续有界的物理动量谱函数保持强副本。具体用物理平移在强测试上的传递和谱紧性，先作动量紧段上的 Fourier 逼近，再撤去截断。故 $R_{\rm c}[\xi_i]=0$。

另一方面，$\eta_i=\varphi\otimes\mathbf1_{M\le T,\,|J|\le K}w_i$ 属于连续部分，按[内部稿的外微分式](../wing/internal.md#证明)两根零旋转生成元在这些向量上一致有界，完全不需要长度上盖。故沿任一超滤子
$$
        \lim_{\mathcal U}\|\eta_i\|^2
              =\langle[\xi_i],[\eta_i]\rangle=0 .
$$
这给 (3)。对固定切线内的任意弱零列，先作一次长度锐截断仍弱零，即得 (2)。这与 t16w [同轴本质范数](../../20261211-conformal-locality/disk/parallel.md) 相容，后者没有截 $|J|$。

## 全一分支的后果

此节限于 t16x [远波消失 (3)–(6)][vacant]（`92ba1dcf015a`）及 t16w [远参考列 (1)–(5)][far]（`756fcc792ee5`）的共同前提。取最小磁权 $\pi$、$0<\delta<1/4$，无穷多个正整数阶 $c_j$ 在支撑上恒一。对该稿的 $b_i$、任意固定阶伸缩导数 $D_{\rm sc}^k b_i$、满足该稿要求的紧支连续长度窗或 Gaussian $f$，有
$$
      \boxed{\quad
       \int\|\mathbf1_{M\le T,\, |MS|\le K}
                 f(\Lambda)D_{\rm sc}^k b_i\|^2\,d\pi\to0
                     \qquad (T,K<\infty) .
              \quad}                                                \tag{4}
$$
长度窗也可用任意固定锐低带。确实以 $B_i(X)=\|(1+\Lambda)^{-u}D_{\rm sc}^k b_{i,X}\|$、$\delta<u<1/2$ 改权 $B_i^2d\pi$ 并除回 $B_i$，略去其零集。由远参考列 (2)，该测度总量有界，远波消失稿 (3) 的各归一误差趋于改权测度零。归一后作长度窗有普通范数上盖及统一长度紧尾。若 (4) 不成立，可在改权的坏集选纤维，使逐项越来越多个误差均趋零，所求输出范数有正下界，再抽出收敛的切线列。远波消失稿 (4) 给任意固定外波包张量后的弱零，违背 (3)。这里没有把在磁权直积分上的弱收敛直接当成逐切线弱收敛。

当 $k=0$ 且 $f$ 为远参考列 (5) 的平滑窗或 Gaussian，已知质量一阶图有界，故 (4) 可撤去 $M\le T$。亦即全部非零试腿必须在 $|MS|\to\infty$，没有任何有界角速率的剩余比例。该结论还允许全部质量处于高角速率，07 [三通道例](../../20261211-ising-c4-07-radial-comparison/needle/triple.md) 就保留这种形式。它没有题定模型的整个物理输入。本稿没有排除全一，亦未证完整 C。

[whole]: ../../20261211-ising-c4-07-radial-comparison/lattice/internal.md
[axis]: ../../20261211-ising-c4-07-radial-comparison/lattice/axis.md
[vacant]: ../../20261211-ising-kac-fold/generator/vacant.md
[far]: ../../20261211-conformal-locality/marginal/far.md
