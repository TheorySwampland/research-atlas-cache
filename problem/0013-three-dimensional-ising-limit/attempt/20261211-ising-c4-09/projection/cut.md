# 小总磁荷的任意固定切面三次式

本端 ising-09，Lacia。候选，针对 01 端[磁荷比值首次接触 (1)](../../20261211-c4-01-dilation-order/terminal/ratio.md)。采用 05 端[任意壁 (1)、(10)][wall]及[原格传递][lat]，本端[逐系数分离 (3)–(5)](../rank/distance.md)，01 端[均分磁荷 (3)][mu]及[三点核 (3)][kernel]，各自的前提照旧。这里要求宿主直径尺度的归一**总磁荷**趋零，各子窗的首根、密度、局部归一荷及二点能量无须一致上盖到小量。保留极限荷中的原子。

## 陈述

$X_n\to X$ 是题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的实际磁切线的正常数倍，$g_n(1)\asymp1$，$g_n(s)^2=K_{X_n}(s e_1)$。取共同收敛子列，固定正尺度上的二点根及互异点的三点磁荷核均收敛。写 $J_n$ 为首根前的虚磁荷，约定一次项为总质量，$F_n$ 为首根倒数。$v_n$ 是非负有界体窗，支在固定盒 $Q$，各窗分别有界即可。设
$$
       F_n(v_n)<1,\qquad 0<b_n=J_n(v_n)\longrightarrow0,\qquad
       d\nu_n(x)=b_n^{-1}\int_0^1 DJ_n(t v_n)[v_n(dx)]\,dt
                    \ \Longrightarrow\ d\nu(x).                  \tag{1}
$$
积分的意思是将 $v_n$ 在所测集合上的限制作为方向。$\nu_n,\nu$ 为概率。对固定分区 $\mathcal A$ 定义
$$
    D_n(\mathcal A)=J_n(v_n)-\sum_{A\in\mathcal A}J_n(v_n|_A).
$$
令 $p_X$ 为 $[z^3]J_X(zf)$ 的对称积分核，两个位置相同、第三个不同时按 $3p_X(x,x,y)=K_X(x-y)$ 取值，三重对角本页不读。因最近对融合，离开三重对角有连续延拓，$0\le p_X\lesssim g_X(\operatorname{diam})^2$。沿子列有三组满 Lebesgue 测度的坐标集，使由其中任意有限多张坐标面切开的任意分区（各部分可合并）均满足
$$
 \boxed{\begin{aligned}
     \lim_n b_n^{-1} J_n(v_n|_A)&=\nu(A),\\
     \lim_n b_n^{-3}D_n(\mathcal A)
       &=\int_{\{x,y,z\ {\rm 不全在同一部分}\}}
                           p_X(x,y,z)\,d\nu(x)d\nu(y)d\nu(z)<\infty .
 \end{aligned}}                                                     \tag{2}
$$
子列可为有限多侧共同提取。若只指定任一固定形状的有限网格，几乎每个平移上的第二行也按平移变量依测度收敛。应用只需要子列版。

## 好切面与固定分区的计数

固定 $\beta<a<1$，$\beta$ 是共同滑动上幂。对第 $j$ 轴，核 $|x_j-u|^{-a}$ 在任意固定有界 $u$ 区间中可积，按 $x$ 一致可去掉宽度趋零的尾。先截高再用弱收敛，故 $\int |x_j-u|^{-a}d\nu_n(x)$ 在该区间按 $L^1(du)$ 收敛至对应的 $\nu$ 积分。取子列后几乎处处收敛。取同时对三轴及所需各场成立的子列。只用使上式有共同有限上盖的位置，因而面上 $\nu$ 质量为零。外包盒选大一圈，永远离源正距。

每行先在充分细的原格上操作。以下把站角乘过格胞单位 $U$，远端泛函用 $l=\ell/U$，壁费中原格二点根乘回 $U$。在 (1) 固定 $n$ 时，格近似的均分荷测度弱收敛到该行测度。确实对任何连续测试用相同测试乘格胞方向，逐项传递，首根前的严格余量及单腿正分式控制余项，也可在正方向微增后用正系数控制。对每行再沿格列取子列，前段的 $L^1$ 论证保证几乎每张面同时保留对应的负幂积分上盖。格点到切面的距离按一格截低，移到最近格点层只改固定倍。删掉用作壁的一层站不影响固定窗的极限，由有界密度及二点可积性。删减只令均分荷减小。将各行的满测集取可数交。故可在每份固定试验上沿格列取极限，无须任何随 $n$ 一致的格逼近速度。

给定上述有限分区的壁并 $S$，含大外壁。给每部分 $i$ 写 $q_i=J_n(v_n|_i)$，及
$$
           A_i=E[\exp(i\sigma(v_n|_i))\mid S]/M(v_n|_i)
                                      =1+e_i+i o_i .
$$
在此式的指数和因子中 $i$ 作虚数单位，作下标时表示部分。$e_i,o_i$ 居中，$l(o_i)=q_i$。引入
$$
       H_i=\int_{i} \big(1+d(x,S)^{-\beta}\big)\,d\nu_n(x).
$$
由限制窗均分荷受整窗均分荷在该区内的限制上盖，结合任意壁和[全盘估计 (1)](../rank/full.md)，有
$$
           \|o_i\|_\infty\lesssim b_n H_i,\qquad
           \|e_i\|_\infty\lesssim b_n^2 H_i^2 .
$$
这些式子按原格对应量及其上极限读取。最近邻性给条件独立，故任意部分集 $I$ 上的荷恰为
$$
        \frac{l(\operatorname{Im}\prod_{i\in I}A_i)}
                    {E\operatorname{Re}\prod_{i\in I}A_i}.           \tag{3}
$$
宿主有界，$|l(V)|\le C_Q\|V\|_\infty$ 用[有号投影][signed]。分母为 $1+O(b_n^2)$。把 $o_i$ 记一次，$e_i$ 记两次，分子只含奇次。分母唯一涉及单个部分的项是常数。分式展开至三次，余项 $O_{\mathcal A}(b_n^5)$。一次恰为 $\sum q_i$，其余每项至少涉及两个部分。于是 $D_n(\mathcal A)=O_{\mathcal A}(b_n^3)$。又 $0\le b_n\nu_n(A)-q_A$ 且这些差之和等于 $D_n(\mathcal A)$，得到 (2) 第一行。

以 $J_I$ 表 (3)，对任意非空指标集 $T$ 置
$$
        P_T=\sum_{I\subset T}(-1)^{|T|-|I|}J_I .
$$
由磁荷多元正系数，$P_T\ge0$ 正是所用不同部分恰为 $T$ 的全部项。特别
$$
   \sum_{|T|\ge4}P_T=O_{\mathcal A}(b_n^5),\qquad
   \sum_{\substack{|T|\ge2\\T\cap B\ne\varnothing}}P_T
        \ \lesssim_Q\ b_n^3\left(\sum_i H_i\right)^2\sum_{i\in B}H_i .
                                                                    \tag{4}
$$
第二式只需 $b_n\sum H_i$ 小。把 (3) 中 $e_i,o_i$ 换成 $z_i e_i,z_i o_i$ 后按绝对值估形式乘积及几何级数，取至少含一个 $B$ 的项，至少需三次，给所示界。这里 $z_i$ 只用来标明是否出现，未改站角。$P_T$ 包括同一部分有任意次内部重复的单项式。这也解释了第一式只对固定有限分区使用的理由。

## 去掉薄条

先处理二分 $A,A^c$。在每张原切面两侧距离 $[\epsilon,2\epsilon]$ 内另选两张平行好面。可以使全部薄条并 $B$ 满足
$$
      \limsup_n\sum_i H_i\lesssim_{\mathcal A}1,\qquad
      \limsup_n\sum_{i\subset B}H_i
                         \lesssim_{\mathcal A}\epsilon^{a-\beta}.   \tag{5}
$$
确实在每条平行面位置上，负 $\beta$ 次积分趋于极限测度对应值，靠面宽度 $d$ 的尾由该面负 $a$ 次积分乘 $d^{a-\beta}$ 控制。原切面宽 $4\epsilon$ 的条带质量至多 $C\epsilon^a$。在此条带内对新面平均，积分至多 $C\epsilon^{a-\beta}$。条带外用原切面负幂积分。对于别的原面或新面在 $B$ 内的贡献，距相应原面 $\le4\epsilon$ 的部分同样已付，余下以 $\epsilon^{-\beta}\nu(B)$ 支付。可同时选定有限张新面，且令各薄条边界 $\nu$ 零测。格列上也可用同一论证。

把两边去带后的部分记作 $U,V$。由 (4)，用
$$
       \Delta_n(U,V)=J_{U\cup V}-J_U-J_V
$$
代替原来的二分差，除以 $b_n^3$ 的误差在上极限至多 $C_{\mathcal A}\epsilon^{a-\beta}$。右侧目标积分也可照此去带。对原二分的任一跨区三元组，三点都距某张切面至多其直径，因其中一对分居该面两侧。直径不超过 $s$ 的质量为 $O_{\mathcal A}(s^{3a})$，核按二幂层付 $O(s^{-2\beta})$，可和。故只须对间距至少固定 $\epsilon>0$ 的两部证明积分公式。一般多分区可逐次剥去一份，其余各份的并作为另一部，仍在原分区内读相同的 $P_T$。每个跨区项只计一次。

## 互隔两部的主项

固定 $0<\lambda\ll\epsilon$。再取任意细网格，格边 $r\ll\lambda$，各面都合格。以每格在 $U,V$ 中的非空部分作标签，记 $D_i$，支撑直径至多 $r$，选一枚代表点 $x_i$，$m_i=\nu(D_i)$。先固定网格令 $n\to\infty$。于是 $q_i/b_n\to m_i$。任意有限标签并的荷除以 $b_n$ 亦收敛至相应质量。由 (4)，$\Delta_n(U,V)$ 除以 $b_n^3$ 只需看两标签或三标签，且跨两部。

* 对跨两部的 $i,j$，由[分离两盒 (4)](../rank/distance.md)，$P_{\{i,j\}}/b_n^3$ 与
  $$
          K_X(x_i-x_j)\,m_i m_j(m_i+m_j)
  $$
  之差的绝对值在上极限至多 $C_\epsilon r^\gamma m_i m_j(m_i+m_j)$。这是目标积分在两个点上有重复时的系数。
* 对三个跨部标签，若各中心互距至少 $\lambda$，以各自半径 $\lambda/8$ 的外壁、内壁半径 $4r$（固定 $r$ 后先令 $n\to\infty$，故 $g_n(4r)q_i=o(1)$）重作 (3)，只读这三个标签。由[单盒 (3)](../rank/distance.md)，各 $o_i$ 可换成 $q_i$ 乘该代表格站自旋给外壁的条件均值再乘 $U$，代价至多 $C_\lambda(r/\lambda)^\gamma q_i+o_n(1)q_i$。三个标签各出现一次时只取 $o_i$，不取 $e_i$。三次的混合项恰为
  $$
        -l(o_i o_j o_k)+
                 q_i E o_j o_k+q_j E o_i o_k+q_k E o_i o_j .
  $$
  余项按固定网格除以 $b_n^3$ 后趋零。条件独立把所换的三个线性项送回三个格站。按[三标远端][vertex]、[分离点传递][point]及[远端泛函][charge]，所得极限为 $6p_X(x_i,x_j,x_k)m_i m_j m_k$，上极限误差至多 $C_\lambda(r/\lambda)^\gamma m_i m_j m_k$。这里 $U$ 作格胞单位，与集合名按上下文区分。

两类误差可对固定 $\lambda$ 先求和再令 $r\to0$。剩下的三个标签中，必有同部两枚相距小于 $\lambda$。下面只用**正的** $P_T$，避免给每个近对都重复支付第三盒的平方项。

## 两个近标签不能留下额外原子项

取边长 $\lambda$ 的粗格。以一枚粗格和其相邻粗格所含的全部 $U$ 侧标签作 $I$，按代表点分配。在另一部取一枚粗格内的全部标签 $J$。允许 $I,J$ 随粗格遍历。两团半宽至多 $C\lambda$，相距至少 $\epsilon/2$。每个含两枚近 $U$ 标签和一枚 $V$ 标签的三元项均至少被覆盖一次。置 $M_I=\sum_{i\in I}m_i$，$M_J$ 同。由正性，所覆盖的三元项之和不超过
$$
        \Delta_n(I,J)-\sum_{i\in I,j\in J}\Delta_n(i,j).
$$
上式除以 $b_n^3$，对整团和各单对都用两盒式，在同一粗格对上把二点核冻结到一个中心值。由离对角一致连续性，上极限至多
$$
 C_\epsilon\left[
     \left(M_I^2-\sum_{i\in I}m_i^2\right)M_J+
     M_I\left(M_J^2-\sum_{j\in J}m_j^2\right)
       +\omega_\epsilon(\lambda) M_I M_J(M_I+M_J)\right],
                       \qquad\omega_\epsilon(\lambda)\to0 .         \tag{6}
$$
常数与细格数无关。各标签被粗格组覆盖的重数有界。前两项求和至多为常数乘
$$
        (\nu\otimes\nu)\{(x,y):0<|x-y|_\infty\le C'\lambda\},
$$
因为两枚**不同**标签才被保留，原子不被分开。故 (6) 的总和在 $\lambda\downarrow0$ 时趋零。交换两侧同理。目标积分中不同标签的近对亦有相同消失性，因已有跨部固定间距。先令 $n\to\infty$，再 $r\to0$，再 $\lambda\downarrow0$，对分离部分得到 (2)。最后去掉薄条，证明全部结论。沿任意子列可作上述满测子列提取，因此固定网格平移的依测度版本也成立。

[wall]: ../../20261211-ising-c4-05/zero/wall.md
[lat]: ../../20261211-ising-c4-05/zero/limit.md
[mu]: ../../20261211-c4-01-dilation-order/terminal/threshold.md
[kernel]: ../../20261211-c4-01-dilation-order/rank/cubic.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[vertex]: ../../20261211-tangent-uniqueness/rigidity/vertex.md
[point]: ../../20261211-tangent-uniqueness/field/point-zero.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
