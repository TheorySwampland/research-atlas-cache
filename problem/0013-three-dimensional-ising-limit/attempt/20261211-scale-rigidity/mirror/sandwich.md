# 真面两次外投影与一列局域元

固定一枚实际磁切线，不要求尺度协变。取零时真面 $\mathcal H=L^2(\pi)$，真空 $\Omega=1$，物理时间能量为 $D$。$P_r$ 是给出原点中心半宽 $r$ 方片**以外**全部真面记录的条件投影。下文只用 t16w [整列稿 (1) 及证明][grid]的纤维矩阵、条件密度及严格壁臂，07 [分隔估计][wall]、[方片谱隙 (7)][gap]，及相应候选前提。所有常数对切线一致。保留任一略小的严格壁臂幂 $p>1$。

## 两个半径

<!-- dag
id: mirror-two-radius-recompression
claim: 在三维临界磁场的实际切线真面上，取单位方片内的有界局域元。若其两侧真空向量范数至多 B，且一侧真空向量投到半宽 t 方片外的范数至多 B t 的负 d 次幂，d 大于严格壁臂幂 p 大于一，则两侧分别投到半宽 r 和 s 的方片外时，范数至多常数乘 B 乘 r 的负 d 次幂加 B 乘 s 的负 p 次幂再加算子范数乘 s 的负 2p 次幂。只需 2 至 r 的真空上盖，要求 s 不小于 r 不小于 2。
use: [../../20261211-conformal-locality/light/grid.md#条件到远处的算子界, ../../20261211-ising-c4-07-radial-comparison/pole/gap.md#两种分隔估计]
-->

$A$ 是真面半宽一方片内的有界局域元，可以不是自伴。取 $2\le r\le s$，记
$$
      a_0=\|A\Omega\|+\|A^*\Omega\|,\qquad
                         a_t=\|P_t A\Omega\|\quad(t\ge 2).
$$
若 $d>p$，$a_0\le B$ 且 $a_t\le B t^{-d}$ 于 $2\le t\le r$，则
$$
 \boxed{\qquad
        \|P_r A P_s\|\le C_{p,d}
           \left[B(r^{-d}+s^{-p})+s^{-2p}\|A\|\right].
       \qquad}                                                      \tag{1}
$$
不要求 $A$ 保持能量域。$\|A\|$ 可以很大。一侧不作外投影时仍只用 [整列稿 (1)][grid] 的 $C(a_0+s^{-p}\|A\|)$。

对证明先取 $s$ 充分大，$r$ 为二幂且 $2\le r\le s/32$。一般情形把 $r$ 向下缩小固定倍数至这样的二幂，由外投影嵌套即得；有界 $s$ 由最后一项支付。记 $\mathcal B_t$ 为半宽 $t$ 外全部资料，$\mathcal C_t$ 为 $\mathcal B_t$ 中只读半宽 $s/2$ 以内的环带资料，$Q_t$ 为对 $\mathcal C_t$ 的条件投影。由局域性，$A$ 与任一 $\mathcal B_s$ 有界乘法对易。对这样的乘子 $c$，有
$$
       P_r A c=c W_r,\qquad W_t=P_t A\Omega,\quad
                  W_t^0=Q_t A\Omega .
$$
对 $\mathcal C_r$ 与 $\mathcal B_s$ 用普通固定倍率密度比较，故 $\|cW_r^0\|\le C\|c\|a_r$。记 $e_t=\|c(W_t-W_t^0)\|$。

### 只在最内层付两次壁臂

用[整列稿 (1) 的纤维变换][grid]。$u$ 是半宽二以内的资料，$m$ 为二到四间缓冲，$v$ 为其余资料，$v_0$ 为 $v$ 中保留至 $s/2$ 的部分。用内片参考 $\nu_m=\pi(du\mid m)$，记
$$
     \theta=\sqrt{d\pi(du\mid m,v)/d\nu_m},\qquad
     \theta_0=\sqrt{d\pi(du\mid m,v_0)/d\nu_m}.
$$
两者为单位向量且 $\|\theta-\theta_0\|_\infty\le C s^{-p}$。乘 $\theta$ 后 $A$ 在每纤维只用 $m$ 选择矩阵 $A_m$。于是
$$
       W_2=\langle\theta,A_m\theta\rangle,\qquad
       B_0=\langle\theta_0,A_m\theta_0\rangle
                  \quad\text{只在第二式用 }m,v_0 .
$$
由直接展开，
$$
 |W_2-B_0|
 \le C s^{-p}\big(\|A_m\theta_0\|+\|A_m^*\theta_0\|\big)
                              +C s^{-2p}\|A\| .
$$
$W_2^0=Q_2W_2$，故 $|W_2-W_2^0|$ 也被同一右侧的两倍控制。纤维范数相对于 $(m,v_0)$ 的二次平均平方根至多 $a_0+C s^{-p}\|A\|$，把 $\theta_0$ 换回 $\theta$ 即见。它们和 $c$ 分离，故
$$
                  e_2\le C\|c\|(s^{-p} a_0+s^{-2p}\|A\|).          \tag{2}
$$
$B_0$ 未当作精确条件平均。

### 逐层积分

若 $2\le t<r$，则
$$
 W_{2t}-W_{2t}^0=P_{2t}(W_t-W_t^0)+(P_{2t}-Q_{2t})W_t^0 .
$$
第一项与 $c$ 相乘的二次范数至多 $e_t$，系数为一。第二项只涉及给定 $\mathcal C_{2t}$ 后，$t$ 至 $2t$ 间的图样与 $s/2$ 外图样的相对密度。已给的完整中间面使该密度与一相差至多 $C(t/s)^p$，见 [07 分隔估计第一条][wall]。因此
$$
   |(P_{2t}-Q_{2t})W_t^0|\le C(t/s)^p Q_{2t}|W_t^0|.
$$
与 $c$ 仍有固定倍分离，$\|W_t^0\|\le a_t$。得
$$
              e_{2t}\le e_t+C(t/s)^p a_t\|c\|.
$$
加起并用 (2)，得到较一般的上盖
$$
 \|P_r A P_s\|\le
 C\left[a_r+s^{-p}
    \left(a_0+\sum_{2\le t<r,\ {\rm dyadic}} t^p a_t\right)
                             +s^{-2p}\|A\|\right]                   \tag{3}
$$
于上述二幂范围。取外乘子的二次稠密极限即合法。给定的 $d>p$ 使和有界，证明 (1)。

## 一条带上的绝对值和

<!-- dag
id: mirror-strip-expectation-energy
claim: 在三维临界磁场实际切线的真面上，N 枚单位方片的中心在每个半宽 R 不小于一的方片内至多为常数乘 R。一族自伴局域元若真空向量范数至多 B，给定半宽 t 外全部资料后的范数至多 B t 的负 d 次幂于二至根号 N，d 大于一，则在能量期望至多 E 且 E 不小于一的单位球上，各态期望绝对值之和至多常数乘 B 乘根号 NE 加最大算子范数乘 E。
use: [mirror-two-radius-recompression, ../../20261211-ising-c4-07-radial-comparison/exterior/gap.md#结论]
-->

设 $N$ 枚中心组成一份表，每个半宽 $R\ge1$ 的方片内至多 $C_0 R$ 枚。每个中心有一枚自伴有界局域元 $A_j$，支在自己的单位方片内。假设上节两份真空范数上盖共同成立至 $t=\sqrt N$，这里 $d>1$ 即可，因可改选 $1<p<d$。不需算子是彼此的平移。对 $\|z\|\le1$、$\mathcal E(z)=\|\sqrt D z\|^2\le E$，$E\ge1$，有
$$
   \boxed{\qquad
   \sum_{j=1}^N |\langle z,A_j z\rangle|
            \le C\left(B\sqrt{NE}+E\max_j\|A_j\|\right).
          \qquad}                                                   \tag{4}
$$
常数还可依赖 $C_0,d$。这是一份对角矩阵元的估计，不要求局域元消去真空。

若 $N/E\le16$ 直接用算子范数。否则取二幂 $R$ 满足 $\sqrt{N/E}/2<R\le\sqrt{N/E}$，对每个中心按其同心外投影分解
$$
    z=z_{j,1}+\sum_{2\le t<R,\ {\rm dyadic}} z_{j,t}+z_{j,R},
 \qquad
  z_{j,1}=(1-P_{j,2})z,\quad
  z_{j,t}=(P_{j,t}-P_{j,2t})z,\quad z_{j,R}=P_{j,R}z .
$$
[方片谱隙 (7)][gap]及重叠计数，亦见 [整列稿 (4) 后][grid]，给
$$
                \Big(\sum_j\|z_{j,t}\|^2\Big)^{1/2}\le C t\sqrt E .
$$
末层直接用 $\sqrt N$。对两层 $2\le r\le s\le R$ 用 (1) 并对中心表用 Cauchy，所付为
$$
           C E r s\left[B(r^{-d}+s^{-p})+
                                 s^{-2p}\max_j\|A_j\|\right].
$$
对 $r\le s$ 的二幂求和后，$B$ 的系数至多 $CE R$，因为 $\sum r^{1-d}$ 一致有界且 $s^{2-p}\le s$。末项的系数至多 $CE$，因为 $\sum s^{2-2p}$ 有界。$r=1<s$ 用一侧估计，算子范数项只须 $\sum s^{1-p}<\infty$。$r=s=1$ 直接支付，交换两端同样。此即 (4)。

这份估计把局域算子范数的费用只算在总能量上。用途是涂抹高自旋点插入之后按能量截断，真空范数可保持有界，但算子范数会随截断增长。它本身未给高角动量的秩一性。

[grid]: ../../20261211-conformal-locality/light/grid.md#条件到远处的算子界
[gap]: ../../20261211-ising-c4-07-radial-comparison/exterior/gap.md#回到实际切线
[wall]: ../../20261211-ising-c4-07-radial-comparison/pole/gap.md#两种分隔估计
