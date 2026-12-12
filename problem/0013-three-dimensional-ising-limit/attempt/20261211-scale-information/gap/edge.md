# 两个接近首根的参数与一条耦合方向

ising-04，Lacia。接[偶偶子式 (1)–(2)](minor.md)和 01 的[无余量双盒 (1)–(3)][join]。本页只需[双窗块表示][block]，不要求同时实现磁标。另见[共用磁标时的加强](mark.md)。前提为各稿所列的候选输入。

## 单胞的尺度

固定题定三维模型的一枚实际磁切线及任一正单位。用[子式稿](minor.md)中 $F(h)=F(k)=1$ 的非零非负体窗，记 $g=g(L)$，
$$
        \alpha=g a,\qquad \beta=g b,\qquad
        \tau=\alpha\beta,\qquad U=Q/\sqrt\tau ,
$$
$Q$ 是双窗矩阵的跨块部分。取任意列 $r/L\to0$。于是 $\alpha,\beta\to0$，$\|U\|_{\rm HS}^2\to1$，不要求 $\alpha/\beta$ 有界。设
$$
   \operatorname{spec}|D|\subset [0,1-\rho_h]\cup[1-d_h,1],
         \qquad d_h=o(\alpha),\quad \alpha=o(\rho_h),
$$
且 $E$ 也有相应条件，换成 $k,\beta$。令 $P_h^\pm$ 是 $\pm D$ 在 $[1-d_h,1]$ 上的投影，$P_k^\pm$ 同理。按 01 [簇稿][cl]，$\pi_h$ 为 $J(t h)/t$ 在平方倒根上的正分式测度，质量 $a$。定义
$$
       u=\frac1a\pi_h([(1-d_h)^2,1]),\qquad
       v=\frac1b\pi_k([(1-d_k)^2,1]).
$$
可有任意多枚谱点同时靠近顶端。对每一对符号 $(\sigma,\sigma')$ 有
$$
  \boxed{\qquad
      \|P_h^\sigma U P_k^{\sigma'}\|_{\rm HS}^2
         = u v/4+o(1),\qquad
      \sum_{j\ge2}s_j(P_h^\sigma U P_k^{\sigma'})^2=o(1).
  \qquad}                                                           \tag{1}
$$
$s_j$ 是按降序排列的奇异值。$u v$ 可趋零，误差按 $\tau$ 而非 $\tau u v$ 正规化。下面只用两个近根实角，因而不要求谱隙大于 $(r/L)$ 的某个小幂。

## 带正负号的配分比

固定充分大的 $K$，令 $t=(1+K\alpha)^{-1},s=(1+K\beta)^{-1}$。按正分式，
$$
          g J(t h)=u/(2K)+o(1),\qquad
          g J(s k)=v/(2K)+o(1).
$$
这里及下文先固定 $K$ 再沿所取列传递。确实簇内 $t\alpha/(1-t^2 x)\to1/(2K)$ 一致，外部至多 $C\alpha/\rho_h$。令
$$
          A_{\sigma,\sigma'}=
              \frac{M(\sigma t h+\sigma' s k_L)}
                         {M(t h) M(s k_L)} .
$$
翻号对称使它只依赖两符号之积。从 01 [单盒 (1)][join] 的奇部近似和偶部额外幂，有
$$
  \begin{aligned}
     A_{\sigma,\sigma'}&=1-\sigma\sigma'\,u v/(4K^2)
                           +O(K^{-2-\gamma})+o(1),\\
     \tfrac12(A_{+,+}+A_{+,-})&=1+O(K^{-4-2\gamma})+o(1).
  \end{aligned}                                                       \tag{2}
$$
第一行可适当缩小 $\gamma>0$。第二行去掉两奇部，只配两枚中心化偶部，每份都是 $O(K^{-2-\gamma})+o(1)$。无需对异号方向使用首根前的正角导数。

另一方面设
$$
    X_\sigma=K\alpha(I+K\alpha-\sigma D)^{-1},\qquad
    Y_{\sigma'}=K\beta(I+K\beta-\sigma'E)^{-1}.
$$
由簇的条件，$X_\sigma-P_h^\sigma,Y_{\sigma'}-P_k^{\sigma'}$ 按算子范数趋于零，开平方后亦然。Schur 补给
$$
       A_{\sigma,\sigma'}
          =\det(I-\sigma\sigma' K^{-2} Z Z^*),\qquad
               Z=X_\sigma^{1/2} U Y_{\sigma'}^{1/2}.
$$
可直接用 01 [行列式 (5)][cross]，这一处的 $Z$ 是算子。$Z-P_h^\sigma U P_k^{\sigma'}$ 在 Hilbert–Schmidt 范数中趋零。因 $\|U\|_{\rm HS}\le C$，置 $B=P_h^\sigma U P_k^{\sigma'}$，有
$$
     A_{\sigma,\sigma'}
        =1-\sigma\sigma'\frac{\|B\|_{\rm HS}^2}{K^2}
           +\frac1{K^4}\sum_{j<l}s_j(B)^2s_l(B)^2
                  +O(K^{-6})+o(1).                                 \tag{3}
$$

先取子列，使 $u,v$ 和四个块的上述两个系数都有极限。极限不依赖 $K$。让 $K\to\infty$，由 (2) 第一行读得每份平方范数极限均为 $\lim u v/4$。这就能在 (3) 的两符号平均中**精确消掉**二次项。再用 (2) 第二行，四次项的两份非负子式和的极限各为零。另一对符号亦然。由
$$
    2\sum_{j<l}s_j^2s_l^2
               \ge (\textstyle\sum_j s_j^2)(\textstyle\sum_{j\ge2}s_j^2)
$$
给出 (1)。结论在任意子列上相同，故不必真取 $u,v$ 的极限。这里证明的是分符号的秩，不能合并四块后仍作同样断言。

[join]: ../../20261211-c4-01-dilation-order/rank/join.md
[block]: ../../20261211-c4-01-dilation-order/audit/block.md
[cl]: ../../20261211-c4-01-dilation-order/covariance/cluster.md
[cross]: ../../20261211-c4-01-dilation-order/covariance/cross.md
