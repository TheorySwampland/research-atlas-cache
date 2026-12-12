# 任意长屏蔽串的相对乘法

对象是题定原格，原点记为 $0$，$B_r$ 为最大范数格盒，$g_r=\sqrt{G(0,\lfloor r\rfloor e_1)}$。采用[有号投影 (1)][signed]、[任意共同实场的相对密度上盖 (3)][ratio]、[零场接线单臂][arm]与[滑动幂][power]。以下使用这些候选输入，改进 [t13v 屏蔽 (4)][old] 中串联很多块时的误差。无需尺度律。

## 记号与一步

设 $U=e^{\sigma(h)}/E e^{\sigma(h)}$ 是任意有限支撑实场权，可含硬钉。写
$$
    m_U=E[U\sigma_0],\quad F_U=U(\sigma_0-m_U),\quad
    b(U)=\ell(F_U)=\lim_{|z|\to\infty}
                       \frac{\operatorname{Cov}_U(\sigma_0,\sigma_z)}
                                   {G(0,z)} .
$$
这里 $\ell$ 为原格远端磁泛函。FKG 及 DSS 给 $0\le b(U)\le1$。$\pi_r$ 为在零场下条件到 $\partial B_r$，用整数半径，固定比例取整不影响各估计。若源在 $B_{r/C_0}$，取固定大常数 $C_0$，记
$$
                         a_r(U)=\|\pi_rF_U\|_\infty/g_r .
$$
另取实场归一权 $W$，其源在 $B_{R/C_0}\setminus B_t$，$t/r$ 充分大。以 $U*W=UW/E(UW)$ 记联合权。则
$$
 \boxed{\quad
 \|\pi_R F_{U*W}-b(U)\pi_R F_W\|_\infty
      \le C g_R (r/t)^\gamma \big(b(U)+a_r(U)\big).
         \quad}                                                    \tag{1}
$$
特别地，
$$
 \begin{aligned}
    a_r(U)&\le C,\qquad b(U)\le C a_r(U),\\
    |b(U*W)-b(U)b(W)|&\le C (r/t)^\gamma (b(U)+a_r(U)),\\
    a_R(U*W)&\le C b(U)+C (r/t)^\gamma (b(U)+a_r(U)).
                                                                    \tag{2}
 \end{aligned}
$$
常数不依赖 $R/t$，场可极强或极稀疏。

## 远侧投影

若 $L$ 只读 $B_l$ 且 $E_W L=0$，$l\le R/C_0$，有
$$
                 \|\pi_R(WL)\|_\infty
                            \le C (g_R/g_l) E_W|L| .               \tag{3}
$$
事实上按[共同实场密度上盖][ratio]，在 $W$ 下，给定 $\partial B_R$ 后 $B_l$ 内的分布相对 $W$ 下边际的密度与一相差至多 $C g_R/g_l$。这允许 $W$ 的源分布在两端之间。另有 $\|\pi_R W\|_\infty\le C$，因为在原零场下 $W$ 仅在 $B_{R/C_0}$，均值一，直接用[两区相对密度][arm]。合并即得 (3)。对硬钉可从有限实场取极限。

以 $U$ 代 $W$，半径取 $r$，$L=\sigma_0-m_U$，$l=1$，得 $a_r(U)\le C$。因 $\ell(F_U)=\ell(\pi_r F_U)$，由 $\ell$ 在 $B_r$ 的一次矩界得 $b(U)\le C a_r(U)$。同一理由对 (1) 的投影差给 (2)。

## 把误差带过整块

取 $l=\lfloor t/2\rfloor$。令 $V=\pi_l U$、$T=\pi_l F_U$、$Y=\pi_l\sigma_0$。由零场相对密度及[有号投影][signed]，
$$
 \|V-1\|_\infty\le C g_t/g_r,\qquad
 T=b(U)Y+E_1,\qquad
 \|E_1\|_\infty\le C a_r(U)g_t (r/t)^\gamma .                    \tag{4}
$$
第二项先按最近邻性将 $F_U$ 换作 $\pi_r F_U$。该读数均值零、磁泛函值为 $b(U)$，一次矩至多 $g_r a_r(U)$。有号图样展开的外系数正是 $Y$，且 $\|Y\|_\infty\le Cg_t$。缩小 $\gamma$ 后 $g_t/g_r\lesssim(r/t)^\gamma$。

写 $\nu L=E_W L$，$d=\nu V$。因 $W$ 的源在 $B_t$ 外，投影到 $\partial B_R$ 前有精确等式
$$
     \pi_R F_{U*W}=\pi_R\left[W\left(\frac{T}{d}
                          -\frac{\nu T}{d^2} V\right)\right],
         \qquad \pi_R F_W=\pi_R[W(Y-\nu Y)] .
$$
第一式来自 $m_{U*W}-m_U=\nu T/d$。括号之差
$$
              L=T/d-(\nu T)V/d^2-b(U)(Y-\nu Y)
$$
只读 $B_l$，且 $\nu L=0$。由 (4)，$d=1+O(g_t/g_r)$，故
$$
          \|L\|_\infty\le C(b(U)+a_r(U))g_t(r/t)^\gamma .
$$
对它用 (3)，便得 (1)。若停在 (4)，没有 (3) 多给的 $g_R/g_t$，块宽无界时无法迭代。

## 任意多块

将任意有限多组归一权 $W_i$ 的源放在 $B_{r_i/C_0}\setminus B_{t_i}$，第一块可包含原点。假定 $b(W_i)\ge c_*>0$，$r_i/t_{i+1}\le\delta_*$，其中 $\delta_*$ 只依赖 $c_*$ 及模型且取得充分小。于是 $U_i=W_1*\cdots*W_i$ 满足
$$
       a_{r_i}(U_i)\le C_{c_*} b(U_i),\qquad
       \left|\log b(U_m)-\sum_{i=1}^m\log b(W_i)\right|
           \le C_{c_*}\sum_{i=1}^{m-1}(r_i/t_{i+1})^\gamma .       \tag{5}
$$
具体以 $C\ge1$ 同时上盖 (2) 各常数，取 $A=4C/c_*$。第一块满足 $a\le A b$。若到第 $i$ 块成立，令 $C\delta_*^\gamma(1+A)\le c_*/2$，(2) 使下一步 $b(U_{i+1})\ge c_* b(U_i)/2$，而 $a_{r_{i+1}}(U_{i+1})\le2C b(U_i)$，故归纳封闭。再缩小 $\delta_*$ 使每一步相对于 $b(U_i)b(W_{i+1})$ 的误差至多一半，取对数即得 (5)。累计的 $b(U_m)$ 无需预设下盖。

[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[ratio]: ../../20261211-tangent-uniqueness/box/posterior.md
[arm]: ../../20261211-tangent-uniqueness/fk/mixing.md
[power]: ../../20261211-tangent-uniqueness/transport/local.md
[old]: ../../20261211-ising-kac-fold/extremal/screen.md
