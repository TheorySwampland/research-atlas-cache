# 全实数阶倒根和与受限匹配

沿用 [二分盒估计](dyadic.md) 及该稿所列前提。特别地 $q_j$ 是题定原格的二点尺度，$b_Q=\sqrt{q_j}\mu(Q)$，$\mu$ 是有限支撑非负站权。本稿把该稿 (1) 扩大到**每个固定实数 $p>2$**。除 $p<4$ 的旧下界外，以下只需二点滑动幂、全几何四点下盖与有限图的双流递推。上界连四点下盖也不需要。

## 定理

与 [01 端全阶幂和 (1)](../../20261211-c4-01-dilation-order/terminal/power.md) 结论重合。该稿用正子窗计数，本页从双流系数与树尺度积分直接推导。受限匹配与 [t13s 层状切割的应用](../../20261211-tangent-uniqueness/entropy/tetrahedron.md) 及 [t13w 孤立近对稿](../../20261211-scale-rigidity/line/matching.md) 有关，本页自含地给出 (3) 所需的递推。

有
$$
 \boxed{\quad
       c_p\sum_{j,Q\in\mathcal D_j} b_Q^p
             \le S_p(\mu)
             \le C_p\sum_{j,Q\in\mathcal D_j} b_Q^p
                \qquad(2<p<\infty).
 \quad}                                                            \tag{1}
$$
按 [连续传递](dyadic.md#实际切线) 同样得到任意实际磁切线及有限二点能量非负测度的版本，$j$ 遍历全体整数。各阶常数可不同，不取 $p\to\infty$。因此若 $K_X\le k K_Y$ 逐点，则同一窗上 $S_{p,X}\le C_p' k^{p/2} S_{p,Y}$。后面的 $C_p'$ 未去掉，不能直接据此选出尺度极限。

## 协方差的非负随机变量

对有 $G(x,y)>0$ 的站对，写
$$
     \Gamma_{xy}(\sqrt s\,\mu)=G(x,y)\,\mathbb E_{xy} e^{-s T},
                               \qquad T=T_{xy,\mu}\ge0.
$$
这是 [完全单调性](../../20261211-conformal-locality/choice/magnetic/delete.md#正实强度的完全单调性) 的后果。也可如下构造。左边除以 $G(x,y)$ 记为 $a(s)$，由于偶性与沿射线的 Lee–Yang，唯一可能的有限奇点在严格负实轴。零点处有解析邻域，这里指自变量 $s=0$。对任意正整数 $m$，将 $a(m(1-z))$ 按 $z$ 展开，收敛半径大于一，系数非负且和一。取为随机整数 $N_m$ 的概率母函数，则 $N_m/m$ 的均值为 $-a'(0)$，任一弱极限的 Laplace 变换是 $a(s)$，因为 $m(1-e^{-s/m})\to s$。$T$ 各整数阶矩由 $a$ 在零的导数给出。

对全部 $p>2$，
$$
 \boxed{\quad
       D^2 S_p(\mu)_{xy}
         = \frac{p}{2\Gamma(p/2)}\, G(x,y)
                            \mathbb E_{xy} T^{(p-2)/2}.
 \quad}                                                            \tag{2}
$$
$\Gamma(p/2)$ 是 Euler 伽马函数。对 $p=2m$，由对数系数 $S_{2m}=(-1)^{m-1}\kappa_{2m}/(2(2m-1)!)$ 及上面的整数矩即得。对 $2m<p<2m+2$，按 [扣项积分 (3)](power.md#扣去原点的有限项)，对压力取两次导，
$$
   \frac{p\sin(\pi p/2)}\pi\,G(x,y)
     \int_0^\infty
       \left(a(t^2)-\sum_{l=0}^{m-1}\frac{a^{(l)}(0)}{l!}t^{2l}\right)
                                                        t^{1-p}dt .
$$
在固定有限站集的紧窗族上，近零用解析余项，无穷远实场协方差有界，其余项次数可积。允许在非负锥面解读为坐标右导数。逐个 $T$ 使用指数函数带固定符号的 Taylor 余项，Tonelli 给积分等于 $\frac12\Gamma(1-p/2)\mathbb E_{xy}T^{(p-2)/2}$，可用分部积分 $m$ 次验证。反射公式给 (2)。这只是一条逐项非负表示，$T$ 随站对变化，因此没有得到矩阵半正定性。

## 原格上的下界

$2<p<4$ 用 [截断盒](dyadic.md#一枚截断盒) 的下界。以下 $p\ge4$。由 (2)、Jensen 及全几何四点下盖，若 $x,y$ 属于边长 $2^j$ 的盒 $Q$ 且 $d(x,y)\ge 2^{j-L}$，则
$$
   \mathbb E_{xy}T=\frac{U_4(x,y,\mu,\mu)}{2G(x,y)}
                     \ge c_L b_Q^2,\qquad
   D^2 S_p(\mu)_{xy}\ge c_{L,p} q_j b_Q^{p-2}.
$$
这里 $U_n=(-1)^{n/2-1}\kappa_n$ 为零场带符号偶阶累积量。仅在四点的两枚输入中限制到 $Q$ 即可。固定 $\delta=1/1000$，舍弃所有 $j\ge L$ 且某个第 $j-L$ 层后代有质量大于 $\delta\mu(Q)$ 的盒。舍去部分的 $b_Q^p$ 之和至多是总和的 $C_p\delta^{-p}2^{-paL}$ 倍，因每个后代只配一个该层祖先。取 $L$ 使该倍数不足一半。余盒中任一 $x$ 的 $2^{j-L}$ 球至多碰到 $4^3$ 枚此层后代，故至少一半站对质量满足上述距离限制。$j<L$ 时 $d\ge1$，无需去除任何站对。每一站对只被有界多层计入，按 Euler 恒等式积分即证左侧。

## 受限完美匹配

以下固定偶数 $n\ge4$。对有编号的 $n$ 枚站 $x_1,\ldots,x_n$，位置可重复。称其一个非空真子集 $A$ 严格分离，若
$$
      \min_{i\in A,\ l\notin A} d(x_i,x_l)
                      >\max_{i,l\in A} d(x_i,x_l).
$$
有如下逐点上盖，
$$
 \boxed{\quad
      0\le U_n(x_1,\ldots,x_n)
        \le C_n\sum_{\mathcal M}
                   \prod_{\{i,l\}\in\mathcal M}G(x_i,x_l).
 \quad}                                                            \tag{3}
$$
只对满足以下条件的完美匹配求和。**每个严格分离的真子集都有一条边接向外面。**

证明用 [首根稿的逐系数式 (3)](../radius.md#虚场的三阶比较)，把所有输入标签看成独立变量，即使同站也保留编号。取一对距离最大的标签 $x,y$ 作初始两端。对两端和非空的剩余偶数枚标签，选 $z$ 使到两端的最近距离最小，按需交换两端使 $d(x,z)\le d(y,z)$。由三阶对称，
$$
                  \partial_z C_{xy}
                       =\partial_x C_{zy}\preceq 2 C_{zy} m_x .
$$
这里是虚场变量，$C,m$ 如首根稿。从两边读出余标签的平方自由单项式系数，右边按分配分成两棵子问题。一份以 $z,y$ 作端点，另一份以 $x,w$ 作端点，其中 $w$ 是分给 $m_x$ 的奇数枚标签中任一枚。后一系数即以 $x,w$ 作两端的累积量，因为 $m_x$ 求 $w$ 导数为 $C_{xw}$。两份余标签均为偶数，可继续递推。无余标签时保留一条 $G$ 边。总项数与因子只依赖 $n$。

固定初始标签中的严格分离子集 $A$。初始两端不可能都在 $A$。沿递推，若当前两端恰有一个在 $A$，则必有一份子问题仍满足这一点。

* 若 $x\in A,\ y\notin A$，$z\in A$ 时取 $z,y$。若 $z\notin A$，最近距离的选择说明所有剩余输入到 $x$ 的距离至少为 $d(x,z)$，故 $w\notin A$，取 $x,w$。
* 若 $y\in A,\ x\notin A$，$d(x,z)\le d(y,z)$ 使 $z\notin A$，取 $z,y$。

若两端都在 $A$ 外且余标签还有 $A$ 的成员，或是某个新端点首次进入 $A$，或是可继续选到含 $A$ 成员且两端在外的子问题。因而必有一条终端边穿出 $A$，这对每个 $A$ 同时成立，证明 (3)。

## 到最小生成树的比较

固定上述一个匹配 $\mathcal M$，取任一按距离由小到大生成的最小生成树 $\mathcal T_0$。记
$$
        j=n(x_1,x_2),\quad L=\max_{i,l} n(x_i,x_l),\quad
        k_e=n(x_i,x_l)\quad(e=\{i,l\}\in\mathcal T_0).
$$
此处 $n(x,y)$ 表距离的二分层号。可把 $q_j$ 换成下降包络 $\sup_{l\ge j}q_l$，仅损失公共常数。令 $h_l=\#\{e:k_e\le l\}$，$m_l$ 为匹配中距离层不大于 $l$ 的边数。在 $l<L$ 时，除去至多 $C_n$ 个例外层，有
$$
 l<j:\quad 2m_l\le h_l,\qquad
 j\le l<L:\quad h_l\ge1,\quad
     2m_l\le h_l-\mathbf1_{\{h_l=1\}} .                            \tag{4}
$$
确实，用距离 $<2^{l+1}$ 的边划分连通分量。每个分量直径至多 $(n-1)2^{l+1}$。若没有任一对距离落在 $[2^{l+1},n2^{l+1}]$，每个分量都严格分离，并且不可能只有一个分量，因为 $l<L$。例外层的个数由标签对数及 $\lceil\log_2 n\rceil+1$ 控制。各分量内的树边数恰为其顶点数减一。至少一条匹配边出分量，故内部匹配边数的两倍不超过该树边数。若全体只有一条树边被计入，则唯一非平凡分量只有两点，不可能内部匹配。$j\le l$ 时两枚指定端点已在同一分量中，得到 (4)。

令 $d_l=\log(q_l/q_{l+1})\ge0$，它有共同常数上盖。记
$$
     \Delta=\sum_{l<L}d_l(h_l-2m_l),\qquad
     \Delta_0=\sum_{j\le l<L,\ h_l=1}d_l .
$$
由 (4)，$\Delta\ge\Delta_0-C_n$。逐边用 $\log q_k=\log q_L+\sum_{k\le l<L}d_l$，得到
$$
        \prod_{\mathcal M} G(x_i,x_l)
            \le C_n e^{-\Delta_0/2}
                         \sqrt{q_L}\prod_{e\in\mathcal T_0}\sqrt{q_{k_e}} .
                                                                    \tag{5}
$$
只要偶数阶上界时可以丢掉 $e^{-\Delta_0/2}$。下面对非整数阶要保留它。

## 两端固定时的实数阶上界

给定 $p>2$，取满足 $p\le n<p+2$ 的偶数 $n$，令 $\alpha=(p-2)/(n-2)\in(0,1]$。由 (2) 的同一 $T$ 及矩比较，
$$
   D^2S_p(\mu)_{xy}
       \le C_p G(x,y)^{1-\alpha}
         \left(\int U_n(x,y,x_3,\ldots,x_n)\prod_{i=3}^n d\mu(x_i)
                                                     \right)^\alpha .
                                                                    \tag{6}
$$
在 $x_1=x,\ x_2=y$ 上最后积分，以 Euler 式恢复 $S_p$。按 $j,L$、树形及所有 $k_e$ 分组。组数对树形有只依赖 $n$ 的上盖。用 (3)–(5) 及 $(\sum a_i)^\alpha\le\sum a_i^\alpha$，每组只须上盖
$$
    q_j^{1-\alpha} e^{-\alpha\Delta_0/2}
       \left(\sqrt{q_L}\prod_e\sqrt{q_{k_e}}\right)^\alpha J ,
                                                                    \tag{7}
$$
其中 $J$ 为
$$
 \begin{aligned}
    H(x_1,x_2)&=\int\mathbf1_{\mathcal A}(x_1,\ldots,x_n)
                                            \prod_{i=3}^n d\mu(x_i),\\
    J&=\iint H(x_1,x_2)^\alpha\,d\mu(x_1)d\mu(x_2).
 \end{aligned}
$$
$\mathcal A$ 是本组条件。只会用到每条树边的距离小于 $2^{k_e+1}$ 以及端点距离小于 $2^{j+1}$。

令 $B_k=\int H_k(x)^{p-1}\,d\mu(x)$，这里 $H_k$ 为 [二分盒稿 (3)](dyadic.md#预备) 的球质量。则
$$
 \boxed{\quad
           J\le B_j^{(1-\alpha)/(p-1)}
                  \prod_{e\in\mathcal T_0} B_{k_e}^{\alpha/(p-1)} .
 \quad}                                                            \tag{8}
$$

### 熵分配

只需 $\mu$ 是有限站表。若 $J>0$，令 $\pi$ 对 $\mu^{\otimes n}$ 的密度为 $\mathbf1_{\mathcal A}H(x_1,x_2)^{\alpha-1}/J$，在 $H=0$ 时取零。边缘分布按下标记。用 $D(\rho\Vert m)=\int\log(d\rho/dm)d\rho$，允许 $m$ 不是概率。由边缘密度 $H^\alpha/J$，
$$
  \log J=-\alpha D(\pi\Vert\mu^{\otimes n})
                -(1-\alpha)D(\pi_{12}\Vert\mu^{\otimes2}).
$$
将每条树边指定给它的任一端 $i(e)$。任选一枚树根 $r$，按从根到叶的顺序展开相对熵。每条子边的条件分布支在父站的小球中，所以条件负熵最多为该球质量的对数。将球扩大一倍后改成以子站为中心也仍是上盖。因此
$$
  -D(\pi\Vert\mu^{\otimes n})\le -D(\pi_r\Vert\mu)
            +\sum_e\mathbb E_\pi\log H_{k_e}(x_{i(e)}).
$$
对两端作同样的式子，允许将该单条边指定给端点一或二，根也可取一或二。根的选择与边的指定无关。

可把至少两条不同的树边指定给端点一、二组成的集合，因为树连通且 $n\ge4$。其余树边以及两端单边任意指定。以权 $\alpha$ 计每条树边、权 $1-\alpha$ 计两端单边，记给顶点 $i$ 的总重为 $a_i$。则
$$
   \sum_i a_i=p-1,\qquad
   a_1+a_2\ge1+\alpha\ge(p-1)(1-\alpha),
$$
最后一步正是 $p\ge n-2$。因此可按概率混合两份根的选择，使第 $i$ 个负熵项的总系数恰为 $a_i/(p-1)$。具体先在第一、二点的预算中放入质量 $1-\alpha$ 作为两端根的权，剩余各点预算共为 $\alpha$ 作为树根的权。将顶点预算再按所指定的边分开。对每条边用
$$
      (p-1)\mathbb E_{\pi_i}\log H_k(x_i)-D(\pi_i\Vert\mu)
                                  \le \log B_k
$$
即得 (8)。此式只用相对于 $H_k^{p-1}\mu/B_k$ 的相对熵非负。

## 尺度求和

记 $E_k=q_k^{p/2}B_k$，由 [二分盒稿 (3)](dyadic.md#预备)，$\sum E_k\asymp E_p$。将 (8) 代入 (7) 并换成 $E_k$，除去
$$
               E_j^{(1-\alpha)/(p-1)}
                    \prod_e E_{k_e}^{\alpha/(p-1)}
$$
后，剩余因子的对数恰为
$$
      -\frac{\alpha}{2(p-1)}
       \sum_{l<L}d_l
         \left[h_l+(p-1)\mathbf1_{\{l\ge j,\ h_l=1\}}
                              -(n-p)\mathbf1_{\{l\ge j\}}\right] .  \tag{9}
$$
确实 $q_L$ 的总指数为零，$(1-\alpha)(p-2)=\alpha(n-p)$。对 $l<j$ 括号为 $h_l$。对 $l\ge j$ 则 $h_l\ge1$ 在全部层成立，和例外层无关。若 $h_l=1$，括号为 $2p-n>0$。若 $h_l\ge2$，由 $n-p<2$ 可知括号至少为 $c_p h_l$。因此 (9) 至多
$$
       -c'_p\sum_e\log(q_{k_e}/q_L)
                     \le C_p-c''_p\sum_e(L-k_e)
$$
且也控制 $L-j$，因为沿树中端点一到二的路径至少有一条边，其层号不超过 $j$，或两端同属距离层号不超过 $j$ 的 Kruskal 分量。后者直接保证 $h_l\ge1$ 对所有 $l\ge j$ 成立。

最后固定各层差 $L-k_e,L-j$，上面的 $E$ 乘积的所有幂次和为一。用加权算术几何平均后对 $L$ 求和，至多为 $\sum E_k$。其余层差按指数衰减求和，有限种树形合并完成 (1) 的右侧。
