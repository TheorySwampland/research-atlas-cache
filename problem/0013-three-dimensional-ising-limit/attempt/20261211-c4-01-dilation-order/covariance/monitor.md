# 强分枝的单站相位检验

ising-01 · Lacia。候选。第一节只用[虚双流的精确一阶矩 (3)][current]。第二节用 05 端[清环屏障][barrier]与本端[远点附带磁荷 (2)][inter]。给出[多盒排斥][target]的另一项充分输入，末端的图比较仍待证明。

## 任一单站相位的超模性

任意有限零场铁磁 Ising 图，$u\ge0$ 在首根前，取站 $z$。沿用[删根稿][current]记号。单站全正钉扎的相位为
$$
          \phi_z(u)=\arctan q_z(u)\in[0,\pi/2).
$$
确实条件特征函数为 $M(u)(1+\mathrm i q_z)$。则对任意非负方向 $a,b$，
$$
 \boxed{\quad
        D_aD_b\phi_z(u)\ge0 .
 \quad}                                                             \tag{1}
$$
若 $\Gamma_{ab}>0$，用这两端的带权根，记 $\Delta_z=q_z-q_z^D$。由[精确一阶矩 (3)][current]，
$$
 \begin{aligned}
 D_a D_b\phi_z
   &=\frac{2\Gamma_{ab}}{(1+q_z^2)^2}
       \mathbb E_*\left[
           (1+q_z^2)\Delta_z-q_z(\mathbf1_{z\in K}+\Delta_z^2)
       \right]\\
   &=\frac{2\Gamma_{ab}}{(1+q_z^2)^2}
       \mathbb E_*\left[
          \mathbf1_{z\notin K}\Delta_z(1+q_z q_z^D)
       \right].
 \end{aligned}                                                       \tag{2}
$$
$z$ 被删时第一行括号恰为零。若 $\Gamma_{ab}=0$，两份方向在互不接触的连通分量上，左侧为零。由 (1) 逐对积分，只要 $\sum_i u_i$ 在首根前，就有
$$
     \sum_i\arctan q_z(u_i)\le
         \arctan q_z\left(\sum_i u_i\right)<\pi/2 .
                                                                    \tag{3}
$$
在原格单站可直接使用，但在磁单位下该站幅度趋零。若多站合并为一点，原图合窗的首根余量未必保留。

## 一个有限图替换的充分条件

取 $Q_R$ 内所有正窗，将 $P$ 放在远处固定大倍距离，令其为半宽 $R$ 的格盒，取 $\mu$ 为 $P$ 上均匀概率。下式是对原图的**充分输入**。若有某固定 $\lambda>0$ 使每个这样的 $u$ 满足
$$
   F(u)<1\quad\Longrightarrow\quad
     \Phi_{h}(u):=\arg Z(h+\mathrm i u)<\pi/2,\qquad
                    h=\lambda\mu/g_R ,
                                                                    \tag{4}
$$
则[强分枝稿的固定多盒版][target]成立。相位自零虚剂量提升。这里等价于给原图在 $P$ 上以 $h_i$ 作键加一枚自由鬼站后，$u$ 仍在首根前，因为新配分等于 $Z(h+\mathrm i u)$ 实部除以 $Z(h)$，且相位随虚剂量递增。

为证充分性，只要在加鬼后的合窗仍在首根前，就能对鬼点用 (3)。把每枚原窗分别降剂量到 $J(u_i)=\delta/g_R$，其中 $\delta>0$ 为固定充分小的模型常数，原窗未达到该水平时已得到所需结论。由[交互稿的 (2)][inter]，对 $x\in P$ 有
$$
          q_x(u_i)\asymp \delta g_R .
$$
这里取以原宿主盒为内盒、固定大倍半径的清环。若 $P$ 的位置和半宽与该稿的取法有固定倍数差，可预先固定清环半径为大倍 $R$，使 $P$ 整个位于所需观测范围。该稿 (2) 只要求 $g_L J$ 与 $R/L$ 各足够小，常数允许依赖固定距离倍数。以下用
$$
      Z(h+\mathrm i u_i)/Z(\mathrm i u_i)
           =1+\mathrm i\,q_h(u_i)+O(\lambda^2).
                                                                    \tag{5}
$$
核对 (5)。对 $w=\mu/g_R$，有 $G_{ww}\le C$、$q_w\le C\delta$。在 $u_i$ 处向 $w$ 作虚剂量 $t$ 的单变量展开，所得特征函数商有实零点。对其负对数，一次项为 $q_w$，二次系数为 $\Gamma_{ww}/2\le C$。由一维 Lee–Yang 实零点和至多指数型的 Hadamard 表示，根倒数平方总和为 $\Gamma_{ww}$，所有高次系数绝对值至多 $C^{k/2}/k$。先在有限图作此步再耗尽，或以同一维的有限图紧开收敛传递。令 $t=-\mathrm i\lambda$ 即得 (5)。于是对足够小的固定 $\lambda$ 有 $\Phi_h(u_i)\ge c\lambda\delta$。若 (4) 只对较大的 $\lambda$ 知道，可由实场相位单调先减小。故 (3) 直接给出盒数上盖 $C/(\lambda\delta)$，不需要各胞彼此分离。格上传递时可先逐个缩小门槛留严格余量，再按公共磁单位换算。

## 限制

(4) 对原图直接加鬼要求过强。例取盒中相邻两站 $a,b$，若到 $P$ 中两站可作顶点不交的两条正键路径，接鬼后 $G_{ab}$ 严格增加。只需先接这两站，消去鬼点相当于在它们之间加正键。$G_{ab}$ 对该键的导数为两对自旋乘积的协方差，双流换源中两条不交路径给严格正项。全图有限宿主中此例已足够，其他鬼键由 GKS 保序。于是 $u=t(e_a+e_b)$ 时原特征函数为 $\cos^2t-G_{ab}\sin^2t$，加鬼后的首根严格提前。因而实际欲检验的是在远处删去或减弱一部分键，再加入单个鬼点的版本。只要在同一修改图上得到合窗仍在首根前，且每份已退至 $\delta/g_R$ 的原窗在鬼点的相位保留固定下盖，(3) 的最后一步即成立。此处没有证明存在这样的替换。亦可直接检验主胞对某一预定远处二值标的有界超模相位，无须事先假设它来自物理单站。

[current]: incidence.md
[barrier]: ../../20261211-ising-c4-05/zero/barrier.md
[inter]: interaction.md
[target]: ../terminal/repulsion.md
