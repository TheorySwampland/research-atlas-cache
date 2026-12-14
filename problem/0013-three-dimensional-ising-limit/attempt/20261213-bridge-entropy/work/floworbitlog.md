# 把角密度障碍的径向权降到对数

沿用[圆周转动稿](floworbit.md)的 (Z+) 和全部候选前提。本页只取不变概率平均或匹配周期的逐相位版本。仍有同稿 (3)–(4) 的两条发散，但现在用
$$
       d\mu=\int\mathbb E_{w_X}
                 [r^{-1}(1+|\log r|)^{3+\epsilon}d\widehat P]\,d\pi(X)
       \qquad(\epsilon>0)
$$
代替 $\overline\nu_X$。特别损失的径向幂可完全撤去。若网格底数匹配增广周期，在每个相位用该相位本身代替 $\pi$。以下用底数二写，匹配改底同前稿第 3 节。证明利用长长度一端已在前稿 (7) 之前截断。

记
$$
 a=1+\epsilon/3,\quad
 f_{i,h}(X)=2^i\mathbb E_{w_X}
       [\mathbf1_{I_h}r^{-1}\widehat P(A_i)],\quad
 \lambda_h=1+|h|.
$$
$F_i=2^i\mu(A_i)\asymp\sum_h\lambda_h^{3a}\int f_{i,h}\,d\pi$。因短端有严格余幂，$\mu$ 有限。前稿 (5) 的右侧可直接用 $C f_{i,i-k}(T^kX)$。故
$$
 e_{i,n}^2\le C\sum_{k\in D_{i,n}}\lambda_{k-n}^a f_{i,i-k}(T^kX),
 \quad
 D_{i,n}=
 \begin{cases}
   \{k\ge n\},&i<n,\\
   \{k<n\},&i\ge n .
 \end{cases}
$$
这是望远镜及 $\sum_h\lambda_h^{-a}<\infty$。令
$$
     L_n(X)=1+\sum_{0\le i<n+m_n}\lambda_{i-n}^a
                \sum_{k\in D_{i,n}}\lambda_{k-n}^a f_{i,i-k}(T^kX).
$$
在好指标，用前稿 (7) 之前的正交式得到
$$
 \frac1{L_n(X)}
       \le C\sum_{0\le i<n+m_n}\lambda_{i-n}^{-a}
                  \frac{d_i}{Z_{i+1}^{4/3}}
$$
对充分大 $n$ 成立。故按前稿 (8) 及坏指标估计，
$\sum_{n\ge2}1/(n+L_n(X))\le C$。取期望再用凸性，得
$$
                   \sum_{n\ge2}\frac1{n+\int L_n\,d\pi}<\infty .  \tag{1}
$$

令 $b_n=1/[n^2(\log n)^2]$ 于 $n\ge2$，$b_0=b_1=1$。关键是和式中 $i<n+m_n$ 使 $b_n\le C b_i$，同时
$|i-k|=|i-n|+|k-n|$。对固定 $i,h=i-k$，出现至多 $\lambda_h$ 个 $n$，每次有 $\lambda_{i-n}^a\lambda_{k-n}^a\le\lambda_h^{2a}$。故由不变性，
$$
    \sum_{n\ge2} b_n\int L_n\,d\pi
       \le C+C\sum_{i\ge0} b_i
                 \sum_h\lambda_h^{2a+1}\int f_{i,h}\,d\pi
       \le C+C\sum_{i\ge0} b_i F_i .
$$
由 (1) 和 $\sum\sqrt{b_n}=\infty$，左边必为无穷。得到前稿 (3) 第一式与 (4)。

为取得同稿 (3) 第二式，再对 $N\le n<2N$ 求和。此时 $i\le3N$，同样的计数给
$$
       \sum_{N\le n<2N}\int L_n\,d\pi\le C N+C\sum_{i\le3N}F_i .
$$
若 $F_i=O(i\log i)$，由 Cauchy，该段对 (1) 的贡献至少 $c/\log N$，取二幂段即矛盾。匹配周期时 $T^kX=X$，所有平均步骤均逐相位成立。

因此[圆周转动稿 (10)](floworbit.md)中也可取
$W_\chi(q)=\chi(q) q^{-1}(1+(\log q)^2)^{(3+\epsilon)/2}$。
在正紧带光滑，所定义测度同本页测度双向可比。仍无法控制该权在撤截断时的混合交换子。
