# 加权饱和测度控制不同零集族的价格

沿用 [统一重数 (1)–(5)][price] 的题定模型、固定数据、价格紧区间 $I$、版本及全部候选前提。这里不预设两份极限的测度等价性。对任一可行 $(d_0,\mu)$，设
$$
 T_d(\sigma)=(d+\zeta S'_\sigma)^{1/3}\sigma,\qquad
 \Omega_\mu=T_{d_0}(\mu)
       =c_*^{-1/3}\mathcal L_\mu^{1/3}Z_\mu\mu .
$$
末式是 [饱和等式 (1)][equal]（版本 `4069585b`）在固定模型上的直接运用。$\Omega_\mu$ 只依赖饱和数据，不依赖等价类中的代表，另一种读法见 [同类离散 (3)][class]。记 $a_{\mu,d}$ 为统一重数稿的 $a_d$，$\nu_{\mu,d}=a_{\mu,d}\mu$，即 $T_d(\nu_{\mu,d})=\Omega_\mu$。

## 结论

两份可行 $(d_0,\mu)$、$(d_1,\mu')$ 的总变差距离 $\Delta=\|\Omega_\mu-\Omega_{\mu'}\|_{\rm TV}$ 给出
$$
 \boxed{\quad
 \sup_{d\in I}\|\nu_{\mu,d}-\nu_{\mu',d}\|_{\rm TV}\le C\sqrt\Delta,
 \qquad
 \sup_{d\in I}|F_\mu(d)-F_{\mu'}(d)|\le C\Delta^{1/4}.
 \quad} \tag{1}
$$
特别 $|F_\mu(d_1)|\le C\Delta^{1/4}$。故以同一 $\Omega_\mu$ 为心、总变差半径 $r\in(0,1]$ 内，全部可行价格由至多 $N$ 个长度 $C' r^{1/(4N)}$ 的区间覆盖，$N$ 同 [统一重数 (3)][price]。若 $r$ 不够小则增大 $C'$。此处取全变差范数为变差测度的总质量。

## 反解的稳定性

固定略大于 $I$ 的正紧区间 $J$，任取 $d\in J$。简记 $\sigma=\nu_{\mu,d},\ \tau=\nu_{\mu',d}$，$\rho=\sigma+\tau$，$m=d\sigma/d\rho,n=d\tau/d\rho$。写 $P=d+\zeta S'_\sigma,\ R=d+\zeta S'_\tau$，$b=P^{1/3}m,\ e=R^{1/3}n$。这两份价格在各自源上由 [统一重数 (1)、(4)][price] 及 $a_d$ 的上下盖一致控制。交叉项可积，因为 $S$ 为各层平移平均胞质量四次幂之和，逐胞 Hölder 再对全部胞层求和，得 $DS(\sigma)[\tau]\le4 S(\sigma)^{3/4}S(\tau)^{1/4}$。故 $P,R$ 在 $\rho$ 几乎处处都有限，$b,e$ 共同有界。由凸性，
$$
 \int(P-R)(m-n)\,d\rho\ge0 .
$$
令 $M=\max(m,n)\ge1/2$。在 $m\ge n$ 时 $b^3-e^3=(P-R)M^3+R(m^3-n^3)$，反之末项系数换成 $P$。于是
$$
 d\int(m-n)^2\,d\rho
  \le\int \frac{(b^3-e^3)(m-n)}{M^3}\,d\rho
  \le C\int|b-e|\,d\rho=C\Delta .
$$
对 $|m-n|$ 用 Cauchy 得到 (1) 首项，在 $J$ 上仍成立。

沿实轴，$B$ 对总变差有统一 Lipschitz 界。由 [删根 (1)][contact] 和 $0\le b_Y\le1$ 先对共同磨光的两个输入沿线段积分，再用 [传递 (6)][station]。对 $P_d$，凸性把差夹在两个端点的导数之间。若 $P_d(\sigma)\ge P_d(\tau)$，只需在 $\sigma$ 上使用 $P$ 的上盖，
$$
 0\le P_d(\sigma)-P_d(\tau)
       \le\int P(m-n)\,d\rho
       \le C\int(m-n)_+\,d\rho .
$$
反向同理。因此 $\|\Phi_\mu-\Phi_{\mu'}\|_{C(J)}\le C\sqrt\Delta$。用 [统一重数稿的共同复邻域][price] 得实轴的统一二阶上盖，以步长 $\Delta^{1/4}$ 的差商比较导数，再用 (1) 首项比较质量，得次项。$\Delta=0$ 直接比较同一实函数，$\Delta$ 较大时使用一致上盖。

## 只用弱距离时

在一族可行极限上，若额外已知 $S$ 和 $Y$ 三点能量的细尾各自一致趋零，则对任意度量紧支有限质量测度弱收敛的距离 $d_w$，
$$
 d_w(\Omega_{\mu_n},\Omega_{\mu'_n})\to0
   \quad\Longrightarrow\quad
 \sup_{d\in I}|F_{\mu_n}(d)-F_{\mu'_n}(d)|\to0 .
 \tag{2}
$$
由两列有限测度的质量共同有界，取子列，使加权测度有同一弱极限。固定 $d\in J$，再令 $\sigma_n=\nu_{\mu_n,d},\tau_n=\nu_{\mu'_n,d}$ 弱收敛到 $\sigma,\tau$。因乘子有共同上盖，所述两项尾紧保持。目标 $T_d$ 在这种列上连续。事实上取 $S$ 有限层，核为紧集上的连续函数，导数密度局部一致收敛。未取层的误差由
$$
 \int (\zeta S'_{>l,\sigma_n})^{1/3}\,d\sigma_n
       \le |\sigma_n|^{2/3}(4\zeta S_{>l}(\sigma_n))^{1/3}
$$
一致消去。故 $T_d(\sigma)=T_d(\tau)$。这些极限有有限 $S$，且价格在各自源上仍有同一上盖，后者先在固定有限层传递测度序再单调取极限。前节不等式给 $\sigma=\tau$。由 [传递 (6)][station]、逐固定层奖励传递及 $S$ 的尾紧，得到 $\Phi_{\mu_n}(d)-\Phi_{\mu'_n}(d)\to0$，质量差同样趋零。共同复邻域上的一致上盖将这两个固定 $d$ 结论提升为 $I$ 上的函数和一阶导数一致收敛，得到 (2)。

## 并源距离的连续性及缺口

记 $C,D$ 如 [并源判别 (1)][union]。由 [极限变分 (4)][station] 取 $v=1$，只留 $\epsilon Q_X$ 的下降项，得
$$
 0\le C(\mu)-Q_X(s\mu)\le C_0 s^{-2}
 \quad (s\ge s_0).
 \tag{3}
$$
常数可统一于 $I$，因为精确上盖是 $P_{d_0}(\mu/\sqrt{1-c_*/s^2})-P_{d_0}(\mu)$，而 $|\mu|,S(\mu)$ 共同有界。对并源同样有 (3)，常数倍增即可。确实在 $t>s$ 时，$Q_X(t(\mu+\mu'))-Q_X(s(\mu+\mu'))$ 由 GHS 至多为各自 $s$ 到 $t$ 的增量之和，再令 $t\to\infty$。

因此在 $Y$ 三点尾紧的可行列上，固定剂量传递及 (3) 给出 $D$ 沿两份弱收敛列的收敛。两个极限处的 $C$ 仍沿极限测度定义，先固定 $s$ 再送大即可。若再知道所取的价格和极限源对构成闭集，且有上述共同 $S$ 尾紧，则
$$
 D(\mu_n,\mu'_n)\to0
  \quad\Longrightarrow\quad
 \sup_{d\in I}|F_{\mu_n}(d)-F_{\mu'_n}(d)|\to0 .
 \tag{4}
$$
确实任取子列，再取价格收敛和相应源弱收敛的子列。闭性使极限可用 [并源判别 (1)][union]，故两份极限的 $\Omega$ 相同。$T_{d_0}$ 的传递对变化但收敛的 $d_0$ 也成立，再用 (2)。跨价格共同选权和一簇闭合极限见 [紧参数选权 (1)–(5)](compact.md)。

本页未排除饱和解。在共同三点尾紧下，把两份可行源按弱拓扑靠拢可以使 $D$ 趋零，却可能同时使两价格趋于同一点。要由 (3) 和统一重数界得到反证，还须在一个固定正长度的价格集合上让全部并源增量共同趋零，或另证比价格聚合速度更强的估计。没有将同支撑闭包或双向弱逼近替换成这项输入。

[price]: price.md
[union]: union.md
[equal]: ../../20261211-ising-c4-10-replica-coupling/tilt/equal.md
[class]: ../../20261211-ising-c4-10-replica-coupling/tilt/class.md
[station]: ../../20261211-ising-c4-09/diffuse/station.md
[contact]: ../../20261211-ising-c4-09/polar/contact.md
