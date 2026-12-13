# 扭率一附近任意有限秩点场的零面型

ising-max-03，Lacia。题定临界三维模型任一实际切线，记光坐标 $2du\,dv-dy^2$，正平移生成元 $a,b$，物理能量 $D=(a+b)/\sqrt2$。采用 02 [点场 (1)–(3)][field]（Git blob `44336b69483a`）、[点源 (1)–(2)][source]、[临界取商 (1)–(2)][quotient]及 t16y [相邻片 (1)][tile]（`b004ca85de63`）的候选上游。沿用 02 [零面应力 (2)–(3)][slab]（`bcd9dd92a18e`）的两槽思路。以下不假设伸缩协变。

## 能带

取中心化实 Hermitian 协变无迹对称张量场 $V$，秩 $j\ge1$ 固定，增长阶 $d=j+\tau$，$1/2<\tau<3/2$。允许赝张量。要求点场稿的局域闭包与物理图界，也就是 t16y 相邻片稿的点型前提。写
$$
  W=V(\partial_v,\ldots,\partial_v),\quad
  W_0(f)=\int f(v,y)W(0,v,y)\,dv\,dy,\qquad
                     P_{A,B}=\mathbf1_{\{a\le A,\ b\le B\}} .
$$
在固定能带间用光滑的点型矩阵元，$f$ 取紧支光滑窗，或 Schwartz 窗。对每个 $\epsilon>0$ 有固定 $m$ 和有限阶半范数 $\mathcal P$ 使
$$
       \boxed{\quad
       \|P_{A,B} W_0(f) P_{A,B}\|
        \le C_\epsilon (1+B)^m A^{\tau/2-1/4+\epsilon}
                                          \mathcal P(f) ,
                              \qquad A,B\ge1 .\quad}                \tag{1}
$$
特别 $\tau=1$ 时，无论相邻或分离 $a$ 带，都只付 $A^{1/4+\epsilon}$。若内部点源有取商稿 (2) 的上盖且有相应的有限静止角支撑，在 $j\ge2$ 的张量表示中也得同一结论。确实按该稿逐带相减，原源增长至多 $C\sqrt{1+t}(1+\log(1+t))$，可先增 $\tau$ 任意小量。此处的 $m$ 可依赖固定 $j$，不声称随秩一致。

证明 (1)。先设 $f$ 支在单位盒，平移任意。用纵推进参数 $h=A^{-1/2}$ 和长度单位 $h$，得到
$$
       u'=A u,\quad v'=v,\quad y'=\sqrt A\,y,\qquad
       a'=a/A,\quad b'=b,\quad k'=k/\sqrt A .
$$
最高分量在推进时乘 $h^j$，长度单位改为 $h$ 时提出 $h^{-d}$，横积分另乘 $h$。故只需在新单位估计带 $a'\le1,b'\le B$ 上的
$$
       A^{(\tau-1)/2}\int f(v',h y')W_h(0,v',y')\,dv'\,dy' ,
                   \qquad W_h(x)=h^d W(hx) .                       \tag{2}
$$
应用相邻片稿之前，法向零面可换为**固定**光滑紧窗 $\lambda(u')$。取实概率窗，Fourier 变换在 $[-2,2]$ 上模不低于 $1/2$。乘 $\widehat\lambda$ 的倒数并截到稍大于 $[-1,1]$ 的光滑平台，其逆 Fourier 核一次可积。在已压缩的带间沿法向作相应的平移共轭平均，即从厚窗恢复 (2)，因为两槽 $a'$ 之差在平台上。费用仅为固定常数。

把 $y'$ 轴以固定宽度分片，$N\le C\sqrt A$，各片在同一时间的固定大小菱形里，中心数在半径 $s\ge1$ 的方片中至多 $Cs$。统一有限阶光滑界由 $f$ 给出。固定几何常数可通过整体常数倍换单位消去，或令原 $v$ 窗小块化后取法向窗和横小片足够小。这里 $h\sqrt N$ 有界。取
$$
              E=4(1+B)A^\delta
$$
使 $N\le C E^{1/(2\delta)}$。相邻片稿 (1) 取其任一固定小的正损失，例如 $1/4$，给**提取系数前**各片之和在带上的上盖
$$
                   C E^{1/4}(\sqrt{NE}+E+E^{d-2}).
$$
先实窗按对角取上确界，再复化。取 $\delta$ 足够小，吸收 $B$ 的固定幂，即至多 $C_\epsilon (1+B)^m A^{1/4+\epsilon}$。代 (2) 得 (1)。此处把相邻片稿中的能带人为放宽至 $A^\delta$ 倍，只用其中心数允许为能带的任意**固定**幂。单位盒估计按平移一致，故一般 Schwartz 窗分盒求和即可。

## 型域

取 $\tau/2-1/4<s<1/2$，$m'$ 足够大。则
$$
       \mathcal D_s=\operatorname{Dom}\big((1+D)^s(1+b)^{m'}\big),
       \qquad W_0(f):\mathcal D_s\longrightarrow\mathcal D_s^*
                                  \quad\text{连续}.                 \tag{3}
$$
分两槽的 $1+a,1+b$ 二幂带。选 (1) 中 $\epsilon$ 使指数低于 $s$，按两槽上端最大值估计，每一槽用给定图权后绝对可和。对光滑时空窗可先逐 $u$ 用 (3) 积分，在有限能带相合，稠密性给出与原时空涂抹同一型。若一槽属于原算子或伴随的域及此图域，另一槽先取普通能量光滑再截断逼近，配对亦为原作用。特别一侧窄法向窗撤至零时收敛按每对图域向量成立，因平移在图上强连续。

设 $H_g=b\int g(Y+x)\mu(dx)$ 为真实光向剖面荷，$g$ 实光滑有界，各阶导数有界。由 02 零面应力稿的图估计，$e^{itH_g}$ 双向保该图，范数对 $t$ 至多多项式。也可直接在半阶图上用 $\Gamma_a(H_g)=H_{|g'|^2}/2$，与 $b$ 强对易后插值。普通平移各阶光滑的有界元及其伴随保图，由整数图上交换子再插值即可。对紧支模糊窗与负 $u$ 或正 $u$ 的磨光均适用。

[field]: ../../20261211-ising-c4-02-entropy/beam/field.md
[source]: ../../20261211-ising-c4-02-entropy/vertex/source.md
[quotient]: ../../20261211-ising-c4-02-entropy/track/quotient.md
[tile]: ../../20261211-scale-rigidity/mirror/tile.md
[slab]: ../../20261211-ising-c4-02-entropy/infinite/slab.md

