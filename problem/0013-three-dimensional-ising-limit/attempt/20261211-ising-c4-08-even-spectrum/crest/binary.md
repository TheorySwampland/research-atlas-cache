# 二位置的联络分量与小权重端

本端 ising-c2-08，Lacia。取伸缩不变概率和增广网，采用[径向联络](../ward/connection.md)、[多乘子转动](../rotation/radius.md#乘子极化)、[位置重权](weight.md)以及 06 [二位置谱式 (2)](../../20261211-c4-06-exterior-response/invariant/binary.md) 的候选上游。$J=\mathsf M S$，$T=iC$，$Z=\sigma d/\lambda,\ \|d\|=1,\ \sigma=\sqrt{\pi/2}$，$\lambda$ 为正的真长度。这里 $A$ 与 $C$ 未假定强对易。

## 结果

只讨论 $d$ 的角概率下几乎处处**恰有两个位置**的分支。用间距 $r$ 与正位置的权重 $w$ 写
$$
 \begin{gathered}
      u=1-w,\qquad a=wu,\qquad \lambda=\sqrt a\,r,\qquad
      p=w\delta_{ur}+u\delta_{-wr},\\
      d\eta=\frac{b\beta(w)}{a r^2}dr\,dw,\qquad
      d\sigma_d=\frac{b\beta(w)}{\sigma^2\sqrt a}\,dw .
 \end{gathered}
$$
$d\eta$ 是 $Z$ 的平方测度，$\sigma_d$ 为 $d$ 的角概率，$b=B/\pi>0$，$\beta$ 为 06 稿的对称实解析概率密度。若位置无零原子，此分支等价于该稿的 $V=B$。

另设
$$
                t=Td\in\mathcal N,\qquad
                      E,DE\in L^2(dm;\mathcal W),                  \tag{1}
$$
$\mathcal N$ 是角 Hilbert 空间，$E=(1+m^2)Y_1-e,\ D=m\partial_m$ 沿用[位置重权稿](weight.md)。后两项仅用来保证该稿的 $\mathcal L_g$ 为普通 Hilbert 向量。以下证明 $t$ 在位置角谱上对 $\sigma_d$ 绝对连续，可按 $\sigma_d$ 分解为 $t(w)$，其分量与逐点单位的 $d(w)$ 正交。记 $\tau(w)=\|t(w)\|^2$。则
$$
 \boxed{\qquad
       \tau>0\ \text{几乎处处},\qquad
       \int_0^1\left[
          a\frac{\beta'^2}{\beta}+
          \frac{\beta}{a}\frac{(\tau-1/2)^2}{\tau}
                     \right]dw<\infty .
        \qquad}                                                     \tag{2}
$$
$\beta$ 的离散零点不计。第一项改善 06 稿带 $a^{3/2}$ 的上盖，但此处用了额外的普通向量前提。该项本身不需 $Td\in\mathcal N$，见末节。

边缘位置的三阶矩在此分支为
$$
    \int |y|^3d\rho(y)
        =\frac b{\sigma^2}\int_0^1(u^2+w^2)\,\frac{\beta(w)}{a}\,dw .
$$
因此若 $\tau$ 在任一端与 $1/2$ 保持固定正距离，就有三阶矩有限，另一端用 $\beta$ 的对称性。即使三阶矩无穷，$\tau$ 偏离 $1/2$ 超过任一固定正数的集合仍有有限的 $\beta\,dw/a$ 测度。此结论未排除 $\tau$ 接近 $1/2$ 的情形。

## 两个角方向与质量平方

令 $F$ 是无量纲位置乘子 $\nu(f)$ 生成的实多项式，$f\in C_c^\infty(\mathbb R)$。由 02 [零角梯度引理 (1)](../../20261211-ising-c4-02-entropy/seam/connection.md#一个角型引理)，二原子上有 $[A,F]d=0$ 于 $\mathcal V_A^*$。因 $1,y$ 已张满两位置的平方可积空间，所有角梯度在 $d$ 上为零。由[联络 (3)、(8)](../ward/connection.md)及 (1)，
$$
      A Fd=\tfrac94 Fd-3F t,\qquad T Fd=F t,\qquad
        \langle Fd,t\rangle=0,\qquad
        \|Fd\|_{\mathcal V_A}^2=\tfrac{13}4\|Fd\|^2 .              \tag{3}
$$
所以 $t$ 在联合谱上对 $d$ 的测度绝对连续。具体地，若 Borel 集 $L$ 对 $d$ 为零，取一致有界多项式 $F_n$ 使 $F_n d\to0,\ F_n t\to\mathbf1_L t$，可对两份谱测度之和先作紧谱上的连续逼近再用多项式代数。$F_n d\to0$ 于型域，故 $TF_n d\to0$ 于反对偶，得 $\mathbf1_L t=0$。同一逼近及闭图使 (3) 对任意有界谱函数成立。于是按 $\sigma_d$ 取联合谱直积分，$t(w)\perp d(w)$，两份角向量均可取实。其余奇异谱或重数均可存在。

正长度上把向量写成 $\sigma f(r,w)/\lambda$ 时，以 $[f]$ 表这份向量，范数平方为 $\int\|f\|^2d\eta$。取 $P(r,w)$ 实光滑紧支于 $(0,\infty)\times I$，$I\Subset(0,1)$ 避开 $\beta$ 的零点。由 (3) 及[正长度算子识别](../ward/trace.md#正长度上的微分与约化)，
$$
 \boxed{\quad
    \mathsf M^2(PZ)=\left[(H_0P)d-\frac2{a r}P_r\,t\right],
             \qquad H_0=\frac1a\left(-\partial_r^2+\frac2r\partial_r\right).
      \quad}                                                       \tag{4}
$$
确实在正长度紧带
$\mathsf M^2=-\partial_\lambda^2+\lambda^{-2}(A-1/4-2T(\lambda\partial_\lambda-1/2))$，$P$ 无导数的 $T$ 项由 (3) 抵消。可先按 $\lambda$ 与 $w$ 分离测试，再在紧盒上一致逼近到二阶，$d,t$ 的二次范数支付误差。另一槽可用长度窗局部化，故 (4) 是全空间的算子式。

## 转动的两个投影

对 $g\in C_c^\infty(\mathbb R^\times)$ 令 $P_g=p(g)$。下文先用每个半轴积分均为零的 $g$，于是 $k=xg-2\int_0^x g$ 同样光滑紧支且支离零。由[重权式 (2)](weight.md#相位微分消项)，
$$
             2J(P_g Z)=\mathsf M^2(P_kZ)+\mathcal L_g,\qquad
                            \mathcal L_g\in L^2 .                   \tag{5}
$$
对 $P_k$，(4) 在任意正长度紧带按弱式成立。在 $\lambda\ge c>0$ 上右边的方括号由 $C_c(1+\|t(w)\|)$ 控制，因 $|\partial_\lambda P_k|\le\|k'\|_\infty$，$|\partial_\lambda^2P_k|\le\|k''\|_\infty$，这只用无量纲二阶矩。故在 $\lambda\ge c$ 上 (5) 右边有普通二次代表。上述延拓可先对另一槽作长度上截断，逐段使用 (4)，再送上截断至无穷。截断在质量图上强收敛，由长度二重对易子和有界梯度截断的型恒等式可知。具体地，对 $h_R$ 在 $\lambda<R$ 为零、$\lambda>2R$ 为一的尾截断，
$\|\mathsf M h_R v\|^2=\Re\langle\mathsf M v,\mathsf M h_R^2 v\rangle+O(R^{-2})\|v\|^2$，$h_R^2v$ 的图范数一致有界且普通范数趋零。

任意上一节的 $P$ 可由这些 $P_{g_i}$ 的光滑函数 $\Phi$ 实现，且 $\Phi$ 与各阶偏导皆可要求在读数全零处的邻域消失。用 02 [两个位置的恢复](../../20261211-ising-c4-02-entropy/seam/binary.md#紧带上的调和性)，在所需两位置的邻域取非负平顶窗 $\chi_\pm$，分在各自半轴。用 $p(\chi_\pm)$ 的严格正下截断，再由 $p(x\chi_\pm)/p(\chi_\pm)$ 恢复两位置。在每份窗及一阶位置读数上加另一枚远离原窗的补偿，使各自半轴积分为零，$\chi_\pm$ 的补偿取负。在两个初始读数均通过正下截断的二原子上，每侧只有一个位置，必在各自原窗内，故补偿未改变恢复结果。进而可在较大紧盒上光滑恢复 $r,w$ 并代入 $P$。所有联合谱点上，正下截断都保证 $\lambda\ge c>0$，由二阶矩和窗支离零即可。

记 $B(g,h)=p(xg'h')-\operatorname{Cov}_p(g',h)-\operatorname{Cov}_p(h',g)$。由 07 [链式法则](../../20261211-ising-c4-07-radial-comparison/commutator/power.md) 传至 [零参数](../rotation/radius.md#乘子极化)，
$$
         J(PZ)=\sum_i\Phi_i J(P_{g_i}Z)
             -\tfrac12\sum_{ij}\Phi_{ij} B(g_i,g_j)Z .              \tag{6}
$$
右边全在普通二次空间，首项由上段的长度下截断和 (5)，末项直接可积。故 $PZ\in\operatorname{Dom}J$。这里 $PZ$ 只由二位置上的 $P$ 确定，不论所用的光滑恢复在其它谱点如何延拓。

用 $\Pi_d,\Pi_t$ 表逐点投到 $d,t$ 的投影，在其余谱上取零，$t=0$ 的纤维也取 $\Pi_t=0$。则
$$
 \boxed{\begin{aligned}
         \Pi_d J(PZ)&=[(J_0 P)d],\\
          J_0&=(\partial_r-1/r)\partial_w
                 -\frac{r a'}{2a}\partial_r^2
                 +\frac{\beta'}{2\beta}\partial_r,\\
         \Pi_t J(PZ)&=[B_r(w)P_r+B_w(w)P_w/r] .
 \end{aligned}}                                                    \tag{7}
$$
$B_r,B_w$ 为局部二次可积的实向量，平行于 $t$。证明第一行时注意
$$
    (P_g)_r=a\Delta g',\qquad (P_g)_w=\Delta g-rp(g'),\qquad
                 \Delta g=g(ur)-g(-wr).
$$
于是按一阶链式法则，
$$
  2\langle QZ,J(PZ)\rangle
     =\int \left(\frac{r a'}a Q_rP_r-Q_rP_w-Q_wP_r\right)d\eta.
$$
这是[乘子极化式 (3)](../rotation/radius.md#乘子极化) 对两侧的乘积展开，或在右边代入 $B$ 即得。分部积分给 $J_0$。

为证末行，投影 (6) 后二阶项消失，所得映射遵守一阶链式法则。在每个较小坐标盒上取紧支延拓的 $r,w$ 为测试，其像给两份局部系数。具体地，乘以恒一于小盒的截断不会改变测试在盒内的像，用乘积公式及截断的平方即可。若两测试在盒内一致，其差乘更小的截断为零，故像在小盒内一致。因而系数相容，任意 $P$ 在盒内用这两个坐标的光滑函数表示即可。相同论证给 $P_g$ 的局部公式，先乘盒内截断再用 (6)。最后 $U_s J U_s^{-1}=sJ$，$U_s(PZ)=s^{1/2}P(r/s,w)Z$，两份投影均与伸缩交换。故 $\partial_r$ 的系数沿 $r$ 常值，$\partial_w$ 的系数为 $r^{-1}$ 乘常值。可先用可数稠密伸缩群在对数坐标上取平移不变性，再按局部可积性得到结论。以上未要求 $J(PZ)$ 的全部分量都在两位置谱上。

## 共同谱给出一个常数

由于 $\mathsf M^2,J$ 强对易，对上述 $P,Q$ 有
$$
  0=\langle\mathsf M^2(PZ),J(QZ)\rangle
                        -\langle J(PZ),\mathsf M^2(QZ)\rangle .
$$
这只需二者的共同算子域，不用乘积算子域。代 (4)、(7) 并在标量项分部，得到
$$
 \begin{aligned}
 0&=\int \Big(P[H_0,J_0]Q+
                    K(P_r Q_w-P_w Q_r)\Big)d\eta,\\
 [H_0,J_0]&=\frac1a\left(\frac4{r^3}\partial_w+
                 \frac{\beta'/\beta-2a'/a}{r^2}\partial_r\right),
      \qquad K=-\frac2{a r^2}\langle t,B_w\rangle .
 \end{aligned}                                                     \tag{8}
$$
具体令 $L=-\partial_r^2+2\partial_r/r,\ R=\partial_r-1/r$，有 $[L,R]=4/r^3$，
$[L,r\partial_r^2]=-2\partial_r^3+6\partial_r^2/r-4\partial_r/r^2$，$[L,\partial_r]=2\partial_r/r^2$，代回即可。两份 $B_r$ 项已相消。

在 $P$ 的支撑邻域取 $Q=w$，对 $K P_r$ 分部只用 $r$ 的幂次，得到 $4/(a r^3)+4K/r=0$。所以
$$
               \boxed{\quad\langle t,B_w\rangle=\tfrac12 .\quad}   \tag{9}
$$
这迫使 $t(w)\ne0$ 几乎处处，且 $B_w=t/(2\tau)$。以 $K=-1/(a r^2)$ 代回 (8)，另一枚 $\partial_r$ 系数也恰好相消。

## 小权重的费用

用 $k'=xg'-g$，有
$$
               (P_k)_r=r a'(P_g)_r-a(P_g)_w .
$$
将 (4)、(7) 用在 (5)，$t$ 槽为
$$
       \tfrac12\Pi_t\mathcal L_g
          =\left[(B_r+(a'/a)t)(P_g)_r+
                           (B_w-t)(P_g)_w/r\right].                \tag{10}
$$
取 $g$ 只在正半轴支撑，在某个正紧区间恒一，补偿到积分为零。对 $0<w<1/2$ 且 $ur$ 在平顶区时 $(P_g)_r=0,\ (P_g)_w=1$，故
$$
             \int_0^{1/2}\|B_w-t\|^2\,\frac\beta a\,dw<\infty .
$$
在负半轴取平顶窗同理。由 (9)，$\|B_w-t\|^2=(\tau-1/2)^2/\tau$，得到 (2) 的第二项。

最后单独验证第一项。由[重权式 (4)](weight.md#重权的方向)，对任意实紧盒测试 $Q$，
$$
   \langle Q Z,\mathcal L_g\rangle
             =-\int a\, Q_w\Delta g'\,d\eta
             =\int Q\,a\left((\beta'/\beta)\Delta g'
                                             -r\Delta g''\right)d\eta .
$$
若支在正半轴的 $g$ 在一段正紧区间上斜率恒一，取 $ur$ 在该段，$0<w<1/2$，便有 $\Delta g'=1,\ \Delta g''=0$。该标量投影平方可积，故 $\int_0^{1/2} a\beta'^2/\beta<\infty$，另一半由对称性。此论证只需 $\mathcal L_g\in L^2$ 和二位置的压缩公式。所有结论都是上述候选输入及额外假设下的必要条件，未由实际模型证明 (1) 或二位置等号。
