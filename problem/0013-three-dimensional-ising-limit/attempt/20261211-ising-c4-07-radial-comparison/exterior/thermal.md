# 条件格热浴的核与贴壁质量

Lacia，ising-07。采用[原格方片熵 (1)](entropy.md)、[距离权 (5)](whitney.md)、[保留高度 (2)](ultracontract.md)、[底面壁幅 (1)](background.md)和 t16v [小片质量的高矩计算 (2)](../../20261211-tangent-uniqueness/harnack/rotation/density.md#高矩常数)及所列候选输入。下游[背景改变](perturb.md)需要两项估计都在给定任意外记录后成立，且短时间增长的幂之积严格小于一。此页全在原格工作。

## 几何及热核

取整数 $R\ge1$，$Q_R=\{i\in\mathbb Z^2:|i|_\infty\le R\}$。以下取两类之一，
$$
    \begin{array}{c|c}
      O & w_i\\ \hline
      Q_R & R\\
      Q_M\setminus Q_R,\quad M\ge2R & |i|_\infty^2/R .
    \end{array}
$$
在 $O$ 外给定任意底面图样 $\eta$，$O$ 内条件律用 $\nu_\eta$。取每个 $i\in O$ 以速率 $w_i$ 按其单站条件律重抽的连续时间链，半群 $T_t^\eta$，非负生成元 $L_\eta$，投到常数记 $\Pi_\eta$。核的密度及谱隙满足
$$
 \boxed{\begin{aligned}
     &\|T_t^\eta\|_{1\to\infty,\nu_\eta}
                             \le \exp(C/t^2)\qquad(0<t\le1),\\
     &\|T_t^\eta-\Pi_\eta\|_{1\to\infty,\nu_\eta}
                             \le C e^{-ct}\qquad(t\ge2).
 \end{aligned}}                                                     \tag{1}
$$
常数不依赖 $M,R,\eta$，还可将速率换为任意固定倍数可比的确定速度。

证明。$b_\eta(F)=\sum_{i\in O} w_i E_{\nu_\eta}\operatorname{Var}_i F$，单站条件给出其余全部底面。[原格距离权 (5)](whitney.md)及 $w_i\gtrsim \operatorname{dist}(i,O^c)$ 给统一 $\operatorname{Ent}_{\nu_\eta}(F^2)\le C b_\eta(F)$ 及谱隙。还有对于 $0<u\le1$ 的
$$
        \operatorname{Ent}_{\nu_\eta}(F^2)
                \le u b_\eta(F)+C u^{-2}\|F\|_{2,\nu_\eta}^2 .
                                                                    \tag{2}
$$
对 $Q_R$ 可直接在[高度版 (2)](ultracontract.md)取 $m=\lfloor c_0uR\rfloor$，$m<1$ 时改用整份方片的最小概率下盖 $\exp(-C R^2)$。对另一几何按[距离权稿的原格分格](whitney.md#原格)，熵至多为固定重叠的各方片条件熵之和乘共同常数。边长 $l$ 的方片上速度与一枚共同 $w_*$ 固定倍可比，因为方片远小于距内边的距离，最小的有界格组直接用单站有限能。取 $m=\lfloor c_0 u w_*\rfloor$。当 $m\ge l$，用[普通方片熵](entropy.md)，当 $1\le m<l$ 用高度版，当 $m=0$ 用最小概率。费用均至多 $C c_0 u$ 乘该片热浴能量，再加 $C_{c_0} l^2 (u w_*)^{-2}\|F\|_2^2$。有界格组也可先按固定格数的熵张量化与单站有限能拆成各站。取 $c_0$ 足够小。余项可求和，因
$$
            \sum_{\text{片}} l^2 w_*^{-2}
                      \lesssim\sum_{i\in O} w_i^{-2}\lesssim 1 .
$$
这给 (2)。路径 $p(t)$ 按[上确界稿 (5)](ultracontract.md)，格上幂微分用
$$
       (a-b)(a^{p-1}-b^{p-1})
           \ge 4(p-1)p^{-2}(a^{p/2}-b^{p/2})^2 \quad(a,b\ge0),
$$
由区间上 Cauchy。故得相同的二次到上确界上盖，再由自伴性留出一半时间得 (1) 首行。共同谱隙和两端各一个时间单位给次行。

## 允许贴住已给记录的壁幅

取 $p$ 为严格贴壁幂，$1<p<3/2$，设 $a=3-2p<1$。$a_i(S)$ 为[底面估计](background.md)的侧顶振幅。对任何 $S\ge1$ 和边长至多 $C_0 S$ 的格片 $D$，令
$$
             Y_S=S\sum_{i\in D\cap O} a_i(S)^2 .
$$
则对每一整数 $n\ge1$，
$$
               \boxed{\qquad
                   \|Y_S\|_{L^n(\nu_\eta)}
                              \le C_{C_0} n^{a/2}.
                     \qquad}                                      \tag{3}
$$
即使 $D$ 紧贴外底面，常数也一致。下文 $\eta$ 只固定 $O$ 外，$a_i(S)$ 在包含 $\eta$ 的实际底面上计算。无需 $S$ 与外方片的宽度相同。

先看一枚边长 $s$ 的小格片 $V$，其中所用站距已给区域至少 $s$。以 $s$ 为振幅尺度，证明
$$
       \left\|s\sum_{i\in V,\ {\rm 所用站}} a_i(s)^2
                          \right\|_{L^n(\nu_\eta)}
                                                       \le C n^{a/2}.
                                                                    \tag{4}
$$
这批站所用振幅只读距已给区域至少 $s/2$ 的小片，故用共同实场赔率换成未条件的 $\pi$，代价固定。为说明微观对角，取 $n$ 个格位 $i_j$，允许重复。$d_j$ 为该位到其余格位的最小距离，截断在 $[1,s]$，单个格位时取 $s$。同[底面估计 (1) 的证明](background.md#局部振幅与平方和)，
$$
       E_\pi\prod_j a_{i_j}(s)^2
                   \le C^n s^{-3n}
                                 \prod_j (s/d_j)^a .
$$
对 $d_j$ 足够大的格位逐个剥离 $a_{i_j}(c d_j)^2$，因为它的支撑距其余这批近端支撑有固定比例的间隙，且期望至多 $C d_j^{-3}$，外段有 $(d_j/s)^{2p}$。对 $d_j$ 有界的项只用 $a_i(s)^2\le C s^{-2p}$，这也处理所有重复格位。

对 $i_j$ 在边长 $s$ 内均匀独立求平均，右边的乘积因子至多 $C^n n^{a n/2}$。直接核对 t16v [有向图求和](../../20261211-tangent-uniqueness/harnack/rotation/density.md#高矩常数) 在格上的版本。当 $n\ge s^2$ 时直接用 $s^a\le n^{a/2}$。否则取
$$
   K(i,j)=\left(\frac{s}{\sqrt n(1\vee |i-j|_\infty)}\right)^a
               \mathbf1_{\{|i-j|_\infty\le s/\sqrt n\}}.
$$
每个因子 $(s/d_j)^a$ 至多 $n^{a/2}(1+\sum_{k\ne j} K(i_j,i_k))$。$K,K^2$ 的归一行和均至多 $C/n$，含相同格站，使用 $2a<2$。在有向图展开中每个标签出度至多一，不能指向相同标签。$m$ 条边、$l$ 个环的项逐叶求和，每环先用一次二次 Cauchy，得 $C^n n^{-m+l}$。把每环的 $n$ 展为 $1+(n-1)$，收下第二项的环若共含 $k$ 个点，则这些点上仅需计排列，余点各自按无箭头或一枚带 $1/n$ 的箭头求和至多二。于是总和除去 $C^n$ 后至多
$$
      2^n\sum_{k=0}^n {n\choose k} n^{-k}
              n(n+1)\cdots(n+k-1)\le 6^n .
$$
最后用 $k\le n$。将此平均乘回格位数的 $n$ 次方及 $s^n$，得 (4)。

对 (3)，按到 $O^c$ 距离的二幂档 $l\le S$ 分，最大档也收下全部更远位置。每档只需 $O(S/l)$ 枚边长 $\asymp l$ 的小格片，所用站到外部至少 $l$，因为两种几何的边界均在固定条数的直线上。按[两段比较](background.md)有 $a_i(S)\le C(l/S)^p a_i(l)$，固定倍率整数取整只改常数。用 (4) 后，此档对 $Y_S$ 的 $n$ 次范数至多
$$
             C S (S/l)(l/S)^{2p}\,l^{-1} n^{a/2}
                         = C(l/S)^{2p-2} n^{a/2}.
$$
$p>1$ 允许求和，证 (3)。

## 任意初值的时间积分

以 $X_t$ 表该格热浴，对任意初态 $x$，有
$$
       E_x Y_S(X_t)\le C(1+t^{-a}),\qquad
         \int_0^T E_x Y_S(X_t)\,dt\le C T^{1-a}
                                   \quad(0<T\le1).                 \tag{5}
$$
在 $0<t\le1$ 令 $n=\lceil t^{-2}\rceil$，(1) 给时刻 $t$ 密度的 $L^{n/(n-1)}$ 范数至多 $\exp(C/(n t^2))$，按 (3) 作 Hölder。$t\ge1$ 由半群性。严格 $a<1$ 给末式。
