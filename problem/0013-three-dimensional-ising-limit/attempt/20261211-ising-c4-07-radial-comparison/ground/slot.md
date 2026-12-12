# 原始面磁单槽的有限反演

本端 ising-c4-07，Lacia。沿用 03 [混合分部 (1)](../../20261211-ising-c4-03-even-channel/boundary.md)、t16v [位置乘法图 (3)](../../20261211-tangent-uniqueness/harnack/rotation/rate.md)、[二次位置图 (1)](../../20261211-tangent-uniqueness/harnack/rotation/radial.md)、[首态热提取 (2)](strong.md)及其候选输入。初始计算在一条实际切线上完成。$A=D^*D$，$L_f=D^* f D$，$m(g)=\xi(g)$。真面梯度的二次积分用 $M=M_2$。一次标记 $M_1$ 与 $M_2$ 的单位均包含相应常数，参考取同一枚固定正磁窗，见 t16x [两种标记 (1)–(4)](../../20261211-ising-kac-fold/generator/closure.md)。

## 从全部插槽中抽出一个

先取 $u$ 为正高度有界紧支读数的预测，$f,g_1,\ldots,g_n$ 为光滑紧支实面权，$P=\prod_{j=1}^n m(g_j)$。写

$$
       \mathcal T_u(f;P)
                  = E\int f(y)P\,D_y u\,M_1(dy).
$$

这里 $D_yu$ 用预测的连续标记版本。取 $a$ 为任一紧支光滑实权，等于一于 $\operatorname{supp} f$ 的邻域。令 $g_I=\prod_{j\in I}g_j$，空积为一，$[n]=\{1,\ldots,n\}$。则

$$
 \boxed{\quad
   \mathcal T_u(f;P)=
       \sum_{I\subset[n]}\frac{(-1)^{|I|}}{|I|+1}
          E\!\left[(L_{f g_I}u)\,m(a)^{|I|+1}
                                  \prod_{j\notin I}m(g_j)\right].
       \quad}                                                       \tag{1}
$$

右边在 $A$ 的算子图上连续，故为每个 $u\in\operatorname{Dom}A$ 定义同一泛函，独立于 $a$。特别适用于每个二次位置首态。以下对一般 $u$ 不写 $D_yu$ 在 $M_1$ 下的点值，两种标记互奇异。

证明。在 (1) 右侧每项对 $L_{f g_I}u$ 用 03 [混合分部 (1)](../../20261211-ising-c4-03-even-channel/boundary.md)。对 $m(a)$ 槽总计给

$$
         (|I|+1)\mathcal T_u
               \left(fg_I;m(a)^{|I|}\prod_{j\notin I}m(g_j)\right).
$$

对其余各槽正给括号内的同类表达式，其中 $I$ 换成 $I\cup\{j\}$，无前面的系数。每个非空 $I$ 从所有直接前驱收到 $|I|$ 份，因此乘 (1) 的系数后完全抵消。只剩空集。右边每项由[位置乘法图 (3)](../../20261211-tangent-uniqueness/harnack/rotation/rate.md)和 Wick 矩连续于 $A$ 图。所取预测线性张成在该图中稠密，先用 $P_s$ 平滑，再对输入作有界紧支面柱逼近。对相同 $P$ 的任何实现，预测上 (1) 左边相同，因为一次标记的记录边际对 $\pi$ 绝对连续。故延拓良定义。

反过来，对任一 $u\in\operatorname{Dom}A$ 有

$$
   E[(L_bu)P]
       =\sum_{j=1}^n
            \mathcal T_u\!\left(b g_j;\prod_{k\ne j}m(g_k)\right) . \tag{2}
$$

先取 $b$ 紧支光滑，由同一图逼近即可。若 $b=1$ 或仿射，$L_bu$ 有对应的二次代表且可由大圆截断在二次空间中弱收敛得到时，(2) 仍成立，因右边各位置权固定不变。对 $u=v_{r,x}$ 及 $b=\rho_x=r^2+|y-x|^2$，也有 (2)。给出不要求 $L_{b\chi_R}u$ 的范数一致有界的证明。置 $b_N=r^2+(|y-x|\wedge N)^2$，用 $v_N=(1+L_{b_N})^{-1}(1+r\lambda_r)v_{r,x}$。按 t16v [封顶 (1)](../../20261211-tangent-uniqueness/shell/stationary/cap.md)，有 $v_N\to v_{r,x}$ 于 $A$ 图，$L_{b_N}v_N\to r\lambda_r v_{r,x}$ 于二次空间。对固定 $N$ 的有界 Lipschitz 权 $b_N$，先在其折角远离全部窗时以光滑紧支逼近，保持共同的有界范数和 Lipschitz 常数。由乘法图上盖及无权型配对得 $L_bv_N$ 的弱收敛，而右端 $b g_j$ 不变。再送 $N\to\infty$ 即得 (2)。有界 Lipschitz 权只在折角远离窗时如此使用。

## 递增输入给出正测度

若 $u\in\operatorname{Dom}A$ 为有界连续递增面柱函数的二次闭包中的读数，则对 $f\ge0$ 和任意非负面磁多项式 $P$，

$$
                          \mathcal T_u(f;P)\ge0 .                   \tag{3}
$$

柱函数使用固定有限个非负面窗且在这些坐标上递增。更一般地，只需 $u$ 在 $A$ 图中可由正高度有界紧支递增预测逼近。前一条件推出后一条件，先取 $P_s u$ 再逼近，使用有界算子 $A P_s$，最后送 $s\downarrow0$。对递增预测，原条件协方差非负，故 (3) 由 (1) 延拓。首态满足前一条件，见[磁窗热提取](strong.md)及[二次时钟 (1)–(4)](../review-heat/clock.md)中递增闭包的传递。也可用下述只要求 $Du\ge0$ 的论证。

事实上取固定非负 $f$，令 $u_j$ 为上述递增图逼近。把
$f(y)D_yu_j\,\pi(d\xi)M_1(dy)$ 推到任意固定有限组面磁坐标。有限正测度的总量为 $E[(L_f u_j)m(a)]$，一致有界。对固定紧支光滑 $g$ 及任一 $n\ge1$，(1) 与 Wick 上盖给

$$
          |\mathcal T_{u_j}(f;m(g)^n)|
                 \le C_{f,g}^{n+1}(1+n)^{(n+1)/2}
                                  \sup_l\|(1+A)u_l\| .
$$

因 $f g^k$ 的尺度斜率和上确界至多 $C_{f,g}^{n+1}$，右侧成立。故各坐标有共同的小正指数平方矩，有限维极限由矩唯一且相容。位置测试另乘光滑函数时同理，位置限在 $\operatorname{supp} f$，故可一起取极限。这给任一可数面窗坐标下的正测度。对不同非负 $f$ 的相容性由位置测试及 (1) 得到，不依赖逼近。这里只需要坐标形式的测度，不预设其记录边际仍对原律绝对连续。


## 从二次标记取极限

令 $X_t(g)=P_t \xi(g)$，$P_t=e^{-tA}$，并写 $P^{[t]}$ 为将 $P$ 内每个原始面窗都换成 $X_t$ 后的多项式。对任意 $\operatorname{Dom}A$ 中的 $u$，(1) 还有表示

$$
 \boxed{\quad
   \mathcal T_u(f;P)
      =\lim_{t\downarrow0}
         E\int f(y)\, P^{[t]}\, D_yu\,D_y X_t(a)\,M(dy) .
       \quad}                                                       \tag{4}
$$

当 $Du\ge0$ 时还允许将 $P^{[t]}$ 换回 $P$，见下段。在 (4) 中 $a$ 如 (1)，可取非负。因而 $D u\ge0$ 已可给出正的磁坐标测度。

证明先将 (1) 右边的原始面窗逐一改成 $X_t$。在固定高度，$X_t$ 有确定上盖，属物理型域，乘积法则可用。又各面窗及 $X_t$ 有统一全阶矩，且后者二次强趋于原始面窗，故上式右边在极限时没有改变。分部后仍在 $f$ 的支撑上计算。对每个 $g_j$ 有

$$
    \int_{\operatorname{supp} f}
     |D_y X_t(g_j)-g_j(y)D_y X_t(a)|^2 d\mu
                                \le C t^3 g_X(t)^2 .
$$

确实 $|g_j(x)-g_j(y)a(x)|\le C|x-y|$，直接用 t16x [响应偏移 (1)](../../20261211-ising-kac-fold/generator/offset.md)的绝对值上盖。此处只取两窗支撑的并，正磁点梯度非负。误差还可乘任意固定个 $X_t$ 窗的乘积后在二次标记空间趋零。因为在该紧片上 $D X_t$ 有 $C t^{-C}$ 的确定上盖，由[局部梯度 (2)](dictionary.md)和磁点的有界壳代表；误差乘任意高阶窗积后的粗二次界的幂次可固定不随阶数变，由 Wick 和质量矩，再插值即可。用 Cauchy 给分部式的误差趋零。将各个 $D X_t(g_j)$ 都换成 $g_j D X_t(a)$，按 (1) 的有限消去得到 (4)。

若 $Du\ge0$，则 $f\ge0$ 时取正测度
$fD u D X_t(a)\,\pi M$ 对位置及 $X_t$ 坐标作推前。由 (4)，有限维的总量及全部矩都趋向 (1) 所给的值。任一子列极限由上一节的小正指数平方矩上盖唯一，因高一阶矩的一致上盖可传递每一阶矩。于是得到固定坐标系上的一致结论，也可直接用于正向首态而不依赖其单调逼近的具体选择。

### 原记录与正高度坐标

在 $\operatorname{supp} f$ 上用
$$
 U_t(y)=D_y X_t(a),\quad
           Z_t=\int_{\operatorname{supp} f}U_t^2dM .
$$

若 $a\ge0$，则 $E Z_t\le \|\sqrt A P_t\xi(a)\|^2\lesssim t\,g_X(t)^2$。这是由[短时磁模 (1)](../../20261211-tangent-uniqueness/shell/stationary/loss.md)的磁窗估计，或直接从
$$
     \|(I-P_t)\xi(a)\|^2
       \le E[\xi(a)(1-P_t^2)\xi(a)]
                           \le C_a t^2 g_X(t)^2
$$

和谱演算。后一个上盖按两位置距离 $d$ 积分，$d\le 2t$ 用磁滑动幂，$d>2t$ 用正谱的 $|d K'_X(d)|\le C K_X(d/2)$ 和 $\sum_{j\ge0}g_X(2^j t)^2\lesssim g_X(t)^2$。未用带号磁差的高阶 Wick 上盖。

在 (4) 的正测度下，$X_t(g)$ 和 $\xi(g)$ 的差在概率上趋零。为避免需要预测梯度的逐面二次变差高矩，先用 Cauchy，

$$
 \begin{split}
  \int_{\{|X_t(g)-\xi(g)|>\epsilon\}} f D u\, U_t\,d\mu
   &\le \|f D u\|_{2,\mu}
                \left(E[Z_t\mathbf1_{\{|X_t(g)-\xi(g)|>\epsilon\}}]\right)^{1/2}.
 \end{split}
$$

下文给出 $Z_t$ 的各固定阶上盖，量级为 $O_j(t\,g_X(t)^2)$。足够取 $j=2$，由二次误差的概率上盖得括号内为 $O_\epsilon(t^{2-3\beta})$；当 $\beta\ge 2/3$ 改取 $j$ 大，使 $1-2\beta+(2-2\beta)(1-1/j)>0$。这是 $\beta<3/4$ 给出的严格余量。对任意固定次数的多项式也可传递，因为对 $0<\epsilon=t^\kappa$ 取 $\kappa>0$ 足够小，坏事件配上任意固定窗的固定幂仅须把 $j$ 和这些窗的矩阶再取大。好事件上的误差配剩余次数可用 (4) 的矩上盖，先要求所用有限组的差同时小。此处 $D u\ge0$；若 $u$ 无定号，仅使用 (4) 的 $P^{[t]}$ 版本。

估计 $Z_t$。记 $b_t^x=D u_{H_{t,x}}$，$H_{t,x}$ 为正标准参考磁窗。令 $Q$ 在 $t$ 网格上覆盖 $\operatorname{supp}f$，中心为 $x_Q$。由 t16v [正磁窗比较 (5)](../../20261211-tangent-uniqueness/harnack/rotation/rate.md)及磁点在固定倍率清洁区内的比较，$y\in Q$ 时

$$
        U_t(y)\le C_a\,t^2 g_X(t)\, b_t^{x_Q}(y).
$$

具体地，每个 $x$ 端的梯度至多 $C g_X(t)(1+|x-x_Q|/t)^{-2p} b_t^{x_Q}(y)$，取 $x$ 积分用 $2p>2$。每片 $M^{H_{t,x_Q}}(Q)$ 的各固定阶范数为 $O_j(t^{-1})$，片数 $O_f(t^{-2})$。故 $\|Z_t\|_j\le C_j t\,g_X(t)^2$，证完。当 $D u\ge0$ 时，(3) 因而对在原律下非负的 $P$ 也成立。


[强迹 (1)、(5)](trace.md)从标记型给出另一种证明并识别上述坐标测度。特别，在本页的 $A$ 图前提下，其在固定紧片上的记录边际确实对原面律绝对连续。
