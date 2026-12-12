# 在同一枚远端标记下取两种导数

沿用主端[单面磁荷 (1)](../plane/charge.md)的 $X,Y,S,D,B,R$，$X,Y$ 是同律独立的面迹，$S=X+Y$，$D=X-Y$。取本端[远端标记 (1)、(5)](remote.md)的联合正测度 $\eta(dz,dX)$，加上第二份独立的 $\pi(dY)$，用 $\eta\pi$ 表示。下面先以读数域和两个确定性位置支撑全留在同一有界片内来解释积分，各片相容。记 $G_{zw}(d)=\nabla^2_{zw}G(d)$，固定 $d$ 对 Hessian 密度的第二位置微分写成 $\partial_w G_{zw}(d)$。$S_w$ 表以 $w$ 为变量的配对，含该变量的窗先对 $S$ 积分，再取标记平均。

## 同一个 Hessian

任意差场柱多项式 $G$ 有
$$
 \boxed{\begin{aligned}
     R(G)&=-2\eta\pi\left[S_w\big(G_{zw}(D)\big)\right],\\
     B(G)&=-2\eta\pi\left[S_w\Big(
                    \big[2+(w-z)\cdot\partial_w\big]G_{zw}(D)\Big)\right].
 \end{aligned}}                                                     \tag{1}
$$
两式都只让第一层携带标记，第二层保持原面律。几何导数以标记点 $z$ 为中心。标记不求导，也没有假设标记的概率律具有尺度不变性。

证明第一式。只看 $G$ 的奇部即可，因为同时翻号下 $G$ 的偶部在全部配对上为零。由 $X,Y$ 交换，
$$
 \mathcal L_-G(D)=2\mathcal L_XE_YG(D),\qquad
 \mathcal L_+[S(\nabla G(D))]=2\mathcal L_XE_Y[S(\nabla G(D))] .
$$
分别用[远端标记 (5)](remote.md)。第二式右边对 $X$ 的变分求导若落到 $S$，正好消去第一式。余项给出 (1) 首行。

对于第二式，记
$$
  d_{s}(w)=X(e^s w)-Y(e^{-s}w),\qquad
  \Psi(s)=\mathcal L_X E_Y G(d_s) .
$$
交换给 $\mathcal L_+G(d_s)=\Psi(s)-\Psi(-s)$，故 $B(G)=2\Psi'(0)$。对 $s=0$ 先按面窗光滑变化直接求导。标记公式给
$$
   \Psi'(0)=
    -\eta\pi\left[(2+z\cdot\partial_z)\nabla_zG(D)
                 +S_w\big((2+w\cdot\partial_w)G_{zw}(D)\big)\right].
                                                                    \tag{2}
$$
这里第一项来自微分作用在求导的窗，第二项来自其它槽的微分。为了把第一项并入第二项，不对标记位置的概率核求导。利用 $\eta$ 的平移不变性和 $Y$ 的独立平移不变性，作如下两次移动。

* 在 (2) 第一项的目标中使用 $\int\eta\pi\,\big(2+z\cdot\partial_z\big)\nabla_z G(D)$。分别对每个坐标 $a$，把带额外因子 $z_a$ 的 $\nabla_zG$ 沿第 $a$ 方向平移，$z$ 与 $X$ 的支撑同移，$Y$ 的支撑反移。具体变换为 $(z,X(w),Y(w))\mapsto(z+t e_a,X(w-t e_a),Y(w+t e_a))$。变换保持联合测度。
* 在 $t=0$ 取导数，第一项为显式位置的 $\partial_{z_a}(z_a\nabla_zG)$，另一项为 $z_a S_w(\partial_{w_a}G_{zw})$。两项和的平均为零。所有窗在统一紧片中光滑变动，积分交换只用标记录边际的二次密度与原律各有限矩。求和即得
  $$
    \eta\pi[(2+z\cdot\partial_z)\nabla_zG]
                     =-\eta\pi[S_w(z\cdot\partial_w G_{zw})] .
  $$
代入 (2) 就是 (1)。

## 两种一阶标记

另外定义
$$
     M(fJ)=\tfrac12\mathcal L_+[S(f)J(D)],\qquad
     N(fJ)=\eta\pi[f(z)J(D)] .
$$
$M$ 也是正位置标记，边际为面面积。确实先把远端换成正磁窗并除二点。在有限图给出两副本逐站乘积 $q_i$。只有 $q_i=1$ 的站对 $S$ 有贡献，公共符号在该域为双键零场铁磁。给定 $q$，这些公共符号独立于 $D$，任意两点的条件配对均非负。因此 $f,J$ 非负时有正性。对连续有界 $J$ 传到切线再取远端。令 $\ell_K$ 表包含 $f,J$ 的紧片上 $\mathcal L_+$ 的有界密度，存在性见[主端 (2)](../plane/charge.md)。这时 $M(fJ)=E[\ell_K S(f)J(D)]/2$，对固定 $f$ 可用原二次范数作连续逼近，故可保正延到有界可测 $J$。再取可数稠密位置窗并条件到 $D$，按正的线性泛函在紧片上用固定包络控制范数，即得到联合正测度。固定有界片上将位置积分后其记录边际对 $D$ 律有二次密度，用 $f$ 的光滑包络上盖即可。位置边际是 $d^2z$，因为 $\mathcal L_+S(f)=2\int f$。

于是有另一种精确写法
$$
 \boxed{\qquad
      \tfrac12 R(G)=(N-M)(\nabla_zG),\qquad
      \tfrac12 B(G)=-M\big((2+z\cdot\partial_z)\nabla_zG\big).
        \qquad}                                                     \tag{3}
$$
这里只对柱多项式的精确梯度成立。特别是第一式中对应的 $N$ 无需替换成任何路径中间表。

## 第一层的删图表示

$\eta\pi$ 还有一类符号。在有界片内取非负 $f,g$ 和递增柱函数 $J(D)$，允许多项式增长，则
$$
               \eta\pi[f(z)S(g)J(D)]\le0 .                         \tag{4}
$$
证明时按[远端标记 (2)](remote.md)，先保留固定正高度 $h,L$。给定整面后条件独立，带权第一层的面边际是
$$
     E\big[(A_h^z-\theta A_h^z)F_L\,\cdot\,\big]/
                                    E[(A_h^z-\theta A_h^z)F_L] .
$$
若 $T_A=(A-\theta A)/2$，由镜像这也就是用 $T_{A_h^z}T_{F_L}$ 重权的面边际。两窗都是正权，故在原格是 t13t [单流删除 (1)](../../20261211-conformal-locality/choice/magnetic/delete.md)的删图边际正混合。剩余第二层是独立完整图。于是可用[主端乘积标记 (4)](../plane/opening.md)，有 (4)。这里递增的含义是在差表中加入非负测度不降低函数值。有限实窗与固定高度可按 Wick 高矩及整面条件强极限传递，$h\downarrow0$ 用[一次导数 (1)](normal.md)，$L\to\infty$ 用局部相对比较。对位置依赖的递增 $J_z$ 可先取简单函数再逼近。对 $w$ 依赖的 $J_{zw}$，若形如 $G_{zw}$，在格上直接每站使用同一论证，过极限仍只涉及有限窗的多项式。

因此 $G$ 的三阶变分逐点非负时，(1) 第一行即得 $R(G)\ge0$，与主端[振幅稿](../plane/weight.md)在多项式域上吻合。这个推导也允许在标记处再加确定性非负权 $f(z)$。第二行的 $2+(w-z)\cdot\partial_w$ 不保递增性，故应另用[主端伸缩稿](../plane/opening.md)核验 $B$ 的正性。

目前所缺的比例条件可写成
$$
  \eta\pi\left[S_w\Big(
              [2-\lambda+(w-z)\cdot\partial_w]G_{zw}(D)\Big)\right]=0
                  \qquad\text{对全部 }G .                         \tag{5}
$$
它只要求在对称 Hessian 上成立。若将 $G_{zw}$ 擅自换成任意取值的局部读数族，条件会增强。
