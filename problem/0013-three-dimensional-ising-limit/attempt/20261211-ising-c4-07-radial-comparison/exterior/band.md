# 任意有号低谱段的逐记录局部上盖

Lacia，ising-07。采用[冻结片内的源 (2)](poisson.md)、[原格极端表及真面夹逼 (3)–(4)](sandwich.md)、[整面热流 (1)](ultracontract.md)、t16v [跨切线紧性 (1)](../../20261211-tangent-uniqueness/harnack/rotation/compact.md)及各自候选输入。固定题定三维原格，$X$ 为任意实际切线，$B=A+Q$ 为长度一的二次时钟，$g=g_X$。以下不假设首态传递或推进方程。

## 结论

令 $P_E=\mathbf1_{(0,E]}(B)$。对任意 $E<\infty$、$\varepsilon>0$，一致于实际切线、实向量 $u=P_E u$ 及 $R\ge1$，
$$
    \boxed{\qquad
        E_X\operatorname{osc}_{R} u
                     \le C_{E,\varepsilon}R^{-1+\varepsilon}g(R)\|u\|_2 .
           \qquad}                                                  \tag{1}
$$
左侧是给出半宽 $R$ 的中心真面方片后条件本质上确界与下确界之差的均值。$u$ 无需递增、单一本征或具有特定对称性。若用首态单重及递增，$\varepsilon=0$ 已由[单点上下界 (1)](sandwich.md)给出。对任一有限组给定的局部递增源，下文时间积分的估计亦可取 $\varepsilon=0$。

## 一段时间积分的局部性

设
$$
      F=f\big(\xi(\varphi_1),\ldots,\xi(\varphi_m)\big)
                    -E_X f\big(\xi(\varphi_1),\ldots,\xi(\varphi_m)\big),
$$
其中 $\varphi_i$ 是光滑非负紧支面窗，$f$ 有界、递增且 Lipschitz。记 $T_t=e^{-tB}$。则
$$
 \boxed{\quad
    E_X\operatorname{osc}_R\!\left(\int_I T_t F\,dt\right)
                 \le C_F R^{-1}g(R) \qquad(R\ge1)
         \quad}                                                     \tag{2}
$$
对任意区间 $I\subset[0,\infty)$ 成立，常数只依赖各窗及 $f$，与区间无关。窗的支撑设在半宽 $L$ 内，$L\ge1$。$R<8L$ 用平衡谱隙、上确界热流及有界输入。以下取 $R\ge8L$。

先对 $I=[0,\infty)$ 在原格证明。每单位 $n$ 个格距，以 $m=\lfloor Rn/4\rfloor$、$r=n/m$ 换到[反向积分稿](first.md)的时钟。原格算子满足
$$
        A_{m,r}=rB_n,\qquad
               B_n=\sum_i \frac{\gamma_* n}{2}(1+|i/n|^2)(I-E_i).
$$
用格磁窗 $\varphi_i$ 形成原格中心化输入 $F_n$。其支撑在 $Q_m$ 内。令 $u_n=B_n^{-1}F_n$。在[冻结片内的源 (2)](poisson.md)的证明中，取 $\sigma=0$，源换为 $rF_n$。只用该源递增、中心化、支撑在冻结片内。即得
$$
     E\,[u_n^{C,+}-u_n^{C,-}]
                     \le C_* r\,E[F_n\Xi_m]                         \tag{3}
$$
对 $Q_{4m}$ 外任意有限格站集 $C$ 成立。这里 $u_n^{C,\pm}$ 指保持其它记录不变把 $C$ 的符号全改成正或负，$\Xi_m$ 是[线性稿 (6)](first.md)的面积定标磁窗。格上可取任意充分大 $n$，$B_n$ 一致原格谱隙与[格面上确界 (3)](supremum.md)使 $u_n$ 有共同确定上界。

设 $M$ 为 $f$ 的 Lipschitz 常数，$\xi_n$ 表按 $1/(n^2g_n)$ 归一化的格面窗。因 $M\sum_i \xi_n(\varphi_i)-F_n$ 递增，FKG 给 $0\le E[F_n\Xi_m]\le M\sum_i E[\xi_n(\varphi_i)\Xi_m]$。在固定 $R$ 送格宽趋于无穷，右端上极限至多 $C_F g(R)$。确实 $\Xi_m$ 的极限是半径 $s=R/4$ 的面概率窗固定倍再除以 $g(s)$，对 $|x|_\infty\le L$，有
$$
           s^{-2}\int_{|y|_\infty\le C s}g(|x-y|)^2\,d^2y
                                      \le C' g(s)^2 ,
$$
由滑动幂 $\beta<1$。

一般 $I$ 时写 $u_{n,I}=\int_I e^{-tB_n}F_n\,dt$。$u_{n,I}$ 与 $u_n-u_{n,I}$ 同为递增函数，故左侧在 $u_n$ 换成 $u_{n,I}$ 后仍满足 (3)。无限时段由格上去常数谱隙及上确界热流通过。按[单点上下界稿](sandwich.md#原格上去掉缓冲)使 $C$ 穷尽整个底面外部，再取局部上、下界的共同弱极限，先固定 $I,R$。候选原格时钟强收敛和统一谱隙给积分像二次强收敛。由 $4m\le Rn$，两界可取为半宽 $R$ 的真面函数。故得 (2)。这一步未以积分的振幅代替振幅的积分，直接比较两份递增读数的有限改值。

## 统一的有限组局部测试

固定 $N<\infty$。存在有限份与上节同型的中心化递增源 $F_j$，其中按所在切线取中心，及 $c_N>0$，对所有实际切线
$$
         \sum_j |\langle F_j,w\rangle|^2
                        \ge c_N\|w\|^2\qquad(w=P_Nw).               \tag{4}
$$
可先取一列可数共同源，使其线性张成在每条切线的中心化空间稠密。具体用可数稠密的非负面窗和坐标上有限个 $[0,1]$ 值有理斜坡函数的乘积，其线性张成生成有限坐标上矩形的二次逼近。若无共同有限段和正下盖，可取变化切线上的单位向量，使前 $j$ 枚测试的配对平方和趋零。由实际切线紧性及 t16v [二次位置能量球强预紧 (1)](../../20261211-tangent-uniqueness/harnack/rotation/compact.md)，可取强收敛子列。每枚固定测试也是强收敛的，故单位极限与全部测试正交，矛盾。

于是对任意 $w=P_N w$ 可取 $F=\sum a_j F_j$，使
$$
                    P_N F=w,\qquad \sum |a_j|\le C_N\|w\|_2 .
$$
用映射 $(a_j)\mapsto\sum a_jP_N F_j$ 及其伴随的最小奇异值下盖即可。无需 $N$ 离谱有固定间隙。

## 去掉高谱误差

取 $N>E$ 及 $u=P_Eu$、$\|u\|=1$，$T\ge1$。上节中令
$$
                w=e^{TB}\frac{B}{1-e^{-B}}u .
$$
得相应 $F$ 的系数绝对值和至多 $C_{N,E}e^{ET}$。置 $W=\int_T^{T+1}T_tF\,dt$，则 $P_N W=u$。故由[上确界热流 (1)](ultracontract.md)，
$$
      \|W-u\|_\infty\le C_{N,E} e^{-(N-E)T}
$$
先留时间一由二次升至上确界，其余用 $N$ 以上的谱。由振幅次可加及 (2)，
$$
          E_X\operatorname{osc}_R u
          \le C_{N,E}\left(e^{ET}R^{-1}g(R)+e^{-(N-E)T}\right).
$$
取 $T=1+(1+\beta)\log R/N$，$N$ 大至 $(1+\beta)E/N<\varepsilon$。由 $g(R)\ge c R^{-\beta}$ 即得 (1)。特别这一步不必在变化切线上逐个分离窄谱线，也不需要谱计数随 $N$ 的明确速度。
