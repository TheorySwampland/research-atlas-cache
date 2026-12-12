# 两张平面之间的累积量核与可控的负项

沿用[单位根读数](replica.md)的模型、面窗和候选输入。本页固定奇数 $m\ge3$，用两组平面位置 $0,T$。以下核先在有限实窗表 $(f_1,\ldots,f_n)$ 上取矩阵；相乘指逐项积，用 $\succeq$ 表半正定序。记
$$
 \begin{aligned}
   C_{pq}(f,g;T)
       &=\kappa(\underbrace{X_0(f),\ldots,X_0(f)}_p,
                 \underbrace{X_T(g),\ldots,X_T(g)}_q),\\
   H_{pq}(f,g;T)
       &=E[W_{p,0}(f)W_{q,T}(g)],\qquad
   H_j=H_{jj},\quad C_j=C_{jj}.
 \end{aligned}
$$
$W_j$ 是[单位根稿 (4)](replica.md)的单副本 Appell 多项式，$K=K_X(T)$ 是距离 $T$ 处的体二点，$C_1=H_1$ 是按面窗积分的跨面二点核。只在 $T\to\infty$ 时用到全尺度估计。下文只涉及反射，实窗可任意改号。

## 不用生成副本的公式

写 $A_m(f,g)=E[F_0(f)F_T(g)]$，$I_m(f,g)=E[\Im U_0(f)^m\,\Im U_T(g)^m]$，其中 $\Im U_T(g)^m$ 表取幂之后再取虚部。两核均完全单调，即每个固定实向量的二次型对 $T$ 完全单调。有
$$
 \boxed{\begin{aligned}
  A_m-I_m &=m C_m,\\
  A_m+I_m &=(m!)^2 [x^m]\exp\left(m\sum_{j=1}^m
                                        C_j x^j/(j!)^2\right).
 \end{aligned}}                                                    \tag{1}
$$
所以[单位根稿 (7)](replica.md)只须用一份真实格的两面间等量插槽累积量。无需构造副本或另估同面的高阶矩作系数。

在 $E\exp(tU_0(f)+sU_T(g))$ 的对数中，$t^p s^q$ 的系数等于单副本对应项乘 $\sum_l\omega^{l(p+q)}$，$l=0,\ldots,m-1$。总次为奇数时已是零，故 $2m$ 次以下均消失。得到 $E[U_0(f)^m U_T(g)^m]=m C_m$。将 $U_T(g)$ 换成其共轭，指数和改成 $\sum_l\omega^{l(p-q)}$。在 $0\le p,q\le m$ 内只留 $p=q$，因为 $(m,0),(0,m)$ 奇。取实部即得 (1)。论证只是有限次系数的代数，适用于固定格距、固定站表。连续 $T$ 的完全单调性用[面转移半群](../../20261211-tangent-uniqueness/fk/single.md)。

## 负部比三条磁腿再小一幂

对 $1\le r\le m$，记
$$
   J_{m,r,T}(f)=
      \sum_{\substack{p_1+\cdots+p_r=m\\p_i\ge1}}
       \frac{m!}{\prod_i p_i!}\prod_{i=1}^r W_{p_i,T}^{(i)}(f),
 \qquad
    P_r(f,g)=\frac{1}{r}E[J_{m,r,0}(f)J_{m,r,T}(g)] .
$$
每一份上标 $(i)$ 表一张独立副本。则
$$
     C_m=\sum_{r=1}^m(-1)^{r+1}P_r,\qquad P_r\succeq0 .             \tag{2}
$$
因为对数要作用在
$$
  \frac{E e^{tX_0(f)+sX_T(g)}}{E e^{tX_0(f)}E e^{sX_T(g)}}
             =1+\sum_{p,q\ge1} H_{pq}\frac{t^p s^q}{p!q!},
$$
取 $t^m s^m$ 即得。对每个 $P_r$ 可用同一半群证明矩阵完全单调性。

由[单位根稿 (5)](replica.md)使用的两面投影估计，在每个固定有限窗表上，奇奇 $H_{pq}=O(K)$，偶偶 $H_{pq}=O(K^2 T^{-2\eta})$，混合奇偶为零。若 $r$ 偶，则分解 $m$ 时至少有一个偶数 $p_i$，否则总和为偶数。故逐项地
$$
     P_r=
       \begin{cases}
        O(K^r) & r\ \text{奇},\\
        O(K^{r+1}T^{-2\eta}) & r\ \text{偶}.
       \end{cases}
$$
特别地，若 $N_m=\sum_{r\ {\rm even}}P_r$，则
$$
  \boxed{\qquad C_m+N_m\succeq H_m,\qquad
                    0\preceq N_m\preceq C K^3 T^{-2\eta}\,\mathbf1 .\qquad} \tag{3}
$$
$\mathbf1$ 是所选有限表上的单位矩阵，常数允许依赖表。$C_m+N_m-H_m$ 本身完全单调。更精确地，对每个整数 $j\ge0$，$(-T)^j\partial_T^j N_m$ 满足同样的半正定上盖，常数另依赖 $j$。由谱上 $(T x)^j e^{-Tx}\le c_j e^{-Tx/2}$ 及 $K_X(T/2)\lesssim K$ 即知。这些估计控制固定表上的负方向，未将 $C_m$ 本身认作正核。

## 三阶两侧各插三腿

$m=3$ 时直接化简 (1)–(2) 得
$$
 \boxed{\begin{aligned}
    I_3 &=\tfrac{81}{2}H_1H_2,\qquad A_3=3 C_3+\tfrac{81}{2}H_1H_2,\\
    C_3 &=H_3+12 H_1^3-9 H_1H_2,\\
    A_3 &=3 H_3+36 H_1^3+\tfrac{27}{2}H_1 H_2 .
 \end{aligned}}                                                     \tag{4}
$$
核对 (1) 的二项修正时，$C_2=H_2-2H_1^2$，因此 $H_1^3$ 的两项恰消。第二行的 $-9 H_1 H_2$ 来自 $J_{3,2}=3(W_1^{(1)}W_2^{(2)}+W_2^{(1)}W_1^{(2)})$，交叉项因每层奇偶相异为零。最后一行各加数是半正定的完全单调核。

对非零非负面窗 $f$ 有 $H_1(f,f)\asymp_f K$。于是任何固定表上 $C_3+9H_1 H_2$ 的负方向已排除，并且若实权 $a_i$ 满足 $\sum_i a_i(\int f_i)^3\ne0$，则
$$
          \sum_{ij}a_i a_j C_3(f_i,f_j;T)\ \ge c K^3
               \qquad (T\ \text{充分大}).                        \tag{5}
$$
这里用 $H_1(f_i,f_j)/K\to(\int f_i)(\int f_j)$ 和 $H_1H_2=o(K^3)$。即使该组合的三阶远端磁荷为零，这份下盖仍在。不能把远端磁荷为零和整个反射范数为零混同。
