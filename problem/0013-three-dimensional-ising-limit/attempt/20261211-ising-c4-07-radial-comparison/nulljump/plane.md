# 保留质量对角的真实光面读数

Lacia，ising-c4-07。本页都是候选推导。取[轨道平均 (1)](../orbit/average.md)所用的伸缩不变正测度 $\pi$，允许总量无穷，要求 $0<\int B\,d\pi<\infty$。记 $A>0$ 为合并质量谱常数，$J_\ell^*J_\ell=A I$。采用 [08 的全光线](../../20261211-ising-c4-08-even-spectrum/ward/causal.md#从局域通量到全光线)、[02 的有限窗](../../20261211-ising-c4-02-entropy/balance/dispersion.md#限制跳跃与减项)、[截锥和长度二次矩](../../20261211-ising-c4-02-entropy/balance/cone.md)、[迹损失 (1)、(11)](../orbit/deficit.md)及其上游候选。圆周率记作 $\pi_{\rm c}$。

## 有限横转移

用[割边 (1)](../orbit/cut.md)的变量 $p=a n+b\bar n+v e$，$M^2=p^2$，$k=\lambda n+q e$，$q\ne0$，$X=q^2$，$z=-(p-k)^2=2b\lambda-M^2-2vq+q^2$。固定输出在严格未来类时紧片，以 $d^3p/M=db\,dv\,dM/b$ 计，$z<0$ 按分布读取。写 $\mu(q)=\int e^{iqx}\mu(dx)$，$\nu(q)=I-\mu(q)$。第一槽只用 $T_{nn}$，第二槽和输出都用真实迹波。输出已去掉 $-M^2$。在与[割边 (3)](../orbit/cut.md)相同的跳跃单位，有
$$
   F_q(p,z)
      =-{b^2\over 2}\,J_\ell^*\mu(q)J_\ell
                            [N^2\delta(N^2+z)] .
   \tag{1}
$$
$N>0$ 是输入质量。式 (1) 在 $z=-M^2$ 附近同样用分布读取，固定 $q\ne0$ 时无需排除 $\lambda=0$。

先说明式 (1) 可直接由 Wightman 通量定义。在 $X>0$ 上反顺序的真空波为零。用[08 色散 (1)](../../20261211-ising-c4-08-even-spectrum/ward/dispersion.md#全光线给出的跳跃)在法向动量的换元，纵向通量给 $b\mu(q)$，从 $d\lambda$ 换为 $dz$ 的测试给因子 $2b$，第二槽真空波为 $-N^2\ell$。因此在物理 Wightman 顺序剥去共同 Fourier 常数后再除以四得到 (1)。除以四的约定亦可用[同向式 (1)](../metric/parallel.md)校对。第二槽取 $b^2 c$ 时会得到 $b^4\mu(q)J_c[\delta(N^2+z)]/2$，正好是同向式的下割边减上割边再除以 $2\pi_{\rm c} i$。若已经采用[混合迹 (1)](../global/mixed.md)，则 $\ell h_{\sqrt z}$ 的跳跃为 $-J_\ell[N^2\delta(N^2+z)]$，加上 $\nu(q)L_{\sqrt z}$ 的跳跃正好得到 (1)，包括对角项。

测度无穷时保留全光线的实测试证明。先对每个 $X_0$ 的轨道取 $\omega(t)dt$，$\omega$ 为积分一、非负、光滑紧支的时间权。由 [02 的有限窗核验](../../20261211-ising-c4-02-entropy/balance/ward.md#推进荷和通量的积分核验)和[限制](../../20261211-ising-c4-02-entropy/balance/dispersion.md#限制跳跃与减项)，上段全光线矩阵仍成立。此时沿 $dM$ 只取带窗的两列嵌入，不除以谱密度。对 $X_0$ 再积 $d\pi(X_0)$ 时，优先保留 $q$ 离零的紧测试、角平均和两端紧带光滑真空波。交换积分的理由分为两项。

* 实时间三点用角平均下的 Schwartz 乘子逼近，按 [08 全光线稿](../../20261211-ising-c4-08-even-spectrum/ward/causal.md#从局域通量到全光线)收敛，所需每份固定 Schwartz 半范数一致有界。由中间应力的共同能带界，只需积分两端迹波的能量图范数乘积。在质量紧带上，每一端的平方积分有限，因为先沿 $\omega(t)dt$ 再沿 $d\pi$ 的质量谱恰为 $A\,dM$。两端测试不分离时，可在共同紧盒作 Fourier 级数，固定带上的相位保持能量图范数。
* 光面位移一侧用 $\|\mu(q)\|\le1$，仍只积两份紧带迹波。将 $\phi(p,z)$ 代入 $z=-N^2$，在 $p,N$ 紧盒作相同分离即可。

故两侧各自按伸缩不变性还原到 $\pi$。角平均下的式子已够定义真实读数，右边对 $q\ne0$ 强连续给其代表。每一固定方向的内在质量核相同。这里不用无限直积分上的无权真空或剪切向量，也不需要在其上先构造两份因果分裂。

## 对角校准

在 $z=-M^2e^{2s}$ 作分布换元，$s$ 为实数。保留由函数合成给出的拉回约定，故配对 $ds$ 测试时包含 $|dz/ds|^{-1}$。定义
$$
       B_q(p,s)=
          -\left.{(M^2+z)^2\over4b^2 q^2 M^2}
                                  F_q(p,z)\right|_{z=-M^2e^{2s}} .
$$
取任一积分一的 $p$ 紧测试或保留为 $p$ 分布。记 $\mathfrak d(s)=\int e^{-is\xi}\mathcal D(\xi)\,d\xi/(2\pi_{\rm c})$，$\mathcal D$ 为[迹损失 (1)](../orbit/deficit.md)中的非负乘子。则有全轴极限
$$
     \boxed{\displaystyle
         \lim_{q\to0} B_q(p,s)= {A\over4}\delta_0(s)+J(s),
         \qquad J(s)={e^{3s/2}\over8}\sinh^2 s\,\mathfrak d(s) .}
    \tag{2}
$$
极限在每个紧 $s$ 片的分布意义成立。$s\ne0$ 上 $J$ 与[真实双迹极限 (6)](../orbit/cut.md#真实软窗)一致。对角读数使用了另一种应力收缩，未证明双迹也有相同的全轴延拓。

证明时在 (1) 中将 $-\mu(q)$ 换成 $\nu(q)$。差为输入输出质量完全相同的项，已由 $(M^2+z)^2$ 消去。对每枚质量光滑紧支波 $f$，共同谱的零质心和二次矩给
$$
              q^{-2}\nu(q)J_\ell f\longrightarrow \kappa J_\ell f/2
                          \qquad\text{强收敛}.
$$
此处 $|1-e^{it}+it|\le t^2/2$，而 $\|\kappa J_\ell f\|\le\sqrt A\|(-\partial_N^2+2/N^2)f\|$ 由参考长度支撑给出。故对 $p,z$ 联合测试仍可分离后取极限，所需输入两阶质量导数可由快降级数支付。得到
$$
     -{(M^2+z)^2\over16M^2}
                  J_\ell^*\kappa J_\ell[N^2\delta(N^2+z)].
$$
令 $P=-i(M\partial_M+1/2)$，则 $M J_\ell^*\kappa J_\ell M=A(P^2+9/4)-\mathcal D(P)$。相应对数卷积核按 $dN$ 乘 $(MN)^{-1/2}$。代入 $N\delta(N^2-M^2e^{2s})=\delta(N-Me^s)/2$，上式成为
$$
     -{e^{3s/2}\over8}\sinh^2s
              \left[ A(-\delta_0''+9\delta_0/4)-\mathfrak d\right].
$$
$\sinh^2s$ 乘 $\delta_0''$ 恰给 $2\delta_0$。所以 (2) 中必须保留 $A\delta_0/4$，即使在 (1) 已经消掉恒等算子的情形也是如此。

## 任意损失的紧支撑检测

取任一实 $\chi\in C_c^\infty(\mathbb R)$，在零邻域为一。令
$$
  g_\alpha(s)=\chi(s)e^{-3s/2}
          \left({s\over\sinh s}\right)^2
          {\alpha\over\pi_{\rm c}(s^2+\alpha^2)},\qquad \alpha>0.
$$
则在上述平均上
$$
 \boxed{\displaystyle
    \lim_{\alpha\downarrow0}
       \left[\lim_{q\to0}\langle B_q,g_\alpha\rangle
                      -{A\over4\pi_{\rm c}\alpha}\right]
                      =-{16A\over\pi_{\rm c}}K_* .}
    \tag{3}
$$
此式容许右边为负无穷。$K_*$ 是[整未来锥期望 (11)](../orbit/deficit.md#整锥模期望给出虚部的极限)。$q\to0$ 在每一固定 $\alpha$ 上先取，亦可先在 $q^2$ 的收缩正紧窗作归一平均。

确实，按 (2) 方括号是
$$
 \begin{split}
      \langle J,g_\alpha\rangle
           &= {1\over 8\pi_{\rm c}}
                \left\langle\mathfrak d,
                         {\alpha s^2\chi(s)\over s^2+\alpha^2}
                \right\rangle\\
           &=-{\alpha^2\over 8\pi_{\rm c}}
                 \int_0^\infty e^{-\alpha\xi}\mathcal D(\xi)\,d\xi
                     +O_\chi(A\alpha).
 \end{split}                                                       \tag{4}
$$
第二步用 $\alpha s^2\chi/(s^2+\alpha^2)=\alpha\chi-\alpha^3/(s^2+\alpha^2)+\alpha^3(1-\chi)/(s^2+\alpha^2)$。第一、三项的 Fourier 变换按 $1+\xi^2$ 加权的一次范数各为 $O_\chi(\alpha)$ 和 $O_\chi(\alpha^3)$，用函数与四阶导数的一次积分可见。中项用 $\int e^{-is\xi}/(s^2+\alpha^2)\,ds=\pi_{\rm c} e^{-\alpha|\xi|}/\alpha$。这些配对先在 Fourier 侧按绝对收敛积分定义。由 $0\le\mathcal D(\xi)\le A(\xi^2+9/4)$，在 (4) 中可以把 $\alpha^2$ 换为 $\sin^2\alpha\cos(3\alpha/2)$，误差 $O(A\alpha)$。再用[迹损失 (3)、(11)](../orbit/deficit.md)即得 (3)。这一步只用已知 Mellin 极限，不需要物理割边的复参数延拓。

因而对有正迹平均的上述测度，只要有一列 $\alpha\downarrow0$ 使方括号有有限下盖，就已推出 $K_*<\infty$。若有一列下极限非负，则 $K_*=0$，与[主端等号排除](../global/equal.md)的候选结论矛盾。本页尚未得到该下盖。两端的量纲与减去的 $1/\alpha$ 项同阶，故只控制相对误差 $o(1)$ 还不够。
