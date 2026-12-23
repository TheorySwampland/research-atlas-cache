# 同一二值模型族的两个临界窗口

每个物理站点有 \(N\ge2\) 枚自旋，\(X_x=N^{-1}\sum_i\sigma_{xi}\)。站内任两枚自旋的耦合为 \(k\ge0\)，每对相邻物理站之间的作用量指数为 \(\gamma X_xX_y\)。以下用无限自由态易感率的阈值定义 \(\gamma_c(N,k)\)。各个有限 \(N\) 都是三维、空间最近邻的 Griffiths–Simon 型铁磁模型。

## 有统一非高斯信号的二值参数

固定 \(R\) 和 [弱四次模型](critical-comparison.md#模型与弱耦合输入) 的先验、近临界耦合 \(j_0\)。先选一个大自由盒，使式 (1) 的未归一化负四阶下界和方差下界在盒中各保留至少一半。四个固定分离源也可同时选入。然后选 \(j_-<j_0\) 足够接近 \(j_0\)，且 \(j_->j_0/2\)，有限盒连续性使上述下界再保留一个固定比例。这保证 \(j_-<j_c(\rho_R)\)。

取该先验的等权 Griffiths–Simon 逼近，\(Y_x=c_N\sum_i\sigma_{xi}=A_NX_x\)，其中 \(c_N=(12\lambda)^{-1/4}N^{-3/4}\)、\(A_N=Nc_N\)。其站内耦合 \(k_R^-\) 由先验决定，对充分大 \(N\) 为正。用 \(Y\) 的单位记站间强度为 \(j\)，即 \(\gamma=jA_N^2\)。在已选的有限盒上，令 \(N\to\infty\) 保留磁化矩，故同一批未归一化下界在大 \(N\) 的真实二值模型上成立。Ising 型逼近的临界点满足 \(\liminf_N j_{c,N}\ge j_c(\rho_R)\)。因此可取一个有限 \(N_R\)，使 \(j_{c,N_R}\ge j_-\) 并保住全部选定的下界。不需要临界四点本身沿 \(N\) 收敛。[GPPS 的束自旋与有限盒矩收敛，式 (3.4)、命题 3.24](https://arxiv.org/html/2211.00319v2) · [Duminil-Copin–Panis 命题 3.7(i) 与三维适用范围](https://arxiv.org/html/2404.05700v2#S3)

增加站间耦合到 \(j_{c,N_R}\)，再扩大自由盒，CJN 单调性保留未归一化四阶下界。扩大盒可视为在独立的新束间开正键。对 GS 线性坐标 \(Y\)，临界红外界的系数由空间耦合 \(j_{c,N_R}\ge j_0/2\) 控制，因跨越反射面的相互作用正是 \(jY_xY_y\)。因此每个磁窗的临界方差至多 \(C_f R^5\)，常数不含 \(N_R\)。在 \(Y\) 单位下应用归一化，再换回 \(X=Y/A_N\)，得到 [式 (2)](critical-comparison.md#临界点上的四阶比较) 的二值版本，包括四个分离的窗。每个 \(R\) 只用一份固定参数的、无限体积的、精确临界的二值模型。扩大 \(N_R\) 所需的速率未估计。[CJN 定理 1](https://arxiv.org/html/2611.09151v1) · [GS 红外界及场单位，Aizenman–Duminil-Copin §5.4](https://arxiv.org/html/1912.07973v4#S5.SS4)

## 两端都靠近束内平均场临界点

还可以在保证原 Ising 极限的那一端也让每一束的绝大部分自旋继续涨落。这里用物理坐标 \(Y=(12g)^{-1/4}N^{-3/4}\sum_i\sigma_i=A_N(g)X\) 写磁源。对于 Binder 比值，\(X\) 与 \(Y\) 的区别精确相消。

固定任意单站四次先验 \(\rho(dx)\propto e^{-g x^4-a x^2}dx\)。其标准等权 Ising 逼近在 **各自临界耦合** 的有限个局部磁化矩收敛到 \(\rho\) 模型的临界矩。这里需要补上普通有限盒 GS 逼近没有直接给出的两步。

1. 用 \(Y\) 单位记临界耦合 \(j_{c,N}\)。Duminil-Copin–Panis 命题 3.7(i) 给下极限。取 \(j>j_c(\rho)\)，GPPS 的平移不变 Gibbs 态定理使自由态为正、负纯态的对称混合，故 \(G_{\rho,j}(x,y)\ge m_+(j)^2>0\)。可先选一块固定大窗，再选足够大的有限自由盒，使其方差超过 \(C r^5/j\)，其中 \(C\) 是块自旋红外界的常数，\(r\) 是窗半径。有限盒 GS 逼近保住这个严格违反。若尚有 \(j\le j_{c,N}\)，增大盒后同一方差又必须满足该红外界。故 \(\limsup_N j_{c,N}\le j_c(\rho)\)。
2. 在固定有限盒，GKS 将 \(j_{c,N}\) 的偶自旋单项式夹在 \(j_c(\rho)\pm\epsilon\) 的相同单项式之间。先用 GS 有限盒收敛，再用有限盒参数连续性。要把盒耗尽与 \(N\) 统一起来，对含有限个插入点的非负源 \(w\) 用六面反射上界，方差损失至多 \(C\|w\|_1^2/(j_{c,N}(L-r))\)。其余固定偶矩的误差用该方差损失的相对量 \(\delta\) 控制为 \(C_m V^m\delta[1+\log(1/\delta)]^{m-1}\)。有限 Ising 束的常数与每束的点数、权重之和无关。固定先验时 \(V\) 有一致上界，非零 \(w\) 也有下界。上述估计可在阈值下方先耗尽，再利用自由矩的左连续传到阈值。令 \(L\to\infty\) 即得所述临界局部矩收敛。[GPPS 定理 1.2–1.3 与命题 3.24](https://arxiv.org/html/2211.00319v2) · [临界点下半连续性](https://arxiv.org/html/2404.05700v2#S3) · [束自旋的六面反射与磁矩比较，式 QB5、QB10](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/quartic-boundary-capture.md)

在同一个 \(R\) 取两份先验。弱端选 \(g_-=u/R,\ a_-=(c^{-1}+\nu)/2\)，强端选 \(g_+=R^3,\ a_+=-2g_+\)，即通常的 \(g_+(x^2-1)^2\) 双井。强端的连续标量自由临界态已有全磁化场比较，因为 \(R^2/g_+=R^{-1}\to0\)。上面的临界逼近容许为两端选**同一个**有限 \(N_R\ge R^{10}\)，在 \(Q_{\lceil R^2\rceil}\) 内把两端所有至 \(2\lceil R\rceil\) 阶的局部矩误差同时压到 \(e^{-R^2}\)，并使两端临界 \(j_{c,N_R}^{\pm}\) 充分接近各自的标量临界值。每次近似只有有限多个条件，本文没有估计最小 \(N_R\)。这给强端相同的方差归一磁化场极限。具体地，固定阶的格点求和只乘 \(R\) 的多项式。窗外 Schwartz 尾可用一致的单点矩界截去，该界来自 \(j_{c,N_R}^{\pm}\gtrsim1\) 的红外界和 GHS。磁化矩的可定律性和场紧性由原归一化的次高斯界及对 Schwartz 有界集一致的二阶比较传递。[均匀双井的原磁化场比较，式 HW3、HW13 及后文](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/homogeneous-hardening-window.md)

两端的真实微观参数（无向边计一次）为

\[
 Nk^\pm_R=1-\frac{2a_\pm}{\sqrt{12g_\pm N_R}},\qquad
 \gamma^\pm_c=j_{c,N_R}^{\pm}\sqrt{\frac{N_R}{12g_\pm}} .
\]

二者均有 \(Nk^\pm_R\to1\)。而 \(E X_x^2=A_N(g_\pm)^{-2}E Y_x^2\to0\)，因为 \(g_\pm/N_R\to0\) 且 \(E Y_x^2\) 受红外界控制。两端均有大量不一致的微观自旋，强端通过集体磁化实现原 Ising 标度。弱端 \(j_{c,N_R}^-\) 的一致上界也可由 \(V(R)\gtrsim R^5\) 及 \(V(R)\lesssim R^5/j_{c,N_R}^-\) 得到，强端 \(j_{c,N_R}^+\to\beta_I\)。因此从弱端到强端，站内键要增加，而同一对束的总交换强度要下降，比例为

\[
 \gamma^-_c/\gamma^+_c\asymp \sqrt{g_+/g_-}=R^2/\sqrt u .
\]

这个因子也等于单条跨束微观键的强度比。两端的束内参数很接近，单向铁磁比较却仍缺另一种空间交换机制。

## 有原 Ising 标度极限的有限锁合参数

还有一种可给出显式速率的强端选法。沿用同一个 \(N_R\)，在束平均 \(X\) 的单位下比较到普通 Ising。这里用 \(k_R^{\rm lock}\) 记锁合参数。令 \(\rho_{N,k}\) 为断开站间耦合后 \(X_x\) 的单站律，写

\[
 \eta=\frac{\rho_{N,k}(|X|<1)}{\rho_{N,k}(|X|=1)}
 \le (1+e^{-kN})^N-1.
 \tag{1}
\]

设一束里有 \(v\le N/2\) 枚少数自旋。相对全同号，站内指数少了 \(2kv(N-v)\ge kNv\)，求和即得 (1)。写 \(\beta_I\) 为普通临界最近邻 Ising 耦合。存在与 \(N,k\) 无关的 \(C,\eta_0>0\)，当 \(\eta\le\eta_0\) 时，

\[
 \beta_I\le \gamma_c(N,k)\le\beta_I+C\eta .
 \tag{2}
\]

证明可直接在振幅 \(r_x=|X_x|\) 与符号的 FK 联合表示上进行，\(r_x=0\) 时附加独立公平符号。固定 \(\gamma\le B=\beta_I+1\)，给定无色开键 \(\omega\) 与其它站的振幅，将 \(r_x=1\) 换为 \(r_x<1\) 时，开键因子 \(2\sinh(\gamma r_xr_y)\) 只会减小，每枚闭键因子 \(e^{-\gamma r_xr_y}\) 的比至多为 \(e^B\)。故给定 \(\omega\) 时，任一站未锁合的概率至多为 \(e^{6B}\eta\)。这个界在少看一枚键时仍成立。

固定其余开键，一条边的两端是否已经相连记为 \(c\in\{0,1\}\)。给定振幅时的开键率是 \(F_c(\gamma r_xr_y)\)，其中 \(F_1(t)=1-e^{-2t}, F_0(t)=\tanh t\)。积分振幅后，开键率介于 \((1-2e^{6B}\eta)F_c(\gamma)\) 与 \(F_c(\gamma)\) 之间。两函数在 \([0,B]\) 的导数均有正常数下界，故这个边际 FK 律夹在普通 Ising 的 \(\max(0,\gamma-C\eta)\) 与 \(\gamma\) 两个 FK 律之间。可用单键热浴的有序耦合，连通状态 \(c\) 对开边递增。对不同站 \(x,y\)，\(E[X_xX_y]=E[r_xr_y\mathbf1_{x\leftrightarrow y}]\)，所以这两个普通两点分别给下、上界，下界再乘 \(1-2e^{6B}\eta\)。取自由耗尽并用易感率阈值即得 (2)。

**观察盒的比较。** 用 \(Q_r=[-r,r]^3\cap\mathbb Z^3\)。在各自的临界自由态中，\(L\ge2r+2\)、\(r\ge1\) 时，

\[
 \left\|{\cal L}_{N,k,\gamma_c}(X|_{Q_r})
       -{\cal L}_{I,\beta_I}(\sigma|_{Q_r})\right\|_{\rm TV}
 \le C\left(\frac{r^6}{L-r}+ L^3\eta\right).
 \tag{3}
\]

先在 \(Q_L\) 比较两份自由盒律。束模型中至少一站未锁合的概率至多 \(C L^3\eta\)。条件于全盒均锁合，所有立方格自旋的条件律恰是 \(\gamma_c\) 的普通 Ising。由 (2) 两种普通 Ising 的对数权之差（模常数）振幅至多 \(CL^3\eta\)，故总变差也至多这一量级，大于一时取平凡界。

再看从无限自由态到自由盒的费用。为每站选第一枚微观自旋，用全图与自由盒的标准单调 FK 耦合。若 \(Q_r\) 内这些代表的连通分划相同，可以给对应簇相同的公平颜色。分划失配概率至多为代表中所有不同站点对的二点损失之和。两种测度各自具有束内置换对称性，故异站代表的二点恰为 \(E[X_xX_y]\)。同站 \(E[X_x^2]\) 的盒边界差也由 GKS 非负，因而上述总和至多为 \(Q_r\) 总束磁化的方差损失。

六面反射的自由盒估计把这笔损失上盖于 \(2\sum_F\sum_{x,y\in Q_r}G(x,\theta_Fy)\)。反射每个物理格面时固定其上各束的内部标号，常数与束大小无关。利用临界红外界与 MMS，物理二点在这些镜像距离上至多 \(C/[\gamma_c(L-r)]\)。可先在易感率有限的 \(\gamma<\gamma_c\) 取环面极限，再令 \(\gamma\uparrow\gamma_c\)。有限集的自由关联在阈值处左连续，来自自由盒单调耗尽和有限盒连续性。普通 Ising 亦用此估计。最后在 \(Q_r\) 用真实束平均替换所选代表，未锁合概率至多 \(C r^3\eta\)。三角不等式给 (3)。[有限 Ising 束的六面反射估计，式 QB6–QB10](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/quartic-boundary-capture.md) · [红外界与 MMS](https://arxiv.org/html/2404.05700v2#S1.SS1)

例如取 \(k_R^{\rm lock}=[5R+\log(2N_R)]/N_R\)，则 \(\eta\le e^{-5R}\)。在 (3) 取 \(r=\lceil R^2\rceil,\ L=\lceil e^R\rceil\)，总变差至多为 \(C R^{12}e^{-R}\)。这是保守的充分选法。对任意固定 Schwartz 测试，格外尾部 \(\sum_{x\notin Q_r}|f(x/R)|\) 比任意指定的 \(R\) 逆幂都小，因为两种自旋幅度均至多一。固定正参考窗的原方差至少为 \(c_fR^3\)。故两边用该方差归一时，每个有限组磁化读数可耦合到差依概率趋零，全部固定阶混合矩也相合。盒内一致的事件不依赖测试，盒外估计对任一有界 Schwartz 测试集一致，这也给出相同的磁化场子列极限。

## 为什么不能把弱端直接锁回一条原键

这项代价适用于任意有限的零场铁磁束，内部可用不同正权。令 \(S=\sum_i a_i\sigma_i\)、\(A=\sum_i a_i\)、\(v=E S^2\)，所有 \(a_i\ge0\)。把第 \(i\) 枚自旋钉正，剩余铁磁图只增加非负外场，故 GHS 给

\[
 \kappa_4(\sigma_i,S,S,S)+2(E\sigma_i S)^3
 =\kappa_3(S\mid \sigma_i=+1)\le0 .
\]

乘 \(a_i\) 后求和，并用 Jensen，得到

\[
 -\kappa_4(S)\ge 2v^3/A^2 .
 \tag{4}
\]

对于本次弱端的单站先验，记 \(s_R^2=\int x^2\,d\rho_R\)。由 (10) 的选择 \(\nu=O(u/R)+O(R^{-2})\)，故 \(s_R^2\to c>0\)。归一到单站方差一后，四次系数是 \(b_R=\lambda s_R^4\asymp u/R\)。在单位方差的高斯单站附近，归一化负四阶为 \(24b_R+O(b_R^2)\)。系数可由单变量积分得到。对归一化和二阶矩同时求导，四次得分为 \(-(z^4-6z^2+3)\)，该 Hermite 多项式的高斯平方范数为 \(24\)。小正 \(b\) 的二阶余项由固定高斯尾下的多项式矩控制。

因此任一正权铁磁束若在单位场下逼近这个单站先验到 \(v\asymp1\)、\(-\kappa_4(S)\le C u/R\)，(4) 迫使 \(A^2\gtrsim R/u\)。取 \(N_R\) 时可以同时要求这两个单站矩精度。弱端临界站间耦合在这些单位下 \(j\ge c_0>0\)。若只增加站内键直至锁死，又不减少已有站间耦合，锁死后每条物理键的系数至少为 \(jA^2\gtrsim R/u\)。普通临界 Ising 需要固定的 \(\beta_I\)。改变 \(S\) 的单位会反向改变 \(j\)，乘积 \(jA^2\) 不变。

这定量限制了“每束收成原来一站，只靠增键单调性传回”的实现。12.1 已给出单位振幅预算下的定性障碍。同一束族在自己的临界线上从弱端到强端必须重调站间耦合，CJN 的单调符号不能跨过这笔减量直接使用。[12.1 的有界振幅束与硬端比较](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/hard-endpoint.md#用真实铁磁键合并站内自旋时的四次系数)
