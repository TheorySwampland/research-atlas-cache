# 共振的平板频集少需一幂

ising-04，Lacia。题定三维最近邻单位耦合、精确临界、零场、无限体积自由态。沿用 [薄球壳判别](detection.md)、[原格判据](mesh.md)、[同一耦合](nested.md) 和 [联合熵 (1)](joint.md) 的候选上游。本页改用一维带心精确相加的平板，使最佳积分亏损的识别幂降低一。不要求切线已有尺度律。

## 结论

在 $p=(p_1,p_2,p_3)$ 中取 $I=[5/4,7/4]$，对 $\mathbf h\in I^N$ 定义
$$
   E(\mathbf h,\epsilon)=\{p: |p_1|,|p_2|<1,\quad
                   \min_i\big||p_3|-h_i\big|<\epsilon\},
            \qquad 0<\epsilon<1/8 .
$$
在一个稍大的正紧频环中取 [积分亏损](detection.md#半径表) $l$，采用真实边际下同时平移不变的耦合，允许每张表分别优化。置
$$
    J_N(X,Y;\epsilon)=\sup_{\mathbf h\in I^N}
                                l(X,Y;E(\mathbf h,\epsilon)).
$$
上确界可只取有理数表。则对任意固定 $N$，有 $\delta>0$ 与 $C$ 使任意两条实际切线满足
$$
             \boxed{\qquad
                J_N(X,Y;\epsilon)\le C\epsilon^{2+\delta}.
                    \qquad}                                       \tag{1}
$$
若白化磁矩在某个偶数阶 $4\le n\le N$ 的正则区不等，则有某个 $c_{X,Y,n}>0$ 使充分小 $\epsilon$ 满足
$$
             \boxed{\qquad
                J_N(X,Y;\epsilon)\ge c_{X,Y,n}\epsilon^{n-1}.
                    \qquad}                                       \tag{2}
$$
对实际原格，按 [原格判据](mesh.md) 的格点、偏移、探针和频带单位定义 $J_N(P,Q;\epsilon)$。令 $N_0$ 为该稿的同一有限偶数，依赖 t16w 有限速度及 07 消漂链。对任意固定 $N\ge N_0$，
$$
     \boxed{\qquad
       \mathrm C\quad\Longleftrightarrow\quad
         \liminf_{\epsilon\downarrow0}\epsilon^{1-N}
             \limsup_{j\to\infty}\sum_{k\in\{2,3\}}
                         J_N(2^j,k2^j;\epsilon)=0 .
            \qquad}                                                \tag{3}
$$
原格的内层上极限已由 (1) 控制为 $O(\epsilon^{2+\delta})$，这里只得到一个小正 $\delta$，可取小于一。仍未达到 (3)。

## 共振带心的下界

若 $\Delta=H_X^{(n)}-H_Y^{(n)}$ 在 $\mathcal O_n$ 不恒零，则可选总和为零的构形 $p_i$，使 $|p_{i,1}|,|p_{i,2}|<1$，$|p_{i,3}|\in I^\circ$，$\Delta\ne0$，且 $\Delta$ 在各槽的小邻域内定号、模有正下界。这是因为一半第三分量在 $3/2$ 附近，另一半在 $-3/2$ 附近时，允许的总和超平面内有非空开集。用正则区满测及实解析性即可。

把前 $n$ 个带心取为 $|p_{i,3}|$，其余任取。在每个槽用动量窗，横向为固定小邻域指示，第三分量为距 $p_{i,3}$ 小于 $\epsilon$ 的区间指示。各窗的白化磁读数任一固定阶范数至多 $C\sqrt\epsilon$。但 $n$ 阶矩的差有 $c\epsilon^{n-1}$ 下界，因为只须把前 $n-1$ 个第三分量限在半宽 $\epsilon/n$ 内，末槽第三分量自动满足条件。横向同理保留一块固定体积的域。用 [薄壳稿 (2)](detection.md) 的密度积分解释即可。

在任一平稳耦合中，若积分亏损为 $L$，逐槽替换该矩的代价至多为 $C\sqrt L\epsilon^{(n-1)/2}$。比较得到 $L\ge c\epsilon^{n-1}$，故有 (2)。带心可随 $\epsilon$ 用有理数逼近，因为频集对称差体积对带心变化有统一 Lipschitz 界。这个界还使 [原格连续传递 (1)](mesh.md) 在固定 $\epsilon$ 时对带心表一致。因此该稿 (5) 的论证将 (2) 直接转为 (3)。这里使用的是**上确界**，球壳稿的独立半径平均不能直接给出这个幂。

## 条件平方量的平板版本

写 $d^Z,d$ 为 [条件谱稿](trace.md) 的两个平方量，取本页的 $E$，用 [熵稿 (2) 后](entropy.md) 的第一份加噪均值作第二次报告。要证
$$
    d^Z\le C\Lambda^K \epsilon^{2+\kappa},
     \qquad
    \int_0^\infty(1+t)^3 d^Z\,dt\le C\epsilon^{2+\delta}              \tag{4}
$$
对某些 $\kappa,\delta>0$ 成立。先取中心化行积的任一 Fourier 系数 $\xi_\lambda$，按 [预测稿 (5)](predict.md) 的符号。$E-E$ 包含在固定个数长方体的并 $D$ 中，横向有界，第三分量宽度至多 $C\epsilon$。对相应的条件谱测度，声称
$$
     \int_D S_\lambda^Z\,dp_*
           \le C\Lambda^K\langle\lambda\rangle^{-2b_0}
                                    \epsilon^{1+\kappa},\quad b_0>6.
                                                                    \tag{5}
$$

为证明，取 [局部目标稿末节](local.md#适用的平滑局部行积) 的截断和平滑。选定 $\phi$ 使 $|\widehat\phi|$ 在整个 $D$ 所在的固定频率盒上有正下界。将 $\phi*\xi_\lambda$ 换成半宽 $R$ 的局部版本，概率二次误差对任何 $j$ 至多为 $C_j\Lambda^{K_j}\langle\lambda\rangle^{-b_0}R^{-j}$，由 [局部行逼近](../intertwine/mix.md) 及同样带权的证明。若 $R$ 尚未超过单位观测长度的固定倍，可用零作近似，此段由增大 $K_j$ 支付。对局部版本的实、虚部分别用 [联合熵 (1)](joint.md)，得
$$
      \int_D S_\lambda^Z\,dp_*
            \le C_j\Lambda^{K_j}\langle\lambda\rangle^{-2b_0}
                           (R^K\epsilon^{1+\kappa'}+R^{-2j}).
$$
这里用条件投影对任意平移谱带的收缩性，$K$ 不依赖 $j$，$\kappa'>0$。取 $R=\epsilon^{-\theta}$，先令 $\theta K<\kappa'/2$，再令 $2j\theta>1+\kappa'$，即得 (5)。

由 [条件谱 (2)](trace.md)，每个单系数的平方代价至多为 (5) 乘 $m(E)\le C\epsilon$，因为交集在 $D$ 外为空。按平方根求和得 (4) 第一式。这一步没有使用球壳的交叠几何。

## 两端的可积性

[行积稿的全精度估计](gram.md) 在平板上可改写为
$$
    d\le C (1+t)^{-4}\epsilon^2
             \begin{cases}
               t^{-2}\rho^{-2+\eta},&0<t<1,\\
               t^{-4a/p_+},&t\ge1 ,
             \end{cases}                                           \tag{6}
$$
记号沿用该稿，$\rho=1+r_t$，$0<\eta<2-p_+$。给出几何上的变化。按 [条件谱 (5)–(6)](trace.md)，可先用谱密度的非负性把 $p,q$ 两个横向矩形指示各自上盖成一枚固定光滑紧支非负函数，第三分量指示保留。可扩大原紧频环以容纳支撑，因为第三分量离零有正距。只须对两个固定第三分量估计四个横向变量的积分。

在 [高频行 (7)](row.md) 的频环中，对固定第三坐标高度 $h$，在 $[h-1,h+1]$ 用一维 $H^1$ 点估计，再将其余两坐标除以 $P$，得到与 [高频行 (1)](row.md) 第二行相同的 $C P^{-5/2+\varepsilon}$，角积分改为固定有界横截面上的积分。这里 $h$ 是换算后的频率，$|h|\asymp P$，相应横截面原来大小为 $O(P)$。因此 [行积 (3)–(4)](gram.md) 中第一枚球面可改作固定横截面，第二枚动量经 $\rho^{-1}\partial_{q_i}$ 归一后还可连续求任意固定阶导数。导数的单点四次界仍用 [高频行 (1)](row.md) 的各阶版本，那里保留旋转不变性。分母导数以同阶或更低的行二次范数及 [行积 (1)](gram.md) 的 $b_t$ 下界控制。

对 $q$ 的横向作四次分部积分，记 $u_\perp=(u_1,u_2)$。所得空间积分的绝对值上界包括因子
$$
     \int (1+|u|/\rho)^{-4a}(1+|u_\perp|/\rho)^{-4}du
                                    \le C\rho^3.
$$
若 $t\ge1$，把第一项保留为 $(1+|u|/r_t)^{-4a}$，第二项用 $C(1+|u_\perp|)^{-4}$，积分至多 $C r_t^{4a}$。这由 $|u|^{-4a}$ 在三维原点可积、沿一轴在无穷端可积得到。固定第三分量的估计再分别乘两份第三分量长度 $O(\epsilon)$，即为 (6)，其余换算与 [熵稿 (5)](entropy.md) 相同。

用 (6) 控制两端，以 (4) 第一式控制中间时间，再按 [熵稿 (5)](entropy.md) 的方法取一致正幂，得 (4) 第二式。最后用 [格胞与条件分位数 (3)–(5)](nested.md) 对每个 $E$ 单独操作，即得一条实际磁切线与白场间积分亏损至多 $C\epsilon^{2+\delta}$。这一步无需旋转平均，最后沿白场拼接两层即得 (1)。

**限制。** (1) 的幂改进另依赖 [局部鞅](local.md)、[联合熵](joint.md) 两稿。只用 (6) 和 (2) 的下界时分别可得未改进的 $O(\epsilon^2)$ 与完整判据 (3)，均不要求这两稿的联合熵步骤。
