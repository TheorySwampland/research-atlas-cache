# 两层总磁化读数在任意倍率上的检验

**状态**　下文为依赖 t13s [同权二值仪器](../../20261211-tangent-uniqueness/transport/calibrate.md)、[分支上界](../../20261211-tangent-uniqueness/transport/tree.md)及[真实格网](../../20261211-tangent-uniqueness/transport/mesh.md)的条件推导。表的定义和[配平观测](terminal.md)不需要已有尺度律。所有网格统一使用同一高斯探针的真实标准差。

取 $R,k$ 正整数，$S=kR$，记单位盒 $D=[0,1)^3$。原格胞场在两层上分别为 $u_R\sigma_i,u_S\tau_j$。取 $U=2\max(u_R,u_S)$。每个细胞 $j$ 取一对单独的观测叶 $x_j,y_j$，给定自旋后各自独立，期望为
$$
         E[x_j\mid\sigma]=u_R\sigma_{i(j)}/U,\qquad
         E[y_j\mid\tau]=u_S\tau_j/U ,
$$
其中 $i(j)$ 是其所在粗胞。这是外接一枚自由自旋，键强分别为 $\operatorname{arctanh}(u_R/U),\operatorname{arctanh}(u_S/U)$，各自至多 $\operatorname{arctanh}(1/2)$。只在 $D$ 内操作。叶边际严格正、正关联，任意实场和非负跨层键下仍然如此。

在[终端稿](terminal.md)与[有限时间稿](finite.md)取
$$
      w_j=c_j=d_j=U/S^3,\qquad F=\sum_j w_j(x_j+y_j),\qquad
      A=E F^2 .
$$
$A$ 与有限时间稿的定义相同。以下都用这套 $w$ 和 $F$，令 $D_{R,k}(T)$ 表示该稿的 $D(T)$，$I_{R,k}=2h I_*(w)/A$。

## 初始量级

有常数 $c,C>0$，对一切 $R,k$ 及 $j$ 成立，
$$
     c/U\le a_j(0), b_j(0)\le C/U,\qquad
      c\le A,h,D_{R,k}(0)\le C .                                  \tag{1}
$$
事实上 $G$ 是无限格二点，
$$
 U a_j(0)=\frac{u_R^2}{R^3}\sum_{i\subset D}G(i-i(j))
                   +\frac{U^2-u_R^2}{S^3}.
$$
第一项的上下界由[滑动幂界](../../20261211-tangent-uniqueness/rigidity/upper.md)和 $u_R\asymp1/g_R$ 得到，任一胞在单位盒内都有一个固定比例的内侧角域。第二项非负有界。$b_j(0)$ 用 $S$ 和 $j$ 代替。再对位置加权求和，并用终端稿的四阶界。

## 失败的必要条件

记 $\mu_t$ 为正高斯窗单位下的全格胞场律，取刻画弱收敛的距离 $d$。对固定 $\delta>0$ 写
$$
        H_\delta(R,k)=\int_1^R
          \mathbf1_{\{d(\mu_s,\mu_{ks})\ge\delta\}}\,\frac{ds}{s}.
$$
则在本页输入下，对任意固定 $T>0$ 有常数 $C_{\delta,T},c_\delta>0$ 一致于 $R,k$，使
$$
  \boxed{\quad
 I_{R,k}+D_{R,k}(T)\le C_{\delta,T}\exp(-c_\delta H_\delta(R,k)).
 \quad}                                                           \tag{2}
$$
这里 $I_{R,k}$ 使用全部有序耦合的上确界，不要求它由该配平观测实现。

核对 t13s 的上界在当前两端仍适用。在任一有序耦合下，按各端在**先验**下的条件分布补回真实自旋及私有随机数。这样每一端相对于独立产品自旋加各自私有随机数的密度就是 $F_\pm/h$，二范数小于等于 $\sqrt6$。无需对隐藏自旋保持次序。[同权仪器稿 (3)](../../20261211-tangent-uniqueness/transport/calibrate.md)的证明使用粗胞的两个叶平均作为初值。其磁系数、二阶范数和不交缓冲内独立随机数均按先验计算，故原样适用。分支上界的末步只用各端的密度二范数把误差转到该端，仍然成立。每个粗胞中两份叶正差的较小质量至少为该胞内全部同翻质量的两倍，这给 (2) 中 $I_{R,k}$ 一项，已用 (1)。最后用[有限时间 (1)](finite.md)与 $z=\sqrt{2T(1+c H_\delta)}$，调小 $c_\delta$，得到第二项。

特别地，下列任一项成立便足够推出 Comparator C。

* 对某个固定 $T>0$，$\inf_{k\ge1}\limsup_{R\to\infty}D_{R,k}(T)>0$。
* 对 $k=2,3$ 各有 $\limsup_{R\to\infty}D_{R,k}(T)>0$，再有一列整数 $R\to\infty$ 满足 $\liminf_{k\to\infty}D_{R,k}(T)\ge R^{-o(1)}$。三处可用不同的固定 $T>0$。

理由正是[原格历史稿 (2)–(5)](../../20261211-tangent-uniqueness/transport/mesh.md)的两步。第一步用固定倍率无穷历史的有界性得到每一枚切线的尺度律，第二步用无界倍率的历史排除慢漂移。离散半径到实半径、全部混合矩和任意正单位比较用该稿及[唯一性复评](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)。这里所需的是两格宽的原模型上 (2) 左侧的**下界**，仍未证明。即便 C 成立，也没有证明某个特定的配平方案一定满足所列下界。
