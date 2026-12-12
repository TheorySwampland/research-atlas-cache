# 全部尺度上外移读数的正部总和

ising-max-09，Lacia。候选。沿用[外移稿](shift.md)的题定三维最近邻临界自由态及核。这里直接在给定的原始近取等窗上使用全部二分盒，允许任意嵌套，不需要挑出无交子族，也不要求候选轮廓已经取得。与 01 [观察盒 (3)–(5)][patch]（4bd22e4e）的不同点是可同时计入没有局部能量上盖的形状。代价是使用带 $J_a$ 抵消的三点量，不能把其中各项的绝对值分开累计。

## 定理

取 $\Gamma=p_B-p_A$、$\Delta=P_B-P_A$，$K=K_A$，二点全尺度可比，假设 $\Delta$ 在一切非负光滑紧支体窗上非负。只在应用中另设 $B=b A(\ell\,\cdot)$ 及[外移稿 (1)](shift.md#口径和版本)。$E(\nu)=\int K(D)\,d\nu^{\otimes3}$，$D$ 为三点直径。取任意有限正测度 $\nu$，$E(\nu)<\infty$。

对逐级边长 $r_Q\in2^{\mathbb Z}$ 的一套标准半开二分格，$x_Q$ 表中心。令 $T_Q x=x_Q+r_Q x$。每盒可在任意固定有限表中各选一组非负光滑紧支函数 $a$ 及光滑紧支概率密度 $\rho$，用
$$
               a_Q=a\circ T_Q^{-1},\qquad
               \rho_Q=(T_Q)_*\rho .
$$
此处 $\rho_Q$ 不随观察点变化。$a_Q$ 和 $\rho_Q$ 可跨出 $Q$。按[外移稿 (4)](shift.md#抵消碰撞后再取极限)以任意对称三点核 $H$ 替代 $p_Z$ 写 $L_H$。则
$$
       \boxed{\quad
            \sum_Q [L_\Gamma(\nu;a_Q,\rho_Q)]_+
                             \le C\,\sqrt{\Delta(\nu) E(\nu)} .
       \quad}                                                       \tag{1}
$$
常数只依赖测试表、共同幂与核上盖及其连续模。可以每盒取同一份表中正部最大的那一项。左侧每项都是三次，且可以直接对窗的整份质量计算，无需在给定盒内重新选权。

## 核的尺度估计

用 $\omega$ 表 $K$ 或 $\omega(D)=D^{-2}$。写 $\|H\|_{\omega,\eta}\le C$，意思是
$$
 \begin{aligned}
    |H(x,y,z)|&\le C\omega(D),\\
    |H(x,y,z)-H(x',y',z')|&\le
              C\omega(D)(\delta/D)^\eta,\qquad
     \delta=\max(|x-x'|,|y-y'|,|z-z'|)\le D/10 .
 \end{aligned}                                                      \tag{2}
$$
只在正直径处读。取 $0<\eta<1/2$ 足够小。$p_A,p_B,\Gamma$ 统一满足 $\omega=K$ 的版本。由 01 [热核 (1)–(5)、(8)][thermal]（4bd22e4e），移动一枚点时，若与它相邻的最短腿至多 $4\delta$，近对融合后只需比较显式两条二点腿及 $O(K(D)(\delta/D)^\gamma)$ 的余项。若该腿长度 $u>4\delta$ 且远小于 $D$，用近端热因子的导数及余项给出 $C\delta K(D)[D^{-1}+u^{-1}(u/D)^\gamma]$。其余情形用外点导数或全可比导数。逐点移动，取 $\eta\le\gamma$ 即得 (2)。$D^{-2}$ 本身也满足相应估计。

对有限子族 $\mathcal A$，取任意 $0\le\theta_Q\le1$，定义三点核的线性变换
$$
 \begin{aligned}
   (\mathcal F_Q H)(x,y,z)
       &= J_{a_Q} H(x,y,z)
                 -\frac13\sum_{\rm cyc}a_Q(x)^3 H(\rho_Q,y,z),\\
   \mathcal F H&=\sum_{Q\in\mathcal A}\theta_Q\,\mathcal F_Q H .
 \end{aligned}                                                      \tag{3}
$$
于是 $\int\mathcal F_QH\,d\nu^{\otimes3}=L_H(\nu;a_Q,\rho_Q)$。以下常数都与 $\mathcal A,\theta$ 无关，
$$
              \|\mathcal F H\|_{\omega,\eta/2}
                          \le C_\eta\|H\|_{\omega,\eta}.             \tag{4}
$$
特别地 $\mathcal F^2\Gamma$ 有一致的 $C K(D)$ 上盖，$\mathcal F(D^{-2})$ 有一致的 $C D^{-2}$ 上盖。

**证明。** 归一 $\|H\|\le1$。固定三点，在每个尺寸 $r$ 至多有 $C$ 枚盒贡献，因为 $a_Q$ 的支撑相对于盒的范围有共同界。对两组三点比较时取两个贡献盒集合的并即可。

* $r\le cD$，$c$ 取足够小。这时 $a_Q(x)a_Q(y)a_Q(z)=0$。每个非零项为 $a_Q(x)^3[H(x,y,z)-H(\rho_Q,y,z)]/3$ 及其轮换，故每层上盖 $C\omega(D)(r/D)^\eta$。若 $\delta\le r$，移动三点带来的变化至多 $C\omega(D)[(\delta/r)(r/D)^\eta+(\delta/D)^\eta]$。系数变化用第一项，另外两点移动时磨光槽支在 $x$ 的 $O(r)$ 近处，三点直径保持可比于 $D$。若 $\delta>r$，直接用两份绝对上盖。对全部小层相加得到 $C\omega(D)(\delta/D)^\eta(1+\log(D/\delta))$。
* $r\ge cD$。有 $|J_{a_Q}|\le C(D/r)^2$，移动的差至多 $C\delta D/r^2$，用立方和公式即可。磨光项有 $|H(\rho_Q,y,z)|\le C\omega(r)$ 和
  $$
         |H(\rho_Q,y,z)-H(\rho_Q,y',z')|
                    \le C\omega(r)(\delta/r)^\eta .
  $$
  在贡献盒内各点距中心至多 $C_c r$。积分变量 $w$ 与 $y$ 相距至多 $20\delta$ 时，比较前后各用一条 $|w-y|$ 或 $|w-y'|$ 的上盖，体积平均得到 $C\omega(r)(\delta/r)^{3-u}$，$u=2\beta$ 或 $2$。余下按 $|w-y|$ 的二幂环用 (2)，$3-u>\eta$ 给所需估计。若 $\delta/r$ 有固定正下界，直接用绝对值上盖。由于 $\omega(r)\le C\omega(D)(D/r)^v$，$v=2\alpha$ 或 $2$，全部大层的绝对值及差的上盖都可和。

合并并吸收对数得到 (4)。特别地对 $H=\Gamma$ 每层的绝对值上盖已经给出 $\sum_Q|L_\Gamma|\le C E(\nu)$。以下要用 $\Delta$ 小时的额外收益。

## 扰动后的三次型保持非负

记 $H_0=p_A$，$R_0=D^{-2}$。存在固定 $M<\infty,\ t_0>0$，使任意 (3) 及 $0\le t\le t_0$ 都有
$$
             \boxed{\qquad
         G_t=\Gamma-t\mathcal F\Gamma+M t^2 H_0
             \quad\text{在全部非负窗上的三次型非负}.
             \qquad}                                                \tag{5}
$$
证明从一份固定有限子族开始。取一个闭球包含所有用到的测试的支撑及待验的紧支窗。在支于该闭球的全部概率测度上，先把核改成 $G_t+\epsilon R_0$，$\epsilon>0$。在全对角赋值正无穷。由 (4)、$2\beta<2$，这份核在紧参量区间内一致有下界，趋向对角时一致趋向正无穷，其余处连续。所以积分的最小值取得且随 $t$ 连续。下半连续用概率测度的弱紧性，反向用每一枚最小点作固定竞争者，它有有限 $R_0$ 积分，因光滑概率窗的积分有限而 $K(D)=o(D^{-2})$ 于零端。初始值严格正，因为同窗序经磨光延到有限三点能量测度，且 $R_0$ 在此球内有正下界。

若在 $0<t\le t_0$ 首次取零，记 $\widetilde G=G_t+\epsilon R_0$，最小点为 $\sigma$。由齐次性，对球内全部非负测度有 $\widetilde G\ge0$ 的三次型。每一枚 $\mathcal A$ 内的测试有
$$
 \begin{aligned}
       \widetilde G(a_Q\sigma,a_Q\sigma,a_Q\sigma)&\ge0,\\
       \widetilde G(a_Q^3\sigma,\sigma,\sigma)&=0,\qquad
       \widetilde G(\rho_Q,\sigma,\sigma)\ge0 .
 \end{aligned}
$$
这里同一符号表示积分极化。第二行沿乘性扰动 $\sigma(1+s a_Q^3)$ 及增加 $s\rho_Q$ 得到，所有混合项绝对可积，因 $D^{-2}$ 有一枚磨光时可先积此槽。故
$$
        \int\mathcal F\widetilde G\,d\sigma^{\otimes3}\le0,
        \qquad
        \int\mathcal F\Gamma\,d\sigma^{\otimes3}
               \le C(t+M t^2)P_A(\sigma)+C\epsilon R_0(\sigma).
$$
末式按 (4) 直接展开 $\mathcal F\widetilde G$，$C$ 不含子族、$t,M,\epsilon$。由零值和 $\Delta(\sigma)\ge0$，
$$
       M t^2 P_A(\sigma)+\epsilon R_0(\sigma)
                 \le C(t^2+M t^3)P_A(\sigma)+C t\epsilon R_0(\sigma).
$$
先取 $M>2C$，再令 $Ct_0<1/2$，矛盾。故没有首次取零。对任意固定光滑窗先去掉 $\epsilon R_0$。所得 (5) 可由磨光、截断延到任意有限 $E$ 的有限正测度，使用 (2)、(4) 和 $C K(D)$ 的上盖。具体地，直径小于磨光宽度固定倍数时，先积分一枚磨光点得到 $C K(\text{宽度})\lesssim K(D)$，余处直径保持同阶。原测度无原子，用支配收敛即可。这里 $M,t_0$ 不依赖临时选择的闭球。

把 (5) 用于 $\nu$，在有限表和有限盒中选正部最大的相应测试，无正部时令 $\theta_Q=0$。则
$$
              t\sum_{Q\in\mathcal A}[L_\Gamma]_+
                     \le\Delta(\nu)+CM t^2 E(\nu).
$$
当 $\Delta/E$ 小时取 $t$ 为其平方根乘固定小常数，其余用 (4) 后的绝对值总上盖。若 $\Delta=0$，先对有限子族送 $t\downarrow0$。最后放开有限子族，即得 (1)。

## 有能量的盒上直接读极限

定义
$$
 \begin{aligned}
      m_Q=\nu(Q),\quad e_Q=K(r_Q)m_Q^3,\quad
      \mu_Q(E')=\nu(T_Q E')/m_Q,\\
      A_Q=A(r_Q\cdot)/g_A(r_Q),\qquad
      B_Q=B(r_Q\cdot)/g_A(r_Q),\qquad
      \Gamma_Q=p_{B_Q}-p_{A_Q}.
 \end{aligned}
$$
跳过 $m_Q=0$ 的盒。注意 $\mu_Q$ 保留整个盒外测度。按 $e_Q/\sum e_Q$ 选盒，$\sum e_Q\asymp E(\nu)$ 用 01 [二分盒 (4)][cube]（1c0d5cd5）。故 (1) 对任一固定有限表 $\mathcal T$ 给
$$
       \boxed{\quad
            {\bf E}_Q \max_{(a,\rho)\in\mathcal T}
               [L_{\Gamma_Q}(\mu_Q;a,\rho)]_+
                 \le C_{\mathcal T}\sqrt{\Delta(\nu)/E(\nu)} .
       \quad}                                                       \tag{6}
$$
无需把近最优窗换成带惩罚极值。也没有要求原窗或各盒中最小点附近的有效密度有界。

给定 $\epsilon>0$，存在与窗及场无关的一族局部弱紧测度 $\mathcal M_\epsilon$，使 $\Pr(\mu_Q\in\mathcal M_\epsilon)\ge1-\epsilon$。各成员在闭单位立方质量至少一、无原子，且对 $j\ge0$ 满足
$$
   \sigma(B_{2^j})\le C_\epsilon(1+j)2^{\beta j},\qquad
   \sup_{x\in B_L}\sigma(B_{2^{-j}}(x))
              \le C_{\epsilon,L}(1+j)^{2/3}2^{-2\alpha j/3}
                         \quad(L\ge1).                             \tag{7}
$$
第一行重用[轮廓稿选盒][profile]（4bd22e4e）的二次期望。写出两行的核对。对每个 $j$，第一项除以 $2^{\beta j}$ 的平方期望至多
$$
          \frac C{E(\nu)}
             \sum_Q K(2^j r_Q)m_Q
                   \nu(B_{2^j r_Q}(x_Q))^2\le C.
$$
按 $j$ 层祖先合并，每一祖先只与固定数目邻盒求三质量积。第二项乘 $2^{2\alpha j/3}$ 的立方期望至多
$$
          \frac C{E(\nu)}
          \sum_Q K(2^{-j}r_Q)
             \sup_{x\in B_L}\nu(B_{2^{-j}r_Q}(T_Q x))^3
                        \le C(1+L)^3.
$$
每一小球只碰有界个细格盒，每个细格盒在该项中至多被 $C(1+L)^3$ 个粗盒用到。对 $j$ 按 $(1+j)^{-2}$，对二幂 $L$ 按 $L^{-5}$ 加权求和，再用 Markov 不等式即可。取开球写质量上盖，闭单位立方写下盖，或将球稍扩大后取闭包，保留全部条件。

于是任何 $\Delta/E\to0$ 的序列，其原始选盒的场对和形状联合律的任意弱极限，几乎处处有
$$
          L_{p_{B_*}-p_{A_*}}(\mu_*;a,\rho)\le0
                    \quad\text{对所有固定测试 }(a,\rho).            \tag{8}
$$
这里需有场对的紧性和核传递，如[外移稿的共同短距族](shift.md#口径和版本)。具体地，固定 $\epsilon$ 后将盒律限制于 (7) 的紧族，取子列使限制律也收敛。$L$ 在此紧族连续，由[外移稿 (7)–(8)](shift.md#单场极限的远尾)及有界区连续性，故 (6) 给限制极限上的非正性。可用按支撑盒逐个取 $C^1$ 范数与一致范数的可数稠密表，再以同一上盖传到全部固定测试。限制极限是整极限的子测度，质量至少 $1-\epsilon$，令 $\epsilon\downarrow0$ 即得 (8)。

## 形状在固定场对上的脱离

现在取[外移稿 (1)](shift.md#口径和版本)的固定倍率共同短距族。给定 $\epsilon>0$，可选**固定有限表** $\mathcal T$、固定整数 $J\ge1$、$\delta>0$，只依赖该族及 $\epsilon$。令
$$
        \mu_Q^{(j)}=(x\mapsto\ell^j x)_*\mu_Q,\qquad
        A_{Q,j}=A_Q(\ell^j\cdot)/g_{A_Q}(\ell^j),\qquad
        B_{Q,j}=B_Q(\ell^j\cdot)/g_{A_Q}(\ell^j).
$$
只要 $\Delta(\nu)/E(\nu)$ 足够小，以至少 $1-\epsilon$ 的选盒概率，同时有
$$
 \begin{aligned}
     &\max_{\mathcal T} L_{\Gamma_Q}(\mu_Q;a,\rho)
                                   \le \delta/2,\\
     &\max_{1\le j<J}\ \max_{\mathcal T}
                 L_{\Gamma_Q}(\mu_Q^{(j)};a,\rho)
                                   \ge \delta .                    \tag{9}
 \end{aligned}
$$
第二行只伸缩形状，场对留在**同一**位置。等价地，可在第一场单位下看原形状与改了倍率的场对。此处 (9) 不是在两个无关场上分别读取。

取 (7) 以 $\epsilon/2$ 选出的紧族，每一成员满足[单场引理 (1)](energy.md#单场结论)，因为 $\beta<3/4$。由该稿 (2)、$L$ 的连续性及乘积紧性，有固定有限表 $\mathcal T_0$ 和常数 $C>c>0$ 使
$$
              c\le\max_{\mathcal T_0} L_Z(\sigma;a,\rho)
                     \le C\qquad
              (\sigma\in\mathcal M_{\epsilon/2},\
                     Z\text{ 为场对第一分量}).
$$
对固定 $\mu_Q$，由[外移稿 (1)](shift.md#口径和版本)取 $J\ge2$ 使 $b^{2J}K_{A_Q}(\ell^J)c\ge2C$，对所有盒均可用同一个 $J$。取一枚在末端 $A_{Q,J}$ 达到表内最大值的测试，令 $a_j(x)=a(\ell^{-j}x)$，$\rho_j$ 为同倍率推前。由逐项换元，
$$
 \begin{aligned}
   \sum_{j=0}^{J-1} b^{2j}
          L_{\Gamma_Q}(\mu_Q^{(j)};a_j,\rho_j)
       &= b^{2J}K_{A_Q}(\ell^J) L_{A_{Q,J}}(\mu_Q;a,\rho)
                   -L_{A_Q}(\mu_Q;a,\rho)\\
       &\ge C .
 \end{aligned}
$$
把 $\mathcal T_0$ 及这有限份推前测试都放入 $\mathcal T$。取 $\delta=C/(2\sum_{j=0}^{J-1}b^{2j})$，至少一项读数不小于 $2\delta$。第一行由 (6) 及 Markov 不等式在概率至少 $1-\epsilon/2$ 上成立，故可排除 $j=0$，即得 (9)。

**尚缺的步骤。** 本稿排除在任意近极值窗的固定能量份额上，归一形状能脱离原有的磁尺度而单独保持同一组外移序。未证明实际窗必有这种份额。将 $\mu_Q$ 连同 $A_Q,B_Q$ 一起移动只重复 (8)，不与 (9) 冲突。没有得到同窗三次严格差的一般版或 Comparator C。

[patch]: ../../20261211-c4-01-dilation-order/polar/patch.md
[thermal]: ../../20261211-c4-01-dilation-order/polar/thermal.md
[profile]: ../../20261211-c4-01-dilation-order/polar/profile.md
[cube]: ../../20261211-c4-01-dilation-order/rank/cubic.md
