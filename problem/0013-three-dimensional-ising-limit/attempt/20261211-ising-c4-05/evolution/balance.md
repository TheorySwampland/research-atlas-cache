# 正幂重权与相邻层逆向关系

**条件证明，ising-c4-05。** 用[局部极限 (1)](tilt.md)、[相邻层比值 (2)](ratio.md)及[Doob 比值 (2)](doob.md)。令 $h_N(i,\eta)=D_iT^N v_i(\eta)$，$v_i$ 为单个面自旋。对实数 $a$，在 $\pi$ 上以 $h_N(i,\cdot)^a$ 归一重权，其局部弱极限记为 $\rho_{a,i}$。它存在，具体为
$$
             d\rho_{a,i}
      =\frac{\kappa_i^a}{E_{\omega_{a,i}}\kappa_i^a}
                 \,d\omega_{a,i},                                  \tag{1}
$$
其中 $\omega_{a,i}$ 是[局部极限 (1)](tilt.md)中的 $\omega_a$ 平移至 $i$，$\kappa_i$ 为[热浴系数](calibration.md)。这是因为 $h_N=\kappa_i\Gamma_\eta(\sigma_{u_i},\sigma_{(i,N)})$，且 $\kappa_i$ 连续、有一致正上下界。对半径 $r$ 的局部非负函数，相对误差仍有 $O((r/N)^\epsilon)$，把 $\kappa_i$ 在半径 $\sqrt{rN}$ 外的图样固定即可，由标定稿的实场赔率。

## 交换两端

写 $r_{ji}(\eta)=\lim_N h_N(j,\eta)/h_N(i,\eta)$，$Q_{ij}(\xi,\eta)=\lim_N h_N(j,\eta)/h_N(i,\xi)$，后者取[Doob 稿](doob.md)的逐行 $L^q(\nu_\xi)$ 版本。对每对固定位置及每个实 $a$ 有
$$
 \boxed{\quad
 \begin{aligned}
  \rho_{a,j}(d\eta) &=r_{ji}(\eta)^a\,\rho_{a,i}(d\eta),\\
  \rho_{a,j}(d\eta)T(\eta,d\xi)
      &= Q_{ij}(\xi,\eta)^a\,\rho_{a,i}(d\xi)T(\xi,d\eta).
 \end{aligned}\quad}                                               \tag{2}
$$
第一式由同一张图样上比值的一致收敛。第二式先在有限 $N$ 的重权中交换两张真面，用 $\pi(d\xi)T(\xi,d\eta)=\pi(d\eta)T(\eta,d\xi)$ 和平移不变性给出的两个相同分母。以连续双层柱函数为测试，含比值的行积分由[Doob (2)](doob.md)及正负高阶矩界，在 $\xi$ 上一致收敛。各有限 $N$ 的行积分连续，极限也连续。故两重权可按 (1) 送极限。两个测度等价，且 $Q_{ij}(\xi,\eta)Q_{ji}(\eta,\xi)=1$ 几乎处处。最后一式可由 (2) 直接对非零 $a$ 得出，对 $a=0$ 则按原 $\pi T$ 下的有限 $N$ 互逆取依概率极限。对不同 $a$ 的零测集无需通用版本，只在每个给定 $a$ 下使用。

## 与真实底面的区别

对 $r\ge1$，写 $\alpha_i(r)=a_{u_i}^\eta(r)$，是侧顶振幅。对任意固定 $C_0$，在距 $i$ 至多 $C_0 r$ 的面记录上有双向密度比较
$$
             d\rho_{a,i}\asymp_{a,C_0}
                \frac{\alpha_i(r)^a}{E_\pi\alpha_i(r)^a}\,d\pi .
                                                                    \tag{3}
$$
按[两段相乘 (9)](../second.md)，$N\gg r$ 时 $h_N(i,\eta)$ 可比于 $\alpha_i(r)$ 乘只读距 $i$ 大于 $M r$ 记录的正因子。这里取中间高度 $2M r$，$M$ 为大于 $C_0$ 的充分大固定常数，振幅半径按固定倍率比较。局部系数 $\kappa_i$ 有一致上下界。两份记录的相对密度由[内外混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)夹在固定正数间。对非负局部测试和分母分别取期望再送 $N$ 即得。

另有
$$
              E_\pi\alpha_i(r)\asymp g_r/r,\qquad
              E_\pi\alpha_i(r)^2\asymp r^{-3}.                      \tag{4}
$$
第二式是[平方稿 (6)](../second.md)。第一式用 $\Gamma_\eta(u_i,\sigma_{(i,Cr)})/g_{Cr}$ 与振幅可比，镜像平均等于 $(q_{Cr-1}-q_{Cr+1})/g_{Cr}$，由轴向凸性及滑动幂得出。此式把 $\Gamma_\eta(u_i,\sigma_{(i,Cr)})$ 理解为两自旋的协方差。

由 (3)–(4)，$\pi$ 与 $\rho_{2,i}$ 相互奇异。其在半径 $r$ 的 Hellinger 亲和系数至多 $C\,E\alpha_i(r)/(E\alpha_i(r)^2)^{1/2}\lesssim\sqrt r g_r\to0$。全图样亲和系数至多为有限限制的亲和系数，故为零。
