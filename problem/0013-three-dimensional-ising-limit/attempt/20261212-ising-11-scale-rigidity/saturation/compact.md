# 一整个质量价区间可以共用紧化选权

* **结论**　[09 端紧化 (1)][abstract] 的非减权可以在任意等度连续的紧参数族上一次选取。原题若有正的硬钉差，按下述候选输入在某个非退化紧价格区间上，可选一簇非零可行极限，使价格和测度对构成紧集，两份细尾共同消失。于是 [并源距离的连续性 (4)][stability] 可用于这一簇，见 (5)。
* **状态**　第一节为直接证明。后续只在 [统一重数稿][price] 的题定模型、价格约定和上游候选前提下使用。没有在不同价格下强迫并源距离为零，未得 C。
* **版本**　09 端 [抽象紧化 (1)–(4)][abstract] 为 `5c3f0bba`、[慢增选权 (1)–(7)][tail] 为 `c4023256`、[联合选权 (1)–(2)][joint] 和 [极限变分 (1)–(8)][station] 为 `d2eddd0d`。10 端 [完整压缩 (1)][compression] 为 `4069585b`、[首个强球 (3)–(6)][cell] 为 `bbad64fb`。[硬钉序 (1)][order] 为 `1576e577`。t16x [饱和等式的条件][equality] 和 [正性 (1)、(7)][positive] 均为 `fb28da8c`。未重验这些前提的全部来源。

## 非减权

设候选集 $\mathcal X$ 非空，$e_j(x)\ge0$，$E(x)=\sum_{j\ge0}e_j(x)\le H<\infty$。取紧度量参数集 $I$，给定一致有界的 $F(d,x)$，要求关于 $d$ 等度连续于全部 $x$。在一致范数下考虑非减权 $a\le q_j\uparrow b$（$a<b$）的完备空间。写
$$
 F_q(d,x)=F(d,x)-\sum_j q_j e_j(x),\quad
 M_q(d)=\sup_{x\in\mathcal X}F_q(d,x),\quad
 D_N(x)=\sum_{j>N}e_j(x).
$$
则稠密 $G_\delta$ 集的权满足
$$
 \lim_{N\to\infty}\lim_{r\downarrow0}
 \sup_{d\in I,\ M_q(d)-F_q(d,x)< r} D_N(x)=0 .
 \tag{1}
$$
对 $\eta>0$，要求某个 $N$ 使
$$
 \inf_{d\in I,\ D_N(x)\ge\eta} (M_q(d)-F_q(d,x))>0 .
$$
这是开条件，空集下确界为正无穷，两项各自对权有共同 Lipschitz 常数 $H$。为证稠密，先任意小幅向常数列 $b$ 移动使 $q_0>a$，取任意小 $0<\lambda<q_0-a$。把 $q_0,\dots,q_N$ 同时减 $\lambda$ 得 $q^{(N)}$，仍属同一权空间。对原候选有恒等式
$$
 F_{q^{(N)}}(d,x)=F_q(d,x)+\lambda E(x)-\lambda D_N(x).
$$
因此
$$
 M_{q^{(N)}}(d)\uparrow \sup_x \{F_q(d,x)+\lambda E(x)\}
 \quad\text{在 }I\text{ 上一致}.
 \tag{2}
$$
逐点收敛只用原候选上 $D_N(x)\downarrow0$，上确界与递增极限可以互换。各上确界共用同一连续模，故由 Dini 定理得到一致性。取 $N$ 足够大使 (2) 的差小于 $\lambda\eta/2$，则 $D_N\ge\eta$ 的候选与新最优值的差至少 $\lambda\eta/2$。这就证明稠密。交 $\eta=1/m$ 后得 (1)。证明中没有对不可数个参数各自的稠密开集求交。

## 接入实际变分

取 [完整压缩 (1)][compression] 的价格，$q=3$ 表示慢增价为四次，层权指数可取 $0<p<1/8$。这里把质量费总系数记为 $d$，不和第一节的权混用。若 [硬钉序 (1)][order] 被违反，先固定见证、同一分离探针、允许域和有限中间剂量。按 [联合选权][joint] 及完整压缩稿的取价顺序，取充分小的正质量价上端 $d_+$、$0<d_-<d_+$，和 $0<\xi<d_-/5$。另取正系数，按上端 $d_+$ 及慢增项两倍上界使见证保留共同正值，分胞奖励非负。固定 $I=[d_-,d_+]$。

在原列的试验 $(t,u)$ 上，先对 $S$ 取 [慢增权][tail]，以 $s_j(u)$ 记含该权的四次平移平均单层项。对第一节取 $a=0,b=\xi$，
$$
 e_0=R_0+\zeta s_0/\xi,\qquad
 e_j=R_j-R_{j-1}+\zeta s_j/\xi\quad(j\ge1).
$$
$F(d,t,u)$ 取
$$
 A(u/t)-b_Y(u)[f]-(d-\xi)|u|-\zeta\sum s_j(u)-(C_0+1)t^2.
$$
扣去 $\sum q_je_j$ 后，除末项外恰为完整压缩的目标，若令
$$
 v_j=q_{j+1}-q_j,\qquad
 S(u)=\sum_j(1+q_j/\xi)s_j(u).
 \tag{3}
$$
确实 $R_j\uparrow|u|$，$w=\sum v_j=\xi-q_0$，故 $\delta=d-w>0$，$w\le\delta/4$。慢增权的额外因子非减且在 $[1,2]$，与原联合选权一致。与 [联合选权][joint] 一样，预限 $|u|,\Lambda(u/t),\zeta\sum s_j$ 于足够大常数。超限处对所有参数和所有权均严格低于零源的硬端值。于是 $E$ 有共同上盖，$F$ 一致有界且对 $d$ 共同 Lipschitz。

按 [联合选权 (2) 前][joint] 和 [完整压缩 (1) 后][compression] 的共同二次增量上盖，取 $C_0$ 使全部允许权下 $0\le M_t(d)-M_0(d)\le C_0 t^2$，这里 $M_t$ 不含末项惩罚。常数只需共同的系数上界、$d_--\xi$ 的正下盖以及已固定的两表和探针。于是扣除惩罚的联合上确界为 $M_0(d)$。应用 (1) 选一份 $q_j$ 后，只要 $d_n\in I$、$t_n\downarrow0$，且试验在各自 $d_n,t_n$ 下的最优值缺口趋零，就有
$$
 \lim_{J\to\infty}\limsup_n
  \left(|u_n|-R_J(u_n)+\sum_{j>J}s_j(u_n)\right)=0 .
 \tag{4}
$$
后项乘 (3) 的因子也成立。若再有共同的 $Y$ 活跃梯度下盖，则 [抽象紧化 (4)][abstract] 对每个平移作，再对平移取平均，给出三点能量的共同尾紧。这里没有在 (4) 中由质量损失单独推出三点能量尾。

## 一簇闭合的极限

以下说明取哪一簇，避免使用任意变化价格的任意近极值列。取预定 $t_n\downarrow0$。对每个 $d\in I$，按 [联合选权][joint] 末段在密度有上限的类中精确极大，再固定 $d,t_n$ 放宽上限和支撑内缩。取足够靠后的一个 $u_{n,d}$，使原目标缺口至多 $1/n$，还保持该稿 (2) 的 $-DA(h)[h]\le C t_n^2$，$h=u_{n,d}/t_n$。常数可取统一，因为 [逐位置式 (5)][tail] 中 $Y$ 的梯度及奖励有共同上盖。有限上限极大点的向下变分给共同的 $Y$ 活跃梯度下盖和 [首个强球 (4)][cell] 的同一质量模。对 [首个强球 (6)][cell] 证明所需的例外量，可要求前 $n$ 个预定的充分小门槛全部满足。每一门槛下的最小半径由 $t_n$ 和共同质量模给出，排除首个强球的半径界只依门槛和这些共同常数。这一步允许对不同 $d$ 选择不同的放宽程度，未要求 $u_{n,d}$ 对 $d$ 可测。

在 $I$ 与有共同质量上界、支于 $\overline D$ 的有限正测度弱拓扑之积中，取
$$
 \mathcal K=\bigcap_{m\ge1}\overline{\{(d,u_{n,d}\,dx):n\ge m,\ d\in I\}}.
$$
它紧，投影覆盖 $I$。每个点由某列 $d_n\to d$、层号趋于无穷的上述输入实现。共同质量上盖使将参数改回 $d$ 的目标损失为 $o(1)$，相应上确界也共同 Lipschitz。仍有 $-DA(h)[h]=O(t_n^2)$，因为 $A$ 与 $d$ 无关。又由 (4)、活跃下盖、首个强球选择和完整压缩中的总胞荷上盖，保留 [极限变分 (1)][station] 及 [等式稿所列输入][equality]。非零性由共同正值与分离探针的质量 Lipschitz 界得到。固定层传递之后，$\mathcal K$ 的两份细尾也各自共同趋零，可先传任意有限尾段再单调穷竭。

这里仅需固定 $d$ 下的目标缺口为 $o(1)$。[极限变分 (7)][station] 用的是独立保留的 $-DA(h)[h]$ 界，[压缩 (2)][compression] 在固定层先送原列极限，故无需把参数误差缩小到 $o(t_n^2)$。由 [正性 (1)、(7)][positive] 的候选链，$\mathcal K$ 的各点均可使用 [统一重数][price]、[并源判别][union] 及 [连续性 (4)][stability]。

## 从并源距离得到的限制

在 $\mathcal K$ 上取 [统一重数 (3)][price] 中的 $N$。对每个固定 $r>0$ 存在 $\varepsilon(r)>0$，使任意 $N+1$ 份这样的源，若对应价格两两相距至少 $r$，则
$$
 \boxed{\qquad
 \max_{i,j} \big[2C(\mu_i+\mu_j)-C(\mu_i)-C(\mu_j)\big]\ge\varepsilon(r).
 \qquad} \tag{5}
$$
反设便由紧性、[饱和差 (3)][stability] 的一致逼近及固定剂量传递，取到 $N+1$ 份属于同一等价类的极限，其价格仍两两相距至少 $r$，矛盾。

未能推出反向。若在另一变分里把各份原质量到第 $J$ 层的比例强制夹在正上下界，固定 $J$ 的微替换仍可尝试，然而 $J\to\infty$ 时可行候选集发生变化。此时 (2) 的同一候选集及参数共同连续模都尚未给出。若从开始就逐位置夹住原质量比，又不能直接对一侧单独做微替换，逐份饱和斜率等式失去现有依据。因此没有用联立标签的方式宣称得到了同一零集族。也没有排除只保留单调成本的替代目标。下一步需要实际两侧探针之间的独立比较。

[price]: price.md
[union]: union.md
[stability]: stability.md
[abstract]: ../../20261211-ising-c4-09/audit/compact.md
[tail]: ../../20261211-ising-c4-09/polar/tail.md
[joint]: ../../20261211-ising-c4-09/diffuse/joint.md
[station]: ../../20261211-ising-c4-09/diffuse/station.md
[compression]: ../../20261211-ising-c4-10-replica-coupling/tilt/compression.md
[cell]: ../../20261211-ising-c4-10-replica-coupling/tilt/cell.md
[equality]: ../../20261211-ising-kac-fold/response/equality.md
[positive]: ../../20261211-ising-kac-fold/response/positive.md
[order]: ../../20261211-ising-c4-09/polar/order.md
