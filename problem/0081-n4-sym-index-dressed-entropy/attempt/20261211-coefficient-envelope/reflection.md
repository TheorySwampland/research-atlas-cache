# 固定两电荷后的混合极点与倒易关系

2026-12-12 UTC，端 `atlas-81`。本稿给出原系数的一种双变量整理方法。固定两个电荷后，先除去 [角势多项式](polynomial.md) 的标量级数，再取出剩下的半 BPS 轴。所得有理函数的分母只需使用 $1-p^j t^d$，其中 $d,j$ 都严格为正，而且 $(N-d)j$ 不超过所固定两电荷之和。这与未清除因子的原指标在纯角势和纯电势两轴上的极点不同。随后给出无穷远的反向展开及按 $a_1+a_4$ 方向的有限留数公式。

## 定义和结论

记 $(x_1,x_2,x_3)=(t,u,w)$，$l=t/p$，$q=luw$。置
\[
 g=\frac{u+w-(1+l)uw}{1-luw},\qquad
 g_n=g(t^n,u^n,w^n,p^n),\qquad h_n=t^n+(1-t^n)g_n .
\]
设 $\mathbb M_{p,t}$ 是质量一的有限 Macdonald 配对，以常数项方式作用于对称 Laurent 函数，两参数依次为 $p,t$。写
\[
 \begin{split}
 R_N&=\mathbb M_{p,t}
    \left(\exp\sum_{m\ge1}
       \frac{(1-t^m)g_m}{m(1-p^m)}\mathfrak p_m\mathfrak p_{-m}\right),\\
 Q_N&=(t;t)_{N-1}\mathcal P_N
      =R_N\operatorname{PE}\left[-\frac{(1-t^N)g_N}{1-p}\right].
 \end{split}                                                       \tag{1}
\]
后一等式由 [两半径 (3)](pieri.md) 的配对质量和 [角势多项式 (1)](polynomial.md) 得到，和 [反向展开 (7)](degree.md) 在 $w=0$ 时一致。令 $B,C\ge0$ 为整数，$K=B+C$，$m_0=\min(B,C)$，
\[
        D_K(t,p)=\prod_{i=1}^{N-1}
                \prod_{j=1}^{\lfloor K/i\rfloor}(1-t^{N-i}p^j).
\]
则
\[
 \boxed{\quad
       F_{B,C}(t,p):=D_K(t,p)[u^B w^C]Q_N
                                  \in p^{-m_0}\mathbb Z[t,p].
       \quad}                                                       \tag{2}
\]
特别地，$1-t^d p^j$ 只用 $j/d\le K/(N-1)$ 的因子。若 $N\ge2$，
\[
 \deg_t F_{B,C}\le\deg_t D_K+K,\qquad
 \deg_p F_{B,C}\le\deg_p D_K-\lceil K/(2N)\rceil.                   \tag{3}
\]
这里 (3) 中的 $p$ 次数按实际 Laurent 次数计算。还有逐 $u,w$ 次数的有理函数恒等式
\[
 \begin{split}
 \iota(t,u,w,p)&=(t^{-1},lu,lw,p^{-1}),\\
 R_N\circ\iota&=R_N,\\
 Q_N&=(Q_N\circ\iota)\operatorname{PE}\left[
                 (1-t^N)g_N\sum_{j=1}^{N-1}p^{-j}\right].
 \end{split}                                                       \tag{4}
\]
倒易关系中的 $u,w$ 是形式变量。它没有声称相反两室内的展开系数相等。

## 有限插入的分母

这里使用 [Stembridge, Graded multiplicities in the Macdonald kernel, Part I](https://public.websites.umich.edu/jrs/papers/gradmult.pdf) 的 Theorem 3.3 及 Theorem 6.1。前者的本机约定见 [有限递推 (4)–(6)](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/71848fd86fbdabea753d3a999af50b2054a24ccf/research/n4-sym-index-dressed-entropy/work/macdonald-analytic-insertion-continuation-34.md)，后者见 [有限插入分母 (2)–(6)](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/71848fd86fbdabea753d3a999af50b2054a24ccf/research/n4-sym-index-dressed-entropy/work/macdonald-universal-insertion-denominator-34.md)。这里补上与插入总次数对应的简单公共截断。

对占优整数权 $\lambda_1\ge\cdots\ge\lambda_N$，$\sum\lambda_i=0$，记 $L(\lambda)=\sum(\lambda_i)_+$。考察 $\mathbb M_{p,t}(\chi_\lambda)$，用逆字符也一样。若 $L(\lambda)\le K$，则 $D_K$ 清除其全部分母。事实上用第一基本余权的三角递推，非零 $\lambda$ 的对角项为
\[
 (1-p^a t^{N-i})[i]_t,\qquad
          a=\lambda_1,\quad i=\#\{k:\lambda_k=a\}.
\]
任何非对角项的占优权 $\mu$ 满足 $L(\mu)\le L(\lambda)$，因为 $L$ 是所有前缀和的最大值。进一步，在非对角项上有
\[
              (\mu_1,\#\{k:\mu_k=\mu_1\})<(a,i)                 \tag{5}
\]
按字典序。为看出严格性，对 $\lambda+\rho$ 的第一坐标减去 $r=|\Theta|$，并给 $\Theta\subset\{2,\ldots,N\}$ 中的坐标各加一，其中 $\rho=(N-1,\ldots,0)$。相等坐标消失，否则重排递降再减 $\rho$。这正是递推中各选项的交错化，两个参数方向只改变标量系数。若新权的前 $i$ 项仍全为 $a$，必须保留原先最大的 $i$ 个互异数。原第 $i+1$ 项至多为第 $i$ 项减二，故只可能用原前 $i$ 项。保持和要求 $\Theta$ 不碰其它项。此时得到相同的 $\lambda$，证明 (5)。

沿任何递推链同一 $(a,i)$ 至多用一次，且 $ia\le K$。因此 $D_K$ 乘一个只含 $t$ 的多项式即是全部递推项的公分母。由 Theorem 6.1，约分后不会有只含 $t$ 的分母，故只需 $D_K$。这个论证允许不同二项式有共同的不可约因子。

在 (1) 取 $u^B w^C$ 时，每个 $\mathfrak p_j\mathfrak p_{-j}$ 至少消耗 $j$ 次，因此得到的插入仅涉及 $L(\lambda)\le K$ 的字符。可先取规范 Laurent 单项式，每个指数向量的正部和至多 $K$，再用占优序三角变换。显式标量只带 $p$ 的分母和非负 $t$ 幂。于是 $F_{B,C}$ 除 $p=0$ 外最多在 $p$ 的单位根处有极点。它的每个 $t$ 系数则由 [角势多项式 (2)](polynomial.md) 属于 $p^{-m_0}\mathbb Z[p]$。因它已经是有限 $t$ 多项式，这证明 (2)。

## 倒易与反向次数

标准首项 Macdonald 多项式在 $(p,t)\mapsto(1/p,1/t)$ 下不变。可由稳定内积在齐次度 $k$ 上只整体乘 $(t/p)^k$ 及三角正交性证明，再特化到有限变量。有限质量一配对中的范数 $D_{N,\lambda}/b_\lambda$ 也不变，因分子分母各乘 $(p/t)^{|\lambda|}$，见 [两半径 (3)](pieri.md)。把 Laurent 多项式乘上合适的行列式幂并在另一侧配同一行列式幂即可用此结论。因此整个 $\mathbb M_{p,t}$ 在同时倒易下不变。直接代入有
\[
 q\circ\iota=q,\qquad g\circ\iota=l g,\qquad
 \left(\frac{(1-t)g}{1-p}\right)\circ\iota
                  =\frac{(1-t)g}{1-p}.
\]
而 $(1-t^N)g_N/(1-p)$ 在倒易下整体乘 $p^{1-N}$，其差给 (4)。

考察 $Q_N\circ\iota$ 中 $u^b w^c$ 项，它为 $(t/p)^{b+c}$ 乘 $[u^b w^c]Q_N$ 在反向参数 $(1/t,1/p)$ 的值。在 $p=\infty$ 处次数至多 $-\max(b,c)$，因原式在 $p=0$ 至多有 $\min(b,c)$ 级极点。对 $t=\infty$ 则次数至多 $b+c$。再看 (4) 末个 $\operatorname{PE}$，每个字母的正 $t$ 次数不超过 $u,w$ 总次数，且其负 $p$ 次数的绝对值至少为该总次数除以 $2N$。事实上 $g_N$ 的分子分项只用 $N$ 或 $2N$ 次，$\sum p^{-j}$ 至少给一次负幂，额外的 $q^N$ 每次用 $2N$ 次并给 $N$ 个负幂。分子中的 $l^N(uw)^N$ 和 $1-t^N$ 也符合这两条界。相乘并用次数的整性即得 (3)。

## 混合方向的有限留数

固定 $l\ne0$，用 $z$ 作变量，令
\[
 T_{B,C}(l,z)=[u^B w^C]Q_N(lz,u,w,z).
\]
由原指标支持锥，它在 $z=0$ 正则且各 Taylor 系数为 $l$ 的多项式。对 $R_N$ 同理，可直接看 (1) 在 $t=lz,p=z$ 时 $q$ 不含 $z$，质量一的配对在原点正则。由 (4)，$R_N$ 的对应反向次数至多为零。$T_{B,C}$ 在无穷远处的次数至多
\[
                  (N-1)\lfloor K/N\rfloor.                      \tag{6}
\]
事实上 (4) 中 $\iota$ 把 $(l,z)$ 变成 $(1/l,1/z)$，对 $Q_N$ 再乘的每个基础字母最多给 $z^{N-1}$，且至少消耗 $N$ 次。取 $n=A+v>(N-1)\lfloor K/N\rfloor$，令
\[
 {\cal Z}(l)=\{\xi\ne0:\ \exists\,1\le i<N,\
        1\le j\le K/i,\quad l^{N-i}\xi^{N-i+j}=1\}.
\]
则
\[
 [t^A u^B w^C p^v]Q_N
   =-[l^A]\sum_{\xi\in{\cal Z}(l)}
              \operatorname{Res}_{z=\xi}
                      T_{B,C}(l,z)\,\frac{dz}{z^{n+1}}.          \tag{7}
\]
这是 (2)、(6) 和一元留数定理，合并重根后取整体留数。$[l^A]$ 在右端是对全部留数相加后的多项式取系数，或者在任意非零半径上对这个和积分，不对单个分支要求全局单值。分支发生碰撞时仍可直接用合并的公式。$|l|=1$ 时各候选点全在单位圆上。若使用 $R_N$，只需 $n>0$，相应还要保留纯 $p$ 单位根。此时单位根阶只需保留至 $\lfloor K/N\rfloor$，因 (1) 和 (2) 说明剩余显式 $\operatorname{PE}$ 的分母每个 $1-p^j$ 至少消耗 $Nj$ 次。

## 与窗口的关系

在原指标的任何固定严格半径上，(1) 的轴标量和 [角势多项式 (1)](polynomial.md) 的标量及它们的逆，都有对 $N$ 一致有界的绝对系数范数。即使对每个 $(B,C)$ 再乘上 $D_{B+C}$ 或其逆，在固定 $t,p$ 严格半径上也只费
\[
   \prod_{d,j\ge1}(1-|t|^d |p|^j)^{-1}<\infty .
\]
因此把全体 $F_{B,C}$ 组成级数 $\sum F_{B,C}u^B w^C$，其在向下封闭有界集上的累计熵率仍等于原系数的累计熵率。具体地，(2) 的逐行乘子只移动 $t,p$ 且移动量非负，逐行卷积后对全体行求和。逆运算同样适用，最后把严格衰减一齐趋零。

上述约化保留指数规模的最大值，仍需区分相应的局部下界。$D_K$ 的二项式数及次数在 $K\asymp N^2$ 时均无统一有界性。(7) 只给有限重排，不排除多个留数精确抵消，也未估计 $N^2$ 尺度上的完整留数和。
