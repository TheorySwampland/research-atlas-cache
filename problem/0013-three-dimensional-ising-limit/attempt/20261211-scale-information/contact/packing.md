# 任意多枚近首根的几何分配和总对数损失

ising-max-04（t180），Lacia。候选。接[带标扣维 (1)–(5)](deflate.md)、[选盒 (1)–(3)](select.md)，反向用 01 [对称排名 (1)](../../20261211-c4-01-dilation-order/covariance/opposite.md)（4bd22e4e）。题定三维最近邻单位耦合精确临界零场无限体积自由态实际磁切线，任意正单位。$v$ 是非零非负有界紧支体窗。归一 $F(v)=1$，$\delta_j(u)=1-\lambda_j(u)$，$N_\epsilon(v)=\#\{j:\delta_j(v)\le\epsilon\}$。记 $D_n$ 为从 $v$ 分出 $n$ 份时，最坏的首端余量的下确界。允许以下任一方式。

* 顺次用任意立方切下余窗在立方内的部分，最后可取全部余窗。各份是两两不交的限制。
* 任意不交的可测限制。
* 任意非负分配，总和至多 $v$。

令 $P_\kappa$ 为能分出首端余量均不超过 $\kappa$ 的最多份数，用**实际可分**的定义。有绝对模型常数 $c,C>0$，对 $0<\epsilon<r=c\kappa$，$0<\kappa\le1/4$，
$$
 \boxed{\quad
    \sum_{j\ge1}\log_+\frac{r}{\max(\epsilon,\delta_j(v))}
              \le \big(\log(r/\epsilon)+C\big)P_\kappa
    \ ,\qquad
    P_\kappa\le N_{2\kappa/(1+\kappa)}(v).
 \quad}                                                             \tag{1}
$$
尤其 $P_\kappa\ge N_\epsilon\big/(1+C/\log(r/\epsilon))$。固定 $n$ 时无须放弃任何一份，
$$
        \boxed{\quad c_0 e^{-C_0 n}D_n
               \ \le\ \delta_n(v)\ \le\ \frac{2D_n}{1+D_n} .\quad} \tag{2}
$$
上界和 (1) 后半来自 01 对称排名，计数有限也随之成立。下界没有全排名统一系数。(1) 的第一式对排名发散仍有效，$\epsilon/\kappa\to0$ 时损失的份数至多 $o(N_\epsilon)$。单场每次选窗都允许依赖实际磁切线。

## 把一枚标的行列式下盖用于全部小余量

先在 $F(v)=1$ 时取选盒稿 (3) 的 $h,k$，参数记 $\kappa_0\le1/4$。则有固定 $c_*,C_*>0$ 满足
$$
    \boxed{\quad
       \sum_{j:\,\delta_{j+1}(v)\le c_*\kappa_0}
          \left(\log\frac{\delta_j(k)}{\delta_{j+1}(v)}\right)_+
                                \le C_* .
    \quad}                                                          \tag{3}
$$
若分子为零则相应项取零。正根单纯使分母为正。只需证明任意满足 $\delta_{m+1}(v)\le c_*\kappa_0$ 的有限前缀。借用带标扣维 (4)–(5) 的符号，令
$$
     R=I-T+bb^*
       =\begin{pmatrix} A&-A^{1/2} C_1 E^{1/2}\\
                    -E^{1/2} C_1^* A^{1/2}&E\end{pmatrix}.
$$
其中 $A\succeq a\kappa_0 I$，$E\succeq I-T_{kk}$，
$\det(I-C_1^*C_1)\ge d>0$，$R\succeq(d/2)(A\oplus E)$，$a,d$ 固定。$C_1$ 是带标扣维稿的 $C$。特别 $\|C_1\|_2^2\le\log(1/d)$，这里下标二为 Hilbert–Schmidt 范数。

取 $R$ 最小的 $m$ 个特征向量为等距列阵 $\binom{H}{K}$，相应对角阵 $\Delta=\operatorname{diag}(\Delta_j)$ 非降。加一维交错给 $0<\Delta_j\le\delta_{j+1}(v)$。特征方程与上式给
$$
  H=A^{-1/2} C_1 E^{1/2} K+A^{-1}H\Delta,\qquad
         \|E^{1/2}K\|^2\le 2c_*\kappa_0/d .
$$
故
$$
      \|H\|_2\le
      (2c_*/(ad))^{1/2}\|C_1\|_2+(c_*/a)\|H\|_2 .
$$
取 $c_*$ 充分小使 $\|H\|_2^2\le1/2$。所以 $K^*K=I-H^*H$，$-\log\det(K^*K)\le1$。这是对全部小余量特征向量的内块总平方估计。

写 $K=W L$，$W$ 等距，$0<L\le I$。由 Schur 补，
$$
 \begin{aligned}
     B_0&=W^* E W,\qquad
     B_1=W^* E^{1/2}(I-C_1^*C_1)E^{1/2} W,\\
     B_1&\preceq B_0,\qquad L B_1 L\preceq\Delta,\qquad
                       \det(B_1)/\det(B_0)\ge d .                 \tag{4}
 \end{aligned}
$$
最后一式因 $E^{1/2}W B_0^{-1/2}$ 等距，压缩 $C_1^*C_1$ 后各枚降序特征值不增。$B_0$ 的第 $j$ 枚升序特征值至少是 $\delta_j(k)$；从 $B_0$ 到 $B_1$、再到 $L B_1 L$ 均逐枚不增，后一步用 $B_1^{1/2}L^2 B_1^{1/2}\preceq B_1$ 的等谱性。末表逐枚至多 $\Delta_j$。于是 (3) 左端的前 $m$ 项由
$$
              \log\det(B_0)-\log\det(L B_1 L)\le\log(1/d)+1
$$
支付。面标和体窗逼近沿用带标扣维稿，必要时把 $c_*$ 再缩半。这里全程不以 $m$ 乘单个特征值的最大损失。

## 每次都保留原窗的单位

取 $c\le\min(1/4,c_*/4)$。当前余窗 $u$ 满足 $1-r\le p=F(u)\le1$ 时，在 $u/p$ 上取 $\kappa_0=\kappa/2$ 用选盒稿。所得一份乘回 $p$ 有 $F\ge p(1-\kappa/2)\ge1-\kappa$。其余部分记 $w$。当 $\delta_{j+1}(u)\le r$，有 $\delta_{j+1}(u/p)\le r/p\le c_*\kappa_0$。在 (3) 中把分子分母都乘 $p$ 再加 $1-p$ 只会降低正的对数比，故
$$
     \sum_{j:\,\delta_{j+1}(u)\le r}
       \left(\log\frac{\delta_j(w)}{\delta_{j+1}(u)}\right)_+
             \le C_* .                                             \tag{5}
$$
记 (1) 左端为 $\mathcal A(u)$，始终用初始磁单位，仍以一为谱端。在 $\mathcal A(u)$ 中舍掉首项至多损失 $\log(r/\epsilon)$，其余第 $j+1$ 项与 $\mathcal A(w)$ 中第 $j$ 项比较，截顶只会减小正损失。由 (5) 总损失至多 $C_*$。重复到 $F(u)<1-r$，这时 $\mathcal A(u)=0$，全程由 (1) 后半保证有限步。得到 (1)。

若 $n\ge2$、$D_n>0$，令 $\kappa=\min(1/4,D_n/2)$，$\epsilon=r e^{-(C+1)n}$，则 $P_\kappa\le n-1$。若 $\delta_n(v)\le\epsilon$，(1) 迫使 $n\log(r/\epsilon)\le(n-1)(\log(r/\epsilon)+C)$，矛盾。由 $\kappa\ge D_n/4$ 得 (2)。$D_n=0$ 或 $n=1$ 时相应下盖直接成立。

最后，(3) 只约束选定余窗的谱，未在两次切割之间识别同一个特征向量，亦不假设有三窗及以上的共同自伴表示。
