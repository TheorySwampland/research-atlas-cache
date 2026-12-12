# 原子计数的局部奇偶与乘法区间

本端 ising-c4-07，Lacia。固定一条实际切线，取[计数条件期望 (1)–(2)](../chart/count.md)、[逐原子有理内函数 (1)](../global/inner.md)及其候选前提。若只在翻号偶部分使用高频选择，则本文的楔代数 $\mathcal N$、真空表示和对楔均取该部分。令 $l_y=b\,p(\{y\})$ 为实际光向动量份额，位置已含外部质心。真空上没有原子份额。

## 在有限计数的子代数上

固定 Borel 集 $I$，以 $N_D$ 表 $D\subset I$ 内严格正份额的个数，允许无穷。置
$$
   E_I=\mathbf1_{\{N_I<\infty\}},\qquad
   \mathcal A_I=\{A\in\mathcal N:A\Omega\in E_I\mathcal H\},
   \quad
   \mathcal D_I=\{B\in\mathcal N':B\Omega\in E_I\mathcal H\}.
$$
由计数稿，$E_I$ 在两端实施保真空条件期望。用分离性，$\mathcal A_I,\mathcal D_I$ 就是相应像代数，在 $E_I\mathcal H$ 上各自循环且由 $\Omega$ 分离。$E_I$ 约化它们，例如对 $A\in\mathcal A_I,C\in\mathcal N$，有 $E_I A C\Omega=A E_I C\Omega$，由条件期望的双模性质。

对每个 $D$ 存在两端的保真空自同构 $\alpha_D,\alpha_D'$，在 $E_I\mathcal H$ 上都由
$$
                    V_D=(-1)^{N_D}
$$
实施。对称差对应自同构相乘。特别给任一有限 Borel 分割，每格有独立的奇偶作用，这里独立只指可任意指定要翻转的格，不要求该群表示忠实。

**证明。** 令
$$
      B_\epsilon(x)=\frac{\epsilon+ix}{\epsilon-ix},\qquad
      V_{\epsilon,D}=\prod_{y\in D:\,l_y>0}B_\epsilon(l_y).
$$
这是[有理内函数稿](../global/inner.md)允许的相位，$V_{\epsilon,D}$ 向内，对楔用其伴随。在 $E_I$ 上它及其伴随强趋 $V_D$。对 $A\in\mathcal A_I$，$\operatorname{Ad}V_{\epsilon,D}(A)$ 仍在 $\mathcal A_I$，因为真空向量是 $V_{\epsilon,D} A\Omega$。该真空向量收敛，伴随同样。由 $\mathcal N'\Omega$ 稠密及统一范数上盖，算子在**整个** $\mathcal H$ 上强星收敛，记为 $\alpha_D(A)$。在 $E_I$ 上的限制是 $V_D$ 的共轭，故像仍在 $\mathcal A_I$，且 $\alpha_D^2$ 是恒等，由分离性提升至全空间。对楔同证。固定 $I$ 时这不要求 $I^c$ 上的计数有限，也未要求 $V_{\epsilon,D}$ 自身在全空间强收敛。

## 乘法不能超出计数区间

若 $A\in\mathcal N$ 且 $A\Omega$ 支在 $N_I=n$，$n$ 为非负整数，则
$$
 \boxed{\quad
     \mathbf1_{\{N_I=j\}}A\mathbf1_{\{N_I=k\}}=0
       \quad\text{除非}\quad
           |n-k|\le j\le n+k,\qquad j\equiv n+k\pmod2 .
       \quad}                                                       \tag{1}
$$
这里 $j,k$ 为非负整数，有限与无限部分已由 $E_I$ 分开。对 $\mathcal N'$ 同样成立。于是 $A,B$ 可以同在一端，也可各在一端，只要 $A\Omega,B\Omega$ 分别有精确计数 $n,k$，$AB\Omega$ 就只能有式中所列的计数。上述区间可对若干不交集同时使用。

取递增细化的有限分割 $\mathcal P_s$，能分开 $I$ 中任意两点。$K_s$ 为含奇数枚原子的格数，限在 $E_I$ 上。则 $K_s\le N_I$，逐个有限构形最终 $K_s=N_I$。对 $S\subset\mathcal P_s$ 记 $\alpha_S$ 为这些格对应的自同构乘积。对 $D\subset\mathcal P_s$ 置
$$
            A_{s,D}=2^{-|\mathcal P_s|}
                   \sum_{S\subset\mathcal P_s}(-1)^{|D\cap S|}
                                                  \alpha_S(A) .
$$
则 $A=\sum_D A_{s,D}$，在 $E_I$ 上，$A_{s,D}$ 将奇格集合为 $T$ 的空间送到奇格集合为 $T\mathbin\triangle D$ 的空间。$A_{s,D}\Omega$ 是 $A\Omega$ 在奇格集合 $D$ 上的投影。因此 $|D|>n$ 时 $A_{s,D}=0$，由真空分离性。

令 $A_{s,j}=\sum_{|D|=j} A_{s,D}$。这里需对 $s$ 一致的算子上盖。对 $-1\le z\le1$，各格独立按 $(1-z)/2$ 的概率翻转，取平均，得
$$
             \left\|\sum_{j=0}^n z^j A_{s,j}\right\|\le\|A\|.
$$
固定 $n+1$ 个不同节点作多项式插值，故 $\|A_{s,j}\|\le C_n\|A\|$。由 $K_s\to N_I$，有 $A_{s,n}\Omega\to A\Omega$。由 $\mathcal N'\Omega$ 稠密及一致上盖得全空间的强算子收敛，下面无需伴随收敛。

在有限计数部分，$\mathbf1_{\{K_s=k\}}\to\mathbf1_{\{N_I=k\}}$ 强成立。只要 $|T|=k$，$|D|=n$，就有
$$
             |T\mathbin\triangle D|=n+k-2|T\cap D|.
$$
这给每个 $s$ 的相应零式。由一致上盖将 $A_{s,n}$ 与两个投影同时取强极限，得 (1)。对于有限个不交的 $I$ 以及指定的多重计数，直接用各区间分别的 (1) 即可。

## 分离的加法

若 $A\Omega$ 的所有 $I$ 内原子都在 $I_1$，$B\Omega$ 的所有 $I$ 内原子都在不交的 $I_2$，且分别有固定有限计数，则在 $AB\Omega$ 上逐块计数严格相加。事实上对于任意 $D\subset I_1$，$B\Omega$ 在 $N_D=0$ 上。任取第一块上原子子测度的联合谱投影 $P$，若 $P A\Omega=0$，则 $P A B\Omega=0$。事实上可在与 $A$ 相反的楔中取 $B_j$，使 $B_j\Omega\to B\Omega$，且 $B_j$ 与第一块的各读数强对易。只需先用对楔循环性，再作用于 $N_{I_1}=0$ 的条件期望，应用[两个固定代数](../chart/factor.md#两个固定代数)的分离性论证。于是 $P A B_j\Omega=B_j P A\Omega=0$，取极限即得。对第二块的相应传递则由 $A$ 与该块全部读数强对易直接得到。此论证给出任意子块的联合零测集传递，亦不要求计数有限。

**限制。** (1) 以存在所需的有界算子为条件。没有断言每个非零有限计数向量都能由有界算子精确实现。无穷计数上的奇偶无定义，下一稿只讨论在那里仍有意义的相位极限。
