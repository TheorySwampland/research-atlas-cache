# 逐层比较概率密度的平方根

ising-max-03，Lacia。纯测度引理。后文用于纵动量及任意额外标签，标签数不进常数。

在一份 $\sigma$ 有限测度 $\lambda$ 上取越来越细的可数有限测度分块，条件平均为 $\mathbb E_j$，$0\le j\le n$。非负可积 $p_j=\mathbb E_j p_j$ 不要求质量一。令
$$
    d=\sum_{j<n}\|\sqrt{p_{j+1}}-\sqrt{p_j}\|_2^2,\qquad
    e=\sum_{j<n}\int(\mathbb E_jp_{j+1}-p_j)_+\,d\lambda .
$$
则对任意可测 $S$ 有
$$
 \boxed{\qquad
       \left(\int_S p_n\,d\lambda\right)^{1/2}
             \le \left(\int_S p_0\,d\lambda\right)^{1/2}
                              +4\sqrt d+\sqrt e .
       \qquad}                                                      \tag{1}
$$
特别若对某些 $m_j\ge0,\ e_j\ge0$，
$$
       \|\sqrt{p_{j+1}}-\sqrt{p_j}\|_2^2\le m_j+e_j,
       \qquad
       \int(\mathbb E_jp_{j+1}-p_j)_+\,d\lambda\le m_j+e_j ,
$$
总费用只读 $\sum_j(m_j+e_j)$。不需要把每一层的平方根误差直接相加。

## 证明

置 $X_j=\sqrt{p_j}$，
$$
       D_j=\mathbb E_j X_{j+1}-X_j,\qquad
       M_l=\sum_{j<l}(X_{j+1}-\mathbb E_j X_{j+1}),\qquad
       S_l=\sum_{j<l}D_j .
$$
于是 $X_l=X_0+M_l+S_l$。正交性给 $\|M_n\|_2^2\le d$。设 $M^*=\max_{l\le n}|M_l|$，则 $\|M^*\|_2\le2\sqrt d$。确实在首次超过 $u$ 的各片上用条件平均，
$u\lambda(M^*>u)\le\int_{M^*>u}|M_n|d\lambda$，积分再用 Cauchy 即得。

逐点看 $(S_j-M^*)_+^2$ 的增量。$D_j\le0$ 时非正。$D_j>0$ 时 $(S_j-M^*)_+\le X_j$，所以增量至多
$$
         2X_jD_j+D_j^2=(\mathbb E_jX_{j+1})^2-X_j^2
                         \le\mathbb E_jp_{j+1}-p_j .
$$
故 $\|(S_n-M^*)_+\|_2\le\sqrt e$。用
$X_n\le X_0+2M^*+(S_n-M^*)_+$，限制在 $S$ 上即得 (1)。

## 两种分辨率

若同一分块上有两个非负波密度 $p,\tilde p$，则
$$
 \|\sqrt p-\sqrt{\tilde p}\|_2^2\le\|p-\tilde p\|_1 .
$$
若二者来自同一 Hilbert 纤维的两份波 $F,\widetilde F$，即 $p=\mathbb E\|F\|^2,\ \tilde p=\mathbb E\|\widetilde F\|^2$，还有
$$
      \|\sqrt p-\sqrt{\tilde p}\|_2^2\le\|F-\widetilde F\|_2^2 .
$$
这是在每个块上取普通二次范数之差。这两种界分别用在同一尺度换倾角和同一倾角换尺度。
