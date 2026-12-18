# 沿固定弧的分离 Ward 归纳

取[单腿稿](rigidity-flux.md)的记号。$q(t)$ 是 $Tq=q\bmod t^{n+1}$ 的一条有限阶弧，以 $q_*$ 为常数项。标记、读出、核都按这条弧取到 $t^n$。记所有标记都在翻号偶、立方不变能量三空间 $E$ 时的连续分离核为 $K_m$。本页在[一参数响应](rigidity-arc.md)、[远部求积](rigidity-far.md)和所引用的图表、基点球面与低能条件下证明

$$
                       \mathscr W_m(Y,D)K_m=0\pmod {t^{n+1}}         \tag{1}
$$

对每个 $m\ge2$ 与每个欧氏共形生成元 $Y$。$\mathscr W_m$ 见[单腿稿 (1)](rigidity-flux.md)。只作**一次**参数微分，此后的一切等式到 $t^{n-1}$ 为止。所有估计是有限多个实或复系数的普通估计。

## 归纳假定与去掉小球的积分

假设对一切 $m$ 已有 (1) 模 $t^n$。$n=1$ 的起点由[基点初级变换律](rigidity-primary.md)给出。令 $w=LV$，$V$ 是参数速度的中心化密度，由[一参数稿 (1)](rigidity-arc.md)有 $D w=0$。取同一光滑径向截断 $\chi$，$\epsilon=B^{-j}$，$j$ 为正整数。记

$$
 \begin{aligned}
 h_\epsilon(z)&=1-\sum_i\chi((z-x_i)/\epsilon),\\
 I_{\epsilon,e}(\mathbf x)[\mathbf v,u]
    &=\int_{\mathbb R^3} h_\epsilon(z)
          K_{3,\ldots,3,e}(\mathbf x,z)[\mathbf v,u]\,d^3z,\\
                     I_\epsilon&=I_{\epsilon,3}[\cdot,w].
 \end{aligned}
$$

最后一槽只取翻号偶、$e\ge3$。由[远部估计 (2)](rigidity-far.md)无穷远绝对收敛。外点总在分离紧集内，取 $\epsilon$ 小到各小球支撑互离。

按[短距式 (6)](rigidity-profile.md)，$I_{\epsilon,e}$ 在 $\epsilon\to0$ 时是下列量之和，余项为局部一致的 $o(1)$。

* 一份与 $\epsilon$ 无关的常数项，允许依赖 $\mathbf x$ 和各槽。
* 对有限个 $f<e$，有 $\epsilon^{f-e}$ 乘 $\log\epsilon$ 的有限次多项式。
* 一份 $\log\epsilon$ 的有限次多项式，来自 $f=e$。

确实，对最后一点和第 $i$ 点用短距式，$f$ 项在半径 $r$ 的体积积分中含 $r^{f-e}\,d\log r$ 乘离散伸缩留下的有界次对数因子。将 $r$ 分成倍率 $B$ 的环带，每一完整环带是几何幂乘环带编号的多项式，按等比求和及其导数得到上述形式。随 $\epsilon$ 移动的光滑截断层只有固定个环带，因 $\epsilon=B^{-j}$，也有相同形式。$f>e$ 及足够高次余项可积。所有多项式的次数对每个固定的能级表和参数阶数有共同有限上界。

对 $I_\epsilon$，可将最后的多项式连同一项常数精确写为

$$
 I_\epsilon=I_{\rm ren}
       +\sum_{f<3}\epsilon^{f-3}p_f(\log\epsilon)
       -\sum_i K_m\circ_i J_\chi(\log\epsilon)+o(1).                \tag{2}
$$

这里 $J_\chi$ 是[单腿稿 (4)](rigidity-flux.md)，$I_{\rm ren}$ 由此等式确定。因为 $f=3$ 的球面平均由该稿 (3) 给出，外侧保留部分的积分恰是减去 $J_\chi(\log\epsilon)$ 再加与截断半径无关的一项。$E$ 中两标记的次序可由平移及乘积的交换来选，始终把原标记置在零、额外的 $w$ 置在移动点。此处不需要假设 $f<3$ 的每条通道消失。

## 从格点微分得到有限部分

证明以下单次响应公式

$$
                  \boxed{\quad
             \partial_t K_m= I_{\rm ren}+\sum_i K_m\circ_i\Gamma .
                         \quad}                                    \tag{3}
$$

先取全部 $x_i$ 在 $B$ 进网格并内，即各坐标属于 $\mathbb Z[1/B]$。令 $H=B^k$ 足够大，$H x_i$ 整格。对[分离核 (4)](rigidity-profile.md)的归一格点式求参数微分。有限个系数逐个收敛且在固定分离处余项任意幂下降，故左端就是 $\partial_t K_m+o(1)$。对格点期望用[全空间响应 (5)](rigidity-arc.md)，同时微分每一标记 $M C^{-k}$。以一个格单位半径 $R=B^l\asymp H^\beta$，$0<\beta<1$，将插入和分成外部权 $h_\epsilon$ 和每个内球的 $\chi$，其中 $\epsilon=R/H$。$\beta$ 在内球估计后选定。

### 每个内球

对第 $i$ 点，合并其标记微分及该球的插入和。移回中心后得到单份读数

$$
            J_{i,k,R}=(\nabla_R M)C^{-k}+M\,\partial_t(C^{-k}) .
$$

这是[一参数稿 (6)](rigidity-arc.md)的 $\nabla_R$。用[低能截取 (1)](rigidity-profile.md)在半宽 $cH$ 的盒重抽这份读数，外标记先截在各自半宽 $cH$ 内，$c>0$ 取足够小。将 $J_{i,k,R}$ 换成 $\sum_{f\le D_0} M_f L_f J_{i,k,R}$ 的总误差至多

$$
                   C H^{Q-N}(1+R)^{s_N} .
$$

此处 $Q$ 由原外标记数、$C^{-k}$ 及其微分的 $H^3$ 倍对数、$\ell$ 的半范数阶数决定，不随 $N$ 改变。$\nabla_R M$ 是 $O(R^3)$ 个固定位移成本至多为 $1+R$ 的固定次幂的读数之和。外标记截断尾可按任意大幂吸收。先取 $N>Q+2$ 并确定 $D_0,s_N$，再使 $\beta s_N<1$。将外部有限核换到连续式，误差按[分离核 (4)](rigidity-profile.md)为任意幂，仍可吸收所有格点规范。

能级 $f$ 的有效槽是 $C_f^k L_f J_{i,k,R}$。对 $f>3$，它至多是 $H^{3-f}$ 乘固定次对数和 $R$ 的固定幂。因这里能级有限，再缩小 $\beta>0$ 可让这些项趋零。对 $f=3$，槽在 $E$ 中，因截断径向，格点与标记都保持立方与翻号对称。由[单腿公式 (8)](rigidity-flux.md)，其值为

$$
                         \Gamma+J_\chi(\log\epsilon)+o(1).          \tag{4}
$$

对 $f<3$，不要求这些内球项各自趋零或有界。只记录它们都是 $H^{3-f}$ 乘 $k$ 的有限次多项式，系数可依赖 $R$，因为 $\nabla_R M$ 在这一表示中不再依赖 $H$。

### 外部

以已经固定的 $\beta$ 使用[远部求积 (6)](rigidity-far.md)，外部项为

$$
               \sum_{3\le e\le D_1}
                        H^3 I_{\epsilon,e}[\cdot,C_e^k L_e V]+o(1).
$$

这里 $D_1$ 可依赖 $\beta$，与前面的 $D_0$ 无需相同。$e=3$ 项恰是 $I_\epsilon$，因为 $C^k w=H^{-3}w$。它在 (2) 中的 $J_\chi$ 项与各 (4) 在同一外核上的贡献相消。$e>3$ 时，$H^3 C_e^k$ 为 $H^{3-e}$ 倍的有限次多项式，所以外积分的常数项与 $f=e$ 的对数项都趋零。对 $f<e$ 的幂项，所乘的幂正是

$$
                  H^{3-e}\epsilon^{f-e}=H^{3-f} R^{f-e}.
$$

$f\ge3$ 时即使再乘固定次对数也趋零。$f<3$ 时，与内球一样，将其记成 $H^{3-f}$ 乘 $k$ 的多项式，系数允许依赖 $R$。

### 共同半径的有限差分

现在只剩有限多个形如 $B^{(3-f)k}Q_f(k;R)$ 的项，其中 $f<3$，多项式次数有一个共同上界 $s$。取多项式

$$
           P(X)=\prod_{f<3}
                 \left(\frac{X-B^{3-f}}{1-B^{3-f}}\right)^{s+1}
                     =\sum_{j=0}^{J}c_j X^j.
$$

对 $k,k+1,\ldots,k+J$ 的格点式都用**同一个** $R=B^{\lfloor\beta k\rfloor}$，仍有 $R\asymp (B^{k+j})^\beta$。于是所有 $Q_f$ 在这些式中确实用同一组关于 $R$ 的系数。用 $c_j$ 加权求和，移位多项式消去上述各项，常数保留因 $P(1)=1$。有限个 $o(1)$ 仍趋零，得到 (3)。$\partial_t K_m$、$K_m$ 连续，(2) 的 $I_{\rm ren}$ 也连续，可由同一有限差分应用于去掉对数后的 (2) 取局部一致极限。因此 (3) 对所有分离位置成立。

## 微分 Ward 式

先在外点变量的分布意义下对 $I_\epsilon$ 用 $\mathscr W_m(Y,D)$。由低一阶的 $(m+1)$ 点 Ward 式及 $D w=0$，对积分变量作分部积分，得到

$$
       \mathscr W_m I_\epsilon
         =-\sum_i\int \big(Y(z)-Y(x_i)\big)\cdot
                 \nabla_z\chi((z-x_i)/\epsilon)\,
                          K_{m+1}(\mathbf x,z)[\cdot,w]\,d^3z .     \tag{5}
$$

这里 $\nabla_z$ 包括 $1/\epsilon$。可先加大球截断再送到无穷，按[远部 (2)](rigidity-far.md)球面通量消失。分布解释避免对无穷远尾或 $o(1)$ 余项逐点求导。

在 $z=x_i+s$ 处，$Y(z)-Y(x_i)$ 的一次项为 $\lambda_i s$ 加反对称矩阵乘 $s$。后者与径向梯度内积为零。其余只有二次项。在 (5) 中用[短距式 (6)](rigidity-profile.md)。一次项中 $f<3$ 的贡献是 $\epsilon^{f-3}$ 乘关于 $\log\epsilon$ 的多项式，$f>3$ 的贡献趋零，$f=3$ 给

$$
                   \sum_i\lambda_i K_m\circ_i J_\chi'(\log\epsilon).
$$

这由[单腿稿 (3)–(4)](rigidity-flux.md)或对 $\chi(r/\epsilon)$ 取 $\log\epsilon$ 导数直接得到。二次项中 $f>2$ 的贡献趋零，$f\le2$ 的部分对球面反演中心 $s\mapsto-s$ 为奇，积分严格为零。确实，低能条件使翻号偶、$f\le2$ 的态没有空间反演奇部分，故相应短距系数为偶，二次速度为偶而径向梯度为奇。

对一枚与位置无关的矩阵 $A$，由低一阶 (1) 有

$$
                  \mathscr W_m(K_m\circ_i A)
                              =\lambda_i K_m\circ_i[D,A].
$$

把 (2) 左侧加上 $\sum_i K_m\circ_i J_\chi$ 再取有限部分。由 (5)、[单腿稿 (5)](rigidity-flux.md)的 $J_\chi'+[D,J_\chi]=S$，得到

$$
                  \mathscr W_m I_{\rm ren}
                                  =\sum_i\lambda_i K_m\circ_i S .
$$

有限部分可按 $\epsilon=B^{-j}$ 对 $j$ 取与前面相同类型的归一移位多项式，只需消去两侧全部低能指数。它不依赖外点位置，故与分布微分交换。于是对 (3) 用 $\mathscr W_m$ 得

$$
 \mathscr W_m(\partial_t K_m)
      =\sum_i\lambda_i K_m\circ_i(S+[D,\Gamma])
      =\sum_i\lambda_i K_m\circ_i\dot D .
$$

末步是[单腿稿 (7)](rigidity-flux.md)。所以 $\partial_t(\mathscr W_m K_m)=0\bmod t^n$，由基点 (1) 得到模 $t^{n+1}$ 的 (1)。这一步对所有 $m$ 同时归纳，只在低一阶使用更多槽的公式。各核本身在分离处光滑，分布等式也是逐点等式。

特别对任一所考察的有限阶弧，$H=K_2(0,p)$ 对 $|p|=1$ 满足 $HD=D^{\mathsf T}H$ 至该弧的全部阶，故 $H (B^3 C)=(B^3 C)^{\mathsf T}H$。此处只在一参数弧上得到矩阵对称性。一般有限环没有沿参数的同类微分，不能据此直接断言[固定环 (3)](rigidity-jet.md)在所有环中成立。
