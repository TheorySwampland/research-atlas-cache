# 在原格对数时间经验极限上预算饱和

采用[净损失 (1)](net.md)、[条带率的双向传递 (1)](striprate.md)及[接触传递 (1)–(5)](transfer.md)所用的候选前件。用 $Y_t$ 记以 $e^t$ 个格距为单位的原格磁律。令 $\mu$ 为 $T_j\to\infty$ 上从固定起点到 $T_j$ 的均匀时间经验概率的任一弱极限。

由[双向传递第 3 节](striprate.md)，
$$
          \lim_j T_j^{-1}\int_{r_0}^{e^{T_j}}
                           i_{\rm lat}(2r)\,dr=\int i_X(2)\,d\mu(X).
$$
因此对原格接触费用 $L(r)$ 与其下包络 $g_{\rm disk}$，
$$
     \int g_{\rm disk}\,d\mu
        \le\liminf_j T_j^{-1}\int_{r_0}^{e^{T_j}} L(r)\,dr
        \le\limsup_j T_j^{-1}\int_{r_0}^{e^{T_j}} L(r)\,dr
        \le\int i_X(2)\,d\mu(X)<\infty .                             \tag{1}
$$
最后一处用[直扫 (2)](sweep.md)的 $b(r)$ 上界。由[净损失 (1)](net.md)，对 $\mu$ 几乎每个 $X$、几乎每个 $R$，有
$$
                     g_{\rm disk}(\sigma_{\log R}X)
                       \ge R i_X(2R)=i_{\sigma_{\log R}X}(2).
$$
$\mu$ 伸缩不变，故 $g_{\rm disk}\ge i_\bullet(2)$ 在 $\mu$ 下几乎处处成立。两端均可测，中间的 $c_R$ 无须单独作联合可测选择。由 (1) 取等，再用伸缩不变性和 Fubini，回到[净损失](net.md)得
$$
 \boxed{\quad
  c_R=i_X(2R),\qquad
         \lim_{n\to\infty}d_R^{(4^{-n})}(t,t)=0
                              \quad\text{对所有 }t>0 .
        \quad}                                                      \tag{2}
$$
量词仍为 $\mu$ 几乎每个 $X$ 及几乎每个 $R$。未使用任何纯幂振幅或指数存在。等号的其余后果包括 $b(e^T)/T\to0$，因为对每个反例列都可抽出经验极限，再用 (1) 及原格直扫的精确导数式。

**尚未包括**　(2) 只对严格类空时的实际臂代数取极限。要从中推出盘模群的等号，须同时证明极端速度的四角几何及代数逼近。还须处理不被这些概率看见的非固定轨道。
