# 配平时钟在固定物理时间内的空间正则性

采用[下尾稿](../clock/tail.md)的三维输入。另用[有号图样投影](../../20261211-tangent-uniqueness/higher/signed.md)，具体用法见[两站移动](../../20261211-ising-kac-fold/transport/torus.md)最后一段。下列界均为真实报告律下的界。$0<T<\infty$ 固定，常数允许依赖 $T$。若只求上界的矩，时间依赖可取多项式。

## 单层后验

用 $N,D,X(i),M_N$ 及报告 $R$ 如[下尾稿](../clock/tail.md)。写
$$
 m_i(t)=E[X(i)\mid R_{[0,t]}],\qquad
 A_i(t)=\operatorname{Cov}(X(i),M_N\mid R_{[0,t]}).
$$
设 $d=|i-j|_\infty/N>0$。有与 $T,p$ 无关的 $\eta>0$，使一切 $p\ge2$ 满足
$$
 \|m_i(T)-m_j(T)\|_p+\|A_i(T)-A_j(T)\|_p
               \le C_p(1+T)d^\eta .                              \tag{1}
$$
并且 $0\le A_i(T)\le C$，$\|m_i(T)\|_p\le C_p\sqrt T$。后两个界来自任意实场协方差逐项上盖与布朗创新公式。具体地，$K_N(i,j)=u_N^2 G(i-j)$ 满足
$$
 K_N(i,j)\le C((1+|i-j|_\infty)/N)^{-2b},\qquad
  \sup_i N^{-3}\sum_j K_N(i,j)^2\le C                            \tag{2}
$$
因为 $4b<3$。$m_i$ 的括号速率由后一个行和上盖。

### 撤去近端观测

取 $8d\le r\le 1$。先只给 $|l-i|_\infty>rN$ 的完整报告，再逐步给其余报告到时间 $T$。记仅给前者的量为上标 $o$。在小盒中观测 $X(i)$ 的条件均值时，其鞅括号至多 $CT r^{3-4b}$，同样适用于 $X(j)$。故
$$
      \|m_i-m_i^o\|_p+\|m_j-m_j^o\|_p
                        \le C_p\sqrt T r^{(3-4b)/2} .
$$
对 $A_i$，使用[下尾稿 (1) 的微分证明](../clock/tail.md)。$\operatorname{Cov}_0(X(i),M_N)\le C$，近端报告坐标的零场协方差算子范数至多 $Cr^{3-2b}$。故协方差鞅部分的括号至多 $CT r^{3-2b}$。漂移绝对值至多
$$
     N^{-3}\sum_{|l-i|_\infty\le rN}
                    K_N(i,l)\operatorname{Cov}_0(M_N,X(l))
                                \le C r^{3-2b}.
$$
即 $\|A_i-A_i^o\|_p\le C_p(\sqrt T r^{(3-2b)/2}+T r^{3-2b})$，另一站同样。外部报告先给出，内部原自旋仍按铁磁 Ising 加实场取样，故这些确定性界适用。对无限格可直接用有限边际自由耗尽，或先在任意包含所有报告站的自由宿主上作这些上盖。

### 两枚内点的比较

给定 $Q_{rN}(i)$ 外原自旋，内区无外场。对任意这样的边界，有
$$
 \big|E[X(i)-X(j)\mid\sigma_{Q_{rN}(i)^c}]\big|
                  \le C r^{-b}(d/r)^\gamma                         \tag{3}
$$
某个 $\gamma>0$。先把两枚单站各自投到半径 $2dN$ 的外面，读数的二范数至多 $C g_{dN}$，两者的远端磁荷都为一。差的磁荷为零，放在以 $i$ 为心的半径 $3dN$ 盒，作[有号投影](../../20261211-tangent-uniqueness/higher/signed.md)即得 $C g_{rN}(d/r)^\gamma$ 的原单位界。投到格边界时若有一层取整可稍增小盒常数。倍率在固定紧区间时直接用正边界臂。乘 $u_N$ 得 (3)。这里用的是全格的条件核，不需要在物理盒 $D$ 的面上作反射。

于是 $|m_i^o-m_j^o|$ 同样被 (3) 上盖。$A_i^o-A_j^o$ 中，$M_N$ 在 $Q_{rN}(i)$ 内的部分用 (2) 给 $C r^{3-2b}$。外部部分先条件到原自旋外部，由 (3) 和外部部分在给定报告后的方差上盖 $C$ 得 $C r^{-b}(d/r)^\gamma$。令 $r=d^\theta$，$0<\theta<\gamma/(b+\gamma)$，小 $d$ 时满足所需几何条件，得 (1)。其余 $d$ 调整常数。

## 两层与适应性记录

沿用[任意倍率高斯表](../clock/window.md)，令
$$
  a^X_t(i)=E[F X(i)\mid\mathcal Z_t],\qquad
  a^Y_t(j)=E[F Y(j)\mid\mathcal Z_t] .
$$
这里 $X(i),Y(j)$ 使用各自**物理密度**单位，$a^X_t$ 等于该层相应的 $a_l(t)/\sqrt v$，$v=S^{-3}$。每层以自己的物理坐标比较。对任一固定 $T$，由[正交补全 (7)](../clock/completion.md)，
$$
             a^X_t(i)=E[A_i(T)+m_i(T)\widehat F(T)\mid\mathcal Z_t],
                      \quad 0\le t\le T ,                           \tag{4}
$$
$\widehat F(T)$ 是两份独立完整报告下对 $F$ 的估计。确实，先在时刻 $T$ 的完整报告和配平记录下作条件化，再投至 $\mathcal Z_t$。注意并未要求配平记录是完整报告**末值**的函数。

由 $\|\widehat F(T)\|_{2p}\le C_p$、(1) 及鞅最大值不等式，
$$
 \left\|\sup_{0\le t\le T}|a^X_t(i)-a^X_t(j)|\right\|_p
                    \le C_p(1+T)d^\eta .                            \tag{5}
$$
另一层一样。$(a^X_t(i))^{-1}$ 在全时段的每个固定阶矩一致有界，由[下尾 (6)](../clock/tail.md)，格距充分小时成立。也可把时段延至 $\max(1,T)$。由倒数差公式和 Hölder，(5) 对倒数也成立，此时常数改为 $C_{p,T}$。

取 $0<\eta'<\eta$，在所在格点上记 $[\cdot]_{\eta'}$ 为物理距离的 Hölder 半范数。则
$$
 \sup_{R,S}\left\|\sup_{t\le T}\left(
  \|a^X_t\|_\infty+\|(a^X_t)^{-1}\|_\infty+
  [a^X_t]_{\eta'}+[(a^X_t)^{-1}]_{\eta'}\right)\right\|_p<\infty . \tag{6}
$$
这是格点的离散连续模估计。可在每个二进尺度取物理格的极大分离网，连每个点到上一层最近点，也连同层距离不超过该层宽度六倍的点。第 $j$ 层至多 $C2^{3j}$ 条边，最大边增量的 $L^q$ 范数至多 $C_q 2^{-j(\eta-3/q)}$。取 $q\ge p$ 且 $3/q<\eta-\eta'$，乘 $2^{j\eta'}$ 求和。网在分辨全部格点后停止，任一对格点可沿上行再下降的路径比较。增大一固定倍数的邻边阈值不影响计数。这也给出了 (6) 的上确界项。该式对两层分别成立，无需估计两格站数的比。

这里的连续模只在有限物理时间上使用。随精度增长，(6) 的逆响应常数仍允许增长。
