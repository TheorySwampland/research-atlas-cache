# 确定子空间上的矩阵局部谱律与秩门槛

**结论**　给定任意与无序独立的正宇称子空间，若秩 $r=o(N^4)$，则在其所有单位向量上，能量分布同时服从局部高斯律。允许能量宽度 $N^{-5/2+\zeta}$，其中 $\zeta>0$ 固定。$N^4$ 是保证对任意预选子空间都成立的最优秩幂，连固定正比例也不能包含。对任意多项式秩，仍有算符范数下的有限 Hermite 展开。这里控制预选子空间，尚未控制 [#63](../../problem.md) 中本征态自行选出的局部密度矩阵。

这与 [He v1，定理 1.1](https://arxiv.org/html/2609.35024v1) 的单个本征态对确定方向的近最优去局域化着眼点不同。这里测量谱投影在确定子空间内的整个矩阵，包括相对误差和局部平均的形状。输入是本次的[双份 Fourier 传播](propagation.md)、[标记弦图估计](window.md)和[低秩收缩](compression.md)。

## 命题

$H$ 为方差一的四次 Hamiltonian。取正宇称块中的确定正交投影 $P$，秩 $r$ 可依赖 $N$，下文常数对相同秩上界的选择一致。条件于独立的 $P$ 可得同样的结论。记 $\phi$ 为标准高斯密度，$h_j$ 为概率论 Hermite 多项式，写

$$
 \mathcal G_{P,L}(x)=\phi(x)
        \sum_{j=0}^{L}\frac{h_j(x)}{j!}P h_j(H)P .
 \tag{1}
$$

它是算符值的有符号密度，积分为 $P$。以 $\|\cdot\|$ 表示算符范数。固定 $B,A,\zeta>0$。若 $r\le N^B$，存在只依赖于 $A,B$ 的整数 $L_0$，使每个固定 $L\ge L_0$ 有以下两项估计。

* 对固定 Schwartz 核 $K$、$K_\eta(x)=K(x/\eta)/\eta$，有
$$
 \left\|\sup_{\substack{E\in\mathbb R\\\eta\ge N^{-5/2+\zeta}}}
 \left\|P K_\eta(H-E)P-\int K_\eta(x-E)\mathcal G_{P,L}(x)\,dx\right\|\right\|_{L^2(J)}
 \le C N^{-A}.
 \tag{2}
$$
* 对硬区间，取 $L_0$ 充分大，还有
$$
 \left\|\sup_{I\ \mathrm{区间}}
 \left\|P\mathbf1_I(H)P-\int_I\mathcal G_{P,L}(x)\,dx\right\|\right\|_{L^2(J)}
 \le C N^{-5/2+\zeta}.
 \tag{3}
$$

若再有 $r=o(N^4)$，对任意固定 $\zeta>0$，

$$
 \boxed{\quad
 \sup_{|I|\ge N^{-5/2+\zeta}}
 \frac1{|I|}\left\|P\mathbf1_I(H)P
                -\left(\int_I\phi(x)\,dx\right)P\right\|
 \xrightarrow{\Pr}0 .
 \quad}
 \tag{4}
$$

平滑版本在 (2) 中将 $\mathcal G_{P,L}$ 替换为 $\phi P$ 后，误差同样依概率趋零。只对 $E$ 在中心带测试亦有下文给出的最优秩限制。

## 单个确定向量的 Fourier 估计

先取固定单位向量 $\psi$，令
$f_\psi(v)=\langle\psi,e^{ivH}\psi\rangle$。以下在全自旋空间中计算，$\psi$ 位于正宇称块。记

$$
 b_S(v)=\tau_0(\Gamma_S e^{ivH}),\qquad
 c_S=\langle\psi,\Gamma_S\psi\rangle,\qquad
 w_s=\sum_{|S|=s}|c_S|^2 ,
$$

其中 $\tau_0$ 为全空间归一化迹。则 $f_\psi(v)=\sum_S c_S b_S(v)$。独立反转每根 Majorana 的符号不改变原高斯律，故不同 $S$ 的 $b_S$ 在高斯 $L^2$ 上正交，且同一阶平方均值相同。虽有些反射交换宇称，这个正交论证只对全空间迹 $b_S$ 使用。由 [purity.md (23)](purity.md)，对任意 $u>0$ 有 $w_s u^s\le(1+u^2)^{N/2}$。以 $u^2=s/(N-s)$ 优化，再用二项分布在众数处的质量至少为 $1/(N+1)$，得到

$$
 \frac{w_s}{\binom Ns}\le (N+1)e^{-N H_{\rm bin}(s/N)/2},
 \qquad H_{\rm bin}(x)=-x\log x-(1-x)\log(1-x).
 \tag{5}
$$

因此对任意固定 $a>0$，只要固定整数 $s_0$ 足够大，

$$
 \left\|\sum_{s_0\le |S|\le N-s_0}c_S b_S(v)\right\|_{L^2(J)}
        \le C_a N^{-a}.
 \tag{6}
$$

这对实 $v$ 以及复圆盘 $|v|\le1$ 一致。事实上平方均值至多为 (5) 在所用阶上的最大值乘 $\mathbb E\tau_0 e^{-2\operatorname{Im}v H}\le e^{2(\operatorname{Im}v)^2}$。最后一步只用 Wick 偶矩的高斯上界。

两端余下的单项式只有 $O_{s_0}(N^{s_0})$ 个。故由 [propagation.md (1)](propagation.md) 及 (6)，任意固定 $b,\epsilon>0$ 有

$$
 \sup_{b\sqrt N\le |v|\le N^{5/2-\epsilon}}
       \|f_\psi(v)\|_{L^2(J)}=O(N^{-\infty}).
 \tag{7}
$$

这里 $O(N^{-\infty})$ 指比任意指定逆幂小，常数可依赖所指定的幂。对不同幂可重新选择 $s_0$。

## 任意固定精度的展开

下面证明，给定 $a>0$，存在 $L_0(a)$ 使对任意固定 $L\ge L_0(a)$，

$$
 g_{\psi,L}(v)=e^{-v^2/2}\sum_{j=0}^{L}
        \frac{(iv)^j}{j!}\langle\psi,h_j(H)\psi\rangle
$$

满足

$$
 \int_{|v|\le N^{5/2-\epsilon}}
       \|f_\psi(v)-g_{\psi,L}(v)\|_{L^2(J)}
                      (1+|v|^{-1})\,dv
 \le C_{a,L,\epsilon}N^{-a}.
 \tag{8}
$$

只需考虑小的固定正 $\epsilon$。先取 (6) 的精度为 $a+5$。对于余下的 $|S|\ge N-s_0$，由 [window.md (4)](window.md) 和支撑条件，至少须有 $(N-s_0)/4$ 个四次偏导才能得到非零的导数均值。于是对实 $|v|\le b\sqrt N$ 取 $b>0$ 充分小便有指数小界。对 $|v|\le1$ 的复圆盘，(4) 中的导数尾界只需再乘 $e^{2(\operatorname{Im}v)^2}$。确实，每个 Duhamel 有序乘积的归一化迹绝对值，按各段长度用 Schatten Hölder，至多是 $\tau_0 e^{-\operatorname{Im}v H}$，其平方均值由高斯矩控制。

对 $|S|<s_0$，只须考虑 $|S|=4p$ 的情形，因其余支撑的全空间系数恒零。给定任意固定大整数 $R> s_0$，先保留高斯 Hermite 阶 $0\le r<R$。由 [window.md 余项求和](window.md) 的 $B_r$ 界，从 $r=R$ 开始的尾部在实 $|v|\le b\sqrt N$ 上的 $L^2$ 范数为 $O_R(N^{-R})$。具体地首项开方至多 $C_R N^{-R-p}|v|^R e^{-c v^2}$，其后至 $\lfloor\theta N\rfloor$ 是几何上界，再往后的项由该篇 (4) 给指数小量。在 $|v|\le1$ 的复圆盘，同一计数配合前段的 Hölder 界仍成立，只需把首项的高斯衰减改为常数。

对保留的第 $r$ 阶，导数均值由 [window.md (7)–(9)](window.md) 给出。对任一组有序插入位置，除去系数 $M^{-r/2}(iv)^r$ 和插入自身的迹符号，所得因子为

$$
 \exp(-v^2/2+E(v)),\quad E(v)=\sum_{k\ge1} e_k v^{2k},\qquad
 |e_1|\le C_R/N,\quad |e_k|\le C^k N^{1-k}\quad(k\ge2).
$$

这直接来自连通弦图的树界。对任意固定整数 $l\ge2$，先把 $E$ 截到 $v^{2l}$，再把其指数取到幂次 $l-1$。在上述实区间及复圆盘上，总误差在乘回 $e^{-v^2/2}$ 后至多为
$C_{R,l} N^{-l}(1+|v|^{4l+2})e^{-c|v|^2}$。
这是因为被截掉的 $E$ 尾项至多为 $C_l N^{-l}|v|^{2l+2}$，且实区间上可使 $\sum |e_k v^{2k}|\le v^2/4$。对同一阶按导数均值的平方和恢复高斯投影，至多有 $M^r$ 组插入，其开方由 $M^{-r/2}$ 抵消。因此所得近似是 $e^{-v^2/2}$ 乘一个样本依赖的多项式，次数至多 $R+2l(l-1)$，误差的 $L^2$ 界为 $O_{R,l}(N^{-l})$。

取 $R,l>a+5+s_0$，将所有余下的 $S$ 相加，得到 $e^{-v^2/2}Q_\psi(v)$ 逼近 $f_\psi(v)$，在上述小频段和复单位圆盘上误差为 $O_{L^2}(N^{-a-5})$。取 $L_0=R+2l(l-1)$。对 $e^{v^2/2} f_\psi(v)-Q_\psi(v)$ 在单位圆上用 Cauchy 公式，前 $L$ 个次数及常数项的误差在 $L^2$ 上各为 $O(N^{-a-5})$。由 Hermite 生成函数，换回精确的 Taylor 系数正好得到 $g_{\psi,L}$。替换在实轴上的新增误差为高斯乘固定多项式量级，在 $|v|\le1/2$ 上因余项在零点消失，还可取 $C_L N^{-a-5}|v|$ 的界。在 $b\sqrt N\le |v|\le N^{5/2-\epsilon}$ 用 (7)，$g_{\psi,L}$ 本身为指数小量，因为各个固定系数的二阶矩有界。这可由 $\mathbb E\langle\psi,H^{2j}\psi\rangle\le(2j-1)!!$ 得到，后者按 Wick 配对后逐词用酉性。综上得 (8)。

同一 Cauchy 估计还表明，对任意固定 $j>L_0(a)$，

$$
 \|\langle\psi,h_j(H)\psi\rangle\|_{L^2(J)}
       \le C_{a,j}N^{-a}.
 \tag{9}
$$

这里的高次矩为 Hermite 矩，普通正偶矩不会趋零。

## 算符范数和硬区间

对 $P$ 的固定正交基中每对基向量用复极化，将 (8)、(9) 推到矩阵元。积分算符范数的 $L^2$ 界可用矩阵元界求和，至多损失 $r^2\le N^{2B}$。先把 $a$ 取得比 $A+2B+6$ 大。特别地，任何固定 $k$ 和有限 $p\ge1$ 都有

$$
 \left\|\|H^k P\|\right\|_{L^p(J)}\le C_{B,k,p}.
 \tag{10}
$$

为此取充分高的固定偶数 $j>L_0(a)$，$j\ge 2k$ 且 $kp/j\le2$。由 (9)，$\|P h_j(H)P\|$ 在 $L^2$ 有界。因 $|x|^j\le C_j+h_j(x)\cdot2$，每个所用单位向量的 $j$ 阶绝对矩同时受控。对谱概率测度用幂均值不等式即得 (10)。由此 $\sup_x\|\mathcal G_{P,L}(x)\|$ 在每个固定 $L^p(J)$ 上有界。

在 (8) 的积分区间内用 Fourier 反演，取 $0<\epsilon<\zeta$ 并用核的快速衰减处理其外的部分，即得 (2)。这里 $\|P e^{ivH}P\|\le1$，近似项的尾积分用 (10)。对 (3)，按[分布函数平滑论证](curvature.md)取带限非负平滑核，频率上限为 $N^{5/2-\epsilon}$。在值域取任一单位向量的二次型，原分布函数单调，比较函数的 Lipschitz 常数可统一取 $\sup_x\|\mathcal G_{P,L}(x)\|$。两者总质量相等。具体地，若分布函数差的上确界范数为 $D$，在接近取到正最大值的位置向右移动 $c/N^{5/2-\epsilon}$ 并卷积，在固定质量大于 $3/4$ 的核中心区用单调性，其余区用 $-D$，就得到 $D$ 受卷积后的上确界范数的常数倍及 $C N^{-5/2+\epsilon}\sup_x\|\mathcal G_{P,L}(x)\|$ 控制。负最大值向左移动。卷积后的差由 (8) 中的 $|v|^{-1}$ 积分在算符范数下控制，不必对各个单位向量作并集。由 (10) 得所需的分布函数界，两端相减并允许单侧极限即得 (3)。

## 一个无对数秩损失的高斯压缩界

令 $G$ 为独立标准四次 Hamiltonian，$\Phi(X)=M^{-1}\sum_\alpha\Gamma_\alpha X\Gamma_\alpha$。对任意两个确定投影 $P_1,P_2$，秩均至多 $r\le N^4$，有

$$
 \boxed{\quad
 \left(\mathbb E\|P_1 G P_2\|^2\right)^{1/2}
 \le C\left(\frac{r^{1/4}}{N}+N^{-1/4}\log N\right).
 \quad}
 \tag{11}
$$

该式在全自旋空间和正宇称块都成立。先记 $\|\cdot\|_{\rm HS}$ 为未归一化 Hilbert–Schmidt 范数。[compression.md (1)](compression.md) 和 $\Phi$ 自伴给

$$
 \|\Phi(X)\|\le C N^{-2}\|X\|_{\rm HS},\qquad
 \operatorname{Tr}(P_1\Phi(P_2))
      \le C r\log^2(2r)/N^2.
 \tag{12}
$$

第一式用单位向量对的秩一测试，第二式把低秩界直接用于 $P_2$。令 $D_1=P_1\Phi(P_2)P_1$，$D_2=P_2\Phi(P_1)P_2$。各取特征值大于 $N^{-1}$ 的子空间，投影记为 $P_i^h$，余下 $P_i^l=P_i-P_i^h$。由 (12)，

$$
 \operatorname{rank}P_i^h\le C N^3\log^2 N .
 \tag{13}
$$

$P_1^l G P_2^l$ 的两侧高斯方差均至多为 $N^{-1}$，因为 $\Phi$ 保正。由矩阵高斯列估计，其算符范数的均方根至多为 $C\sqrt{(\log N)/N}$。这里把矩阵看作所给子空间之间的矩阵，总行列数至多为 $2r$，用自伴扩张及[迹矩递推](diffusion.md)即可。

其余部分只需处理 $X=P'GQ'$，其中一个投影的秩至多为 (13)，另一个秩至多为 $r$。必要时取伴随，设 $P'$ 的秩为较小者 $k$。令 $X'$ 为独立副本。令 $z=(\mathbb E\|X\|^2)^{1/2}$，则

$$
 z^2\le\|\mathbb E XX^\ast\|+\mathbb E\|XX^\ast-\mathbb E XX^\ast\|
 \le C\sqrt r/N^2+2\mathbb E\|X' X^\ast\|.
 \tag{14}
$$

第二项先用 Jensen 换成独立副本的平方之差，再将两份高斯量作四十五度旋转。对 $X' X^\ast$ 给定 $X$，条件方差的两侧为

$$
 P'\Phi(X^\ast X)P',\qquad X\Phi(P')X^\ast .
$$

两者由 (12) 均至多为 $C\sqrt k\,\|X\|^2/N^2$ 的范数，因为 $X^\ast X$ 的秩至多为 $k$。再次使用高斯列估计，(14) 右侧至多
$C\sqrt r/N^2+C N^{-1/4}(\log N)z$。解二次不等式即得 (11)。此处先分开大方差子空间再对矩形块的平方解耦，避免在 $r^{1/4}/N$ 前乘上 $\sqrt{\log N}$。

## 谱律的标量化

对固定 $j\ge1$，有

$$
 \mathbb E\|P h_j(H) P\|\le C_j
 \left(\frac{r^{1/4}}N+N^{-1/4}\log N+N^{-1}\right),
 \qquad r\le N^4 .
 \tag{15}
$$

先处理波动。取独立副本 $G$，$H_\theta=H\cos\theta+G\sin\theta$，其导数 $G_\theta$ 与 $H_\theta$ 独立同分布。将 $P h_j(H)P$ 减去独立副本并沿 $0\le\theta\le\pi/2$ 积分，再用 Jensen 估计相对均值的期望偏差。导数为有限个

$$
 P H_\theta^u G_\theta H_\theta^v P
$$

的线性组合，$u,v$ 仅依赖 $j$。给定 $H_\theta$，把 $G_\theta$ 压到两个像空间 $\operatorname{ran}(H_\theta^u P)$ 和 $\operatorname{ran}(H_\theta^v P)$ 之间，秩都至多为 $r$。用 (11) 和 (10) 的二阶矩即得 (15) 中前两项的界。最后由 Wick 配对，$\mathbb E h_j(H)$ 为标量，每对四元组标签相交的概率为 $O(1/N)$。固定个数的标签全不交时，每个配对按标量高斯矩贡献一。故常数 Hermite 矩以外的均值是 $O_j(1/N)$，证明 (15)。

对 (3) 先取 $\zeta/2$，再对 (1) 中有限个正阶项用 (15)，除以区间长度即得 (4)。平滑版只需 $\|K\|_1<\infty$。所有这些估计允许在观察样本后在给定的子空间里选择向量。

## 临界秩

设沿一条子列 $r\ge cN^4$，$c>0$。选确定单位正宇称向量 $\psi$，取一组确定四元组 $\mathcal A$，使 $|\mathcal A|/M\ge c'>0$ 且 $1+|\mathcal A|\le r$。取 $P_0$ 为

$$
 \operatorname{span}\{\psi,\ \Gamma_I\psi:I\in\mathcal A\}
$$

上的投影。其秩至多 $1+M$。则
$\mathbb E\|P_0 H\psi\|^2\ge|\mathcal A|/M$。由 [time.md (5)](time.md)，$\|P_0 H\psi\|$ 的高斯 Lipschitz 常数至多为 $C/N$，故其方差为 $O(N^{-2})$。所以 $\|P_0 H P_0\|$ 以趋一概率有固定正下界。

若 (4) 对这个预选子空间成立，取 $L+1$ 个在 $(-1,1)$ 内的不同固定点，每点右侧取长度 $N^{-1}$ 的区间。在 (3) 中用例如 $\zeta=1/4$，除以区间长度，再用 (10) 控制 (1) 在区间内的变化。若 (4) 只要求宽度至少 $N^{-5/2+\zeta}$，这里可取任意 $0<\zeta<5/2$ 并把上述区间长度改为 $\max(N^{-1},N^{-5/2+\zeta})$。于是在每个点上都应有 $\mathcal G_{P_0,L}(x)-\phi(x)P_0=o_{\Pr}(1)$。除以正的高斯密度并反解固定的 Hermite 插值矩阵，就得到 $\|P_0 H P_0\|=o_{\Pr}(1)$，矛盾。把 $P_0$ 扩成任意所需的秩 $r$ 不会消除原子空间上的反例。平滑核若积分为一，取趋于零的允许宽度做同样的插值即可。

这里的最优秩描述任意确定子空间上的统一保证。$H$ 的本征子空间强烈依赖于 $H$。若允许事后选取整个子空间，连秩一都可以直接取成某个本征态，从而破坏 (4)。
