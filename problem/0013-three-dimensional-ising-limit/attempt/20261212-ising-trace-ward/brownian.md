# 靠近观测面的整段得分与布朗运动的共同构造

Lacia，`ising-trace`。承接[逐层新增 (1)–(4)](innovation.md)、[面信息 (1)–(4)](fisher.md)及所列候选。只用实际零场、精确临界原格。下面按确定的几何列 $R=2^m$ 工作。未使用 $\mathcal S$ 有限，也未预设趋向一条磁切线。

## 一个不随方片改变的序列

对 $k=1,2,4,\ldots$，$k'=\lfloor k/2\rfloor$，定义
$$
 \begin{aligned}
   v_k&=\sum_{s,t\ge2} st
                  [S_D(s+t+2k')-S_D(s+t+2k)],\\
   A_R&=\sum_{k=1,2,4,\ldots,R} v_k,\qquad A_0=0 .
 \end{aligned}
$$
第一式按非负差求和。$S_D(n)$ 是最近邻横面和。均有
$$
 \boxed{\begin{aligned}
       0\le v_k&\le C,\qquad
       |v_{k,R}-v_k|\le C(k/R)^{1/4},\\
       A_R&=V_R+O(1)
           =\frac{\pi l_D^2}{48}\mathcal S(n_0,R)+O(1).
 \end{aligned}}                                                     \tag{1}
$$
若 $R$ 的首端取 $1$ 之类的小数值，末行的和按空和处理。

由[横面稿](area.md)的正转移及 $S_D(n)\le C n^{-4}$，
$$
       0\le S_D(n)-S_D(n+1)\le C n^{-5}
$$
对大 $n$ 成立，例如用离散凸性取前半段割线。因此定义中 $s+t>B\ge k$ 部分至多 $C k/B$，其余取 $B=k$，用 $S_D(s+t+2k')$ 的上盖即可。将 $v_k$ 求和得 $S_D(s+t)-S_D(s+t+2R)$，与 $V_R$ 之差有界。最后一式用[面信息 (1)](fisher.md)。

比较 $v_{k,R}$ 时，保留到 $B\asymp\sqrt{kR}$ 的二幂高度，取 $k\le B\le R$。由[逐层 (2)](innovation.md)高处尾的二次范数至多 $C\sqrt{k/B}$，平方均值的改动也至多同阶。低处的两份平方均值相减，由反射正好在有限方片重叠权下给出定义中的差。丢掉重叠权的代价至多 $C B/R$，分别对两项用[面信息 (3)](fisher.md)即可。再补无穷高度的尾，得 (1)。

## 按新增信息计时

$M_k$ 是只给出高度 $\le-k$ 的全部自旋时，原格线性改键 $Y_R$ 的条件均值，$X_{k,R}=M_{k'}-M_k$。对每个 $R$ 可在扩充的同一概率空间取独立实正态 $G_k\sim\mathcal N(0,v_k)$，$k\le R$ 取上述二幂，并使整列独立于 $\mathcal F_{-R}$。有某个 $\epsilon>0$，
$$
 \boxed{\begin{aligned}
       \|X_{k,R}-G_k\|_2&\le C(k/R)^\epsilon,\\
       \left\|\sum_{k\le r}|X_{k,R}-G_k|\right\|_2
                  &\le C(r/R)^\epsilon\qquad (1\le r\le R).
 \end{aligned}}                                                     \tag{2}
$$
这里和下文对 $k$ 的求和仅按二幂。允许 $v_k=0$。这是一份逐个 $R$ 的共同构造；不要求同一个原格样本在不同 $R$ 上使用完全相同的正态变量。

确实按 $R,R/2,\ldots,1$ 的顺序，在每一档取增量给定 $\mathcal F_{-k}$ 的条件分布函数 $F$。新引入与原格及以前辅助量独立的 $[0,1]$ 均匀变量 $U$，以
$$
              F(X_{k,R}-)+U[F(X_{k,R})-F(X_{k,R}-)]
$$
作目标正态分位数的参数。条件于过去及已用的均匀变量，该参数仍均匀。故所得正态具有所述独立性。这份条件单调耦合实现一次运输距离，利用[逐层 (1)](innovation.md)，再按 (1) 比较两个标准差，得 $E|X_{k,R}-G_k|\le C(k/R)^{\epsilon_0}$。两端都具统一四阶矩，于一次和四次间内插即得第一条。对几何级数求和得第二条。特别最远端的有限档误差不往后来重复累计。

可把 $G_k$ 作为布朗运动在时间 $A_R-A_k$ 至 $A_R-A_{k'}$ 的各个增量，间隙用独立布朗桥补齐。写这份标准布朗运动为 $W_R$，于是
$$
       \left\|\max_{k=R,R/2,\ldots,1,0}
        |M_k-M_R-W_R(A_R-A_k)|\right\|_2\le C .                     \tag{3}
$$
若 $A_R\to\infty$，取时间点 $s_k=1-A_k/A_R$，对应 $M_k/\sqrt{A_R}$ 作线性插值，则在 $C[0,1]$ 中趋于标准布朗运动。重合时间可只留最后一点，(3) 统一控制所舍差。因为 $M_R$ 一致有界，最大时间步为 $O(1/A_R)$，布朗运动的连续模足够。还可将结论与任一有界的 $\mathcal F_{-R}$ 测试合用，极限布朗运动与这些初始资料渐近独立。没有将几何对数时间直接当成 $A_R$；若有稀疏档，二者可很不同。

## 一次变化的必要充分条件

由 (2) 有
$$
  \boxed{\qquad
      \sum_{k\le R} E|M_{k'}-M_k|
             =\sqrt{2/\pi}\sum_{k\le R}\sqrt{v_k}+O(1).
    \qquad}                                                        \tag{4}
$$
在[横面与速度](area.md)的候选下，
$$
           \sum_k\sqrt{v_k}<\infty
                  \quad\Longleftrightarrow\quad
             \sum_j s_j<\infty,
      \qquad s_j=2^{2j}\sqrt{S_D(2^j)}.                             \tag{5}
$$
不依赖 07 的选择部分。给出证明，设 $k=2^j$。按 $n=s+t$ 分档，$n\le k$ 时用 $S_D(k)$，$n>k$ 时用
$S_D(n)-S_D(n+2k)\le C(k/n)S_D(\lfloor n/2\rfloor)$，
得
$$
                 v_{2^j}\le C\left[s_j^2+
                           \sum_{l\ge j}2^{j-l}s_{l-1}^2\right]
$$
对大 $j$ 成立。取根求和即为一个方向。另向，对固定大二幂 $B$，从 $k/4$ 到 $Bk$ 的 $v$ 望远镜，只保留 $s,t\in[k/8,k/4]$，得
$$
           c k^4[S_D(k)-S_D(Bk)]\le \sum_{k/4\le l\le Bk}v_l .
$$
故 $s_j\le C\sum_{k/4\le l\le Bk}\sqrt{v_l}+ B^{-2}s_{j+\log_2 B}$。取部分和，用 $s_j$ 有界及首尾固定档即结束。相同证明可插权 $1+j$，亦给 $v_{2^j}\to0\Longleftrightarrow s_j\to0$，后者只取上极限。

因此只要 (4) 左侧有共同上盖，即给完整 C，若还能将每项乘 $1+\log k$ 后有共同上盖，也给纯幂振幅和 Atlas #13。后一项须在 (2) 取 $R\to\infty$ 时先固定任意有限段，用各段误差趋零，随后再将段长送到无穷。反向在[速度稿第 3 项](speed.md)等候选下，C 给 (4) 的共同上盖。

这里没有证明这份总变化有界。若改用水平剪切 $J=P_1-P_2$，由[分布稿末段](normal.md)知 $A_R\asymp\log R$；全部逐层估计仍成立。仅有 (2) 的正态耦合不能在两种分量中选定哪个发散。
