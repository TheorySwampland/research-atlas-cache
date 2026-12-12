# 逐站平衡副本与三次磁多项式的投影余项

本页处理[逆二点等价命题](../inverse/equivalence.md)第 5 项的有限图改写。取 $n$ 个站的有限零场铁磁图，全支撑，原自旋向量为 $\sigma$，$G=E[\sigma\sigma^\top]$，$P$ 是向一次自旋张成空间的正交投影。令 $A,B$ 为站的三元子集，可相交，写 $\sigma_A=\prod_{i\in A}\sigma_i$。外部查重中，Lauritzen、Uhler 和 Zwiernik 的[早期稿 §5.2，命题 5.3](https://arxiv.org/pdf/1905.00516v1#page=22)处理零场环图的逆二点符号。以下改写及推导不以该文为前提。

## 逐站固定总和

取 $N$ 份独立自旋 $\sigma^k$，$N$ 为偶数，设

$$
      S=\sum_{k=1}^N \sigma^k,\qquad M_A=\sum_{k=1}^N \sigma_A^k .
$$

则在固定图上，

$$
 \boxed{\displaystyle
       \frac1N E[M_A M_B\mid S=0]
          = E[(I-P)\sigma_A\,(I-P)\sigma_B]+O_{G,A,B}(1/N).} \tag{1}
$$

条件模型的每一站取 $\{\pm1\}^N$ 中坐标和为零的向量，各站间按原耦合乘向量内积。证明对所有固定奇数阶 $A,B$ 同样成立。特别地，在各任意固定图上，若有无穷多个偶数 $N$ 的左侧非负，即可推出[三次余项命题](../inverse/equivalence.md#三次余项)。单独固定 $N$ 还不够。

写 $u_A=(I-P)\sigma_A$。在 $S=0$ 上用 $u_A$ 逐项代换 $M_A$ 中的 $\sigma_A^k$ 不改总和。令
$\phi(v)=E e^{iv\cdot\sigma}$、
$f_A(v)=E[u_A e^{iv\cdot\sigma}]$ 和
$g(v)=E[u_Au_B e^{iv\cdot\sigma}]$。
因为 $N$ 偶，$S$ 各坐标是偶数，离散 Fourier 反演只需在 $D=[-\pi/2,\pi/2]^n$ 上积分。按同一与不同副本配对，

$$
 \frac1N E[M_A M_B\mid S=0]
  = \frac{\int_D (g\,\phi^{N-1}
                 +(N-1)f_A f_B\,\phi^{N-2})\,dv}
         {\int_D\phi^N\,dv}.
$$

由全支撑，$|\phi|=1$ 仅在原点。零点附近
$\phi=1-\frac12v^\top Gv+O(|v|^4)$，$G$ 严格正定。分母可比于 $N^{-n/2}$，在任一小球外的积分指数小。$g(v)-g(0)\phi(v)=O(|v|^2)$，而奇性与 $u_A$ 对每枚自旋正交给 $f_A=O(|v|^3)$，$B$ 同理。分子减去 $g(0)$ 倍分母后，归一误差的两项依次是 $O(1/N)$ 和 $O(1/N^2)$，证得 (1)。

## 四个副本

$N=4$ 时，左侧对全部奇数阶 $A,B$ 非负。把四坐标标为 $(\mu,\nu)\in\{\pm1\}^2$，三条非常数特征标 $\chi_1=\mu,\chi_2=\nu,\chi_3=\mu\nu$。每一站的六个平衡向量正好是 $\pm\chi_j$。写
$\sigma_i^{\mu\nu}=\sum_j z_{ij}\chi_j(\mu,\nu)$，则单站 $z_i$ 是均匀带号坐标轴，所有混合单项式的均值非负。每条相互作用成为 $4J_{i\ell}\sum_j z_{ij}z_{\ell j}$。指数展开保持此非负性。$M_A$ 的展开是系数非负的单项式之和，因为其系数为四个坐标上若干特征标乘积的总和，非零时等于四。故 $M_A M_B$ 的期望非负。

## 全部单项式非负的基的限制

仅要求三次读数的系数非负，也不能把上面的基变换原样扩到 $N\ge6$。更精确地，设 $U\in\mathbb R^{N\times(N-1)}$ 的列为常数正交补的一组正交归一基，$z=U^\top \sigma$，其中 $\sigma$ 在一站的全部平衡向量上均匀。设对所有 $a,b,c$，

$$
      T_{abc}=\sum_k U_{ka}U_{kb}U_{kc}\ge0 ,
       \qquad E[z_a z_b z_c z_d]\ge0\quad\text{对全部 }a,b,c,d .
$$

这两项在 $N\ge6$ 时矛盾。确实，

$$
    \sum_{a,b} T_{abc} z_a z_b=\sum_k U_{kc}\sigma_k^2=0 .
$$

乘以 $z_i z_j$ 取期望后，每项非负。若 $T_{ijc}>0$，则 $E[z_i^2 z_j^2]=0$。但每个 $E[z_i^2]>0$，故 $T_{iic}=0$ 对所有 $i,c$。这说明第 $i$ 列平方是常数，$|U_{ki}|=1/\sqrt N$。两列 $i\ne j$ 的逐点乘积非零且与常数正交，因此有某个 $c$ 满足 $T_{ijc}>0$。故每一个平衡向量在该基只有一个非零坐标，且其模必为 $\sqrt N$。至多 $2(N-1)$ 份平衡向量，而 $\binom N{N/2}>2(N-1)$ 对 $N\ge6$，矛盾。

这里排除的只是一种逐项全正展开。没有给出 (1) 左侧为负的例子，也没有证明它在 $N\to\infty$ 时的符号。若要借此推进原三维问题，还须把逆二点符号与外响应消去相连。

## 附记 · 三个共用站与任意多支路

设零场铁磁图删去三个站 $S=\{1,2,3\}$ 后分成若干块。每块至多选一个可见站 $x_i$，另保留 $S$ 全部，所得可见集合记为 $V$。则任意两块的可见站满足

$$
         \boxed{\displaystyle
     -(G_V^{-1})_{x_i x_j}
       =\frac{\tau\,c_i c_j}
          {d_i d_j(1+\tau\sum_\ell c_\ell^2/d_\ell)}\ge0
                        \qquad(i\ne j).} \tag{2}
$$

这里 $f_i=E[\sigma_{x_i}\mid\sigma|_S]$，$d_i=E(1-f_i^2)>0$，按关于三个公平符号的展开
$f_i=p_i\cdot\sigma|_S-c_i \sigma_1\sigma_2\sigma_3$。$c_i\ge0$ 用[四终端符号](../inverse/five.md#三个已知符号)，允许任意隐藏站。$P_S$ 表向三个单自旋作线性投影，$\tau=E[((I-P_S)\sigma_1\sigma_2\sigma_3)^2]>0$。

事实上，给定三个站后不同块独立。因此扣去三个站的线性预测后，留下的协方差矩阵是
$\operatorname{diag}(d_i)+\tau c c^\top$。一秩求逆给 (2)，因为这个逆恰是 $G_V^{-1}$ 在全部 $x_i$ 上的主块。

特别是 $K_{3,m}$ 加三个共用站之间任意铁磁键时，$V$ 可取整个图。若 $x_i$ 至三个共用站的键全严格正，则 $c_i>0$，见[三脚星系数](../inverse/equivalence.md#三次余项)。于是两枚这样的叶片对应的逆二点严格负。式 (2) 没有处理任一端本身是共用站的符号。
