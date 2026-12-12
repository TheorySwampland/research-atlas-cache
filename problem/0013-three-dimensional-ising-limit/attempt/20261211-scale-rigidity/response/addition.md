# 相隔多盒的热响应精确到常数项

固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。以下是以 t13s 手稿为输入的条件推导。关键是让**奇通道次项乘上另一条奇腿后，比热主项严格小一幂**。这使一个随距离发散的信号可以减到绝对误差趋零。所有尺度和位置都在原格上。

## 输入和单位

记 $G(x)=E\sigma_0\sigma_x$，$g_s^2=G(se_1)$，$p_s=P(1,s)$，$P$ 取[热双臂定义][product]，用整数尺度，常数倍取整不影响界。把[磁首项][signed]记为 $\ell$，把[热首项][rank]记为 $L$，使 $\ell(\sigma_x)=1$、$L(\sigma_x\sigma_{x+e_i})=1$。两者是平移不变的局部线性泛函，前者奇，后者偶且消常数。若 $F$ 支在半宽 $s$ 的立方，简记
$$
 m(F)=E F,\qquad a(F)=g_s\ell(F),\qquad b(F)=p_s L(F).
$$
每项绝对值均至多 $C E|F|$。读数 $a,b$ 以 $s$ 为单位，即使支撑扩大亦保留这一单位。将 $F$ 条件到包住支撑的一层外格面，三个读数均不变。对后两项，这是与一切更远处测试的配对不变，再用首项定义。

令 $R=ks$，取 $k\gg1$。写 $d=g_R/g_s$、$P=p_R/p_s$，后者可比于 $P(s,R)$。用[滑动幂][upper]、[二阶外幂][wedge]及准乘，存在 $\alpha>1/2$、$\zeta>0$ 使
$$
 d\le C k^{-\alpha},\qquad c d^2 k^{-1+\zeta}\le P\le C d^2 k^{-\zeta}.
 \tag{1}
$$
后文 $\zeta$ 可统一缩小。特别是 $d^4/P\le C k^{-\zeta}$。另外使用[正边界单臂][arm]、[两磁点的热系数][charge]和[热混合][rank]。这些输入按 Owner 的惰性复核原则沿用，核对了所需的量词与单位，未独立重审全部前置推导。

## 多盒公式

在 $x_i+Q_s$ 各取一枚实读数 $F_i$，$Q_s=[-s,s]^3\cap\mathbb Z^3$，$1\le i\le n$。假设
$$
             R\le |x_i-x_j|_\infty\le H R\qquad (i\ne j).
$$
记 $F=\prod_i F_i$，$m_I=\prod_{i\notin I}E F_i$，$N=\prod_i E|F_i|$，$a_i=a(F_i), b_i=b(F_i)$。定义两个无量纲的核
$$
 C_s(x)=G(x)/g_s^2,\qquad A_s(x)=\frac{p_s}{g_s^2} L(\sigma_0\sigma_x).
$$
在所用距离上 $C_s(x)\asymp_H d^2$，$A_s(x)\asymp_H d^2/P$，后一项随 $k$ 至少按正幂增长。存在 $\eta>0$，使下列误差对 $s$、读数及其稀有程度一致，常数可依 $n,H$。
$$
\begin{aligned}
 m(F)&=m_\varnothing+\sum_{i<j} C_s(x_i-x_j)a_i a_j m_{\{i,j\}}
                   +O(P k^{-\eta})N,\\
 a(F)&=\sum_i a_i m_{\{i\}} +O(d^2)N,\\
 b(F)&=\sum_i b_i m_{\{i\}}+
             \sum_{i<j} A_s(x_i-x_j)a_i a_j m_{\{i,j\}}
                   +O(k^{-\eta})N.                              \tag{2}
\end{aligned}
$$
对非负、均值一的 $F_i$，将左边三个读数作用于 $F/m(F)$ 时，后两行右边仍成立。对任意有号权，没有除以可能为零的均值。

### 奇通道的误差

在每盒外取半宽 $u=\lfloor R/5\rfloor$ 的格面 $\Sigma_i$，用 $\pi_i$ 表条件期望到该面。记 $U_i=\pi_i\sigma_{x_i}/g_s$，由正臂 $\|U_i\|_\infty\le C d$。若 $W$ 为第一盒内的奇函数，则
$$
        \|\pi_1 W-a(W)U_1\|_\infty
                 \le C\, (P/d) k^{-\zeta} E|W| .                  \tag{3}
$$
为证，在[奇行列式界 (2)][wedge]中取两内腿 $W$ 和 $\widehat U=E[\sigma_{x_1}\mid x_1+\partial Q_s]/g_s$。后者一致有界，直接用裸自旋除 $g_s$ 会损失此性质。一条外腿是 $\Sigma_1$ 上任意 $L^1$ 单位读数 $V$。另一条外腿取 $\Sigma_1$ 上的有界函数 $J$，表示该面上 $Z\mapsto g_R\ell(Z)$。其上确界一致有界，由[首项相对界][signed]。因条件化保持 $\ell$，有
$$
      E[\widehat U J]=d,\qquad E[W J]=d\,a(W).
$$
故行列式绝对值就是 $d\,|E[(\pi_1 W-a(W)U_1)V]|$。使用 (1) 时可把界中的 $u/s$ 换成 $k$，对 $V$ 取上确界得 (3)。这一步也适用于任意有号边界图样。

### 展开各面上的条件均值

由最近邻性，可同时把各 $F_i$ 换成 $\pi_i F_i$，保留 $m,a,b$。这也适用于任一子积。按奇偶与中心化分解，
$$
       \pi_i F_i=E F_i+V_i+W_i,\qquad
       V_i\text{ 偶且中心化},\quad W_i\text{ 奇}.
$$
不妨 $E|F_i|=1$，零项平凡。由[偶混合][rank]、(3) 及 (1)，
$$
 \|V_i\|_\infty\le CP,\quad
 \|W_i\|_\infty\le C d,\quad
 \|W_i-a_i U_i\|_\infty\le C(P/d)k^{-\zeta}.
$$
在全体面的并上，$m,a,b$ 的 $L^1$ 泛函范数分别至多 $1,C_H/d,C_H/P$，由包住它们的一枚半宽 $O_H(R)$ 的盒。单个 $V_i,W_i$ 的贡献精确。两枚奇量 $W_iW_j$ 可换成 $a_i a_j U_i U_j$，上确界误差 $O(P k^{-\zeta})$。把条件投影退回，后者的均值和热读数分别是 (2) 中的两种配对项。其余偶乘积一共只花
$$
           C_n(P^2+Pd^2+d^4)=O_n(P k^{-\zeta}).
$$
其余奇乘积花 $C_n(Pd+d^3)=O_n(d^3)$。应用各自的泛函上盖得 (2)。若各权均值一且非负，$m(F)=1+O_{n,H}(d^2)$，除法给热量带来的误差至多 $C_{n,H}d^4/P$。这就证明了最后的断言。

## 传给实际切线

设格距 $1/s$ 下固定探针方差一的场沿子列收敛到 $X$，原格胞密度的自旋乘子为 $u_s\asymp 1/g_s$。采用[远端磁响应][mag]和[远端热响应][charge]的规范，分别写 $\mathcal L_X$、$\Lambda_X$，再写
$$
   Q_X(h)=\frac{\mathcal L_X(e^{X(h)})}{E e^{X(h)}},\qquad
   B_X(h)=\frac{\Lambda_X(e^{X(h)})}{E e^{X(h)}},\qquad
   A_X(y)=\Lambda_X(X(0)X(y)).
$$
核用[分离点代表][slope]。对固定实光滑紧支 $h_i$，$\tau_y h(x)=h(x-y)$，取 $k\le|y_i-y_j|\le H k$，当 $k$ 足够大，
$$
\begin{aligned}
 Q_X\left(\sum_i\tau_{y_i}h_i\right)
   &=\sum_i Q_X(h_i)+O(k^{-2\alpha}),\\
 B_X\left(\sum_i\tau_{y_i}h_i\right)
   &=\sum_i B_X(h_i)
       +\sum_{i<j} A_X(y_i-y_j)Q_X(h_i)Q_X(h_j)+O(k^{-\eta}).
                                                               \tag{4}
\end{aligned}
$$
先固定 $k$，在原格取非负均值一指数权，中心按 $s y_i$ 取整。支撑半径用 $Cs$ 只改变常数。令 $\lambda_s=L(X_s(\phi)^2)\asymp1/p_s$，$\phi$ 为热定标窗，则磁单位由 $g_s\ell$ 换成 $\ell/u_s$，热单位由 $p_s L$ 换成 $L/\lambda_s$。配对核相应换为 $u_s^2 L(\sigma_i\sigma_j)/\lambda_s$，其极限正是 $A_X$。按两端泛函传递及一致指数矩得 (4)。误差对同一参考规范的全部实际切线一致。

尤其对两枚磁荷均为零的源，热读数在大间距极限中相加。对一般源，配对项发散时，公式仍识别每个单源的有限贡献。不声称 $A_X$ 在两条尺度列上相同。

[product]: ../../20261211-tangent-uniqueness/thermal/product.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[rank]: ../../20261211-tangent-uniqueness/thermal/rank.md
[upper]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[wedge]: ../../20261211-tangent-uniqueness/thermal/wedge.md
[arm]: ../../20261211-tangent-uniqueness/higher/bootstrap.md
[mag]: ../../20261211-tangent-uniqueness/transport/charge.md
[charge]: ../../20261211-tangent-uniqueness/thermal/charge.md
[slope]: ../../20261211-tangent-uniqueness/defect/thermal-slope.md
