# 由临界球的一阶变分向所有小帽转递

## 目标

对有限球比较，只要 $E(1)+E'_+(1)\le E(+\infty)$。这里 $w=\ell/r$，$E(w)$ 取圆切的能量原函数减熵，$w=1$ 对应物理半球，$w\to\infty$ 对应小帽。下一推导给出不经过多次排序的一条路线。只用临界球等距轨道的一阶变分作参照。体内的转递不需要核是函数，不需要单调性，也不需要一阶变分有固定符号。

## 精确变换

按[光锥几何](convex.md)用双曲平面

$$
 \mathbb H^2=\{y=(y_0,\mathbf y):y_0^2-|\mathbf y|^2=1,\ y_0>0\},
 \qquad \mathbf y=\sinh\rho\, e_\varphi,\quad y_0=\cosh\rho .
$$

取 $L=1$。光锥上 $W=Z=h(y)$ 是一个仿射坐标，原来的 $f=h/y_0$。圆切 $h_v=v y_0$，$v\ge1$。形变泛函记为 $\mathcal E(h)$，其一阶变分记为 $K_h(\psi)$。对任意 $g\in SO^+(1,2)$，等距不变性给

$$
\mathcal E(h\circ g)=\mathcal E(h),\qquad
 K_{h\circ g}(\psi)=K_h(\psi\circ g^{-1}).
\tag{1}
$$

先取支集在体内的测试函数，即 $y$ 在紧集。假设有[光滑排序的混合增量](sorting.md#体内输入)，或只要求它的一阶形式

$$
 K_H(\psi)\ge K_h(\psi)
 \quad (H\ge h,\ \psi\ge0,\ \psi\text{ 紧支}).
\tag{2}
$$

这对一个比较方向的符号来自同锥 SSA 与体内 QNEC；不是单方向凸性的同义复述。所需的 $h$ 只取 $h_1$ 的等距像，$H=h_v$。下文取各 $K_h$ 是分布。

**命题。** 对任意光滑紧支 $\chi(\mathbf y)\ge0$，令 $T_v(y)=(\sqrt{1+v^2|\mathbf y|^2},v\mathbf y)$。则

$$
 K_{h_v}(y_0\,\chi\circ T_v)\ \geq\ v^{-2}K_{h_1}(y_0\,\chi).
\tag{3}
$$

写 $\chi(y)$ 时按空间坐标取值。若有物理墙 $W=c$，在 $\operatorname{supp}\chi$ 满足 $|\mathbf y|<\sqrt{c^2-v^2}$ 且其所有比较都在共同厚度内时仍成立。

证明的关键是因地选取快度。若 $v>1$，令 $g_y$ 为沿 $e_\varphi$ 向外、快度

$$
 b(\rho)=\operatorname{arsinh}(v\sinh\rho)-\rho
$$

的 boost。它满足 $0\le b(\rho)<\log v$ 及 $g_y y=T_v(y)$。在原点取恒等，矩阵作为 $y$ 的函数光滑。这是因为 $\sinh b=\sinh\rho(v\cosh\rho-\cosh(\rho+b))$，$\cosh b-1$ 在原点有二阶零点。对每个固定 $y$ 和所有 $z$，$h_1(g_y z)\le e^{b(\rho)} z_0\le v z_0$。因此 (2) 可逐个应用在这些等距像上。

为说明分布情形，先用不变测度 $d\nu=d^2\mathbf y/y_0$ 写一阶变分密度为 $k_h$。由 (1)，比较变成 $k_{h_v}(y)\ge k_{h_1}(g y)$，其中 $g$ 是固定 boost。乘非负光滑权 $\kappa_\epsilon(g g_y^{-1})$，$\kappa_\epsilon$ 是群上单位元处光滑近似恒等，按 Haar 测度积分。测试支集紧，故对足够小 $\epsilon$ 仍然只用快度小于 $\log v$ 的变换。右边可写为

$$
 \int\kappa_\epsilon(b)\, k_{h_1}(b T_v(y))\,db.
$$

等式对分布成立，因为 $(g,y)\mapsto g y$ 为下沉映射，先将 $k_{h_1}$ 光滑正则化再换元也得到同一式。对 $\epsilon\downarrow0$，右边趋于沿微分同胚 $T_v$ 的拉回。因 $y_0\,d\nu=d^2\mathbf y$，在后者的平面测度下 $T_v$ 的 Jacobian 正是 $v^2$。这就得到 (3)。$v=1$ 是恒等。若一律取快度 $\log v$，会多出没有固定符号的体项。精确的径向变换消去了它。

## 墙与临界斜率

取径向光滑截断 $\chi_c=1$ 于 $|\mathbf y|\le c/3$、在 $|\mathbf y|\ge c/2$ 为零，对固定有界 $v$ 适用 (3)。记

$$
 B_c(v)=E'_c(v)-K_{h_v}(y_0\,\chi_c\circ T_v).
$$

其中 $E'_c(v)$ 是同一墙上圆切的总变化，包括移动的墙交圈。于是有严格推论

$$
 E'_c(v)-v^{-2}E'_c(1)\ \geq\ B_c(v)-v^{-2}B_c(1).
\tag{4}
$$

右边只在 $W\asymp c$ 区域。若在 $1\le v\le w$ 上其积分下极限非负，则

$$
 \liminf_c\big[E_c(w)-E_c(1)-(1-1/w)E'_c(1)\big]\geq0.
\tag{5}
$$

与任何 $a_c/v$ 周长无关。若小帽有上界
$\liminf_{w\to\infty}\limsup_c [E_c(w)-E_c(1)/w]\le K_{\mathrm{UV}}$，则
$\limsup_c[E_c(1)+E'_c(1)]\le K_{\mathrm{UV}}$。此处需先固定 $w$，用
$E_c(w)-E_c(1)/w\ge(1-1/w)(E_c(1)+E'_c(1))+o(1)$，再取 $w\to\infty$。
因为 $w=\cosh t$，$E_c(1)+E'_c(1)$ 正是[半球响应](response.md)的 $\Pi$。路线的优势是可以先求固定墙的导数，不要求大的区域熵差或其导数逐点收敛。

## 仅余墙项的局域几何

在 $q\asymp1/c$、$|\varphi-\alpha|=O(1/c)$ 的片内，取快度 $\log v$ 和方向 $\alpha$ 的临界球。它在整张锥上都在 $h_v$ 下方，且

$$
 v-\frac{h_1(g_\alpha y)}{y_0}
 =\sinh(\log v)\left[1-\sqrt{1-q^2}\cos(\varphi-\alpha)\right]
 =O_v(c^{-2}).
\tag{6}
$$

任意固定阶重标导数仍有此界。与 (3) 对应的变换 $T_v$ 在这片和 $g_\alpha$ 也只差 $O_v(c^{-2})$ 的局部几何效应，但对横向坐标本身须保留 Jacobian。若用较大的外帽把 (6) 的小缝填平，使外帽恰好与原帽在片内重合，SSA 就把该片的一阶变化下界归约到外帽的一阶变化。所需的是外帽相对临界切在同一片上的一阶响应偏差为 $o(1/c)$，这样 $O(c)$ 片求和后消失。单有 $O(c^{-2})$ 的几何距离不能自动给出这个导数估计。[静态视界](shield.md)给出了对应的双叉面坐标。

这里指出 (4) 的准确缺口。由体内测试得到的 (3) 不能直接把 $\chi$ 换成一。即使所有体内响应光滑，边界仍可能有独立分布。用本推导时应核对 (4) 的墙项、原函数中的视界项和 UV 校准，而不是额外假设整个 $\mathcal E$ 的高频形状连续性。
