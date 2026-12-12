# 两个共同导子的单磁图收敛

在[共同代数 (1)–(9)](common.md) 与[两项估计 (1)–(4)](approach.md)的候选输入下，固定任一实际切线。$m_t^x=u_{X(x,t)}$，$m_t(f)=P_t \xi(f)$，$f$ 实光滑紧支，$q(y)=|y|^2/2$，$Q_x=L_{q(\cdot-x)}$。记 $\mathsf D=[A,Q]$、$\mathsf K_i=2[B_i,Q]$ 为共同代数稿给出的导子，原始面窗上的取值按闭包。下文在同一个 $L^2(\pi)$ 内。

## 结论

某个 $\epsilon>0$ 下有
$$
 \boxed{\begin{aligned}
   \|\mathsf D m_t(f)-\mathsf D\xi(f)\|_2
       +\sum_i\|\mathsf K_i m_t(f)-\mathsf K_i\xi(f)\|_2
      &\le C_f t^\epsilon,\\
   \mathsf D\xi(f)&=\xi(-\operatorname{div}(x f))+V(f),\\
   \mathsf K_i\xi(f)&=\xi(-\operatorname{div}(v_i f))+2V(x_i f),
                   \qquad v_i(x)=2x_i x-|x|^2 e_i .
 \end{aligned}}                                                     \tag{1}
$$
更准确地，记 $Z_t(f)=Z_{|z-y|^2}(F_{t,f})$，$F_{t,f}=\int f(x)X(x,t)\,d^2x$，则
$$
 \boxed{\qquad
    \|Z_t(f)-V(f)+q_X(t)\xi(f)\|_2\le C_f t^\epsilon .
       \qquad}                                                     \tag{2}
$$
这里 $q_X(t)$ 取 [03 单腿公式 (1)](../../20261211-ising-c4-03-even-channel/plane/strong.md) 中的绝对标定。故无论它本身是否收敛，(1) 都没有接触歧义。另有
$$
      Y_t(f)=\int f(x)Q_x m_t^x\,d^2x\in\operatorname{Dom}A,\qquad
                    \|A Y_t(f)\|_2\le C_f t^\epsilon .             \tag{3}
$$
相比[弱对易子 (4)–(5)](bracket.md)，这里处理了直接作用于预测读数的算子乘积。估计都可在包含 $f$ 支撑的固定紧片上取常数乘有限阶导数范数。

## 逐环改回磁点

先证对每个 $f$，有一个有界数 $c(t)$ 使
$$
         Z_t(f)=V(f)+c(t)\xi(f)+O_{L^2}(t^\epsilon).
                                                                    \tag{4}
$$
下面只需 $c(t)$ 有界，最后单独校准。

[两项估计 (1)](approach.md) 的 $U_t^x$ 用 [03 局部奇函数压缩 (2)–(5)](../../20261211-ising-c4-03-even-channel/plane/strong.md)。其中该稿 (3) 的 $c_t$ 可直接取与固定远窗的配对除以该远窗的磁二点积分，按该稿 (5) 后的逐档磁混合有一致上界。故 $\int f(x)U_t^x\,d^2x$ 等于一份有界倍数的 $\xi(f)$ 加 $O_{L^2}(t^\epsilon)$。只剩 $y$ 靠近 $x$ 的部分。取 $r\ge C_1 t$，将这部分与原始磁腿在相同距离档之差记为
$$
 E_{t,r}(f)=
    \int f(x) Z_{\eta_{t,r}^x w_r}(F_t^x)\,d^2x
                   -\tfrac12 J(f(y)w_r(y,z)).
$$
$r<C_1 t$ 的原始磁腿尾部按[速度 (6)](velocity.md)总费用至多 $C_f t^{1-\beta}$。

先取 $r\le1$。用 $\psi\ge0$ 为支在半宽 $b$ 片内的光滑概率窗，以 $r^{-2}\psi((x-u)/r)d^2u$ 在磁点作连续分割；第二项中是 $y$。在中心 $u$、长度 $r$ 的单位下，记前稿 (3) 中的两个向量为 $N_{\tau,u,r},N_{0,u,r}$，$\tau=t/r$，磁单位按 $g(r)$ 换算。则
$$
 E_{t,r}(f)=g(r)\int
          (N_{\tau,u,r}-N_{0,u,r})(\psi(\cdot) f(u+r\,\cdot))\,d^2u .
                                                                    \tag{5}
$$
确实空间面积与 $r^{-2}$ 抵消，$Z$ 在高度应力积分与平方标记合用时没有多余尺度因子，见[前稿 (2) 后](approach.md)。$J$ 按[速度稿 (6) 后的换元](velocity.md)有相同的单位。固定 $t$ 的磁点积分可在固定小壳上作，一切算子交换先用分离端的有限和逼近；前稿 (1)–(3) 给各次和的上盖。

在 (5) 把 $f(u+r\,\cdot)$ 换成 $f(u)$。按前稿 (3) 末行，二次费用至多 $C_f r g(r)(t/r)^\gamma$，总和有正幂。剩余为 $\int f(u)H_{t,r}(u)\,d^2u$，其中
$$
       H_{t,r}(u)=g(r)(N_{\tau,u,r}-N_{0,u,r})(\psi).
$$
这些读数随 $u$ 平移，翻号奇，二次范数至多 $C g(r)(t/r)^\gamma$，给出半宽 $v\ge r$ 面片后的二次残差至多 $C g(r)(r/v)^p$。两界插值，固定 $\beta<p'<p$，缩小 $\gamma'>0$ 后有
$$
   \|H_{t,r}\|_2\le C g(r)(t/r)^{\gamma'},\qquad
   \|(1-\Pi_v^u)H_{t,r}(u)\|_2
          \le Cg(r)(t/r)^{\gamma'}(r/v)^{p'} .
$$
于是再按同一压缩引理，得到
$$
 E_{t,r}(f)=c_{t,r}\,\xi(f)+
      O_{L^2}\big(C_f(t/r)^{\gamma'}r^{\epsilon_1}\big),
                 \qquad |c_{t,r}|\lesssim(t/r)^{\gamma'} .
$$
这里把先前测试窗替换的误差并入，$\epsilon_1>0$ 相应缩小。$r$ 与一可比时可直接取 $c_{t,r}=0$，不用小尺度压缩。各系数绝对和有界，误差和为 $O_f(t^\epsilon)$，取 $0<\epsilon<\min(\gamma',\epsilon_1)$。

对 $r>1$，先将 $f$ 分到固定个小片，每个半宽至多 $b$，按片平移并放大单位为 $r$。这时不取连续分割，直接由前稿 (3) 首行及末行得
$$
        \|E_{t,r}(f)\|_2
             \le C_f r^2 g(r)\min(r^{-2+\rho/2},\ r(t/r)^\gamma).
$$
第二项多出的 $r$ 来自测试窗的一阶范数。第一项乘回以后至多 $C_f r^{\rho/2-\alpha}$，其中 $\rho<1<2\alpha$。插值求和得全部远端也为 $O_f(t^\epsilon)$。这就证明 (4)。

## 校准与二次切向速度

由共同代数稿与 [03 单腿公式 (1)](../../20261211-ising-c4-03-even-channel/plane/strong.md)，
$$
 \mathsf D m_t(f)-\mathsf D\xi(f)
     =(c(t)+q_X(t))\xi(f)+O_{L^2}(t^\epsilon).
$$
与 $\xi(f)$ 配对。按共同代数的反对称性，左边的配对为
$$
        -\langle m_t(f)-\xi(f),\mathsf D\xi(f)\rangle
                      =O_f(t^{1-\beta}).
$$
故取任意一枚非零正窗就能校准这份系数。事实上即使 (4) 只对每枚窗分别给有界系数，相同配对也直接给该窗的 (1) 首项和 (2)。只用 $\|\xi(f)\|_2$ 在固定 $f$ 时有限；若该范数为零，系数项自身消失。若要求统一有限阶导数上盖，用前述取同一远窗压缩得到的系数，与 $f$ 无关。

对 $\mathsf K_i$，在固定 $x$ 的 $m_t^x$ 上先局部展开切向速度 $v_i$。常数项给水平导数；一次项是 $2 x_i$ 倍的伸缩加一项绕 $x$ 的面旋转。后者作用于 $m_t^x$ 为零，由绕该点刚体旋转。二次余项以 $x$ 为中心，在 $t$ 的单位下用[共同代数稿](common.md)的通量二次上盖，二次范数至多 $C t g(t)$。平方标记的修正权为 $2 y_i|z-y|^2$，写成 $2x_i |z-y|^2$ 加 $2(y_i-x_i)|z-y|^2$。后一项以 $t$ 为单位后，同样由[预测单腿 (1)](prediction.md)在 $y$ 端多乘 $s$ 的可和版本，费用至多 $C t g(t)$。因此
$$
 \mathsf K_i m_t(f)
     = m_t(B_{v_i} f)
         +2[\mathsf D m_t(x_i f)-m_t(B_x(x_i f))]
                          +O_{L^2}(t g(t)).
$$
结合已证的伸缩式即得 (1)。这里 $B_v f=-\operatorname{div}(v f)$。旋转项亦可由 [03 单腿公式 (1)](../../20261211-ising-c4-03-even-channel/plane/strong.md)对线性速度的积分版本估计，不需要对磁点定义面内导数的闭包。

## 作用于对易子中的一项

$A m_t^x$ 有与 $m_t^x$ 同一分离几何的有界壳代表。由[共同代数 (9)](common.md)，$Q_x m_t^x$ 属于 $A$ 的算子域，固定高度时可在图范数中对 $x$ 积分。用 $[A,B_i]=\partial_i$ 和 $A m_t^x=-\partial_t m_t^x$ 得
$$
          \mathsf D m_t(f)=m_t(B_x f)+A Y_t(f)+Y'_t(f).
                                                                    \tag{6}
$$
为得到 (3) 的正幂，给[弱对易子 (4)](bracket.md) 的极限补上收敛速率。先给出一个仅用 (1)、(6) 的检验。设 $H_t=\mathsf D m_t(f)-m_t(B_x f)$，则 $H_t=V(f)+O_{L^2}(t^\epsilon)$。由 $Y_0=0$ 及 (6)，
$$
                     Y_t(f)=\int_0^t P_{t-s} H_s\,ds.
$$
要估 $A Y_t$ 需控制 $H$ 的时间模及 $V(f)$ 的高能尾部，不能只用强连续性得正幂。现分别给这两项估计。

首先，
$$
   \|(1-P_s)V(f)\|_2\le C_f s^{\epsilon_2}
                                     \qquad (0<s\le1) .            \tag{7}
$$
一种证明是按[磁标记 (4)–(6)](aperture.md)以有限高度的条件协方差逼近。给出误差依赖。把[速度 (6)](velocity.md)的距离截在 $d\le r\le d^{-1}$，尾部 $O_f(d^{\epsilon_3})$。每个 $r$ 档以 $r$ 为单位，按半宽为小固定数的分片，磁端与应力端互隔。分片数、支撑及测试权范数、单位换算系数均只付 $C_f d^{-M}$，某个有限 $M$。在各片把应力高度取为 $\sigma$，代价 $O(\sigma^\kappa)$。把一次标记积分换成宽 $h$ 的有限磁端，代价至多 $C\sigma^{-M'} h^\gamma$。确实应力在固定片上有 $C\sigma^{-3}$ 的有界壳；[03 曲线稿 (1)–(2)](../../20261211-ising-c4-03-even-channel/curve.md) 的测度逼近、[相对梯度 (2)](../../20261211-ising-c4-05/energy/rank.md) 在水平分离处的确定 Hölder 模，按[两项估计末节](approach.md#恢复一次标记) 的同一网格证明给出这一费用。磁端与应力端的张量和可直接按 $y$ 参数在磁端小片上展开，因应力权的导数有统一上盖。取 $\sigma=d^L$，再取 $h=d^{L'}$，$L,L'$ 依次充分大，得到总二次误差 $O_f(d^{\epsilon_4})$。

这个近似量为正高度预测或两份预测的乘积的积分。其 $A^{1/2}$ 范数至多 $C_f d^{-M_1}$，$M_1$ 有限。因为每一预测都可取离面至少 $c r\min(h,\sigma)$ 的有界壳，范数及所有标定为 $d^{-1}$ 的有限幂，先留一半高度用 $\|A^{1/2}P_l\|\lesssim l^{-1/2}$，再用 [05 链式法则](../../20261211-ising-c4-05/energy/chain.md) 对有界乘积。对有限近似用 $\|(1-P_s)v\|\le C\sqrt s\,\|A^{1/2}v\|$，再取 $d=s^\lambda$，$\lambda>0$ 充分小，得 (7)。

其次，$H_s$ 在 $s\in[t/2,t]$ 可微，导数范数至多 $C_f t^{-M_2}$，某个 $M_2<\infty$。确实固定 $x$ 和此高度段内可取一份共同的正高度壳，导数上确界至多 $C g(t)/t$。以 $t$ 为单位，用[共同代数 (1)](common.md) 的作用值上盖，仿射速度平移中心的常数项最多再付 $C_f/t$。二次空间中的微分由位置变化在同一有界壳上的上确界微分给出。

将 (6) 的积分解写成
$$
        A Y_t=(1-P_t)H_t+
            \int_0^t A P_{t-s}(H_s-H_t)\,ds .
$$
严格地可先去掉上端一小段，用 $A$ 的闭性再恢复，差额按下述上盖绝对可积。第一项由 (7) 和 $H_t$ 的上盖有正幂。第二项在 $t-s\le t^L$ 处按导数界及 $\|A P_l\|\lesssim l^{-1}$ 花 $O_f(t^{L-M_2})$，其余按 $C_f t^\epsilon(1+|\log t|)$。取 $L>1+M_2$，缩小 $\epsilon$ 即得 (3)，同时 $Y'_t=V(f)+O_{L^2}(t^\epsilon)$。

(1) 可传递只在两端各用一次导子所得的弱交换差。它没有将任意一个二次像放入另一个导子的域，也未证该交换差的符号。
