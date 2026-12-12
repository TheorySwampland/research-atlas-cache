# 弱格边报告的随机对数似然与显式参考律

ising-c4-04，Lacia。沿用 [反向热方程](reverse.md) 的全部记号及候选输入，另用 [整盒替换 (1)](swap.md)、[显式三阶统计量 (3)](../edge.md) 和 [白报告密度 (4)–(9)](../../20261211-tangent-uniqueness/entropy/mismatch.md)。本稿仅处理给定精度上的有限报告盒，允许任意固定物理大小，无冻结。格边观测仍取原格临界零场无限自由态。

## 结论

固定开立方 $D=(-L,L)^3$，$\Lambda$ 为至少一端在 $Q_{\lfloor LR\rfloor}$ 内的正向格边。记 $\mathbf X$ 为这些边的自旋差向量，让 $X$ 留给连续场。设
$$
 \begin{gathered}
  X_R\Rightarrow X,\qquad s^3\ell_R\to u\in(0,\infty),\qquad
  t=I_3 u,\qquad Y_v=v\mathbf X+\mathcal B_v,\quad 0\le v\le s,\\
  \mathbb P_s=\mathcal L(Y_s),\qquad \gamma_s=\mathcal N(0,sI),\qquad
  \mathcal L_s(y)=\log(d\mathbb P_s/d\gamma_s)(y).
 \end{gathered}
$$
$W$ 是独立标准白噪声。写 $Z=\sqrt t\,X|_D+W$，$\gamma$ 为 $D$ 上白噪声的律，$p=d\mathcal L(Z)/d\gamma$。这里密度严格正且二次可积，见 [固定盒白报告](../posterior.md#盒内逐站报告)。

以 [反向稿 (1)](reverse.md) 的四次势 $\Phi_v$ 和热方程误差 $\mathscr R_v$ 定义
$$
 \begin{split}
    J_s(y)&= E_{0\to y}\int_0^s \mathscr R_v(Y_v)\,dv,\qquad
    \rho_s(y)=\exp\{\Phi_s(y)-J_s(y)\},\\
    a_s&=\int\rho_s\,d\gamma_s,\qquad
    d\mathbb Q_s=a_s^{-1}\rho_s\,d\gamma_s .
 \end{split}                                                        \tag{1}
$$
$E_{0\to y}$ 只对从零到 $y$、长度为 $s$ 的标准布朗桥取期望。所以 $J_s$ 是次数至多六的确定多项式，$\mathbb Q_s$ 只用原格格边差的二阶、四阶累积量。

有以下极限。取 $Z_R$ 为 [三阶统计量](../edge.md) 的最优截断，按标准白噪声单位标定，下文明确其读法。
$$
 \begin{split}
   &0<a_s\le1,\quad a_s\to1,\qquad E_{\mathbb P_s}|J_s|\to0,\\
   &\big(X_R,Z_R,\mathcal L_s(Y_s)-\Phi_s(Y_s)\big)
        \ \Longrightarrow\ \big(X,Z,\log p(Z)\big)
                                      \quad\text{在实际律下},\\
   &D(\mathbb P_s\Vert\mathbb Q_s)\to D(\mathcal L(Z)\Vert\gamma),\\
   &\big(Z_R,\log(d\mathbb P_s/d\mathbb Q_s)(Y_s)\big)
       \ \Longrightarrow\ \big(W,\log p(W)\big)
                                      \quad\text{在参考律下}.
 \end{split}                                                        \tag{2}
$$
场的联合收敛读取任意固定有限组光滑紧支窗，$Z_R$ 用 $D$ 内窗。实际律下的 $\mathcal L_s-\Phi_s$ 还一致可积。特别地，
$$
       D(\mathbb P_s\Vert\gamma_s)-P_{5,\Lambda}(s)
                          \ \longrightarrow\ D(\mathcal L(Z)\Vert\gamma).
                                                                    \tag{3}
$$
(3) 中扣除项包含有限盒边缘的矩阵和张量截断，未换成无穷体积每站多项式乘体积。

## 真实预测的剩余能量

写 $m_v=E[\mathbf X\mid Y_v]$，$P(v,Y_v)=\nabla\Phi_v(Y_v)$，$r_v=m_v-P(v,Y_v)$。先证
$$
       \tfrac12\int_0^s E|r_v|^2\,dv\longrightarrow
                             D(\mathcal L(Z)\Vert\gamma).            \tag{4}
$$
对白报告 $Z_w=\sqrt{w}X|_D+W$，写 $M_{D,w}(z)=E[X(z)\mid Z_w]$ 为均方连续点版本。可由 [单站稿 (1)](entropy.md) 的全空间后验均值再条件到 $D$ 上取得。由有限盒的白噪声熵公式，
$$
          D(\mathcal L(Z)\Vert\gamma)
             =\tfrac12\int_0^t\int_D E M_{D,w}(z)^2\,dz\,dw.        \tag{5}
$$
也可先使用递增的有限白坐标。每个截断的预测向量是完整点预测核先条件到该截断再向所用白坐标投影，均方积分被完整核上盖。对 $w\le t$ 又可由提高精度和全空间预测给统一界。故由鞅收敛、Parseval 与支配收敛得 (5)，密度对数项用固定盒二次上盖传递。

以下细证 (4) 的局部化。对任一边 $i$，只读 $\Lambda$ 中触及其首端半径 $d=\lfloor\epsilon R\rfloor$ 格盒的边，所得预测与三次多项式记为 $m_{v,i}^{\rm loc},P_i^{\rm loc}$。测量精度相同，$\epsilon$ 固定充分小。在 $0\le v\le s$ 上，
$$
      \sup_{i\in\Lambda}\|P_i(v,Y_v)-P_i^{\rm loc}(v,Y_v)\|_2
                                         =o_\epsilon(s b_R).          \tag{6}
$$
此处 $o_\epsilon$ 是固定 $\epsilon$ 后送 $R\to\infty$。$A$ 在距离 $d$ 外的行二次范数至多 $C B_d/d^2$。两步乘积的舍弃项必须含一条长度至少 $c d$ 的边，故由绝对行和与卷积仍给同一界。$K_i$ 舍弃项二次范数至多 $C B_d/d$。局部 $Q_v$ 即原协方差的限制，故由 [反向稿 (5)](reverse.md#静态高阶矩) 与三阶 Wick 多项式的等式，(6) 左边至多
$$
          C\left(\sqrt s\, B_d/d^2+s^{3/2} B_d/d\right).
$$
相对于 $s b_R$，两项分别为 $O_\epsilon((sR)^{-2})$ 和 $O_\epsilon((sR)^{-1})$，而 $sR\asymp g_R^{-2/3}\to\infty$。

由 [小盒三次预测 (1)](cubic.md)，局部预测与局部多项式之差的二次范数至多 $C s^{5/2} B_d$。增加盒外报告的影响，由给出盒外真自旋的上盖 [下界稿的局部响应](lower.md) 控制。具体地，额外预测是给出真外自旋所增预测再条件到全体所读报告，故二次范数至多 $C g_d(1/d+\sqrt s\,g_d+s)$。这一步允许局部实际读取任意边子组，也可用于贴报告盒边缘的 $i$。选取一枚足够小的固定 $\epsilon$，得到全盒一致界
$$
                  \sup_{v\le s,i\in\Lambda}\|r_{v,i}\|_2
                                              \le C s b_R .          \tag{7}
$$

考察 $v=\alpha s$，$0<\alpha\le1$ 固定。对首端 $x$ 使 $x/R$ 在 $D$ 内紧集上的边，取更小的固定 $\epsilon$ 使局部盒全在 $D$ 内。在同一真先验下补足全格报告，写 $n_v(x)$ 为 [单站稿](entropy.md) 的全格单站预测减全格线性投影，令
$$
                 n_v^D(x)=E[n_v(x)\mid Y_v].
$$
对 $x/R\to z\in D$ 有
$$
           b_R^{-2}E n_v^D(x)^2\to E M_{D,t\alpha^3}(z)^2 .          \tag{8}
$$
事实上按 [比熵 (6)](rate.md#全格报告的预测余量) 及 [单站 (14)](entropy.md#线性投影与格点连续性) 的四次版本，$n_v^D/b_R$ 的四次范数有统一上盖，且在固定格距移位下的四次差趋零，在物理距离趋零下均方等度连续。对一个紧内光滑窗测试，$n_v^D$ 中的线性部分对应该窗的全格线性预测再条件化，归一后其二次范数随 $\sqrt v$ 趋零。另一部分即仅给出 $\Lambda$ 报告时的宏观预测，用 [替换 (1)](swap.md) 和 [固定盒白报告 (4)](../posterior.md#盒内逐站报告) 得二次矩极限。最后用收缩到 $z$ 的光滑概率窗逼近，得到 (8)。

取 [比熵 (7)](rate.md#全格报告的预测余量) 的边估计，先将有限二次表 $T_{i,J}$ 的参数换成实际标准化报告 $\zeta=Y_v/\sqrt v$，固定 $J$ 时代价 $o_J(v b_R)$。再对 $\Lambda$ 报告条件化。$T_{i,J}(\zeta)$ 和局部三次多项式都可测，故由 (6) 有
$$
   \limsup_R\sup_{i}
      \frac{\|r_{v,i}-v T_{i,J}(\zeta)n_v^D(x)\|_2}{v b_R}
         \le C_\alpha\left(\epsilon^{-b}J^{-\eta}
                                      +\epsilon^{3/2-2b}\right),    \tag{9}
$$
上确界仅取所述紧集内首端。三方向二次表的平方均值之和在先 $R\to\infty$ 后 $J\to\infty$ 时趋于 $3 I_3$。

求和 (9) 时要拉出这一平方均值。将紧内的格站按边长 $m$ 的不交格块分组，可先用紧内小立方的有限并，丢弃不满块的体积误差。将每块内的 $n_v^D(x)$ 换成该块固定站的值，固定 $m,J$ 时误差由上述四次等度连续控制。将 $\zeta$ 换成真标准噪声后，$T_{i,J}^2$ 的中心化块平均二次范数 $\le C_J m^{-3/2}$，再用 Cauchy 即可，毋须假设 $n_v^D$ 平移不变。先送 $R,m,J\to\infty$，再送 $\epsilon\downarrow0$，最后用 (7) 去掉紧内立方并的限制，得到
$$
       \frac{E|r_{\alpha s}|^2}{R^3(\alpha s)^2 b_R^2}
                         \longrightarrow
                     3I_3\int_D E M_{D,t\alpha^3}(z)^2\,dz .
$$
(7) 给 $s E|r_{\alpha s}|^2$ 统一上盖。由 $R^3s^3 b_R^2\to u$，换元 $w=t\alpha^3$ 再用 (5) 得 (4)。

## 反向热方程与超鞅

在报告的滤过下令 $dW_v^*=dY_v-m_v\,dv$，这是标准创新布朗运动。直接对
$$
              e^{\mathcal L_v(y)}
                    =E\exp(y\cdot\mathbf X-v|\mathbf X|^2/2)
$$
求导，它满足反向热方程，$\nabla\mathcal L_v(Y_v)=m_v$。因此
$$
  T_v=\mathcal L_v(Y_v)-\Phi_v(Y_v)+\int_0^v\mathscr R_a(Y_a)\,da
       =\int_0^v r_a\cdot dW_a^*+\tfrac12\int_0^v |r_a|^2\,da.      \tag{10}
$$
这里的 $T_v$ 只有时间下标，和 (9) 的局部表不同。由 (4)，$T_s$ 有界于 $L^1$ 且 $ET_s\to D(\mathcal L(Z)\Vert\gamma)$。$e^{-T_v}$ 为正局部鞅，故 $E e^{-T_s}\le1$，负部 $(T_s)_-$ 一致可积。

给定 $Y_s=y$，任意先验下的线性漂移在桥上消去，故 $Y_v$ 的条件路径律恰为 (1) 的桥。由 Jensen 和 (10)，
$$
       a_s=E\exp\{-E[T_s\mid Y_s]\}\le E e^{-T_s}\le1 .             \tag{11}
$$
此处各积分先按非负函数作，无需预设指数矩。由 [反向稿 (2)](reverse.md)，$E_{\mathbb P_s}|J_s|\to0$，并且
$$
          T_s-\{\mathcal L_s(Y_s)-\Phi_s(Y_s)\}\to0
                                 \quad\text{在 }L^1\text{ 中}.        \tag{12}
$$

## 读出白噪声

取有限组 [反向稿 (9)](reverse.md#在四次势下看三次统计量) 的 $(f,c)$，组成向量 $H_v$ 及导数矩阵 $p_v^*=\nabla_y H_v$，这里星号是名称的一部分。定义
$$
 \begin{split}
       O_v&=\int_0^v p_a^*(dY_a-P(a,Y_a)\,da),\\
       B_v&=\int_0^v p_a^*(p_a^*)^\top\,da,\qquad
       \Sigma_{(f,c),(f',c')}=\tfrac u6\langle S c,S c'\rangle\int f f'.
 \end{split}
$$
由 Itô 公式和该稿 (9)，$O_s-H_s\to0$、$B_s\to\Sigma$，均在 $L^1$ 中。

在实际律下，写 $\mathsf A$ 为[远磁荷表](../vertex.md)，它和格边输入协方差矩阵 $A$ 不同。由 [三阶统计量 (2)–(3)](../edge.md)，$H_s$ 随同真实场有联合极限
$$
             H(f,c)=\tfrac u6\langle c,\mathsf A\rangle X(f)
                                  +\sqrt{u/6}\,W_{S c}(f),         \tag{13}
$$
$W_{S c}$ 的协方差按表空间的内积取，且整组独立于 $X$。确实该稿的报告为 $Y_s/s$，因此按 $sI$ 取 Wick 次数的 $H_s$ 恰是该稿读数乘 $s^3\ell_R/6$。将 $sI$ 换成 $Q_s$ 多出一次项，二次范数至多 $C b_R R^{3/2}s^{5/2}\to0$，因为 $C_R:A$ 的二次范数为 $O(R^{3/2})$。

对任意 $T_s$ 和这些读数的联合弱极限 $(T,H)$，有
$$
          E[e^{-T} f_0(H)]\le E f_0(N_\Sigma)
                \quad(f_0\ge0\ \text{有界连续}),                   \tag{14}
$$
其中 $N_\Sigma$ 为中心高斯、协方差 $\Sigma$。证明时不需 $e^{-T_v}$ 已知为真鞅。固定 $\delta>0$，在 $B_v$ 首次不能满足 $B_v\prec\Sigma+\delta I/2$ 时停止。对 $B\preceq\Sigma+\delta I/2$ 令
$$
                 F(o,B)=E f_0(o+N_{\Sigma+\delta I-B}).
$$
其沿矩阵方向的导数是相应二阶空间导数收缩的负一半。由 $dO_v=p_v^*dW_v^*+p_v^* r_v\,dv$ 和 $d e^{-T_v}=-e^{-T_v}r_v\cdot dW_v^*$，停止后的 $e^{-T_v} F(O_v,B_v)$ 是非负局部鞅。故终点在未停事件上的期望至多 $E f_0(N_{\Sigma+\delta I})$。$B_v$ 单调，$B_s\to\Sigma$，所以停止事件概率趋零。将非负终点量先截断再传弱极限，令截断增大，得到
$$
                E[e^{-T} F(H,\Sigma)]\le E f_0(N_{\Sigma+\delta I}).
$$
最后令 $\delta\downarrow0$，由非负性得 (14)。

## 唯一确定余下的似然

在一族可数稠密的光滑紧内窗上取 $c=\mathsf A_J$，为远磁荷表按三起点直径 $J$ 的截断。由 (13) 及 $\|\mathsf A\|_2^2=6 I_3$，先送 $R\to\infty$ 后送 $J\to\infty$ 时，$H_s(f,\mathsf A_J)/\sqrt t$ 的极限为 $Z(f)$，在 (13) 的共同实现中按二次范数收敛。相应 $N_\Sigma/\sqrt t$ 的极限是标准白噪声。可沿所取原列取充分慢的 $J=J(R)\to\infty$ 定义 $Z_R$。具体可先保留前 $n$ 个窗，以 $J=n$ 使联合律和 (13) 的有界 Lipschitz 距离误差在所选足够大 $R$ 后小于 $1/n$，同时使 $O_s-H_s,B_s-\Sigma$ 的期望范数小于 $1/n$。随 $n$ 递增取这些阈值，用每段的 $J$ 即可。对任意额外固定有限窗可预先加入可数族中。等价地，始终按两个先后极限陈述。

$T_s$ 紧。对任意抽出的联合极限，(14) 给
$$
                   E[e^{-T}\mid Z]\le p(Z)^{-1}.                    \tag{15}
$$
事实上先对有限窗用 (14) 后送 $J\to\infty$，或对上面的对角组重复停止论证。有限投影的不等式可按递增柱集代数传递到白报告的全部坐标。$T$ 可积，因 $T_s$ 的一次绝对矩有界。由负部一致可积、(4) 与 Jensen，
$$
 \begin{split}
        D(\mathcal L(Z)\Vert\gamma)
            &= E\log p(Z)
               \ \le\ E[-\log E(e^{-T}\mid Z)]\\
            &\le ET\ \le\ \liminf_R ET_s
                = D(\mathcal L(Z)\Vert\gamma).
 \end{split}
$$
故条件 Jensen 为等式，$T=\log p(Z)$ 几乎处处。此辨认对每个子列都成立，且 $T_s$ 正部的一次矩也收敛，故 $T_s$ 一致可积。结合 (12) 得 (2) 第二行和 (3)。

由 (11) 的被积量、(12) 及 $E_{\mathbb P_s}|J_s|\to0$，
$$
         \exp\{-E[T_s\mid Y_s]\}\Longrightarrow p(Z)^{-1}.
$$
极限均值为一，(11) 迫使 $a_s\to1$，且该族一致可积。由
$$
      \log(d\mathbb P_s/d\mathbb Q_s)(Y_s)
                            = E[T_s\mid Y_s]+\log a_s
$$
及 (4) 得 (2) 第三行。最后以 $a_s^{-1}\exp\{-E[T_s\mid Y_s]\}$ 换测度，利用一致可积，得到 (2) 第四行。证毕。

本稿得到格边报告相对一个可直接积分的参考律的随机似然极限。参考律本身的归一常数趋于一，不需要知道切线。似然的极限仍依赖 $X$，还没有证明它随格距的选择无关。
