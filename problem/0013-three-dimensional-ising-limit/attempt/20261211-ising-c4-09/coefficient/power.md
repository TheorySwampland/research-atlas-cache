# 单个非偶阶的倒根幂和决定全律

采用 [对数积分稿](entropy.md) 的候选输入，包括 [t13s 局部磁端与全律恢复 (2)–(5)](../../20261211-tangent-uniqueness/transport/charge.md)、[t13w 两窗三次式 (2)](../../20261211-scale-rigidity/response/cubic.md) 和 [严格亚二次增长 (5)](../../20261211-tangent-uniqueness/field/rayleigh.md)。不要求尺度协变或二点同律。取实数
$$
                  p>4/3,\qquad p\notin\{2,4,6,\ldots\}.
$$
对非零非负光滑紧支窗 $f$，令 $r_j(X,f)>0$ 为 $\mathbb E e^{\mathrm i t X(f)}$ 全部正根，按重数排列。定义
$$
                   S_{p,X}(f)=\sum_{j\ge1} r_j(X,f)^{-p}.
$$

## 结论

若两枚实际切线 $X,Y$ 满足 $S_{p,Y}(f)=c\,S_{p,X}(f)$ 对所有上述窗成立，$c>0$ 固定，则
$$
                            Y\ \overset{\rm law}=\ c^{1/p} X.       \tag{1}
$$
因此对任一固定参考概率窗 $f_0$，记 $S_{p,R}$ 由原格未定标的格胞权 $\mu_R^f$ 形成。则
$$
 \boxed{\quad
  \text{Comparator C}\quad\Longleftrightarrow\quad
       \lim_{R\to\infty} S_{p,R}(f)/S_{p,R}(f_0)
           \ \text{存在，对每一非负光滑紧支概率窗 }f .
 \quad}                                                            \tag{2}
$$
例如可单取 $p=3$。此时 [非整数阶稿](fraction.md#正窗上四阶以内的凸性) 给出幂和及其一次齐次规范的凸性。本文不证明 (2) 右边。$p=2$ 是二点，$p=4$ 是四阶累积量，一般偶整数的幂和正是单个有限阶累积量。本判据保留对这些指数的排除。

## 扣去原点的有限项

对一元实解析函数 $a$ 及实数 $\beta>0$，写
$$
       [a]_\beta(t)=a(t)-\sum_{0\le k<\beta} t^k[z^k]a(z).
$$
仅在 $[z^\beta]a(z)$ 无须考虑或为零时使用。令 $L_f(t)=\log\mathbb E e^{t X(f)}$。由 Lee–Yang 乘积，
$$
        \int_0^\infty [L_f]_p(t)\,\frac{dt}{t^{1+p}}
          =\frac{\pi}{p\sin(\pi p/2)}\, S_{p,X}(f).                \tag{3}
$$
事实上对每个根代入 $\log(1+t^2/r_j^2)$。设 $N=\lfloor p/2\rfloor$。减去前 $N$ 项后，导数在 $r_j=1$ 时恰为 $2(-1)^N t^{2N+1}/(1+t^2)$。分部积分两端边界均消失，积分为右边所示系数。各扣除后的单根项同号，所以可用 Tonelli。原格和实际切线都具有所需的归一增长界，乘积无二次指数因子。

固定正窗 $g$，记 $m_g(t f)$ 为 $t f$ 实倾斜下 $X(g)$ 的均值。按 $f$ 在 $g$ 方向作右导数，令 $\alpha=p-1>0$。则
$$
   \frac{\pi}{p\sin(\pi p/2)}D_g S_{p,X}(f)
           =\int_0^\infty [t\mapsto m_g(t f)]_\alpha(t)
                                             \,\frac{dt}{t^{1+\alpha}} .
                                                                    \tag{4}
$$
小强度的共同圆盘 Taylor 控制来自指数矩。大强度时 $m_g(t(f+s g))=O((1+t)^{1/3})$ 对 $0\le s\le1$ 一致，由凸性用长 $t$ 的割线及亚二次上盖得到；$\alpha>1/3$。扣项的次数均严格小于 $\alpha$，故交换合法。

对 (2) 的格上传递也可直接用 (3)。固定探针单位 $X_R$ 的压力在大强度有共同 $C_f t^{4/3}$ 上盖，小强度有共同解析半径和有限阶余项上盖。因此沿给出 $X$ 的格列，$S_{p,X_R}(f)\to S_{p,X}(f)$。整窗乘正常数使幂和乘该常数的 $p$ 次方，公因子在比值中消失。由首根存在，分母的归一极限严格正。故 (1) 一旦证明，(2) 就由紧性、矩传递与单位换算得到。

## 第一枚远移窗

令 $g$ 为一枚概率窗，$g_y=\tau_y g$，$y=L e_1$。定义
$$
 W_{\alpha,X}(f)=
        \int_0^\infty [q_f]_\alpha(t)\,\frac{dt}{t^{1+\alpha}},
                     \qquad q_f(t)=Q_X(t f).
$$
它有限且非零。事实上由 [离散谱表示](kernel.md#带权零点)，
$$
             q_f(t)=\sum_j \frac{w_j t}{1+\lambda_j t^2},
        \qquad w_j>0,\quad \lambda_j=r_j^{-2}>0,\quad
                         \sum_j w_j=\int f .
$$
记 $N$ 为小于 $\alpha$ 的正奇数个数，与上文 $N$ 一致。每项扣去前 $N$ 个奇次项后余项为 $(-1)^N w_j\lambda_j^N t^{2N+1}/(1+\lambda_j t^2)$，同号非零。原点附近 $2N+1>\alpha$，无穷远 $q_f$ 有界。

由 [磁端逼近 (2)–(3)](../../20261211-tangent-uniqueness/transport/charge.md)，有
$$
      \lim_{L\to\infty}
       \frac{\pi\,D_{g_y} S_{p,X}(f)}
            {p\sin(\pi p/2)\,K_X(y)}
                         = W_{\alpha,X}(f).                        \tag{5}
$$
具体地，对每个固定实 $t$，取归一为均值一的指数权，$m_{g_y}(tf)/K_X(y)\to q_f(t)$，因远场平均二点与 $K_X(y)$ 之比趋于一。上述逼近误差只乘该读数的绝对一阶矩，故这一比在所有 $t\ge0$ 上一致有界。在固定小复圆盘内，指数权归一分母一致离零，绝对一阶矩仍有共同上盖，同理可得圆盘上的局部一致收敛和共同上盖。用 Cauchy 估计控制被扣系数和小强度余项，即可在 (4) 取极限。

若 $S_{p,Y}=c S_{p,X}$，先用任一非零 $f$ 的 (5)，由 $W_{\alpha,X}, W_{\alpha,Y}$ 同号非零，知 $K_Y(y)/K_X(y)$ 有正有限极限。再用于全部 $f$，得
$$
                         W_{\alpha,Y}=d W_{\alpha,X},\qquad d>0 .   \tag{6}
$$

## 第二枚远移窗

对两窗 $f,g$，定义
$$
 B_{\alpha,X}(f,g)=\int_0^\infty
    [q_f q_g(q_f+q_g)]_\alpha(t)\,\frac{dt}{t^{1+\alpha}}.
$$
由 [对数积分稿远隔两窗的证明](entropy.md#远隔两窗)，
$$
 \lim_{L\to\infty}
    \frac{W_{\alpha,X}(f)+W_{\alpha,X}(g)
                    -W_{\alpha,X}(f+\tau_y g)}{K_X(y)}
                         = B_{\alpha,X}(f,g).                      \tag{7}
$$
核对与该稿的区别。在 $t\ge1$，三次式误差除 $K_X(y)$ 后有统一上盖。在 $t$ 的共同小复圆盘，除 $K_X(y)$ 后仍有统一上盖且点态收敛至主项，因此扣去所需的固定个 Taylor 项后，除 $K_X(y)$ 的余差在近零段由 $C t^{2N+1}$ 上盖。大强度再给扣项加上各自的共同系数上盖即可。所有被扣项为不超过 $2N-1<\alpha$ 的奇次幂。$N=0$ 时无须扣项。这验证了支配收敛。由 (6)、(7) 和已得的二点比极限，
$$
                          B_{\alpha,Y}=d_* B_{\alpha,X}
                                    \qquad(d_*>0).
$$

以 $f+\tau_z g$ 作 $B$ 的第一槽，减去 $f,g$ 各占第一槽的两项，再送 $|z|\to\infty$。磁荷在实正轴上收敛到两项之和，GHS 给共同有界上盖。共同小复圆盘上的磁荷加法与上盖仍由多盒式的绝对一阶矩版本得到。故同样可传被扣项和余项。与 [对数积分稿的极化](entropy.md#极化与双-fourier-变换) 一样，得到
$$
 T_{\alpha,Y}=d_* T_{\alpha,X},\qquad
 T_{\alpha,X}(f,g,k)=
      \int_0^\infty [q_f q_g q_k]_\alpha(t)\,\frac{dt}{t^{1+\alpha}}.
                                                                    \tag{8}
$$

## 消去扣项并恢复原磁荷

设 $Dq(t)=q(2t)$，定义有限差分
$$
      \mathcal D=\prod_{j=0}^{N-1}(D-2^{2j+1}I),\qquad
                     b_f=(-1)^N\mathcal D q_f .
$$
空乘积为恒等。对 (8) 中三窗的振幅分别施以同一差分。它沿每个槽消去所有小于 $\alpha$ 的正奇次幂。因此所有扣项均消失，所得等式为
$$
       \int_0^\infty b_{Y,f}(t)b_{Y,g}(t)b_{Y,k}(t)
                           \,\frac{dt}{t^{1+\alpha}}
        =
       d_*\int_0^\infty b_{X,f}(t)b_{X,g}(t)b_{X,k}(t)
                           \,\frac{dt}{t^{1+\alpha}} .             \tag{9}
$$
每个 $b_f$ 在无穷远有界，在零附近为 $O(t^{2N+1})$，还在 $t>0$ 严格为正。最后一点由单个谱项验证。存在 $C_N>0$ 使
$$
  (-1)^N\mathcal D\frac{t}{1+\lambda t^2}
    =\frac{C_N \lambda^N t^{2N+1}}
            {\prod_{l=0}^N(1+4^l\lambda t^2)} .
$$
从 $C_0=1$ 出发再作一次差分，$C_{N+1}=2^{2N+1}(4^{N+1}-1) C_N$。故对正谱求和即可。

令 $a_f(s)=e^{-\alpha s/3} b_f(e^s)$。这是严格正、两端指数衰减的连续函数。振幅乘 $e^u$ 后 $a_f(s)$ 变为 $e^{\alpha u/3}a_f(s+u)$。按 [双 Fourier 恢复 (8)](entropy.md#极化与双-fourier-变换)，(9) 给同一实数 $a$ 满足
$$
              b_{Y,f}(t)=d_*^{1/3}\exp(-\alpha a/3)\,
                                     b_{X,f}(\exp(a)t).
$$
上式中的 $d_*^{1/3}$ 是 (8) 的比例常数的立方根。差分 $\mathcal D$ 在有界函数上单射，因为每个因子 $D-\lambda I$ 的 $\lambda>1$，若 $q(2t)=\lambda q(t)$，则迭代并用有界性即得 $q=0$。因此同一公式适用于 $q_{Y,f}$ 和 $q_{X,f}$。比较原点一次项可知
$$
                Q_Y(t f)=\exp(-a)\,Q_X(\exp(a)t f)
                                            \quad(t\ge0).
$$
由 [磁荷恢复](../../20261211-tangent-uniqueness/transport/charge.md) 得 $Y$ 与 $\exp(a)X$ 同律，代回幂和知 $\exp(pa)=c$，得到 (1)。

## 为什么排除偶整数

在 $p=2n$，(3) 的 Mellin 核正好遇到零点处的 $2n$ 次 Taylor 项，积分在此处对数发散。该幂和本身只读一个 Taylor 系数，不能从它直接得到扣去此项后的有限部分。因此 (2) 没有覆盖这个指数。
