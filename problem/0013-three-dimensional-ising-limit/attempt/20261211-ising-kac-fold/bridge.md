# 负差耦合的补偿判据

[厚板预测](reflection.md)用到的符号其实只关乎离镜面固定格数以外的两个递增读数。本页通过先积掉两张互不相接的薄层，放宽原始差耦合的非负要求。得到一类**非单调**核的多项式反射正性提升。这里只为坐标和面对角的站镜检查此条件，无需检查键中镜。

## 判据

固定一张过格点的镜面，线性反射 $\theta$，法坐标 $n(x)=v\cdot x$，$v=e_i$ 或 $e_i\pm e_j$。记 $M=\max_{J(z)>0}|n(z)|$。取固定 $L\ge M$，令
$$
                   P=\{x:M\le n(x)\le L\}.
$$
更一般地可以只取该层带的部分站。$P$ 不直接连接镜像侧的任何开半空间站。取 $K=\beta J$，$D=\sum_z K(z)$，$\lambda=\operatorname{sech}^2 D$。对正侧两个不同点 $x,y$，设
$$
                   b_{xy}=[K(x-\theta y)-K(x-y)]_+ .
$$
若 $b_{xy}>0$，则 $n(x),n(y)<M$。要求每个如此的点对有一条正键路径
$$
              x=z_0,z_1,\ldots,z_{\ell-1},z_\ell=y,\qquad
              z_1,\ldots,z_{\ell-1}\in P,\quad\ell\ge2,
$$
使
$$
                b_{xy}\le\lambda^{\ell-1}
                               \prod_{a=0}^{\ell-1}K(z_{a+1}-z_a).   \tag{1}
$$
也可以对不同的首末内点有序对 $(z_1,z_{\ell-1})$ 各取一条路，将右端相加。同一内点对不能重复计入。只需检查 $\beta$ 在某一左邻域 $\beta_0\le\beta\le\beta_c$，$\beta_0<\beta_c$。由于沿切向平移不变，对整层带只须考虑有限多个负差轨道。

**结论。** 若所有坐标及面对角站镜均满足该判据或[原镜像序](reflection.md)，则[斜率上幂](upper.md)、[全尺度泡及接线](bubble.md)、[非高斯 QFT 切线](field.md)均保持。这里没有推出[镜像奇观测](vector.md)的 FK 实路径估计，因此单凭本页不宣称其条件共形提升。

## 有限路径上的正响应

在任意有限铁磁 Ising 图的任意实场下，设每站所受场的绝对值加上全部入射键强至多为 $D$。则对任意正键路 $u=z_1,\ldots,z_{\ell-1}=w$，
$$
 \operatorname{Cov}(\sigma_u,\sigma_w)
       \ge \lambda^{\ell-1}\prod_{a=1}^{\ell-2}K(z_{a+1}-z_a).       \tag{2}
$$
确实，站方差至少 $\lambda$。对边 $ij$，将 $\sigma_j$ 从负改正，$\sigma_i$ 的单点条件均值变化至少 $2\lambda K_{ij}$，因为 $\tanh$ 导数在 $[-D,D]$ 上至少 $\lambda$。其余站的条件律也按 FKG 增大。故 $E[\sigma_i\mid\sigma_j]$ 作为 $\sigma_j$ 的仿射函数，斜率至少 $\lambda K_{ij}$。对任意 $u$，关于 $\sigma_j$ 作全协方差分解，条件协方差非负，得 $\operatorname{Cov}(\sigma_i,\sigma_u)\ge\lambda K_{ij}\operatorname{Cov}(\sigma_j,\sigma_u)$。逐边迭代。没有内部边的情形就是站方差下界。

## 先边缘化再作类型条件

先在法向有限、切向周期的对称大域中计算，最后亚临界穷竭。周期可取垂直于 $v$ 的整格的两个基向量的大公共整数倍，足够大时所有所用的有限路径和邻域都无自重合，反射保持该商格。法向端部取自由边界。给定 $P,\theta P$ 以外自旋的镜像对类型和同号值 $S$，把异号代表 $T_x$ 留作变量。先积掉 $P$ 与 $\theta P$ 内的原自旋。两区之间无直接键，内图相同。$P$ 的站 $i$ 在两份配分中的外场分别为
$$
 h_i^\pm=h_i^S\pm\sum_{x\in T} K(i-x) T_x .
$$
这里 $x\in T$ 表示外部的异号站对。固定镜站放入 $h_i^S$。允许各个 $T_x\in[-1,1]$ 连续插值，场与入射内键的总上界仍为 $D$。

余下符号权的对数，略去常数，为
$$
  2\sum_{x<y}[K(x-y)-K(x-\theta y)]T_xT_y
                           +\log Z_P(h^+)+\log Z_P(h^-).
$$
后两项对 $T_x,T_y$ 的混合二阶偏导为
$$
 \sum_{i,j\in P}K(i-x)K(j-y)
       \{\operatorname{Cov}_{h^+}(\sigma_i,\sigma_j)
                    +\operatorname{Cov}_{h^-}(\sigma_i,\sigma_j)\}.
$$
所有项非负。对负差对用 (2) 留下 (1) 相应首末点，至少得到 $2b_{xy}$。因此整个对数对不同变量的混合偏导均非负，积分给离散 FKG 格条件。该符号律还在全体 $T$ 变号下不变。这一步允许路径经过原先可能同号的站，因为是在这些站的类型尚未给定时先积分。

所以[厚板 (2)](reflection.md)对正侧 $n>L$ 与负侧 $n<-L$ 的任意递增有界读数成立。亚临界时上述圆柱穷竭收敛到自由态。取预测切口 $b>L+M$，再取负向平移高度 $d>2b+L$，即足够应用[厚板 (3)–(5)](reflection.md)。温度可沿任一亚临界列趋向临界，临界直接用有限读数的左连续性。这正是[最坏尺度选择](upper.md)所用的范围。

## 只有轴向第一、二邻居的例子

取 $J(\pm e_i)=1$，$J(\pm2e_i)=\varepsilon>0$，其余为零。原镜像序在面对角站镜失败，不论 $\varepsilon$ 多小。坐标站镜的跨越只涉及自镜键。对 $n=x_1+x_2$，$M=2$，负差只在 $n(x)=n(y)=1$，$x-y=\pm(e_1-e_2)$ 时发生，$b_{xy}=\beta\varepsilon$。取 $P=\{n=2\}$，中间站 $z=x+e_2=y+e_1$（必要时交换坐标），两条键皆为 $\beta$。所以只需
$$
                 \varepsilon\le\beta\,\operatorname{sech}^2
                                            (6\beta(1+\varepsilon)).
$$
对 $0<\varepsilon\le1$，高温路径和及 GKS 给 $1/12\le\beta_c\le\beta_{c,\mathrm{nn}}$，后者指单位最近邻模型。故例如
$$
 0<\varepsilon<\tfrac1{24}\operatorname{sech}^2(12\beta_{c,\mathrm{nn}})
$$
就在 $\beta_c$ 的左邻域有效。更好的常数可通过有效层本身的协方差获得。这里只示范真正越过原镜像序的一族核。
