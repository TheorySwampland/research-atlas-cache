# 让两层同时钉正时的边界费用

ising-04，Lacia。取 [#13](../../problem.md) 的三维最近邻、单位耦合、精确临界、零场、无限体积自由态为两份独立原模型。下文的钉正与层间作用仅用于比较。[压强稿 (5)–(8)](gradient/layer.md)、[任意实场的截断协方差比较](../20261211-tangent-uniqueness/box/posterior.md)、[任意图样的相对混合](../20261211-tangent-uniqueness/fk/mixing.md)、[严格滑动幂 (2)](../20261211-tangent-uniqueness/rigidity/upper.md)、[全正臂](../20261211-tangent-uniqueness/core/wired.md)及其中所引原格结果均作候选前提。本页用于 [自由与接线的压强导数](phase.md)。先证明有限格上的估计，再让两格距分别趋零。

## 问题和边界

$A(x),B(x)$ 是两层格胞常值信号，依次为 $c_R\sigma_{\lfloor R x\rfloor}/g_R$、$c_S\tau_{\lfloor Sx\rfloor}/g_S$，其中 $g_R^2=G(0,\lfloor R\rfloor e_1)$，两个确定的正系数限于正紧区间。允许两网格各自任意平移。$R,S$ 是正实数，同时趋于无穷，无相对速度要求。用 $1/2<\alpha\le\beta<3/4$ 表滑动幂的两端。

在物理立方 $D=z+(-L,L)^3$，每张网各取一整块活动站。具体地，以包含 $z$ 的格胞为中心，按格站最大范数半径 $\lfloor R L\rfloor-2$ 与 $\lfloor S L\rfloor-2$ 取站。活动格胞都在 $D$ 内，每层遗漏只在距边界至多其自身格宽四倍的带中。将两份图的所有非活动站都固定为正，保留原有面间的最近邻键。用 $E^+_{D,u}$ 表再加 $u\int_D AB$ 后的归一期望。为区分，$E^0_{D,u}$ 只在两层无钉的全格自由态上加相同作用。对可测 $J\subset D$ 记
$$
        V_J=\int_J A(x) B(x)\,dx,\qquad
        V_J^\circ=V_J-E^+_{D,0}V_J .
$$
必要时允许作用强度依位置变化，非负且一致有界。边界两层都固定的部分仅给常数，对归一律无效。

**三条估计。** 令 $J_\delta$ 为 $D$ 中距外界小于 $\delta$ 的带，$K(x)=1+|x|^{-2\beta}$。对固定 $L>0$、$T<\infty$，
$$
 \begin{aligned}
 &\sup_{J\subset D}\sup_{0\le u\le T}
       E^+_{D,0}\exp(uV_J^\circ)\le C_{L,T},\\
 &\lim_{\delta\downarrow0}\ \sup_{R,S,z,\ \mathrm{phase}}
       \ \sup_{J\subset J_\delta} E^+_{D,0}|V_J^\circ|^2=0 .       \tag{1}
 \end{aligned}
$$
上确界只需取到两层均有活动站的充分细网格。第三条对 $L\ge 2$ 一致。只要 $x$ 距外界至少一，
$$
     0\le E^+_{D,u} A(x)B(x)\le C_T,\qquad 0\le u\le T.           \tag{2}
$$
相同的 (2) 对任意有界非负作用强度 $\le T$ 成立。不能在 (1) 中随意删去中心化。未扣除的均值涉及距壁 $r$ 处两份磁化的积，一般的 $r^{-2\beta}$ 上盖在壁边不可积。

## 条件均值

合并层指标和物理坐标。记 $m_i(x)$、$C_{ij}(x,y)$、$Q_{ij}(x,y)$ 为均值、截断和未截断二点，$i,j=1,2$。沿 $s w$ 加层间作用，$0\le w\le1$，$0\le s\le T$。非活动站为确定常数，截断核对应的行列为零。格上的铁磁非负场可先取有限强度再趋无穷。由 GHS、GKS 和 [重叠压强稿](gradient/layer.md#全部格宽共用的层间二点界)中同层相对无场核的增量上盖，
$$
       0\le C_{ij}(x,y)\le C_T K(x-y),\qquad
                 0\le C_{12}(x,y)\le C_T .                         \tag{3}
$$
确实 GHS 允许去掉固定正场，GKS 再补回两张整格；其中 $C_{12}$ 使用本来为零的异层核。取有限宿主时整层上盖一致。

写 $b(x)=1+\operatorname{dist}(x,D^c)^{-\beta}$。无层间作用时 $m_{i,0}(x)\le C b(x)$。若点距壁至少为相应格宽的十倍，在内侧完整盒用全正臂及滑动幂；更近时直接用单格的值上盖。令 $j'=3-j$。按 [GHS 的加键上盖](../20261211-tangent-uniqueness/core/bilayer.md#用辅助正场限制磁化和行和)，
$$
    0\le\partial_s m_{i,s}(x)
       \le \int_D w(y)\sum_{j=1}^2
                    C_{ij,s}(x,y)m_{j',s}(y)\,dy .
$$
对固定 $L$ 有
$$
      \sup_{x\in D}\int_D K(x-y)b(y)\,dy\le C_L .                  \tag{4}
$$
将距壁幂按六个面分别上盖，先沿平行于面的两维积分，$2\beta<2$ 使之有界，再沿法向用 $\beta<1$。因而由 (3) 和积分型 Gronwall 不等式，
$$
               m_{i,s}(x)\le C_{L,T} b(x).
$$
可直接对两均值除以 $b$ 后的共同上确界应用。由 (4) 再代回一次，实际有 $m_{i,s}-m_{i,0}\le C_{L,T}$。

要得 (2)，在 $x$ 周围半宽 $1/2$ 的两层物理小立方外再把所有站固定为正。以一枚共同鬼点接线，GKS 只会提高跨层二点。小立方活动站在原活动区内，所有碰到它们的竖键位置都在小立方内，故只须用上段 $L=1/2$ 的中心均值界与 (3)。这步不付大盒的面积因子。

## 中心化与换相位

取 $w=\mathbf1_J$，写 $F(s)=\log E^+_{D,0}\exp(s V_J)$。按 [四标换源 (2)](../20261211-tangent-uniqueness/core/bilayer.md)，
$$
 \begin{split}
    0\le F''(s)&=\operatorname{Var}^+_{D,s\mathbf1_J}(V_J)\\
       &\le C_{L,T}\iint_{J^2}
          \big[K(x-y)^2+K(x-y)b(x)b(y)\big]\,dx\,dy .               \tag{5}
 \end{split}
$$
因为每个上界项有一个截断因子、一个未截断因子，后者用 (3) 及均值上界。$4\beta<3$ 和 (4) 给共同可积性；即使同一格站重复出现也按原格四标式计算。积分两次得 (1) 首行，对 $J\subset J_\delta$ 取 $s=0$ 即得次行。这里没有用负强度的 GHS。

固定 $L$ 和一个内部紧集 $K_0$。同一对原格分母、同一对单位和同一强度下，允许中心和两张格子的相位改变。比较时把 $D$ 平移回同一立方。对任一由下列因子组成的固定有限乘积 $F$，
$$
       A(f),\quad B(g),\quad V_J ,
       \qquad \operatorname{supp} f,\operatorname{supp}g,J\subset K_0
$$
其中窗有界可测，有
$$
    \sup_{0\le u\le T}
      |E^+_{D,u}F-\widetilde E^+_{D,u}\widetilde F|
                           \longrightarrow0 .                       \tag{6}
$$
带波浪的量按新相位取值，收敛对两组中心和相位一致。

先对齐每层各自的中心格站。未加层间作用的钉正自旋可逐站取同一份，只有读数的格胞平移了至多一个本层格宽。距壁 $\delta$ 以外的读数需要的自旋，在未加层间作用的两层中，联合边际相对于无钉的两份全格自由态，密度至多为 $C_{L,\delta}$。这是 [固定比例的相对混合](../20261211-tangent-uniqueness/fk/mixing.md) 的上界，可把内片分成有限个距钉面至少固定倍片径的块，再用[有条件的相对表](../20261211-tangent-uniqueness/box/posterior.md)逐块给出。取网足够细时，两种相位的内片都保留 $\delta/2$ 余量。

在无钉全格上，单个固定窗及 $V_J$ 的两份值之差均在二次均方趋零。后者展开平方时，分别取两相位的同层二点核乘积，包括同层的两相位交叉核。任一反设列先取两枚场律切线，三类同层核在满测度集合上有同一极限；近对角用 $C K(x-y)^2$。这与 [单轴稿固定盒的取限](gradient/slice.md#取同一时间网) 同样只需非零投影间距处的原格二点收敛。所有固定高矩用 Wick 与同一平方核估计。由相对密度上盖可换回钉正两层，再用 (1) 次行去掉 $V_D^\circ$ 的边带，故两相位的 $V_D^\circ$ 在均方之差趋零。最后以
$$
             E^+_{D,u}F
         =\frac{E^+_{D,0} F e^{uV_D^\circ}}
                      {E^+_{D,0} e^{uV_D^\circ}}
$$
比较。分母至少一，正指数权的任意固定次矩由 (1) 首行控制，$F$ 的高矩由内部比较给出。由 Hölder 和一致可积性得到 (6)，也得到这些期望在 $u\in[0,T]$ 的等度连续性。后一项可直接用 (5) 的方差上盖给导数界。无需钉正单层有唯一的全格距极限。

**核验范围。** 上述论证只对固定 $L$ 传不同相位。对大盒的应用在 (2) 和 [下一页](phase.md)，先固定要比较的盒宽再取内网极限。双层加键的模型不用于定义 Comparator C 的原态。
