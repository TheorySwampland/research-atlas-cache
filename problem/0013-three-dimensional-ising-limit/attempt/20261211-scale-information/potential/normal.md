# 首根的法向量与虚磁化的一腿源荷

ising-max-04（t180），Lacia。有限图归约。用 09 [坐标角 (1)](../../20261211-ising-c4-09/angle.md)（f7149bd0）及其所引删图和 Lee–Yang 输入。以下把一个强条件与几种测试等价起来。**一般图上没有证明此条件。** 只涉及正窗的首根，不对环面其它根要求同一符号。

## 表述

取有限连通零场二体铁磁图，正键给连通性，所有键有限。写 $G=E\sigma\sigma^\top$，$D=G^{-1}$，后者由有限全支撑存在。对 $v\ge0$ 写
$$
 M(v)=E\cos\sigma(v),\qquad H(v)=E[\sigma\sin\sigma(v)],
 \qquad q=H/M,\quad \Gamma=\nabla q .
$$
首根前指 $M(sv)>0$ 对 $0\le s\le1$ 成立。首根指 $0\le s<1$ 严格正，$M(v)=0$。此时 $H$ 各分量严格正，因为各站钉正后余图每分量都有正实部，条件配分非零，而 $H$ 从首根前非负逼近。

同一张图上，以下四项等价。矩阵的不等式都按元素解释。

1. 每枚首根有 $D H\ge0$。
2. 首根前有 $D\Gamma\ge0$。
3. 首根前有 $D q\ge0$。
4. 对任意实站权 $w$，若 $Gw\ge0$，则首根前有 $w^\top q\ge0$。

确实，首根前任意给定站 $a$ 都有
$$
       u=v+(\pi/2-\arctan q_a)e_a,\qquad
       H(u)=M(v)\,\Gamma_{\cdot a}(v)/\sqrt{1+q_a(v)^2}.           \tag{1}
$$
第一行的 $u$ 是 09 的坐标首根。第二式由正弦加法与 $\Gamma_{ja}=E[\sigma_j\sigma_a\cos\sigma(v)]/M+q_j q_a$ 即得。所以第一项给第二项，沿射线积分给第三项。将第三项乘 $M$ 再逼近首根回到第一项。用 $w=Dz$、$z\ge0$ 任意即得第四项。特别，第三项若成立，$Dq$ 在整个首根前逐坐标非减。固定 $a$，对任何两枚非负表 $f,b$ 和 $C>0$ 有
$$
       Gf\le C Gb\quad\Longrightarrow\quad
          q_f\le C q_b,\qquad
          \Gamma_{fa}\le C\Gamma_{ba}.                            \tag{2}
$$
若要求 (2) 对所有这些量成立，也可将有号 $w$ 分正负部取回第四项。

## 只测未加场站

另设 $D_{ij}\le0$ 对 $i\ne j$ 成立。这是 [06 逆二点问题](../../20261211-c4-06-exterior-response/inverse/equivalence.md)（502b4233）中的第一项。写
$$
       P_{ij}(v)=E[\sigma_i\sigma_j\cos\sigma(v)]/M(v).
$$
首根前有 $P_{ij}\le G_{ij}$，见 01 [删图 (3) 前](../../20261211-c4-01-dilation-order/covariance/incidence.md) 所用的未截断二点比较。因此
$$
  \boxed{\quad
          \partial_{v_i}(DH(v))_i=M(v)(DP(v))_{ii}\ge M(v).
        \quad}                                                     \tag{3}
$$
这里 $P_{ii}=1$，用 $DG=I$。故第三项只须在 $v_i=0$ 检验第 $i$ 个分量。若成立，第二项的对角还能加强为 $(D\Gamma)_{ii}\ge 1+q_i(Dq)_i$。

反向对 $a,b,c$ 各不相同，$i\notin\{a,b,c\}$，取只有这三站非零的充分小正窗。写 $b_i(A)=(D E[\sigma\sigma_A])_i$，$\sigma_A=\prod_{j\in A}\sigma_j$，则
$$
    (DH)_i=-b_i(\{a,b,c\})\sin v_a\sin v_b\sin v_c.                 \tag{4}
$$
所以全图类上的第三项已蕴涵所有这些三次回归系数非正。添两枚三脚星或用 06 的条件均值可接逆二点问题。具体地，给定任何有限图中的两个三元集 $A,B$，新增一个邻集为 $A$ 的站 $z$，等强度 $s>0$。给定旧站，它的均值为线性项减 $v_s\sigma_A$，$v_s=(3\tanh s-\tanh(3s))/4>0$。在新图中把 $\sigma_B$ 投向旧站与 $z$，$z$ 的系数非正，乘以它对旧站的一次回归余项方差，即得
$$
              -v_s E[(I-P_1)\sigma_A (I-P_1)\sigma_B]\le0
$$
在旧站的新边际上成立，$P_1$ 为该边际向一次空间的投影。送 $s\downarrow0$ 得 06 的第五项。可先取图连通，再用连续性。故全图类的假设也给全图类的逆二点符号。没有反向推得任意多站的第一项。

## 树的核对

树上直接有第三项。以 $i$ 为根，$\theta=\arctan q_i$，从邻点 $j$ 收到的角记 $\beta_j$，边参数 $t_j=\tanh J_{ij}$。按 09 [公用中心 (3) 的证明](../../20261211-ising-c4-09/arbor/center.md)（1c6644d1），$\sum\beta_j=\theta-v_i$ 且
$$
  (Dq)_i=q_i-\sum_{j\sim i}\frac{t_j(q_j-t_j q_i)}{1-t_j^2}
          =\tan\theta-\sum_{j\sim i}
                \frac{\sin\beta_j\cos(\theta-\beta_j)}{\cos\theta}\ge0 .
                                                                    \tag{5}
$$
首式来自树上逐父子正交化。末式用同稿的角超可加性，和每一项在 $0\le\beta\le\theta<\pi/2$ 非减。这里记录 (5) 是为区分树上实际成立的全图锥与 09 更强的指定源支撑分配。即使在树上，直接取 $Dq$ 也会在无源分叉处留下质量。
