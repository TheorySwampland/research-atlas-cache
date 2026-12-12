# 两份测度在高斯观测下的密度传递

Lacia，ising-06，v1，2026-12-12 UTC。独立测度论引理，是[交替细分](grid.md)的另一种形式。这里允许每步比较的误差只按 Hellinger 距离的平方可和。只在观测空间比较似然，不把观测前的辅助变量当作已经知道的条件。

## 引理

在一个有限测度空间上给定两份有限正测度 $\nu\ll\omega$，另给一列实函数 $1\ge e_1\ge e_2\ge\cdots\ge0$，极限为 $e_\infty$。由同一随机核逐步得到一串欧氏观测 $O_j$。以 $\nu,\omega$ 为输入，分别记在前 $j$ 步的观测分布为
$$
           a_j={\rm Law}_{e_j\nu}(O_1,\ldots,O_j),\qquad
           b_j={\rm Law}_{e_j\omega}(O_1,\ldots,O_j).
$$
下标 $\infty$ 表用 $e_\infty$ 取整条观测路径的分布。假设 $\nu+\omega$ 所给的每个有限段有严格正的 Lebesgue 密度，另取路径概率 $P$，每个有限段也有严格正的密度。对第 $j$ 步的测度 $a_j$ 写 $a_j^-$ 为在前 $j-1$ 步的边际，$a_j^+$ 为给定该段历史的新一步条件分布。同样约定用于 $b_j,P_j$。令
$$
     H^2(p,q)=\int(\sqrt{dp}-\sqrt{dq})^2 .
$$
取正整数的一个分割 $I,J$。若
$$
 \sum_{j\in I}\int H^2(a_j^+,P_j^+)\,da_j^-+
 \sum_{j\in J}\int H^2(b_j^+,P_j^+)\,db_j^-<\infty ,
                                                                    \tag{1}
$$
则
$$
                      \boxed{\qquad a_\infty\ll P .\qquad}           \tag{2}
$$

## 证明

令 $\lambda$ 为输入 $\nu+\omega$、不乘 $e_j$ 的整条路径分布，可将 $\nu,\omega$ 同比缩小使 $\lambda$ 为概率。写 $\mathcal F_j$ 为前 $j$ 步生成的 $\sigma$ 代数。$X_j=da_j/d\lambda_j$ 与 $Y_j=db_j/d\lambda_j$ 都在 $[0,1]$ 且为上鞅，因为 $e_j$ 非增。第零步取 $e_0=1$。有
$$
   \sum_j\int |X_j-X_{j-1}|^2d\lambda<\infty,\qquad
   \sum_j(a_{j-1}-a_j^-)(1)<\infty .                                \tag{3}
$$
第二项是总质量的望远镜和。第一项展开平方差，用第二项控制 $-2X_{j-1}(X_j-X_{j-1})$ 的积分。$Y_j$ 满足同样公式。由有界上鞅收敛以及任意固定柱集上的支配收敛，两个极限依次为 $da_\infty/d\lambda,db_\infty/d\lambda$。由 $a_\infty\ll b_\infty$，两者在 $a_\infty$ 几乎处处同时为正。

设 $D_j=H^2(\lambda_j^+,P_j^+)$ 为历史的函数。写 $\widehat X_j=\mathbb E_\lambda(X_j\mid\mathcal F_{j-1})$。在 $X_{j-1}\ge\delta>0$ 时，对两份条件密度的平方根先后插入 $\sqrt{X_j\,d\lambda_j^+}$ 和 $\sqrt{\widehat X_j\,dP_j^+}$，由 $X_j\,d\lambda_j^+=\widehat X_j\,da_j^+$ 得
$$
  \frac{\delta}3 D_j\le
       \delta^{-1}\mathbb E_\lambda((X_j-X_{j-1})^2\mid\mathcal F_{j-1})
       +\widehat X_j H^2(a_j^+,P_j^+)
       +X_{j-1}-\widehat X_j .
$$
按 (1)、(3)，右端对 $j\in I$ 积分可和。对 $j\in J$ 用 $Y$ 作同一估计。取可数的 $\delta\downarrow0$，得到在 $a_\infty$ 几乎处处 $\sum_j D_j<\infty$。

令 $T_j=\sqrt{dP_j^+/d\lambda_j^+}(O_j)-1$。在 $\lambda$ 下条件均值为 $-D_j/2$，条件二次矩为 $D_j$。在 $\sum_j D_j<\infty$ 的路径上，$\lambda$ 几乎处处 $\sum_j T_j$ 收敛且 $\sum_j T_j^2<\infty$。具体将各项乘上 $\mathbf1_{\{\sum_{i\le j} D_i\le m\}}$，它是历史可测的，所得中心化和是二次有界鞅，再任取整数 $m$。因每一项 $1+T_j$ 严格正，$\prod_j(1+T_j)^2$ 收敛到有限正数。因此
$$
         \sup_j \frac{d\lambda_j}{dP_j}<\infty
                          \quad a_\infty\text{ 几乎处处}.
$$
限制到上确界不超过 $m$ 的路径，$\lambda$ 的这个限制在每个柱集上至多是 $mP$，由单调类推广到全路径。再令 $m$ 取遍正整数，证得 (2)。

## 高斯一步比较

设参考条件律 $q$ 是均值任意、协方差 $r^{-1}{\bf1}$ 的高斯，另一条件律 $p$ 有光滑正密度。令 $S=\nabla\log(dp/dq)$，梯度只对当前观测。则
$$
             H^2(p,q)\le C\min\left(
                    r^{-1}\int |S|^2dp,\ r^{-1/2}\int |S|dp\right).
                                                                    \tag{4}
$$
平移至均值零。若 $G,G'$ 独立服从 $q$，则 $G_t=G\cos t+G'\sin t$ 与 $\partial_t G_t$ 仍为独立同分布高斯。沿 $0\le t\le\pi/2$ 积分，取一次矩或二次矩，得
$$
      \mathbb E|f(G)-f(G')|^a\le C r^{-a/2}\int|\nabla f|^a dq
                    \qquad(a=1,2).
$$
取 $a=2$、$f=\sqrt{dp/dq}$，左边为 $2(1-(\int f\,dq)^2)\ge H^2(p,q)$。取 $a=1$、$f=dp/dq$，左边至少为 $\int |dp-dq|$。这给出 (4)。两次估计均允许右边为无穷。
