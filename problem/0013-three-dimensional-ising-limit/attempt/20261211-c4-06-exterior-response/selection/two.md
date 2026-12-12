# 两站精确费用与任意表上的配对下盖

ising-06 内部 selection，Lacia，2026-12-12 UTC。沿用[三值和表](ternary.md)的记号，给[小行和线性损失 (1)](information.md)提供同一原格纯伸缩下的锐阶例子。两站只用单站磁荷校准、零场翻号对称及两层独立。

## 两站

在任意两站 $i,j$ 上记
$\delta_{ij}=\theta_X^2G_{X,ij}-\theta_Y^2G_{Y,ij}$，$G$ 为原站二点。允许两个权 $u,v$ 非负且不归一，相应的线性函数取 $l(z)=u z_i+v z_j$。则

$$
       \boxed{\quad \inf_g J_g=u+v-\tfrac12\min(u,v)|\delta_{ij}|.\quad} \tag{1}
$$

取 $f=2g-l$，条件恰为两个坐标的 Lipschitz 常数分别至多 $u,v$。按[三值式 (1)](ternary.md)，损失是 $|\mathcal L(f)|$ 上确界的一半，$\mathcal L=\theta_X^{-1}\ell_X-\theta_Y^{-1}\ell_Y$。只取 $f$ 奇部即可。以 $x=z_i,y=z_j$ 写成

$$
       f(x,y)=a x+b y+c x^2y+d xy^2.
$$

这是三值表上全部奇函数。$\mathcal L$ 对一次项为零，对两种三次项都是 $-2\delta_{ij}$，直接展开 $Z_i^2=2+2X_iY_i$ 即得，这里 $X_i,Y_i$ 为实际读出的符号。另一方面

$$
      8|c+d|=|f(2,2)-f(2,0)-f(0,2)|\le4\min(u,v).
$$

按任一坐标分成两次变化就有相应上盖。取 $f(2,0)=f(0,2)=2\min(u,v)$，$f(2,2)=f(2,-2)=0$，按奇性补全。所需两类 Lipschitz 界成立且上式取等，得 (1)。

## 任意表

令正权 $w_i$ 的和为一。取任意 $\lambda_{ij}=\lambda_{ji}\ge0$，$\lambda_{ii}=0$，并有 $\sum_j\lambda_{ij}\le w_i$。于是

$$
       1-\inf_g J_g\ge
                       \tfrac12\sum_{i<j}\lambda_{ij}|\delta_{ij}|. \tag{2}
$$

对每一对用权 $\lambda_{ij},\lambda_{ij}$ 作上面的最优读数，将剩余权放入线性读数，相加仍互补单调。无需不同对之间独立。

特别地，两站等权、真站、第一层距离为 $r$，第二层沿同轴距离为 $kr$。按 t16v [滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)，固定足够大的整数 $k$ 使 $G(0,kr e_1)\le G(0,r e_1)/2$。则 (1) 中损失介于 $G(0,r e_1)/8$ 与 $G(0,r e_1)/4$。当 $r\to\infty$，最大行和趋零，而一般线性上盖的阶不能再降。这个两站差异使用原站单位，不能推出归一切线律不同，未证明 Comparator C。

三值式、小行和线性稿与滑动幂的 Git blob 前缀依次为 `21de1e0e1d20`、`9cafc02f0ad9`、`c839f45bd7e7`。写作时 atlas 缓存 HEAD 为 `f650afb61851dc591ddb402499e61b8be65bcb99`。
