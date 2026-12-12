# 稀疏局部观测的整张联合律只认一阶磁响应

对象是三维最近邻临界零场自由态。采用[相对投影 (1)](extremal/order.md)、t13s 的[有号投影][signed]、[全尺度估计][scale]及[实场赔率][post]。以下比较的是**输出的整个联合概率律**，可以有任意多位信息。允许总信号强度按一个小正幂发散。只给定输出以后逐个比较最坏图样，会丢掉本页需要的均方消去。

## 设定与结论

先在一张全格工作，也允许固定有限张相互独立的全格，标号 $\ell=1,\ldots,m$。第 $\ell$ 张的物理格宽为 $1/R_\ell$。在单位体立方内的规则 $n\times n\times n$ 阵列中心 $z_i$ 取 $N=n^3$ 个观测位置，绕每个中心在每层取半径 $r_\ell\ge1$ 的格盒，移动到最近格点，记多层整盒记录为 $\xi_i$。取
$$
  b=\max_\ell nr_\ell/R_\ell,\quad
  d_\ell=g_{R_\ell}/g_{r_\ell},\quad
  D=\max_\ell d_\ell,\quad K=ND^2,\qquad g_l^2=G(\lfloor l\rfloor e_1).
$$
要求 $b$ 充分小。允许预先固定一份离阵列各点有统一物理正距 $a$ 的任意外部自旋记录 $E$。所有常数除原模型外可依赖 $m,a$。先只给出有限记录，允许极稀有图样，最后可取给定整个远外域的版本。

对每一位置给两枚 Markov 核 $k_i^0(dy\mid \xi_i),k_i^1(dy\mid \xi_i)$。给定全部自旋后，各点以独立私有随机数测量。用 $P^0,P^1$ 表这两种测量各自的 $N$ 个输出的联合律。核可随位置与两格宽改变。$E_0$ 指**不固定外部资料**的原始乘积期望。假定两核的单点输出律相同，记为 $\nu_i$。有限输入使每核对 $\nu_i$ 有密度，仍写 $k_i^a(y\mid\xi_i)$。令
$$
 \begin{aligned}
 L_{i\ell} &=g_{r_\ell}\lim_{|v|\to\infty}
        \frac{E_0[\sigma_v^\ell\mid \xi_i]}
             {G(v-o_{i\ell})},\\
 \omega &=\max_{i,\ell}\operatorname{ess\,sup}_{y}
          |E_0[(k_i^1-k_i^0)(y\mid\xi_i)L_{i\ell}]|.
 \end{aligned}                                                       \tag{1}
$$
$o_{i\ell}$ 为该格盒中心。$L_{i\ell}$ 的上确界由有号投影一致控制。$\omega$ 就是输出后验的归一远端磁荷之差。

**定量结论。** 对某个固定 $\gamma>0$，逐份外部记录有
$$
       \boxed{\qquad
       \|P^1(\cdot\mid E)-P^0(\cdot\mid E)\|_{\rm TV}
            \le C\,(\omega+b^\gamma)\,(\sqrt K+K^{3/2}).
       \qquad}                                                       \tag{2}
$$
输出空间可取任意标准 Borel 空间，一层输出可带连续噪声。核本身不必保序，对某些自旋图样可以为零。公式适用非平移不变的仪器。输出后的联合加工可任意选择，测量本身目前只取上述条件独立式。特别地，两种观测若 $\omega=0$，$K\le b^{-\eta}$ 且 $0<\eta<2\gamma/3$，整张观测表和全部外部记录的联合律的总变差趋零。

## 一次改变旁边的一枚记录

写 $\rho_{ij}=|z_i-z_j|_\infty$，$B_{ij}=\max_\ell g_{\rho_{ij}R_\ell}^2/g_{r_\ell}^2$，有
$$
  B_{ij}\le C D^2\rho_{ij}^{-p},\quad
  \sum_{j\ne i} B_{ij}\le C K,\quad
  \sum_{j\ne i} B_{ij}^2\le C K^2/N,\qquad p<3/2.                    \tag{3}
$$
二幂分距离并用[严格幂][upper]即可，末式用 $2p<3$。

固定位置 $i$，$F(\xi_i)$ 满足
$$
      E_0 F=0,\qquad E_0|F|\le 2,\qquad
              |E_0 F L_{i\ell}|\le\omega\quad(\ell=1,\dots,m).
$$
置 $\delta=\omega+b^\gamma$。对 $i$ 以外任意子集的完整记录及 $E$ 作条件。则
$$
 \begin{aligned}
 |E[F\mid E]|&\le C\delta D,\\
 \operatorname{osc}_{\xi_j}
       E[F\mid E,\text{所选的其他记录},\xi_j]&\le C\delta B_{ij}
                                       \qquad(j\ne i).
 \end{aligned}                                                       \tag{4}
$$
“其他记录”不含 $i,j$。第一式直接用[有号投影][signed]逐层相乘。每层密度偏一至多 $C d_\ell$，一阶项受 $\omega$，两层交叉项至多 $C D^2$。$\gamma$ 取小于投影余幂和 $g_s/g_r$ 的严格衰减幂。

第二式先固定其余层，变化第 $\ell$ 层。将其它层的内盒记录按当前条件律积掉。各层在 $i$ 处的条件密度相对原边际偏一至多 $C b^\alpha$，$\alpha>1/2$ 为 $g$ 的衰减幂，因为最近的另一记录也在至少 $cR_\ell/n$ 以外。故积掉后函数的一阶绝对矩至多常数，本层 $L_{i\ell}$ 配对至多 $\omega+C b^\alpha$。

在本层给出中心 $o_{i\ell}$ 距离 $c_a R_\ell/n$ 的完整界面，$c_a$ 足够小。由[相对投影 (1)](extremal/order.md)，两张有序界面图样之间该函数条件均值的差的绝对值，至多为 $C\delta/g_{r_\ell}$ 乘中心自旋的条件均值差。将 $j$ 改成全正时的界面律和任一指定图样时的界面律可单调耦合。故同一不等式对 $j$ 的这两次给定仍成立。把中心均值差用 $j$ 全正与全负时的差上盖。由 [Ding–Song–Sun][dss] 移去其它站上的共同场，GKS 恢复所删的键，再以[一盒钉正的单点响应][hit]上盖，该差至多
$$
                    C\,g_{\rho_{ij}R_\ell}^2/g_{r_\ell}.
$$
这给所需的 $C\delta B_{ij}$。任意两图样经全正比较，各层依次处理。这里至关重要的是相对投影的误差乘**实际中心变化**，若只能付到最近界面的磁臂，远处 $j$ 的额外衰减就会丢失。

对不要求 $E_0 F L_{i\ell}$ 很小的函数，(4) 仍可用 $\delta=C$。再由同样的实场赔率，两枚内盒 $\xi_i,\xi_j$ 给定 $E$ 和其它全部内盒后，条件联合密度相对条件边际乘积偏一至多 $C B_{ij}$，这是先去掉所有共同钉值，再在两处分别用[两盒接线比较][mix]。所有出现的条件律都是在给出**完整自旋**以后计算。

## 插值与对角项

逐点插值 $k_i^t=(1-t)k_i^0+t k_i^1$，记 $F_i(y,\xi_i)=(k_i^1-k_i^0)(y\mid\xi_i)$。对 $\nu_i$ 几乎处处的每个 $y$，$F_i$ 正好满足 (4) 的假设。下文 $E$ 固定，$E_t$ 表在该条件律下加上全部 $t$ 仪器的期望。置 $\xi_{-i}=(\xi_j)_{j\ne i}$，
$$
 a_i(y)=E[F_i(y,\xi_i)\mid E,\xi_{-i}],\qquad
 p_i(y)=E[k_i^t(y\mid\xi_i)\mid E,\xi_{-i}],\qquad
                   W_i=\frac{a_i(Y_i)}{p_i(Y_i)} .                 \tag{5}
$$
由单盒到最近已知区域的密度比较，$1/2\le p_i(y)\le2$。将 $\xi_{-i}$ 逐盒揭示，(4) 给初值及每次鞅差的确定上盖，由 (3) 得
$$
   E|a_i(y)|^2\le C\delta^2(D^2+K^2/N),\qquad
   E_t|W_i|^2\le C\delta^2(K+K^2)/N.                               \tag{6}
$$
后一式是先按 $p_i(y)\nu_i(dy)$ 积分。由于 $|a_i(y)|\le C\delta b^\alpha$（将 (4) 首式中远域改到最近已知距离），用 (4) 同时估计分子和分母，得
$$
          \operatorname{osc}_{\xi_j}\,[a_i(y)/p_i(y)]
                                      \le C\delta B_{ij}.           \tag{7}
$$

对任一输出函数 $|T|\le1$，有限乘积求导，在第 $i$ 项中先条件到 $E,\xi_{-i}$，其它仪器仍正常抽取，则
$$
                \frac d{dt}E_t T=E_t[T\textstyle\sum_i W_i].        \tag{8}
$$
即使仪器有零概率项也成立，(5) 的分母已在内盒变量上积分，正下界不需要对原核逐项成立。

## 非对角项

记 $w_i=E_t[W_i\mid E,\xi_1,\ldots,\xi_N]$。不同仪器的私有随机数独立，故 $E_t W_iW_j=E w_iw_j$。并且
$$
       E[w_i\mid E,\xi_{-i}]=0,\qquad
                 \operatorname{osc}_{\xi_j}w_i\le C\delta B_{ij},   \tag{9}
$$
首式用 $\int a_i\,d\nu_i=0$，第二式由 (7) 和对给定 $\xi_i$ 的核积分。

固定 $\mathcal D=(E,\xi_{-\{i,j\}})$，取 $\bar w_i=E[w_i\mid\mathcal D,\xi_i]$，$\bar w_j$ 类同。由两次条件中心化，
$$
 E w_i w_j= E[(w_i-\bar w_i)(w_j-\bar w_j)]-E[\bar w_i\bar w_j].
$$
首项由 (9) 至多 $C\delta^2 B_{ij}^2$。两份 $\bar w$ 给定 $\mathcal D$ 后中心化，且各只读其中一张完整记录。故第二项绝对值由 (4) 后的双盒密度比较和 Cauchy 至多
$$
           C B_{ij}\|w_i\|_2\|w_j\|_2
               \le C\delta^2 B_{ij}(K+K^2)/N .
$$
对 $i,j$ 求和，用 (3)、(6) 得 $E_t(\sum_i W_i)^2\le C\delta^2(K+K^2+K^3)$。对 (8) 用 Cauchy，再对 $t$ 积分，得 (2)。固定外记录的无限版本用条件鞅极限，或先对任意有限个外部事件使用统一估计。

## 两个直接用途

* **只报磁荷。** 在每个 $\xi_i$ 内保留向量 $(L_{i1},\ldots,L_{im})$。给定这个向量，按单位置未钉值的边际独立补抽整份 $\xi_i$。这与直接读取全部原记录相比，(1) 中 $\omega=0$。也可以将向量量化，格宽为 $\varepsilon$ 的各坐标费用至多 $\varepsilon$。故在 (2) 小量区间，任意多枚稀疏块内高维数据在联合总变差意义下可这样再生，允许全部稀有图样及整个远端记录参与最后的检验。
* **中性观测。** 若输出后的每层磁荷为零，整张输出表都可以换成各自边际的独立积，包括与外部记录的独立。输出不限于翻号偶的函数。与[有限接点权比较][sparse]不同，此处比较观测数据本身，也允许 $K$ 按小幂发散。若粗细两层的联合观测只保留**一个**非零线性组合的响应，(2) 只能将它换成有相同各层响应的另一个仪器，不能直接换成独立报告。

本页的两套仪器作用于同一组临界先验，尚不能把两种格宽的先验直接相互替换。跨格距比较仍需控制至少一阶磁响应的去向。

[scale]: ../20261211-tangent-uniqueness/higher/bootstrap.md
[upper]: ../20261211-tangent-uniqueness/rigidity/upper.md
[signed]: ../20261211-tangent-uniqueness/higher/signed.md
[mix]: ../20261211-tangent-uniqueness/fk/mixing.md
[post]: ../20261211-tangent-uniqueness/box/posterior.md
[hit]: ../20261211-tangent-uniqueness/core/hit.md
[sparse]: ../20261211-tangent-uniqueness/higher/sparse-gluing.md
[dss]: https://arxiv.org/abs/2107.09243
