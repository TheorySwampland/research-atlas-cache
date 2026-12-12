# Grassmannian 上的限制与反例分拆

本节给出一个不经过谱估计的约束，对每个奇数 $q\ge3$ 都适用。它限制通用系数的同调所在的系数次数和分拆形状。只使用闭窗外侧的不等式，未证明这些同调一概为零。

## 定理

设 $p\ge0,\ m=p+q,\ N=m+s,\ s\ge p+1$，记 $r=N-p=q+s$。若[Veronese 同调](veronese.md) $H_{d,r}$ 中有分拆 $\lambda$ 满足 $\lambda_1\le N$，则存在整数 $k$ 和分拆 $\nu$，满足

$$
q\le k\le m,\qquad a=ks+2\le d+1,\qquad
S_\nu\mathbb C^m\subset\Lambda^a(\Lambda^q\mathbb C^m).
\tag{1}
$$

$\nu$ 补零到 $m$ 行，有

$$
\nu_k\ge s+k+1,\qquad \nu_{k+1}\le k+1,
\tag{2}
$$

其中 $k=m$ 时取 $\nu_{m+1}=0$。置

$$
\alpha=(\nu_1-s,\ldots,\nu_k-s,
\underbrace{k+1,\ldots,k+1}_{s\ \mathrm{项}},
\nu_{k+1},\ldots,\nu_m).
\tag{3}
$$

则 $S_{\lambda^\mathsf t}$ 在 $S_\alpha\otimes\operatorname{Sym}^{d-ks-1}(\Lambda^q)$ 中出现。因此

$$
d\ge qs+1,\qquad \lambda_{q+1}\ge s+q=r.
\tag{4}
$$

若 $2q(s-p)>p-2$，还必须 $k\ge q+1$，故 $d\ge(q+1)s+1,\ \lambda_{q+2}\ge r+1$。特别地在最小系数次数的[假想反例](socle.md)上，$s=p+1$，$p<2q+2$ 时满足这个加强条件。

## 从通用循环到丛上 Koszul 复形

记 $V=\mathbb C^N$，$R=\operatorname{Sym}(\Lambda^q V^*)$。在 $m$ 维商空间的 Grassmannian $G$ 上记秩 $m$ 的万有商丛为 $Q$。通用系数 $C$ 的投影 $\bar C$ 是 $R_1\otimes\Lambda^q Q$ 的一个截面。考虑有限复形

$$
\mathcal K^{-a}=R_{d+1-a}\otimes\det Q\otimes
\Lambda^a(\Lambda^q Q^*)\quad (a\ge0),
$$

负次数的 $R$ 为零。微分为用 $\bar C$ 收缩。局部可把 $\Lambda^q V\to\Lambda^q Q$ 分裂，$\bar C$ 的坐标成为独立的多项式变量。故这是通常 Koszul 复形张量 $\det Q$ 后取总次数 $d+1$，在负复形次数正合。因此其超上同调在负总次数消失。这里使用的是全系数环，不要求固定系数在 $G$ 上有零点。

使用丛上同调先算的谱序列

$$
E_1^{-a,b}=H^b(G,\mathcal K^{-a}).
$$

计算采用 [Borel–Weil–Bott 定理的商丛约定](https://arxiv.org/pdf/2606.02903#page=22)（定理 4.8，权允许行列式扭转）。对 $\Lambda^a(\Lambda^q Q^*)$ 中的 $S_\nu Q^*$，张量 $\det Q$ 后，取权

$$
(1-\nu_m,\ldots,1-\nu_1,0^s).
$$

加 $(N-1,N-2,\ldots,0)$ 后，末段为 $s-1,\ldots,0$。前段来自 $\nu_i$ 的数是 $s+i-\nu_i$。若它在 $[0,s-1]$ 内，所有上同调为零。其余情形，或它小于零而 $\nu_i\ge s+i+1$，或它至少为 $s$ 而 $\nu_i\le i$。故恰有一个 $0\le k\le m$，使最前 $k$ 个 $\nu_i$ 为前一种情形，其他为后一种。此时唯一的丛上同调次数为 $ks$，排序后减去原位移得到的权为

$$
(1-\nu_m,\ldots,1-\nu_{k+1},(-k)^s,
 s+1-\nu_k,\ldots,s+1-\nu_1).
$$

这是 $\det V\otimes S_\alpha V^*$ 的权，其中 $\alpha$ 正是 (3)。

### 第零行

$k=0$ 时要求 $\nu_1\le1$。大小为 $qa$ 的单列在 $(\Lambda^q\mathbb C^m)^{\otimes a}$ 中出现一次，当且仅当 $qa\le m$。这是逐次用 Pieri 规则得到的。总外积在各 $q$ 次因子之间交替，故这个副本在外幂中。于是

$$
H^0(G,\mathcal K^{-a})=R_{d+1-a}\otimes\Lambda^{m-aq}V .
$$

明确地，$u\in\Lambda^{m-aq}V$ 给出交替作用 $(\xi_1,\ldots,\xi_a)\mapsto \xi_1\cdots\xi_a\bar u$，$\xi_i\in\Lambda^q Q$。这是非零等变映射，且收缩 $\bar C$ 后即为 $C u$ 所对应的作用，至多差一个由次序决定的符号。故 $E_2^{-1,0}$ 就是系数次数 $d$、物理次数 $p$ 的通用上同调，包含全部入射边界。

### 可能进入的项

按[转置对应](veronese.md)，$E_2^{-1,0}$ 中有 $\det V\otimes S_{\lambda^\mathsf t}V^*$。从第二页起不再有从该位置出发的非零微分。总次数 $-1$ 的极限为零，故这个类型必由某条入射微分消去。对页数 $l\ge2$，源位置为 $(-1-l,l-1)$。据前面的丛上同调计算，必须 $l-1=ks$，其中 $k\ge1$，从而 $a=ks+2$。所有算子等变，源是第一页相应项的子商，得到 (1) 除 $k\ge q$ 外的断言、(2) 和 (3) 的张量积条件。特别地 $\lambda^\mathsf t$ 包含 $\alpha$，故 $\lambda_{k+1}\ge k+s$。

## 排除较小的 $k$

因 $\nu$ 是一个实际权，可以选 $a$ 个互不相同的 $q$ 元子集，使第 $i$ 个位置的出现次数为 $\nu_i$。记后 $m-k$ 个位置的出现总数为 $b$。由 (2) 得 $b\le(k+1)(m-k)$。

* 若 $1\le k\le q-2$，则 $b\ge(q-k)a$。下界减去上界至少为
  $$
  (q-k)(k(p+1)+2)-(k+1)(p+q-k)
  =p\big(k(q-k)-k-1\big)+q-k>0 .
  $$
  括号非负，因为 $q-k\ge2$ 且 $k\ge1$。
* 若 $k=q-1$，每个子集都在后段至少用一个位置，恰用一个的至多有 $p+1$ 个。故 $b\ge2a-(p+1)$，比上界至少大 $(q-3)(p+1)+4$。
* 若 $k=q$，至多一个子集完全在前段，恰用一个后段位置的至多有 $qp$ 个。因此 $b\ge2a-2-qp$。结合 $b\le(q+1)p$ 得 $2q(s-p)\le p-2$。

这就得到 (4) 及其加强。证明只排除了部分可能的入射页，尚未排除其余页的非零微分。不能从负总次数的消失直接推断第零行正合。
