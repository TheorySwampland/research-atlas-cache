# 最大频率与任意阶绕行的分离

ising-max-10，Lacia。沿用[单侧色散 (1)](cut.md)的全部有限维候选前提。$H,G$ 为[模转动](phase.md)的两紧群，$B$ 的谱简单且对称。设 $n>1$，$M=\max\operatorname{spec}B>0$，$w_j$ 是特征值 $\lambda_j$ 的单位向量，$w_\pm$ 表 $\pm M$ 两行。

## 最大谱行

有
$$
     \boxed{\quad
       \operatorname{span}_{k\in\mathbb Z} K^k w_\pm
              \ \perp\ \overline{\operatorname{span}_{g\in H}g w_\pm}.
       \quad}                                                       \tag{1}
$$
上划线指在实质量基中作系数共轭。尤其最大谱行或最小谱行任一对 $K$ 循环时，必有 $n=1$。哪怕 $K$ 有任意 Jordan 块，(1) 也是相同条件。不能将 $e$ 对 $B$ 的循环性换成 $w_+$ 对 $K$ 的循环性。

取
$$
               L_s=(1-s)B-s\bar B,\qquad 0<s<1.
$$
$i(B+\bar B)$ 在 $\operatorname{Lie}G$，且 $H/G$ 交换，所以 $L_s$ 或其任一 $H$ 共轭都是[允许的矩阵](character.md#一份可变的频率表)。有 $\|L_s\|<M$。若取等，则 $B$ 和 $-\bar B$ 有共同的同号极端单位特征向量，因此 $\bar w_+$ 与 $w_-$ 平行。这同 $e$ 实且两行投影范数之比为 $e^{\pi M}$ 矛盾。取 $t_s=\max\operatorname{spec} L_s$，则
$$
                 M+t_s>t_s+\|L_s\|\ge\max\Sigma_{L_s}.
$$
对 $H$ 共轭后的相应特征向量用[单侧色散 (1)](cut.md)，令 $s\downarrow0$ 即得 (1) 上号。下号用最小谱值。还可保留任一中间 $s$ 的两份极端特征空间作右端。

## 对角扰动的配对限制

在 $B$ 的单位特征基中，记 $\mathfrak a$ 为所有满足 $iY\in\operatorname{Lie}G$ 的 Hermitian 对角矩阵的实线性空间。记 $\beta_j(Y)=Y_{jj}$。用 $-j$ 表相反频率行，频率零的行自己配对。则
$$
      \boxed{\quad
       \{\beta_j\}\subset
                    \{0\}\cup\{\beta_j+\beta_{-j}:j\} .
           \quad}                                                    \tag{2}
$$
这是对所有扰动同时成立的线性泛函关系。特别该族不同非零值的数量至多为 $\lceil n/2\rceil$。若 $\beta_j$ 非零且都互不相同，就排除了这一分支。

事实上 $BK=-K\bar B$ 给 $K^{-1}w_{-j}$ 与 $\bar w_j$ 平行，所以 $w_j^\top K^{-1}w_{-j}\ne0$。用 $L=B+Y$，取第二行 $w_j$、第一行 $w_{-j}$，由[单侧色散 (1)](cut.md)，
$$
       \beta_j(Y)\in\{\lambda_a+\lambda_b+\beta_a(Y)+\beta_b(Y),
                           \ \lambda_a-\lambda_b+\beta_a(Y)-\beta_b(Y):a,b\}.
$$
有限个真仿射超平面不能覆盖 $\mathfrak a$，必有一项恒等。比较常数项，和式要求 $b=-a$，差式要求 $a=b$。得 (2)。

同样任意 $w_j^\top K^k w_i\ne0$ 都强制一个恒等式
$$
    \big(\lambda_i+\lambda_j,\beta_j\big)
              =\big(\lambda_a\pm\lambda_b,\beta_a\pm\beta_b\big)       \tag{3}
$$
取同一符号。这里可将 $w_j$ 改为 $g w_j$ 再测试配对，使用的 $L$ 同时改为 $g(B+Y)g^*$，式 (3) 两边不动。尚未排除不同频率共享同一 $\beta$，或有非平凡整数关系且极端谱行都不循环。
