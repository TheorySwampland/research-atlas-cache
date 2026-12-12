# 任一实际切线上排除非真空偶零质量壳

采用[物理零壳](shell.md)、[推进稿](boost.md)至式 (6)、[跨纤维虚时紧性](transfer.md) 和[原函数稿](primitive.md)的候选前提。以下不需要任何伸缩不变概率，也不需要初始切线回归。

**结论。** 对于每一枚实际磁切线 $X$，设 $D_X,\mathbf P_X$ 为物理 Wightman 能量和空间动量，$\mathcal H_X^+$ 为翻号偶空间，则
$$
          \boxed{\quad
      \mathbf1_{\{D_X^2=|\mathbf P_X|^2\}}\mathcal H_X^+
                                   =\mathbb C\Omega_X .\quad}      \tag{1}
$$
在任意实际切线族概率的直积分上，右端相应为标签函数乘各纤维真空。没有结论称 $M>0$ 部分离零有隙。

## 强收敛下的固定变换

若 $Y_j\to Y$，则[两面核](kernel.md)末节给 $e^{-sD_j}$ 在强收敛向量上的强收敛。由此固定实时间平移 $e^{itD_j}$ 亦然。确实对强收敛输入 $\xi_j\to\xi$，
$$
  \limsup_j\|\mathbf1_{\{D_j>H\}}\xi_j\|
       \le (1-e^{-1})^{-1}\|(1-e^{-D_Y/H})\xi\|\longrightarrow0 .
$$
在有界能段上将 $e^{itE}$ 作为 $e^{-E}$ 的连续函数，先延到 $[0,1]$，保持模至多一，再用多项式一致逼近。空间平移、旋转和翻号对面柱测试直接强收敛且等距。零时面磁指数酉乘法也在强收敛向量上强收敛，由柱测试稠密性即可。故[磁网 (5)][energy] 中各个固定时刻的指数酉及其任意固定有限乘积在真空上的向量、伴随乘积在真空上的向量都强收敛。

## 固定源，允许目标趋于别的切线

反设某个 $X$ 有 $P_{0,X}\ne0$。取[壳稿](shell.md)的有限角谐局域实偶向量 $z_X$，消失阶 $m$，沿 $\omega_*$ 的首系数 $a_*=a_{m,X}(\omega_*)\ne0$。取 $\epsilon_j\downarrow0$，对每一项按[推进 (5)–(6)](boost.md) 选足够大的 $L_j$，使 $d_{X,L_j,\epsilon_j}\le\epsilon_j$ 且 (6) 的括号至多 $2\epsilon_j$。取子列使 $Y_j=\sigma_{\log L_j}X\to Y$，由实际切线集的紧性与伸缩作用，$Y$ 仍是实际切线。写 $Z_j(f)$ 为[推进 (4)](boost.md)，$a_j=W_{X,L_j}a_*$。对每个固定实紧支光滑 $f$，
$$
 \|Z_j(f)-(i q_+)^m\widehat f(q)a_j\|\to0,\qquad
         \|a_j\|=\|a_*\|,\qquad q_+=q\cdot d,\quad d=n_-/2 .        \tag{2}
$$
第二项是 $Y_j$ 零质量壳的向量。第一项 $Z_j(f)$ 的局域性来自真实自伴元的实平移积分，支撑至多增大 $O(\epsilon_j)$。由 (2) 及 $\widehat f$ 的衰减，它满足[跨纤维稿 (8)](transfer.md) 的统一高能尾界，因而在变化的面空间上有强收敛子列。这正是与固定目标的[不变概率论证](boost.md)的区别。

## 共同的标量壳等距嵌入

写 $\mathfrak h=L^2(\mathcal C_+,d\mu)$，$\zeta_f=(i q_+)^m\widehat f(q)$。光滑紧支复测试的 $\zeta_f$ 在 $\mathfrak h$ 中复张成稠密。与它们正交的向量乘 $q_+^m d\mu$ 给温和分布，其 Fourier 变换消去全部测试，且 $q_+=0$ 的射线零测。亦可用实测试的复张成。定义等距嵌入 $I_j:\mathfrak h\to\mathcal H_{Y_j}$ 为乘 $a_j/\|a_*\|$ 再按 (1) 的标量壳表示嵌入。由 (2) 和上节，在可数稠密表上同时抽取强收敛子列，保持 Gram 矩阵。故有等距嵌入 $I:\mathfrak h\to\mathcal H_Y$，所有 $\eta\in\mathfrak h$ 均有
$$
                            I_j\eta\longrightarrow I\eta
                         \quad\text{强收敛}.                       \tag{3}
$$
由首节，$I$ 交织全部平移、空间旋转，值域为翻号偶的非真空零质量波，因为这些关系在每个 $I_j$ 上成立。此处不需要证明任意推进在变化的 Hilbert 空间上强收敛。取 $L(f)=I\widehat f$。这给平移协变的温和向量值分布，满足 $\Box L=0$。

## 极端配对的传递

设实窗 $f$ 支在开区 $O$ 中，$B$ 是任意有限乘积，各因子为与 $\operatorname{supp}f$ 严格类空的小片上的实时间面磁指数酉。用相同的时刻与窗口在 $Y_j$ 取 $B_j$。当 $j$ 足够大，$Z_j(f)$ 中每个自伴插入的实际支撑都仍与各因子类空。故由局域性，
$$
     \langle Z_j(f),B_j\Omega_j\rangle
                   =\langle B_j^*\Omega_j,Z_j(f)\rangle .
$$
若平移积分支撑较大，就按 $f$ 的支撑细分成足够小的光滑实窗，逐片使用该式。由 (2)–(3) 与首节，极限给
$$
 \langle I\zeta_f,B\Omega_Y\rangle
                   =\langle B^*\Omega_Y,I\zeta_f\rangle .           \tag{4}
$$
由空间旋转，(4) 对换成任意同归一化的未来零方向 $d$ 也成立，$I$ 保持不变。对固定小区内的全部有界磁网元及不同小区的有限积，按[磁网 (5)][energy] 的生成式与有界强星逼近即可。这里用的是对所有因子逐个类空的支撑余量，不要求将各因子放在同一楔中。

取[原函数稿](primitive.md)的截锥 $O$，使所有磁因子的支撑都与该锥类空。原函数稿的 $m$ 次有限原函数对每个有限截断均紧支于此锥，故可将 (4) 用在这些原函数上，再用向量范数收敛得到 $L(f)$ 本身的极端等式。由原函数稿的 Gevrey 互换、齐次波消去与 Tomita 对偶，$f$ 支在 $Q_{s/2}$ 时有 $L(f)\in V_Y(Q_{2s})$。最后以同稿的低能界排除这种等距标量波。矛盾，证明 (1)。

若在 (4) 中直接使用全部严格类空配对，仍须确保原函数的支撑继续类空。因此上段先在截锥内取原函数，再用齐次波消去。全程没有把变化的菱形实空间的交视作强极限，也未对初始切线 $X$ 假定尺度律。

[energy]: ../../20261211-ising-kac-fold/modular/energy.md

## 贴近零质量的统一小量

由[不区分翻号的低能界](energy.md)采用 (1) 的完整非真空版本。记 $M_X=(D_X^2-|\mathbf P_X|^2)^{1/2}$。对固定 $t,R>0$ 有
$$
 \boxed{\quad
 \lim_{\delta\downarrow0}\ \sup_{\substack{X,\ z\in V_X(Q_R)\\
              z\perp\Omega_X,\ \|z\|\le1}}
      \|\mathbf1_{[0,\delta]}(M_X)e^{-tD_X}z\|=0 .\quad}             \tag{5}
$$
反设有违反列，取 $X_j\to Y$，由[跨纤维紧性 (1)](transfer.md) 可取 $e^{-tD_j}z_j$ 强收敛到中心化 $w\in\mathcal H_Y$。由本页首节，所有固定时空平移的矩阵元收敛。因此这些向量的物理平移谱测度弱收敛到 $w$ 的谱测度，由有限正测度的特征函数连续性定理，零总质量情况直接成立。对每个固定 $\delta>0$ 取前向锥中 $M\le\delta$ 的闭集，弱收敛给出上极限上盖。让 $\delta\downarrow0$，由 (1) 的完整版本和 $w$ 中心化得上盖零，矛盾。

任意固定 $H<\infty$ 可用 $\mathbf1_{[0,H]}(D_X)$ 替换 $e^{-tD_X}$，代价只乘 $e^{tH}$。由伸缩搬运，对任意长度 $l>0$，将 $R,t,H,\delta$ 分别改成 $lR,lt,H/l,\delta/l$，同一小量仍对 $l$ 一致。这里没有给出幂速率，也未解除能量限制。
