# 磁荷梯度在任意实背景下的积分估计

采用[有号截断](cutoff.md)的原格输入。以下场均有限支撑，允许硬钉，先在有限强度证明。写 $c(h)=\ell(W_h)$，$a(v)=c(v)$ 于 $v\ge0$，$b_i(h)=\partial_i c(h)$ 为远端响应。给两种不要求几何位置的正站点权 $\mu$。其一使用[容量稿](packing.md)的势 $V_\mu$，其二使用 $g_{ij}=g_{1\vee|i-j|_\infty}$ 的线性势。

## 零背景和平方势

对任意有号场 $v$，
$$
    \boxed{\qquad
       \sup_{\sup_x V_\mu(x)\le1}
             \sum_i\mu_i(1-b_i(v))^{3/2}\le C a(|v|).
    \qquad}                                                        \tag{1}
$$
先取有限支撑的权，由[同异号场比较](../20261211-tangent-uniqueness/core/surface.md)只需证明 $v\ge0$。令 $d_i=1-b_i(v)$。由[弱场下盖 (2)](weak.md)和 GHS，
$$
     b_i(t\mu)-b_i(v+t\mu)\ge(d_i-Ct^2)_+\qquad(0\le t\le1).
$$
第一项至少为 $\exp(-Ct^2)$，第二项至多为 $b_i(v)$，二者之差又非负。乘 $\mu_i$ 对 $i$ 求和并积分，左端为 $a(\mu)-a(v+\mu)+a(v)\le a(v)$，右端至少为 $c\sum_i\mu_i d_i^{3/2}$。由有限限制传至一般 $\mu$。特别地，若 $F$ 上有 $1-b_i(v)>\lambda$，则 $F$ 全钉正的磁荷至多 $C\lambda^{-3/2}a(|v|)$，用[容量 (1)](packing.md)即可。此处 $F$ 可取任意有限集。

## 任意共同背景和线性势

对任意有号场 $h,v$，
$$
   \boxed{\quad
     \sup_{\sup_{i\in\operatorname{supp}\mu}\sum_j g_{ij}\mu_j\le1}
        \sum_i\mu_i |b_i(h+v)-b_i(h)|^2\le C a(|v|).
   \quad}                                                          \tag{2}
$$
特别若 $\nu$ 是[例外集稿 (1)](exception.md)的试验概率，$\mu=c_{M,d}\nu/g_R$ 可行，由二幂求和和 $d>p/2$。于是平均平方变化至多 $C_{M,d}g_R a(|v|)$，已有的场 $h$ 不进入常数。零背景的阈值幂以该稿 (3) 为强，这里处理任意背景。

证明使用两条一致估计，
$$
    |c(h+v)-c(h)|\le 2a(|v|),\qquad
                     |\partial_j b_i(h)|\le C g_{ij}.              \tag{3}
$$
第一条将 $h+v,h$ 置于共同中点加减 $|v|/2$ 的有序区间，用[实场差比较](../20261211-tangent-uniqueness/box/posterior.md)得到上盖 $2a(|v|/2)\le2a(|v|)$。

第二条只需估计 $\kappa_3^h(i,j,y)$ 除以 $G(i,y)$ 后的远端极限。两内站周围各取距离十分之一的盒，近邻或重合则直接读原自旋。条件于两盒以外，取两站预测扣去均值的递增函数 $F_i,F_j$，各有绝对值上盖 $C g_{ij}$，由共同场差比较和全正臂。故如[四点稿 (3)](report.md)的 FKG 线性上盖，
$$
  |\kappa_3^h(i,j,y)|=|\operatorname{Cov}_h(F_iF_j,\sigma_y)|
            \le C g_{ij}\big(\Gamma_h(i,y)+\Gamma_h(j,y)\big).
$$
重合时同一读数重复。令 $y$ 远去即得。这里有限表的磁荷导数可直接由有限图样逐项求导，无交换无限和的问题。

置 $D(h)=c(h+v)-c(h)$，$d_i=\partial_iD(h)$，$w_i=\mu_i d_i$。对有限支撑权，由 (3) 和线性势限额，
$$
  |\partial_w^2D(h+t w)|
       \le C\sum_{i,j}g_{ij}\mu_i\mu_j|d_i d_j|
       \le C\sum_i\mu_i d_i^2=C\,\partial_wD(h).
$$
在 $t=0$ 处沿 $w$ 走固定小正步，增量至少为 $c_0\sum_i\mu_i d_i^2$。而 $D$ 的总振幅至多 $4a(|v|)$。证明 (2)。硬钉按有限值逼近，若两场在一站同钉，改动取零，否则按无穷强度计。
