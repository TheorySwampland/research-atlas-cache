# 确定性 Jensen 多项式的单调性与逐阶误差

设 $X$ 是一枚非零非负磁窗的场值，有限铁磁图、题定原格或 [倒根幂和稿](power.md) 所用实际切线均可。只需对称、Lee–Yang 性和矩母函数增长阶数严格小于二。令
$$
       J_N(t)=\mathbb E(1+t X)^N=\prod_j(1+b_{N,j}t^2),
        \qquad
       p_{N,j}=b_{N,j}/\sum_l b_{N,l},\quad N\ge2 .
$$
$J_N$ 只读取至多 $N$ 阶的磁矩。若 $r_j$ 为特征函数全部正根，按重数排列，置 $p_j=r_j^{-2}/S_2(X)$ 和
$$
        R_N=\sum_j p_{N,j}^{3/2},\qquad
        R_\infty=\sum_j p_j^{3/2}=S_3(X)/S_2(X)^{3/2}.
$$

## 定理

概率向量按降序排列，在末尾补零。对每个 $N\ge3$，$p_{N-1}$ 主序支配 $p_N$，即其每个前缀和较大或相同。特别地
$$
 \boxed{\quad
       R_N\downarrow R_\infty,\qquad
       0\le R_N-R_\infty
          \le \frac{C}{N}\left(\frac{S_{3/2}(X)}{S_2(X)^{3/4}}\right)^2 .
 \quad}                                                            \tag{1}
$$
右边的有限性需要额外增长阶数小于 $3/2$。在 [严格亚二次增长 (5)](../../20261211-tangent-uniqueness/field/rayleigh.md) 和方差上下盖下，对固定窗、全体实际切线和所有充分小的正实格距有共同常数。这里使用 $4/3<3/2$，而不只用增长阶数小于二。

## 有限多项式和压缩

写 $\varphi(x)=\mathbb E e^{\mathrm i xX}=\prod_j(1-x^2/r_j^2)$。则
$$
             x^N J_N(\mathrm i/x)=\varphi(\partial_x)x^N
$$
为实根多项式。取乘积的任一有限截断，右端由若干 $1\pm\partial_x/r_j$ 依次作用。实根性由 Rolle 定理或对数导数的单调性保留，再令截断趋无穷即可。$J_N$ 偶，最高偶次系数非零，故有前述分解。$J_N(t/N)\to\mathbb E e^{tX}$ 在复紧集上一致，而 $\sum_j b_{N,j}/N^2=(1-1/N)S_2(X)$。因此固定排名的 $p_{N,j}\to p_j$，总质量均为一，故还在 $\ell^1$ 收敛。

令 $D=\operatorname{diag}(p_N)$，$v_j=\sqrt{p_{N,j}}$。直接微分，
$$
             J_{N-1}=J_N-tJ_N'/N .
$$
与 [删标秩一式](deletion.md#删一标等于一次秩一减法) 同样用行列式引理，得到 $p_{N-1}$ 是下列矩阵的谱，必要时补零，
$$
             B=\frac{D-(2/N) vv^T}{1-2/N}.
$$
因为 $2\lfloor N/2\rfloor\le N$，分子半正定。$B$ 的对角向量恰为 $p_N$，故有主序。这也给 $p_N$ 主序支配 $p$。特别地
$$
        \sum_j p_{N,j}^{3/4}\le\sum_j p_j^{3/4}.
$$
可先对有限的 $p_N,p_M$ 使用主序，再直接对极限前缀用凹函数比较。为避免尾部交换，注意对 $s>0$ 有 $\sum(p_{N,j}-s)_+\ge\sum(p_j-s)_+$，故 $\sum\min(p_{N,j},s)\le\sum\min(p_j,s)$。对 $s^{-5/4}ds$ 积分即得。

## 误差

写 $H=B-D=2(D-vv^T)/(N-2)$，$A_t=D+tH$，$0\le t<1$。设 $F(t)=\operatorname{tr} A_t^{3/2}$。有 $F'(t)=\tfrac32\operatorname{tr}(A_t^{1/2}H)$，故 $F'(0)=0$，因 $H$ 对角为零。微分平方根的平方，定义 $L_A(Z)=AZ$、$R_A(Z)=ZA$，Hilbert–Schmidt 内积下
$$
        F''(t)=\tfrac32
          \left\langle H,(L_{\sqrt{A_t}}+R_{\sqrt{A_t}})^{-1}H\right\rangle .
$$
这里 $t<1$ 时 $A_t$ 正定，微分公式可在其特征基中逐元求解 Sylvester 方程。由 $A_t\succeq(1-t)D$，平方根保序，取逆反序给
$$
 \begin{aligned}
        F''(t)
          &\le\frac{3}{2\sqrt{1-t}}\sum_{i\ne j}
                              \frac{|H_{ij}|^2}
                                   {\sqrt{p_{N,i}}+\sqrt{p_{N,j}}}\\
          &\le\frac{C}{(N-2)^2\sqrt{1-t}}
                             \left(\sum_i p_{N,i}^{3/4}\right)^2.
 \end{aligned}
$$
平方根保序也可从 $\sqrt A=\pi^{-1}\int_0^\infty A(A+sI)^{-1}s^{-1/2}ds$ 直接得到。最后一步用两项的算术几何平均。对 $(1-t)dt$ 积分，连续至 $t=1$，得到 $R_{N-1}-R_N$ 的 $O((N-2)^{-2})$ 上盖。求和及前节的主序给 (1)。

## 与站表删标的关系

[随机站表](deletion.md#同一格距的单调逼近) 在给定一对保留标签的分布下给出另一列单调逼近。两列读数一般不同，因为在取根以前对表求平均与先取根再求平均并不等价。若 $X=U\sum p_i\sigma_i$，则 $\mathbb E(1+t X/N)^N$ 正好是 [抽样多项式 (4)](sample.md#实根多项式) 对站表的平均。这个事实不要求稀疏条件。

结合 [全律判据 (2)](root.md#结论)，(1) 表明只须比较沿任意预先指定的 $N(R)\to\infty$ 读取的有限矩 Jensen 多项式的 $R_{N(R)}$。但单独在 $N$ 上的单调性不排除不同格宽 $R$ 的极限点。
