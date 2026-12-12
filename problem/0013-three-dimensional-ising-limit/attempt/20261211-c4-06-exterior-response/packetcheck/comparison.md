# 单枚长端幂输入定量测到真迹

Lacia，ising-06。采用[边界乘子 (1)–(3)](boundary.md)、02 [单条长度和式](../../20261211-ising-c4-02-entropy/infinite/fiber.md)、[混合接触 (4)–(5)](../../20261211-ising-c4-02-entropy/balance/mixed.md#以零动量边界值作输出)、[归一位置上盖 (1)](../../20261211-ising-c4-02-entropy/infinite/cutoff.md#输入和结论)、08 [标量右逆 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/residue/inverse.md)及各自上游候选。允许回归测度总量无穷，保留[差核稿](hardy.md)的小幂条件。这里不调用[大长度主项](far.md)或角压力。

## 比较式

$\sigma=\sqrt{\pi/2}$，$Z=\sigma d/\lambda$，$d=-u_\ell(1)/2$。取任意一枚固定的复数 $s$，$\Re s>1/2$。则在全中心二次范数中，
$$
 \boxed{\quad
       \sum_{j=t,w}
            \|\mathbf1_{0<\Lambda<1} V_j[\mathbf1_{r>1}r^{-s}]\|^2
                   \asymp_s\|d\|^2 .
       \quad}                                                       \tag{1}
$$
这里 $V_t=J_t\mathcal C$、$V_w=J_w\mathcal S$，分别是真实剪切两列的余弦与正弦输入。常数只依赖所取 $s$，可以在半平面的紧段上统一。特别取 $s=2$ 即可测到真迹的径向余项。还可乘 $s$ 换元对应的固定长度尺度。按[换轴大长度稿 (2)](far.md#主项)或 02 [角压力稿 (9)](../../20261211-ising-c4-02-entropy/pencil/upper.md#与角压力合用)的候选前提，右边也可写成 $B=\int B_Xdm$。

## 两枚指数输入的精确消去

记 $g_R(r)=\mathbf1_{r>R}e^{-r}$，置
$$
          L=\int_0^\infty 2R\sum_{j=t,w}
                     \|\mathbf1_{\Lambda<R}V_j g_R\|^2\,dR .
$$
完整波在无穷测度上未必平方可积。先在单枚切线上计算，在第一步不换单位。余弦、正弦变换的平方和逐质量为 $e^{-2R}/(\sigma^2(1+M^2))$，故
$$
       \sum_j\|V_j g_R\|_X^2=2a(X)e^{-2R}/\sigma^2,\qquad
          a(X)=\|\Lambda Z_1\|_X^2 .
$$
乘 $2R$ 积分恰为 $a(X)/\sigma^2$。另一方面，$Z_1/\sigma$ 的两份横反射分量在 $\lambda>R$ 上为
$$
           e^{-R}\frac d\lambda-V_t g_R,\qquad V_w g_R .
$$
由[余弦尾](hardy.md#余弦输入的修正)即得。$d/\lambda$ 在单条切线上总指 $Z_X/\sigma$ 的正长度限制。对 $2R$ 再作积分，其平方范数和同为 $a(X)/\sigma^2$。因此先在每个中心相减，再对中心积分有
$$
 \begin{split}
     L=\int_0^\infty 2R\left(
        e^{-2R}\|\mathbf1_{\lambda>R}d/\lambda\|^2
          -2e^{-R}\Re\langle\mathbf1_{\lambda>R}d/\lambda,
                                             V_t g_R\rangle\right)dR .
 \end{split}                                                         \tag{2}
$$
右端两项可分别积分。第一项直接用 $d\lambda$，第二项用[中心一次范数 (2)](../../20261211-ising-c4-02-entropy/balance/mixed.md#有一个迹标签的配对)的 $C R^{-1/2}$ 与 $V_t g_R$ 的一致 $C e^{-R}$ 范数。左端非负，故此步也得其有限性。端点 $\Lambda=R$ 在 $R$ 积分中无贡献。

由[两行分解 (1)](center.md#两种偏振)，在 $\lambda>R$ 有
$$
       V_t g_R=e^{-\lambda}b_t+h_t(\lambda)
                  +\frac{e^{-R}-(1+\lambda)e^{-\lambda}}{\lambda}d .
$$
最后一份与 $\mathbf1_{\lambda>R}d/\lambda$ 正交，因
$\int_R^\infty (1+\lambda)e^{-\lambda}\lambda^{-2}d\lambda=e^{-R}/R$。积分 $\int_0^\lambda R e^{-R}dR=\lambda c(\lambda)$，其中 $c(\lambda)=(1-(1+\lambda)e^{-\lambda})/\lambda$，写
$$
             c_0=\int_0^\infty c(\lambda)e^{-\lambda}d\lambda
                       =\log 2-\tfrac12 .
$$
于是
$$
     \boxed{\quad L=\|d\|^2-4c_0\Re\langle d,b_t\rangle
                       -4\Re\int_0^\infty c(\lambda)
                                      \langle d,h_t(\lambda)\rangle d\lambda .
            \quad}                                                 \tag{3}
$$
含 $b_t$ 的配对按[角中心截断 (4)–(6)](hardy.md#与局部角向量的配对)计算。$\|c\|_{L^2}^2=1/2$ 由一次分部给出。

混合接触给 $2B=\int\Re\langle Z_X,\Lambda_X^2 Z_{1,X}\rangle dm$。仍用同一两行分解，取 $\Gamma(2)=1$，
$$
        \frac B{\sigma^2}
           =\|d\|^2-\tfrac12\Re\langle d,b_t+H_t(2)\rangle .
                                                                    \tag{4}
$$
确实 $\lambda Z_{1,t}/\sigma=(1+\lambda)e^{-\lambda}d-\lambda e^{-\lambda}b_t-\lambda h_t(\lambda)$，另一行与 $d$ 正交。这里 $Z_{1,t}$ 表 $Z_1$ 的横反射偶分量。

## 与单枚幂波比较

设 $\zeta=1/2+i\xi$，记 $K_j(s)=\|\mathcal E_j(s)\|^2$ 为[真实差核 (2)](hardy.md#结论)的对角。由[边界乘子 (3)–(4)](boundary.md#先取得可积性)，
$$
        K_j(s)=\min_{a\in\mathcal N}
              \int_\mathbb R\frac{\|H_j(\zeta)-a\|^2}{|s-\zeta|^2}
                                            \frac{d\xi}{2\pi},
                      \qquad a_{\min}=H_j(s).
                                                                    \tag{5}
$$
对固定 $s$，将分母与 $|2-\zeta|^2$ 比较，给 $K_j(s)\asymp_s K_j(2)$。在 $s=3/2+i y$ 的整条线上，上盖可取为 $C(1+y^2)K_j(2)$，对 $|y|\le1$ 有一致反向界。

对 $L$ 中每枚 $R$ 先换长度单位，得
$$
        \|\mathbf1_{\Lambda<R}V_j g_R\|^2
            = R\,\|\mathbf1_{\Lambda<1}
                        V_j[\mathbf1_{r>1}e^{-Rr}]\|^2 .
$$
这里取全中心，伸缩酉保留总范数。将 $R^{3/2}$ 乘换元后的波，按 $dR/R$ 做 Mellin 等距，得到
$$
        L=2\int_{\mathbb R}|\Gamma(3/2+i y)|^2
                  \sum_j K_j(3/2+i y)\,\frac{dy}{2\pi}
                              \asymp\sum_j K_j(2).
                                                                    \tag{6}
$$
具体可先在换元后乘[公共中心窗](center.md#公共的中心窗)的平方根。每个固定窗下 $V_j$ 对 $L^2(dr)$ 有界，见[边界乘子稿](boundary.md#从指数输入到整个乘子域)。故 Fourier 变换可移至输入，得到 $\Gamma(s)\mathbf1_{r>1}r^{-s}$，$s=3/2+i y$。然后用单调收敛去窗。最后比较用 (5) 与 Gamma 函数的指数衰减。

由 $h_j$ 与 $e^{-\lambda}$ 正交，且 $(1+\xi^2)|\Gamma(\zeta)|^2$ 有界，(5) 给
$$
    \sum_j\Big(\|h_j\|_2^2+\tfrac12\|H_j(2)\|^2\Big)
     =\sum_j\int |\Gamma(\zeta)|^2
               \|H_j(\zeta)-H_j(2)\|^2\frac{d\xi}{2\pi}
                      \le C L .
                                                                    \tag{7}
$$
将 (4) 代入 (3)，再用 (7) 有
$$
       L=(1-8c_0)\|d\|^2+8c_0 B/\sigma^2+O(\|d\|\sqrt L).
                                                                    \tag{8}
$$
位置二阶矩归一给 $B\le(\pi^2/4)\|d\|^2$，吸收最后一项得 $L\le C\|d\|^2$。以上常数均为绝对常数。

## 下界来自换轴波的普通范数

置 $D=\lambda\partial_\lambda$，$\mathcal B=D(D-1)-\lambda^2$。有
$$
                  \sum_j\|\mathcal B h_j\|^2\le C L .              \tag{9}
$$
由[标量右逆 (2)](../../20261211-ising-c4-08-even-spectrum/residue/inverse.md#结论)，这里两项都在普通二次空间。按 Mellin 等距，
$$
        \mathcal M(\mathcal B h_j)(\zeta)
          =\Gamma(\zeta+2)\big(H_j(\zeta)-H_j(\zeta+2)\big).
$$
包含 $H_j(\zeta)-H_j(2)$ 的部分由 (5) 及 Gamma 衰减控制。对另一半，由[边界 Poisson 式 (4)](boundary.md#先取得可积性)及 Cauchy，
$$
    \|H_j(\zeta+2)-H_j(2)\|^2\le C(1+\xi^2)K_j(2).
$$
这是把 $\zeta'=1/2+i\eta$ 上的 Poisson 权 $2/(\pi|\zeta+2-\zeta'|^2)$ 以 $C(1+\xi^2)/|2-\zeta'|^2$ 上盖。乘 $|\Gamma(\zeta+2)|^2$ 后可积，证明 (9)。

按右逆稿 (1)，$U=\mathscr R(1)N$ 满足
$$
              U/\sigma=c(\lambda)d+\tfrac12\mathcal B(h_t-h_w).
$$
故
$$
       B/\sigma^2\ \ge\ \|U/\sigma\|^2
                   \ \ge\ \tfrac12\|d\|^2-C\|d\|\sqrt L .           \tag{10}
$$
第一步用 $\|U\|^2=\|N\|^2\le B$，来自伸缩平均下的两个条件独立位置之差。合并 (8) 与 (10)，
$$
             L+C'\|d\|\sqrt L
                       \ge (1-4c_0)\|d\|^2
                       =(3-4\log2)\|d\|^2 .
$$
系数严格正，故 $L\ge c\|d\|^2$。这和 (5)–(6) 即得 (1)。

**范围。** 比较式用两份偏振之和。它排除真迹非零时两行在同一枚幂输入上的短端响应同时任意小，未将响应在两个偏振间分摊，也没有证明这些短端响应为零。
