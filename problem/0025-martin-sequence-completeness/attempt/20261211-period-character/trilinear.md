# 三边积分核的刚性

以下证明[双有理换元定理](birational.md)对每侧至多先积三条边仍成立。没有图规模上界，也不要求所选三条边独立或余图连通。使用的是**四维实密度的函数等式**。只给最后的一个实数积分值时，尚不知能否获得这样的证书。

## 定理

沿用该文的 $F_i(t;z),D_i,k_i$。取 $0\le k_i\le\min(3,D_i)$，$D_1-k_1=D_2-k_2$。若两个背景正域之间有一个双向一般正的双有理换元 $f$ 满足

$$
 F_1(1;z)|\Omega_z|=f^*\big(F_2(1;z')|\Omega_{z'}|\big)
 \quad\text{几乎处处},
$$

则 $k_1=k_2$，两图顶点数相同，该等式在所有参数 $t>0$ 成立，原题的全部原始 Martin 项相同。

证明分三个环节。

1. 本文把三重积分写成八个有理函数 $g_\nu$ 的 $\sum g_\nu\log|g_\nu|$，其中至多一项为零。它们满足四个线性约束，并可恢复全参数的被积密度。
2. [图的秩论证](shape.md)证明，对任意三条边，这组函数的射影像只有三种可能。尤其不需要假设三边的全部有效电阻参数可以独立变化。
3. [对数和的唯一性](arrangement.md)证明函数等式足以恢复这八个函数，允许排列三个坐标或把坐标取补。

## 三个变量

暂记所选边参数为 $x,y,z$，背景变量为 $b$，它们的乘积为 $B$。可独立反演任意所选坐标，反演 $x$ 时把多项式换为 $xP(1/x,y,z)$，从而保留对数体积以及 $P^2/(Bxyz)$ 的形式。也可同时反演全部背景坐标。若两图这一步的背景操作为 $I_1,I_2$，则把对应的 $f$ 改为 $I_2\circ f\circ I_1$。固定为一的边保持为一。

由[图的秩论证](shape.md)，允许作上述取向选择后，三重积分所用的树多项式可写为

$$
 P(x,y,z)=\sum_{\nu\in\{0,1\}^3} c_\nu (x,y,z)^\nu
 =\lambda\det\left(\operatorname{diag}(x,y,z)+K\right),\qquad
 K=\begin{pmatrix}p&u&v\\u&q&w\\v&w&t_0\end{pmatrix}.
$$

$\lambda>0$，$K$ 半正定，阶一和阶二主子式都严格正。八个 $c_\nu$ 除 $c_{000}$ 可为零外全部严格正。这些量为背景的有理函数。以下均在一般正背景上推导，即可避开有限多个非零多项式的零集。三非对角元和 $K$ 的三非对角余子式均不为零。

置

$$
 a_1=uv/w-p,\qquad a_2=uw/v-q,\qquad a_3=vw/u-t_0.
$$

它们均非零，且在 $a=(a_1,a_2,a_3)$，行列式中的矩阵秩一。所以 $P(a)=0$ 且三个一阶导数为零。定义

$$
 C=(\lambda^3 u v w a_1 a_2 a_3)^{-1},\qquad
 g_\nu=BC\,c_\nu a^\nu,\qquad
 G(X)=\sum_\nu g_\nu X^\nu=BC P(a_1X_1,a_2X_2,a_3X_3).
$$

特别地 $g$ 属于四维线性空间

$$
 L=\left\{g:\sum_\nu g_\nu=0,\quad \sum_\nu \nu_i g_\nu=0\ (i=1,2,3)\right\}. \tag{1}
$$

### 物理点

这里的固定背景物理函数是

$$
 \boxed{\displaystyle B\int_{(0,\infty)^3}\frac{dx\,dy\,dz}{P(x,y,z)^2}
   =\sum_\nu g_\nu\log|g_\nu| .} \tag{2}
$$

约定 $0\log 0=0$。先设 $K$ 正定。写 $P=\sum_{i,j=0}^1 f_{ij}(z)x^i y^j$，$f_{ij}(z)=b_{ij}+d_{ij}z$。令 $\sigma_{00}=\sigma_{11}=-1,\ \sigma_{01}=\sigma_{10}=1$。有

$$
 f_{10}f_{01}-f_{00}f_{11}
   =\lambda^2(u(z+t_0)-vw)^2=\lambda^2 u^2(z-a_3)^2.
$$

由[两边初等积分](birational.md)，先积分 $x,y$，再除去外面的 $B$，所得积分为

$$
 \frac1{\lambda^2 u^2}\int_0^\infty
 \frac{L_0(z)}{(z-a_3)^2}\,dz,\qquad
 L_0(z)=\sum_{i,j}\sigma_{ij}\log f_{ij}(z).
$$

在 $z=a_3$，四个 $f_{ij}$ 皆非零，因为
$P(x,y,a_3)=f_{11}(a_3)(x-a_1)(y-a_2)$，其中 $f_{11}(a_3)=\lambda vw/u$。若 $a_3>0$，$L_0$ 在此至少二阶消失，分部积分跨过该点没有边界项。无论正负，$\sum\sigma_{ij}d_{ij}/f_{ij}(a_3)=0$，由上面完全平方的一阶导数给出。

分部积分产生边界项 $-L_0(0)/a_3$ 和 $\int L_0'(z)/(z-a_3)\,dz$。后者分项时按需取 Cauchy 主值，使用

$$
 \int_0^\infty\frac{dz}{(z+\rho)(z-a_3)}
 =\frac{\log\rho-\log|a_3|}{\rho+a_3},
 \qquad \rho=b_{ij}/d_{ij}>0 .
$$

所有 $\log|a_3|$ 项因刚才的一阶导数等式相消。计入 $1/(\lambda^2 u^2)$，$\log c_{ijk}$ 的系数为

$$
 \frac{-\sigma_{ij}\,c_{ijk}\,a_3^k}
 {\lambda^2 u^2 a_3 f_{ij}(a_3)}
 =C c_{ijk}a_1^i a_2^j a_3^k .
$$

最后乘 $B$，由 (1) 可把 $\log c_\nu$ 换成 $\log|g_\nu|$。这证明了 (2)。半正定且秩二时把 $K$ 换成 $K+\epsilon I$。各主子式随 $\epsilon\downarrow0$ 单调下降，左边用单调收敛，右边用 $h\log|h|$ 在零的连续性，得到同一公式。

### 恢复全部参数

记 $\mathbf1=(1,1,1)$，定义

$$
 \Delta(g)=\prod_{1\le i<j\le3}\partial_i\partial_j G(\mathbf1).
$$

将上面的 $P$ 代入即有
$\Delta(g)=B^3 C^2 a_1 a_2 a_3\ne0$。例如相应的三个 $\partial_i\partial_j P(a)$ 为 $\lambda uv/w,\lambda uw/v,\lambda vw/u$，乘积为 $\lambda^3uvw$。在三个变量上作正伸缩 $x_i=|a_i|X_i$，便得

$$
 \boxed{\displaystyle
 \frac{P(x)^2}{B x_1x_2x_3}
 =\frac{\big(\sum_\nu|g_\nu| X^\nu\big)^2}
 {|\Delta(g)|\,X_1X_2X_3}.} \tag{3}
$$

三个坐标的排列以及任一坐标的 $0,1$ 取补保持 $\Delta(g)$。后者使 $G$ 换成 $X_iG(\ldots,X_i^{-1},\ldots)$，因 $G$ 及一阶导数在 $\mathbf1$ 为零，恰有两个混合二阶导数换号。这些操作在 (3) 中就是积分变量的排列与反演。因此一旦恢复 $g$ 到这些操作为止，就同时恢复了全部正参数上的函数。

## 收束

在两侧都选择了三个变量时，先用[对数体积引理](birational.md)去掉 Jacobian。由 (2)，在一般正背景上比较两个实解析函数，几乎处处相等即给出开集上的相等。依据[射影像分类](shape.md)及[对数和的唯一性](arrangement.md)，这强制两个 $g$ 源于相同的坐标排列与取补轨道。用 (3) 即得全参数等式。

因为两个 $D_i$ 都是奇数，若只有一侧选择三条边，另一侧只能选择一条。单边的物理函数是有理函数，三边的 (2) 由[对数和的唯一性](arrangement.md)有非零绕圈增量，故不可能相等。其余情况已有[零至两条边的证明](birational.md)。最后重新积分背景得到同规模的两图在所有正参数上积分相同，按[负整数插值](crossing.md)得到全部原始项相同。
