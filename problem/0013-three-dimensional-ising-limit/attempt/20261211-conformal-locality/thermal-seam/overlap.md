# 固定一张随机正图，只动读取的体窗

本页换一条路使用[单层判据 (1)–(3)](single.md)。图的键只取 $0,\beta_c,2\beta_c$ 三个值，所有位移在**同一张图的标签**上读。标签为原格与另一张临界图的逐站乘积，须在三维小体窗内积分。用[平方泡及严格幂](../result.md#共同输入)、[格环投影](ring.md)及所列候选输入。所有结论先对给定的实际磁切线 $X$ 陈述。

## 任意互离环上的随机图

在题定原格取 $\sigma$，另在有限站集 $B\subset\mathbb Z^3$ 的诱导自由图上独立取临界 $\tau$。记 $q_x=\sigma_x\tau_x$，$x\in B$。给定全部 $q$，$\sigma$ 的条件图 $G(q)$ 精确为
$$
       J_{xy}(q)=
        \begin{cases}
          \beta_c(1+q_xq_y),& x,y\in B,\\
          \beta_c,&\text{其余近邻边}.
        \end{cases}                                                  \tag{1}
$$
代入 $\tau_x=q_x\sigma_x$ 即得。对多组不交的 $B$ 各用独立的 $\tau$，各改动相加。这是零场最近邻铁磁图的混合。给定 $q$ 后不能把各边当成独立边。

在半径 $R$ 上取
$$
 B_R=\{x:R^{1/4}<|x|_\infty<R^{5/4}\},\qquad
 Z_R(f)=\frac1{R^3g_R^2}\sum_{x\in B_R} f(x/R)q_x .
$$
$f$ 为实光滑体窗，紧支且避开原点。$g_R^2=G(0,Re_1)$。沿给定切线的原格列，$\sigma$ 场和任意有限组 $Z_R(f)$ 的联合极限为
$$
                     X,\qquad Z(f)=\int f(x) X(x)Y(x)\,d^3x,      \tag{2}
$$
其中 $Y$ 为独立同律的副本，右边乘积用二次范数下的极限定义。极限也保留任意固定阶混合矩。

说明两端截断和对角积分。$B_R$ 中的 $\tau$ 在固定紧环带上仍有原切线。只截外边界时任一分离二点与原格相差至多 $C g_{\lfloor R^{5/4}/2\rfloor}^2=o(g_R^2)$，由 GHS 与全正边界上盖。再删内盒，按[接线稿 (2)](wire.md)在递减图上积分，代价至多 $C R^{3/4}g_R^4=o(g_R^2)$。分离的任意固定偶阶也可按[有序图耦合](../choice/seam/order.md)先在平滑窗上得到，再用[内点正则 (6)](../../20261211-tangent-uniqueness/fk/trace.md)传到分离点。或在外截处用有界小壳投影与远壁相对混合，内截处直接用同一逐键估计。

对两份的点乘先去掉点对距离小于 $\epsilon$ 的部分。二次矩的尾至多 $C_f\epsilon^{3-4\beta}$，$\beta<3/4$ 是磁滑动幂上指数。对更高阶可先用两份 Wick，各自按配对上盖，再对两套配对用位置积分的 Cauchy。每份的平方都只含不交的二点平方，因此有界并对近对带一致可积。具体地，固定 $2k$ 阶时，任一套配对的平方作为位置密度至多为若干独立点对的积，每对受 $C(1\vee R|x-y|)^{-4\beta}R^{4\beta}$ 上盖；不同对的边际又有统一有界密度。故近对带的积分一致消失。也可先将 $Y$ 在每个 $x$ 处作小球平均，以同样的二点平方上盖或 Cauchy 证明此近似在二次范数中一致，固定平均半径再作有限张量积逼近。以上给 (2)。特别地，
$$
             \|Z(f)\|_{2k}\le C_f k ,
$$
格上亦有同界，因为两边的配对数各为 $(2k-1)!!$。三维在这里有实际作用，直接把 $q$ 放在二维面上不能用这个估计。

## 五个线性量

取 $H$ 为有限个 $\cos Z(f)$ 的实线性组合，允许常数，只用关于水平站镜 $\theta$ 为偶的组合，可用镜平均。定义速度与两个测试算子
$$
   v(x)=|x|^2 e_3-2x_3 x,\qquad
   U f=-\operatorname{div}(vf),\qquad B f=-4x_3 f .
$$
记 $\mathsf U H,\mathsf B H$ 为各自对 $Z(f)$ 的输入取 $Z(U f),Z(B f)$ 的链式导数。例如 $\mathsf U\cos Z(f)=-\sin Z(f)\, Z(U f)$。$\theta$ 下两者都为奇。对 $X$ 那一层从远端取 $\mathcal L$，另一层一直用通常期望。令
$$
 \begin{aligned}
 e(H)&=E H,\quad m(H)=\mathcal L[X(0)H],\\
 n(H)&=\lim_{L\to\infty}
       \frac{E[X(Le_3)\partial_3X(0)H]}{E[X(Le_3)\partial_3X(0)]},\\
 a(H)&=-\tfrac12\mathcal L[\partial_3X(0)\mathsf U H],\qquad
 b(H)=-\tfrac12\mathcal L[\partial_3X(0)\mathsf B H].
 \end{aligned}                                                       \tag{3}
$$
中心标与全部窗有正距。这些极限以及对应的格传递均成立。将 $H$ 中的 $Z$ 换为 $Z_R$，记结果为 $H_R$，两个导数同样直接换格窗。$F_R=E_\tau H_R$。则
$$
 \begin{aligned}
   (E F_R,\ell[\sigma_0 F_R],\mathcal D_3[T_0 F_R])
                           &\longrightarrow(e(H),m(H),n(H)),\\
   -\tfrac R2\ell[T_0 E_\tau\mathsf U H_R]&\longrightarrow a(H),\\
   -\tfrac R2\ell[T_0 E_\tau\mathsf B H_R]&\longrightarrow b(H).
 \end{aligned}                                                       \tag{4}
$$
事实上 $\tau$ 可先平均，其有限图关于站镜不变。$F_R$ 及两种平均后导数都只读 $\sigma$ 的固定比例环带，而非整个 $B_R$。其一次范数由 (2) 一致上盖。中心及远端分别作[内外壳逼近](wire.md#从分离磁对到三个系数)，将 $T_0$ 换为固定比例差商，均只用这份一次范数。固定正分离后用 (2) 与磁点投影即可。

## 检出一条无尺度律切线

有尺度律且使用[共形提升](../ward/sum.md)时，维数为 $\lambda$ 给
$$
                      a+\lambda b=\lambda(n-m).                    \tag{5}
$$
确实速度 $v$ 下每枚标量磁点的权项为 $-2\lambda x_3$，两层的乘积因而有 $-4\lambda x_3$。在固定紧环带内作小特殊共形变换，先以一层的局部平滑实现 (2)，或在各矩中先对分离磁点作用再以二点平方近对估计恢复。换元后的平滑近似与原来的一样收敛，因为所用映射与逆映射在紧集一致 Lipschitz。这给出 $Z$ 作为权 $2\lambda$ 的标量在这些读数中的协变性。也可在小频率处按上述矩界展开，再对任一固定窗的实频率用小复条带解析延拓。权和形变都在**确定测试窗**上求导，所得导数正是 $\mathsf U+\lambda\mathsf B$。加上第一层的中心和远点，用[单层稿的远点 Ward 计算](single.md#全律与反向)即可。普通远点和反号中心皆在完整分离区，移位与微分由小壳和平移微分控制。

反向实际上只要
$$
                a\in\operatorname{span}_{\mathbb R}\{e,m,n,b\}.
                                                                    \tag{6}
$$
设 $a=c_e e+c_m m+c_n n+c_b b$。常数测试给 $c_e+c_m+c_n=0$。给定面内互异点 $x_1,\ldots,x_k$，$k$ 奇。标记 $x_i$ 平移到零，其余点各取一枚独立的小体窗，关于面为偶。在 $\cos Z(\sum t_j f_j)$ 上取每个 $t_j$ 一次的混合系数。再把各窗缩点。各套位置有正距，故 (2) 的两层磁标可分别投到小壳，$\mathsf U$ 按分部积分把微分移到分离点核。对第二层的法向一阶导数为零，$\mathsf B$ 的因子也在面上为零。所以 (6) 此时各项都含同一第二层正偶矩，可除去。于是[单层稿 (3)](single.md)中的
$$
    U(\mathbf x)=\mathcal L\Big[\prod_j X(x_j)\Big]
$$
满足逐槽 $a_i=c_e S_{\widehat i}+c_m U+c_n n_i$，$S_{\widehat i}$ 为去掉该点后的普通磁矩。求和得到
$$
    \partial_s U(e^s\mathbf x)
         =c_e\sum_i S_{\widehat i}(e^s\mathbf x)
                    +(k c_m+c_n)U(e^s\mathbf x).
$$
在任一有限对数段积分后，让最后一枚点沿面内射线趋于无穷。$U$ 趋于 $S_{\widehat k}$，其它 $S_{\widehat i}$ 由 Wick 趋零，极限可一致取，见[同一远点步骤](single.md#全律与反向)。故普通 $k-1$ 点核的伸缩指数恰为 $(k-1)c_m$。单面重建给整个切线以维数 $-c_m$ 尺度协变。

因此若该条切线无尺度律，就有一枚固定有界实 $H$ 使
$$
               \boxed{\quad e(H)=m(H)=n(H)=b(H)=0,\quad a(H)=1 .\quad}
                                                                    \tag{7}
$$
这是有限个线性泛函的核判据。$e=0$ 使该测试对标签本身也中心化，$b=0$ 去掉未知磁维数的权项。窗只需在同一紧环内，近对与强度极限都已在选模板之前取完。
