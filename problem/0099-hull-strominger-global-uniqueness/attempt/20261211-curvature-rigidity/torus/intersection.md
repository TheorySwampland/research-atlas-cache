# 正驻面交集的二维引理

本引理独立于如何得到驻面。它可代替[三实变量稿](diagonal.md)的最后一步，也适用于交集上保留一个完整的椭圆曲线坐标。

## 命题

令 \(T\) 为连通、紧致、无边界的平坦实环面，维数一或二。记 \(\Delta=\operatorname{div}\nabla\)，使极小点的 Laplacian 非负。设 \(v,w,M,N\) 为其上光滑严格正函数，\(C=\log v,\ A=\log w,\ t=wv/\lambda,\ \lambda>0\)。设 \(E,D\) 为实常数，\(v,w\) 非常数且满足

\[
dv=0\iff dw=0,\qquad
dv=0\ \Longrightarrow\ (\Delta v)(\Delta w)\ne0 .
\tag{I}
\]

则下列系统无解。

\[
MN+ED+wE+vD=0,\qquad N\,dM=-E\,dw,\qquad M\,dN=-D\,dv ,
\tag{II}
\]

\[
\begin{pmatrix}v+2M-E&M\\N&w+2N-D\end{pmatrix}
\binom{\Delta C}{\Delta A}
=
-\binom{t(M-E)+v|\nabla C|^2}{t(N-D)+w|\nabla A|^2}.
\tag{III}
\]

这里不要求临界点孤立或 Hessian 可逆。

## 证明

由 (II) 至少一个常数严格负。同步交换 \((v,C,M,E)\) 与 \((w,A,N,D)\) 后，可设 \(D=-Q<0\)。记

\[
H=w+2N+Q,\qquad L=v-E+2M-\frac{MN}{H},\qquad K=HL .
\]

在共同驻点，用伴随矩阵乘 (III)，得

\[
\begin{aligned}
K\Delta C&=-t\big[M(w+N)-EH\big],\\
K\Delta A&=-t\big[(v+2M-E)(N+Q)-N(M-E)\big].
\end{aligned}
\tag{IV}
\]

取 \(v\) 的全局最小点 \(p\)。若 \(E\le0\)，则 \(L>0\) 且 (IV) 第一式迫使 \(\Delta C<0\)，矛盾。故 \(E>0\)。在 \(p\)，(III) 第二行给出 \(\Delta A<0\)，而 \(\Delta C>0\) 由 (I) 保证。

对 \(N\,dM=-E\,dw\) 取外微分得 \(dN\wedge dM=0\)，故 \(dw\wedge dv=0\)。于是存在全局光滑无零点的实函数 \(r\)，使 \(dw=r\,dv\)。这里特别说明在共同驻点的延拓。由 (I)，在该点选平坦实坐标方向 \(e\) 使 \(\partial_e^2 v\ne0\)。在足够小的邻域内，\(s=\partial_e v\) 是一个局部坐标。在 \(s=0\) 上，若 \(dv\ne0\)，则共线性使 \(\partial_e w=0\)；若 \(dv=0\)，则由 (I) 也有 \(\partial_e w=0\)。因此 \(\partial_e w=s r\)，其中 \(r\) 光滑，这是沿 \(s\) 的一元积分公式。在 \(s\ne0\) 上有 \(dw=r\,dv\)，由连续性这在整个邻域成立。不同邻域取值在稠密的正则点集上一致。在共同驻点有 \(\Delta w=r\Delta v\)，故 \(r\ne0\)，在其余点同理由 (I) 知 \(r\ne0\)。在 \(p\) 有 \(r(p)<0\)，连通性给出 \(r<0\) 到处成立。

现证 \(L>0\) 到处成立。否则取 \(L\) 的全局最小点 \(q\)，有 \(L(q)\le0\)，故 \(M(q)<E\)，因为 \(0<N/H<1/2\)。由 (II) 直接求导得

\[
dL=
\left(1-\frac{Q(w+Q)}{H^2}\right)dv+
\left[-\left(2-\frac NH\right)\frac EN+\frac{MN}{H^2}\right]dw.
\]

在 \(M<E\) 的开集上，第一个系数正，第二个系数负。后者由 \(MN/H^2<(E/N)/4\) 得出。故在 \(q\) 邻域有 \(dL=b\,dv\)，其中 \(b>0\) 光滑。于是 \(dv(q)=0\)，且 \(\Delta L(q)=b(q)\Delta v(q)\ge0\)，从而 \(\Delta C(q)\ge0\)。然而 (IV) 第一式的右端严格正，左端非正，矛盾。

最后取 \(v\) 的全局最大点。该点有 \(\Delta C<0,\ \Delta A>0\)，因为 \(r<0\) 且 (I) 成立。由 \(K>0\) 和 (IV) 第一式知 \(M(w+N)>EH\)，故 \(M>E\)。但

\[
(v+2M-E)(N+Q)-N(M-E)
=(v+M)(N+Q)+Q(M-E)>0 ,
\]

代入 (IV) 第二式得 \(\Delta A<0\)，矛盾。

## 与原方程的对应

选交集坐标为 \(y\)，固定 \(x=x_0,z=z_0\)。以 \(u=q_2(x_0,z_0)\) 表示常数，\(v=q_3(x_0,y)\)，\(w=q_1(y,z_0)\)。把 \(E,D,M,N\) 定义为 \(\lambda/u\) 分别乘 \(\Delta_x B,\Delta_z B,\Delta_x U,\Delta_z U\)。一维方向用实二阶导数，二维方向用两个实坐标的 Laplacian。两种情形都满足 \(\partial_j\bar\partial_j=\Delta_j/4\)，故 \(\lambda=\alpha'/2\)。在 \(x,z\) 两个坐标均为共同驻面时，三个纯分量给出 (II) 的第一式和 (III)，另两个微分关系来自 \(xy\) 与 \(yz\) 混合分量在相应驻面求法向导数后取迹。应用时仍须证明 (I) 及两驻面为正。
