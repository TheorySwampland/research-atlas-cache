# 单窗投影的一致指数逼近

Lacia，`ising-c4-01`。沿用[谱尾稿 (1)–(4)](tail.md)的记号和候选输入。再用 t13s [排名定价 (1)](../../20261211-tangent-uniqueness/field/zero.md)、[全尺度平方泡](../../20261211-tangent-uniqueness/higher/bootstrap.md)和[同宽 Fourier 衰减 (4)](../../20261211-tangent-uniqueness/field/density.md)。固定非负非零光滑紧支体窗 $p$，在任意一条实际切线上令 $U=X(p)$ 的方差为一。以下所有常数对切线一致。

## 结论

存在 $\epsilon,c_*,C>0$，使对充分大的 $N$，取 $m=\lfloor\epsilon N\rfloor$，有
$$
 \boxed{\quad
 \left\|\frac{d\nu_g}{d\rho}-c-
     \sum_{j=1}^{m-1}(-1)^j a_j\frac{f^{(2j)}}r-
             2\sum_{n=1}^N b_n\frac{V_{n,m}}r\right\|_{L^2(\rho)}
      \le C e^{-c_*N}
                    \left(\sum_{n>N}|b_n|^2\right)^{1/2}.
 \quad}                                                            \tag{1}
$$
这里 $n>N$ 只计正根，$a_j$ 是[谱尾稿 (3)](tail.md)的低阶累积量速度，$b_n$ 是归一化倒根速度。比只用头 $N$ 枚根，多读约 $\epsilon N$ 个累积量速度。若改从路径资料上的任意二范数函数出发，[单窗收缩稿](contraction.md)的条件均值算子 $B$ 及 $L=BB^*$ 的第 $k$ 个奇异值均以 $C e^{-c_* k}$ 为上盖，允许调整常数。这是**有限秩逼近误差**，未断言直接省略根表高排名的误差也有指数速度。

## 同一宽度

以 $t_j$ 依次表正根。可选 $\kappa>1,\,0<\eta<1$，使
$$
 \begin{aligned}
        t_l/t_j&\le C(l/j)^\eta                   &&(1\le l\le j),\\
        t_j&\le Cj,\\
        |M(\xi)|&\le C\exp[-c j(|\xi|/t_j)^\kappa]
                                          &&(|\xi|\ge C t_j),
                 \qquad M(\xi)=E e^{i\xi U}.
 \end{aligned}                                                      \tag{2}
$$
为说明共同的 $j$，在实现该切线的原格列上写 $A_R$ 为高斯参考窗标准差，$D_R$ 为本窗标准差，$D_R\asymp A_R$。固定 $j$ 后取 $R$ 大，写 $s_j=R j^{-1/3}$。按排名定价及全尺度平方泡，方差一的第 $j$ 个正根为 $\asymp D_R/A_{s_j}$，因为 $w_{s_j}\asymp1,\ b_{s_j}\asymp A_{s_j}^{-1}$。故对每个固定 $j$ 而言，充分晚的同列上 $t_j\asymp D_R/A_{s_j}$，比较常数不依赖 $j$，起始位置可依赖 $j$。[二点滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)给
$$
      (u/v)^{3-\beta}\lesssim A_u/A_v\lesssim (u/v)^{3-\alpha}
           \quad (u\ge v\ge1),\qquad 1/2<\alpha\le\beta<3/4 .
$$
对 $l,j$ 用在同一列得 (2) 头两行，可以取 $\eta=(3-\beta)/3$。

给定 $|\xi|\ge C t_j$，按密度稿选 $s$ 使 $|\xi| A_s/D_R$ 在一个小的固定正区间。取 $C$ 充分大则 $s\le s_j$，且
$$
       |\xi|/t_j\asymp A_{s_j}/A_s\lesssim (s_j/s)^{3-\alpha},
        \qquad (R/s)^3=j(s_j/s)^3 .
$$
密度稿 (4) 在这种频率上给 $\exp[-c(R/s)^3]$，故先固定 $j,\xi$ 送格距极限，得 (2) 最后一行，可取 $\kappa=3/(3-\alpha)$。常数统一，不需要跨格距的一致大频率极限。

## 一致的高阶插值

有
$$
       \|f^{(l)}\|_\infty\le(C t_l)^{l+1}\qquad(l\ge1).           \tag{3}
$$
取 Fourier 反演积分。$|\xi|\le Ct_l$ 上直接积分其模，其外按 (2)，令 $u=|\xi|/t_l$，用 $u^l e^{-clu^\kappa}\le C^l e^{-clu^\kappa/2}$ 即可。

令 $P(s)=\int_s^\infty f(u)du$，$s\ge0$。给定 $k\ge0$，取 $l=8(k+1)$。可选 $[0,1]$ 上的多项式 $q_{k,l}$ 满足
$$
       \int_0^1 q_{k,l}(x)x^j/j!\,dx=\mathbf1_{j=k}\ (0\le j<l),
               \qquad \|q_{k,l}\|_\infty\le C^l k! .
$$
具体取 $q_{k,l}(x)=\sum_{i<l}(2i+1)P_i^{(k)}(0)P_i(x)$，其中 $P_i=(d/dx)^i[x^i(x-1)^i]/i!$ 是平移的 Legendre 多项式。分部积分给正交性和平方范数 $1/(2i+1)$。展开系数的绝对值为 $\binom ij\binom{i+j}j$，均至多 $8^i$，故所求上盖成立。

用 $f(s+d x)$ 的 $l-1$ 次 Taylor 多项式和 (3) 得
$$
 |f^{(k)}(s)|\le C^l k!
          \left[d^{-k-1}P(s)+d^{l-k}\frac{(C t_l)^{l+1}}{l!}\right] .
$$
取 $d=(P(s)l!)^{1/(l+1)}/(C t_l)$ 平衡两项。由 $k!\le(l!)^{(k+1)/(l+1)}$ 和 $(l-k)/(l+1)\ge7/8$，并用 $t_{8(k+1)}\asymp t_{k+1}$，得到
$$
                  |f^{(k)}(s)|\le
               (C t_{k+1})^{k+1} P(s)^{7/8} .                      \tag{4}
$$
根在固定倍率上的双向比较由 (2) 证明中的同宽表达式给出。

## 投影余项

按[谱尾稿 (2)](tail.md)分部积分，在 $s\ge0$ 有
$$
   |V_{n,m}(s)|\le \lambda_n^{2m+1}
       \left[ |f^{(2m)}(s)|+\int_s^\infty |f^{(2m+1)}(u)|du\right].
$$
用 (4)、$\int_0^\infty P(u)^{1/8}du\le C$ 和同稿 $P^{3/4}$ 在 $L^2([0,\infty),ds/r(s))$ 中的一致上盖，得
$$
       \|V_{n,m}/r\|_{L^2(\rho)}
            \le (C t_{2m+2})^{2m+2}\lambda_n^{2m+1}.
$$
故将 (1) 左侧按高排名和作 Cauchy–Schwarz，其余项系数至多
$$
      C(Ct_{2m+2})^2
          \left(\frac{C t_{2m+2}}{t_{N+1}}\right)^{2m} ,
$$
这里用 $\sum_{n>N}\lambda_n^2\le 1/2$。由 (2) 第一行先取 $\epsilon>0$ 充分小，使括号至多 $1/2$。前置因子至多 $C N^2$，故 (1) 成立。

对 $B$ 本身，由[谱尾稿](tail.md)中 $r v_n=i\int_s^\infty e^{-it_n(u-s)}f(u)du$，正负排名都在内。将此积分分部 $m$ 次并对余项再作一次分部积分，可用
$$
               r^{-1}\operatorname{span}\{f,f',\ldots,f^{(m-1)}\}
$$
逼近所有 $|n|>N$ 的 $v_n$，单列误差至多 $(C t_{m+2})^{m+2}|\lambda_n|^{m+1}$。负半轴用 $M(t_n)=0$ 改从负无穷端积分，同一展开式适用。保留 $2N$ 个低排名原列，在余列取上述逼近，按平方和得到秩不超过 $2N+m$ 的算子，Hilbert–Schmidt 误差至多 $C e^{-c_* N}$。因为 $B$ 在 $u_n$ 张成空间的正交补为零，算子范数误差也有同一上盖。故奇异值结论成立。特别地，$L$ 的迹尾按其自身特征值次序也呈一致指数衰减。

## 只读低阶磁矩的版本

上述光滑化还有一个不需显式低排名输入的版本。令 $S$ 仍为在路径资料 $\gamma$ 下抽取的单层标量，$\rho$ 为其分布，$B V=E[V(\gamma)\mid S]$。在资料的二范数空间中取
$$
       Q_N=\text{到 }\operatorname{span}
                    \{B^*1,B^*s,\ldots,B^*s^{N-1}\}
                    \text{ 的正交投影}.
$$
有
$$
         \boxed{\quad
                     \|B(I-Q_N)\|\le C e^{-c_*N}.
                 \quad}                                             \tag{5}
$$
$Q_N V$ 只需知道 $\langle B V,s^j\rangle_\rho$ 及上述有限组向量的 Gram 矩阵。后者由[单窗收缩稿 (2)](contraction.md)的联合分布给出，亦可从 $U$ 的矩直接算，因其两频率变换为
$$
       E e^{i tS+i vT}=-
                 \frac{M'(t)M(v)+M(t)M'(v)}{t+v}.
$$
按原点 Taylor 级数只需至多 $2N$ 阶矩。未估计这个 Gram 矩阵求逆的数值稳定性。

**证明。** 取 $Q_N V=0,\ \|V\|_2\le1$，写 $b=B V$、$u(s)=r(s)b(s)$。因 $b$ 前 $N$ 个矩为零，及 $\rho$ 的 $2N$ 阶矩为 $E U^{2N+2}/(2N+1)$，有
$$
       |\widehat u(t)|\le
                  \frac{|t|^N}{N!}\left(\frac{E U^{2N+2}}{2N+1}\right)^{1/2}.
$$
按[矩表稿 (2)](moment.md)，$\|U\|_{2N+2}\le C(N+1)/t_{N+1}$。取 $d>0$ 充分小，则 $|t|\le d t_N$ 时上式至多 $C e^{-cN}$。

其余频率由 Cauchy–Schwarz 和上述两频率变换给
$$
           |\widehat u(t)|^2\le
                 E|E[e^{itS}\mid\gamma]|^2
                          = M'(t)^2-M(t)M''(t).
$$
右端用[矩表稿 (2)](moment.md)可上盖为 $C\exp[-c N(|t|/t_N)^\kappa]$。事实上 $|M''|\le1$，在 $[t-1,t+1]$ 上用 $M$ 的上盖和二阶 Taylor 得 $|M'(t)|^2\le C\sup_{|v-t|\le1}|M(v)|$。对充分大的 $N$，$|t|\ge d t_N$ 时邻域内的频率仍至少为 $|t|/2$。反演得 $\|u\|_\infty\le C e^{-cN}$。

取 $0<\delta<c$，令 $R>0$ 满足 $r(R)=e^{-\delta N}$，对所有充分大 $N$ 有 $1\le R\le C\sqrt N$，用一致密度下盖和高斯尾上盖。故在 $[-R,R]$ 上 $\int |u|^2/r\le C e^{-c'N}$。在外部用[单窗收缩稿 (4)](contraction.md)迹公式的限制版，
$$
      \int_{|s|>R}|b(s)|^2d\rho(s)
         \le \|\mathbf1_{|s|>R} B\|_{\rm HS}^2
         \le 4\int_R^\infty \sup_{v\ge s} f(v)\,ds .
$$
$P(R)\le r(R)$，由密度的一致 Lipschitz 上盖得 $\sup_{v\ge R}f(v)\le C e^{-\delta N/2}$，另有 $\sup_{v\ge s} f(v)\le C e^{-c s^2}$，取几何平均即得指数余项。这证明 (5)。

在[投影稿](score.md)中取 $V$ 是居中端点分数在根向量闭线性包上的正交投影。若 $E[X(g-cp)U^j]=0$ 对 $1\le j\le N$ 成立，则 $Q_N V=0$，因为
$$
       \int s^{j-1} B V(s)\,d\rho(s)=
                         j^{-1} E[X(g-cp)U^j].
$$
故**已知头 $N$ 阶磁矩的归一化速度全为零**时，无须再假设任一排名的速度为零，就有
$$
      \left\|\frac{d\nu_g}{d\rho}-c\right\|_{L^2(\rho)}
           \le C e^{-c_*N}\left(\sum_n |b_n|^2\right)^{1/2}.
$$
一般情形仍可用 $B Q_N V$ 逼近左侧的函数。此处没有假设两条不同切线使用同一个 $Q_N$。

## 允许带误差的低阶信息

对任意非零 $V$，用
$$
      d_N=\max_{0\le j<N}
             \frac{|\langle B V,s^j\rangle_\rho|}
                  {\|V\|_2\|s^j\|_{L^2(\rho)}} .
$$
则存在统一 $C,\theta,c_*>0$ 使
$$
    \boxed{\quad
       d_N\le \frac{\|B V\|_2}{\|V\|_2}
                 \le C(e^{-c_*N}+d_N^\theta).
    \quad}                                                          \tag{6}
$$
此式直接使用矩，无需逆矩阵。左边是 Cauchy–Schwarz。右边归一 $\|V\|_2=1$，任选 $1\le n\le N$。在 (5) 的低频证明中补回所有 $j<n$ 的 Taylor 项，所付至多
$$
         d_N\sum_{j<n}\frac{|t|^j}{j!}\|s^j\|_{L^2(\rho)}
                      \le C e^{Cn}d_N\qquad (|t|\le d t_n).
$$
确实 $\|s^j\|_{L^2(\rho)}=(E U^{2j+2}/(2j+1))^{1/2}\le (Cn/t_n)^{j+1}$，用[矩表稿 (2)](moment.md)及概率空间上的幂平均。余项和高频按 (5) 不变。故 $\|u\|_\infty\le C(e^{-c n}+e^{C n}d_N)$。仍在 $r(R)=e^{-\delta n}$ 处分割，内区间用这个上盖，外区间只用限制迹，得相同形式的 $\|B V\|_2$ 上盖，常数允许改变。最后按[矩表稿](moment.md)取 $n$ 为 $N$ 与小常数乘 $\log(1/d_N)$ 中较小者的整数部分，$d_N=0$ 时直接用 (5)，$d_N$ 较大时用收缩性。即得 (6)。
