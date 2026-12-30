# 换层方片的首项及一致误差

**条件推导，ising-c4-05。** 固定 [Comparator C](ATTEMPT.md) 的模型。这里研究两份同格宽副本，只改动原格选定边上的配对。任意局部换层图样的远端系数都有一致上界。对跨过一张方片的换层，系数还有同阶下界。因此可以只用正耦合的二重覆盖配分比，以分离小片的相互作用恢复全部原磁矩。结论不要求幂律或切线本身尺度协变。尚缺[跨格距的比较](#选择问题)。

## 输入与查重

写 $Q_d(x)$ 为最大范数半宽 $d$ 的原格盒，$G(x,y)=\langle\sigma_x\sigma_y\rangle$，$q_r=G(0,\lfloor r\rfloor e_1)$，$g_r=\sqrt{q_r}$。为免取整，$q_r$ 在 $r<1$ 处取一。半径 $r\ge1$。正幂误差中的 $\eta$ 可以缩小。

* 采用 t13s 版本 `53550e6` 的[基础输入](../20261211-tangent-uniqueness/REFERENCE.md)。特别需要 $G(x,y)\asymp q_{|x-y|}$、$q_t/q_s\lesssim s/t$（$1\le s\le t$）、固定倍可比和全正边界单臂上界 $C g_s$。
* 使用同版[有号投影 (1)](../20261211-tangent-uniqueness/higher/signed.md)、[偶融合 (1)](../20261211-tangent-uniqueness/fk/fusion.md)和[外图内区 (2)–(4)](../20261211-tangent-uniqueness/harnack/extension.md)。这些仍是数学工作稿。删孔下界另用 Ding、Song、Sun 的[任意实外场比较](https://arxiv.org/abs/2107.09243)。
* 旧文已有[二重覆盖式 (3)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/film-pressure-bound.md)、[空间交换](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/spatial-replica-twist.md)、[固定支撑二粒子投影](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/local-quadratic-triality.md)和[重叠反演](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-uniqueness-fk-geometry/work/overlap-field-selection.md)，版本 `a25e2032`。下文的方片可以与分离距离取固定小比例，换层密度的上确界和配分比的倒数都可随片宽发散。这里只用其一次范数。片选在穿过键的平面，不引入额外的半键。

## 定义

对两份独立自旋 $\sigma,\tau$ 记乘积态为 $E$。取一组有限无向边 $S$，在两张格的每条该边交换另一端的张号，其余边不变。定义
$$
 W_S=\exp\!\left[-\beta_c\sum_{\{u,v\}\in S}
                (\sigma_u-\tau_u)(\sigma_v-\tau_v)\right],\qquad
 P(S)=E W_S,\qquad F_S=W_S/P(S).
$$
在自由盒中 $P(S)$ 等于换层后的配分除以两份原配分。每根提升键仍是最近邻底边的正耦合。固定 $S$ 后作自由耗尽即为上式。$E F_S=1$ 且 $E|F_S-1|\le2$。$F_S$ 对同时翻号为偶。令 $Q(x)=\sigma_x\tau_x$。

设 $S$ 全部端点在 $Q_r(o)$ 内。存在系数
$$
 \lambda(S)=\lim_{|y-o|\to\infty}
       \frac{E[F_S Q(y)]}{G(o,y)^2},\qquad
          0\le\lambda(S)\le C/q_r .                                 \tag{1}
$$
对 $d=|y-o|\ge C_0r$，还有
$$
       \left|E[F_S Q(y)]-\lambda(S)G(o,y)^2\right|
           \le C q_d^2 q_r^{-1}(r/d)^\eta .
                                                                       \tag{2}
$$
换层边与任意有限站集的边界取对称差，对外部提升二点无影响，故 $\lambda$ 在这种操作下不变。移动定标中心也不改变系数，因为沿任意远端序列 $G(o',y)/G(o,y)\to1$，可用[一阶差分 (6)](../20261211-tangent-uniqueness/quadratic/overlap.md)。

方片 $D_r(o)$ 取穿过 $o_3+1/2$ 的所有竖边，水平坐标到 $o$ 的最大范数距离不超过整数 $r$。有
$$
                   c/q_r\le\lambda(D_r(o))\le C/q_r .               \tag{3}
$$

## 条件均值

令 $\mathcal H$ 为两份样本在 $Q_b(o)$ 内部以外的全部记录，$b\ge C_0 r$。记 $H_\sigma=E[\sigma_o\mid\mathcal H]$，$H_\tau$ 同理，两者绝对值至多 $C g_b$。单层给定外记录时内盒密度比按内组翻号分解。由所引两份投影稿，该比值可以写成
$$
  1+L(u) H_\sigma+e_{\rm odd}(u)+e_{\rm even}(u),
  \qquad |L|\le C/g_r,
$$
其中 $u$ 为内自旋图样，$L$ 为奇函数，两个误差有下标所示奇偶性，且
$$
  |e_{\rm odd}|\le C(g_b/g_r)(r/b)^\eta,\qquad
  |e_{\rm even}|\le C(q_b/q_r)(r/b)^\eta.
$$
这是对任意图样的相对误差。只要给出一层包围内盒的站，便可用最近邻条件独立，故无需给无限图样指定正概率。取两份密度比相乘，在 $F_S$ 下积分。所有恰有一份为奇的项消去。得到
$$
 \begin{split}
  E[F_S-1\mid\mathcal H]&=\lambda_* H_\sigma H_\tau+E_S,
      \qquad \lambda_*= E[F_S L(\sigma)L(\tau)],\\
  |\lambda_*|&\le C/q_r,\qquad
  |E_S|\le C(q_b/q_r)(r/b)^\eta.                                    \tag{4}
 \end{split}
$$
重要的是上述常数与所换边数无关。

取 $b=\lfloor d/4\rfloor$，再取 $y$ 处同样半宽的两个盒，一并给出各盒外记录。内点与远点在各自的盒中条件独立，投影式 (4) 可只使用本地盒的外边界自旋。故乘上 $Q(y)$ 后，误差多得 $Cq_b$，而主项的期望是 $\lambda_*G(o,y)^2$。这给出 (2) 并证明 $\lambda=\lambda_*$。在提升铁磁图上 $E[F_S Q(y)]$ 是 $y$ 的两个原像的二点，故非负。

## 方片的严格下界

只需处理充分大整数 $r$。把 $o$ 取成零，记提升图二点为 $T$。取大固定数 $L$，$x=(0,0,Lr)$，$y=(0,0,t)$，$t\ge4Lr$。上下标 $+$、$-$ 指两张的标签。

**远腿。** 对 $W=Q_{2r}(0)$，记 $m_W$ 为把 $W$ 钉正后的磁化，$G_{-W}$ 为删去 $W$ 后的自由态二点。先在有限格，给定 $W$ 中全部自旋，其余模型只带实外场。由实场比较，条件截断二点至多 $G_{-W}$，条件均值绝对值至多 $m_W$。取自由耗尽得
$$
 G(x,y)\le G_{-W}(x,y)+m_W(x)m_W(y).
$$
对远处 $z$ 有 $m_W(z)\le Cq_{|z|}/g_r$。事实上可对 $W$ 全正记录及距离 $\lfloor|z|/4\rfloor$ 的外边界应用单层有号投影，密度误差及主项合计至多 $C g_{|z|}/g_r$，再乘 $z$ 所在盒的条件磁化上界 $C g_{|z|}$。从而 $m_W(x)m_W(y)\le (C/L)q_t$。选择 $L$ 充分大固定，GKS 及 $G(x,y)\gtrsim q_t$ 给出
$$
       T(x^+,y^+)=T(x^-,y^-)\ge G_{-W}(x,y)\ge c q_t .             \tag{5}
$$

**近桥。** 在一张的 $x^+$ 出发，竖直穿方片中央下降至高度 $-2r$，水平至横坐标 $(3r,0)$，上行至高度 $Lr$，再回横坐标零。提升路径终点是 $x^-$。沿途每个点都有半宽 $\lfloor r/4\rfloor$ 的完整格图表。穿方片处只需在该盒的下半部改张号，因盒避开方片边沿。应用外图内区 (2)–(3) 得
$$
                       T(x^+,x^-)\ge c_L q_r .                     \tag{6}
$$
具体地，先沿第一段走一个固定小比例 $r$，由外图内区 (2) 的绝对误差 $O(q_{\lfloor r/4\rfloor})$ 和固定比例可取充分小，得此处到 $x^+$ 的二点至少 $c q_r$。然后用小于该初始步长一半、且小于 Harnack 内区半径的固定步幅，逐步比较到固定端 $x^+$ 的二点。Harnack 外盒可在第一步后缩至初始步长的一半，保证 $x^+$ 不在外盒内。末段在另一张上，即使底点靠近 $x$ 仍满足这一点。总步数只依赖 $L$。

**合并。** 在 $x^+$ 的完整盒上用外图内区 (4)，两端取 $y^+,x^-$，再在 $x^-$ 的完整盒上以 $y^+,y^-$ 为两端。由 (5)–(6)，
$$
  T(y^+,y^-)\ge
  c\frac{T(y^+,x^+)T(x^+,x^-)T(x^-,y^-)}{q_r^2}
              \ge c_L q_t^2/q_r .
$$
令 $t\to\infty$，由 (1) 得 (3)。有界 $r$ 时，(5) 与合并仍适用，近桥直接沿有限条正键用 GKS。也可对各小 $r$ 选更远的固定中转点，使两处都有足够大的完整盒。

## 多片公式

令 $S_1,\ldots,S_m$ 的端点分别在 $Q_{r_i}(o_i)$ 中，$d=\min_{i\ne j}|o_i-o_j|$，$r_*=\max_i r_i\le d/C_0$。设 $m\ge2$ 固定，$\lambda_i=\lambda(S_i)$。定义
$$
 C(S_1,\ldots,S_m)
    =\sum_{I\subseteq[m]}(-1)^{m-|I|}
         \frac{P(\bigcup_{i\in I}S_i)}{\prod_{i\in I}P(S_i)} .
$$
不交使它等于 $E\prod_i(F_{S_i}-1)$。以 $\langle\sigma_{o_1}\cdots\sigma_{o_m}\rangle$ 表原模型矩，则
$$
 \boxed{\left| C(S_1,\ldots,S_m)-
      \left(\prod_i\lambda_i\right)
      \langle\sigma_{o_1}\cdots\sigma_{o_m}\rangle^2\right|
    \le C_m (r_*/d)^\eta\prod_i(q_d/q_{r_i}).}                       \tag{7}
$$
给出所有半宽 $\lfloor d/4\rfloor$ 盒的外部。各片条件独立，分别代入 (4)。每一因子包括误差都由 $C q_d/q_{r_i}$ 控制。至少取一个误差时可再乘 $(r_*/d)^\eta$。余下的是两份独立样本的条件均值积，取期望恰给所列原矩平方。奇数阶的首项消失。

## 选择问题

取一组互异的实三维点 $z_i$ 和正实半径 $R\to\infty$，$o_i=\lfloor Rz_i\rfloor$。同一宽度 $1\le r\le c_{\mathbf z}R$ 的方片写作 $D_i=D_r(o_i)$，并以两片的式子
$$
 B(R,r)=C(D_r(0),D_r(\lfloor R\rfloor e_1))
$$
定标。$c_{\mathbf z}$ 取充分小。由 (3)、(7)，$B(R,r)\asymp(q_R/q_r)^2>0$，且
$$
 \boxed{\frac{C(D_1,\ldots,D_m)}{B(R,r)^{m/2}}
   =\left(\frac{\langle\sigma_{o_1}\cdots\sigma_{o_m}\rangle}{g_R^m}\right)^2
      +O_{\mathbf z}\big((r/R)^\eta\big).}                           \tag{8}
$$
于是以下各项等价，所用切线紧性和逐点矩收敛来自 t13s 的[格距换算](../20261211-tangent-uniqueness/transport/mesh.md)与[分离点步骤](../20261211-tangent-uniqueness/fk/defect.md)，最后换单位见[复评](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)。

1. Comparator C。
2. 对某个共同 $r(R)\ge1$、$r(R)/R\to0$，式 (8) 左侧在每个固定偶数阶、任一互异的有理点组上沿全正实 $R$ 有极限。
3. 对每个这样的点组，
   $$
     \liminf_{\epsilon\downarrow0}\operatorname{osc}_{R\to\infty}
          \frac{C(D_1,\ldots,D_m)}{B(R,r)^{m/2}}=0,
          \qquad r=\lfloor\epsilon R\rfloor .                       \tag{9}
   $$
   其中振荡为上极限减下极限，$\epsilon$ 可以逐点组选取。

确实，(8) 使后两项均等同于所有分离有理点组的归一原矩平方收敛。铁磁非负性允许开平方，奇数阶恒零。沿方差单位的任意切线，轴距一的二点有统一正下界，故换到 $g_R$ 单位的极限也确定。分离有理点稠密，候选输入给分离紧集上的一致矩收敛。无对角质量由两点可积的 Wick 上盖得到，矩确定性与紧性回到全场。反之 C 唯一确定既定方差单位的场律和相应的轴距一单位，故给出这些极限。

**仍待证的是 (9)。** 对逐片选取的微观温度或带负键图不作任何假设。方片上只改变两张原格的配对。允许 $\epsilon$ 固定后先取 $R\to\infty$ 是为了把选择问题交给相距正距离的几何变形。
