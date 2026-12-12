# 带边磁幅度在伸缩轨道上解析

采用[混合径向谱 (7)](phase.md)中的复半径管界、主端[同虚移 (1)–(3)](../sphere/branch.md)、10 [带边幅度及连续性 (1)][flow]和相应候选输入。令 $X$ 为任意实际切线，$K_X(1)=1$，$X_{[r]}=X(r\,\cdot)/g_X(r)$，$g_X=\sqrt{K_X}$。写 $b$ 为 10 所用的带边系数。无首谱上界小于 $3/2$ 的要求。

## 局部复半径

在任一固定正紧段的小复邻域，存在关于 $z$ 全纯且一致有界的 $\mathcal B_X$，满足
$$
     \boxed{\quad
           \mathcal B_X(r)=g_X(r)b(X_{[r]})\quad(r\text{ 实}).
            \quad}                                                  \tag{1}
$$
于是 $t\mapsto b(X_{[\exp t]})$ 在整根实轴上实解析，可延至共同等宽复带并一致有界，任意固定阶导数关于 $X$ 连续。

确实令 $\theta=1-s$，$q=\sqrt{(\theta^2-1)/2-\log\theta}$。用[混合径向谱](phase.md)的 $v_z,\lambda_z$ 及 $u_\zeta=e^{-\zeta A_X}\xi_X(0)$，置
$$
        B_s(z)=\big((1+q)^2-\theta^2\big)^{\lambda_z/2}
                          \langle u_{\bar z q},e^{\theta zP_X}v_z\rangle .
$$
所用内积对第二槽线性。取共同小复邻域，可使 $\Re z$ 离零。$B_s$ 全纯，且由 $\|u_{\bar z q}\|=g_X(2q\Re z)\le C s^{-\beta}$ 与[共同管界](phase.md#用虚移读出相同的相位)，
$$
      |B_s(z)|\le C s^{1/4-\beta}.
$$
另一方面对实 $r$，这是 $g_X(r)$ 乘 $X_{[r]}$ 上的[同虚移磁配对](../sphere/branch.md)。由该稿 (1)、$c_Y(s)=1+O(s)$ 及主端[管界 (3)](../sphere/tube.md)，
$$
      |B_s(r)-g_X(r)b(X_{[r]})|\le C s^{5/4-\beta}.
$$
对 $s/2\le h\le s$，在以上实段内部为圆心的上下半圆中对 $B_h-B_s$ 用两常数估计。内点处若圆弧的调和测度为 $\omega$，则上盖为 $C s^{5/4-\beta-\omega}$。圆弧调和测度在直径中段附近一致趋零，可由半圆的 Poisson 公式或尺度换元得到。先略放宽给定实段，故对任意固定 $0<\eta<5/4-\beta$，在较小共同复邻域可取 $C_\eta s^\eta$。按二幂求和即得 (1)，且 $B_s-\mathcal B_X=O(s^\eta)$，缩邻域后允许任意固定阶复导数。

由真实磁质量表示 $K_X(r)=(2\pi/r)\int e^{-r m}d\rho_X(m)$ 及滑动幂，$K_X$ 在实紧段有共同正下盖，在小复邻域有共同导数界。故可在该邻域取共同离零的平方根分支。将 $\mathcal B_X$ 除以该分支，再用换单位 $X\mapsto X_{[r]}$ 在每个对数实中心应用同一小圆盘，即得共同复带。交叠处按实值唯一延拓。$X$ 变化时实轴各值连续，由正规族及 Cauchy 估计给出导数连续性。

## 零幅度与回归平均

记 $\sigma_t X=X_{[\exp t]}$，定义伸缩不变闭集
$$
            \mathcal Z=\{X:\ b(\sigma_t X)=0\ \forall t\in\mathbb R\}.
$$
对任一不变正测度 $m$，有
$$
              m\big(\{b=0\}\setminus\mathcal Z\big)=0 .             \tag{2}
$$
这里可取有限不变测度，或主端[回归稿 (1)–(2)](../sphere/return.md)所用的非固定集上的 Radon 测度。确实在 $\mathcal Z$ 之外，零点沿每条轨道离散，在 $[0,1]$ 上有限。将其指示函数沿 $[0,1]$ 积分后再用不变性即证。

定量地，给定任意紧集 $\mathcal K$ 与 $\mathcal Z$ 不交，存在 $C_\mathcal K<\infty$ 及整数 $k\ge1$，使
$$
  \boxed{\quad
       \sup_{X\in\mathcal K}
          |\{0\le t\le1: |b(\sigma_t X)|<h\}|
                            \le C_\mathcal K h^{1/k}\qquad(0<h<1).
       \quad}                                                       \tag{3}
$$
在 $\mathcal K\times[0,1]$ 上，解析性使每一点至少有一个有限阶的时间导数非零，允许零阶。按紧性和导数连续性可取统一 $k$ 及正数 $c$，使各点的零至 $k$ 阶导数中至少一项绝对值 $\ge c$。用下一阶共同上盖将时间段等分成足够细的固定份数，在每段上某个固定阶 $j\le k$ 的导数绝对值均 $\ge c/2$。若 $j=0$ 则小 $h$ 时该段为空。若 $j>0$ 且小值集长度为 $l>0$，可选 $j+1$ 个小值点两两相距至少 $l/(4j)$，否则至多 $j$ 个相应双侧邻域覆盖小值集，与长度矛盾。用这组点的 $j$ 阶差商及中值公式得 $c/2\le C_j h/l^j$，求和即得 (3)。

特别若 $\mathcal Z$ 为空，对[回归稿](../sphere/return.md)中的 $m$ 有 $m\{|b|<h\}\le C h^{1/k}$ 对小 $h$ 成立，即使 $m$ 总量无穷。因为固定点上 $b=2^{\lambda/2}$，故对足够小的 $h_0$，所有能在 $[0,1]$ 上进入 $\{|b|\le h_0\}$ 的起始切线构成远离固定点的紧集，可在此集上积分 (3)。若 $\mathcal Z$ 非空，则 (2) 仍成立，(3) 只在指定紧集上使用。尚未排除整条轨道振幅为零，也没有把非零幅度提升到主端[单距离比较](../sphere/angle.md)中的目标值。

[flow]: ../../20261211-ising-c4-10-replica-coupling/orbit/flow.md
