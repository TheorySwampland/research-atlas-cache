# 保留正域的三端点归一化

[刚性模型](rigidity.md)只用到函数域。本节给出另一种精确分离，在原始图的每个正点均可使用，且不要求三点连通。它把三维积分区域固定，余下模型的正性仍以电导表示。

## 归一化网络

设 $uv$ 为补全图的一条边，$G$ 删去 $u$，$K$ 再删去 $v$。在 $K$ 中记 $v$ 的其余邻点为 $1,2,3$，$u$ 的其余邻点为 $D,E,F$，允许两组三元组相交。$K$ 有 $h$ 点、$2h-3$ 边。取正电导 $y_e$，$K$ 的 Laplace 矩阵记为 $L$，内点集 $J=V(K)\setminus\{1,2,3\}$。令
\[
 k=\det L_{JJ},\qquad
 q_{ij}=\begin{cases}
 \delta_{ij}&i\in\{1,2,3\},\\
 -(L_{JJ}^{-1}L_{J,\{1,2,3\}})_{ij}&i\in J.
 \end{cases}
\]
$q_i$ 为调和重心坐标，和为一，各分量非负。消去 $J$ 的响应矩阵是端点三角形的 Laplace 矩阵，以 $t_i$ 记对着第 $i$ 点的边电导。由[三价点分割](star.md)的森林公式，$t_i>0$。在树边约定下有
\[
 p_i=k t_i,\qquad T=k(t_1t_2+t_2t_3+t_3t_1),
\]
其中 $T$ 是 $K$ 的树多项式。令
\[
 \mathcal N=\{y:k\ne0,\ t_1=t_2=t_3=1\},\qquad
 \beta=\frac{\bigwedge_e dy_e}{k^2\,dt_1\wedge dt_2\wedge dt_3}\Big|_{\mathcal N}
 \tag{1}
\]
在下述光滑开集上按 Gelfand–Leray 形式理解。恒取含正链的模型。实正定向按 (1) 所给密度为正。$\dim\mathcal N=2h-6$。

对任意正 $\lambda=(\lambda_1,\lambda_2,\lambda_3)$ 及任意正网络，置
\[
 d_i=q_i\lambda,\qquad y'_{ij}=d_i d_j y_{ij}.
\]
令 $D_0=\operatorname{diag}(d_i)$。新的 Laplace 矩阵是 $D_0 L D_0$ 加上一个只支撑在三端点对角的修正。这由 $Ld$ 在内点为零得到。Schur 补的非对角因此按两端缩放，有
\[
 q'_{ij}=q_{ij}\lambda_j/d_i,\qquad
 t'_i=\lambda_j\lambda_l t_i\quad(\{i,j,l\}=\{1,2,3\}),\qquad
 k'=k\prod_{i\in J}d_i^2 .
 \tag{2}
\]
这是三维乘法群的有理作用，逆用 $\lambda_i^{-1}$。$t$ 坐标上的指数矩阵非奇异，故 $dt_i$ 在正域独立，(1) 在那里光滑。对全局电导缩放取商后，作用给出正域上的双有理微分同胚
\[
 \mathcal N_{>0}\times\mathbb P^2_{>0}
     \xrightarrow{\ \sim\ }\{[y']>0\}.
 \tag{3}
\]
其逆先取 $[\lambda_i]=[1/t'_i]$，再逆作用并以公共尺度将响应归一。不存在平方根选择。

## 体积

对固定 $\lambda$，(2) 保持边变量的对数体积到定向号。为此引入内点独立变量 $d_i$，设 $H_i=(Ld)_i$。扩大的单项式变换为 $y'_{ij}=d_i d_j y_{ij},\ d_i'=1/d_i$，绝对对数 Jacobian 为一，并有 $H'_i=-H_i$。沿 $H_i=0$ 取留数得到
\[
 \frac{d\log y}{k\prod_{i\in J}d_i},
\]
而分母由 (2) 原样保持。于是
\[
 \frac{\bigwedge_e dy'_e}{(k')^2}
 =\frac{(\lambda_1\lambda_2\lambda_3)^3}{d_D d_E d_F}
    \frac{\bigwedge_e dy_e}{k^2}.
\]
这里用 $\deg_K(i)=4-\mathbf1_{i\in\{1,2,3\}}-\mathbf1_{i\in\{D,E,F\}}$。右端的定向号由 $\lambda=1$ 固定。三个 $dt'_i$ 对固定 $\lambda$ 的 Jacobian 为 $(\lambda_1\lambda_2\lambda_3)^2$，故 (1) 在新响应纤维上的拉回为
\[
 \frac{\lambda_1\lambda_2\lambda_3}{d_D d_E d_F}\,\beta.
 \tag{4}
\]
在 (3) 上楔上射影响应体积时，等式 (4) 中的纤维方向计算即足够。

写 $\Lambda=\sum\lambda_i$，$\Omega_\lambda$ 为标准射影二形式。由 $t'_i=\lambda_j\lambda_l$，有 $\sum t'_j t'_l=\lambda_1\lambda_2\lambda_3\Lambda$（按三对求和），响应比值的对数体积与 $\lambda$ 比值的对数体积相等。将 (4) 代入三价点第 $i$ 项便得到
\[
 \frac{\Omega_{y'}}{T' p'_i}
   =\beta\wedge\frac{\lambda_i\Omega_\lambda}{\Lambda d_D d_E d_F}.
 \tag{5}
\]

## 固定的三维区域

因而有完整实现恒等式
\[
 I_G^{\mathfrak m}
 =\sum_{i=1}^3
 \left[\int_{\mathcal N_{>0}\times \mathcal T_i}
 \beta\wedge
 \frac{\lambda_i\Omega_\lambda}{\Lambda d_D d_E d_F}
 \wedge\frac{dw}{w}\right]^{\mathfrak m},\qquad
 \mathcal T_i=\left\{[\lambda]>0,\quad
 1<w<\frac{(\lambda_i+\lambda_j)(\lambda_i+\lambda_l)}{\lambda_i\Lambda}\right\}.
 \tag{6}
\]
上端是 $1+(t'_i)^2/\sum t'_j t'_l$，完全不依赖网络内部参数。唯一混合二者的因子是 $d_D d_E d_F$。在 $\Lambda=1$ 上，三个上端的实对数加权和为
\[
 \sum_i\big((1-\lambda_i)\log(1-\lambda_i)-\lambda_i\log\lambda_i\big).
\]
这里 (6) 保留三条真正的对数区间，不用先在一般纤维算出实函数再对外层积分。

标架的比较可用 (3) 的代换图闭包。两侧正内部都有连续有理逆，$t_i,k,d_i$ 在所需位置严格正。对所有分区、边界、零点、极点和半代数符号条件同时解消。收敛性由每一条正区的换元继承，故[正交区论证](star.md)让实际极点避开闭正链。两侧相对边界的逆像交包含正链的新增边界，拉回形式与同向基本类相容。必要时仅保留包含正点的光滑开集，并在紧化时按同样方法解消。于是 (6) 确实给出原题规范周期。

## 与刚性的关系

当 $G$ 三点连通时，$q$ 在一般点给 $\mathcal N$ 的双有理坐标。这里 $q_i$ 可用后两个分量作仿射位置。内部的平衡和三个端点的响应构成[刚性矩阵](rigidity.md)的线性方程。前述一般载荷的双有理结论先给 $q,t$ 的函数域坐标，随后用 (2) 的正则开集作用把一般载荷移到全一的响应纤维。更直接地，$q$ 上的刚性矩阵满秩在三端点的射影变换下不变。因此正域中存在满秩的开片，归一化仍满秩。此时
\[
 \beta=\pm\frac{\prod_{i\in J}d^2 q_i}{R_K(q)} .
\]
事实上可去掉根点的两个平衡行，再去掉一个系数为一的力矩行。所得行列式是 $R_K$。在平衡方程微分中，内部对位置的块为 $L_{JJ}$ 的两份，行列式 $k^2$，端点对三个 $t_i$ 的块为行列式绝对值一的常数矩阵。故与 (1) 一致。在刚性降秩处保留原电导模型即可，(6) 从未要求把整个正域射为一张一般位置图。

若在一般 $q$ 上 $q_D,q_E,q_F$ 独立且任意两行与 $(1,1,1)$ 独立，则 (6) 的三维纤维形式本身是对数形式。因其极点在射影平面的四条一般位置直线和 $w=0,\infty$。这也能从 $\lambda_i$ 在 $d_D,d_E,d_F$ 基下展开看出。独立性由自由位置的一般性保证，允许其中一部分是固定基点。此处不把纤维上的对数性直接升级为总空间的 Hodge 下界，退化处与 $\mathcal N$ 的边界仍须合并看。
