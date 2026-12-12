# 相对秩连续性和软约束

本节的 $p_j$ 为题面秩 $j$ 的相对物理压力 $j^{-2}\log Z_{j,m}^s$，固定 $m>0$。取 $\beta$ 在正紧区间 $I$。定义
$$
 H^{[\lambda]}_{j,m}=H^{\rm amb}_{j,m}+\lambda\mathcal C_j/j,\qquad
 P_j^{[\lambda]}=j^{-2}\log\operatorname{Tr}_{\rm amb}e^{-\beta H^{[\lambda]}_{j,m}} .
$$
$\lambda=\infty$ 表示限制到 $\mathcal C_j=0$，即物理问题。所有算符都用完整相对费米模块，无玻色中心、无基态能扣除。写 $\mathscr N_j^{[\lambda]}(E)$ 表示相应的累计谱维数，含端点与重数。

## 定理

令 $a=1/8000$。在每个充分小的**固定** $\theta>0$ 下，
$$
 \begin{aligned}
 \limsup_{n\to\infty}\,
 \sup_{\substack{\beta\in I,\, |N/n-1|\le\theta/4\\
                  1/\theta\le\lambda\le\infty}}
       (P_N^{[\lambda]}-p_n)
    &\le C_{m,I}\theta^a\log(e/\theta),\\
 \mathscr N_N^{[\lambda]}(x N^2)
    &\le\exp(C_{m,D}\theta^a n^2)\,
         \mathscr N_n^{[\infty]}((x+C_{m,D}\theta^a)n^2)
         \qquad(0\le x\le D).
 \end{aligned}
\tag{1}
$$
第二行对同一秩比例、同一罚项范围及所有 $n\ge n_0(m,D,\theta)$ 成立。这里所证明的是先取秩极限的模，未给出与 $\theta$ 无关的起始秩。第一行也可由第二行及统一能量尾界推出。推论有

* 对任意 $N/n\to1$，两秩的物理压力差趋零，在 $I$ 一致。物理基态密度差也趋零，累计计数的两个方向可加趋零的能量密度缓冲和趋零的对数密度损失。
* 对任意 $\lambda_n\to\infty$，同秩 $P_n^{[\lambda_n]}-p_n\to0$，在 $I$ 一致。亦有
  $$
  0\le\limsup_n\sup_{\beta\in I}
   (P_n^{[\lambda]}-p_n)\le C_{m,I}\lambda^{-a}\log(e\lambda)
   \quad(\lambda\text{ 固定且充分大}).
  \tag{2}
  $$
  于是若能在任一无界固定罚项参数序列上证明环境压力各自有全秩极限，物理压力也有极限。未假设有这种罚项极限。
* 若任意秩 $n$ 环境态满足 $\langle H^{\rm amb}_{n,m}\rangle\le C n^2$，$\langle\mathcal C_n\rangle=o(n^3)$，则同秩有
  $$
    S(\rho_n)-\beta\operatorname{Tr}\rho_n H^{\rm amb}_{n,m}
       \le\log Z_{n,m}^s+o(n^2).
  \tag{3}
  $$
  取缓慢趋于无穷的 $\lambda_n$ 使 $\lambda_n\langle\mathcal C_n\rangle/n^3\to0$，由带罚项的 Gibbs 原理即可。更强的熵和能量分项结论见文末。

这些是固定正质量下的纸面证明，不用旧全局红外热覆盖、低温量子引力推断或任何五阶分支排斥。

## 从任意源秩到目标秩

取
$$
 q=\lfloor\theta n\rfloor,\qquad p=n-q,\qquad r=N-p .
$$
对题设范围有 $r\asymp\theta n$、$\theta/2\le q/p\le2\theta$。先从源 $N$ 向下取真实角块，再向上嵌入 $p+q=n$。**两个方向都可这样做**，特别是源与目标相等或源较小时。先说明对色不变密度 $\rho_N$ 所需的条件和预算。记 $H=H^{\rm amb}_{N,m}$，假定
$$
 \langle H^2\rangle\le C_0 N^4,\qquad
 [\rho_N,H]=0,\qquad
 \langle\mathcal C_N\rangle\le C_0\theta N^3 .
\tag{4}
$$
取左上 $p$ 阶无迹块的玻色、费米边缘态 $\tau$，其余自由度记为外部。则有
$$
 \begin{aligned}
 \langle H^{\rm amb}_{p,m}\rangle_\tau
       &\le\langle H\rangle_{\rho_N}+C N r,
 & S(\tau)&\ge S(\rho_N)-C N r,\\
 \langle\mathcal C_p\rangle_\tau&\le C\theta p^3,
 & \langle\mathcal N_{\rm ext}\rangle_{\rho_N}&\le C N r.
 \end{aligned}
\tag{5}
$$
外部占据数是按秩 $N$ 的频率一振子及所有外部复费米模计算。左上角能量、位置四阶矩及外部占据数的[降秩证明](../two-way-rank.md)只需一体密度和位置分布共轭不变、$H$ 的本征态混合与二阶矩界。那里的 $\mathsf b_p$ 估计曾使用逐向量不变性，这里舍去。外部占据数期望界给出外部熵 $O(Nr)$，次可加性给内部下界。

对 Casimir 用[角块 Gauss 二矩证明](../near-linear-rank.md#双向角块)。中间插入的随机投影写作 $(p/N)I+P_0$，$P_0$ 部分仍给 $C N^2r$。具体地色群不变使任一固定角块的平均平方等于 Haar 角块平均，去掉外层投影和去迹后 $P_0$ 的各向同性二矩只需 $\langle\sum_b P_b |X|^2 P_b\rangle\le C N^4$ 和费米 CAR 的逐元界。前者对 $H$ 本征态用半径乘子再按 (4) 平均即得。标量部分现在给全环境 Gauss 生成元的压缩乘 $p/N$，平方上界为 $\langle\mathcal C_N\rangle$。将两项的和平方用二倍各自平方控制，得到 (5)。这一推广允许源密度有实际非零的总电荷。

## 界的量级

在[固定比例构造](scale.md)至[嵌入](lift.md)中取 $s=\theta^{-1/800}$，固定 $\theta$ 后令 $p$ 足够大。记录各项以说明 (1) 中的指数。所有误差以下均已按能量或熵除以 $p^2$，不含固定 $\theta$ 下的 $o_p(1)$。

* [相位](phase.md)引入的能量至多 $C(t+t^2s^{294})$，好支的损失概率 $O(s^{-1/10})$，IMS 配分在归一化前的梯度平方增量 $O_s(1)$。归一化后能量损失 $O(s^{-1/10})$，熵损失 $O(s^{-1/10}\log(es))$。
* [消荷](transfer.md)的能量至多 $C(d\sqrt\theta+d^2\theta)$，外标签和载体的熵损失 $O(\theta(1+|\log\theta|+d))$。$d\le C s^{347}$。
* [法向嵌入](lift.md)的成功率损失至多 $C s^{-1/2}$，熵另损失至多 $C s^{-1/2}\log(es)$ 加同阶标签代价。把动能新增梯度的平方积分除以 $p^3$，得 $O(s^2(\theta d^2+s^2t^2+\theta)+s^{-8})$。保留交叉项后取平方根，另有 $O(s^{-1/2}/H_*)$ 的形算符损失。势能代价至多 $C(\theta+s^{-1/2}+\sqrt\theta s^{20}+\theta s^{40})$。这里使用 $\theta=s^{-800}$。
* 角块、中心振子和 $N,p,n$ 的能量密度换算损失 $O(\theta)+o_p(1)$，因为各能量绝对值在归一化后有界。上述各式的 $o_p(1)$ 在固定 $\theta$ 下对满足 (4) 的所有源一致。

合起来得到能量密度损失 $O(\theta^a)$、熵密度损失 $O(\theta^a\log(e/\theta))$。此前对数取值的证明只需 $\log(e/\theta)\le s^{1/4}$ 和 (2) 类高斯尾随 $p$ 消失。新参数满足全部这些条件。

## 热态

对源取 $H^{[\lambda]}_{N,m}$ 的 Gibbs 态，$\lambda=\infty$ 时直接用物理 Gibbs 态。它与 $H$ 对易，且色不变。由[振子热迹上界与不变高斯下界](../two-way-rank.md#共同界)，对所有 $\lambda\ge0$ 温度紧区间上的对数配分函数均在 $\pm C N^2$ 之间。带罚项的正能量尾至多 $\min(1,\exp(CN^2-\beta E/2))$。$H$ 与 Casimir 强对易，$H\ge-C_m N^2$，故 (4) 前两式成立。有限 $\lambda$ 时 $\langle\mathcal C_N\rangle\le C N^3/\lambda$ 给出最后一式。取角块并用 (2) 的[态嵌入](lift.md)得到 $\rho'_n$，代入物理 Gibbs 原理，舍去非负罚项即得 (1) 第一式。实际上右边比较中还可从物理压力中扣去 $\beta\lambda\langle\mathcal C_N\rangle/N^3$，另计 $O(\theta)$ 的归一化误差。

## 累计计数

设 $M=\mathscr N_N^{[\lambda]}(xN^2)>0$，源取该子空间的最大混态。$H\ge-C_m N^2$，故 (4) 以仅依赖 $m,D$ 的常数成立。应用前述构造，但保留目标的九个中心振子，并在最后保留全部标签。所得归一化态记 $\zeta$。能量至多 $(x+C_1\theta^a)n^2$。在该完整 singlet 空间令 $\Pi$ 为能量不超过 $(x+(C_1+1)\theta^a)n^2$ 的投影。由下界 $-C_m n^2$ 和 Markov 不等式，
$$
 \operatorname{Tr}(\Pi\otimes I)\zeta\ge c_{m,D}\theta^a .
\tag{6}
$$
仅有熵下界不够把 (6) 变为累计计数。下面在同一个实际构造上控制算符上界。

从源到 $\zeta$ 固定本次归一化的标量，故所有阶段可看作正线性操作，归一化放大倍数之积至多四。先在源的外部空间保留占据数 $\le J=\lceil\sqrt\theta n^2\rceil$ 的投影，再按原构造取边缘态。因偏迹会消去不同外部投影间的非对角块，所得内部态是原态的正子密度，迹损失 $O(\sqrt\theta)$。投影按外部总占据数，故仍与 $U(p)$ 联合作用相容。被保留的外部维数
$$
 D_B\le 2^{8l}\binom{9l+J}{J},\qquad l=N^2-p^2=O(\theta n^2).
$$
于是边缘态 $\le D_B I/M$。添加纯中心或 $Z_2$、酉平均、好支乘法这些操作保持该上界，只在好支归一化时乘前述标量。

在交织分解处仅保留 $j_\lambda\le J$ 的权，此处下标 $\lambda$ 是最高权，和罚项参数无关。由[转移](transfer.md)的 $p j_\lambda\le\mathcal C_\lambda$，被去掉的质量也至多 $C\sqrt\theta$。不同权已经分块，所以这仍产生正子密度。每权去掉载体最大混态，至多把算符上界放大 $\dim V_\lambda$ 倍。此后每个操作到带标签目标都是等距或收缩，包括各 $\alpha$ 的分割和截断。由此得到 $\zeta_0\le\zeta$，满足
$$
 \operatorname{Tr}(\zeta-\zeta_0)\le C\sqrt\theta,\qquad
 \zeta_0\le (4 D_B/M)\max_{j_\lambda\le J}\dim V_\lambda\, I .
$$
标签空间的总维数 $D_T$ 由所保留的各权的 Schur 模维数之积求和再乘 $2^L$。按[转移式 (8)–(9)](transfer.md)的逐权二项式界，
$$
 \log(D_B D_T\max_{j_\lambda\le J}\dim V_\lambda)
 \le C n^2\sqrt\theta (1+|\log\theta|+d)+O_\theta(\log(en)).
$$
右端至多 $C\theta^a n^2$，因为 $d\le C \theta^{-347/800}$，且 $1/2-347/800>a$。由 (6)，在 $\theta$ 充分小时 $\zeta_0$ 对 $\Pi\otimes I$ 的迹至少为 $c\theta^a/2$。中心振子的总占据数在 $\Pi$ 上至多 $C_{m,D}n^2$，故
$$
 \operatorname{rank}\Pi\le C_{m,D}(1+n^2)^9
      \mathscr N_n^{[\infty]}((x+(C_1+1)\theta^a)n^2).
$$
与 $\zeta_0$ 的算符上界及标签总维数合并，吸收各对数项就得到 (1) 第二式。取物理基态作阈值时可先用不变高斯的能量上界选固定 $D$，以及[自旋平方和](../moving-parameter.md)给基态非负。两秩互换后仍可取趋零的 $\theta$，故得基态密度的双向结论。

## 一般态的分项比较

若 $N/n\to1$ 且源为任意环境密度，
$$
 \langle H\rangle=O(N^2),\qquad
 \langle\mathcal C_N\rangle=o(N^3),
$$
则在目标秩 $n$ 有物理态同时满足
$$
 \langle H_{n,m}\rangle\le\langle H\rangle+o(n^2),\qquad
 S_{\rm out}\ge S_{\rm in}-o(n^2).
\tag{7}
$$
先按 $U(N)$ 平均并在 $H$ 的本征值间去相干，两期望保持，熵不减。可先取有限合并投影再取极限，或直接用分块熵不等式。固定 $D$ 截掉 $H>DN^2$ 部分，质量 $\delta_D\le C/D$，归一化后能量不增，Casimir 至多增为 $(1-\delta_D)^{-1}$ 倍。被丢弃部分的未归一化振子占据数期望 $O(N^2)$，由强制性得到，故与[截断熵证明](lift.md#截断熵与去标签)相同，熵密度损失至多 $C\delta_D\log(e/\delta_D)+o_N(1)$。在剩余态上先固定 $\theta$，取 $n$ 足够大使 (4) 成立，套用 (5) 与嵌入。先令秩趋无穷，再让 $\theta\to0$，最后令 $D\to\infty$，对两个损失之和作对角选择即得 (7)。

## 对原题的限制

(1) 排除了相对秩差趋零时的非消失压力振荡，也把规范投影的代价转成固定系数的局部多项式罚项再令系数趋大。它仍容许 $\sin(\log n)$ 一类的跨倍秩振荡。式 (7) 的误差是 $o(n^2)$，无法直接区分同一热压处不同能量密度的共存。尤其未推出任意固定正质量的全序列能量极限，亦未给出无质量低温的精确系数。
