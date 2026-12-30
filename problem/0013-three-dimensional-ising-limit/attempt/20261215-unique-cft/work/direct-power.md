# 从已构造的切线直接得到严格滑动幂

**命题。** 使用 [Ising I](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/ising-i-lean/output/README.md) 的全尺度结论，对临界自由态记 $G(x)=E\sigma_0\sigma_x$，$q(r)=G(\lfloor r\rfloor e_1)$。存在 $C<\infty$ 与 $1<p_-<p_+<3/2$，使 $1\le r\le R$ 时

$$
 C^{-1}(r/R)^{p_+}\le q(R)/q(r)\le C(r/R)^{p_-}.                 \tag{1}
$$

这是[早先滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)在可用 Ising I 后的短证法。这里不先选伸缩不变场，不用原格 Fourier 密度的极限或单条切线的 Wightman 谱分解。所有切线均指同一固定的非零非负光滑紧支窗 $p$ 方差为一的弱极限。下文为纸面推导。

## 两个分离窗

记 $M_R(f)=R^{-3}\sum_z f(z/R)\sigma_z$，$Z_R^2=E M_R(p)^2$。用 [MMS 比较](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/nonzero-qft/output/NonGaussianQFT/Mirror/MMS.lean)、[轴向磁化率与泡界](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/ising-i-lean/output/IsingI/SquareBubble.lean) 和 $\chi_R=\sum_{|x|_\infty\le R}G(x)$ 的非减性，有

$$
 q(3s)\le G(x)\le q(s),\quad s=|x|_\infty\ge1,
 \qquad \chi_R\asymp R^3q(R),\qquad B_R:=\sum_{|x|_\infty\le R}G(x)^2\asymp R^3q(R)^2 .
$$

由 $\chi_{2R}\ge\chi_R$，$q(2R)\ge c q(R)$。于是任意固定倍率有双向比较。将 $p$ 限制到其一个严格正的小盒得下界，按位移求和用 $\chi_{CR}$ 得上界，故 $Z_R^2\asymp q(R)$。再取同类窗 $g$ 且与 $p$ 闭支撑分离，令

$$
 H_R=E M_R(p)M_R(g)\asymp q(R).
$$

从 $B_{2R}-B_R\gtrsim R^3q(6R)^2\gtrsim B_R$ 迭代得 $B_R/B_r\gtrsim(R/r)^\delta$，$\delta>0$，即 (1) 的左边。下文用 $H_R$ 证明右边，可避开二点核在重合处的延拓与逐点格点极限。

## 切线的二点与四点

任意发散的 $R$ 列可由 [Ising I 紧性与分离点正则性](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/ising-i-lean/output/IsingI/Auxiliary.lean) 取子列，使 $M_R/Z_R$ 依律和全部矩收敛，极限场 $\Phi$ 满足 [Ising I 的重建与四点性质](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/ising-i-lean/output/IsingI/Every.lean)。由欧氏不变性和光滑分离核的唯一性，互异点的二点核为 $K(|x-y|)$。$K$ 非负，因为格点二点非负，可用互异点附近的两个非负窗检验。$\int p(x)g(y)K(|x-y|)\,dx\,dy>0$ 由 $H_R\asymp Z_R^2$ 得到。

写 $U(x_1,x_2,x_3,x_4)$ 为负的连通四点核。对每一配对有

$$
 0\le U(x_1,x_2,x_3,x_4)
       \le 2K(|x_i-x_j|)K(|x_k-x_l|).                              \tag{2}
$$

确实 [SM2](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/ising-i-lean/output/IsingI/Shape.lean) 对指定配对作非负四窗求和即给乘积上盖。先传至极限，再用互异点处的光滑性缩小四枚互离窗。且 $U$ 不恒为零，否则该场在任意四个紧支互离非负窗上的连通四点均为零，违反 Ising I 的严格负号。

## 横向宽窗的反射正性

对任意 $t_i>0$，矩阵 $[K(t_i+t_j)]_{ij}$ 半正定。用单点域正时间测试在横向原点和时间 $t_i$ 作近似恒等即得。于是 $K$ 凸。若 $K$ 在某处有正斜率，则对大 $t$ 至少线性增长，与固定两个非负窗的空间平移二点聚类矛盾。故 $K$ 递减，聚类再给 $K(+\infty)=0$。

在二维横向取实径向紧支光滑函数 $h$，$\int h^2=1$，写 $w(|z|)=\int h(u)h(u+z)du$。取横向窗 $L^{-1}h(z/L)$，时间仍取点极限。每个 $L>0$ 有正 Hankel 核 $[A_L(t_i+t_j)]$，

$$
 A_L(t)=2\pi\int_0^\infty s w(s/L) K\big(\sqrt{t^2+s^2}\big)ds .
$$

所有测试的反射间距严格正。由分部积分和 $w(0)=1$，

$$
 -A_L'(t)/(2\pi t)
 = K(t)+\int_0^\infty w'(v)K\big(\sqrt{t^2+L^2v^2}\big)dv
 \ \longrightarrow\ K(t).                                       \tag{3}
$$

右侧尾项在紧正区间上一致趋零，由 $K(+\infty)=0$ 与 $|w'(v)|K(\inf t)$ 控制。固定 $b>0$，用每个时间点及其向后平移 $b$ 的差作反射正性，得到

$$
  [A_L(t_i+t_j+2b)-2A_L(t_i+t_j+b)+A_L(t_i+t_j)]_{ij}\succeq0 .
$$

先用 (3) 在两个相邻的区间积分并送 $L\to\infty$，再除以 $2\pi b^2$ 送 $b\downarrow0$。于是

$$
 F(t)=-(tK(t))',\qquad [F(t_i+t_j)]_{ij}\succeq0 .                  \tag{4}
$$

若 $F(s)=0$，则 $F((s+t)/2)^2\le F(s)F(t)=0$ 对每个 $t>0$ 成立。由 $F$ 连续得 $F(s/2)=0$，迭代给 $F\equiv0$。故或处处严格正，或 $K(t)=A/t$，其中 $A>0$。

## 在互异点排除 Coulomb 核

设 $K(t)=A/t$。任取严格正时间紧支实测试 $f$。由于跨面二点核调和，$\Phi(\Delta f)$ 的反射范数为零。反射正性的 Cauchy 不等式表明其与同一侧任何三枚时间支撑严格有序的紧支测试之积的反射配对为零。三项 Wick 配对中每项也含一个相同的跨面二点零因子。

因此 $\Delta_{x_1}U=0$ 在 $x_1$ 与另三点可由严格分离面隔开、后三点沿法向投影互异的构型上成立。方法是先作欧氏运动把这面移到时间零面，在四个小邻域内选择上述张量积测试，分部积分后用局部近似恒等。任意仿射无关的四元组满足这个条件，先平行于后三点张成的平面分开第一点，再轻微转动法向。这样的四元组在互异构型中稠密，由光滑性延拓到全部互异点。这里可直接用 Ising I 的旋转不变性和正则性，省掉[原调和稿](../../20261211-tangent-uniqueness/rigidity/coulomb.md)的时间次序延拓。

固定 $x_2,x_3,x_4$ 互异，写 $u(x)=U(x,x_2,x_3,x_4)$。由 (2) 可选择与 $x$ 相隔较远的点进行配对，故 $0\le u\le B$ 在三个穿孔之外成立，并有 $u(x)\le C/|x|$ 当 $|x|$ 充分大。取大球半径 $T$ 和三枚互离孔半径 $\rho$，在穿孔区域边界有

$$
 u(x) \le C/T+B\rho\sum_{j=2}^4 |x-x_j|^{-1}.
$$

两边调和，故同式在内部成立。固定 $x$ 送 $T\to\infty$ 与 $\rho\to0$ 得 $u(x)=0$，与分离窗严格负号矛盾。

## 返回原格

现在每条切线都满足 $2K(2t)<K(t)$。令 $f_2(x)=2^{-3}f(x/2)$，有精确恒等式 $M_{2R}(f)=M_R(f_2)$。故沿上面任一收敛子列，

$$
 \frac{2H_{2R}}{H_R}
 \longrightarrow
 \frac{\int p(x)g(y)\,2K(2|x-y|)\,dx\,dy}
      {\int p(x)g(y)\,K(|x-y|)\,dx\,dy}<1.
$$

若上极限至少是一，则取逼近上极限的列再抽切线，矛盾。因此存在 $\theta\in(0,1)$ 使一切充分大实 $R$ 有 $2H_{2R}\le\theta H_R$。由二进迭代、$H_R\asymp q(R)$ 和固定倍径双向比较得 (1) 右侧。缩小两端的严格余量保证 $p_-<p_+$。这一步没有把不同切线当作相同，只排除了所有切线的一种退化情形。
