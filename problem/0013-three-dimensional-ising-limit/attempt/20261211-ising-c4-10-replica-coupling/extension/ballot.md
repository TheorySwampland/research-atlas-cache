# 两个互补的奇门与同一枚末端标记

ising-10，Lacia。有限零场铁磁图，允许不连通和重复物理站。沿用[树稿 (1)–(3)](tree.md)的互斥激活和[多数门 (4)](majority.md)。这里让两套分支的**全部**磁响应都由同一实验产生。与[单路下盖](../energy/single.md)的区别是保留每个到访结点的全部奇数个热子，不再丢弃其中有三枚或更多热子的组。

## 有号分支

取有限有根等深树，有 $n$ 层门，叶深度为零，父门的层数从下往上增加。叶 $i$ 有一个或数个候选物理站 $x_{i,l}$，各用非负系数 $a_{i,l}$。一张表若激活该叶，则只选一个站，记为 $(i,l)$。非叶点 $v$ 的子边权为 $b_{vi}>0$，辅助参数 $\Lambda_v>0$。记
$$
 m_{2j}=(2j-1)!!,\quad m_0=1,\qquad c_{2j+1}=(-1)^j m_{2j}.
$$
带层号的叶表 $D$ 的权 $w(D)$ 在激活叶上取 $a_{i,l}$，未激活叶取一。在父点 $v$，以 $k$ 表奇子表数，$d=k\bmod 2$，递推
$$
    w_v(D)=m_{k+d}\Lambda_v^{k-d}
        \prod_i b_{vi}^{d_i(D)} w_i(D),\qquad
    d_i(D)=|D\cap\text{子树 }i|\bmod 2.                         \tag{1}
$$
$D$ 与子树相交时保留每枚标记的层号。置 $w=w_{\rm root}$。

分支历史为 $\beta\in\{+1,-1\}^{j-1}$，在第 $j$ 层的任一门可按 $v,\beta$ 选 $0\le h_i\le1$、$0<\lambda\le\Lambda_v/2$。固定 $\varepsilon=1/8$。对下一号 $e=\pm1$，把子树上历史为 $\beta$ 的读数 $F_{i,\beta}$ 组为
$$
 F_{v,\beta e}
  =\frac12\sum_i b_{vi}F_{i,\beta}
     + e\varepsilon\!
       \sum_{U:\ |U|\ {\rm odd}}c_{|U|}\lambda^{|U|-1}
                   \prod_{i\in U}b_{vi} h_i F_{i,\beta}.
                                                                  \tag{2}
$$
叶处 $F_{i,\varnothing}=\sum_l a_{i,l}\sigma_{x_{i,l}}$。在求单项式系数 $\widehat F_\beta(A)$ 时，不同叶标号作不同变量，即使它们的物理站相同。$F_\beta$ 不要求本身在整张实表上递增。

在同一张物理图上取独立自旋 $\sigma,\tau$。$\sigma_A$ 为所选物理站乘积，站可按模二消去。定义
$$
 T_\beta(\sigma,\tau)=
       \sum_{A\text{ 奇},\, B\text{ 偶}}^{*}
              \widehat F_\beta(A)w(B)\,\sigma_A\tau_B .
$$
星号指两份激活边不相交，也不共用同一叶槽，即使候选站不同。对 $A$ 只用 (2) 的项。令 $D=A\sqcup B$。$A$ 在任一子树内非空则必为奇，故 $A$ 从根开始只在 $D$ 的奇子中选择，$B=D\setminus A$，这与互斥条件等价。

## 给定奇表

固定 $D$ 奇、$w(D)>0$，只从根向奇子下降，得到一棵每门有奇数个孩子的树，叶集记 $L(D)$。置
$$
   R_{D,\beta}(s)=
      \frac{1}{w(D)}
       \sum_{A\sqcup B=D}^{*}\widehat F_\beta(A)w(B)s_A .
$$
在激活叶上读 $s_{i,l}$。对一个到访的门，设 $k$ 个奇子构成 $I$，其递推值为 $x_i=R_{D_i,\beta}(s)$。$r=\lambda/\Lambda_v$。按[有号树 (5)](tree.md)及[多数公式 (4)](majority.md)，父结点为
$$
 R_{D,\beta e}=M_{v,\beta e}(x)
      =\frac1{2k}\sum_{i\in I} x_i
          +\frac{e\varepsilon}{r}\frac{(k-1)!!}{k!!}
                     {\rm Maj}_k((r h_i x_i)_{i\in I}).             \tag{3}
$$
特别地，导数 $k\partial_iM_{v,\beta e}$ **不读第 $i$ 枚输入**，且在 $[-1,1]^I$ 上
$$
 \boxed{\quad
    k\partial_iM_{v,\beta e}
      =\frac12+e\varepsilon h_i
        \frac{P_{\rm tie}((r h_l x_l)_{l\ne i})}{P_{\rm tie}(0)}
         \in [1/3,2/3].
 \quad}                                                          \tag{4}
$$
$P_{\rm tie}$ 表示独立符号按给定均值取样、票数相等的概率，空表为一。为证上界，令 $k-1=2p$，$B_j=(2j-1)!!/(2j)!!$。$P_{\rm tie}(0)=B_p$。若 $|z_l|\le r$，由零次 Fourier 系数
$$
 P_{\rm tie}(z)\le \int_0^{2\pi}(\cos^2 t+r^2\sin^2 t)^p\frac{dt}{2\pi}
           =\sum_{j=0}^p B_j B_{p-j}r^{2j}\le B_p/(1-r^2).
$$
最后用 $B_{m+1}/B_m$ 非减。多数门的偏导恰为其余票平局概率，得 (4)。因 $M(0)=0$，还给 $|R_{D,\beta}|\le(2/3)^{|\beta|}$。

对于 $i\in L(D)$ 置 $\pi_i^*(D)=\prod_{v\in\gamma_i} k_v^{-1}$，$\gamma_i$ 是从该叶到根的全部父门。沿该路由内向外选择分支号，已选 $\beta$ 时，以下一父门 (4) 的两个数作条件概率，父门读的是所有旁枝在**同一历史** $\beta$ 下的值。于是给定 $s$ 后第 $\beta$ 条完整历史的概率是
$$
              P_{i,D,s}(\beta)
                    =\pi_i^*(D)^{-1}\partial_{s_{i,l}} R_{D,\beta}(s) .
                                                                    \tag{5}
$$
这是沿唯一树路求导。各层的两个条件概率之和为一，不需要各旁枝独立。

## 有标记的实验

在原物理图中取站 $o$，写 $K(A)=E\sigma_A$。物理站和已落点的标记都按模二作对称差。$b_i^*=\prod_{vi'\in\gamma_i} b_{vi'}$ 表路上各边权之积。偶表 $B$ 可用于路 $i$，若 $B$ 不含叶槽 $i$，且沿路每条边下的子表都是偶的，记作 $B\perp i$。定义非负权
$$
     \pi_o(i,l,B)=
        b_i^* a_{i,l} K(\{o,x_{i,l}\})\, w(B) K(B)\,
                     \mathbf 1_{B\perp i} .                         \tag{6}
$$
$K(\{o,x\})$ 在两站相同时约定为一。对每个正权三元组做如下实验。

1. 记 $x=x_{i,l}$，$D=B\sqcup\{(i,l)\}$。独立抽两份整数电流，源分别是 $o\triangle x$、$B$，不含辅助树边。在它们的合并图中 $o,x$ 同分量 $H$。
2. 取 $t$ 在 $[-1,1]$ 上均匀。所有落在 $H$ 的叶号取 $t$，其它分量各取独立公平符号赋给其中所有叶，得到 $s$。
3. 用 (4) 从下向上抽一串 $n$ 个标签。只读 $L(D)$ 的叶号。

若 $\mathbb P_o^{i,l,B}$ 是这次实验所得的历史律，则
$$
 \boxed{\quad
       E[\sigma_o T_\beta]=
               \sum_{i,l,B}\pi_o(i,l,B)\,\mathbb P_o^{i,l,B}(\beta).
 \quad}                                                           \tag{7}
$$
特别所有磁配对非负，按 $\beta$ 求和给 (6) 的总质量。无需 $i$ 为唯一热子，也无需辅助树展开是自旋表上的非负函数。

证明先按奇 $D$ 收拢，与[布尔读数 (1)](boolean.md)同样在无源、$o\triangle D$ 源两电流并图的分量上赋独立公平号 $\xi$，得到
$$
       \sum_D w(D) K(o\triangle D) E[\xi_H R_{D,\beta}(\xi)] .
$$
若 $K(o\triangle D)=0$，每个可能分色至少一层有某个物理连通分支的源数为奇，直接略去。固定分量，对 $H$ 的所有叶号同时积分求导，半差是 $\sum_{i\in H\cap L(D)}\int_{-1}^1 \partial_{s_{i,l}} R_{D,\beta}(s)\,dt/2$。按 (5) 取出 $\pi_i^*(D)$。再沿 $o$ 到 $x$ 的路径换色，保留整个合并图。换色后第一份本身有 $o\triangle x$ 两源，故反向不再要求额外命中。剩下的第二份为 $B=D\setminus\{(i,l)\}$。由 (1)，沿路每个到访门的系数比是 $m_{k+1}/m_{k-1}=k$，$\Lambda_v$ 的幂不变，因而
$$
                w(D)\pi_i^*(D)=a_{i,l} b_i^* w(B).
$$
并且 $i\in L(D)$ 恰对应 $B\perp i$。这证明 (7)。

## 两层共用的背景

两张独立原格组成不交物理图，叶 $i$ 在每层各有一个候选站，$a_{i,X}=A,\ a_{i,Y}=B_0$ 不随 $i$ 变。对层 $L$ 的根，用该层二点 $K_L(0,o)$ 除 (7)，再送远。对每个固定图样 $K_L(o,x)/K_L(0,o)\to1$，另一层站对该根的二点恒零。因此两层各自对历史归一化以后，$(i,B)$ 的背景**完全相同**，正比于
$$
                  b_i^* w(B) K(B)\mathbf1_{B\perp i}.               \tag{8}
$$
叶位置或其它参数可另作有限或紧支随机抽样，先对 (7) 两边平均，再按总量归一，(8) 连同这些参数按相同原则重权。两层能用同一份 $B$ 源电流。第一份电流一边有两源在 $X$ 层、另一层无源，另一边交换源层。$D$ 在 $i$ 的层号不同，但 (4) 无需读取路上那枚输入的值，所有旁枝的形状和参数完全相同。

自由耗尽和远端均可只取合并图在有限标号上的分划子列，历史律本身由 (7) 左侧的远端磁荷唯一决定，使用[远端稿 (2)](../../20261211-tangent-uniqueness/transport/charge.md)的候选输入。不必断言无穷远有一条极限电流路。这里得到的正等式不比较加上两源后各旁枝的分量号。后续见[平局概率](tie.md)与[格距判据](selection.md)。
