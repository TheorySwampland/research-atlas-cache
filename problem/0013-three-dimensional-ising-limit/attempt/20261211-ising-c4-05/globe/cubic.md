# 非负面源上两种损失的三次上盖

Lacia，ising-05。采用[同一格点损失 (1)](ray.md)的记号，另用 t13t [反号电流删除 (1)–(3)](../../20261211-conformal-locality/choice/magnetic/delete.md)、[镜奇投影 (1)、(2)](../../20261211-conformal-locality/fold/vector.md)、[二点格差](../../20261211-conformal-locality/fold/difference.md)，t13s [内外混合](../../20261211-tangent-uniqueness/fk/mixing.md)、[偶图样 (4)](../../20261211-tangent-uniqueness/fk/even.md)和[滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)。均按候选输入。没有先用尺度律。

## 任意两组有序正源

在格面上写
$$
 \begin{aligned}
   A_x&=|x|^2 E T_0 T_x,\\
   W(x,y,z)&=|x|^2\big(E T_0T_x\, G(y-z)- E[T_0T_x\sigma_y\sigma_z]\big),\\
   U(x,y,z)&=-\kappa_4(\sigma_0,\sigma_x,\sigma_y,\sigma_z).
 \end{aligned}
$$
各项非负，允许重复标签，$A_x\le C G(x)$。对 $0\le k\le h$，$h_0=0$，有
$$
 \boxed{\begin{aligned}
    0\le F_h(t)-F_k(t)
       &\le \frac{t^2}2\sum_{x,y,z}
                W(x,y,z)(h_x h_y h_z-k_x k_y k_z),\\
    0\le J_h(t)-J_k(t)
       &\le \frac{t^2}6\sum_{x,y,z}
                U(x,y,z)(h_x h_y h_z-k_x k_y k_z).
 \end{aligned}}                                                     \tag{1}
$$
两式右端都是在零处的精确首系数。还可对 $F$ 的每个固定 $x$ 单用第一式，或改用 $A_x h_x$ 上盖该项。对 $J$ 还可用 $\sum G(x)(h_x-k_x)$ 上盖。有限支撑下先取对称自由宿主再耗尽。无限源在 $C(h)<\infty$ 时可按非负截断传递。

### 有限图证明

有限图 $G_*$ 的自由删图记为 $D$，其余点补孤点并省去被删点上的实源。设 $M_{G_*}(v)$ 为零场归一配分，$L_D(v)=\log M_{G_*}(v)-\log M_D(v)$。记 $G_*(i,j),G_D(i,j)$ 为两图零场二点，缺点二点取零。对实 $v\ge0$ 有
$$
    0\le\partial_{v_i} L_D(v)
             \le\sum_j\big(G_*(i,j)-G_D(i,j)\big)v_j.                \tag{2}
$$
先补孤点，补点项用 $0\le\tanh v_i\le v_i$。逐键增加时，配分对数之差的键导数是两点原矩 $Q_v(a,c)$ 与零场之差。按[实源导数 (2)](../../20261211-conformal-locality/choice/magnetic/delete.md)，$\partial_{v_i}Q_v(a,c)$ 是正和，每项为一份零场二点乘某个双流根上的
$e^{-2L_K(v)}m_{G_*\setminus K}(b;v)$ 的平均。删图磁化由 GHS 以上述删图的零场线性项控制，指数因子至多一。因此该正和至多等于它自身在原点的线性项。逐键积分，零点线性项为二点之差，即得 (2)。

反号单流的零场根权固定。给定根，反号二点在源 $v$ 下与零场之比按 $e^{-L_D(v)}$ 平均。$1-e^{-L_D(v)}$ 的各偏导非负，且由 (2) 的右侧控制。在 $v=t k$ 到 $v=t h$ 积分，由矩阵对称性得
$$
  \big(1-e^{-L_D(t h)}\big)-\big(1-e^{-L_D(t k)}\big)
       \le \tfrac12t^2\sum_{y,z}(G_*-G_D)(y,z)
                                      (h_yh_z-k_yk_z).
$$
同时从零积到 $t h$ 也有相同上盖。按 $x$ 端的 $h_x-k_x$ 和 $k_x$ 拆开两份，平均删图后即得 (1) 第一式。

普通磁化用
$$
       \partial_{h_x}J_h(t)=G_*(0,x)-\operatorname{Cov}_{t h}
                                             (\sigma_0,\sigma_x).
$$
双流公式给右侧为 $G_*(0,x)$ 乘 $1-e^{-2 L_K(th)}$ 的平均。按 (2) 从零积分，该式非负且至多为自身在零点的二次项，即 $\tfrac12t^2\sum_{y,z}U(x,y,z)h_y h_z$。沿 $k$ 到 $h$ 的线段积分，由三槽对称性得到第二式。也可直接用协方差非负给线性上盖。

## 加权环带

令
$$
             1\le p<2-\frac{4\beta}3,\qquad
             w(x)=(1+|x|)^{-p},\qquad x\ne0,\quad w(0)=0 .
$$
写 $g_r=G(\lfloor r\rfloor e_1)^{1/2}$，$r\ge1$。用二幂环 $E_r=\{x:r\le |x|<2r\}$，$r=1,2,\ldots$ 取二幂。记 $\nu=p+2\alpha-2>0$。对 $P=W$ 或 $U$，有
$$
 \boxed{\begin{aligned}
    \sum_{x\in E_r,\,y,z} P(x,y,z)w(x)w(y)w(z)
              &\le C r^{6-3p}g_r^4,\\
    \sum_{\substack{x\in E_r,\,y,z\\ \max(|y|,|z|)\ge L}}
                    P(x,y,z)w(x)w(y)w(z)
              &\le C r^{6-3p}g_r^4(r/L)^\nu\qquad(L\ge r).
 \end{aligned}}                                                     \tag{3}
$$
只用固定原格。两边的权有 $w(0)=0$。

### 二点行和

由滑动幂，
$$
 \begin{gathered}
  \sum_{|y|\ge s} w(y)G(y)\le C s^{2-p}g_s^2,\qquad
  \sum_{|y|\le s} w(y)\le C s^{2-p},\\
  \sum_z w(z)G(y-z)\le C s^{2-p}g_s^2 \quad (y\in E_s),\\
  \sum_{|y|\le s,z} w(y)w(z)G(y-z)\le C s^{4-2p}g_s^2 .
 \end{gathered}                                                     \tag{4}
$$
首式求外环用 $2-p-2\alpha=-\nu$，且从 $L\ge s$ 起求和还能多出 $(s/L)^\nu$。卷积一行把 $|z|\ll s$、$|z|\gg s$ 与同档分开，同档用 $\sum_{|a|\lesssim s}G(a)\le C s^2g_s^2$。末式再按 $y$ 内环求和，用 $4-2p-2\beta>0$。

### 两枚镜奇腿

先证 (3) 对 $W$。当 $\min(|y|,|z|)\le C_0 r$，用 $W\le C g_r^2 G(y-z)$ 和 (4) 末式。若另有 $\max(|y|,|z|)\ge L\gg C_0r$，改用近端的 $O(r^{2-p})$ 和远端的 $O(L^{2-p}g_L^2)$，即得所需额外幂。

余下按对称性取 $y\in E_s,z\in E_l$，$l\ge s\gg r$。这里 $s$ 至少是 $r$ 的充分大固定倍。把 $T_0,T_x$ 分别投到半径 $c r$ 的互隔小壳，按镜奇投影，每份上确界至多 $C g_r/r$。格上是相距两格的半差，$r$ 有界时用常数。由最近邻性，对任意两壳外记录，乘积的配对可用这两份代表的乘积。令
$$
                   Y_s=\sum_{y\in E_s}w(y)\sigma_y .
$$
$W$ 对 $y,z$ 求和就是所示内端偶函数与 $Y_sY_l$ 的负协方差乘 $|x|^2$。若 $l\asymp s$，则 $E|Y_sY_l|\le C s^{4-2p}g_s^2$ 由 (4)。若 $l\gg s$，先将 $Y_l$ 投到半径 $4s$ 附近的分隔壳，配对不变，且该奇代表上盖为
$$
                      C l^{2-p}g_l^2/g_s .
$$
确实每个远站先投到其半径 $c l$ 的小壳，费用 $C g_l$，再对整个内盒的条件均值用内外相对混合，因中心化再付 $C g_l/g_s$。这份代表仍在 $s$ 以外。乘 $E|Y_s|\le C s^{2-p}g_s$ 后，两种情形都得到 $C s^{2-p}l^{2-p}g_l^2$ 的外端一次上盖。

内外协方差由偶图样比较再乘 $C g_s^2/g_r^2$ 和内端 $|x|^2$ 倍代表的上界 $C g_r^2$。于是该两档对固定 $x$ 合计至多
$$
                         C s^{2-p} g_s^2 l^{2-p} g_l^2 .             \tag{5}
$$
先对 $l\ge\max(s,L/2)$ 求和，再对 $s\gtrsim r$ 求和，费用至多 $C r^{4-2p} g_r^4 (r/L)^\nu$。这里因逐项非负，可在需要时把部分环补成整环。最后 $x$ 档付 $C r^{2-p}$ 即得 (3)。

### 普通四点

对 $U$ 用[四点上盖 (3)](../../20261211-tangent-uniqueness/quadratic/overlap.md)，即至多为任一配对积的两倍。近端情形用 $G(x)G(y-z)$。两端均远时用 $G(y)G(x-z)$ 得与 (5) 相同的上盖，故 (3) 成立。这里不需要有号格差的四点碰撞导数。
