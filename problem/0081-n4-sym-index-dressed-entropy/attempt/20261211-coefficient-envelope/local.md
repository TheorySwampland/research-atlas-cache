# 双标量参考泛函的局部估计

2026-12-12 UTC，端 `atlas-81`。以下是对 [轨道分布](orbit.md) (1) 在**增长秩**下的估计。只用有限阶光滑性，允许有紧支撑。核心是按每个坐标分别控制 Fourier 次数。若只按总次数估计，集中在一个坐标上的大频率会把所需单变量导数阶数推到秩平方。

## 定理

设 $n\ge1,\ |t|,|u|<1$，以圈数 $y_i$ 参数化 $Z_i=e^{2\pi i y_i}$。无需 $F$ 对称。对 $\ell\in\mathbb Z^n$ 有
\[
 |J_n(t,u)[Z^\ell]|
 \le \mathcal Z_n(|t|,|u|)\,e^{C n^2}
             \prod_{i=1}^n(1+|\ell_i|/n)^n,                      \tag{1}
\]
其中
\[
 \mathcal Z_n(r,s)=\sum_{k=0}^n\frac{s^k}{(s;s)_k(r;r)_{n-k}}
     \le \left(\frac{1-rs}{(1-r)(1-s)}\right)^n .
\]
设 $B\ge n$。若在全环上
\[
 |\partial^\nu F(y)|\le M B^{|\nu|}\qquad(0\le\nu_i\le 4n),       \tag{2}
\]
则
\[
 \boxed{\displaystyle
 |J_n(t,u)[F]|\le M\,\mathcal Z_n(|t|,|u|)
             \exp\{C n^2(1+\log(B/n))\}.}                       \tag{3}
\]
所有 $C$ 均为绝对常数。导数为普通混合角导数。尤其当 $n\le N,\ B=C_0 N/\beta$，$0<\beta<1$，两标量衰减均至少 $N^{-2}$ 时，相对 $M$ 的对数成本为
\[
 O_{C_0}\bigl(n\log(2N)+n^2(1+\log(1/\beta)+\log(N/n))\bigr).
                                                                    \tag{4}
\]
这里 $M$ 可以直接使用在支撑及其复小邻域上的作用界，无须全环取作用极大值。

## Hall–Littlewood 乘法

在 $n$ 个变量中令 $\lambda$ 遍历弱降整数列，$P_\lambda(Z;t)$ 是首单项对称函数系数为一的 Hall–Littlewood 基。用行列式的整数幂平移扩展到 Laurent 多项式。Weyl 求和式立即给
\[
 P_{\lambda+(a^n)}(Z;t)=(Z_1\cdots Z_n)^aP_\lambda(Z;t),\quad
 P_\lambda(Z^{-1};t)=P_{(-\lambda_n,\ldots,-\lambda_1)}(Z;t).
\]
给有限和 $\sum_\lambda c_\lambda P_\lambda$ 赋范数
\[
 \sum_\lambda |c_\lambda|d_\lambda,\qquad
 d_\lambda=\frac{n!}{\prod_{j\in\mathbb Z}m_j(\lambda)!}
           =P_\lambda(1^n;1).
\]
后一等式可先在一般位置把参数取一，此时 $P_\lambda$ 是不同置换单项式之和。两种平移及反演都是等距算子。

记 $h_r,e_r$ 为完全和初等对称函数。乘法 $M_{h_r},M_{e_r}$ 在此范数下满足
\[
    \|M_{h_r}\|\le {n+r-1\choose r},\qquad
    \|M_{e_r}\|\le {n\choose r}.                                \tag{5}
\]
所用外部结果为 [Konvalinka–Lauve, Theorem 1 及 (3)，系数定义在 §1.1](https://webpages.math.luc.edu/~lauve/papers/SkewRules.pdf#page=2)。对分拆 $\lambda\subseteq\mu$，格数差为 $r$，令 $a_j=\mu'_j-\lambda'_j$。$P_\lambda h_r$ 在 $P_\mu$ 上的系数为
\[
 t^{\sum_j\binom{a_j}2}
          \prod_{j\ge1}{a_j+m_j(\lambda)\brack m_j(\lambda)}_t .
\]
$P_\lambda e_r$ 的系数在竖条时为 $\prod_{j\ge1}{m_j(\mu)\brack a_j}_t$，其余为零。两项均为系数非负的 $t$ 多项式，因 Gaussian 二项式满足非负递推。在有限变量中只保留至多 $n$ 行的项。任意整数列先平移成分拆即可。因此任一列模长均被取 $t=1$ 的对应列逐项支配。在 $t=1$ 对该列乘积恒等式再置 $Z=1^n$，按 $d_\mu$ 加权的和恰为 $d_\lambda$ 乘相应的 $h_r(1^n)$ 或 $e_r(1^n)$。这就证明 (5)。没有使用复参数下配对的正定性。

对 $k>0$，由对数导数 $-z(\sum (-z)^j e_j)'/(\sum(-z)^j e_j)$ 得
\[
 p_k=\sum_{j=1}^{\min(k,n)}(-1)^{j-1} j e_j h_{k-j}.
\]
对 $k<0$ 用反演，对 $k=0$ 取 $p_0=n$。由 (5) 及二项式估计，
\[
 \|M_{p_k}\|\le n2^n{n+|k|\choose n}
       \le e^{C n}(1+|k|/n)^n .                                \tag{6}
\]
对 $F=Z^\ell$ 取置换平均。对标签相等关系作 Möbius 反演得到
\[
 F_{\rm sym}=\frac1{n!}\sum_{\pi}
    \prod_{A\in\pi}(-1)^{|A|-1}(|A|-1)!\ p_{\sum_{i\in A}\ell_i},
\]
求和遍历集合分拆。该式也可由对所有置换按环展开带符号和得到，非单射赋值的系数因有两个相等的标签而消失。数值权绝对值和为一，因每个块上的环有 $(|A|-1)!$ 种。用
$1+|\sum_{i\in A}\ell_i|/n\le\prod_{i\in A}(1+|\ell_i|/n)$，(6) 给出
\[
 \|M_{F_{\rm sym}}\|\le e^{C n^2}\prod_i(1+|\ell_i|/n)^n .     \tag{7}
\]

## 热迹及局部化

同 [第一单元的 (7)–(12)](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/33376a4b3bda68de4b436852ad561b9177514cca/research/n4-sym-index-dressed-entropy/work/double-scalar-functional.md)，对称 Laurent 多项式满足
\[
 J_n(t,u)[F]=\sum_{\lambda_n\ge0}
     \frac{u^{|\lambda|}}{(t;t)_{n-\ell(\lambda)}}
                 [P_\lambda](F P_\lambda).                      \tag{8}
\]
这里 $\ell(\lambda)$ 为正行数。为核对归一化，把 $(1-tu z)/(1-u z)$ 的全乘积作 Hall–Littlewood Cauchy 展开，得到 $u^{|\lambda|}\prod_{j\ge1}(t;t)_{m_j}P_\lambda(Z)P_\lambda(Z^{-1})$。其余标量的对角给 $(1-t)^{-n}$。非对角及 Haar 给有限正交配对，其 $P_\lambda$ 的自配对为 $(1-t)^n/\prod_{j\ge0}(t;t)_{m_j}$。对 Laurent 指标可将两边同时平移成分拆，故正交性仍然成立。相乘即为 (8)。可先逐 $u$ 次数比较，(7) 给绝对收敛。任一对角系数模长至多等于加权算子范数。对 $\ell(\lambda)=k$ 求和，绝对权至多 $s^k/((s;s)_k(r;r)_{n-k})$。所以 (7) 给出 (1)。$\mathcal Z_n$ 是字母表 $(1,r,r^2,\ldots,s,s^2,\ldots)$ 的 $h_n$，不超过这些字母的和的 $n$ 次方。

由 (2)，在每个 $|\ell_i|>B$ 的坐标独立分部积分 $4n$ 次，得
\[
 |\widehat F(\ell)|\le M\prod_i\min(1,(B/|\ell_i|)^{4n}).
\]
在零频取一。单个坐标的加权和满足
\[
 \sum_{k\in\mathbb Z}(1+|k|/n)^n \min(1,(B/|k|)^{4n})
 \le C B (2B/n)^n .
\]
这是在 $|k|\le B$ 直接估计，其余按 $(B/|k|)^{3n}$ 求和。取 $n$ 次幂乘 (1)，吸收 $n\log n$ 即得 (3)。$\mathcal Z_n\le (C N^2)^n$ 给 (4)。推论仍保留完整的带符号标量核，逐个未积分配置取模一般不具有 (4) 的性质。
