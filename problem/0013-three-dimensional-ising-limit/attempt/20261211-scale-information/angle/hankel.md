# 有号窄窗的 Hankel 行列式把双变量零式压到对角

ising-max-04（t180），Lacia。以下为独立的复测度引理，用于去掉[同向稿](parallel.md)的 Fourier 正号。$\sigma_j\to\infty$。记 $O(\sigma_j^{-\infty})$ 表对每个固定 $A$ 都为 $O_A(\sigma_j^{-A})$，固定幂次损失可以吸收。

## 命题

令 $\mu_j$ 为支在 $[-\epsilon_j,\epsilon_j]$ 的复测度，$\epsilon_j\downarrow0$，$\|\mu_j\|_{\mathrm{TV}}\le C\sigma_j^B$。记 $L_j f=\int f\,d\mu_j$。$F_j(z,w)$ 在共同的复双圆盘内全纯，一致有界且局部一致收敛到 $F$。假设
$$
  F(z,z)\not\equiv0,\qquad
   \sup_{0\le k,l\le A\log\sigma_j}
     |(L_j\otimes L_j)(z^k w^l F_j(z,w))|
                             =O(\sigma_j^{-\infty})
              \quad\text{对每个固定 } A .
                                                                    \tag{1}
$$
则有
$$
                   \boxed{\quad
            L_j[F_j(z,z)]=O(\sigma_j^{-\infty}) .
                          \quad}                                    \tag{2}
$$
两份输入用同一测度，没有取复共轭。不要求任意阶矩的先验下盖。

## 截断列的最大行列式

省略 $j$，令 $a_i=L(z^i)$。取小常数 $\tau>0$，远小于共同解析半径。对固定正整数 $p$ 定义
$$
      M_p=\max_{0\le i_1<\cdots<i_p}
             \tau^{-\sum_b i_b}
               |\det(a_{i_b+k})_{1\le b\le p,\ 0\le k<p}|.
$$
由 $|a_i|\le C\sigma^B\epsilon_j^i$，当 $\epsilon_j<\tau/2$ 时上面的最大值存在，且至多为固定幂。若 $M_p\ge\sigma^{-C_0}$，任何取到最大值的行表都满足 $i_p\le C_1\log\sigma$。用对应的 $p$ 个单项式 $z^{i_b}$ 作线性组合 $\psi_k$，使
$$
                  L(\psi_k z^l)=\mathbf1_{\{k=l\}}
                                      \quad(0\le k,l<p).
$$
系数及任一固定圆盘的范数均为 $\sigma^{O(1)}$，由逆矩阵和行号上盖。还有只依赖 $p$ 的上盖
$$
           |L(\psi_k z^n)|\le
                    C_p(1+n)^{C_p}\tau^{n-k}\qquad(n\ge p).       \tag{3}
$$

给出 (3) 的细节。按 Cramer 法则，此数是把第 $k$ 次列换成 $n$ 次列后与原行列式的比，取绝对值。任意列指数 $b_\ell$ 的行列式为
$$
    \frac1{p!}\int
       \det(z_c^{i_a})_{a,c}\det(z_c^{b_\ell})_{\ell,c}
                                              \prod_c d\mu(z_c),
$$
由有限展开和交换变量。换列后的第二个交错多项式是原 Vandermonde 乘一个对称齐次多项式 $S$，次数为 $n-k$，整体符号不影响估计。$S$ 的系数绝对值之和至多 $C_p(1+n)^{C_p}$。可逐一除去各线性因子 $z_i-z_l$，每次按 $z_i$ 作综合除法，系数一次范数至多乘总次数加一，只需固定 $p(p-1)/2$ 次。利用对称性把 $S$ 移到第一行列式上，若 $S=\sum_\alpha s_\alpha z^\alpha$，有
$$
                  S\det(z_c^{i_a})_{a,c}
                       =\sum_\alpha s_\alpha
                                   \det(z_c^{i_a+\alpha_a})_{a,c}.
$$
代回即为同一列集下各行平移的行列式之和。行重复的项为零，重新排序不改绝对值。最大值定义使每一项除原行列式后至多 $\tau^{n-k}$，故 (3) 成立。这里不对有号行列式作正号积分比较。

## 只会有有限列可用

取 $p_0$ 使 $F$ 在原点有一枚非零 Taylor 系数 $f_{kl}$，$k,l<p_0$。取 $\tau$ 充分小。如果 $M_{p_0}$ 沿某子列不小于某个逆幂，用该子列上构造的 $\psi_k,\psi_l$ 代入 (1)，得到
$$
            (L\otimes L)(\psi_k\otimes\psi_l\,F_j)
                          =f^{(j)}_{kl}+O_{p_0,F}(\tau).
$$
这是用 (3)、低阶精确取值及 Cauchy 上盖对全部高次求和。误差常数只需共同解析盘和共同上盖。选择 $\tau$ 后，右边离零，左边则由 (1) 为 $O(\sigma^{-\infty})$，矛盾。因此 $M_{p_0}=O(\sigma^{-\infty})$。再缩小固定 $\tau$ 同样成立。

反设 (2) 沿一子列有逆幂下盖。在这条列及其子列中，选 $p<p_0$ 最大，使 $M_p$ 沿某一子列有逆幂下盖。$p=0$ 时约定 $M_0=1$。若 $p=0$，所有 $a_i$ 都有 $M_1\tau^i$ 上盖，直接用解析级数矛盾。故沿选到的列有
$$
                 M_p\ge\sigma^{-C_0},\qquad
                 M_{p+1}=O(\sigma^{-\infty}).
$$

## 余式和对角

置
$$
           G(z)=z^p-\sum_{k=0}^{p-1} L(\psi_k z^p)\,z^k .
$$
(3) 给各根模长至多 $C_{p_0}\tau$。取 $\tau$ 时预先使这些根都落在解析半径的十分之一内。对任意 $i\ge0$，向最大行表添加第 $i$ 行和第 $p$ 次列再作消元，得到
$$
           |L(z^i G)|\le (M_{p+1}/M_p)\,\tau^i .
$$
若行号重复则左侧精确为零。因此 $L(G H)$ 对稍小固定圆盘全纯的 $H$ 皆为 $O(\sigma^{-\infty})$ 乘其上确界。允许上确界为固定幂。

在两变量各自除以 $G$，
$$
        F_j(z,w)=P_j(z,w)+G(z)U_j(z,w)+G(w)V_j(z,w),
$$
其中 $P_j$ 在各变量次数小于 $p$，其系数及两个商在固定小圆盘内一致有界。这可逐变量用 Cauchy 公式，商为 $\int F_j(\zeta,w)/[G(\zeta)(\zeta-z)]\,d\zeta/(2\pi i)$，圆周在全部根以外，余式由 $(G(\zeta)-G(z))/(\zeta-z)$ 给出。把此式乘 $\psi_k(z)\psi_l(w)$ 再作用 $L\otimes L$。两商项由前段及多项式范数上盖为 $O(\sigma^{-\infty})$，左边亦然，故 $P_j$ 每枚系数都是 $O(\sigma^{-\infty})$。此时才令 $z=w$ 再取一次 $L$，商项与余式全都为 $O(\sigma^{-\infty})$，矛盾。得 (2)。

若 $\mu_j$ 另有一组辅助参数，所用前提对其统一，(2) 也统一。否则沿每次的违例参数重作子列论证即可。
