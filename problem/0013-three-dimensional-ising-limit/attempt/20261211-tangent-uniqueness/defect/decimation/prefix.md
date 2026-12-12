# 随机次序下的单站梯度与远端磁荷

沿用[入口](README.md)的最近邻临界自由态。对有限非空 $S\subset\mathbb Z^3$、递增实函数 $H(\sigma_S)$，记
$$
 \begin{aligned}
   \Delta_i H &= \tfrac12\big(H(\sigma^{i,+})-H(\sigma^{i,-})\big),
     &D_i&=E\Delta_iH,\\
   b_i&=\sum_{j\in S\setminus\{i\}}G(i,j),
     &B&=\max_{i\in S}b_i,\\
   n_i(r)&=\#\{j\in S:0<|i-j|_\infty\le r\},
     &V_i&=\sum_{r=1,2,4,\ldots} q_r n_i(r)^2 .
 \end{aligned}
$$
这里 $q_r=G(0,re_1)=g_r^2$。允许读数依赖额外独立资料，并在最后平均。用[磁投影](../../higher/signed.md)的 $\ell(H)=\lim_{|y|\to\infty}E[\sigma_y H]/G(0,y)$。这个极限平移不变，单站自旋的荷为一。

**单层估计。** 对所有上述 $S,H$，有
$$
 \boxed{\qquad
 c\sum_{i\in S}\frac{D_i}{1+\sqrt{V_i}}
       \ \le\ \ell(H)\
       \le\ \frac{e^{C B}-1}{C B}\sum_{i\in S}D_i .
 \qquad}                                                         \tag{1}
$$
在 $B=0$ 时右侧前因子取一。常数只依赖原模型。上盖中的 $C$ 可取 $(1-\tanh(6\beta_c))^{-1}$。证明用[任意实场下的赔率上界](../../box/posterior.md)、[滑动幂](../../rigidity/upper.md)及 t13v 的[有限图对数损失 (1)](../../../20261211-ising-kac-fold/weak.md)。保留其候选状态。

## 前缀的条件协方差

每站分配一个独立均匀时间，按从小到大给出自旋。写 $P$ 为 $i$ 之前的已给站集，$\mathcal F_P$ 为其自旋资料。给定 $i$ 的时间为 $t$，$P\subset S\setminus\{i\}$ 为参数 $t$ 的独立抽取。对任一确定 $P$ 不含 $i$，记
$$
 \begin{aligned}
  C_i(P)&=\operatorname{Cov}(\sigma_i,H\mid\mathcal F_P),
       &d_i(P)&=E C_i(P),\\
  a_{yi}(P)&=
       \frac{\operatorname{Cov}(\sigma_y,\sigma_i\mid\mathcal F_P)}
       {\operatorname{Var}(\sigma_i\mid\mathcal F_P)} .
 \end{aligned}
$$
由 FKG 和有限能量，$C_i(P)\ge0$ 且分母至少为 $\operatorname{sech}^2(6\beta_c)$。$\sigma_i$ 二值，故 $a_{yi}$ 是 $y$ 的条件均值在 $i$ 取两号时的半差，满足 $0\le a_{yi}(P)\le G(y,i)$。后项来自实场差比较，在删掉 $P$ 后撤掉其诱导场，再用 GKS 补图。该界也用于 $y$ 换为 $S$ 中另一枚未给的站。

把两枚条件期望鞅的增量配对，在最后一站给出时 $H$ 已知，故对 $y\notin S$ 有精确式
$$
  E[\sigma_y H]=\sum_{i\in S}\int_0^1
           E_{P(t)} E\,[ a_{yi}(P)\, C_i(P)]\,dt .                 \tag{2}
$$
确实，给出 $i$ 的增量都是 $\sigma_i-E[\sigma_i\mid\mathcal F_P]$ 的倍数，系数分别为 $a_{yi}(P)$ 和 $C_i(P)/\operatorname{Var}(\sigma_i\mid\mathcal F_P)$。

## 从末次揭示向前的上盖

记 $D_i(t)=E_{P(t)}d_i(P)$，$\Psi(t)=\sum_i D_i(t)$。它们是有限多项式，$D_i(1)=E[\operatorname{Var}(\sigma_i\mid\mathcal F_{S\setminus i})\Delta_iH]\le D_i$。在以下两式，固定 $i,j$，以 $A$ 为参数 $t$ 在 $S\setminus\{i,j\}$ 上的独立抽取，令 $A_i=E_A d_i(A)$、$A_j=E_A d_j(A)$。按全协方差公式，
$$
 \begin{aligned}
       d_i(A)-d_i(A\cup\{j\})&= E[a_{ij}(A) C_j(A)],\\
       A_i-D_i(t)&=t E_A E[a_{ij}(A) C_j(A)]\le tG(i,j) A_j .
 \end{aligned}
$$
交换 $i,j$，消去 $A_i$，得
$$
 A_j\le\frac{D_j(t)+tG(i,j)D_i(t)}{1-t^2G(i,j)^2}.
$$
对独立抽取的期望按 $t$ 求导，逐个改变一枚入选指标。令 $m=\tanh(6\beta_c)$，则 $G(i,j)\le m<1$ 于 $i\ne j$，于是
$$
 \begin{aligned}
 -\Psi'(t)&\le
   \sum_{i\ne j}G(i,j)
       \frac{D_j(t)+tG(i,j)D_i(t)}{1-t^2G(i,j)^2}\\
 &\le \frac{B}{1-m}\Psi(t).
 \end{aligned}
$$
第一行两个分子相加时可先在第二项对换 $i,j$。积分得 $\Psi(t)\le e^{C B(1-t)}\Psi(1)$。将 (2) 除以 $G(0,y)$，用 $a_{yi}\le G(y,i)$ 且 $G(y,i)/G(0,y)\to1$，得 $\ell(H)\le\int_0^1\Psi(t)\,dt$。这就证明 (1) 上盖。此段对 $B$ 没有小量假设。

## 前缀足够稀时的逐图样下盖

记 $b_i(P),V_i(P)$ 为把上面的邻站限制在 $P$ 后的量。有固定 $\epsilon,c_0>0$ 使
$$
 b_i(P)\le\epsilon,\quad V_i(P)\le1
 \quad\Longrightarrow\quad
   \liminf_{|y|\to\infty}
      \frac{\operatorname{Cov}(\sigma_y,\sigma_i\mid\mathcal F_P)}
           {G(0,y)}\ge c_0                                       \tag{3}
$$
对每一枚固定图样成立。原图上 $P$ 中的钉值可有任意符号。

先只删 $P$，记零场二点为 $G'$。把所有碰 $P$ 的边强从零插回 $\beta_c$，每条边 $ab$ 的导数由 Lebowitz 上盖于
$$
                    G(i,a)G(y,b)+G(i,b)G(y,a).
$$
先在自由有限宿主操作，全程均可用完整无限格二点上盖上述因子。每个 $j\in P$ 至多碰六条边，邻站二点用 GKS 与固定近邻二点比较。固定 $P$ 送远，得到
$$
      \liminf_{|y|\to\infty}G'(i,y)/G(0,y)\ge1-C b_i(P).
$$
取 $\epsilon$ 充分小，右侧至少为 $3/4$。

现在给删图的每一余站 $a$ 加上 $h_a=\beta_c\sum_{j\in P:j\sim a}\sigma_j$。这精确恢复给定图样后的条件律。对该删图应用上述有限图对数损失，分母用刚证的下盖。具体地，$a,b$ 在诱导场支撑上时，按 $r=\max(1,|i-a|_\infty,|i-b|_\infty)$ 有
$$
              \limsup_{|y|\to\infty}
          \frac{-\kappa'_4(i,y,a,b)}{G(0,y)}\le Cq_r .
$$
这里 $\kappa'_4$ 是删图零场累积量。取 $b$ 离 $i$ 较远。若 $|a-b|_\infty\ge r/2$，用 GKS 消去配对 $(i,a)(y,b)$，所剩两项的一条短腿为 $(i,b)$ 或 $(a,b)$。若 $|a-b|_\infty<r/2$ 且 $r>1$，则 $a,b$ 都距 $i$ 至少 $r/2$，消去 $(i,y)(a,b)$ 即可。有重合且 $r=1$ 时直接用有界近邻二点。各乘积都用完整图上盖，含 $y$ 的腿与 $G(0,y)$ 之比趋一。此证明仅需删图上的 GKS，未要求删图具备全格的定倍比较。

将 $a,b$ 按所碰的钉站归回 $P$，半径至多改变一个格步，因此
$$
 \sum_{a,b}|h_ah_b| q_{\max(1,|i-a|_\infty,|i-b|_\infty)}
       \le C V_i(P).
$$
故条件协方差相对于 $G'(i,y)$ 的下极限至少为 $\exp(-C V_i(P))$，得 (3)。对数损失可先在有限图使用，再令宿主自由耗尽。在固定足够大的 $y$ 上，删图自由二点由下盖严格正，所以有限宿主充分大时分母也正。恢复诱导场的极限即原无限自由态的固定有限条件律。

## 随机次序只付平方根

由滑动幂，$b_i\le C\sum_r q_r n_i(r)\le C'\sqrt{V_i}$，其中 $r$ 取二幂。随机抽取给出
$$
 E_P b_i(P)=t b_i,\qquad
 E_P V_i(P)\le t^2 V_i+C t b_i .
$$
后一项用 $\sum_{r\ge d,\ r\ {\rm 二幂}}q_r\lesssim q_d$。因此 $0\le t\le c/(1+\sqrt{V_i})$ 时，取足够小的同一个 $c$，(3) 前件成立的概率至少为一半。

固定任意 $P$ 时，
$$
 \frac{C_i(P)}{\operatorname{Var}(\sigma_i\mid\mathcal F_P)}
     \ge E[\Delta_iH\mid\mathcal F_P].
$$
左侧是给定 $i$ 两号后的条件期望半差。把 $H$ 中的 $i$ 固定为正或负，余自旋的条件律随 $i$ 递增，故半差分别下盖两个条件律对 $\Delta_i H$ 的平均，再取二者的混合即可。用 (3) 于 (2)，对满足前件的每个确定 $P$ 积分掉全部自旋后至少贡献 $c_0D_i$。其余部分保留非负性。积分上述长度的时间段就得到 (1) 下盖。

## 两层的对应站

对两份独立原格，令 $Z_i=\sigma_i+\tau_{ki}$，$k\ge1$ 为整数。取任意递增 $F(Z_S)$，记 $\alpha=\ell(E[F\mid\sigma])$、$\beta=\ell(E[F\mid\tau])$。以 $Z_i=2$ 和 $-2$ 间的总振幅定义
$$
             w_i=E[F(Z^{i,2})-F(Z^{i,-2})]\ge0 .
$$
在其余两层表固定后，$\sigma_i$ 和 $\tau_{ki}$ 的各条件概率都在 $[c,1-c]$ 内，其中 $c=(1-\tanh(6\beta_c))/2$。故两层的平均单站半差各自与 $w_i$ 双侧可比，无关项 $w_i=0$ 也成立。以 $B_k,V_i^{(k)}$ 表细层的量，即在 $kS$ 上计算。由 (1) 立即得到
$$
 \boxed{\qquad
  \alpha \ \ge\
      c\,\frac{\sum_i w_i/(1+\sqrt{V_i})}{\sum_i w_i}\,
      \frac{C B_k}{e^{C B_k}-1}\,\beta .
 \qquad}                                                         \tag{4}
$$
若全部 $w_i=0$ 则两侧的荷均为零。交换两层也成立，相应更换 $V,B$。引稿[单根 (5)](../root.md)给的是同号条件下的随机序，(4) 比较的是移到无穷远后的磁荷，未给那个有限根随机序。

例取 $S\subset Q_R$ 有 $N$ 站，互距至少 $cR/N^{1/3}$。按二幂求和，$B_k\lesssim N q_{kR}$，$\max_i V_i\lesssim N^2 q_R$，故所有递增 $F$ 有
$$
              \alpha \ge
     \frac{c\,e^{-C N q_{kR}}}{1+N g_R}\,\beta .                    \tag{5}
$$
其中 $N g_R$ 可以无界。固定倍率下，$N g_R^2$ 很大时还不足以给[稀疏极值 (1)](../sparse.md)所需的正下确界。
