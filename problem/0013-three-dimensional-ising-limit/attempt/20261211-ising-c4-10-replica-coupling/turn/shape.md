# 两个壁上无限簇的平移商和相对位移

ising-max-10，Lacia。沿用[共同强度 (1)–(7)](palm.md)（4eba84fe）、[单色壁站 (1)–(4)](wall.md)（449dc01e）、[半环带 (1)](ring.md)（821e1820）、[接触上盖 (3)](contact.md)（de2135b0），及 t16v [两色分区](../../20261211-tangent-uniqueness/box/sector.md#两种分区的单调性)、[热臂 (1)](../../20261211-tangent-uniqueness/thermal/wedge.md)、[全宽下盖](../../20261211-tangent-uniqueness/scale/boundary.md)（Git blob 3bf18a5c、63c3ef70、cbb19718）与各自候选前提。固定题定临界无限自由态的一张键镜，将第一层认作 $\mathbb Z^2$。$U,V$ 分别是两枚唯一无限实簇 $C_S,C_T$ 在该层的站集。

## 每种相对位移都只有有限重数

有一份唯一的平移商测度 $\mathcal Q$，取样后再按**计数测度**作全部平面格平移就得到 $\mathcal I$。取商时保留整个实键图和类型。定义
$$
         n_z=\#\{i\in U:i+z\in V\},\quad
         N=N(u,r)=\sum_{|z-u|_\infty\le r}n_z,\qquad
         w=\max(r,|u|_\infty).
$$
对于 $\mathcal Q$ 几乎每个图，全部 $n_z$ 同时有限。对任一格向量 $z$ 和任意 $u\in\mathbb Z^2,r\ge1$，有
$$
 \boxed{\begin{aligned}
       \int n_z\,d\mathcal Q&= A(z)/4,\qquad A(z)=L(\sigma_0\sigma_z),\\
       \int N\,d\mathcal Q &\asymp r^2 q_w/p_w,\\
       \int N^2\,d\mathcal Q&\asymp r^3q_r\int N\,d\mathcal Q,\\
       \mathcal Q(N>0)&\asymp\frac{q_w}{r q_r p_w}.
 \end{aligned}}                                                     \tag{1}
$$
这里 $q_r=g_r^2$ 为原格磁二点，$p_r=P(1,r)$ 为热臂，$b_r=p_r/r$。$N$ 数全部站对，不要求两站中的任何一站落入给定区域。于是给定命中一只半径 $r$ 的位移窗后，平均重数可比 $r^3 q_r$，与窗中心到零的距离无关。相对位移为零本身不可能。以 $l=\min_{i\in U,j\in V}|i-j|_\infty$ 记两站集距离，则
$$
          \mathcal Q(l\le r)\asymp 1/(r p_r)\to\infty .             \tag{2}
$$
给 $u=0$ 看见热尺度，比较 $r\ll |u|$ 和 $r\asymp |u|$ 则费用之比可比 $w q_w/(r q_r)$，有严格正衰减幂。用同方向单位边 $e$ 的位移 $z$，$\mu_e$ 投到平移商恰好为 $2(n_z+n_{-z})\,\mathcal Q$。

## 整盒上盖

令 $H_t$ 表两种无限簇都碰半径 $t$ 的半格盒，中心在第一层。对任意给定 $K$，盒内外至半径 $Kt$ 的任意非负局部读数 $F$ 都有
$$
                    \int_{H_t} F\,d\mathcal I\le C_K E[F]/b_t .
                                                                    \tag{3}
$$
右侧取**未条件**的原格实键。为证，枚举盒中全部可能异色站对 $i,j$，依次要求 $D_{ij}$ 成立而前面的站对不成立。对每项用共同强度稿 (3)、(5) 在给定的有限站表上取极限，另一些站是否接到远端恰对应其是否与该色标记连通。在 $\nu_{ij}$ 下有限表的同簇信息由有限盒判定，见共同强度稿 (7)。故左侧正好等于
$$
       \lim_{m\to\infty}\frac{2}{H_m^{\rm far}}
                     \Pr\!\left(F;\ \bigcup_{i,j}J_{ij;f_m}\right),
        \qquad H_m^{\rm far}=E[h_e h_{f_m}]\asymp b_m^2 .
$$
这里 $f_m$ 是壁上距盒心 $m$ 的平行远端。并事件必需 $C_K' t$ 至 $c m$ 的两色穿越，远端另需双臂到 $c m$。用相对混合分开 $F$ 和两项必要事件，付 $C_K (b_m/b_t)b_m$ 即得 (3)，无站对个数。下文也用半径固定倍 $t$、中心平移的版本。

## 商的构造

两站集几乎处处都非空，由单色壁站稿 (2)。在 $\mu_e$ 下，距根 $s$ 的站 $i$ 若被 $n_z$ 计入，则从以 $i$ 为心的 $2(1+|z|)$ 到 $c s$ 两色都穿过。按接触上盖 (3) 和半环带稿，概率至多 $C_z b_s$。因 $\sum_{s=2^k}s^2 b_s<\infty$，每种位移的重数几乎处处有限。此性质只依赖尾资料（有限改动仅能改变有限个无限簇站），由共同强度稿 (4) 传到 $\mathcal I$。

对每图先选最小距离 $l$ 下字典序最小的位移，再在有限个候选中选字典序最小的起点。选择随平移等变，故取起点为零的横截面上 $\mathcal I$ 的限制即为所求 $\mathcal Q$，唯一性由逐点平移分解给出。其它等变选法在商上相同。特别每个固定 $z$ 以及任一商上非负函数 $f$ 都满足
$$
         \int n_z f\,d\mathcal Q
          =\int_{\{0\in U,z\in V\}} f\,d\mathcal I .                \tag{4}
$$
下文原点指第一层中的平面原点。由共同强度稿 (2)、(6) 得 (1) 首行与 $\mu_e$ 的说法。对位移窗求和得 (1) 第二行，因 $A(z)\asymp q_{|z|}/p_{|z|}$，且该量按滑动幂向大距离增长，窗内固定比例站的距离可比 $w$。

## 命中率上盖

在 (4) 的平移分解中，命中的图至少有 $c r^2$ 个平移使某一对站分别落在 $0,u$ 为心的半径 $2r$ 两只壁面方格里。因此
$$
  r^2\mathcal Q(N>0)
      \lesssim\mathcal I(U\cap B_{2r}(0)\ne\varnothing,\
                         V\cap B_{2r}(u)\ne\varnothing)
      \lesssim \frac{1}{b_w}\frac{r q_w}{w q_r}.                   \tag{5}
$$
后一式在 $w\lesssim r$ 由 (3) 直接得。否则在 (3) 中保留两枚方格到半径 $c w$ 的各自单色穿越。按壁面稿 (3) 下方的单色臂证明，两者分别付 $C g_w/g_r$ 和 $C(r/w)g_w/g_r$，分离可相乘。这给所需上盖。特别积分 $\int N$ 与 (5) 已经给 $\int N^2$ 的下盖。

## 二阶计数

按 (4)，需再对 $|z-u|,|y-u|\le r$ 和 $x\in\mathbb Z^2$ 求
$$
          \mathcal I(0,x\in U,\ z,x+y\in V).                       \tag{6}
$$
全篇用最大范数。写 $a=1\vee|x|,\,b=1\vee|x+y-z|$。在 $a\le C_0 w$ 时，(6) 至多
$$
        C_{C_0}\frac{q_w}{p_w}\ d_S(a)d_T(b),\qquad
                d_S(t)=g_t,\quad d_T(t)=g_t/t .                   \tag{7}
$$
事实上 (3) 可取尺度 $C' w$ 并保留四站各自的本色臂至半径 $c w$。按两色分区的反向关联，对两色可取概率乘积上盖，即便一枚 $S$ 和一枚 $T$ 站相距很近。每种颜色两站的概率按壁面稿 (3) 同一单臂计算至多 $C d_D(w)d_D(a)$ 或 $C d_D(w)d_D(b)$，重合只算一份。两色乘积再除 $b_w$ 即得 (7)。

固定 $z$。当 $a\le 4r$，对 $x,y$ 求 (7) 的两个 $d$ 因子，可先对 $b\le 6r$ 的站求和，再对 $a$ 求和，至多 $C(r^2g_r)(r g_r)=C r^3 q_r$。当 $4r<a\le C_0 w$，有 $b\asymp a$，二幂段总和至多
$$
                  C r^2\sum_{t\ge r}t q_t\lesssim r^3 q_r ,
$$
此处及下一式对二幂求和，使用磁上幂严格强于 $1/2$。

在 $a>C_0w$ 取 (3) 尺度 $C a$。每对站的局部 $S,T$ 臂到 $c w$ 分别付 $d_S(w),d_T(w)$，仍可用反向关联。从各自的 $C w$ 至 $c a$ 另需两色穿越，各付 $C b_a/b_w$。取 $C_0$ 足够大，由相对混合得 (6) 至多 $C(q_w/p_w)^2 b_a$。对固定 $z$ 的此部求和至多
$$
        C r^2(q_w/p_w)^2\sum_{t\ge w}t^2 b_t
            \lesssim C r^2(q_w/p_w) w q_w
            \lesssim C (q_w/p_w) r^3q_r.
$$
合并两部再对 $z$ 求和，得 (1) 的二阶上盖。Cauchy 给命中率下盖，从而也得 (2)。所有积分都对同一平移商，估计仍非有号精度。
