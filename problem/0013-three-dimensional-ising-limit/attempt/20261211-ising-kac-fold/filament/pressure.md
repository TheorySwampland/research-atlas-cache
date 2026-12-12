# 直线的非解析压强和两端费用

本页用三维最近邻临界零场自由态。$G(n)=E\sigma_0\sigma_{ne_1}$，$g_n=\sqrt{G(n)}$，取[严格滑动幂][power] $1/2<\alpha\le\beta<3/4$，$u_R\asymp1/g_R$ 是[高斯探针规范][mesh]。特别
$$
                 \chi_\parallel=1+2\sum_{n\ge1} G(n)<\infty .
$$
引用 t16v 的[线源扣方差 (1)–(3)][defect]（本机版本 176765b9）、[任意图样混合 (4)][mix]和本端[弱场下盖 (2)](../weak.md)。本页的新增部分是扣除同一原格线磁化率后的无限长度极限、端部的逐尺度双边界及谱表示。均为候选推导，不要求切线唯一。

## 两个标量

只在坐标轴的一段上施加常场 $h\in\mathbb R$。置
$$
 \begin{gathered}
   P_n(h)=\log E\exp\left(h\sum_{i=1}^n\sigma_{ie_1}\right),\qquad
   p(h)=\lim_{n\to\infty}P_n(h)/n,\qquad
   D(h)=\chi_\parallel h^2/2-p(h),\\
   S_n(h)=n p(h)-P_n(h),\qquad P_0=S_0=0 .
 \end{gathered}
$$
令 $X$ 是任何一枚实际体切线，$K_X(r)$ 为其分离二点，$g_X(r)=\sqrt{K_X(r)}$。沿给出 $X$ 的任意列，$h=t u_R/R$，$n=\lfloor LR\rfloor$。有连续极限
$$
    \boxed{\qquad R D(h)\longrightarrow \Pi_X(t),\qquad
                   S_n(h)\longrightarrow B_X(t,L).\qquad}           \tag{1}
$$
只在这里取 $L>0$，$t$ 任意实。给定 $v=|t| L g_X(L)$，有一致双边界
$$
 \begin{aligned}
     B_X(t,L)&\asymp\log(1+v^2),\\
   L\partial_L B_X(t,L)&\asymp\min(v^2,1),\\
   \Pi_X(t)&\asymp1 &&(|t|=1).
 \end{aligned}                                                     \tag{2}
$$
$B_X(t,0)=0$，$e^{-B_X(t,L)}$ 是 $L$ 的概率 Laplace 变换，$t\ne0$ 时没有零原子。该压强和端部量是线插入的读数。它们没有用沿直线的磁场随机变量。

## 固定长度和无限长度

由翻号以下取 $h\ge0$。FKG 给 $P_n$ 超可加，GHS 给 $P_n\le h^2\operatorname{Var}(\sum_{i=1}^n\sigma_{ie_1})/2$，故 $p$ 存在，$D,S_n$ 非负。写
$$
      V_n=n\chi_\parallel-\operatorname{Var}
                     \left(\sum_{i=1}^n\sigma_{ie_1}\right)
                =2\sum_{j\ge1}\min(n,j)G(j)\asymp n^2 g_n^2 .
$$
对两相邻段，正场下的混合压强增量至多是零场协方差乘剂量平方，由 GHS。故半方差项减 $P_n$ 超可加，得到
$$
  0\le S_n(h)\le h^2 V_n/2,\qquad
     \frac{h^2}{2}\operatorname{Var}
            \left(\sum_{i=1}^n\sigma_{ie_1}\right)-P_n(h)
                                               \le n D(h).         \tag{3}
$$
记 $Z_X(t,L)$ 为[线源稿 (2)][defect]中取轴上 $[0,L]$ 等密度一及本页单位的扣方差整函数。在实轴它严格正。于是
$$
        n\chi_\parallel h^2/2-P_n(h)\longrightarrow
      E_X(t,L):=t^2\int_0^\infty\min(L,r)K_X(r)\,dr-\log Z_X(t,L).  \tag{4}
$$
近零用 $r^{1-2\beta}$，远端用 $r^{-2\alpha}$ 传递 $V_n$ 的 Riemann 和。这两端都是严格可积的。固定 $t$，以 (3) 估计 $R D(h)$ 与 $E_X(t,L)/L$ 的极限误差，$L\ge1$ 时至多 $C t^2 L^{1-2\alpha}$。令 $L$ 趋无穷即得 (1) 第一式，且
$$
                B_X(t,L)=E_X(t,L)-L\Pi_X(t).
$$
上述收敛在 $t$ 的紧区间一致，对 $X$ 连续，因线源稿的有限段极限仅由极限律给出且沿实现列可作对角选择。长度在正紧区间可同时取极限。

$\Pi_X(1)$ 的上界由 (4) 取 $L=1$。下界用 (3) 及 $-\log Z_X(1,1)$。在长度一内取四个小分离区间，使头两枚点非常接近、另两枚远离该对。按[两臂融合 (1)][fusion]和分离二点下盖，限制到这四段的负四阶累积量有统一正积分下界。其余项同号。因而扣方差后的四次系数有严格下界。按线源稿的 Lee–Yang 乘积，对足够小的固定 $t_0>0$，
$$
               -\log Z_X(1,1)\ge -\log Z_X(t_0,1)\ge c t_0^4 .
$$
确实格上零点模 $y_j$ 满足 $\sum y_j^{-4}\asymp1$，对 $\log(1+x)$ 的二阶余项逐个下盖即可。相同理由使 $\Pi_X(t)>0$ 于 $t\ne0$。

## 每个尺度的端部费用

在原格写
$$
       I(n)=P_{2n}-2P_n,\qquad
       J(n)=S_{2n}-S_n.
$$
$I(n)$ 是两个长 $n$ 的相邻段的相互作用，固定接点，向两侧延长。一般两份非负源 $a,b$ 的相互作用记为
$$
             I(a,b)=P(a+b)-P(a)-P(b),\qquad P(a)=\log E e^{a\cdot\sigma}.
$$
它随两份源分别非减，且分别次可加，使用 FKG、GHS。以下 $h$ 固定。置 $v_n=h n g_n$。存在固定大整数 $M$，对所有充分大 $n$，
$$
 \begin{gathered}
      0\le I(2n)-I(n)\le C \min(v_n^2,1),\\
       I(Mn)-I(n)\ge c\min(v_n^2,1).                                \tag{5}
 \end{gathered}
$$
第一行只计新增长 $n$ 的段与另一边全段的相互作用，各自间隔至少 $n$。GHS 用零场二点给 $C v_n^2$。另分成固定多个小段，由[相对混合][mix]两两付固定费用，与场强无关。

第二行保留原来两段 $A,B$，在两侧距离约 $Mn/2$ 处各添一段长度 $\lfloor Mn/8\rfloor$ 的弱源 $a,b$，每站强度
$$
                  h'=\min\{h,1/(Mn g_{Mn})\}.
$$
由[弱场下盖 (2)](../weak.md)及滑动幂，在这两段上施加任意不超过 $h'$ 的场后，两段间的协方差仍至少 $c G(Mn)$。确实半径 $s\le Mn$ 的球内至多 $C s$ 站，势的和以 $(s/(Mn))^{2-2\beta}$ 支付，其外用几何衰减。故积分得
$$
                      I(a,b)\ge c\min(v_{Mn}^2,1).
$$
精确相减有
$$
 I(A+a,B+b)-I(A,B)
     =I(a,b)+I(A+B,a+b)-I(A,a)-I(B,b).
$$
两份负项各至多 $C M^{-\alpha}$，因为内段尺度 $n$，外段在距其固定倍 $Mn$ 之外，用[相对混合][mix]于两份正权。故先固定足够大 $M$ 就处理了 $v_{Mn}\ge1$ 的情形。若 $v_{Mn}<1$，改用 GHS 零场二点，负项各至多 $C v_{Mn}^2/M$。$v_{Mn}\ge c M^{1-\beta}v_n$，由作用的单调性即证 (5)。

由 $P_n/n\to p$ 有绝对的望远镜公式
$$
          S_n=\sum_{j\ge0}2^{-j-1}I(2^j n).
$$
于是 $J(n)\le C\min(v_n^2,1)$，这里用 (5) 第一行和 $2(1-\alpha)<1$。同理 $S_{Mn}-S_n\ge c\min(v_n^2,1)$。$P_n$ 凸，因为再加一站的对数配分增量只随它一侧的已有线长非减，故 $S_n$ 凹且非减。比较 $n,2n,Mn$ 的割线即得
$$
                J(n)\asymp\min(v_n^2,1).
$$
传到切线，再用 $L/2,L,2L$ 的两条割线夹住导数。沿长度向下二分，用 $B_X(t,L)\to0$ 于 $L\downarrow0$（见 (3)）及
$$
   c (s/L)^{1-\alpha}\le s g_X(s)/(L g_X(L))
                              \le C(s/L)^{1-\beta}\qquad(0<s\le L)
$$
求和，得到 (2)。特别是端部对数增长来自每一档而非仅从总量推出。

## 谱表示

在整张横截面上的零场层链，令 $T$ 是对称的 Markov 转移，$U$ 是乘以 $e^{h\sigma_0/2}$ 的算子。$0\le T\le I$ 来自反射正性与 Markov 性，亦可先在有限横截面取[平稳圆柱][layer]再耗尽。对 $n\ge1$，
$$
          e^{P_n(h)}=\langle U1,(UTU)^{n-1} U1\rangle.
$$
在有限横截面先取谱测度，支撑在 $[0,e^h]$，质量由单站配分给出，耗尽时全部固定阶矩有极限，故有同一表示。由对数增长率 $p$，极限谱测度的支撑上端为 $e^p$。把 $n-1$ 换成物理长度，令 $\lambda=-R\log(\xi/e^p)$，$\xi$ 为谱点，零谱点送到 $+\infty$，测度乘 $e^{-p}$。总量 $e^{-p}\cosh h\to1$。由 (1) 在正长度的极限及零处连续性，任意紧化聚点都是 $[0,\infty)$ 上的概率，具有 Laplace 变换 $e^{-B_X(t,L)}$。这也证明 $B_X$ 在正长度光滑。无零原子由 (2) 的增长得出。

## 换元

写 $X^{[s]}=X(s\,\cdot)/A_X(s)$，$A_X(s)$ 为伸缩后原高斯探针的标准差。沿原格实现列在 $sR$ 处重读，得
$$
  \Pi_{X^{[s]}}(t)=s\,\Pi_X\left(\frac{t}{s A_X(s)}\right),\qquad
  B_{X^{[s]}}(t,L)= B_X\left(\frac{t}{s A_X(s)},sL\right).          \tag{6}
$$
这两种量各自保留尺度流。尚未证明 $\Pi_X$ 的幂次定律或 $B_X$ 的形状在不同切线上相同。

[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[mesh]: ../../20261211-tangent-uniqueness/transport/mesh.md
[defect]: ../../20261211-tangent-uniqueness/fk/defect.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[fusion]: ../../20261211-tangent-uniqueness/higher/fusion.md
[layer]: ../../20261211-c4-01-dilation-order/gauge/layer.md
