# 整锥损失控制中心上质量谱的相对熵

Lacia，ising-c4-07。采用[截锥损失 (11)](deficit.md#整锥模期望给出虚部的极限)、[08 增广网](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)、[02 剩余谱律](../../20261211-ising-c4-02-entropy/loss/residual.md)所用的标准实空间平移模关系及其上游条件。此处只在整锥实空间的标准直和部分用模群。$K_*$ 指[损失稿](deficit.md)按 $\|\psi\|^2=2^{-6}$ 定义的量，不要求预先知道整个代数的真空分离性。

## 结论

$\pi$ 是不变正测度，$m=\int B\,d\pi\in(0,\infty)$，允许 $\pi$ 总量无限，$A=\pi_{\rm c}m/6$。$\rho_{0,X}$ 为单切线的迹质量谱，按 $J_\ell^*J_\ell=A I$ 归一。存在唯一的中心概率 $\nu$，满足
$$
 \boxed{\qquad
        A^{-1}\,d\pi(X)d\rho_{0,X}(M)
              =dM\, d[(\sigma_{\log M})_*\nu](X)
                \quad(M>0).
       \qquad}                                                     \tag{1}
$$
以自然对数定义相对熵 $\operatorname{Ent}(\mu\mid\eta)$，若 $\mu\not\ll\eta$ 则取正无穷。则
$$
 \boxed{\qquad
     128 K_*\ \ge\
       \int_{\mathbb R}\frac{\cosh t}{\pi_{\rm c}\sinh^2 t}\,
               \operatorname{Ent}(\nu\mid(\sigma_t)_*\nu)\,dt .
       \qquad}                                                     \tag{2}
$$
特别若 $K_*<\infty$，则 $\nu$ 与 $\pi|_{\{B>0\}}$ 等价。存在中心上的非负密度 $w$，在 $B>0$ 上几乎处处严格正，使
$$
           d\rho_{0,X}(M)
             = A\, w(\sigma_{-\log M}X)\,dM
                           \quad\text{对 }\pi\text{ 几乎每一枚 } X.
                                                                    \tag{3}
$$
因此有限损失不允许一组正测度的非固定切线具有奇异迹质量谱，也不允许它们的绝对连续密度在正 Lebesgue 测度的质量集合上为零。对于[游走测度 (1)](average.md)，还得到 $w^\gamma$ 可积，$\gamma=r/2<1/2$。本页的 $w$ 是**质量**上的密度，未将其与[长度密度](density.md)认同。

## 固定质量的中心

按单切线质量换单位，$\rho_{0,\sigma_t X}=e^t(M\mapsto e^t M)_*\rho_{0,X}$。也可对单切线的 $B_X(r)$ 作 Laplace 变换核对，采用
$$
             B_X(r)=\frac1{4\pi_{\rm c}r}
                         \int_0^\infty e^{-rM}M^4\,d\rho_{0,X}(M).
                                                                    \tag{4}
$$
(1) 左侧的质量边际为 $dM$。其在 $(X,M)\mapsto(\sigma_t X,e^t M)$ 下的推前等于原测度的 $e^{-t}$ 倍。故换到 $(Y,u)=(\sigma_{-\log M} X,\log M)$，再乘 $e^{-u}$ 后，测度在 $u$ 上平移不变，边际为 $du$。对任一中心集合限制后，$u$ 边际仍平移不变并被 $du$ 支配，只能是常数倍 $du$。对单位区间取值就给唯一的概率 $\nu$，证 (1)。该证明对可能奇异的 $\rho_{0,X}$ 也成立。

## 整锥内的标准部分

只需处理 $K_*<\infty$。令 $H$ 是增广网的整未来锥闭实空间，取 $N=H\cap iH$。它是闭复子空间，约化中心实乘法、几何伸缩及正时向 Lorentz 群。亦约化全部平移。确实向未来平移将 $N$ 送入自身。对任一固定严格未来平移方向 $y$，$\xi\in N$ 和 $\eta\perp N$，函数 $\langle\eta,U(ty)\xi\rangle$ 在上半平面有界全纯，连续到实轴，在 $t>0$ 为零，故恒零。再取两未来平移之差即可。

写 $H_0=H\cap N^\perp$，则 $H=N\oplus H_0$ 按实空间直接分解。整锥的复张成稠密，故 $H_0$ 在 $N^\perp$ 上标准。[损失稿](deficit.md#整锥模期望给出虚部的极限)的第一图块 $R$ 在 $N$ 上为一，在 $N^\perp$ 上为 $(1+e^{-2\pi_{\rm c}D_+})^{-1}$，其中 $D_+$ 是 $H_0$ 的模生成元，采用 $D_+=-(2\pi_{\rm c})^{-1}\log\Delta$。因 $K_*<\infty$，预解积分给
$$
          \psi\perp N,\qquad
          \psi\in\operatorname{Dom}|D_+|^{1/2},\qquad
          \langle\psi,D_+\psi\rangle=K_*                            \tag{5}
$$
按型理解。具体由 $R\ge R_{s_0}$，$\log(x/(1-x))$ 的负部在 $\psi$ 的谱上可积。可用该稿的 $f_\lambda$ 预解积分在 $\lambda\ge1$ 的一段，正部由 $1/\lambda-1/(1+\lambda)$ 控制。其余由有限的整个积分控制，参见 [02 剩余谱律 (1)](../../20261211-ising-c4-02-entropy/loss/residual.md#有限损失蕴含标准性)。于是 $R=1$ 不得有 $\psi$ 分量。

令 $V_t=e^{itD_{\rm g}}$ 为按真实中心换元的伸缩群，尺度为 $e^t$。它保持 $H_0$，故与 $D_+$ 的酉群和模共轭 $J_+$ 对易。设
$$
              W_t=e^{itD_+}V_{-t}=e^{itL}.
$$
在 $N^\perp$ 上，用标准实空间的 Borchers 平移关系，两份模与几何群给相同的平移伸缩，故 $W_t$ 和所有平移对易。用同一关系，$J_+ U(y)J_+=U(-y)$，因反线性而保持动量的每一谱投影。中心实乘法保持 $H_0$，其谱投影约化模数据。于是若 $\mathsf B_f$ 表示中心乘法，$f$ 为有界实函数，
$$
        W_t^*\mathsf B_f W_t=\mathsf B_{f\circ\sigma_t},\qquad
          J_+\mathsf B_f J_+=\mathsf B_f,\qquad J_+ W_t J_+=W_t.
                                                                    \tag{6}
$$
这里的 $L$ 为两强交换生成元的联合谱差。它也与 $D_{\rm g}$ 强对易。

## 一条有界向量条带

设 $\mathcal L$ 为[单副本稿](../../20261211-ising-c4-02-entropy/balance/replica.md#投影)的共同时间轴迹波空间。因 $\psi\in N^\perp$，且所有 $V_t\psi$ 张成 $\mathcal L$，有 $\mathcal L\subset N^\perp$。$D_{\rm g}$ 在 $\mathcal L$ 上是参考 $D_0$，即 $h(E)\mapsto e^{3t}h(e^tE)$ 的生成元。令 $C$ 为轴谱上的逐点共轭。共同时间轴的比较图包含给
$$
          J_+e^{-\pi_{\rm c}D_+}g
                = - C e^{-\pi_{\rm c} D_0}g
                 \qquad(g\in\mathcal L\cap\operatorname{Dom}
                                            e^{-\pi_{\rm c} D_0}).
$$
负号是 $e^{i3\pi_{\rm c}}$。这份图包含在约化到 $N^\perp$ 后仍成立，因为比较图的两端都在 $\mathcal L$。置 $h=e^{-\pi_{\rm c}D_0}g$。联合谱给 $h\in\operatorname{Dom}e^{-\pi_{\rm c}L}$ 且 $J_+e^{-\pi_{\rm c}L}h=-Ch$。这类 $h$ 在 $\mathcal L$ 中稠密，右端等距，故闭图将等式延至全部 $\mathcal L$。

取 $\zeta=\psi/\|\psi\|$。该波在共同时间轴上为实，且 $D_{\rm g}$ 的一阶绝对矩有限，期望为零。由 (5)，$L$ 在 $\zeta$ 上的一阶绝对矩有限。于是
$$
 \begin{gathered}
       F(z)=e^{izL}\zeta,\qquad 0\le\Im z\le\pi_{\rm c},\\
       \|F(z)\|\le1,\qquad F(t+i\pi_{\rm c})=-J_+ F(t),\\
       \lim_{y\downarrow0}\frac{1-\|F(iy)\|^2}{y}
                          =2\langle\zeta,L\zeta\rangle=128K_* .
 \end{gathered}                                                      \tag{7}
$$
前两行由两边界等距及谱积分的 Hölder 不等式，内点全纯、闭带连续。最后一行用 $L$ 上的一阶绝对矩和负谱尾的指数矩。

## 中心测量及 Poisson 比较

在中心与质量联合变量上测
$$
                  Y=\sigma_{-\log M} X .
$$
因 $\zeta$ 的真空波按 (1) 只给 $M$ 和壳上空间动量的额外因子，$Y$ 的概率律恰为 $\nu$。没有质量零问题，可在其正交补把测量任意补成相同的常数概率。取有限组严格正、有共同正下界的函数 $a_j(Y)$，$\sum_j a_j=1$，先要求其沿流二次导数有界且连续。把乘法算子记为 $A_j$。按 (6)，两条边界上都有
$$
 \|A_j^{1/2}F(t)\|^2=\|A_j^{1/2}F(t+i\pi_{\rm c})\|^2
                  =p_j(t):=\int a_j(\sigma_t X)d\nu(X).
$$
这里仍用 $X$ 表示中心空间中的积分变量。

$\log\|A_j^{1/2}F\|^2$ 次调和。也可先投到任意单位向量方向应用标量对数模，再取上确界。宽 $\pi_{\rm c}$ 条带两边界的合并 Poisson 核在 $iy$ 为
$$
 K_y(t)=\frac{\sin y}{2\pi_{\rm c}}
          \left(\frac1{\cosh t-\cos y}+\frac1{\cosh t+\cos y}\right).
$$
由 $z\mapsto e^z$ 化到上半平面直接得到，积分为一。被比较函数有统一上界，边界给连续有界的 $\log p_j$，故可在截断条带应用最大值原理，左右远边的调和测度趋零。于是
$$
     \|F(iy)\|^2\le
        \sum_j p_j(0)\exp\!\left(\int_{\mathbb R}K_y(t)
                              \log\frac{p_j(t)}{p_j(0)}dt\right).
$$
每个指数中的积分为 $O(y)$。确实先用核的偶性把对数换成对称平均，在零点为 $O(t^2)$，远端有界，且
$$
           \frac{K_y(t)}y \ \longrightarrow\
                    \frac{\cosh t}{\pi_{\rm c}\sinh^2 t}
$$
并受这个极限的常数倍控制。展开指数一次，将 (7) 的最后一行代入，得到
$$
      128K_*\ \ge\
       \int_{\mathbb R}\frac{\cosh t}{\pi_{\rm c}\sinh^2 t}
                          \sum_j p_j(0)\log\frac{p_j(0)}{p_j(t)}\,dt .
                                                                    \tag{8}
$$
相对熵在对数展开之前不是逐项非负，故此处先作每一项的对称化，合并后再移除对称化。

为恢复完整相对熵，取一列递增有限 Borel 分割，生成中心空间的 Borel 代数。对每一分割，用相对于
$$
             \nu+\int_{\mathbb R}e^{-|t|}(\sigma_t)_*\nu\,dt
$$
的一次范数逼近其指示函数族。可先用中心紧空间上取值于单纯形的连续向量逼近，再沿流以正光滑近似单位卷积，最后混入任意小比例的均匀向量。故沿一子列，(8) 的 $p_j(0)$ 及几乎每一 $t$ 的 $p_j(t)$ 同时趋于相应分割概率。用有限相对熵的下半连续性及 Fatou 即得每一分割的上盖。沿分割加细，离散相对熵增至完整相对熵。具体以两概率之和为参考，两个密度的条件期望收敛到各自密度，应用非负函数 $x\log(x/y)-x+y$ 的条件 Jensen 和 Fatou 即得。单调收敛证明 (2)。

## 单切线密度与游走

(2) 有限时，$\nu\ll(\sigma_t)_*\nu$ 对几乎所有 $t$ 成立。配合负时间，几乎所有 $t$ 均为等价。等价的时间构成加法子群，满测加法子群为全轴，故所有 $t$ 都等价。按 (1) 用 $e^{-M}M^4/24$ 积分，所得中心测度由 (4) 恰为 $B\,d\pi/m$，同时与 $\nu$ 等价。取 $w=d\nu/d\pi$，用 $\pi$ 的不变性回到 (1) 得 (3)。于是
$$
        B(X)/m=\int_0^\infty\frac{e^{-M}M^4}{24}
                       w(\sigma_{-\log M}X)\,dM .
$$
若 $0<\gamma<1$ 且 $\int B^\gamma\,d\pi<\infty$，凹性与不变性给 $\int w^\gamma\,d\pi\le\int (B/m)^\gamma d\pi$。同样，任意输入平均都可直接从 (2) 读出较弱但无需先求质量密度的形式
$$
     128K_*\ \ge\
       \int_{\mathbb R}\frac{\cosh t}{\pi_{\rm c}\sinh^2 t}\,
          \operatorname{Ent}\!\left(
            B\,d\pi/m\,\middle|\,
                 (B\circ\sigma_{-t})\,d\pi/m\right)\,dt .
                                                                    \tag{9}
$$
用上式表示 $B\,d\pi/m$ 为 $\nu$ 的共同随机时间推前，再用相对熵的联合凸性即可。

这里的上盖仍容许 $K_*>0$。它给[真实软跳跃 (7)](cut.md#真实软窗)的负极限以定量下盖，也说明若单切线传递的奇异部分有正权，则必须处理 $K_*=\infty$ 的分支。
