# 全部局部组都弱时的实际磁荷膨胀上界

采用[切口费用](fringe.md)、[有限组跨项](join.md)及[三标伸长](stretch.md)的全部原格输入。这里的弱条件放在所有中心，取的是实际磁荷，不是单站剂量，也不限制支撑大小、首根倒数和总层数。

## 结论

固定整数 $k>1$。令
$$
      D_k=\sup_{X,x,y,z}
            \frac{\rho_X(x,y,z)}{\rho_X(kx,ky,kz)} ,
$$
$X$ 取实际磁切线，三点不全重合，可有一对重复。由[三边伸长](stretch.md)和全几何四点式，$1<D_k<\infty$。若 $h$ 为非零非负有限支撑场，可有正硬钉，站距至少 $L\to\infty$，且
$$
      \varepsilon=\sup_{x\in\mathbb Z^3,\ s\ge L}
                               g(s)Q(h\mathbf1_{B_s(x)})\to0 ,
$$
则有一致上界
$$
           \boxed{\quad Q(k_*h)\le (\sqrt{D_k}+o(1)) Q(h).\quad}   \tag{1}
$$
$k_*h$ 保留每站剂量。任意减弱映后站剂量仍成立。由切线紧性、三点的碰撞延拓，同一个 $D_k$ 也等于原格站三标在直径下限趋无穷时上述比值上确界的极限。

在 C 成立的额外假设下，$D_k=k^{2\Delta}$。不假设 C 时，(1) 给[最差比 (2)](worst.md)中小组另受本页局部限制时的常数 $D_k d_k$ 上盖。该乘积未必能由当前证明压到一。

## 极大表和所选尺度

若结论不成立，取反例列，且每张表先在自己的非空子表上最大化膨胀比。所得场仍满足局部假定。写 $H$ 为保留站表，$Q,Q'$ 分别取膨胀前、后的磁荷，
$$
        a=Q'(H)/Q(H)\ge \sqrt{D_k}+c_0,
               \qquad Q'(A)\le a Q(A)\quad(A\subset H).
$$
按[逐站容量比较][packing]，$a$ 有固定上盖。记 $D(A,B)$ 为合并损失。于是
$$
 \begin{split}
       D'(A,H\setminus A)&\le aD(A,H\setminus A),\\
       0\le a Q(A)-Q'(A)&\le aD(A,H\setminus A).                  \tag{2}
 \end{split}
$$
确实两边子表的非负差额之和正是 $aD-D'$。

选[切口稿 (1)](fringe.md)中的 $o,r,p,m,\theta$。必有 $r/L\to\infty$。否则沿一列 $r/L$ 有上界，把 (2) 用于任一单站并按[切口 (5)](fringe.md)上盖，得
$$
      (a-1)Q(\{i\})\le C\theta^2\mu_H(i)
                       \le C\theta^2 Q(\{i\}),
$$
因为单站剂量不变。与固定正差额矛盾。

故由[切口稿 (2)](fringe.md)及滑动幂，$L\le s\le r$ 时
$$
           Q(H\cap B_s(x))\le C(s/r)^{\alpha-p}m .
$$
选一个小的固定 $d>0$，使任何半径 $4dr$ 的盒内磁荷至多 $m/4$。用固定数目的半径 $dr$ 小盒覆盖 $B_r(o)$，由 GHS 次可加，其中一枚 $B_{dr}(x)$ 有荷至少 $c_d m$。$x$ 可取在 $B_{2r}(o)$。

## 切开一枚内组

从 $[2d,3d]$ 均匀取 $u$，令 $A=H\cap B_{ur}(x)$，$B=H\setminus A$。则 $Q(A)\ge c_d m$，$Q(B\cap B_{4r}(x))\ge3m/4$。对 $M\ge4$ 固定，再从 $[M,2M]$ 均匀取 $v$。以 $B\cap B_{vr}(x)$ 截断外组，由[远端截断 (6)](fringe.md)两张表上的损失变化均至多 $C M^{-2p}\theta^2m$。

还要让 $A,B$ 的剩余站属于彼此分离的小胞。按下列顺序选参数。

1. 在两个随机盒面距 $\eta r$ 内删去边带，$\eta\ll d$。剩下两组间距至少 $2\eta r$。
2. 用独立随机平移的边长 $\delta r$ 立方网格，$\delta\ll\eta$。删去距网格面至多 $\tau\delta r$ 的站，$\tau\ll1$。余下各胞相距至少 $2\tau\delta r$，各胞只属于一组。

下面详述如何同时取得误差。把两个盒面的边带和网格边带在 $B_{vr}(x)$ 内的并记作 $E$，其中距外盒面 $\eta r$ 的内带也包括在内。对任一站有
$$
 \Pr(i\in E)\le C_d(\eta+\tau),\qquad
 \Pr(i\in E,\operatorname{dist}(i,H\setminus E)\le s r)
                      \le C_d s+C s/\delta \quad(0<s\le1).
$$
为免 $1/\delta$ 污染前一步，分别考虑盒面带 $E_1$ 和网格带 $E_2$。前者的第二个上盖只需 $C_d s$，后者可用 $C_d s+C s/\delta$，都在 $B_{vr}(x)$ 截取。理由是离带补集近就离一枚相应的带边界近，连续均匀平移下每张面用区间长度即可估计。对并集，若到并集的补集近，则到每个所含单带的补集亦近。故按[切口稿 (5)](fringe.md)逐站积分，
$$
 E D(E,H\setminus E)\le
       (C_{M,d}\eta^{1-3p}+C_{M,d,\delta}\tau^{1-3p})\theta^2m .
$$
这里及下文 $E$ 在算子位置表示切口期望。一张边带可跨内外两组。为控制从各组分别删掉的费用，**还要分别**对带与内组、带与截断外组的交集用同一个上盖。两种交集的额外切面就是原来的随机盒面，不改变积分估计。两份磁荷都可用这一证明，$\mu_H(B_{4Mr}(x))\le C_M m$，像表同理。因 $Q(E)\le\mu_H(E)+D(E,H\setminus E)$，边带荷期望也至多
$$
     C_{M,d}(\eta+\tau)m+
        (C_{M,d}\eta^{1-3p}+C_{M,d,\delta}\tau^{1-3p})\theta^2m.
$$

令 $C_i$ 为剩余各胞。又有
$$
             E\sum_i D(C_i,H\setminus C_i)\le C_{M,d,\delta}\theta^2m.
                                                                    \tag{3}
$$
事实上每一站只在一个胞中，距该胞外的站小于 $s r$ 时，该站距其中一张随机切面或边带边界至多 $s r$。用 $\min(1,C_{d,\delta}s)$ 对负幂积分即得。具体先以 $\mu_H$ 的确定权对站求和，不能把随机选胞后的分配当作固定权。

按 Markov 不等式可同时让上述有限个随机量均不超过各自上界的固定倍。给定任意 $\zeta>0$，可依次选 $M$ 大、$\eta$ 小、$\delta/\eta$ 小、$\tau$ 小，使剩下的两组 $A_*,B_*$ 满足
$$
 \begin{aligned}
      |D(A,B)-D(A_*,B_*)|+
      |D'(A,B)-D'(A_*,B_*)|&\le\zeta\theta^2 m,\\
      Q(A_*)\ge c_d m/2,\qquad Q(B_*\cap B_{4r}(x))&\ge m/2 .
 \end{aligned}                                                     \tag{4}
$$
用到从某组删边带只付这部分与整张补表的损失，见[切口稿 (5) 后](fringe.md)。此外 (2)、(3) 给
$$
      \sum_i(a Q(C_i)-Q'(C_i))\le C_{M,d,\delta}\theta^2m .
                                                                    \tag{5}
$$
每胞 $Q(C_i)-\mu_H(C_i)$ 至多为该胞的切口损失，故 $\sum_i Q(C_i)\le C_M m+O_{M,d,\delta}(\theta^2m)$。全部参数先固定，随后才让反例序号增大。

## 三次主项的矛盾

使用[有限组跨项 (1)](join.md)。其三次积分记为 $P$。仅保留内组和外组在 $B_{4r}(x)$ 内有站的胞，由 (4)、次可加和全几何核下盖得到
$$
                     P\ge c'_d \theta^2 m .
$$
各胞直径至多 $\delta r$。因两个组有 $2\eta r$ 距离，每个所用三标直径至少 $2\eta r$。故在 $P$ 中可将各胞的磁荷分配全部集中到胞内任一代表点，代价至多 $o_{M,\eta;\delta\downarrow0}(1)\theta^2m$，另加列上 $o(\theta^2m)$。这是[分离和碰撞收敛](stretch.md)在半径 $r$ 单位下的紧集等度连续性，核上盖为 $C_\eta g(r)^2$，用上述总荷界而不按胞数求误差。像表取对应代表。由 (5) 还可把像胞的各荷换成 $a Q(C_i)$，只花 $O_{M,d,\eta,\delta}(\theta^4m)$。

对代表点的每一项，原格三标之比至多 $D_k+o(1)$。因此像表三次项至少是 $a^3 P/D_k$，允许上段列出的误差。用[有限组跨项 (1)](join.md)中的相对误差，先使 $\delta/\eta$ 足够小，再送反例序号趋于无穷。得
$$
   D'(A,B)-a D(A,B)\ge
      (a^3/D_k-a)c'_d\theta^2m - C_k\zeta\theta^2m
$$
其中可预将代表点及跨项余量也限为 $\zeta\theta^2m$。$a$ 有固定上盖且 $a\ge\sqrt{D_k}+c_0$。取 $\zeta$ 充分小即违反 (2)，证毕。

[packing]: ../../20261211-ising-kac-fold/packing.md
