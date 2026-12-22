# 四次模型的局部谱测度和强 ETH 的尺度

**状态**　以下是对真实独立高斯四次模型的纸面推导。对每个固定局部 Clifford 单项式，给出平滑谱窗条件平均的首项及带阶数的余项。可在位置上取上确界，窗宽可为 $N^{-1/2+\delta}$。对每个固定 $m\ge2$，由这一平均还得到原题最坏缺陷的样本依赖下界，特别是以趋一概率排除 $o(N^{-2})$ 这一更快尺度。这个下界趋零，不能否证原题。

这里复用[旧单元的互补支撑观察](https://github.com/TheorySwampland/syk-r-concentration/blob/411fd04ba45ef1d7f078fe6322e1879fbd144ae1/research/syk-strong-subsystem-eth/work/hyperpfaffian-dephasing.md)。下文另外用带指定单项式的弦图和连通图展开来控制实时间特征函数的每阶高斯投影。只涉及单个归一化迹的平方可积估计，没有把谱窗的相干压缩范数等同于迹。

## 结论

按[题面记号](source.md)，$\tau$ 和 $\tau_+$ 表示全空间和正宇称空间的归一化迹。固定局部偶集 $S$，记

$$
 a_S(t)=\tau_+(\Gamma_S e^{itH}),\qquad
 \phi(x)=(2\pi)^{-1/2}e^{-x^2/2},\qquad
 h_p(x)=(-1)^p\phi^{(p)}(x)/\phi(x).
$$

对 $|S|=4p$，定义这个局部四形式的超 Pfaffian

$$
 W_S=\sum_{\mathcal P}
   \tau\left(\Gamma_S\prod_{I\in\mathcal P}\Gamma_I\right)
   \prod_{I\in\mathcal P}J_I ,
$$

其中 $\mathcal P$ 遍历 $S$ 的全部无序四元组分拆，$W_\varnothing=1$。分拆内各算符两两对易，迹是由次序决定的符号。特别地 $W_I=J_I$。这些变量只用固定个数的耦合。

对固定 $p$ 存在常数 $b,c,C>0$，使充分大 $N$、所有 $|t|\le b\sqrt N$ 有

$$
 \boxed{\displaystyle
 \big\|a_S(t)-M^{-p/2} W_S(it)^p e^{-t^2/2}\big\|_{L^2(J)}
 \le C N^{-2p-1}e^{-c t^2}
    (|t|^{p+1}+|t|^{p+2}+|t|^{p+4}) .}
 \tag{1}
$$

对 $|S|\equiv2\bmod4$，给定任意 $B>0$，缩小 $b=b(B,S)>0$ 后，充分大 $N$ 有

$$
 \sup_{|t|\le b\sqrt N}\|a_S(t)\|_{L^2(J)}
 \le e^{-BN}.
 \tag{2}
$$

(1) 包含 $p=0$ 的标量情形。振幅在 $L^2$ 中估计，(2) 没有把上确界放进该范数。

取固定非负 $K\in C_c^\infty((-1,1))$，$\int K=1$，令 $K_\eta(y)=K(y/\eta)/\eta$。记

$$
 L_S(E,\eta)=\tau_+\big(\Gamma_S K_\eta(H-E)\big).
$$

则对任意固定 $0<\delta<1/2$，在 $E\in\mathbb R$ 和 $\eta\ge N^{-1/2+\delta}$ 上一致地有

$$
 L_S(E,\eta)=M^{-p/2}W_S
    \int K_\eta(x-E)h_p(x)\phi(x)\,dx
       +O_{L^2}(N^{-2p-1})\qquad (|S|=4p).
 \tag{3}
$$

此处余项对所有 $E,\eta$ 的绝对上确界具有所写 $L^2$ 界。若 $|S|\equiv2\bmod4$，则 $L_S$ 的同一上确界为 $O_{L^2}(N^{-A})$，对每个固定 $A>0$ 成立。只要 $K$ 是非负、积分一、傅里叶变换紧支撑的 Schwartz 函数，(3) 还可取 $\eta\ge C_K/\sqrt N$，常数可依赖固定的阶数。这时 $K$ 一般不在能量轴紧支撑，使用原题闭带时须另处理尾部。

## 高斯展开与支撑

对每个样本，$e^{itH}$ 只有次数为 $4$ 的倍数的 Clifford 分量。事实上，在 Clifford 代数中反转乘积次序的复线性反自同构固定 $H$，因而固定它的每个幂，而它在偶次 $r$ 上的符号为 $(-1)^{r/2}$。又有 $\tau_+(X)=\tau((I+P)X)$，且对偶集 $S$，$P\Gamma_S$ 为 $\Gamma_{S^c}$ 乘一个符号。因为 $N\equiv2\bmod4$，$a_S$ 正好是一个全空间系数乘符号。其支撑 $T$ 在 $|S|=4p$ 时是 $S$，在 $|S|\equiv2\bmod4$ 时是 $S^c$。

写 $\Pi_r$ 为标准实高斯空间中总 Hermite 阶数 $r$ 的正交投影。对 $F=a_S(t)$，记 $D_{\mathbf I}=\partial_{J_{I_1}}\cdots\partial_{J_{I_r}}$，$\mathbf I$ 允许重复。多元 Hermite 正交性和分部积分给

$$
 \|\Pi_r F\|_2^2
   =\frac1{r!}\sum_{\mathbf I}|\mathbb E D_{\mathbf I}F|^2,\qquad
 \sum_{l\ge R}\|\Pi_l F\|_2^2
   \le\frac1{R!}\mathbb E\sum_{|\mathbf I|=R}|D_{\mathbf I}F|^2
   \le\frac{|t|^{2R}}{R!}.
 \tag{4}
$$

第一式把相同的多重指标按其排列数合并。第二式中间量等于 $\sum_{l\ge R}\binom lR\|\Pi_l F\|_2^2$，由对各 Hermite 基求导得到，也可对导数做 Hermite 展开后再分部积分。末步用 Duhamel 公式，$R$ 次指定偏导是 $R!$ 个有序插入积分，每个单纯形体积 $1/R!$，酉传播及各 $\Gamma_I$ 的范数为一，故每个导数模长至多 $|t|^R M^{-R/2}$。

在全空间独立改变 Majorana 坐标的符号，保持相应耦合的高斯律。由此 $\mathbb E D_{\mathbf I}F$ 只能在
$I_1\mathbin\triangle\cdots\mathbin\triangle I_r=T$ 时非零。若 $T=S^c$，最小阶数为 $(N-|S|)/4$ 或更大，取这一阶作为 (4) 的 $R$，以 $R!\ge(R/\mathrm e)^R$ 即得 (2)。

## 带指定插入的弦图

现设 $T=S$，$|S|=4p$，并固定满足支撑条件的 $\mathbf I$。下面证明，对某些绝对常数 $\theta,b_0,c_0>0$ 及 $r\le\theta N,\ |t|\le b_0\sqrt N$，

$$
 \left|\mathbb E D_{\mathbf I} a_S(t)\right|
   \le M^{-r/2}|t|^r e^{-c_0t^2}.
 \tag{5}
$$

若 $r=p$，记 $\epsilon_{\mathbf I}=\tau(\Gamma_S\prod_j\Gamma_{I_j})$，则还有

$$
 \left|\mathbb E D_{\mathbf I} a_S(t)
   -M^{-p/2}(it)^p\epsilon_{\mathbf I}e^{-t^2/2}\right|
 \le C M^{-p/2}|t|^p e^{-c_0t^2}
           (p t^2+t^4)/N .
 \tag{6}
$$

为此在 $[0,1]$ 给 $r$ 个有编号的插入独立分配均匀位置 $u_j$。再令一条随机弦 $x=(I,a,b)$ 由独立均匀四元组 $I$ 和两个独立均匀位置 $a,b$ 给出，分布记作 $\mu$。对两条弦定义

$$
 w(x,x')=(-1)^{|I\cap I'|\mathbf 1_{\text{两对端点交错}}},\qquad
 h(x)=(-1)^{\sum_j |I\cap I_j|\mathbf 1_{\min(a,b)<u_j<\max(a,b)}} .
$$

固定插入后令

$$
 \Xi_h(z)=\sum_{l\ge0}\frac{z^l}{l!}
 \int\prod_{i=1}^l h(x_i)\prod_{i<j}w(x_i,x_j)\,d\mu^l,\qquad
 z=-t^2/2 .
$$

所需导数期望等于 $M^{-r/2}(it)^r$ 乘以

$$
 \mathbb E_u
 \left[\tau\left(\Gamma_S\prod_{j\ {\rm 按}\ u_j\ {\rm 排序}}\Gamma_{I_j}\right)
           \Xi_h(-t^2/2)\right].
 \tag{7}
$$

逐项验证如下。展开指数，对 $r$ 个有编号的偏导固定位置，其余位置中高斯 Wick 配对留下 $l$ 对相同的四元组。系数计数为 $(2l+r)!/(2^l l!)$，与指数的分母相消，每对的标度 $M^{-1}$ 和求和给均匀四元组。将每对左端点移到其右端点相消，穿过指定插入给 $h$，与另一对交错给 $w$，嵌套时穿过两次。位置的均匀排列正由上述连续变量产生。导数指标相同时仍按编号计数。对固定 $N,t$，幂级数、有限阶偏导与高斯期望可交换，例如用常数乘 $\exp(|t|\sum_I |J_I|/\sqrt M)$ 控制。

### 连通展开

设 $u(x,y)=w(x,y)-1$，则 $|1+u|=1$ 且

$$
 \sup_x\int |u(x,y)|\,d\mu(y)\le32/N,\qquad
 \left|\int h\,d\mu-1\right|\le32r/N.
 \tag{8}
$$

这里只需并集界，每个指定的四元组与独立均匀四元组相交的概率至多 $16/N$。将 $\prod(1+u)$ 展开，按连通分量分组得到形式恒等式

$$
 \Xi_h(z)=\exp\left(\sum_{l\ge1}\frac{z^l}{l!}
 \int\prod_i h(x_i)\sum_{G\text{ 连通}}\prod_{\{i,j\}\in G}u(x_i,x_j)\,d\mu^l
 \right).
$$

对固定 $l$ 个点的所有边取严格全序。按 Kruskal 算法得到的最小生成树划分连通图。每棵树所对应的图正是树加任意一组可选边，其中一条树外边可选当且仅当它晚于树中连接两端点的路径上的每条边。这由按序扫描时是否已经连通判定。因此每组乘积求和等于树边的 $u$ 之积乘所有可选边上的 $1+u$ 之积。后者模长一。对树逐次积分叶子，用 (8)，得到第 $l\ge2$ 项的绝对值上界

$$
 \frac{|z|^l}{l!}\,l^{l-2}(32/N)^{l-1}.
$$

这里使用有标号树计数 $l^{l-2}$，也可用逐次删除最小叶子记录相邻点的 Prüfer 序列直接得到。取 $|z|\le c_1 N$，$c_1$ 充分小，由 $l!\ge(l/\mathrm e)^l$ 知这些项绝对值总和至多 $C|z|^2/N$。形式恒等式因而在此圆盘解析成立。指数中一次项是 $z\int h\,d\mu$。代入实数 $z=-t^2/2$，

$$
 \Xi_h(-t^2/2)=\exp(-t^2/2+E_h),\qquad
 |E_h|\le C(rt^2+t^4)/N .
 \tag{9}
$$

取 $\theta,b_0$ 充分小，右端误差至多 $t^2/4$。(7) 即给出 (5)。若 $r=p$，四元组必两两不交，故指定插入的次序不影响迹。用 (9) 及 $|e^x-1|\le |x|e^{|x|}$ 得到 (6)。

## 余项求和

选 $R=\lfloor\theta N\rfloor$。先对 $p+1\le r<R$ 计数。将 $r$ 个四元组写成 $4r$ 个有序位置。为 $S$ 中每个元素标记一个出现位置，剩余位置可以两两同值配对。每种标记、配对与填法给一个词，允许重复计数并放宽四元组内互异的要求。每个合法四元组序列原有 $(4!)^r$ 种词序。因此满足支撑条件的序列个数至多

$$
 \frac{(4r)!}{(4!)^r 2^{2(r-p)}(2r-2p)!}\,N^{2r-2p}.
$$

由 (4)、(5)，第 $r$ 阶平方范数至多 $e^{-2c_0t^2}$ 乘以

$$
 B_r=\frac{(4r)! |t|^{2r} N^{2r-2p}}
             {r!\,(4!M)^r\,2^{2(r-p)}(2r-2p)!}.
$$

$t\ne0$ 时 $B_{r+1}/B_r\le C_p(r+1)t^2/N^2$，直接消去阶乘即可。再缩小 $b\le b_0$，使该比值在所需范围内至多 $1/2$，总和由 $2 B_{p+1}\le C_p N^{-4p-2}|t|^{2p+2}$ 控制。高于或等于 $R$ 的余项用 (4)。继续缩小 $b$，使 $|t|^{2R}/R!\le |t|^{2p+2}e^{-c_2N}$，其中 $c_2>0$ 为固定常数。这可以在 $|t|^{2R-2p-2}\le (b\sqrt N)^{2R-2p-2}$ 后用阶乘下界实现。该项可吸收进 (1) 的平方。$t=0$ 时直接验证。

低于 $p$ 的项全零。第 $p$ 阶只有无重复的分拆，Hermite 单项就是相应 $J_I$ 的乘积，(6) 的主项求和恰给出 (1) 的超 Pfaffian。误差只含依赖于 $p$ 的有限项。对 $p=0$ 相应的唯一项就是均值。合并所有阶数得到 (1)。

## 傅里叶反演和局部谱律

取 $\widehat K(t)=\int K(x)e^{-itx}dx$。$L_S$ 等于 $(2\pi)^{-1}\int\widehat K(\eta t)e^{-itE} a_S(t)\,dt$。主项的反演用 $\int e^{itx} h_p(x)\phi(x)\,dx=(it)^p e^{-t^2/2}$。在 $|t|\le b\sqrt N$ 上将 (1) 的右端乘 $\|\widehat K\|_\infty$ 积分，利用 Minkowski 不等式，正好得到 (3) 所需的余项界。这里在取 $L^2$ 前可先对 $E,\eta$ 作上确界，因为已经使用绝对值积分控制。其余 $t$ 用 $|a_S(t)|\le1$ 和 $\sup_{\eta\ge N^{-1/2+\delta}}|\widehat K(\eta t)|\le C_l(1+N^{-1/2+\delta}|t|)^{-l}$。取 $l$ 任意大，该区间贡献快于任意逆幂，主项本身的尾部也指数小。对 (2) 做同样反演给出所述的任意幂估计。若 $\widehat K$ 紧支撑，直接使实际积分全落在 (1)、(2) 的频率区间内即可。

## 对原题的直接推论

令 $H_{[m]}=\sum_{I\subseteq[2m],\ |I|=4}J_I\Gamma_I^{[m]}$，其中局部算符按题面次序作用于前 $m$ 个模式，没有全局归一化因子。取上述紧支撑 $K$ 和 $\eta=N^{-1/2+\delta}$。以 $K_\eta(H-E)$ 在正宇称内作归一化正权重，再取前 $m$ 个模式的偏迹，记作 $\rho_m(E)$。在任意固定有界 $E$ 区间内，分母 $L_\varnothing$ 以趋一概率一致有正下界。由 (3)、$\phi>0$、$h_1(x)=x$ 及有限维局部展开，

$$
 \sup_{|E|\le 1}\left\|
 \sqrt M\big(\rho_m(E)-2^{-m}I\big)-2^{-m} E H_{[m]}
 \right\|_1=O_{\Pr}(\eta+N^{-1}).
 \tag{10}
$$

分母为零时可先任意补值。具体地，四次项的系数除以分母后用加权的 $x$ 与 $E$ 相差至多 $\eta$，八次及以上的 $4p$ 项在乘以 $\sqrt M$ 后为 $O_{\Pr}(N^{-2})$，二模四的项快于任意逆幂，奇次项为零。所有 $W_S$ 都是固定个数标准高斯的固定多项式。

取 $E=1-\eta$。谱窗完全落在 $[-1,1]$ 内，且以趋一概率非空。该局部态是题面允许的精确本征态约化的凸组合。由迹范数凸性和 (10)，

$$
 \boxed{\left(2^{-m}\|H_{[m]}\|_1
                    -\sqrt M\,\Delta_{N,m}\right)_+
        =O_{\Pr}(\eta+N^{-1}).}
 \tag{11}
$$

对每个固定 $m\ge2$，首项的分布不依赖于 $N$，且几乎处处为正，因局部四次单项式线性无关。故对任意正数列 $z_N\to0$，

$$
 \Pr\{\Delta_{N,m}\le z_N/\sqrt M\}\longrightarrow0 .
$$

这把[旧稿的二阶矩下界](https://github.com/TheorySwampland/syk-r-concentration/blob/411fd04ba45ef1d7f078fe6322e1879fbd144ae1/research/syk-strong-subsystem-eth/work/literature-route.md)推进到典型样本。$m=1$ 时局部四次和为空，(11) 不给非平凡下界。

还可将每个精确本征态的偏差以 (10) 中的线性函数为中心。因为该函数在原带的一致大小为 $O_{\Pr}(N^{-2})$，中心化后的全带趋零与原题等价。同一谱窗中，(10) 只控制这些中心化矩阵的加权和。没有得到它们的逐态上界。若窗内存在相反方向的偏差，或者少数态在平均中权重极低，本估计都可能看不到。
