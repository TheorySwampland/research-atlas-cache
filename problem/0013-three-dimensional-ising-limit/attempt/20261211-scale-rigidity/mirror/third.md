# 三阶光线的图阶收益

用[图阶稿](order.md)的实际切线和局域点型前提，外加[平面观测 (1)–(4)](observe.md)及其上游候选。以下不用壁臂幂与磁幂之间的任何定量关系。

## 涂抹后的能量上盖

<!-- dag
id: mirror-third-energy
claim: 在实际磁切线上，局域真菱形 Hermitian 点型若有统一的 d 次短距能带上界，d 大于三，则单位尺度光滑涂抹的能量图阶可降至每个严格大于 d 减去 5d 除以 3(d+1) 的阶。只需各短距尺度重标后的点型在大能带上有 d 次上盖，且阻尼真空向量在一到原长度间有某个严格大于三的衰减幂。特别任意秩三低量纲真张量满足光线充分条件。
use: [mirror-radial-sandwich, mirror-two-radius-recompression, mirror-operator-iteration, mirror-spin-light]
-->

取[图阶 (1)](order.md#设定和结论)的记号和同样前提，$d>3$，则该图阶上盖在
$$
                 \boxed{\qquad a>d-\frac{5d}{3(d+1)} \qquad}       \tag{1}
$$
成立。下证只用每个短距单位 $h\le1$ 上的大能带点型界 $L^d$，$L\ge1$，以及对某一固定 $q>3$ 的
$$
            \|e^{-tD_h} V_h(f)\Omega\|\le C t^{-q},
                                   \qquad 1\le t\le C_0/h .         \tag{2}
$$
(2) 在原前提下取 $q=d$，见[图阶稿 (3) 的半平面上盖](order.md#真空投影和有界截断)。此外在缩小一枚小窗时需 $V_h(\rho\,\cdot)$ 是 $V_{h\rho}$ 的常数倍，倍数绝对值至多 $C\rho^{-d}$。这容许非纯幂的重标。所有常数可依赖固定小菱形和有限阶测试半范数。

## 二维阵列的交叉项

沿用[图阶 (2)](order.md#二维阵列)的阵列、$L,N,R=(N/L)^{1/3}\ge1$ 与 $z$。每枚为单位方片内有界自伴局域元 $A_j$。本节条件是
$$
    \|A_j\|\le C R,\qquad
    \|A_j\Omega\|\le C,\qquad
    \|P_{j,t} A_j\Omega\|+\|e^{-tD} A_j\Omega\|
                   \le C t^{-q}\qquad (2\le t\le R),\qquad q>3 .
$$
则有候选
$$
       \sum_j |\langle z,A_j z\rangle|
                        \le C' N R^{-3/2} .                          \tag{3}
$$
大致上，两个外投影的较大半径用壁臂，较小半径则用外球。

具体地仍按二幂层 $1\le r\le s\lesssim R$ 分解两端，同一项由 $C L (rs)^{3/2}$ 乘压缩范数支付，见[原阵列证明](order.md#二维阵列)。对 $r=1$，单侧界给 $C(1+R s^{-1})$，求和只付 $C L R^{3/2}$，$r=s=1$ 也可并入。对 $2\le r\le s$，由[两半径 (1)](sandwich.md#两个半径)把壁臂幂放弱到一，以及[平面观测 (3)](observe.md#回到有界算子)，压缩范数至多
$$
    C\min\{r^{-q}+s^{-1}+R s^{-2},\ R r^{-q}\}
             \le C'\left[r^{-q}+R\min(s^{-2},r^{-q})\right].
$$
第一项两层求和只付 $C L R^{3/2}$。第二项中对 $r$ 在 $s^{2/q}$ 两边分别求和，
$$
     \sum_{2\le r\le s} r^{3/2}\min(s^{-2},r^{-q})
                           \lesssim s^{-2+3/q}.
$$
故第二项费用至多 $C L R\sum_{s\le R}s^{-1/2+3/q}\lesssim L R^{3/2}$，因为 $q>3$，皆为二幂和。交换两侧相同，得 (3)。

## 一次换尺度

按[图阶稿 (4)–(5)](order.md#一步改进)先用初始图阶 $d$，带宽仍记 $L$，换尺度取
$$
          b=\frac{d+1/3}{d+1},\quad \rho=L^{-b},
   \quad L_1=L\rho,\quad N\asymp \rho^{-2},\quad
          R=(N/L_1)^{1/3}\asymp L^{b-1/3}=L_1^d .
$$
每枚实光滑小片按 $h\rho$ 作单位取极分解截断及其自伴化，截断高度 $L_1^{d+\epsilon}$。如[图阶 (4)](order.md#真空投影和有界截断)，在输入能带 $L_1$ 上的尾可付任意逆幂。对真空的两项衰减上盖分别由 (2) 及其圆内反射估计得来，截断误差亦能吸收，因为 $Rh\rho\le C_0$ 且 $R$ 只是 $L_1$ 的固定幂。把截断元除以 $L_1^\epsilon$ 就满足 (3) 的全部前提。乘回并按原稿对时间层求和，即得
$$
   \|\Pi_h(L)V_h(f)\Pi_h(L)\|
     \lesssim L_1^\epsilon \rho^{-d}R^{-3/2}
     \lesssim L^{d-5d/(3(d+1))+\epsilon}.
$$
这里 $bd-\tfrac32(b-\tfrac13)=d-\tfrac{5d}{3(d+1)}$。远隔能带的分部、图阶求和与[原稿末段](order.md#一步改进)一致。故得 (1)。

## 三阶也可降

<!-- dag
id: mirror-third-lowering
claim: 在原光向原函数及最高静止自旋降阶的前提下，只要 j 至少为三、二分之一小于 β 小于四分之三且 d 等于 j 加 β，便可无额外图阶假设降至二阶，逐次保留全点型的同型局域性和低一阶的能带上盖。
use: [mirror-third-energy, mirror-helicity-lowering]
-->

当 $d>3$ 时 $\frac{5d}{3(d+1)}>5/4$。因此可在[光线稿 (1)](ray.md#一个足够的图阶)取 $a=d-5/4$。对所有 $j\ge3$ 甚至同取 $k=6$ 即可，
$$
  6(\beta-1/2)<3/2\le j-3/2,\qquad
  6(1-\beta)>3/2>3/4+\beta=2-j+a .
$$
于是[光向原函数](primitive.md)与[最高静止自旋](lower.md)的候选证明给出
$$
       V=\operatorname{STF}\nabla^{j-2} Y_2,\qquad
       \|\Pi(L)Y_2(0)\Pi(L)\|\lesssim L^{2+\beta},\qquad L\ge1.
                                                                     \tag{4}
$$
这里 $V$ 仍须是中心化、Poincaré 协变、允许统一空间赝符号的自旋 $j$ 真局域 Hermitian 无迹对称张量，适用实际纯磁切线，未去掉[原函数稿](primitive.md)和[降阶稿](lower.md)关于磁场生成、无零质量扇区等依赖。没有声称任意二阶场都源于磁场。

更细时可用 $g(h)=\sqrt{K_X(h)}$ 且 $g(1)=1$。假设点型在 $\Pi(L)$ 中有 $C L^{j+\delta}g(1/L)$ 上盖，$\delta\ge0$，磁滑动幂为 $1/2<\alpha\le\beta_X<3/4$ 且 $\beta=\beta_X+\delta<3/4$。则用 $V_h=h^{j+\delta} V(h\,\cdot)/g(h)$，大能带上盖为 $L^{j+\beta}$，(2) 可取 $q=j+\delta+\alpha>3$，因换至 $ht$ 单位时只花 $t^{-j-\delta}g(ht)/g(h)$，若 $ht$ 略过一则取长度一。此重标在光线稿的横向分片前因子中只使 $r^{-d}$ 换成不超过 $C r^{-d}$ 的量。整线估计对 $h$ 一致，按原函数 (2) 换元 $h=1/L$ 读回时，降阶的上盖是 $C L^{j-1+\delta}g(1/L)$。迭代后 (4) 的上盖可取 $C L^{2+\delta}g(1/L)$。这是为了在二阶磁秩的严格余项可用时，避免用磁幂的上下包络相减。
