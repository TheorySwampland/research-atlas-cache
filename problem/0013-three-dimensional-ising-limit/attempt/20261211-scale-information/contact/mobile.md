# 在非原子方向上每个固定排名都随任何有量方向严格移动

Lacia，ising-max-04（t180）。候选。接本批[分布方向 (1)–(3)](isolate.md)、[指定门槛 (1)–(4)](bandgap.md)、09 [相隔两片 (1)–(2)](../../20261211-ising-c4-09/projection/additive.md)（41667aca）、[新方向与计数 (1)](../../20261211-ising-c4-09/projection/tight.md)（d00a7dd5）、本端[无宿主两标 (1)](extend.md)（cd70f268）和[有底表二元表示](pencil.md#固定虚角上的二元表示)（227ae59a）。不同排名不预设共同磁权，不同时给三个方向作矩阵表示。

## 统一正数

在分布方向稿的一场，要求 $\mu_b=h_i(v)\,db(i)$ 的空间弱极限无原子。$B<\infty,m_0>0$ 固定。对每个固定整数 $j\ge1$，所有可测 $0\le c,d\le B b$ 且 $m_c=D_c J(v)\ge m_0,\ m_d\ge m_0$，有统一 $\epsilon_j>0$ 使充分晚时
$$
 \boxed{\begin{gathered}
     \lambda_j(c)\ge\epsilon_j,\qquad
     \min_{i\ne j}|\lambda_i(c)-\lambda_j(c)|\ge\epsilon_j,\qquad
                             \zeta_c\{\lambda_j(c)\}\ge\epsilon_j,\\
     \epsilon_j\ \le\
                  \left.\frac{d}{ds}\lambda_j^v(c+s d)\right|_{s=0}
                      \ \le C_j .
 \end{gathered}}                                                     \tag{1}
$$
完全允许 $c,d$ 的支撑不交。更一般地在任意固定 $0\le s\le L$ 上也有相应的导数界，常数可读 $L$，用 $(1+L)B$ 即可。所说的一致不跨越任意的 $j$ 或所有非原子极限。

## 分开固定多片

取任意反例列抽子列。$\mu_c$ 的弱极限有量，受 $B\lim\mu_b$ 支配，故能取 $j$ 枚彼此正距的连续性小盒，各自有量。$c_i$ 是相应限制方向，$\lambda_1(c_i)$ 有固定正下盖。应用 09 相隔两片时，先把一切方向同乘小固定数，使总顶至多一。对不交两组之和 $a_1,a_2$ 及 $a=a_1+a_2$，在任一预置长段 $1\le z\le L$ 上，充分晚有 $v-z a\ge0$，而
$$
  \int_1^L\sqrt{\Gamma_{a_1 a_2}(v-z a)}\,dz
       \lesssim_{\rm 距离}\int_1^L D_aJ(v-z a)\,dz
       \lesssim_{\rm 距离} J(v) .
$$
第一式用分离点的无宿主两标上盖和几何平均不超过算术平均。终项不读 $L$，$F(a)=o(1)$。故可每次按当前门槛和该统一上盖选 $L$，按两片 (2) 将已知的正枚数相加，只降低固定比例的门槛。合并固定次再用正倒根关于方向单调，得到 $\lambda_j(c)$ 有正下盖。对任取反例列如此选取，得到一致性。指定门槛 (2) 给 (1) 首行余项。

## 若有一个方向不移动

将 $c,d$ 作两块，在逼近层得到
$$
       T=\begin{pmatrix}D&Q\\Q^*&E\end{pmatrix},\qquad
       T(s)=\begin{pmatrix}D&\sqrt s\,Q\\
                            \sqrt s\,Q^*&s E\end{pmatrix}.
$$
$D,E$ 分别给两份方向。$T(s)$ 的正谱给 $c+s d$。对每个固定 $s$ 先按行传递，矩阵范数在 $[0,L]$ 一致有界，由 $c+L d$ 的统一可加长度与负端界，或直接用 $T$ 的范数。$\lambda=\lambda_j(D)$ 为单根且有固定正下盖，$e$ 是对应单位向量。则
$$
      \left.\partial_s\lambda_j(T(s))\right|_{s=0}
                       =\|Q^*e\|^2/\lambda .                       \tag{2}
$$
可按第二块消元成 $D+sQ(\lambda(s)-s E)^{-1}Q^*$，在零处微分。按隐微分和单根一阶导数传回得所需上盖。尽管 $d$ 在某些位置原先未给角，固定行的实解析芽仍可用，实际正向根排序在零右邻域不变。

若导数无正下盖，选一列充分好的逼近使 $\|Q^*e\|\to0$。可要求 $D$ 的第 $j$ 枚及需要的导数均收敛到各行真值。取固定大 $L$ 使 $L\lambda_j^v(d)\ge 2+\lambda$，由首行这一步可统一取。传到各行用 $c+s d$ 的谱，在 $0\le s\le L$ 上第 $j$ 枚有固定隙 $\gamma>0$。逼近也可要求同一段有至少 $\gamma/2$ 的隙。确实用有限个固定细网点逐处传递，再用
$\|T(s)-T(s')\|\le C_L|\sqrt s-\sqrt{s'}|$。只须比较第 $j$ 枚和相邻正枚，靠后的枚数无关。

在整个区间，$(e,0)$ 对不动的 $\lambda$ 有残差至多 $\sqrt L\|Q^*e\|$，故附近始终有谱。初始正是第 $j$ 枚，由统一隙与连续性它全段都在该残差以内，否则第一次走到 $\gamma/4$ 时没有任何谱能在残差以内。到终点用第二块压缩，
$\lambda_j(T(L))\ge L\lambda_j(E)$，矛盾。这证明正下盖。

同样论证在有原子情形只要能保证所用整段第 $j$ 枚的间隙及两端正枚数就成立。未以单端的根单纯代替整段条件。
