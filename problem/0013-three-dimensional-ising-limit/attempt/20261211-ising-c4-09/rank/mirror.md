# 双份反号虚源和局部磁化上盖

本端 ising-09，Lacia。候选推导。续[外片稿](relay.md)。这里对探测站不设硬壁相位条件，代价改为探测区虚磁化的二次项。有限图只用[正虚角 (1)、(2)](../tube.md)、t13t [双流删图 (2)、(3)](../../20261211-conformal-locality/choice/magnetic/delete.md)。原格使用相应零场耗尽与[远端泛函](../../20261211-tangent-uniqueness/transport/charge.md)。

## 上盖

取临界三维无限自由原格，$v\ge0$ 有限支撑且在首根前。记
$$
   M(v)=E e^{i\sigma(v)},\qquad q_i=-\partial_{v_i}\log M(v),
   \qquad J=\lim_{y\to\infty}q_y/G_{yo},\qquad G_{ij}=E\sigma_i\sigma_j .
$$
取任意非空有限站表 $P$，正权 $w_i$，并记
$$
  A=\max_{i\in P}\sum_{j\in P}G_{ij}w_j,\quad
  D^2=\sum_{i,j\in P}w_iw_jG_{ij}^2,\quad
  L=\sum_{i\in P}w_i q_i^2 .
$$
则有绝对常数 $C$ 使
$$
       \boxed{\qquad
        \sum_{i\in P}w_i q_i\le C J\,(A+D+L) .
       \qquad}                                                     \tag{1}
$$
若 $P$ 支在半宽 $r$ 的格盒内，取均匀体权 $w_i=1/|Q_r|$，$g_r$ 表轴向二点根。由滑动幂 $\beta<3/4$，$A+D\lesssim g_r^2$。特别有
$$
    \boxed{\qquad
      \frac1{|Q_r|}\sum_{i\in Q_r} q_i\,\mathbf1_{\{Jq_i\le c\}}
                      \lesssim g_r^2 J .
    \qquad}                                                        \tag{2}
$$
这里 $c$ 是充分小的绝对常数，在所取子表上可将 $CJL$ 吸收到左边。探测表甚至可碰到源。不许略过截断，若 $q_i$ 已因首根极近而很大，二次项可能超过一次项。

## 双份图

先在有限零场铁磁图上取任意 $v\ge0$，要求首根倒数小于一。取两份互不相交的同图，$i'$ 表 $i$ 的副本。在每个 $j\in P$ 上加连接 $j,j'$ 的键 $s w_j$，$s\ge0$。纯虚窗在两份图上分别取 $(v,v)$、$(v,-v)$、$(0,v)$，记第一份站 $y$ 的虚磁化为 $U_y(s),V_y(s),W_y(s)$，虚磁化是复磁化的虚部。特别有
$$
              U_y(0)=V_y(0)=q_y,\qquad W_y(0)=0 .
$$
只要同号图在首根前，就有
$$
                 \boxed{\qquad 0\le V_y(s)\le U_y(s)-2W_y(s).\qquad} \tag{3}
$$
右边的不等式来自虚磁化在虚角原点的多元非负系数。全部项的总度数为奇数，第二份度数为奇数的项加总至少包括只用第二份变量的所有项。对反号虚窗，可按同号射线的绝对收敛逐项代入，整函数乘法恒等式保证在分母非零处给出虚磁化。

左边的不等式直接以独立实高斯场 $h_j$ 解耦，方差为 $s w_j$，其余站取零。记 $Z(z)=E e^{\sigma(z)}$ 为单图配分。由
$$
                  E_h e^{h_j(\sigma_j+\sigma_{j'})}
                           =e^{s w_j}e^{s w_j \sigma_j\sigma_{j'}}
$$
及共轭，反号图的虚磁化是单图 $\Im\partial_y\log Z(h+i v)$ 按 $|Z(h+i v)|^2$ 对高斯律加权的平均。由正虚角稿，分母不为零，每个实背景的读数都非负。这一步对任意 $s\ge0$ 成立。

## 同号图的一阶上盖

在双份零场图写 $G^s$ 为二点，
$$
                B_{ij}(s)=G^s_{ij}+G^s_{ij'},\qquad H=\operatorname{diag}(w_j) ,
$$
$H$ 在 $P$ 外补零。在原图或双份图记 $C^a_{xy}=\Gamma_{xy}(i a)$ 为虚角 $a$ 的截断二点，$Q^a_{xy}$ 为相应未截断二点。任意首根前非负角有
$$
          G_{xy}\le C^a_{xy}= Q^a_{xy}+q_x(a)q_y(a)
                                    \le G_{xy}+q_x(a)q_y(a).
$$
第一项用删流比的正系数，末项用删图稿 (2) 次式沿角积分，$Q^a_{xy}$ 随角下降。对一条键 $l k$ 求导时，同一删流公式给
$$
 \begin{aligned}
   \partial_{J_{lk}}q_y(a)
      &=\sum_{(i,j)=(l,k),(k,l)}
          G_{yi} E_{K}^{yi,\varnothing}
          \left[\left(\frac{M_{G-K}(a)}{M_G(a)}\right)^2 q_{G-K,j}(a)\right]\\
      &\le C^a_{yl} q_k(a)+C^a_{yk} q_l(a).
 \end{aligned}                                                     \tag{4}
$$
缺站读数取零。将 $a$ 取成小倍单站窗，除剂量后取极限，也得到相应的零场二点求键导数上盖。故按逐项序有
$$
             B'\le B H B,\qquad
             U'\le B H U+2(U^T H U)U .                            \tag{5}
$$
这里 $B(0)=G$，同号情形的两份虚磁化对称。令 $T=A+D+L$，取 $s\le\delta/T$，$\delta>0$ 为小绝对常数。逐项比较常微分方程得
$$
 \begin{aligned}
       B(s)&\le G(I-sH G)^{-1},\\
       U(s)&\le e^{2\int_0^s U^T H U\,du}(I-sG H)^{-1}q.
 \end{aligned}                                                     \tag{6}
$$
第一式用右边满足等式及非负矩阵元的单调性。第二式先去掉标量指数，再用第一式，$(I-sG H)^{-1}q$ 即为对应等式的解。逆矩阵用正级数，$\|H^{1/2}G H^{1/2}\|_{\rm op}\le D$，故
$$
           U^T H U
             \le e^{4\int_0^s U^T H U\,du}(1-sD)^{-2} L .
$$
在这一段上 $U^THU\le 2L$，由连续性先设 $2L$ 后代入上式即可，$L=0$ 时由积分不等式直接得零。因此 (6) 的指数因子至多 $e^{4\delta}$。同号图在这整段未碰首根。确实，双份无场配分归一后的同号特征函数的负对数导数为 $\sum w_j(G^s_{jj'}-Q^{(v,v)}_{jj'})$，介于零与 $U^THU$ 之间，不可能在该段发散。首根随 $s$ 连续，故可延至整段。$(0,v)$ 情形由删去第一份虚窗也在首根前。

## 只开第二份角的一阶下盖

记 $\mathcal Z_s$ 为双份零场**未归一**配分。由零场二点的键导数界，或 (6) 第一式，
$$
 \begin{aligned}
     0\le\partial_s\log\mathcal Z_s
        &=\sum_j w_j G^s_{jj'}\le\operatorname{tr} H(B(s)-G)\\
        &\le\sum_{k\ge1}s^k
                \operatorname{tr}\big(H^{1/2}G H^{1/2}\big)^{k+1}
          \le \frac{sD^2}{1-sD}.
 \end{aligned}
$$
用到了 $G^s_{jj}=G_{jj}=1$。因此 $(\mathcal Z_0/\mathcal Z_s)^2\ge e^{-2\delta^2}$，取 $\delta\le1/2$。

在 (4) 第一行对 $W'_y$ 只留 $i=j\in P$ 在第一份、余磁化站 $j'$ 在第二份的项。零场双流只取**两流都不用任何跨份键**的部分。其总权从 $G^s_{yj}$ 变为 $G_{yj}(\mathcal Z_0/\mathcal Z_s)^2$，因为两流求和的未归一分子恢复到 $s=0$，每份流归一仍用 $\mathcal Z_s$。此时有源分量 $K$ 完全在第一份。删掉它后仍保有整张第二份，故余磁化 $q_{G_s-K,j'}(0,v)\ge q_j$，删图比的平方也至少为一。于是
$$
              W_y(s)\ge e^{-2\delta^2}s\sum_j G_{yj}w_j q_j .
                                                                     \tag{7}
$$
这个下盖不需要把经过跨份键的流与原流逐样本比较。

## 回到原格

在有限图上由 (3)、(6)、(7) 得到
$$
       2e^{-2\delta^2}s\sum_jG_{yj}w_j q_j
             \le e^{4\delta}
                  \left(q_y+s\sum_jG_{yj}w_j
                                     [(I-sG H)^{-1}q]_j\right).
                                                                     \tag{8}
$$
固定原格的有限表 $P,v$ 和一站 $y$，取 $s=\delta/(A+D+L)$，有限宿主可用自身的该值，耗尽时只须传 (8) 中的单图有限表。随后除以 $G_{yo}$ 令 $y\to\infty$，$G_{yj}/G_{yo}\to1$。于是
$$
       2e^{-2\delta^2}s\sum_j w_j q_j
            \le e^{4\delta}
                  \left(J+\frac{s}{1-sA}\sum_j w_j q_j\right),
$$
用 $G$ 的对称性按列求和即可。取 $\delta=1/100$，左边系数严格大于右边对应系数，由此得 (1)。

(2) 的截断也可逐格使用，再对固定窗、分离环带传极限。若拟控制全部局部虚磁化，仍须处理 $Jq_i$ 大的格站。只用 (1) 不足以对这样的站直接求和。
