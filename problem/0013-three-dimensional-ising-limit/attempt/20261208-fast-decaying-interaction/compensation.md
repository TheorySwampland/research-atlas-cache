# 补偿轴键后的多层磁性比较

## 可校准的局部键

令 $\kappa$ 为参考最近邻逆温。主计算从 $\kappa=\beta_c$ 开始。记

$$
t=\tanh\kappa,\qquad K(\kappa)=\operatorname{arctanh}\sqrt{t},\qquad
c_j=K(\kappa)-\kappa,\qquad b=\tfrac{1}{2}\tanh(2K(\kappa)).
\tag{9}
$$

每一步在当前相邻面加同列正键 $c_j$，也可加不同尾长和强度的 $a_jP_{q_j}$。每次只撤当前奇面的显式 $U$。[精确递推 (1)](decimation.md) 完整传递前面生成的作用。有限横截面 $A$ 上可将每层权重存成 $2^A$ 阶矩阵。一次乘方就能跨过原先两倍厚的区段。这个精确算法的存储量随横截面指数增长。前两层的逐点公式 (2)、(5)、(6) 给出更便宜的计算。

所有 $a_j=0$ 时，$\operatorname{arctanh}(\tanh^2K(\kappa))=\kappa$。所以在每次求和后，$W_j$ 恰为构形无关常数乘 $e^{\kappa s^{\mathsf T}t}$，且仍有保留面的 $U$。做 $m$ 层后，在轴坐标除以 $d=2^m$ 的自由盒里，最终保留自旋的联合律恰等于原 $\kappa$ 最近邻盒。对被消去的原自旋也有精确的反向生成规则。给定上层，中间各站独立，位于 $s_i,t_i$ 之间的原自旋的条件均值为 $b(s_i+t_i)$。这决定了消元后磁源的系数。

## 各层宽尾进入磁响应的系数

比较同一展开图的两个模型。一个按 (9) 补偿且所有尾为零，另一个按同样的规则对各层加非负宽尾。所有显式 $U$ 在相同的细平面上被撤去。记 $\mathcal L_i$ 为轴坐标是 $2^i$ 的倍数的原站集合，$0\leq i\leq m$。$G_i$ 是**零尾补偿图**在 $\mathcal L_i$ 上的二点矩阵，$G_0$ 包含全部原自旋。$G_m$ 正是参考最近邻模型的二点矩阵。定义 $\chi=\max_{x\in\mathcal L_m}\sum_{y\in\mathcal L_m}G_m(x,y)$。在有限盒中它总是有限。

令 $T_i$ 把 $\mathcal L_{i+1}$ 的自旋向量变为 $\mathcal L_i$ 的条件均值。保留行是恒等行，中间行只有左右端口各一个系数 $b$。行和至多一，列和至多

$$
L=1+2b=1+\frac{2\sqrt{t}}{1+t}\leq\frac{9}{5}\qquad (0\leq\kappa\leq\beta_c).
$$

最后一个界用 $\tanh\beta_c<1/4$。条件协方差在各中间站间为零，故有精确矩阵等式

$$
G_i=T_iG_{i+1}T_i^{\mathsf T}+D_i .
$$

$D_i$ 是中间站条件方差取平均后的对角阵，保留站对角元为零，每个对角元至多一。非负矩阵取最大行和，记

$$
B_h=L^h\chi+\sum_{k=0}^{h-1}L^k .
$$

递推得 $\|G_i\|_\infty\leq B_{m-i}$。即使 $x$ 已不在 $\mathcal L_i$，仍有 $\sum_{y\in\mathcal L_i}G_0(x,y)\leq B_{m-i}$，因为相应的矩阵等于 $T_0\cdots T_{i-1}G_i$。$B_h$ 中，前项来自上层原磁响应，和式来自一路被积分掉的条件涨落。

把所有新增尾键写为细图的对称耦合矩阵 $E$。第 $i$ 层只作用于 $\mathcal L_i$，每站对轴向两侧的总键强至多 $2a_i$，故

$$
\|G_0 E\|_\infty\leq
\omega,\qquad \omega=2\sum_{i=0}^{m-1}a_i B_{m-i}. \tag{10}
$$

这里对不同层可以选完全不同的 $\ell_i$。费用识别了哪一层产生了尾键，同强度的早期尾键可影响更多原磁源。

把 $E$ 乘以 $s\in[0,1]$，全细图两点矩阵记为 $F(s)$，所以 $F(0)=G_0$。铁磁 GKS 与零场 Lebowitz 四点不等式逐元给出

$$
0\leq F'(s)_{xy}\leq [F(s)E F(s)]_{xy}. \tag{11}
$$

确切地说，对无向边 $uv$ 的导数是 $\operatorname{Cov}(\sigma_x\sigma_y,\sigma_u\sigma_v)$，其上界为 $F_{xu}F_{yv}+F_{xv}F_{yu}$，恰与对称矩阵的两项相符。重合端点也满足。它们适用于含全部隐藏自旋的二体模型。[Lebowitz 的零场四点界及换源公式，§4.3](https://www.ihes.fr/~duminil/publi/2016EMSproceedings.pdf#page=15)

若 $\omega<1$，则在有限图中，逐元有

$$
G_0\leq F(1)\leq (I-G_0 E)^{-1}G_0,\qquad
0\leq F(1)_{xy}-G_{0,xy}\leq \epsilon=\frac{\omega}{1-\omega}. \tag{12}
$$

证明是用 $H(s)=\sum_{k\geq0}s^k(G_0E)^kG_0$ 解 $H'=HEH$，$H(0)=G_0$。右端在非负矩阵上逐元单调，有限维微分比较给出 $F\leq H$。也可将 $F-H$ 的正部最大元用积分型 Grönwall 不等式控制为零。每个 $G_{0,xy}\leq1$，故逐项估计尾和得到 (12)。若只需一个指定源对，可直接取矩阵右端的该元素。

## 倍尺比的区间与尺度换算

设 $n,2n$ 指向最终保留面的横向原点。$g_n,g_{2n}$ 是末层**参考最近邻自由盒**的原两点，$dn,2dn$ 是展开图上同两源的原格距。记 $D_{\rm tail}(dn)=F(1)_{0,2dn}/F(1)_{0,dn}$，下标简写只表示轴向原站。由 (12)，

$$
-\log(1+\epsilon/g_n)
\ \leq\ \log D_{\rm tail}(dn)-\log(g_{2n}/g_n)
\ \leq\ \log(1+\epsilon/g_{2n}). \tag{13}
$$

这给出宽尾相对于已补偿零尾的可计算误差。即使 $a_0,a_1$ 同时非零，(10)–(13) 也是从两步的真实作用得到的。取 $m=2$ 时所需预算为

$$
2a_0[L^2\chi+L+1]+2a_1[L\chi+1] .
$$

举例，若需把式 (13) 两侧的误差都压在 $\eta>0$ 内，取 $\omega/(1-\omega)\leq (e^\eta-1)\min(g_n,g_{2n})$ 即可。总强度的容差随目标窗口而变。

与**同一物理距离**的未改三维模型相比，还要加上

$$
\log(g_{2n}/g_n)-\log D_{\rm nat}(dn). \tag{14}
$$

在无限体积、零尾、$\kappa=\beta_c$ 时，这项恰是 $\log D_{\rm nat}(n)-\log D_{\rm nat}(dn)$。把有限盒的 (13) 用于无限体积时，必须同时估计有限盒的边界误差。不能直接将临界无限体积磁化率代入 (10)。下面给出一个可用无限体积磁源检验的区间。

## 非零宽尾的临界调温

固定深度 $m$ 和各层的 $a_i,q_i$，用 $\kappa$ 同时调节原键和 (9) 的补偿。定义 $\kappa_\chi$ 为无限自由展开图最大行磁化率发散的阈值，取使其发散的 $\kappa$ 的下确界。该定义只用磁化率。$\kappa\mapsto K(\kappa)-\kappa$ 单调，因为 $K'(\kappa)=(1+t)/(2\sqrt{t})\geq1$。细图上各键均单调。零尾在 $\beta_c$ 的保留面已经具有原临界的无穷磁化率，故 $\kappa_\chi\leq\beta_c$。

对任意 $0<\kappa_-<\beta_c$，取参考无限最近邻模型的 $\chi(\kappa_-)<\infty$。若用它代入 (10) 得 $\omega_-<1$，则

$$
\kappa_-\leq\kappa_\chi\leq\beta_c . \tag{15}
$$

包含于无限域的有限自由盒满足相同上界。(12) 的矩阵行和至多 $B_m/(1-\omega_-)$，送盒趋于全格即得下端。对每个固定 $m$，$\max_i a_i\to0$ 时，(15) 对所有尾长一致地把阈值送到 $\beta_c$。$m$ 增长时也可直接检查 (10)。此处用到的临界以下有限磁化率由最近邻铁磁 Ising 的相变锐性定理给出。[Duminil-Copin–Tassion 的锐性证明](https://arxiv.org/abs/1502.03050)

给定末层有限长方盒 $\Lambda$，用 $g_l^{\rm f}(\kappa_-,\Lambda)$ 和 $g_l^+(\beta_c,\Lambda)$ 表示参考最近邻模型在自由、全正边界下的两点。对距离 $l=n,2n$，以 $L_l,U_l$ 记如下两端，

$$
L_l=g_l^{\rm f}(\kappa_-,\Lambda),\qquad
U_l=\min\!\left(1,\ g_l^+(\beta_c,\Lambda)+2|\widehat\Lambda|\sum_i a_i\right).
\tag{16}
$$

这里 $\widehat\Lambda$ 是 $\Lambda$ 展开到细格后的有限站集：保留 $\Lambda$ 内的末层站，并纳入每条至少一端在 $\Lambda$ 内的末层轴边的所有内部细站。横向坐标沿各条边固定。则自由态在 $\kappa_\chi$ 的 $D_{\rm tail}(dn)$ 和原最近邻无限临界自由态的 $D_{\rm nat}(n)$ 都位于

$$
[\,L_{2n}/U_n,\ U_{2n}/L_n\,]. \tag{17}
$$

证明下界时，在尾模型去掉全部宽尾和自由盒外键，再调到 $\kappa_-$。自由悬挂区段积分只给常数。上界先用零场铁磁随机簇的全接线边界支配自由无限体积的两点连通，再把 $\kappa$ 增到 $\beta_c$。全接线可取盒外全正来计算偶数自旋积。只改动至少一端在 $\widehat\Lambda$ 的尾键，各层此类键总和至多 $2|\widehat\Lambda|a_i$。对每条键求导，两个取值为 $\pm1$ 的变量的协方差绝对值至多一，通往固定外部自旋的键同理。去掉尾后，穿出末层盒的轴边有完整内部细站，其外端固定为正，按 (9) 积分恰给最近邻全正边界。故得到 (16)。原最近邻临界态的界直接由相同的自由、全正边界比较得到。

(17) 给出二者对数倍尺比误差的上界 $\log(U_{2n}/L_{2n})+\log(U_n/L_n)$。对固定 $m,n$，先选大 $\Lambda$ 使临界自由与全正边界的差小，再使 $\kappa_-\uparrow\beta_c$，最后取足够小的非零尾强度满足 (15)、(16)。临界最近邻 Gibbs 态唯一，有限盒配分和关于 $\kappa$ 连续，故这个上界可任意小，对各 $\ell_i$ 一致。若目标是同一物理距离 $dn$，仍有 (14) 的尺度漂移。[临界唯一性，Aizenman–Duminil-Copin–Sidoravicius](https://arxiv.org/abs/1311.1937)

## 距离指数门槛

要证 $p_*=\liminf_{r\to\infty}-\log G_{\rm nat}(r)/\log r<3/2$，一个充分条件是

$$
\limsup_{N\to\infty}\frac{1}{N}\sum_{j=0}^{N-1}
 [\,\log D_{\rm nat}(2^j)+\tfrac{3}{2}\log2\,]>0 .
$$

这由连乘 $G_{\rm nat}(2^N)/G_{\rm nat}(1)$ 立即得到。弱尾且不补偿时，[式 (7)](axis-ratio.md) 显示第一步就在相同原格距上产生至少线性增长的对数误差。作局部补偿时，零尾能准确校准。非零尾在 (13) 或 (17) 的窗口内也可控制。但是校准后的剩余量 (14) 仍含原临界尺度漂移，这两个区间均未给上述平均量正余量。
