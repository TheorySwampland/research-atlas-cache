# 有两侧空隙的差分球壳，内外全记录的条件交叉比

用[差分恢复 (1)–(3)](contrast.md)、[薄球层 (1)](band.md)、[球面传递][sphere]、[球面分隔][germ]和[任意实场比较][odds]的候选输入。取三维固定端，$p=3-2\Delta$。记 $U$ 为 $a<|x|<b$，其中 $a=1+\theta,b=4-\theta$，$0<\theta<1/4$。内端 $A$ 读整个单位球，外端 $B$ 读半径四以外的全部。数据 $Y$ 仅读 $U$ 及独立随机数，其中包含
$$
     X(x)-X(x+\epsilon e)+\epsilon^{p/2} W(x)
$$
在两点均留在 $U$ 的所有位置上的报告，$W$ 为独立白噪声。允许另加 $U$ 内任意观测，这些观测同样不得从两条空隙或两端取信号。额外观测可与差分报告共享噪声。

## 结论

记两端给定 $Y$ 后的联合律相对于给定后边际积的密度为 $p_Y$。存在 $C,\nu>0$ 使
$$
     \boxed{\displaystyle
           E \|\log p_Y\|_\infty
                    \le C \exp(C\theta^{-3})\,\epsilon^\nu ,
                                      \qquad 0<\epsilon<1 .}         \tag{1}
$$
左端先对两端全部图样取本质上确界。特别可令空隙的相对宽度按比 $|\log\epsilon|^{-1/3}$ 慢的速度趋零。此处不要求差分给定后的模型仍铁磁。下面实际只使用了局部构造的 (2) 型预测误差，任一能在支撑外 $O(\epsilon)$ 缓冲内实现相同误差的数据均可用。

## 用一圈薄报告预测边界核

以 $\xi=\Sigma_a$ 表示内圈，$Z=\Sigma_{1+\theta/2}$ 是内空隙中点。将球面按相应的磁单位换到同一概率空间 $(\Omega,\pi)$。从 $\xi$ 预测 $Z$ 的条件密度作为 $L^2(d\pi)$ 值随机向量记为
$$
             F(\xi)(z)=K_{\rho}(z,\xi),\qquad
                       \rho=\log(a/(1+\theta/2)).
$$
$K$ 是[径向 Markov 核][sphere]。以后用 $C_\theta$ 泛指 $C\exp(C\theta^{-3})$ 型上盖，常数或固定次幂均可吸收。对球半径在 $[1/2,5]$、间距至少 $c\theta$ 的两层，有 $C_\theta^{-1}\le K\le C_\theta$。确实，在原格用直径为间距固定小倍数的至多 $O(\theta^{-3})$ 枚块切一端，逐块写条件比。此前已定的图样等价于施加实场极限，[实场交叉比][odds]每次给固定代价。传到有限分类及整套资料即可。只需对所用的固定比例 $c>0$。

令 $V=\Sigma_{a+3\delta}$，$s=\log(1+3\delta/a)$。则 $F_*(V)=K_{\rho+s}(\cdot,V)=E[F(\xi)\mid V]$，
$$
       E\|F(\xi)-F_*(V)\|_2^2
         =\sum_{\lambda}(e^{-2\rho\lambda}-e^{-2(\rho+s)\lambda})
         \le C_\theta\delta .                                      \tag{2}
$$
按重数求和，用 $\lambda e^{-2\rho\lambda}\le C\rho^{-1}e^{-\rho\lambda}$ 及半时间核的 Hilbert–Schmidt 界。这里 $\delta$ 充分小，且 $V$ 仍在 $U$ 内。

取[薄球层](band.md)的白报告 $T$，只在 $a+\delta<|x|<a+2\delta$，精度 $l^{-p}$。记 $\eta=C_N l^{-3}(l/\delta)^N$。由该稿第一行，
$$
     E\langle E[F(\xi)\mid T], E[F_*(V)\mid T]\rangle
                     = E\|F_*(V)\|_2^2+O(C_\theta\eta).
$$
左侧是按给定 $T$ 的两边际积求 $F_*(V)(Z)$ 的均值，因 $E[F(\xi)\mid T]$ 是 $Z$ 的条件密度。换成真联合律时恰为右侧主项。用 $2\langle u,v\rangle\le\|u\|^2+\|v\|^2$ 和 Jensen 得
$$
         E\|F-E[F\mid T]\|_2^2
                           \le C_\theta(\delta+\eta).              \tag{3}
$$

## 模拟白报告只需有限个磁窗

将 $T$ 换为[薄球层第二行](band.md)的分片版本 $T_h$。对 $Y$ 应用局部估计 $Z_\epsilon$，按 $L^2$ 归一化的交片指示窗投影，乘 $l^{-p/2}$，再加独立白噪声，余下方向只放白噪声，得 $\widetilde T_h$。$\epsilon$ 足够小且 $C\epsilon<\delta$ 时只用 $U$ 内资料。交片指示可按 [差分上盖 (2)](contrast.md) 由光滑窗逼近。对同一真实原场及局部估计用同一协方差的高斯平移比较，至多 $C h^{-3}$ 个坐标，故
$$
   \|\mathcal L(Z,T)-\mathcal L(Z,\widetilde T_h)\|_{\rm TV}
   \le C_N l^{-3/2}\big[(h/l)^{(3-4\Delta)/2}+(l/\delta)^N\big]
                       +C(l^{-p}\epsilon^p h^{-3})^{1/2}.           \tag{4}
$$
此处只需模拟和 $Z$ 的联合律，并不需要带 $V$ 的三元估计。这一点允许在薄报告近边用磁窗估计。

对任何从 $U$ 读出的报告 $Q$，$Z$ 的条件密度为 $u_Q=E[F\mid Q]$，有 $\|u_Q\|_\infty\le C_\theta$。$E\|u_Q\|_2^2$ 等于下式对所有 $|\phi|\le C_\theta$ 取上确界，
$$
               E\left[2\phi(Z,Q)-\int\phi(z,Q)^2\,d\pi(z)\right].
$$
因而换用 (4) 的联合律只付 $C_\theta$ 乘该式的总变差上盖。完整 $Y$ 又比 $\widetilde T_h$ 更有信息，故 (3) 可换到 $Y$，右侧另付这笔费用。

取 $z=3-4\Delta$，并置
$$
  c_1=p/6,\quad c_2=\frac{z c_1}{2(3+z)},\quad
  h=\epsilon^{c_1},\quad l=\epsilon^{c_2},\quad
  \delta=\epsilon^{c_2/2}.
$$
现在 $h/l\to0$，$l/\delta\to0$，$l^{-3}(h/l)^z$ 以及 $l^{-p}\epsilon^p h^{-3}$ 都有严格余幂。取固定大 $N$ 后即得
$$
                       E\|F-E[F\mid Y]\|_2^2
                                   \le C_\theta\epsilon^\nu .       \tag{5}
$$
在外空隙用反方向的三层作同样证明。

## 全端点比

内端给定 $\xi$ 的密度为 $K_A(A,\xi)$，它只依赖 $A$ 在单位面上的迹。利用空隙中点分解，
$$
     K_A(A,\xi)=\int K_{\log(1+\theta/2)}(A,z)F(\xi)(z)\,d\pi(z).
$$
所以给定 $Y$ 以后，$K_A$ 减去其条件均值，作为关于端点 $A$ 的函数，其本质上确界至多 $C_\theta\|F-E[F\mid Y]\|_2$。外端 $K_B$ 同理。由分隔，两端给定整份 $U$ 资料后独立，且分别只用相应边界。因此 $p_Y-1$ 的分子是两核在给定 $Y$ 后的条件协方差，分母为两均值之积。密度、两均值及它们的倒数均受 $C_\theta$ 控制。用 Cauchy 与两端 (5) 得 (1)。此推导保留了对图样取上确界和对真报告取平均的次序。

[sphere]: ../../20261211-conformal-locality/radial/space.md
[germ]: ../../20261211-ising-c4-05/globe/germ.md
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
