# 近根须有外向权，且不能只靠少数排名

ising-05 · Lacia。候选条件证明。采用[多根 (1)–(6)](many.md)及其全部上游。再用 01 [方向速度 (1)–(4)][flux]和[内标矩阵 (1)][pencil]。模型、分离盒列、$n,l,\mu,M_0=n/g_l^2,b,P,T,p,y_*$ 沿用多根稿。可先把 $T g_R\le N^{\epsilon_0}$ 中的 $\epsilon_0$ 降为更小的固定正数。下文的 $x,y_*$ 是剂量，平方倒根记为 $d_j=\lambda_j^2$。

## 两种方向

$f=\mu$ 是整份放大盒窗，未随时间选择子表。定义远端磁权 $a_j$、外窗速度 $\nu_j$，
$$
     \frac{J(zv)}z=\sum_j\frac{a_j}{1-z^2 d_j},
     \qquad
     \frac{q_f(zv)}z=\sum_j\frac{\nu_j}{1-z^2 d_j},
           \qquad \nu_j=D_f d_j .
$$
按 01 [速度 (1)][flux]，权均非负，$\sum a_j=p,\ \sum\nu_j=B=G_{vf}$，原点无质量。固定试验有真实简单根。取[短对上盖 (3)](residue.md)中的
$$
       \mathcal E=p^{-2}\sum_{i,i'}v_i v_{i'}
                             (|i-i'|_\infty/R)^\gamma
$$
和同一指数。存在固定 $\kappa,\rho>0$ 使以下结论在充分大 $N$ 时成立。令
$$
 \begin{gathered}
     D_N=N^{-\rho}\sqrt{M_0}
          \min\{g_R(1-y_*),\ p g_R^2\mathcal E\},\\
     \mathcal J=\left\{ j:
        1-\lambda_j\le D_N,\qquad
         \nu_j\ge N^\rho M_0g_R^2 a_j\right\}.
 \end{gathered}
$$
则对**任意**至多 $N^\kappa$ 个排名的集合 $A$，
$$
     \boxed{\qquad
          \sum_{j\in\mathcal J\setminus A}
                  \frac{\nu_j}{1-d_j}\ \ge\ N^{2\rho}\sqrt{M_0}.
     \qquad}                                                       \tag{1}
$$
这份读数是 $q_f(v)$ 在相应正根对上的贡献。$G_{ff}\lesssim M_0$，所以在扣去任意这么多排名后，它仍比外窗的零场均方根大一个严格幂。又 $g_R\sqrt{M_0}\lesssim n^{1/2-\alpha}$，故 $D_N$ 至少有 $N^{-\rho}$ 的缩小。比较基准 $M_0g_R^2$ 与 $G_{vf}/p$ 同阶，异常根的外速度相对磁权也须有严格幂放大。

## 先在每个站停表

在原格上令 $x_i$ 为 $0\le x\le1$ 中仍有 $q_i(xv)\le 8b\sqrt P$ 的最大剂量。只对 $\mu_i>0$ 定义此量。置
$$
          \nu_{ji}= D_i d_j,\qquad
          z_{ji}=\frac{x_i\nu_{ji}}{1-x_i^2 d_j},\qquad
          Z_j=\sum_i\mu_i z_{ji}.
$$
于是 $\sum_j z_{ji}\le8b\sqrt P$，$Z_j\le\nu_j/(1-d_j)$。对某个固定 $a>0$ 和任意 $|A|\le N^\kappa$，先证
$$
         \sum_{j\notin A} Z_j
                    \gtrsim \sqrt{M_0}\,N^a/\log N .                \tag{2}
$$
$a$、$\kappa$ 由[多根稿](many.md#从分散或集中二择一)已经选好的 $\eta,\sigma,j_0$ 取足够小，再降 $\epsilon_0$，不改上述选取。

令 $H=g_l N^a/\sqrt n$。称 $\sum_{j\notin A}z_{ji}>H$ 的站为坏站。若其 $\mu$ 质量已至少 $c M_0/\log N$，则得 (2)。反设质量不足，$c$ 为充分小的固定常数。在[多根稿 (2)](many.md)之前删掉这些站。每站的费用至多
$$
    \int_{\{i\in E(t)\}}(\dot a_i)_+\,dt
       \le \int_{\{i\in E(t)\}} \dot q_i/\sqrt{h_i}\,dt
       \le C b ,
$$
因 $h_i$ 非减且在活动时至少为 $P/8$。故保留的部分仍有该稿 (2) 的下盖，必要时减小 $\eta$，(3) 的矩上盖不变。以下只读好站。

对任一份好站表 $S$，用[最高次项 (5) 后的任意选模](minor.md#首段谱和其余奇异值)，去掉 $A$ 中的正模。$i$ 活动时 $x\le x_i$。每一对有号谱给 $q_i(xv)$ 的贡献为 $x\nu_{ji}/(1-x^2d_j)$，故保留的正模对每站的总迹不超过 $H$。所有负模的贡献至多 $\sum_j\nu_{ji}/2\lesssim g_R^2 p$，也至多 $C H$。最后一步用 $g_R p\lesssim1$，$g_R/g_l\lesssim n^{-\alpha}$。因此该稿 (1) 中可用 $e=C H$。本处只用一个共同的排名集合 $A$，在不同站表上不必共用矩阵。

说明上述换模的取限。任意选定的有限组简单根，在固定试验的有限图及内窗多项式逼近下，都能用互离小圈分出。相应 $\operatorname{tr} X$ 的各份由 $-\partial_t\log P_N(x,0)$ 按内剂量的极点主部读出，收敛由圈上配分和导数收敛给出。总迹也收敛，故扣固定有限份后的余量收敛。即使 $|A|$ 随盒数增加，这一步始终先固定盒数。没有将原格根的标向量逐个固定到一份共同实现中。

## 允许余迹稍大

按[多根稿](many.md#多盒同时命中)的记号，$L$ 是盒序区间长度，$D=\lfloor L^{1-\sigma}\rfloor$。原估计用 $u+e\lesssim g_{Dl}$，现在有
$$
           u+e\lesssim g_l(D^{-\alpha}+N^a/\sqrt n)
                       \lesssim g_l N^a/\sqrt L .
$$
$m=2\lfloor N^\chi\rfloor$、$k=\lfloor\theta m\rfloor$ 仍可取 $\chi$ 如该稿。选 $0<\kappa<\chi$，故 $|A|\le k$。可补到 $k$ 个正模，或在至多 $k$ 的奇异值截断处用同一迹上盖。相同的乘权求和改给
$$
     \langle Y_I\rangle
       \le C^m N^{C_1} L^m (N^{2a}/L)^{m-k-1}
       \le C^m N^{C_1+1} N^{(2a+\theta)m}.                         \tag{3}
$$
取 $2a+\theta<\eta/8$，可事先减小 $\theta$。对全部区间求和后，存在 $Y_I\ge N^{\eta m/4}$ 的概率仍小于任意负幂。另一方面[集中二择一](many.md#从分散或集中二择一)中，$X\ge N^{3\eta/4}$ 时若未集中到下一段，必有 $Y_I\ge(W/2)^m$ 且 $W>N^{\eta/2}$，足以违反这一新门槛。若每步都能集中，最终区间过短。配合同一固定阶单盒矩，得到 $\langle X\rangle=o(N^\eta)$，矛盾。证得 (2)。

## 磁权与宽度的两次扣除

现在取 $0<\rho<a/6$ 且令 $\epsilon_0<\rho/2$。先用整份谱。所有 $\nu_j<N^\rho M_0g_R^2 a_j$ 的贡献至多为
$$
     \sum_{\rm 此类} Z_j
          \le N^\rho M_0g_R^2 T
          \lesssim N^{\rho+\epsilon_0}\sqrt{M_0}.                    \tag{4}
$$
对剩余排名，$B/p\lesssim M_0g_R^2$。由 01 [全谱 (2)][flux]，
$$
     \sum_{\rm 剩余}\nu_j
        \le C\sum_j\big(\sqrt{\nu_j}-\sqrt{B a_j/p}\big)^2
        \lesssim M_0 g_R^2 p\,\mathcal E .                           \tag{5}
$$
若 $\mathcal E=0$，则 (4) 已与 (2) 矛盾，故该情形不发生。由 (5)，其中 $1-\lambda_j>N^{-\rho}\sqrt{M_0}\, p g_R^2\mathcal E$ 的贡献至多 $C N^\rho\sqrt{M_0}$。

最后对 $1-\lambda_j>N^{-\rho}\sqrt{M_0}\,g_R(1-y_*)$ 的**全部**排名，在原终点 $x=1$ 与较早剂量 $y_*$ 比较，
$$
 \begin{aligned}
   \sum_{\rm 此类} Z_j
     &\le \left(1+\frac{2N^\rho}{\sqrt{M_0}g_R}\right)
                     \sum_j\frac{\nu_j}{1-y_*^2 d_j}\\
     &\lesssim \left(1+\frac{2N^\rho}{\sqrt{M_0}g_R}\right)M_0g_R
      \lesssim N^\rho\sqrt{M_0}.
 \end{aligned}                                                       \tag{6}
$$
第二步是[第二根 (5)](second.md)使用的清洁点上盖。将 (4)–(6) 从 (2) 扣除，得到 (1)，原格上甚至可以在其左侧保留 $Z_j$。

对实际磁切线，仅传 (1) 即可。沿[正谱传递](surplus.md#实际切线上的量词)的余量，固定盒数，取放大盒列的子列极限，$\mu$ 为所取盒中各放 $1/g_X(l)^2$ 的体均匀窗。$D_N<1/2$，所用正根在固定紧集内，按 [01 水平稿][level] 在极限中单纯，导数和磁权分别用配分导数及磁分子取留数传递。因两条筛选不等式均允许等号，闭条件在极限保留选中的排名。任取要删的有限排名集合，沿相同的列作比较即可。不要求连续模型的逐点停表操作存在。

异常排名的总外向权在未乘 $(1-d_j)^{-1}$ 前允许非常小。现有 (5) 不足以排除这份放大，仍缺对小权重近根组的相反限制。

[flux]: ../../20261211-c4-01-dilation-order/rank/flux.md
[pencil]: ../../20261211-c4-01-dilation-order/rank/pencil.md
[level]: ../../20261211-c4-01-dilation-order/rank/level.md
