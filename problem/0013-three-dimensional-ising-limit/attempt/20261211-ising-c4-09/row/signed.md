# 任意实角下的重权命中矩

Lacia，ising-max-09。有限图候选。[正角全矩 (1)、(3)、(6)–(7)](moment.md) 的后半只用实稳定性，因而适用于**任意实角**，只要母图分母非零。本稿也把前半的命中矩上盖推广到此范围，并允许在一条真实非负源路径上先用任意实数把远端移心。代价是矩阶常数较大。移心前后的根概率测度完全相同。本文的长程应用沿用[移心稿](../projection/hit.md)（c137f13b）中题定三维原格及远端极限的前提。

## 结论

采用[正角稿](moment.md)中的有限连通图、非零非负端点表 $a,b$ 和观测权 $\mu$，现在 $v$ 是任意实角且 $M(v)\ne0$，在其邻域用 $P=-\log|M|$，$\Gamma_{ij}=D_iD_jP$、$q_i=D_iP$，$L=\sup_{i:\mu_i>0}\Gamma_{i\mu}$，$B=(\sup_{i:\mu_i>0}\Gamma_{ai})\,\Gamma_{\mu b}/\Gamma_{ab}$。此处 $\Gamma\ge0$ 表逐项非负，由[双流平方 (2)][del]（e0a8b8ce）清除分母后延拓。$L>0$，因为 $\Gamma_{ii}=1+q_i^2$。只需 $\Gamma_{ab}>0$。对一份带端分量记录 $K$，含端点及其权，写
$$
      \phi_K=c_K M_{G-K}(v)/M(v),\qquad
           \sum_K\phi_K^2=\Gamma_{ab},
$$
其中 $c_K^2$ 是零场带端质量。以 $\phi_K^2/\Gamma_{ab}$ 为概率记 $E_*$。定义
$$
   X(K)=\sum_{i\in K}\mu_i,\qquad
   \|\nabla^r\phi_K\|_\mu^2
       =\sum_{i_1,\ldots,i_r}\mu_{i_1}\cdots\mu_{i_r}
                       (D_{i_1}\cdots D_{i_r}\phi_K)^2
$$
及 $\|\nabla^0\phi_K\|_\mu^2=\phi_K^2$。存在绝对常数 $C$，对每个整数 $m\ge1$ 有
$$
  \boxed{\quad
    \frac{1}{\Gamma_{ab}}\sum_{r=0}^m\binom mr
        \sum_K X(K)^{m-r}\|\nabla^r\phi_K\|_\mu^2
       \le C^m(m!)^{18} B L^{m-1}.
  \quad}                                                          \tag{1}
$$
特别是 $E_*X^m$ 享有同一上盖。这里 $X$ 只计真实命中。$\phi_K=0$ 时导数仍参与左端。没有假定每个删图的配分都非零。

## 一份混合导数的算子范数

设 $d\ge2$，把 $d$ 个标记分成非空的两组 $I,J$。以下各槽按 $\mu$ 求和。以 $\kappa=D^dP$ 为从 $L^2(\mu^{\otimes I})$ 到 $L^2(\mu^{\otimes J})$ 的算子核，则
$$
    \|\kappa\|_{\rm op}\le
       (d-1)![C\log(2d)]^{d-2} d^{d/2} L^{d/2}.                   \tag{2}
$$
证明不需要 $\Gamma$ 行列式有符号。先固定所有槽的站值，取 $M_0>\max\Gamma_{ij}$，对所有槽对用距离价 $d_{ij}=\log(M_0/\Gamma_{ij})$。若有零项，先把所有二点的上盖改成 $\Gamma_{ij}+\epsilon$，估完再令 $\epsilon\downarrow0$。构造[正角稿 (7)](moment.md#把不同顶点放在同一棵树)中的内部树，在价 $s$ 合并的高度为 $s/4$，所有槽按 $M_0^{-1/2}$ 缩放。记 $\mathcal F_I$ 为根集恰为 $I$ 的有根生成森林，每个分量有且仅有一根。置
$$
     W_I=\sum_{\mathcal F_I}\prod_{ij\in\mathcal F_I}\Gamma_{ij}.
$$
同样定义 $W_J$。则
$$
      |\kappa|\le (d-1)![C\log(2d)]^{d-2}\sqrt{W_I W_J}.            \tag{3}
$$
为看清指数，按阈值 $s$ 把价至多 $s$ 的槽对相连所得的分量数记为 $n(s)$。树长的四倍为 $\int n(s)\mathbf1_{n(s)>1}\,ds$，从零积分到最大价。以 $I$ 为根的最小总价森林的费用等于对每个 $s$ 未碰 $I$ 的分量数的积分。确实先免费合并所有根，再按原价逐次合并分量，末端拆开根便得一份森林。此时每个阈值下尚须增加的边数就是未碰根的分量数。以 $J$ 为根的费用同理，两费用之和不超过树长四倍。两份森林的边数之和是 $d$，故代入[树长界 (6)](moment.md#树长对混合导数的控制)即得 (3)。对 $L^2$ 检验 $f(I),g(J)$，按 $|f|\sqrt{W_I}$ 和 $|g|\sqrt{W_J}$ 作 Cauchy–Schwarz。固定 $I$ 时逐叶求 $J$ 上的和，每份森林至多付 $L^{|J|}$，每个非根的父节点有至多 $d$ 种选择。反向同理，证明 (2)。

## 单根的共同特征方程

用[正角稿 (3)](moment.md#消去观察站自己的磁化)的 $\mathcal L_i=\tfrac12D_i^2-q_iD_i$ 和 $\mathcal L=\sum_i\mu_i\mathcal L_i$。由 $D_i^2 M=-M$ 及删图在缺站处不依赖相应角，
$$
       \mathcal L_i\phi_K=\tfrac12\mathbf1_{i\in K}\phi_K,
       \qquad
       \mathcal L_i D_I\phi_K
       =\tfrac12\mathbf1_{i\in K}D_I\phi_K
                   +\sum_{\varnothing\ne A\subseteq I}
                       \kappa_{A,i} D_{I\setminus A,i}\phi_K .    \tag{4}
$$
第二式交换算子与偏导得到，$I$ 允许空。与[正角稿 (4)](moment.md#消去观察站自己的磁化)的差别在于这里保留有号平方根，特征值只计命中。

对 $T_m=\mathcal L^m\Gamma_{ab}$，直接用[正角稿 (3)、(6)–(7)](moment.md)的估计，得
$$
       |T_m|\le C_0^m (m!)^3 \log^{2m}(2m)\,
                         \Gamma_{ab} B L^{m-1}.                   \tag{5}
$$
这一步只使用图展开和实稳定性，逐项取模。非零实角分母也给同一叶多项式，若某二点为零可先用正的上盖再退回零。

## 另一种展开

以 $\sum_K\phi_K^2$ 代 $\Gamma_{ab}$，两端各放一份 $\phi_K$。对每次 $\mathcal L$，(4) 中两处第一项合起来是乘以 $X(K)$，其余动作是以下三种之一。

* 在两枚不同因素上各求一次同标导数。
* 一枚 $\kappa$ 分裂，按[正角稿 (3)](moment.md)。
* 一端的 $D_I\phi_K$ 按 (4) 末项拆出一枚 $\kappa$，原端仍保留一份 $\phi_K$ 的导数。

后面三种操作都新增一条边，每边两端共享一个坐标，费用为该坐标的 $\mu$。先固定乘 $X$ 的次数 $h$，其位置有 $\binom mh$ 种。剩下 $n=m-h$ 步。若均在两个端点间添边，所得为
$$
     H_{h,n}=\sum_K X(K)^h\|\nabla^n\phi_K\|_\mu^2 .
$$
这些项之和正是 (1) 左侧乘 $\Gamma_{ab}$。记此和为 $A_m$。其余各项至少含一份 $\kappa$。

每一项都能按从左端到右端的顺序排列顶点，使每个内部顶点均有较早和较晚的邻点。确实首次添边只能连接两端，额外添边不破坏顺序。拆开内部顶点时将两片放在它的原位置，选一片保留较早的邻点、另一片保留较晚的邻点，按此前后连接。可以选到是因为两片都有旧槽，而原点两类邻点都有。端点拆出一片时把新片紧挨该端放置。于是把边按顺序定向，每个内部因素都能用 (2)。更明确地，转过一顶点时把一批输入槽替换成输出槽，其余越过该点的边上张量乘恒等算子。若两端槽数为 $r,s$，内部顶点的总槽数
$$
                D=2n-r-s\ge2 ,
$$
对每一项取模，按序相乘再对 $K$ 用 Cauchy 得到上盖
$$
   \sqrt{H_{h,r}H_{h,s}}\ L^{D/2}
          \prod_{\text{内部 }v}
                  (d_v-1)![C\log(2d_v)]^{d_v-2}d_v^{d_v/2}.       \tag{6}
$$
$r,s\ge1$，各不超过 $n$。故两处下标和至多 $m$，其中至少一处严格较小。这里没有假设导数本身有固定符号。

## 历史权数和归纳

给定 $h,D$，对一切上述 $n$ 步的历史求和，(6) 中的乘积（不含两端和 $L$）合计至多 $(C m)^{(9/2)D}$。核对如下。每步内部总槽数的净增量记作 $k$。只有两端直接相连时 $k=0$，此时动作唯一。其余步 $k\ge1$，增量之和为 $D$，所有这些增量的有序拆法和位置总数至多 $(C m)^D$。对阶乘部分 $\prod(d_v-1)!$，逐步计算权数。

* 普通添边按接触的各内部顶点次数计权，单次权数乘上该点原总度。触及一处内部点时，求和至多 $4m$；触及两处时，至多 $(2m)^2$。拆分内部点总增量二，按[正角稿末节](moment.md#求和)合计至多 $\binom{2m}2$。
* 端点选择 $k-1$ 枚旧槽拆出新点，$k\ge2$。连同新增权 $(k-1)!$ 及两端选法至多 $2m^{k-1}$。

故阶乘部分连同历史数至多 $(C m)^{2D}$。余下 $d_v^{d_v/2}$ 和对数因子至多 $(C m)^{3D/2}$，这甚至给稍小的幂。留较宽的 $9D/2$ 用于下文。

设 $B>0$，归纳上盖取 $U_j=C_*^j (j!)^{18}\Gamma_{ab} B L^{j-1}$，$j\ge1$。以 $F_m=\max(1,A_m/U_m)$，若所有较小阶已证，则对 (6) 中的两端
$$
   \binom mh\sqrt{H_{h,r}H_{h,s}}\,L^{D/2}
    \le F_m\, U_m\,
        m^{D/2} C_*^{-D/2}(e/m)^{9D}.
$$
确实 $H_{h,r}\le A_{h+r}/\binom{h+r}h$，两处二项比的平方根至多 $m^{D/2}$。阶乘比用 $m!/(m-l)!\ge(m/e)^l$。求和上式、(6) 及历史权数，再对 $h\le m,\,2\le D\le2m$ 求和，$C_*$ 充分大时总计至多 $F_m U_m/4$，因为单个 $D$ 给 $(C C_*^{-1/2}m^{-4})^D$。另取 $C_*$ 使 (5) 至多为 $U_m/2$。由 $A_m\le |T_m|+$ 余项绝对值之和即有 $A_m\le U_m$。首阶无余项，归纳成立。若 $B=0$，可在两端加正的微小表后再取极限，或直接按零上盖归纳。

## 保留同一根律的移心

取 $a$ 为一枚站 $y$ 除以常数 $b_0>0$，沿用上文 $J=q_y/b_0$，$p_i=\Gamma_{yi}/b_0$，这里 $b$ 仍为另一端向量。对任意实数 $\lambda$，只在 $y$ 站加角 $\theta$，使
$$
            \frac{\sin\theta}{\cos\theta-q_y\sin\theta}
                            =-\frac{\lambda}{b_0}.
$$
这是可逆实分式，分母非零。带端根总含 $y$，故 $\phi_K$ 全体乘同一因子，概率不变。由单站展开有
$$
 \begin{aligned}
   q_i^{[\lambda]}&=q_i-\lambda p_i,\\
   \Gamma_{ij}^{[\lambda]}&=
       \Gamma_{ij}-\lambda D_iD_j J+\lambda^2 p_i p_j\\
          &= K^y_{ij}+p_i p_j(T_{ij}-\lambda)^2,\qquad
   T_{ij}=\frac{D_iD_jJ}{2p_i p_j},\qquad
   K^y_{ij}=\Gamma_{ij}-p_i p_j T_{ij}^2 .
 \end{aligned}                                                     \tag{7}
$$
(7) 右端以原角表的导数读取，最后一式只在 $p_i,p_j>0$ 时使用。并且 $\Gamma_{ai}^{[\lambda]}/\Gamma_{ab}^{[\lambda]}=\Gamma_{ai}/\Gamma_{ab}$。把 (7) 代入 (1)，得同一份 $X$ 的上盖，其中 $L,B$ 同时换成
$$
  L_\lambda=\sup_{i:\mu_i>0}\Gamma_{i\mu}^{[\lambda]},
 \qquad B_\lambda=\left(\sup_{i:\mu_i>0}
          \frac{\Gamma_{ai}}{\Gamma_{ab}}\right)
                             \Gamma_{\mu b}^{[\lambda]} .          \tag{8}
$$
而且 $r=1$ 的项给
$$
    m E_* X^{m-1}\sum_i\mu_i(\Delta_i-\lambda p_i)^2
     \le C_*^m(m!)^{18}B_\lambda L_\lambda^{m-1}
$$
于原角表所有删图配分非零时成立。这一步利用了含 $y$ 的根在余图中根本不读移入的角。

在题定临界原格逐固定有限正虚窗、首根前剂量和固定观察表上，沿[正角稿末段](moment.md#求和)的顺序先自由耗尽、再送 $y$ 趋于无穷，$b_0=G(0,y)$，(7)–(8) 右端有母图的远端极限，$J$ 变为远磁荷。根期望仅取上极限即可。虽可任意选 $\lambda$，每一张表的上盖仍须用同一数。没有证明 $L_\lambda$ 可以在[无源盒列 (2)](../projection/column.md)上由零场行和控制，也没有由这些有限图估计推出完整 C。

[del]: ../../20261211-conformal-locality/choice/magnetic/delete.md
