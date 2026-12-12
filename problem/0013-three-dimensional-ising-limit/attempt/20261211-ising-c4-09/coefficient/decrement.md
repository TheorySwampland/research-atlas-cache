# Jensen 单步差的主项与统一误差

沿用 [Jensen 多项式](jensen.md) 的记号。假定
$$
                  \log\mathbb E\exp(t X/\sqrt{S_2(X)})
                              \le C t^{4/3}\qquad(t>0).
$$
这只作为共同上盖，引用 [t13s 指数矩估计 (5)](../../20261211-tangent-uniqueness/field/rayleigh.md) 和固定窗方差下盖。以下常数只依赖 $C$。定义
$$
       \mathcal J(X)=\sum_{i\ne j}
                        \frac{p_i p_j}{\sqrt{p_i}+\sqrt{p_j}},
              \qquad p_i=r_i^{-2}/S_2(X).
$$
对零质量项取零，异序对各算一次，重根各占一项。

## 定理

有向下的有限矩逼近及其一次修正，
$$
 \boxed{\quad
 \begin{aligned}
          N^2(R_{N-1}-R_N)&=3\mathcal J(X)+O(N^{-1/4}),\\
          R_N&=R_\infty+\frac{3}{N}\mathcal J(X)+O(N^{-5/4}).
 \end{aligned}
 \quad}                                                            \tag{1}
$$
特别地 $2R_{2N}-R_N$ 以 $O(N^{-5/4})$ 的统一误差读取 $R_\infty$。在 [标量恢复判据 (2)](root.md#结论) 的候选输入下，对任意预定整数 $N(R)\to\infty$，
$$
 \boxed{\quad
    \text{Comparator C}\quad\Longleftrightarrow\quad
   N(R)^2\big[R_{N(R)-1}(X_R(f))-R_{N(R)}(X_R(f))\big]
            \text{ 对每枚正窗 } f \text{ 在 } R\to\infty\text{ 时收敛}.
 \quad}                                                            \tag{2}
$$
正窗指非负非零光滑紧支概率窗，$R$ 取正实数，$X_R$ 为题定原格场。无需预定场单位。证明没有给出 (2) 中的收敛。

## 正实轴上的迹

对任一概率向量 $a$ 定义
$$
     M_a(s)=\sum_j\frac{a_j}{s+a_j},
     \qquad
     T_a(s)=\sum_{i\ne j}\frac{a_i a_j}{(s+a_i)(s+a_j)}.
$$
令 $M=M_p$，$M_N=M_{p_N}$。按主序，$M_N\uparrow M$，因为 $x/(s+x)$ 凹且在固定 $s>0$ 时 Lipschitz。由实根分解及假设，
$$
      M(s)\le\min\left\{\frac1s,\log\mathbb E
                               e^{X/\sqrt{s S_2(X)}}\right\}
                  \le\min\{s^{-1},C s^{-2/3}\}.                     \tag{3}
$$
这里用 $x/(1+x)\le\log(1+x)$。有
$$
    \mathcal J(a)=\frac1\pi\int_0^\infty s^{1/2}T_a(s)\,ds
         =\frac1\pi\int_0^\infty s^{1/2}M_a(s)^2\,ds
                              -\frac12\sum a_j^{3/2}.                \tag{4}
$$
$\mathcal J(a)$ 表示用 $a$ 替代 $p$ 的同一和式。直接逐对积分，标量核为 $1/(\sqrt{a_i}+\sqrt{a_j})$。由 (3) 可积。特别地 $\mathcal J(p_N)\uparrow \mathcal J(p)$。

## 单步压缩的余项

先固定 $N\ge4$。写 $a=p_N$，$D=\operatorname{diag}(a)$，$v_j=\sqrt{a_j}$，$W=D-vv^T$，$\delta=2/(N-2)$，$A_t=D+t\delta W$。由 [压缩式](jensen.md#有限多项式和压缩)，$A_1$ 的谱是 $p_{N-1}$，$A_t\succeq(1-t)D$。令 $L_t=(sI+A_t)^{-1}$。当 $\delta M(s)\le1/2$ 时，有
$$
 (1+\delta)^{-1}L_0\ \preceq\ L_t\
                 \preceq\ (1-\delta M(s))^{-1} L_0.                 \tag{5}
$$
这是由于 $vv^T\preceq M_N(s)(sI+D)$ 和 $A_t\preceq(1+\delta)D$。对实对称 $W$，$\operatorname{tr}(L W L W)$ 随非负矩阵 $L$ 的 Loewner 序非减。确实沿非负增量 $E$ 的导数为 $2\operatorname{tr}(E W L W)\ge0$。因此在同一范围
$$
 \left|\operatorname{tr}(L_t W L_t W)-T_a(s)\right|
               \le C'\delta(1+M(s)) M(s)^2 .                       \tag{6}
$$
用到 $W$ 的零对角和 $W_{ij}^2=a_i a_j$ 对 $i\ne j$ 成立。

对 $t<1$ 由 [平方根微分](jensen.md#误差) 的积分式，
$$
  \frac{d^2}{dt^2}\operatorname{tr}A_t^{3/2}
       =\frac{3\delta^2}{2\pi}\int_0^\infty
                    s^{1/2}\operatorname{tr}(L_t W L_t W)\,ds .
$$
可先对 $A_t^{1/2}=\pi^{-1}\int A_t(A_t+sI)^{-1}s^{-1/2}ds$ 微分。$t=0$ 处一阶导数为零，按 $(1-t)dt$ 积分至端点。取 $s_N=(2 C\delta)^{3/2}$。当 $s\ge s_N$ 时 (6) 的右侧乘 $s^{1/2}$ 后积分，由 (3) 至多
$$
              C''\delta(1+s_N^{-1/2})=O(N^{-1/4}).
$$
只需在 $0<s<s_N$ 使用 $A_t\succeq(1-t)D$，它给
$$
   \operatorname{tr}(L_t W L_t W)
       \le (1-t)^{-2} M_N(s/(1-t))^2
       \le C^2(1-t)^{-2/3}s^{-4/3}.
$$
这个右侧与 $T_a(s)$ 对 $(1-t)s^{1/2}dt\,ds$ 的积分均为 $O(s_N^{1/6})=O(N^{-1/4})$。合并 (4) 得
$$
       \frac{R_{N-1}-R_N}{\delta^2}
                   =\frac34\mathcal J(p_N)+O(N^{-1/4}).            \tag{7}
$$

## 极限谱的替入

仍在 $\delta M(s)\le1/2$ 时，两次用预解式恒等式并取迹，线性项因 $W$ 对角为零消失，得到
$$
  0\le M_N(s)-M_{N-1}(s)
        =s\delta^2\operatorname{tr}(L_0 W L_1 W L_0)
        \le 2\delta^2 M(s)^2.
$$
最后用 (5) 和 $sL_0^2\preceq L_0$。对从 $N+1$ 开始的所有阶求和。若 $\delta M(s)>1/2$ 就用平凡上盖 $M(s)$。于是全局有
$$
         0\le M(s)-M_N(s)\le \min\{M(s), C' M(s)^2/N\}.
$$
依 (4) 估计 $\mathcal J(p)-\mathcal J(p_N)$。对角项之差是 $O(1/N)$，见 [Jensen 误差 (1)](jensen.md#定理)。积分在 $s_N$ 分开。小段用 $s^{1/2}M^2$，大段用 $2C's^{1/2}M^3/N$，总差为 $O(N^{-1/4})$。代入 (7) 即得 (1) 首行，对后续阶求和得第二行。

## 远隔同窗

当实际切线 $X$ 与 $X_R$ 沿子列对应时，$\mathcal J(X_R(f))\to\mathcal J(X(f))$。可由 (1) 的共同误差和各固定阶矩收敛给出。设两枚切线 $X,Y$ 的 $\mathcal J$ 对所有正窗相等。令 $g_y=f+\tau_y f$，无需保留概率质量，因为读数不随公共正倍数而变。当 $|y|\to\infty$，按 [远隔相加](root.md#传递与远隔相加)，$p(g_y)$ 趋于两份 $p(f)/2$ 的并。Hölder 给远移全程的指数矩增长上盖，方差以下用非负相关，故 (4) 可取极限。对每一个场都有
$$
        \lim_{|y|\to\infty}\mathcal J(X(g_y))
                 =\sqrt2\left(\mathcal J(X(f))
                                           +\tfrac14 R_\infty(X(f))\right).
$$
新出现的交叉对包括两份同名根。故两场的 $R_\infty$ 也相等。由 [零点熵稿 (2)](root.md#结论) 即得 (2) 的反向。正向由 (1) 和传递立即成立。
