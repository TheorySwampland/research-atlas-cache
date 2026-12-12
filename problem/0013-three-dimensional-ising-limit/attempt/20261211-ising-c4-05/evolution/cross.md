# 两端相距任意高差的分块余项

**条件证明，ising-c4-05。** 用[披露核](reveal.md)、[条件分块 (2)–(4)](block.md)、[两高度轮廓 (2)–(5)](profile.md)、[相邻层对数矩 (3)–(5)](ratio.md)及其所列输入。以下 $b_i^N=D_i T^N v_0$，$r_i=N+|i|$。取 $N\ge n\ge L$，
$$
        f=T^N v_0,\qquad g=g_n E_\eta F,
$$
$F$ 是高度至少 $n$、距原点至多 $C_0 n$、绝对值至多一的读数。可取 $g=T^n v_0$，按磁点附近的清洁盒预测替换。沿用[整块记号](coefficient.md)的 $C_B(f,g)$ 和[随机分块](block.md)的平移平均。则
$$
 \boxed{\quad
   \Big|\mathcal D(f,g)-\mathbb E_*\sum_B C_B(f,g)\Big|
                        \le C L^{-\epsilon} q_N/N .
 \quad}                                                            \tag{1}
$$
这条界允许 $N/n$ 任意大。对两端分别用方差再开根只给 $(q_N q_n/(N n))^{1/2}$ 的尺度，不能直接送 $N$ 趋于无穷。

## 双侧梯度的协方差上盖

对 $\mu=\nu_\xi$ 及任意额外第一层钉扎，记 $d_j(U)=\|D_j U\|_{L^2(\mu)}$，只对未钉站求和。有
$$
       |\operatorname{Cov}_\mu(U,V)|
                   \le C\sum_{j,k}H_{jk}d_j(U)d_k(V).              \tag{2}
$$
先取有限未钉表。按[披露公式 (3)](kernel.md)极化到无穷时间，终点协方差为零。时刻 $s$ 的后验 $\mu_s$ 上，[正梯度核 (1)](reveal.md)右边的常数可取 $C e^{-2s}$，因为从 $s$ 重新开始披露时终点权 (4) 的负概率至多 $C e^{-2s}$，换位级数的上盖只更小。也可在足够大 $s$ 后直接由[强场终点](kernel.md)的单站条件方差及强场梯度收缩取得该因子。两份协方差同用，除以未钉站 $p_i(s)\gtrsim e^{-2s}$，还剩 $C e^{-2s}$。按 Jensen 与 Cauchy 在披露历史平均，
$$
 E\big[E_{\mu_s}|D_j U|\,E_{\mu_s}|D_k V|\big]\le d_j(U)d_k(V)
$$
，其中已钉站的导数可记零。由 $H^2\le C H$ 和时间积分得 (2)。无限层先再钉有限方框的外部，用尾域平凡及 Cauchy 恢复。

对 $b_i^N$ 有
$$
          d_i(f)\lesssim E_\mu b_i^N,\qquad
 E_\xi\big[d_i(f)d_j(g)\big]\le C E_\pi[b_i^N b_j^n] .             \tag{3}
$$
确实由[轮廓 (2)](profile.md)，$b_i^N$ 与 $g_N\alpha_i(r_i)\alpha_0(r_i)/\alpha_0(N)$ 可比，而各 $\alpha_k(s)$ 与 $h_s(k,\eta)/g_s$ 可比（$s=1$ 直接用有限能）。由[条件对数矩 (5)](ratio.md)后的证明，在 $\mu$ 中把三个对数分别减去其平均，有双向任意固定指数矩。取和再用 Hölder，每个 $b_i^N$ 的二阶矩根至多 $C\exp(E_\mu\log b_i^N)$，$b_j^n$ 亦同。由于 $|D_j g|\le C b_j^n$，将两指数相乘再用 Jensen 即得 (3)。

## 一端的相对二次差

有逐图样界
$$
       |D_kD_i f|
              \le C b_i^N\big((1+|k-i|)^{-p}
                                      +(N+|k|)^{-p}\big),\quad k\ne i.
                                                                    \tag{4}
$$
以下详细处理 $r=N+|i|\gg N$。$r\asymp N$ 时按[两站差 (3)](hessian.md)的论证，保留 $i$ 端振幅，远处 $k$ 用半径 $\asymp |k-i|$ 的小半盒，所有磁点投影多一因子 $g_N$，即得。二次差沿 $u_i,u_k$ 的场积分，估计中心化三点。改动两枚有界场后的振幅及本文各两点协方差与原值一致可比，见[有限改场比较](hessian.md)。

记 $l=1+|k-i|$、$s=N+|k|$。由[轮廓 (2)](profile.md)，$b_i^N\asymp\alpha_i(r)a_{z_N}(r)$。另记
$$
           B_j(a,b)=\alpha_j(b)/\alpha_j(a)
$$
仅在 $a\le b$ 时使用。这与沿 $j$ 竖轴的[归一清洁协方差](../oscillation.md)可比，来自[两段相乘 (9)](../second.md)。固定倍数可按 Harnack 调整。

* 若 $l\le c r$，给定围住 $i,k$ 的半宽 $4l+4$ 侧顶壁。两根中心化乘积的条件均值绝对一阶矩至多 $C\alpha_i(l)\alpha_k(l)$，由[两站差 (3)](hessian.md)。目标磁点先投到其半宽 $c' r$ 的侧顶壁，中心化预测范数至多 $C a_{z_N}(r)$。后者给定近壁图样的条件均值再由[全记录 (1)](../oscillation.md)乘 $C B_i(l,r)$。相乘后剩 $C b_i^N\alpha_k(l)\le C b_i^N l^{-p}$。
* 若 $s\le c r$，改为把目标 $z_N$ 和 $u_k$ 围在以原点为心的半宽 $4s+4$ 侧顶壁内。两者实际距离 $\asymp s$，给定各自不交的半宽 $c's$ 盒壁后，中心化预测的乘积绝对值至多 $C a_{z_N}(s)\alpha_k(s)$，故给定共同壁时也成立。$s\asymp N$ 时第一因子取 $g_N$，可用完整小盒。另一端 $u_i$ 先投影到自身半宽 $c'r$ 的半盒壁，给定共同壁时其中心化预测至多 $C\alpha_i(r) B_0(s,r)$。由 $a_{z_N}(s) B_0(s,r)\asymp a_{z_N}(r)$，得到 $C b_i^N s^{-p}$。
* 若 $l,s\ge c r$，则 $l\asymp s$，两者可大于 $r$。两端 $u_i,z_N$ 各自取半宽 $c''r$，第三站 $u_k$ 取半宽 $c''l$，三盒不交。给定外部后中心化预测的乘积绝对值至多 $C\alpha_i(r)a_{z_N}(r)\alpha_k(l)$，即得。

先定 $c'$ 小，再取 $c$ 更小，最后取 $c''$。有界短距离均可按有限能调整。证明 (4)。

## 带位置权的分块

沿用[分块稿](block.md)的 $P_A,U,V,B(j)$，这里 $U,V$ 由 $f$ 构造。取 $0<\theta<\min(1,2p-2)$，写 $\widetilde H_{jk}=(1+|j-k|)^\theta H_{jk}$，仍有可和行和及 $\widetilde H^2\le C\widetilde H$。由该稿 (2) 及 (4)，逐位置有
$$
 \mathbb E_*\big[d_j(f-U)+d_j(V)\big]
                   \le C L^{-\theta/2}(\widetilde H d(f))_j.        \tag{5}
$$
具体地，二次差部分平方取平移平均，$j,k$ 跨块概率至多 $C L^{-\theta}(1+|j-k|)^\theta$。对 (4) 第二项直接求全 $k$ 和，
$$
      \sum_k(N+|k|)^{-2p}\le C N^{2-2p}\le C L^{-\theta}.
$$
所以这部分开根后至多 $C L^{-\theta/2}d_j(f)$。其余项只需把跨块的 $H$ 换成 $CL^{-\theta}\widetilde H$ 再卷积。$D_j(P_{B(j)}f-f)$ 的二次范数恰为 $d_j(f-U)$。

按[分块稿末节](block.md)的恒等式，主误差为 $\operatorname{Cov}_\mu(f-U+V,g)$，以及各块 $\operatorname{Cov}_\mu(P_B f-f,g\mid\eta_{B^c})$ 平均之和。两处都用 (2)，后一处对条件表应用后沿外记录用 Cauchy 恢复 $d_j$，只涉及 $j,k\in B$。取平移平均代入 (5)，总误差至多
$$
                 C L^{-\theta/2}
                         \sum_{i,j}\widetilde H_{ij}d_i(f)d_j(g).
$$
对 $\xi$ 平均，由 (3) 与[轮廓 (5)](profile.md)对每个位移 $j-i$ 求和，得 (1)。
