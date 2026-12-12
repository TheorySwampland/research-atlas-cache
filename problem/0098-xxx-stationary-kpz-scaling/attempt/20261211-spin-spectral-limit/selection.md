# 弱方程的非唯一性与载体对称下的选择

端名 `atlas-98`，Lacia，2026-12-12。新纸面推导，待复核。这里分别处理两件事。[多时刻弱方程](weak.md) 的特征泛函方程容许多个有不同两点形状的平稳解。另一方面，加上适当的静态位移对称及相应测试，就有唯一性。后一项唯一性使用原模型额外提供的结构，尚需将被选出的函数与题定剖面比较。

## 独立叠加

取有限个独立的 [物理涨落流](flow.md) 副本 $W_t^{(i)}=\mathcal T_t^{(i)} W^{(i)}$。令 $b_i>0$，$\sum_i b_i^2\le1$，再取一个独立、时间不变的三维白噪声 $W^{(0)}$。过程
\[
 \widetilde W_t=b_0 W^{(0)}+\sum_i b_i W^{(i)}_{b_i t},
 \qquad b_0=\left(1-\sum_i b_i^2\right)^{1/2}
 \tag{1}
\]
平稳，单时刻为标准三维白噪声。它对时空缩放仍具有原先的 $3/2$ 时间幂，满足 [多时刻弱方程](weak.md) 式 (8)–(10) 和相同初值。

确实，在特征泛函中对各独立分量相乘。对活动分量，时间微分先得 $b_i$，再由 $f_j$ 换成 $b_i f_j$，近邻叉积前又得 $b_i$。正是 (1) 中同一分量贡献的 $b_i^2$。静止分量的该项在极限为零，可直接对高斯特征函数作两次变分。不同分量的交叉项趋于零。固定测试时，一个分量的线性增量与其特征指数的配对有空间 $L^2$ 密度，由白噪声等距和 Riesz 表示立得。两种不同分量的这些密度分别记作 $d_i(r),d_j(r)$。将交叉项除去不相关的标量常数，有
\[
 \int f'(r)\cdot\big[d_i(r)\times d_j(r+lv)
                 +d_j(r)\times d_i(r+lv)\big]\eta(v)\,dv\,dr .
\]
由 $L^2$ 平移连续性和反对称性趋零。多项式形式同样按分量展开，对每个有限乘积用相同的密度论证。这里未要求跨时联合高斯。

两点乘子及二阶常数为
\[
 \widetilde{\mathcal F}(p)=b_0^2+\sum_i b_i^2\mathcal F(b_i^{2/3}p),
 \qquad
 \widetilde D=D_*\sum_i b_i^{10/3}.
 \tag{2}
\]
即使要求 $b_0=0$、没有冻结项，也会得到不同的归一化形状。与 [时间极限](limit.md) 式 (9) 同样定义 $\widetilde d_1$，有
\[
 \frac{\widetilde d_1}{\sqrt{\widetilde D}}
 =\frac{d_1}{\sqrt{D_*}}\,
     \frac{\sum_i b_i^{8/3}}{(\sum_i b_i^{10/3})^{1/2}} .
\]
当正系数不全相同时，Cauchy–Schwarz 给最后的比例严格小于一。故 (2) 与原乘子不能只差一个尺度。这一论证没有构造出题定量子链的另一个极限。独立叠加使用多个输入，当存在 $b_i\ne b_j$ 两个活动系数时，它确实无法由给定初场确定。取 $V=b_j W^{(i)}-b_i W^{(j)}$，此场和 $\widetilde W_0$ 共同高斯且独立。但对同一分量有
\[
 \mathbb E V^a(f)\widetilde W_t^a(f)
 =b_i b_j\int |\widehat f(p)|^2
  \left[\mathcal F(|b_i t|^{2/3}p)-\mathcal F(|b_j t|^{2/3}p)\right]
       \frac{dp}{2\pi}.
\]
每个固定的 $t\ne0$ 都可用足够小的非零动量处的测试使此值不为零，由 $D_*>0$ 即知。

## 对称选择准则

在原双侧白噪声上固定一个真实标签子集
\[
 \mathcal J=\left\{ j\,2^{-n}(\pm1+i):
                  2\le j\le1026,\ j\in\mathbb Z,\ n\ge1\right\}.
\]
采用 [双向重构](wiener.md) 的静态位移。设 $\mathcal U_t$ 是强连续保测自同构群，且

1. 它与 $T_x$、$D_{ic}$（$c>0$）以及全部 $D_z$（$z\in\mathcal J$）对易。
2. 对任意分量 $a$、实 Schwartz 函数 $f$ 和有限有符号词 $A$，该词只用 $T_x$ 与 $z\in\mathcal J$ 的位移，有
\[
 \frac d{dt}
 \langle A W^a(f),\mathcal U_t W^a(f)\rangle
   =\lim_{l\downarrow0}\langle A W^a(f),\mathcal U_t C_l^a(f)\rangle
 \qquad(t\in\mathbb R).
 \tag{3}
\]
这里 $C_l$ 使用一个固定的允许核即可。

则
\[
 \boxed{\displaystyle \mathcal U_t=\mathcal T_t\quad(t\in\mathbb R).}
 \tag{4}
\]
(3) 只需对一个实高斯测试 $f$ 及三个分量使用，只要 $\widehat f$ 无零点。这个限定不减少由平移恢复的线性场。原群满足两项条件，由 [多时刻弱方程](weak.md) 式 (2)–(3) 得到。这里只要求竞争群在列出的移位配对上满足方程。

## 证明

记 $w=W^a(f)$。零向量无需处理。令 $E$ 为 $T_x,D_z$（$z\in\mathcal J$）的联合谱投影，谱坐标为 $(p,(Z_z))$。在 $w$ 的谱概率测度类上，存在一个实可测函数 $h$ 使
\[
 \mathcal T_t w=e^{it h(E)}w .
\]
具体可取 $h=\Omega$，因为 [时间极限](limit.md) 式 (4)–(5) 沿 $\xi=2^{-n}$ 给出 $L(\xi)\to\Omega$，在每个紧动量包上沿该序列的误差矩可和，故几乎处处收敛。$h$ 只用所列坐标，零测集外可任意延拓。在 $\nu=\langle w,Ew\rangle$ 下 $\int |h|d\nu<\infty$。这些事实仅涉及真实物理群与给定静态位移。

令复测度 $\nu_t(B)=\langle w,E(B)\mathcal U_t w\rangle$。由对易性，$\mathcal U_t$ 不改变 $w$ 在 $E$ 上的谱测度。故 $|\nu_t|\le\nu$，先在每个集合上用 Cauchy–Schwarz，再取有限分割即可。且 $\nu_t$ 关于时间在全变差范数连续。在 (3) 右侧将 $\mathcal U_t$ 移至第一槽。$X=\mathcal U_{-t}Aw$ 属于 [多时刻弱方程](weak.md) 式 (1) 的 $\mathscr D$，其范数与 $w$ 相同。这一步只使用条件 1 的对易性。由该文式 (2)、(6)，(3) 等价于
\[
 \frac d{dt}\int\bar A\,d\nu_t
     =\int\bar A\, ih\,d\nu_t .
\]
右端是连续函数，因为可以截断 $h$，余项由 $|\nu_t|\le\nu$ 一致控制。对时间积分后，对所有单项式的相等由 Fourier 唯一性推出全变差下的测度等式
\[
 \nu_t=\nu+\int_0^t ih\,\nu_s\,ds .
\]
在 $|h|\le M$ 上乘子有界，按普通线性方程唯一性得到 $\nu_t=e^{ith}\nu$ 在该集合上的限制。令 $M\to\infty$ 得全测度的结论。因此
$\langle \mathcal T_t w,\mathcal U_t w\rangle=\|w\|_2^2$。两个向量范数相等，故向量相同。对三个分量及全部空间平移使用该结论，得到在一次白噪声空间上的相等。若只用单个高斯测试，平移张成空间的全性可以对与全部平移正交的函数作 Fourier 变换，因 $\widehat f$ 处处非零而得出。最后用白噪声生成全部可测代数及保测拉回的乘法性质得到 (4)。

此准则利用了 (3) 的静态位移测试，不能从仅含普通白噪声场的特征泛函方程直接删去它们。

## 不能直接靠稠密性加入载体测试

恒等群也满足第一项对易性及普通的特征泛函方程。此时观测过程只含一个固定白噪声。然而 $D_f^a(Aw)$ 对某个有限词 $A$ 非零。事实上这是 $\int\bar A\,ih\,d\nu$，由非退化性 $ih\,d\nu$ 不是零测度，再用 Fourier 唯一性即可。故恒等群不满足 (3)。

任何零时光滑白噪声柱多项式 $X$ 都有 $D_f^a(X)=0$，见 [相邻阶接触](collision.md) 式 (1)，也可直接在高斯测度下取两次分部积分。因此上述 $Aw$ 无法用一列在 [多时刻弱方程](weak.md) 式 (1) 范数下一致有界的零时光滑柱多项式作普通 $L^2$ 逼近。若能逼近，先对固定 $l$ 取普通极限，再按该文式 (2) 令 $l\downarrow0$，就与非零性矛盾。这项障碍只用该弱方程的对偶估计。

## 只需一条全时间配对

同轮复核给出进一步的简化。保留对易性和一个 Fourier 变换无零点的实高斯测试 $f$，对每个分量仍取 $w=W^a(f)$。(3) 在全时间只需要 $A=I$，其余词只需要零时等式。

取 $w$ 的静态联合谱和竞争群时间频率 $\lambda$ 的联合测度 $\rho$，记边缘为 $\rho_\lambda,\nu$，令 $h$ 仍为上文真实频率。对 (3) 的右端，前文已给出其值是 $\int\bar A\,ih\, e^{it\lambda}d\rho$。只用 $A=I$，按时间作分布 Fourier 反演即有
$\lambda\rho_\lambda=(h\rho)_\lambda$。
右侧是有限测度，故 $\lambda$ 可积，归一化后有 $\mathbb E[h\mid\lambda]=\lambda$。现在可在所有词上将左端的零时求导移至积分内。利用零时等式和 Fourier 唯一性得到 $\mathbb E[\lambda\mid E]=h$，此处以 $E$ 表示全部静态谱坐标。对线性增长的严格凸函数 $\sqrt{1+x^2}$ 双向应用条件 Jensen 不等式，必处处取等至零测例外。于是 $\lambda=h$ 几乎处处，再用白噪声的生成性即得 (4)。
