# 两个衰减阶之间的统一公式

沿用[二阶矩阵 (1)](gram.md)、[逆矩阵跨层项 (1)–(7)](resistance.md)中的所有假定、记号和小强度限制。本页对固定 $L$ 的所有原格、实际切线和 $0<t\le t_0(L)$ 一致。每一对取的是自己对应的 $\lambda=\lambda_\infty(t)$，允许 $\lambda=0$ 或与 $j$ 同变。

**公式。** 记 $a_j=(H_j)_{11}$，$d_j'=(H_j)_{22}$，$c_j=-(H_j)_{12}$。则
$$
 \begin{aligned}
    a_j/c_j&=1+d_2 j\lambda+O(\sqrt\lambda+\lambda\log(1+jt)),\\
    d_j'/c_j&=1+d_1 j\lambda+O(\sqrt\lambda+\lambda\log(1+jt)),\\
    c_j^{-1}&=t^{-1}+(d_1+d_2)j+d_1 d_2 j^2\lambda\\
            &\quad+O\left(\log(1+jt)+j\sqrt\lambda+
                                      j\lambda\log(1+jt)\right).
 \end{aligned}                                                       \tag{1}
$$
因此 $j\to\infty$ 时，以上三式的相对误差**一致**为 $O(j^{-1/2})$。若 $jt\to\infty$、$j\lambda\to z\in[0,\infty)$，则
$$
 \begin{split}
          j c_j&=\frac{1}{d_1+d_2+d_1d_2z}+o(1),\\
 \frac{c_j}{\sqrt{a_j d_j'}}&=\frac{1}{\sqrt{(1+d_1z)(1+d_2z)}}+o(1).
 \end{split}                                                        \tag{2}
$$
当 $j\lambda\to\infty$ 时有 $j^2\lambda c_j=1/(d_1d_2)+o(1)$。若固定两层的磁荷在阶 $p$ 首次不同，先让 $t$ 变小再选过渡的层数，则由[逆矩阵跨层项 (2)](resistance.md)，过渡发生在 $j\asymp t^{1-p}$，常数依该对而定。若定住 $t$ 而移动两枚场，(2) 也适用，不要求有一致的首个不同阶。

## 差报告预测量的衰减

先证
$$
       e(s')\le C(s'/s)^3 e(s),\qquad 0<s'\le s\le t_0.            \tag{3}
$$
沿用[逆矩阵跨层项 (8)](resistance.md)的纯差报告密度 $p_s$ 和有号密度 $q_s$。标准高斯空间的噪声算子 $\mathcal T_\rho$ 将 $l$ 阶 Hermite 项乘 $\rho^l$，故 $q_{s'}=\mathcal T_{\sqrt{s'/s}}q_s$。且 $q_s$ 在三阶以下为零。由统一负矩和正矩界，
$$
    \sqrt{e(s')}\le C\|q_{s'}\|_4,\qquad
             \|q_s\|_{4/3}\le C\sqrt{e(s)}.
$$
若 $s'/s\le1/9$，在两端各抽一枚 $\mathcal T_{1/\sqrt3}$，分别用 $L^{4/3}$ 到 $L^2$ 及 $L^2$ 到 $L^4$ 的高斯超收缩。中间的 $\mathcal T_{3\sqrt{s'/s}}$ 在所用二范数子空间的算子范数至多 $(3\sqrt{s'/s})^3$。若 $s'/s>1/9$，只用 $e(s')\le e(s)$。

由[逆矩阵跨层项 (1)、(4)、(7)](resistance.md)及其证明，
$$
   S=\sum_{j\ge0} e(c_j)\asymp\lambda\le Ct^2,\qquad
   u_j+\lambda_j\le C\lambda,\qquad
   h_j\asymp t/(1+jt).
$$
$u_j=v^{\mathsf T}H_jv$。又 $c_j$ 逐步递减，且在 $0\le j\le1/t$ 有 $c_j\ge\eta t$，$\eta>0$ 固定，均由[二阶矩阵 (7)](gram.md)的相对误差。故 $e(\eta t)\le Ct\lambda$。当 $j\ge C_0/t$，$C_0$ 固定足够大，有 $c_j\le\eta t$，于是由 (3)
$$
     e(c_j)\le Ct\lambda(1+jt)^{-3}.
$$
记 $S_k=\sum_{j\ge k} e(c_j)$，这次取**尾和**。以上估计给出
$$
      S_k\le C\lambda(1+kt)^{-2},\qquad
         \sum_{j\ge0}\sqrt{h_j e(c_j)}\le C\sqrt\lambda.            \tag{4}
$$
第二式在 $j<C_0/t$ 用 Cauchy，在其后直接求和。

现在用[逆矩阵跨层项 (6)](resistance.md)自 $k$ 求和至无穷，结合 $\sum_{j\ge k}h_j^2\le C h_k$、(4) 及 Cauchy，
$$
       |\lambda_k-\lambda|\le C(S_k+\lambda h_k),\qquad
       \sum_{k<j}|\lambda_k-\lambda|
            \le C(\sqrt\lambda+\lambda\log(1+jt)).                 \tag{5}
$$
这里用到 $\lambda/t\le C\sqrt\lambda$，允许初始强度趋零。

## 对角与跨层项的比值

记 $r_j=a_j/c_j$，$s_j=d_j'/c_j$。取 $H=H_j$，$h=h_j$，$T=(I+HD_0)^{-1}H$，$Q=H_{j+1}-T$，并令 $c_T=-T_{12}$。由显式求逆，
$$
 \begin{aligned}
      T_{11}/c_T&=r_j+d_2\lambda_j=:r_T,\\
      T_{22}/c_T&=s_j+d_1\lambda_j=:s_T,\\
          1/c_T&=1/c_j+d_1 r_j+d_2 s_j+d_1d_2\lambda_j .
 \end{aligned}                                                       \tag{6}
$$
又 $a_j d'_j=c_j(c_j+\lambda_j)$，两对角均为 $\asymp h$，故
$$
            1/c_j\le C(h+\lambda)/h^2.
$$
由[二阶矩阵 (5)、(7)](gram.md)及 (6)，$c_{j+1}\asymp c_j$，$|Q_{12}|\le C c_j h^2$。

若 $h\ge\lambda$，则 $c_j\asymp h$。将
$$
     r_{j+1}-r_T
       =\frac{(Q_{11}+Q_{12})+(r_T-1)Q_{12}}{c_{j+1}}
$$
中的第一项用 $|Q_{11}+Q_{12}|\le\sqrt{Q_{11}}\sqrt{v^{\mathsf T}Qv}$ 估计，由[逆矩阵跨层项 (7)](resistance.md)得
$$
  |r_{j+1}-r_T|\le C\left(\sqrt{h e(c_j)}
            +h^{3/2}\sqrt\lambda +h^2|r_T-1|\right).              \tag{7}
$$
若 $h<\lambda$，改成 $|Q_{11}|\le C h^3$ 和
$r_T\le C h/c_j+C\lambda\le C\lambda/h$，直接得
$|r_{j+1}-r_T|\le C\lambda h$。两种估计对 $s$ 同样有效。

令 $w_j=r_j-1-d_2j\lambda$，则
$$
  |w_{j+1}|\le (1+C h_j^2)|w_j|+
    C\left(\sqrt{h_j e(c_j)}+h_j^{3/2}\sqrt\lambda+
                   \lambda h_j+|\lambda_j-\lambda|\right).
$$
其中 $h_j^2(j+1)\lambda\le C\lambda h_j$。由 $w_0=0$、(4)、(5)、$\sum h_j^2\le Ct$、$\sum h_j^{3/2}\le C\sqrt t$ 及 $\sum_{k<j}h_k\le C\log(1+jt)$ 即得 (1) 首行，第二行同理。最后
$$
             |1/c_{j+1}-1/c_T|\le C h_j^2/c_j\le C(h_j+\lambda).
$$
在 (6) 最后一式代入比值估计再求和，$d_1d_2(2k+1)\lambda$ 的求和恰给 $d_1d_2 j^2\lambda$。这证明 (1)。统一相对误差仅用
$$
 \frac{\sqrt\lambda+\lambda\log(1+jt)}{1+j\lambda}
                              \le C j^{-1/2}.
$$

## 核验范围

以上为候选工作推导。只处理既有预测迭代，未得原格非零的共同响应下界。[临界差表](gram-table.md)的物理实现仍须对每个固定深度先走网格极限。式 (1) 的矩阵误差一致，并不保证同一批原格试验作为层数增长时仍接近这个迭代。
