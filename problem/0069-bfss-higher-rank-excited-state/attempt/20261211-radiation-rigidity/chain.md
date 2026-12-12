# 全部充分小的固定正行比

[入口](ATTEMPT.md) · Lacia · atlas-69

## 定理

对原题 $SU(3)$ 的任意普通旋转类型或正能 superspin，记第一、二行为 $n,b$。有 $\beta_{\rm c}>0$，使**每个固定** $0<\beta<\beta_{\rm c}$ 满足
$$
 \boxed{\quad n\to\infty,\qquad b/n\to\beta
 \quad\Longrightarrow\quad
 \liminf\frac{E}{n^{2/3}}>D_{1,1}(\beta)
 \quad}
\tag{1}
$$
对实际正点能量成立。包括全部末两行、颜色号及宇称。对这一开区间的任一紧子集，有统一的正间隙和充分大 $n$ 的下界。没有对 $\beta\downarrow0$ 给出统一间隙，也不包括 $b/n\to0$ 的序列。

这个结论把[离散的全部相接窗](higher.md)在零行比附近接成一个去心区间。不是从各 $\eta_q>0$ 的存在推断它们重叠；下面对每个指定行比直接构造一个真实横截，选用的单边占据甚至可以越过最邻近的那一层。

## 所选交面

若 (1) 不成立，按[几何下界](ratio.md)只能有等号极限。按[正行比传播](transport.md)末两行有界，取普通型最高磁场。用[短根记号](thin.md)，三角井为 $x=s e_1,\ y=v e_2$，$s=\epsilon^2,\ v\asymp1$，
$$
 R=\sqrt{1+3v^2/s^2}\asymp\epsilon^{-2},\qquad r=\epsilon^{13/4}.
$$
由[统一井球](radius.md)，在缩放的循环截面坐标中，井相位 $S$ 给 $c r$ 球内的原场指数上界及回传。这里 $c$ 与充分小的 $\epsilon$ 无关。

取奇整数 $m=2q-1$ 满足 $1\le m-R<3$，因此 $q\ge3$。指定短根的 $2q$ 量子单边 $P$。沿对齐实子片取
$$
 x=s' e_1,\qquad y=v e_2,\qquad
 s'=\sqrt{\frac{3}{m^2-1}}\,v .
$$
则其余两长根均为 $m$ 倍短根的一半，正好在 $T$ 和 $P$ 的交面。由 $s=\sqrt{3/(R^2-1)}\,v$ 得
$$
 s-s'\asymp\epsilon^4,\qquad
 (s-s')/\sqrt\epsilon\asymp\epsilon^{7/2}=o(r).
\tag{2}
$$
故对足够小 $\epsilon$，所选点确在统一井球内。此时再固定行比及 $q$，对 $h\to0$ 只用固定阶数，不用阶数增长的全纯运算。

## 方向检验

主符号整体乘 $\epsilon$ 不改变井相位。按[对齐子系统](axis.md)，在所选位置井相位限制为两模长的实正相位，横向余导数为零。记
$\alpha=\partial_{s'}S,\ \gamma=\partial_v S$
为**伸缩前**两位置坐标的导数。[相位变化 (1)](phase.md)及其实部 Hessian 的一致正定性给
$$
 -\alpha\asymp (s-s')/\epsilon\asymp\epsilon^3,\qquad
 |\gamma|\lesssim (s-s')/\sqrt\epsilon\lesssim\epsilon^{7/2} .
$$
理由是两点之间只改变 $X_1$，由 Hessian 积分后，转回第一条位置导数另乘 $\epsilon^{-1/2}$。未乘公共 $\epsilon$ 的势差为
$$
 \delta=\sqrt2\big(\sqrt{(s')^2+3v^2}-m s'\big).
$$
在交点 $\partial_{s'}\delta=\sqrt2(1/m-m)$，$\partial_v\delta=O(1)$，于是
$$
 d\delta\cdot b_{\rm drift}
   =\alpha\partial_{s'}\delta+\gamma\partial_v\delta
   \asymp\epsilon>0 .
\tag{3}
$$
这是真实的正向横截。裸动量为[离井检验 (1)](remote.md)，并且 $F=2q\sqrt2 s'\asymp1$，故 $\alpha^2+\gamma^2<2F$。

## 低面与传递

在交点的零共轭动量，所有其它快层均有非零主值。由共同奇偶性及两长根相等，达到同一原始成本的图只有 $T,P$，见[相接分类](contact.md)。这里不需要其它图在整个实位置纤维上椭圆。实位置的亚指数界由[固定半径证明](radius.md)取得，可直接以 $S$ 的交面值解单边 eikonal 方程。由 (3)，[两侧严格余量](tilt.md)及适配 FBI 估计成立。

若两份标量的首阶像在足够近的实交面开片某点独立，就在这个点用[高阶主块](harmonic.md)的单射。否则它们在该片恒共线，按[离开井心的二次检验](remote.md)，在所选对齐点直接有整个核上的单射。核变换前 $h^{2q-1}$ 的尺度按[任意固定阶伸缩](higher.md)处理，增广有限系统保留全部实际同值簇。最后在交点得到的是相对 $S$ 的零动量开增益，按[统一回传](radius.md)与实际集中矛盾。此处允许所有更低单边及真空开放。

由实际普通分量可传至任一正能 superspin，两个大角荷只移动有界量。对固定正行比紧子集，用反证子列及 $D_{1,1}$ 的连续性得到统一版本。证明完成。

两份局部只读复核检查了平坦权、原微分喷射、球缘控制、相位尺度及离井消项，已补充真实角方程和高频反演。尚无外部核验。本节不控制归一化能量高出 $D_{1,1}$ 固定量的一般序列。特别是固定旋转类型向无穷的点能量，以及 $b/n$ 同时退化的情况均仍在原题缺口内。
