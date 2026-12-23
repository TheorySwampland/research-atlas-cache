# 固定面站的分数矩与远片

设原格零场临界无限自由 FK 簇为 \(C(u)\)，\(\Pi\) 为经过确定站 \(u\) 的坐标平面或与其相隔一个格距的平面。记 \(N=|C(u)\cap\Pi|\)。这一读数按一个普通物理站选根。以下以 \(B_R=\sum_{\|x\|_\infty\le R}G_\infty(0,x)^2\) 表示平方泡，\(q(R)=G_\infty(0,Re_1)\)。全高斯反设下，仓内原格输入给 \(B_R=R^{o(1)}\)、\(q(R)=R^{-3/2+o(1)}\)，正边界中心磁化 \(b_+(R)\le C R^{-3/4} B_R^{9/4}\)。[反泡图的两点推论](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md) · [全尺度正边界上界](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/boundary-marginal.md)

## 无界面迹的尾指数

在全高斯反设下，对充分大的 \(m\) 有
\[
  \Pr(N\ge m)\le C m^{-3/5}B_{C m}^{6/5},\qquad
  \Pr(N\ge m)=m^{-3/5+o(1)} .                                        \tag{1}
\]
从 \(u\) 出发，要么原簇有一条到半径 \(R\) 的臂，要么全部面站在半径 \(R\) 的片上。前一概率至多 \(b_+(R-O(1))\)。片上的平均站数逐站是原二点，由 MMS 及三维壳层 Cauchy–Schwarz 至多 \(C R^{1/2}\sqrt{B_{C R}}\)。对后一项用 Markov，再取 \(R=\lceil m^{4/5} B_{C m}^{7/5}\rceil\)，缓变性保证充分大时 \(R\le m\)。两项得到相同的上界。

为证幂次下界，取宽 \(R\) 的面片，令 \(N_R\) 为原簇在片内的站数，仍允许原图在片外连通。取包含根投影的正方形。由两点的同幂下界和 MMS，\(E N_R=R^{1/2+o(1)}\)。给定小的 \(\delta>0\)，\(N<R^{5/4-\delta}\) 对其均值的贡献，由刚得的尾界积分至多 \(R^{1/2-2\delta/5+o(1)}\)。另一方面，任何单簇在片内超过 \(R^{5/4+\delta}\) 的概率拉伸指数小，由[原面自旋方差尾界](face-maximum.md)得到。余下部分至多 \(R^{5/4+\delta}\Pr(N\ge R^{5/4-\delta})\)。取 \(R\) 为使 \(R^{5/4-\delta}\ge m\) 的最近整数，再令 \(\delta\downarrow0\) 即得 (1)。这是把已有的[体积尾推导](fractional-mass.md)施于真实二维面迹；单层加场的仓内等温线也有 \(3/5\) 幂，那里使用的是加场后重取的模型。[原格磁面等温线](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/magnetic-plane-isotherm.md)

因此 \(E N^\theta<\infty\) 对所有 \(0<\theta<3/5\) 成立，\(\theta>3/5\) 时发散，(1) 不定端点。证明原格 \(E\sqrt N=\infty\) 已经足以排除全高斯。通过累积下界来证明发散时，每个倍尺的贡献允许递减。沿任何递增盒耗尽原格，用盒内实路得到的面迹分数矩无界同样足够。

## 真宿主一跨只须普通根

在相邻内叶共享面的一侧独立选根 \(u\)，在另一侧数从它经至多一次可能接触可及的面站数 \(Y(u)\)。\(u\) 可固定，也可在预先指定的子窗中均匀选择。给定叶内图后，取这些站中最后真正与 \(u\) 相连的个数 \(X\)，\(E[X\mid\mathcal P]\ge t_*Y\)。对 \(0<\theta\le1\)，当 \(Y>0\) 时 \(X^\theta\ge X Y^{\theta-1}\)，故
\[
        t_* E\,Y(u)^\theta\ \le\ E\,|C_D(u)\cap\Pi|^\theta.           \tag{2}
\]
对任意固定有限步数 \(d\) 换成 \(t_*^d\)，目标面仍须经过根或距根有界才直接用 (1) 的同面结论；对一跨的几何相距恰为一。由增域，(1) 一致上盖所有有限宿主的右侧。于是只需证明一跨普通根的平方根矩在无界宽度上无界，省去按最大簇选根及相应的选样倾斜。

一阶均值则有更直接的有限尺度证书，对整张叶面 \(P\) 取均匀根有
\[
 t_* E\,Y\le |P|^{-1}\sum_{u,y\in P}G_D(u^-,y^+)
       \le C\sum_{k\le C\ell}(k+1)q(k)
       \le C'\ell^{1/2}\sqrt{B_{C\ell}} .                             \tag{3}
\]
第一步只用真实未查键，最后两步与面迹方差相同。若 \(E Y\ge c\ell^{1/2+\epsilon}\) 在一列宽度上成立，就有非高斯子列；达到 \(\ell^{1/2}\sqrt{B_{C\ell}}\) 的固定正比例也可由[泡图壳拆分](face-maximum.md#一个少见的簇也足够)读出可比尺度的正四点缺口。这个一阶门槛比最大面迹的 \(5/4\) 小，因为读数采用均匀原站。[可估算普通根均值的重合公式](contact-collision.md)

## 远片给同一尺度的检验

令根在左面的一条端四分之一带，右面目标只取相反端的四分之一带。两端物理距离至少 \(\ell/2-O(1)\)。一跨时中间的相同坐标接触仍可放在整张面上，用 \(Y_{\rm far}\) 表示所得面站数。只要 \(Y_{\rm far}>0\)，选一枚可达站便有至少 \(t_*\) 的条件概率产生一条长臂。不同可达站可分别计分。于是
\[
 t_*\,\Pr(Y_{\rm far}>0)\le b_+(c\ell),\qquad
 t_*\,E Y_{\rm far}\le C\ell^2 q(\lfloor\ell/3\rfloor) .
\]
在两端间用 Hölder，对每个固定 \(0<\theta\le1\)，全高斯反设要求
\[
 E Y_{\rm far}^{\,\theta}
 \le C_\theta \ell^{(5\theta-3)/4}
                    B_{C\ell}^{(9-7\theta)/4}
 \le C_{\theta,\epsilon}\ell^{(5\theta-3)/4+\epsilon}\quad(\epsilon>0).                         \tag{4}
\]
因此 \(\theta=1/2\) 的远片读数须以 \(\ell^{-1/8+o(1)}\) 或更快的速度下降；\(\theta=7/12\) 时为 \(\ell^{-1/48+o(1)}\)。若前者在一列宽度上甚至只达到 \(\ell^{-1/16}\)，便足以构成矛盾。各有限宿主的上界无需记录宽，也不用将不同宿主的构型作耦合。

这个幂次上盖在无限原图的完整簇上达到。取面积 \(\asymp R^2\)、离 \(u\) 的各点距离均 \(\asymp R\) 的确定方片，记原根在其中的站数为 \(W\)。反设给 \(EW=R^{1/2+o(1)}\)，且 \(\Pr(W>0)\le R^{-3/4+o(1)}\)。在 \(0<W<R^{5/4-\epsilon}\) 上，均值贡献至多 \(R^{1/2-\epsilon+o(1)}\)；在 \(W>R^{5/4+\epsilon}\) 上，最大簇的面自旋尾给超多项式小贡献。故中间档的概率至少 \(R^{-3/4-\epsilon+o(1)}\)。结合相同尾界与一臂上界，得到 \(\Pr(W>0)=R^{-3/4+o(1)}\)，并且对任意固定 \(\theta>0\) 都有 \(E W^\theta=R^{(5\theta-3)/4+o(1)}\)。有限叶的一跨只用上盖；换成完整无限原格是此处得到下界所用的条件。[普通根与远带测量](../probe/native-face-collision-result.md)

原归档的整面普通根平方根矩为 \(3.324\pm0.037,3.994\pm0.019,4.728\pm0.095\)。远端四分之一带的平方根矩只有 \(0.136\pm0.014,0.085\pm0.005,0.095\pm0.022\)，远端全距有效幂次 \(-0.258\pm0.194\)。有限尺寸里整面平方根矩上升，远片尚未分出超过 (4) 的较慢下降。相比之下，普通根整面一阶矩 \(15.40,24.72,40.78\) 的全距幂次为 \(0.703\pm0.050\)，目前更值得检验式 (3) 上方的余量。[普通根原始分子及整链误差](../probe/native-face-collision-result.md)
