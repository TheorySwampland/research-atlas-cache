# 原格的同心环带乘法

沿用[一枚面点](mark.md)，用三维最近邻临界零场原格的两独立副本 $\sigma,\tau$。$D=\sigma-\tau$，在原点上取站镜 $P=\{x_3=0\}$，$T_w=(\sigma_{w+e_3}-\sigma_{w-e_3})/2$，$w\in P$。$\ell_+=\ell_\sigma E_\tau+\ell_\tau E_\sigma$ 取两份原格远磁荷之和，$\mathcal D_3$ 取[镜奇磁泛函 (1)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)的两倍，故 $\mathcal D_3(T_0)=1$。下文只用面上的有限表 $F(D)$，要求整体翻号偶，允许复数。

## 只取真实格点差

写 $D^{w,\pm}$ 为只把标签 $w$ 的读数换成 $\sigma_{w\pm e_3}-\tau_{w\pm e_3}$，其余标签仍在面上。记

$$
 \begin{aligned}
 M(F)&=\ell_+[\sigma_0 F],\qquad
 N(F)=\mathcal D_3 E_\tau[T_0 F],\\
 B(F)&=-\tfrac14\sum_{w\in P}|w|^2 T_0
                         [F(D^{w,+})-F(D^{w,-})],\qquad
 A(F)=\ell_+ B(F).
 \end{aligned}                                                     \tag{1}
$$

$M,N$ 为概率泛函，前者由两层和域条件二点，后者由[反号单流删除](../choice/magnetic/delete.md)及远腿极限。取环带 $0<r_-\le |z|\le r_+<\infty$ 内的[余弦代数](mark.md)读数 $H$。在半径 $R$ 上用

$$
       D_R(f)=\frac1{R^2g_R}\sum_{w\in P} f(w/R)D_w
$$

代替 $D(f)$，记为 $H_R$。取趋向实际切线 $U$ 的整数半径列，$U$ 用轴距一的二点单位。实际切线的任意正实半径列可先按平滑窗换元取整，见[网格换算](../../20261211-tangent-uniqueness/transport/mesh.md)。$m,n,a$ 表 $U$ 的[单点式 (1)](mark.md)在零点的值。则对每个固定局部偶读数 $F$，

$$
 \boxed{\begin{aligned}
 M(F H_R)&\longrightarrow M(F)m(H),\qquad
 N(F H_R)\longrightarrow N(F)n(H),\\
 A(F H_R)&\longrightarrow A(F)m(H)+N(F)a(H).
 \end{aligned}}                                                   \tag{2}
$$

不作中心平滑。$F$ 可以是已固定半径上任意多层的乘积。没有要求 (2) 的误差对变化的 $F$ 一致。

## 两种中心代表

将固定的局部整体奇读数 $C$ 投到半径 $s\asymp R$、严格在宏观环带以内的两层原格壳上。有

$$
 E[C\mid\text{壳}]
   = E[c_1\sigma_0+c_2\tau_0\mid\text{壳}]+O_C(g_R R^{-\eta}),
 \qquad c_1=\ell_\sigma E_\tau C,\quad c_2=\ell_\tau E_\sigma C .     \tag{3}
$$

对 $C=T_0F$ 有更强的

$$
 E[T_0F\mid\text{壳}]
      = N(F) E[T_0\mid\text{壳}]+O_F((g_R/R)R^{-\eta}).             \tag{4}
$$

两式均在上确界中成立。按固定有限表的分离变量展开，(3) 用[有号磁首项](../../20261211-tangent-uniqueness/higher/signed.md)及[相对混合](../../20261211-tangent-uniqueness/fk/mixing.md)消去两层同时中心化的项。(4) 中第一层关于 $P$ 为奇。若第一层翻号奇、第二层翻号偶，先保留第二层均值，用[镜奇磁首项 (2)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)，余项多得第二层混合幂。若第一层翻号偶，按[镜奇上盖](../fold/vector.md)第一层已至多 $C_F g_R^2/R$。无第二层单独首项，因为镜奇第一层均值为零。两个原格泛函 $\ell_+$ 和 $\mathcal D_3 E_\tau$ 对半径 $C R$ 内的读数可分别用远离该区的外壳上确界 $C'/g_R$ 和 $C'R/g_R$ 的代表，见 t15q [壳代表](../../20261211-ising-c4-10-replica-coupling/boundary/lattice.md#原格的投影与逐圈估计)。

还可将第一层 $T_w$ 与宽 $l$ 的中心差商 $T_{w,l}/l=(\sigma_{w+l e_3}-\sigma_{w-l e_3})/(2l)$ 比较。投影到以 $w$ 为心、半径 $s\ge C l$ 的壳，二者相差至多

$$
                     C (g_s/s)(l/s)^\eta .                         \tag{5}
$$

事实上在 $2l$ 壳上两者各至多 $C g_l/l$，前者用原格镜奇上盖，后者用正臂。它们的 $\mathcal D_3$ 都为一。因为 $T_{w,l}$ 是沿 $-l+1,-l+3,\ldots,l-1$ 共 $l$ 枚站的单位中心差之和，可用 t15q [格偶极 (4)](../../20261211-ising-c4-10-replica-coupling/boundary/lattice.md#原格的一阶偶极)作用于这些站的对称总和。再用镜奇磁首项即可。这里的偶极以各自 $w$ 为心。

## 单环传递

先取 $F=1$。$M(H_R)\to m(H)$ 由[单面远磁荷逼近](../../20261211-ising-c4-10-replica-coupling/plane/charge.md)及中心磁点与环带分离直接得到。对 $N(H_R)$，先把 $\mathcal D_3$ 的远端置于 $L R e_3$，按 $E[T_0\sigma_{[LR]e_3}]$ 作分母，$L\gg r_+$。将 $T_0 H_R$ 投到环带外的 $C R$ 壳，上盖为 $C_H g_R/R$，这里先给定环内的中间壳。由镜奇首项，远磁点在自身 $L R/4$ 小壳的投影上盖为 $C g_{LR}$，分母由[镜奇斜率 (3)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)可比于 $g_{LR}^2/(LR)$，故比值与 $N(H_R)$ 的差为 $O_H(L^{-\eta})$。固定 $L$，用 (5) 把 $T_0$ 换成 $l\asymp\delta R$ 的半差除以 $l$，传到切线后送 $\delta\downarrow0$。分母及分子中的法向单位抵消。再送 $L\to\infty$ 即得 $n(H)$。

对 $A$，写 $H_{R,w}'=\partial_{D_w}H_R$。在 $\ell_+$ 的配对中，

$$
 A(H_R)=-\tfrac12\sum_w |w|^2\ell_+[T_0 T_w H'_{R,w}]+o(1).       \tag{6}
$$

一次项若取第二层反号半差，分别反射任一层即为零。$\ell_+$ 对该反射不变，可把远根取在镜上。以下核对余项。

* 单站有限位移的一次 Taylor 余项至多 $C_H/(R^4 g_R^2)$。两种位移相减后，余项在同时作站镜反射下为奇。仅其第一层镜奇、第二层镜偶部有贡献。第一层的镜奇来自 $w\pm e_3$，余项只在面及这两站读取第一层。
* 将中心 $T_0$ 投到半宽 $cR$ 壳上，代价 $C g_R/R$，$\ell_+$ 放到大外壳，代价 $C/g_R$。$c$ 充分小。折叠第一层，在反号 FK 域内翻转碰到 $w+e_3$ 的簇。若该站不属反号域，余项的第一层镜奇部为零。若此簇未走出以 $w$ 为心的 $cR$ 小盒，则翻转不动面记录及两个壳，配对消失。反号实臂率至多 $C g_R/R$，见[端臂](../choice/magnetic/tube.md#端臂的高度因子)。
* 因此总误差至多 $C_H R^4(g_R/R)(1/g_R)(g_R/R)/(R^4g_R^2)=C_H/(Rg_R)=o(1)$。这一步需要单站位移的反号性，不能用未投影的单站绝对上界。

(6) 的格上双反号标按 $R/g_R$ 各自定标，$\ell_+$ 乘 $g_R$，$H'_{R,w}$ 中保留 $1/(R^2g_R)$。合并 $|w|^2$ 后正好得到 (1) 中 $a_0$ 的面 Riemann 和。详细地，先利用[单流删除](../choice/magnetic/delete.md)去掉在 $w/R$ 附近半径 $\delta$ 的面窗贡献。对每个 Taylor 单项式，余下的面标在删图上由绝对窗 Wick 上盖，若有远根，必有一条线支付远距二点。两反号腿总质量在格上至多 $C g_R^2/R^2$，由[原格二阶差](../fold/vector.md#镜像差与补丁求和)。去带误差对 $w$ 一致随 $\delta$ 趋零，三角级数绝对可和。保持这一分离后，先把两反号腿投到各自的小壳，再用 (5) 和固定正高度取格极限。远磁荷先用大外壳等价代表或固定远窗逼近，固定分离下误差一致。送两高度至零、再去掉 $\delta$ 截断得到 $A(H_R)\to a(H)$。各个固定正距离的传递也适用于 $w/R$ 趋于环带内任一点的序列，所以可作 Riemann 和。

## 固定内表与新外环

首个乘法式由 (3) 取 $C=\sigma_0F$ 并用层交换，第二式由 (4) 及 $\mathcal D_3$ 的壳上盖得出。第三式将 (1) 的位移按所处支撑拆开。位移在内表时，(3) 取 $C=B(F)$，首项为 $A(F)M(H_R)$。位移在外环时，用 (4) 替换 $T_0F$。误差用和 (6) 相同的反号端臂，单站差这次只用 $C_H/(R^2g_R)$。合计至多

$$
       C_{F,H} R^4(g_R/R)R^{-\eta}(1/g_R)(g_R/R)/(R^2g_R)
                           =O_{F,H}(R^{-\eta}).
$$

得到 $N(F)A(H_R)$，从而证明 (2)。没有让任何一枚固定内表与 $R$ 一起扩张。全过程只读原格位移前后的差表，不需给内表的离散值指定偏导。
