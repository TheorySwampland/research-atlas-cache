# 嵌套环带的条件互信息与端点常数

[原题](../../../problem.md)要求比较共同缝合约定下的球配分函数。这里给出一个单侧约化、一个允许近似融合的条件互信息下界，以及一个排除仅靠 split 性质和正间隔互信息识别圆盘常数的例子。尚未得到无条件证明。

关键是符号。若在红外大圆盘熵中多出一个正的常数，原有相对熵不等式就可能太弱。环带的条件互信息可减小这个常数。下面只对这一项取下界，保留其余项的估计任务。

## 环带恒等式

先在具有共同张量切割的有限调节下工作，所有对数取自然底。带约束系统若使用边缘扩张，应先证实各区域的嵌套、纯性和偏迹在同一扩张中同时成立。单个区域的块分解不足以验证这一点。

取 $0<\lambda<1$，$r=(1-\lambda)R$，$s=(1+\lambda)R$。在 Poincaré 等时面取半球内域 $U=W_r$，外域 $V=W_s^{c}$，壳层 $\Xi=W_s\setminus W_r$。全局态纯时

$$
S(r)+S(s)=I(U:V)+S(\Xi).
$$

沿边界空间的极角四分壳层前，先分出中心 $O$。例如在 $z^{2}+|x|^{2}\in(r^{2},s^{2})$ 内取 $|x|\leq r/2$ 为 $O$，余部按角度依次记为 $A,B,C,D$。这样 $A,C$ 有正间隔。若直接将整个半球按角度剖分，两块会在 $x=0$ 处相接。令 $T=ABCD$，连接字母表示区域并，定义

$$
\begin{aligned}
P={}&I(U:V)+S(O\mid T)+I(A:C)\\
 &+S(ABC)+S(ACD)-S(A)-S(C),\\
C_{\mathrm{ann}}={}&I(B:D\mid AC).
\end{aligned}
$$

由 $S(O\mid T)=S(OT)-S(T)$ 和强次可加性所涉及的四项直接得到

$$
\boxed{S(r)+S(s)=P-C_{\mathrm{ann}}.}
\tag{1}
$$

其中 $S(ABC)+S(ACD)-S(A)-S(C)$ 在旋转对称时等于两倍的三段与一段开放弧熵之差。$S(O\mid T)$ 与它应按共同局部调节组合，分割 $O$ 的人为接缝不能独立取有限部。即使 $\lambda$ 固定，壳层与 $z=0$ 的交也有正面积，开放弧熵仍取决于无穷多微观自由度。

### 单侧约化

以下为条件命题。假定 (1) 在流和端点的同一相减中成立，先按题面移除 $a$ 再处理 $\epsilon$，人工接缝已消去。条件互信息的下界只可直接传给真实极限或极限下确界，不能传给任意减过发散正数的有限部。

记流相对于紫外端点的模能为 $K(R)$，熵差为 $S_{\gamma}(R)-S_{\mathrm{UV}}(R)$。假定已得到

$$
\begin{aligned}
D(R)&=K(R)-S_{\gamma}(R)+S_{\mathrm{UV}}(R)
\quad\text{凸},\qquad D(0)=0,\\
K(R)&=kR+e+o(1),\\
S_{\mathrm{IR}}(R)-S_{\mathrm{UV}}(R)&=uR+s_{*}+o(1),\qquad s_{*}=e+\Delta F .
\end{aligned}
\tag{2}
$$

末行只涉及两个固定点各自的角量子化和能量匹配，仍需在物理理论中证明。未假定流的大区域熵已经匹配红外端点。若只知 $(1-R\partial_{R})K\to e$ 且 $K$ 局部绝对连续，则由 $(K/R)'=-(1-R\partial_{R})K/R^{2}$ 从无穷远积分即得第二行。

在固定 $\lambda$ 的某列 $R\to\infty$ 上，以下估计已足够，记 $H=P_{\gamma}-P_{\mathrm{IR}}$，$J=C_{\mathrm{ann},\gamma}-C_{\mathrm{ann},\mathrm{IR}}$。设存在实数 $b$ 使

$$
\frac{H}{2R}\longrightarrow b,\qquad
\limsup(H-2bR)\leq 0,\qquad
J=o(R),\qquad
\liminf J\geq 0.
\tag{3}
$$

事实上，由 (1) 和 (2) 得到

$$
D(r)+D(s)=2(k-u)R-2\Delta F-H+J+o(1).
$$

凸性使 $D(t)/t$ 单调不减。上式左端除以 $2R$ 得到两个比值的固定正权平均，故两者的共同极限为 $k-u-b$。于是 $D(t)\leq(k-u-b)t$，代回即有

$$
2\Delta F\geq J-(H-2bR)+o(1).
$$

沿该列取极限即得所求。这里对 $J$ 只需次线性上界和常数级下界。若有界的 $C_{\mathrm{ann},\mathrm{IR}}$ 还含扇区以外的关联，证明扇区下界只能抵消相应一部分。

## 嵌套区域的下界

下面给出 (3) 中条件互信息下界的一种机制。它使用单侧量子通道和有限维读出，允许微观空间维数随调节任意增长。动机来自 [Levin，§III，式 (15)–(20)](https://arxiv.org/html/2408.04592v1#S3)。该文在精确融合下得到误差 $O(n^{-1/2})$，并在 §III.1 说明未处理近似融合。这里改用逐层混合的证明，在相同的精确融合情形得到 $O(n^{-1})$，近似情形只需对每个固定层数使误差趋零，无需随微观维数给出速率。

### 命题

先在有限维张量积中证明。取 $n\geq 2$，令 $X_1\supseteq\cdots\supseteq X_n$，$Y,Z$ 固定。令 $\rho_j$ 为 $\rho_1$ 在 $X_jYZ$ 上的限制，定义

$$
C_j(\nu)=I(X_j:Z\mid Y)_{\nu},\qquad c=C_1(\rho_1).
$$

用于 (1) 时，$X_1=B$，$Y=AC$，$Z=D$。每步选取一个从 $X_j$ 到 $X_{j+1}$ 的保迹完全正映射 $\Phi_j$，在 $YZ$ 上作用为恒等。定义

$$
\theta_j=\frac{2}{j+1},\qquad
\omega_1=\rho_1,\qquad
m_j=\theta_j\rho_j+(1-\theta_j)\omega_j,\qquad
\omega_{j+1}=\Phi_j(m_j)\quad(j<n).
$$

对每个 $2\leq j\leq n$ 设有从 $X_jYZ$ 到有限维矩阵的读出通道 $\mathcal{M}_j$，写 $p_j=\mathcal{M}_j(\rho_j)$，$q_j=\mathcal{M}_j(\omega_j)$。假定

$$
\begin{aligned}
\tfrac{1}{2}\|(\rho_j)_{X_jY}-(\omega_j)_{X_jY}\|_1&\leq\delta,\\
D_{\mathrm{q}}(p_j\Vert q_j)&\geq L,\\
\operatorname{Tr}\!\left[(p_j-q_j)^2q_j^{-1}\right]&\leq M.
\end{aligned}
\tag{4}
$$

$D_{\mathrm{q}}$ 表示量子相对熵，逆取在 $q_j$ 的支撑上，要求该支撑包含 $p_j$ 的支撑。则

$$
\boxed{
c\ \geq\ L-\frac{4M}{n+1}
-\delta\log\!\left(\frac{\mathrm{e}(n+1)}{2}\right).
}
\tag{5}
$$

### 证明

对二元系综 $(\theta_j,\rho_j),(1-\theta_j,\omega_j)$，记区域 $W$ 上的 Holevo 信息为

$$
\chi_W=S((m_j)_W)-\theta_j S((\rho_j)_W)-(1-\theta_j)S((\omega_j)_W).
$$

两态在 $YZ$ 上完全相同，因为通道只作用在 $X$ 上。于是有恒等式

$$
\theta_j C_j(\rho_j)+(1-\theta_j)C_j(\omega_j)
=C_j(m_j)+\chi_{X_jYZ}-\chi_{X_jY}.
\tag{6}
$$

各层有 $C_j(\rho_j)\leq c$，在 $j<n$ 时有 $C_j(m_j)\geq C_{j+1}(\omega_{j+1})$。这是条件互信息在非条件系统上经局部通道不增加，直接由等距扩张和强次可加性得到。整个论证不需要对 $Y$ 做单调性假设。

记 $h$ 为二元 Shannon 熵。由 [Audenaert，定理 14](https://arxiv.org/pdf/1304.5935#page=29)，$\chi_{X_jY}\leq h(\theta_j)\delta$。此处二元情形可直接验证。对任意状态 $\alpha,\beta$ 记 $N_t=t\alpha+(1-t)\beta$，$T_N(H)=\int_0^{\infty}(N+x)^{-1}H(N+x)^{-1}\,dx$，在联合支撑上取逆。因 $T_{N_t}(N_t)=1$，有 $0\leq T_{N_t}(\alpha)\leq1/t$。故

$$
-\partial_t D_{\mathrm{q}}(\alpha\Vert N_t)
=\operatorname{Tr}\!\left[(\alpha-\beta)T_{N_t}(\alpha)\right]
\leq \frac{\|\alpha-\beta\|_1}{2t}.
$$

从 $\theta$ 积到 $1$，再交换 $\alpha,\beta$ 并按权重相加，便是所用上界。

全区域的 Holevo 信息经读出只会减小。令 $p=p_j$，$q=q_j$，$\theta=\theta_j$，$m=\theta p+(1-\theta)q$。读出的 Holevo 信息满足

$$
\chi(p,q;\theta)=\theta D_{\mathrm{q}}(p\Vert q)-D_{\mathrm{q}}(m\Vert q)
\geq \theta L-\theta^2 M.
$$

这里对任意受 $q$ 支撑的状态 $v$ 有

$$
D_{\mathrm{q}}(v\Vert q)
\leq\operatorname{Tr}(v^2q^{-1})-1
=\operatorname{Tr}[(v-q)^2q^{-1}].
$$

在 $v,q$ 的两组本征基中，以 $v_i|\langle i\mid j\rangle|^2$ 为权重对 $\log(v_i/q_j)\leq v_i/q_j-1$ 求和即可。此式也说明 $L\leq M$。

令 $z_j=c-C_j(\omega_j)$，并约定 $z_{n+1}=c-C_n(m_n)$。由 (6) 得

$$
z_{j+1}\geq(1-\theta_j)z_j+\theta_j L-\theta_j^2 M-\delta h(\theta_j).
$$

在 $j=1$ 时 $\theta_1=1$，由 $L\leq M$ 亦成立，无需读出。又 $z_1=0$，$z_{n+1}\leq c$。将递推展开，第 $j$ 层的权重为

$$
w_j=\prod_{\ell=j+1}^{n}(1-\theta_\ell)=\frac{j(j+1)}{n(n+1)}.
$$

用 $\sum_j w_j\theta_j=1$，$\sum_j w_j\theta_j^2\leq4/(n+1)$ 及 $h(t)\leq t\log(\mathrm{e}/t)$ 即得 (5)。证毕。

### 允许近似的扇区识别

对同一族最外层态 $\rho_1$，设每个固定的 $n$ 均可选取嵌套区域、通道及比较态 $\sigma_j$，满足以下估计，误差 $\eta$ 在所需极限中趋零。这里 $T(\alpha,\beta)=\|\alpha-\beta\|_1/2$ 为迹距。

* $T((\sigma_j)_{X_jY},(\rho_j)_{X_jY})\leq\eta$。
* $\Phi_j$ 把 $\rho_j,\sigma_j$ 分别送到与 $\sigma_{j+1}$ 迹距至多 $\eta$ 的态。
* 同一层的有限维读出分别把 $\rho_j,\sigma_j$ 送到与固定矩阵 $p,q$ 迹距至多 $\eta$ 的态。

因为 $\theta_1=1$，有 $\omega_2=\Phi_1(\rho_1)$，故 $T(\omega_2,\sigma_2)\leq\eta$。由迹距收缩归纳得对 $2\leq j\leq n$ 有 $T(\omega_j,\sigma_j)\leq(j-1)\eta$。因此可取 $\delta=n\eta$，(4) 中 $p_j,q_j$ 到 $p,q$ 的误差至多 $n\eta$。若 $q$ 忠实，固定 $n$ 先令 $\eta\to0$，再令 $n\to\infty$，得

$$
\liminf C_1(\rho_1)\geq D_{\mathrm{q}}(p\Vert q).
\tag{7}
$$

若 $q$ 奇异，可先在读出后按固定概率 $\xi>0$ 用最大混合态替换输出，再令 $\xi\downarrow0$。由有限维相对熵的下半连续性仍得 (7)。不要求同时增大层数和移除调节，更不要求任何微观条件互信息的迹范数连续性。若比较态难以构造，(4) 本身只测试实际递推态的开放弧边缘态和全环有限维读出。

例如 $\rho_j$ 是扇区 $b$，$\sigma_j$ 是按概率 $\pi_a>0$ 加权的环带扇区混合。若单侧融合通道在扇区 $a$ 上按 $P_{sa}^{d}$ 产生下一层扇区 $d$ 的混合，且 $\sum_s\pi_s P_{sa}^{d}=\pi_d$ 对所有 $a$ 成立，取按 $\pi_s$ 随机选择的融合通道便满足第二项。对 $b$ 做二值判定，精确时 $p=(1,0)$，$q=(\pi_b,1-\pi_b)$，故

$$
C_1(\rho_1)\geq\log(1/\pi_b)-\frac{4(\pi_b^{-1}-1)}{n+1}.
\tag{8}
$$

近似时 (7) 给出相同的极限下界。若按 [Levin，式 (16)](https://arxiv.org/html/2408.04592v1#S3.E16) 取 $\pi_b=d_b^2/\mathcal{D}^2$，真空 $d_b=1$ 时得到 $2\log\mathcal{D}$，正好是 (1) 两个圆盘各一份的系数。证明始终在完整微观态上进行，未把拓扑扇区从物质场中张量分离。结论需要上述通道及开放弧不可分辨性在实际继承的区域代数上成立。闭球幅度本身不给出这些通道，也未保证所有允许的全局扇区都有这种融合描述。

## 正间隔能控制什么

此处沿用 [Kudler-Flam 的二维论证](https://arxiv.org/html/2610.40874v1)中命题 2 的代数步骤，它与维数无关。该文第 4 节明确将沿流的极限与固定点理论的值区分开来。

**固定态的收缩引理。** 设 $\mathcal{A}_1,\mathcal{C}$ 为 split 对，态正规，$I(\mathcal{A}_1:\mathcal{C})<\infty$。设 $\mathcal{A}_j\downarrow\mathbb{C}1$，$\mathcal{C}$ 由递增的有单位矩阵子因子 $\mathcal{C}_m$ 生成。则

$$
I(\mathcal{A}_j:\mathcal{C})\longrightarrow0 .
\tag{9}
$$

先固定 $m$。任取 $\mathcal{C}_m$ 的矩阵单位 $e$，令 $f_e(a)=\langle ae\rangle-\langle a\rangle\langle e\rangle$。这是消去标量的正规泛函。各 $\mathcal{A}_j$ 的闭单位球是递减的弱星紧集，所以 $\sup_{\|a\|\leq1,\,a\in\mathcal{A}_j}|f_e(a)|\to0$。有限个矩阵单位即给出联合态与乘积态在 $\mathcal{A}_j\bar\otimes\mathcal{C}_m$ 上的范数差趋零。

固定一侧维数 $d$ 时，互信息对态范数一致连续。简证如下。令 $t=\|\alpha-\beta\|/2$ 为两正规态的距离。若 $t>0$，由 Jordan 分解满足 $\alpha+t\nu_-=\beta+t\nu_+$，其中 $\nu_{\pm}$ 是态。两态以概率 $x,1-x$ 混合前后的平均互信息之差绝对值至多 $h(x)$，因为给一侧加上混合标签后按两种顺序展开互信息，两个标签项均在 $[0,h(x)]$ 内。对上述等式除以 $1+t$ 后两次应用，再用 $0\leq I\leq2\log d$，得到连续模 $2t\log d+2(1+t)h(t/(1+t))$。故 $I(\mathcal{A}_j:\mathcal{C}_m)\to0$。

最后，由互信息差的单调性，

$$
0\leq I(\mathcal{A}_j:\mathcal{C})-I(\mathcal{A}_j:\mathcal{C}_m)
\leq I(\mathcal{A}_1:\mathcal{C})-I(\mathcal{A}_1:\mathcal{C}_m).
$$

这里可写 $\mathcal{C}=\mathcal{C}_m\bar\otimes(\mathcal{C}_m'\cap\mathcal{C})$，把两端的差分别加上 $I(\mathcal{C}_m:\mathcal{C}_m'\cap\mathcal{C})\leq2\log d$，便是互信息在第一侧的包含单调性。右端由相对熵的递增代数逼近趋零，证明 (9)。

因此，若在固定理论中将 (1) 的 $\lambda$ 送到零，且收缩的单个弧代数交为标量，则可按 (9) 处理 $I(A:C)$。若交代数仍有线算符或通量，标量假设要重新核实。即使交平凡，把 $R$ 同时送到无穷大仍需对矩阵逼近误差和固定矩阵单位的相关函数作一致估计。

**一种足够的一致估计。** 对已实现为张量因子的间隔系统 $X,Z$，若只截断 $X$ 到有限秩投影 $P$ 并把余部送到一个正交标记，记输出为 $\widehat{X}$，则

$$
0\leq I(X:Z)-I(\widehat{X}:Z)
\leq2\left[h(t)+tS(Q\rho_X Q/t)\right],\qquad
Q=1-P,\quad t=\operatorname{Tr}(Q\rho_X).
\tag{10}
$$

事实上，等距实现可让环境在 $P$ 上取固定纯态，在 $Q$ 上接收原向量，两个环境子空间正交。由链式法则损失为环境与 $Z$ 给定 $\widehat{X}$ 的条件互信息，至多为环境熵的两倍。环境熵正是方括号。$t=0$ 时按零取值。

若 $P$ 取自共同正算符 $H$ 的低能谱，$\sup\operatorname{Tr}(H\rho_X)<\infty$ 且 $Z_H(\beta)=\operatorname{Tr}\exp(-\beta H)<\infty$ 对每个 $\beta>0$ 成立，则

$$
t S(Q\rho_X Q/t)
\leq\beta\operatorname{Tr}(QH\rho_X)+t\log Z_H(\beta).
$$

固定 $\beta$ 先增大截断再令 $\beta\downarrow0$，得 (10) 的一致小尾。有限输出与另一侧的联合态若在范数下收敛，就能据此比较正间隔互信息。离散且各能级有限重数不保证上述 Gibbs 条件，物理径向 Hamiltonian 也未必是所需的 split 因子上的 $H$。此外，(10) 若施于包含原代数的较大因子，仍需控制较大因子与原代数的互信息之差。

## 共同嵌套纯态的检验

下面给出单一纯态、固定张量切割的例子。它把未控制的常数完全放在 (1) 的开放弧项，因而即使正间隔互信息和条件互信息均已精确匹配，也不能略过该项。

取同心格点层 $m=1,2,\ldots$，相邻层 $m,m+1$ 间放 $m$ 条独立短边，每条边的两个端点使用独立因子，角度相同。各层只有有限多个有限维因子，所有有限域包含均 split。固定 $c>0$，在第 $m$ 组每条边上取同一纯态，Schmidt 概率为

$$
1-p_m,\qquad\underbrace{p_m/d_m,\ldots,p_m/d_m}_{d_m},
\qquad d_m=\lceil\exp(c m^{2})\rceil .
$$

取 $p_m$ 使

$$
m\,[h(p_m)+p_m\log d_m]=c(1-\exp(-m)).
\tag{11}
$$

$m\geq2$ 时左边在 $0$ 为零，在 $p_m=m^{-3}$ 至少为 $c$，可取 $0<p_m\leq m^{-3}$。$m=1$ 由最大熵 $\log(1+d_1)>c$ 可取。比较态让每条边都在首个 Schmidt 方向的乘积纯态。

因为 $\sum_m m p_m<\infty$，全局边态的乘积在比较态的同一无限张量积表示中是单位向量。只保留编号 $m\geq N$ 的边时，两纯态的迹距至多

$$
\sqrt{1-\prod_{m\geq N}(1-p_m)^m}
\leq\sqrt{\sum_{m\geq N}m p_m}
=O(N^{-1/2}).
$$

这比只比较几个固定观测量强。没有共同短边的两块区域互信息严格为零。以层 $N$ 为外缘的圆盘仅切断第 $N$ 组边，故其熵相对比较态正好是 $c(1-\exp(-N))$。对间隔大于一层的壳，按相同角度分成四段，壳态在段间张量分解，$I(A:C)=I(B:D\mid AC)=I(U:V)=0$。本例无中心块 $O$。壳熵相差趋于 $2c$，全由两个边缘上各自极小的概率尾相加而来。

这个例子同时具有局部切割、纯性、嵌套、外部态的范数收敛及所有跨正宏观间隔互信息的精确消失。局部维数随半径改变，且缺少边界平移对称、相对论真空和 AdS 轨迹。因此它只排除了从这些代数和连续性条件直接推出 (3) 的开放弧估计，不能用作 [原题](../../../problem.md) 的反例。

## 相接区域的代数版本

对相接区域，分别使用 $I(B:ACD)$ 和 $I(B:AC)$ 可能得到两个无穷大。这里给出 (5) 的一种代数实现，以及一个足以保证 (3) 中 $\liminf J\geq0$ 的单侧比较条件。对无限维张量积情形的条件互信息扩张可参看 [Shirokov](https://arxiv.org/abs/1506.06377)。下文允许相接的对易代数之间没有正规张量积识别，故直接证明所用性质。

### 有限矩阵读出

给定冯诺依曼代数 $\mathcal{Y}\subseteq\mathcal{R}$，以及与 $\mathcal{R}$ 对易的 $\mathcal{X}$，取 $\mathcal{X}\vee\mathcal{R}$ 上的正规态 $\nu$。对任意幺完全正映射 $\psi:M_d\to\mathcal{X}$，定义

$$
\nu_{\psi}(a\otimes r)=\nu(\psi(a)r),\qquad
\mathfrak{C}(\nu)=
\sup_{d,\psi}
\big[I_{\nu_\psi}(M_d:\mathcal{R})-I_{\nu_\psi}(M_d:\mathcal{Y})\big].
\tag{12}
$$

$\nu_\psi$ 是 $M_d\bar\otimes\mathcal{R}$ 上的正规态。正性来自 $[\psi(a_i^*a_j)]\geq0$ 与对易性，正规性可逐个矩阵元检查。两项互信息均在 $[0,2\log d]$ 内，其差由包含单调性非负。$\mathcal{X}=B$，$\mathcal{Y}=AC$，$\mathcal{R}=ACD$ 时，有限张量积中 (12) 由恒等读出与数据处理还原 $C_{\mathrm{ann}}$。

将 (5) 的单侧通道写成 Heisenberg 方向的正规幺完全正映射

$$
\Phi_j^*:\mathcal{X}_{j+1}\vee\mathcal{R}\longrightarrow
\mathcal{X}_j\vee\mathcal{R},
\qquad
\Phi_j^*(\mathcal{X}_{j+1})\subseteq\mathcal{X}_j,\qquad
\Phi_j^*|_{\mathcal{R}}=\mathrm{id}.
$$

因 $\mathcal{R}$ 在此映射的乘法域内，输出态的任一读出等于输入态的复合读出，故 $\mathfrak{C}$ 不增加。普通限制是这种通道的特例。

### 一侧逼近与二元混合

若 $\mathcal{X}$ 由递增的有单位有限维子代数 $N_i$ 生成，则 (12) 等于依次读出整个 $N_i$ 所得的递增极限。允许 $N_i$ 含中心。具体说，将 $N_i$ 表示为矩阵代数里的分块对角子代数，用抹去非对角块的幺完全正映射读出它。若 $N_i$ 与 $\mathcal{R}$ 有共同中心，使用乘法映射 $N_i\bar\otimes\mathcal{R}\to N_i\vee\mathcal{R}$ 拉回联合态。该映射为正规满 $*$ 同态，因为第一侧有限维。其核是中心直和项，所有拉回的联合态在该项上均为零。

先注意固定有限维一侧的互信息差经过该侧任意量子通道不增加。等距扩张保留互信息，丢弃辅助系统 $E$ 所损失的互信息差等于 $I(E:M_d\mathcal{R})-I(E:M_d\mathcal{Y})\geq0$。因此，任一值域落在 $N_i$ 的读出均受整个 $N_i$ 的读出控制，且后者随 $i$ 不减。

为证反向逼近，取 $\psi$ 的正 Choi 矩阵 $G=[\psi(e_{ab})]$。由 Kaplansky 稠密性，可取 $M_d(N_i)$ 中一致有界的正矩阵 $G_i$ 沿网强星趋于 $G$。置 $S_i=\sum_a(G_i)_{aa}$。对固定 $\epsilon>0$，矩阵元

$$
(S_i+\epsilon)^{-1/2}
\left((G_i)_{ab}+\frac{\epsilon\delta_{ab}}{d}\right)
(S_i+\epsilon)^{-1/2}
$$

定义幺完全正读出，随 $i$ 取极限再令 $\epsilon\downarrow0$ 就逐元强星逼近 $\psi$。对任一矩阵元差 $x$ 有 $\sup_{\|r\|\leq1}|\nu(xr)|\leq\nu(xx^*)^{1/2}$，故读出态在预对偶范数下逼近。由 (9) 证明中的固定维数连续模，两项互信息都收敛。这就证明了递增极限公式。

现在对 $N_i$ 的读出使用 (6)。虽然后一侧可无限维，等式仍由在有限标签上两次展开互信息得到，$\chi_W$ 取为标签与 $W$ 的互信息。全区域和开放弧的标签互信息在上述中心直和拉回下不变，因为两边比较的态均在同一核上为零。随 $i$ 增大，标签互信息由相对熵的递增逼近分别收敛到 $\chi_{\mathcal{X}\vee\mathcal{R}}$ 和 $\chi_{\mathcal{X}\vee\mathcal{Y}}$，均至多为 $h(\theta)$。故 (6) 对 $\mathfrak{C}$ 成立。若初始 $c$ 有限，逐步使用 (6) 和通道单调性即保证所需的中间值有限。若 $c$ 无穷大，下界自动成立。

当 $\mathcal{Y}$ 也由递增的有单位有限维子代数生成时，$\mathcal{X}\vee\mathcal{Y}$ 同样可用有限维子代数递增逼近。逐步使用二元 Holevo 上界即可沿用 (4) 中的正规态范数误差。故 (5)–(8) 对这种代数实现成立，未要求 $\mathcal{X}$ 与 $\mathcal{R}$ 在相接处 split。

### 单侧比较条件

即使没有融合描述，(12) 也给出一个直接的充分条件。用下标 $\infty$ 表示指定的红外区域代数和态，$l$ 表示沿流取极限的区域代数和态。对每个固定的红外读出 $\psi:M_d\to\mathcal{X}_{\infty}$，设可取相同矩阵大小的流中读出 $\psi_l$。记 $\alpha=(\nu_{\infty})_\psi$，$\alpha_l=(\nu_l)_{\psi_l}$。设有正规幺完全正映射

$$
f_l:\mathcal{R}_{\infty}\to\mathcal{R}_l,\qquad
g_l:\mathcal{Y}_l\to\mathcal{Y}_{\infty}
$$

满足

$$
\begin{aligned}
\|\alpha_l\circ(\mathrm{id}\otimes f_l)-\alpha\|&\to0,\\
\|\alpha|_{M_d\bar\otimes\mathcal{Y}_{\infty}}\circ(\mathrm{id}\otimes g_l)
-\alpha_l|_{M_d\bar\otimes\mathcal{Y}_l}\|&\to0 .
\end{aligned}
\tag{13}
$$

第一行从流中读取整侧关联，第二行从红外重建条件侧与矩阵探针的关联。方向相反，两个通道无须互逆。由互信息数据处理与固定 $d$ 的一致连续性，流中第一项的极限下确界至少为红外第一项，第二项的极限上确界至多为红外第二项。先固定读出取极限，再取上确界，得到

$$
\liminf_l\mathfrak{C}(\nu_l)\geq\mathfrak{C}(\nu_{\infty}).
\tag{14}
$$

这条结论只需逐个固定读出，允许沿流增加任意多与探针无关的自由度。第二行不可因第一行而略去。经典例子中，两端变量都是同一均匀比特，条件侧也存放一份该比特。丢弃条件侧的副本即可读出条件侧平凡的目标态，但条件互信息会从零升到 $\log 2$。所以只给出从流到端点的局部通道仍不足以传递所需下界。

(12) 作为代数定义没有自动等同于 (1) 的调节极限。若 (13) 从流的有限调节直接比较到所需的红外代数，则 (14) 给有限调节条件互信息的下界。要用它证明 (3)，仍需识别红外端的条件互信息，并保证下界在指定相减中保留。

### 用对易代数的有限阶矩代替重建

对偶性允许把 (13) 的重建要求换成两个正互信息的变分测试。以下命题对 (12) 直接成立，无需 $\mathcal{X},\mathcal{Y},\mathcal{R}$ 的矩阵逼近性质。

在每个理论的同一全局 Hilbert 空间表示内，设 $\nu_l,\nu_{\infty}$ 为单位向量 $\Omega_l,\Omega_{\infty}$ 所给的态。对易代数在各自全局表示内取。假定任取有限组

$$
v_a\in\mathcal{X}_{\infty},\qquad
r_b\in\mathcal{R}_{\infty},\qquad
u_c\in\mathcal{Y}_{\infty}',
$$

均可在 $\mathcal{X}_l,\mathcal{R}_l,\mathcal{Y}_l'$ 内分别取一组有界算符，使连同伴随算符在内、长度至多四的乘积的向量期望趋于相应红外值。实际上只需分别测试 $(v,r)$ 和 $(v,u)$，两组共用同一批 $v$ 的近似。无需统一的算符范数界，也不要求 $u_c$ 与 $v_a$ 的近似对易。则 (14) 成立。

**证明。** 固定红外幺完全正读出 $\psi:M_d\to\mathcal{X}_{\infty}$。对正 Choi 矩阵取平方根，得

$$
\psi(e_{ij})=\sum_{k=1}^{d}v_{ki}^*v_{kj},\qquad
\sum_{k,i}v_{ki}^*v_{ki}=1,\qquad v_{ki}\in\mathcal{X}_{\infty}.
$$

在流中取这些 $v_{ki}$ 的近似，暂略去下标 $l$，令

$$
S=\sum_{k,i}v_{ki}^*v_{ki},\qquad
a=\langle S\rangle,\qquad
\xi=a^{-1/2}\sum_{i,k}|i\rangle_F|k\rangle_G\otimes v_{ki}\Omega .
$$

$F,G$ 都是 $d$ 维空间，也用来指其全矩阵代数。四阶矩给出 $a\to1$ 和 $\langle(S-1)^2\rangle\to0$，故充分远时 $\xi$ 有定义。红外端 $a=1$，$\xi$ 在 $F\bar\otimes\mathcal{R}$ 上的态就是 $\nu_\psi$。

流中的 $\xi$ 未必由幺读出得到。置 $b=(\max(1,S))^{-1/2}$，改用

$$
\widetilde\psi(e_{ij})=
b\sum_k v_{ki}^*v_{kj}b+
\frac{\delta_{ij}}{d}(1-bSb).
$$

该正 Choi 矩阵给出幺完全正映射。第一项在 $F\bar\otimes\mathcal{R}$ 上由将 $\sqrt{a}\xi$ 中 $v_{ki}$ 换成 $v_{ki}b$ 的向量实现，因为 $\mathcal{R}$ 与 $\mathcal{X}$ 对易。两个向量距离的平方为

$$
\langle S(1-b)^2\rangle
=\langle(\sqrt{S}-1)_+^2\rangle\leq\langle(S-1)^2\rangle .
$$

第二项贡献的正泛函范数是 $\langle(1-S)_+\rangle\to0$。所以 $\xi$ 与真实读出态在 $F\bar\otimes\mathcal{R}$ 上的范数差趋零。由固定 $d$ 的一致连续性，

$$
\mathfrak{C}(\nu_l)\geq I_{\xi_l}(F:\mathcal{R}_l)-I_{\xi_l}(F:\mathcal{Y}_l)-o(1).
$$

现在对原始向量 $\xi$ 使用 [Liu–van Luijk，Lemma 3.1](https://arxiv.org/pdf/2609.13550v2#page=9) 的条件熵对偶。$\mathcal{Y}$ 在 $G\otimes\mathcal{H}$ 上平凡作用于 $G$，故该空间内的对易代数是 $G\bar\otimes\mathcal{Y}'$。由 $H(F\mid\mathcal{Y})=S(F)-I(F:\mathcal{Y})$ 得到

$$
I_{\xi}(F:\mathcal{R})-I_{\xi}(F:\mathcal{Y})
=I_{\xi}(F:\mathcal{R})+I_{\xi}(F:G\bar\otimes\mathcal{Y}')-2S_{\xi}(F).
\tag{15}
$$

右边两个互信息均带正号，最后的有限维熵由二阶矩直接收敛。

对任一互信息，以 $\alpha$ 表示联合态，$\beta$ 表示其边缘态乘积。使用 [Kosaki 的相对熵变分式](https://www.theta.ro/jot/archive/1986-016-002/1986-016-002-010.pdf)，亦见 [Hollands，式 (8)](https://link.springer.com/article/10.1007/s11005-021-01474-2)，

$$
D(\alpha\Vert\beta)=
\sup_{m,x}
\left\{\log m-\int_{1/m}^{\infty}
\left[\alpha(x(t)^*x(t))+t^{-1}\beta((1-x(t))(1-x(t))^*)\right]
\frac{dt}{t}\right\},
$$

其中 $m$ 为正整数，$x$ 为有限值阶梯函数，在充分大的 $t$ 处取零。固定两个红外互信息各自的任一此类测试，取其有限个矩阵元为上述 $r_b$ 和 $u_c$。在流中把对应近似填回同一阶梯函数。每项只用到形如 $\langle v^* r^* r' v'\rangle/a$、$\langle v^* u^* u' v'\rangle/a$ 的矩以及同阶或低阶矩的乘积。这里必须对原始 $\xi$ 作测试，才无须控制截断函数 $b$ 与 $u$ 的交换。故两个固定测试值均收敛。先对流取极限下确界，再把两项红外测试取上确界，最后取 $\psi$ 的上确界，得到 (14)。证毕。

这一步也量化了遗漏全局算符的代价。若 $u_c$ 只能取自 $\mathcal{B}_{\infty}\subseteq\mathcal{Y}_{\infty}'$，对每个读出仍可用 (15)，但要从所得下界扣除

$$
I_{\xi_{\infty}}(F:G\bar\otimes\mathcal{Y}_{\infty}')
-I_{\xi_{\infty}}(F:G\bar\otimes\mathcal{B}_{\infty})\geq0 .
\tag{16}
$$

在 $Y=AC$ 不连通时，几何补域的局部代数可能遗漏完整对易代数中的扇区输运算符。不能把 (16) 默认为零。若相关代数分别由已有矩收敛的有界局部算符生成，Kaplansky 稠密性允许先在红外用有限多项式强星逼近各个测试，再取流极限。这里的四阶按**所选有界算符**计数，不等价于基本场四点函数收敛，更未从无插线的光滑球配分函数推出对易代数上的这种逼近。

### 扇区项与其余关联可以相加

在 (5) 的证明中只用了 $z_{n+1}\leq c$。保留末层并用 (6) 的 $\chi_{X_nYZ}\leq h(\theta_n)$，可得更强的式子

$$
\begin{aligned}
c\ \geq\ &L-\frac{4M}{n+1}
-\delta\log\!\left(\frac{\mathrm{e}(n+1)}{2}\right)\\
&+(1-\theta_n)C_n(\omega_n)-h(\theta_n).
\end{aligned}
\tag{17}
$$

若另有末层比较态 $\sigma_n$，$T(\omega_n,\sigma_n)\to0$，则可直接用 (13) 或四阶矩检验 $\sigma_n$，而不必检验 $\omega_n$。事实上，(12) 的每个固定大小的读出对态范数一致连续。只要先固定红外读出，再对 $\sigma_n,\omega_n$ 使用同一流中读出，范数误差就会消失。这里不对依赖调节、范数可能变大的原始矩测试使用迹距估计。

具体地，若对每个固定 $n$，(7) 的近似扇区识别成立，并且末层 $\sigma_n$ 对红外平衡混合态 $\sigma_{\infty}$ 满足 (13) 或四阶矩检验，则

$$
\liminf c\geq \log(1/\pi_b)+\mathfrak{C}(\sigma_{\infty}).
\tag{18}
$$

这里用的是二值扇区读出。先对固定 $n$ 取流极限再令 $n\to\infty$。允许末层红外区域随 $n$ 改变，此时右端平衡项取这些区域上的极限下确界。

以下给出 (18) 恰好覆盖完整端点条件互信息的一组条件。设红外同一环带有两态 $\rho,\tau$，分别代表扇区 $b$ 和其余扇区按相对权重的混合。假定两态在全环正交，在 $XY,YZ$ 各有相同限制。令 $\sigma_{\infty}=\pi_b\rho+(1-\pi_b)\tau$，$0<\pi_b<1$。假定在**不缩小该环带**的情况下有单侧通道将 $\rho,\tau$ 都送到 $\sigma_{\infty}$，且适用 (6) 并有有限的条件互信息。则

$$
\mathfrak{C}(\rho)=\log(1/\pi_b)+\mathfrak{C}(\sigma_{\infty}).
\tag{19}
$$

确实，权重 $p$ 的混合的条件互信息由 (6) 等于 $p\mathfrak{C}(\rho)+(1-p)\mathfrak{C}(\tau)-h(p)$。由于通道不增条件互信息，该函数在内点 $p=\pi_b$ 取极小。令一阶导数为零再代回即得 (19)。因此 (17) 能将扇区下界与其他量子关联相加，无须取两个下界中的较大者。无法在固定红外环带内实现上述通道时，(19) 仍需另证。

## 结论

(5) 和 (7) 给出与微观维数无关的扇区下界。(12)–(16) 把相接区域的单侧条件互信息比较化为有限读出或对易代数上的有限阶矩，(17)–(19) 说明何时两条路线可以合用。它们控制的是 (1) 的负号项。要完成原题，还须从题面推出 (2)，在实际继承区域中检验通道、对易代数及极限，核实条件互信息的增长界，并控制 $P$ 的开放弧与中心条件熵。正间隔的 (9) 或 (10) 单独不能完成这些步骤，(11) 展示了剩余谱尾可以留下的符号。
