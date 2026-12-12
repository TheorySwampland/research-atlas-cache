# 高质量尾的分数阶与第三条线以外

本端 ising-c2-08，Lacia。采用[高质量自旋尾](../rotation/tail.md)、[径向一槽](../rotation/radius.md)的候选上游与附加条件，特别取伸缩不变概率、有限剪切系数 $D$、$\|d\|=1,\ Cd=0,\ Cv_1\in L^2$。$X=|y|,\ a_j=\|\Pi_j e\|^2$，$E=(1+m^2)R_1 N-e$。用 $\partial=m\partial_m$ 区分伸缩微分与常数 $D$。下文也使用[三阶端点](endpoint.md)的卷积输入。

## 两头的自旋次幂

给定 $0<\delta<1$，假设
$$
                  C_\delta=\int_0^\infty m^\delta\|E(m)\|^2dm<\infty .
$$
则
$$
 \boxed{\begin{aligned}
       &\mathbb E X^{3+\delta}<\infty,\qquad
                   \sum_j |j|^{1+\delta}a_j<\infty,\\
       &\sup_{R\ge1}R^{3-\delta}\sum_{|j|>R}a_j=\infty .
 \end{aligned}}                                                     \tag{1}
$$
而且[卷积稿](../helicity/convolution.md)中的 $p$ 全纯延拓到整个 $|\Im\xi|<3/2+\delta/2$，$p(3i/2)=-D$ 在开带内成立。这里 $\delta>0$ 是额外假设，未由普通二次可积推出。若只用 $C_0<\infty$，(1) 的零指数版本由[三阶矩](moment.md)及[自旋尾式 (4)](../rotation/tail.md#去掉相位的一次项)给出。

记
$$
 \begin{gathered}
   A_m=(e^{2iS\arctan(1/m)}-I)e,\qquad
    D_m=\tfrac12\|A_m\|^2,\qquad L_\delta=\int m^\delta D_m\,dm,\\
   F=(1+m^2)n-1,\qquad
    n=\langle e,N\rangle,\qquad B_\delta=\int m^\delta F\,dm .
 \end{gathered}
$$
$B_\delta,L_\delta,C_\delta$ 在本页按**加权全轴**读取，后文以函数形式 $B(R),L(R),C(R)$ 指相应的普通尾积分。由[自旋尾式 (1)](../rotation/tail.md#一次积分的正号)，
$$
 \begin{aligned}
     &B(R)=\int_R^\infty n\,dm+\mathbb E[X^3H_*(R/X)]>0,\\
     &L(R)\le2C(R),\qquad 2B(R)\le C(R)
                                                \qquad(R\ge1).
 \end{aligned}
$$
将尾积分乘 $\delta R^{\delta-1}$ 再积分，先由 $D_m\ge0$ 得 $L_\delta<\infty$。再由 $F+D_m=\langle A_m,E\rangle$ 及 Cauchy 得 $m^\delta F$ 绝对可积。因而可以将 $B(R)$ 的等式按同一权积遍全轴，右边均为非负，得到
$$
      \boxed{\quad
        B_\delta=\frac\pi2\tan\frac{\pi\delta}2
           \left(\frac{\mathbb E X^{1+\delta}}\delta+
                       \frac{\mathbb E X^{3+\delta}}{2+\delta}\right).
              \quad}                                               \tag{2}
$$
这里首式对 $0<R<1$ 亦成立，由[主项式 (3)](phase.md#真长度投影和自旋方向)直接积分。第一份常数为
$\int_0^\infty \tfrac12 u^{\delta-1}\log((1+u)/|1-u|)du
       =\pi\tan(\pi\delta/2)/(2\delta)$。
第二份为
$$
    \delta\int_0^\infty u^{\delta-1} H_*(u)\,du
     =\int_0^\infty u^\delta
        \left(\frac u2\log\frac{1+u}{|1-u|}-1\right)du
                =\frac{\pi}{2(2+\delta)}\tan\frac{\pi\delta}2 .
$$
首个等号用 $H_*(u)\asymp\min(u,1/u)$ 分部。常数可用[慢权计算](moment.md#自旋慢权矩的系数)中的 $U_\alpha$，其积分在 $0<\Re\alpha<2$ 全纯，代 $\alpha=1+\delta$ 即可。第一份可在 $u=1$ 两侧分部再用同一余切积分。于是 (2) 给位置矩。对 $L_\delta$ 的每个非零自旋行按 $m=2|j|/u$ 换元，除 $(2|j|)^{1+\delta}$ 后趋于 $\int_0^\infty(1-\cos u)u^{-2-\delta}du>0$，支配上盖用 $C\min(u^2,1)$ 作分子。这证明 (1) 首行。

末行须使用[带号消去](../pencil/shift.md)。反设该上确界有限，按二幂求和有 $e\in\operatorname{Dom} S$ 及
$$
    K_R=R^{-1}\sum_{|j|\le R} j^4a_j+
                           R\sum_{|j|>R} j^2a_j=O(R^\delta).
$$
但 $R^\delta C(R)\to0$，与[自旋尾式 (5)](../rotation/tail.md#去掉相位的一次项)给出的
$\liminf_{R\to\infty} K_R C(R)>0$ 冲突。更一般地，只要 $e\in\operatorname{Dom} S$，便有 $\int_1^\infty R^{\delta-1}/K_R\,dR<\infty$，同一不等式即可。

## 两个正交投影

除 (2) 外，恒有
$$
 \frac{(B_\delta+L_\delta)^2}{C_\delta}
          \le 2L_\delta-\int_0^\infty m^\delta D_m^2dm<2L_\delta .
                                                                    \tag{3}
$$
特别 $C_\delta>2B_\delta$。若
$$
     G_\delta=\int_0^\infty m^\delta
                   \|(\partial+(1+\delta)/2)E\|^2dm<\infty,
$$
则 (3) 左端还可加
$$
                  \frac{((1+\delta)L_\delta-B_\delta)^2}{4G_\delta}.
                                                                    \tag{4}
$$
两式也允许 $\delta=0$，取 $B_0=(\pi^2/4)\mathbb E X$。证明时对复 Hilbert 空间取实内积。按[主项 (2)](phase.md)逐质量有 $\langle e,E\rangle=0$，故 $A_m$ 投到 $e^\perp$ 后平方范数为 $2D_m-D_m^2$，与 $E$ 的加权内积为 $B_\delta+L_\delta$，即得 (3)。$L_\delta>0$ 由普通尾中的 $B(R)>0$。若 $G_\delta$ 有限，则 $E$ 与 $(\partial+(1+\delta)/2)E$ 正交，对数质量坐标的酉变换将后者变成一阶导数即可。两向量均非零。由[径向一槽 (6)](../rotation/radius.md#相位和导数的相容性)，
$$
 \begin{aligned}
     (\partial-1)F&=2\langle A_m,\partial E\rangle,\\
     2\int m^\delta\langle A_m,(\partial+(1+\delta)/2)E\rangle dm
                            &=(1+\delta)L_\delta-B_\delta .
 \end{aligned}
$$
第二式可用对数质量紧窗去截断，$m^\delta F$ 的绝对可积性消去窗导数项。两向量投影的平方和给 (4)。对 $0\le\delta'<\delta$，从 $C_\delta<\infty$ 已可得 $G_{\delta'}<\infty$，只需[重权式 (2) 前后的对数带插值](weight.md#相位微分消项)，零阶带上界改用 $m^{\delta/2}$，高阶仍用 $(1+m^2)^{-1/2}$，在小质量上不必插值。

## 过第三条线

写 $s=3/2-i\xi$。由[卷积端点 (4)](../helicity/endpoint.md#三阶矩有限时的边界检验)，
$$
    f(\xi)+g(\xi)=\frac{4\cos(\pi s/2)}{1-s}
                          (d,\nu(X^s)u_t(s)) .
$$
$2<\Re s$ 的每个紧片上有
$\|\nu(X>R)^{1/2}u_t(s)\|\le C R^{-3/2}(1+\log R)^{\Re s-2}$，见[位置尾的右边界](../helicity/slit.md#传递的右边界)。由 (1)，$d$ 一侧还给 $O(R^{-(3+\delta)/2})$。故将内积按二幂位置环分开，在 $2<\Re s<3+\delta/2$ 紧片绝对一致收敛，原式通过 $\Re s=2$ 的延拓沿用卷积端点稿。特别 $f+g$ 在 $s=3$ 邻域全纯且取零。

还要验证 $L_+$ 本身跨得过 $\xi=3i/2$。由[径向二次型 (3)](../radial.md#二次型与额外上界)和 $u_t,u_w$ 在 $\Re s>1/2$ 的有界全纯性，
$$
       2p=s(3-s)\langle u_t(3-\bar s),u_t(s)\rangle,\qquad
       2q=(s-1)(2-s)\langle u_w(3-\bar s),u_w(s)\rangle
$$
已在 $|\Im\xi|<1$ 全纯。再由[卷积式 (1)、(3)](../helicity/convolution.md)的 $f=2(p-q)+\mathcal K f$，同样给 $f$ 这个开带，因为实轴卷积对 $|\Im\xi|<1$ 全纯。对 $h=f,p+q$，在 $1<\Im\xi<2$ 采用[一次移线式](../helicity/endpoint.md#一条不需联合谱的同余式)
$$
             \mathcal K h(\xi)=
                        \int k(\xi-t)h(t)dt+4h(\xi-i).
$$
此等式先在 $1<\Im\xi<3/2$ 成立。右边在更宽开带全纯，实轴积分仍由卷积稿 (3) 的迅降分子及 Gamma 上盖控制。故 $L_+=\mathcal K f-2\mathcal K(p+q)+D$ 通过了该线。由 $4p=f+g-L_+$ 和实轴偶性得所称开带。$p(3i/2)=-D$ 沿用 $L_+(3i/2)=4D$。

## 去掉三半阶通道的零点

最后只需 $C_0<\infty$ 及[三阶端点](endpoint.md)的内侧极限，不再要求 $\delta>0$。在 $\Re s>1/2$ 置
$$
           v(s)=\frac{s}{s-1}(u_t(s)-d).
$$
由[三半阶约化 (2)](../ward/trace.md#正长度上的微分与约化)，$u_t$ 在 $d$ 的分量恒为 $d$。又 $u_t(1)=d$，$\|u_t(s)\|\le\sqrt D$。故 $v$ 在 $1$ 的奇点可去，且 $\|v(s)\|\le\sqrt{D-1}$，对各标量方向使用半平面的 Schwarz 引理即可，$s\mapsto(s-1)/s$ 正是将该半平面送到单位圆盘并在 $1$ 消失的映射。

在 $1/2<\Re s<5/2$，
$$
    2p(\xi)=s(3-s)+(s-1)(2-s)
                      \langle v(3-\bar s),v(s)\rangle .
$$
因此最后一个内积的标量延拓在 $s\uparrow3$ 时趋于 $D$。特别 $D>1$，且 $\|v(3)\|<\sqrt{D-1}$。若在内点取等，最大模原理迫使 $v$ 恒定，该内积就会恒为 $D-1$。

若 $v$ 另能全纯延拓到 $\Re s>0$，则沿实轴必有
$$
       \boxed{\qquad \liminf_{r\downarrow0}\|v(r)\|
                                    >\frac D{\sqrt{D-1}} .\qquad}
$$
确实此时上述内积按向量公式继续到 $0<\Re s<3$，用 Cauchy 及 $v(3)$ 的严格上界即可，包括 $v(3)=0$ 时下极限为无穷。

这给出不预设向量延拓的长度算子下界。用 $P_d$ 表正长度逐点投到常角向量 $d$，$\mathcal C$ 是归一余弦变换。则
$$
   \boxed{\qquad
     \|(I-P_d)\mathbf1_{\lambda>0}J_t\mathcal C\|_{
                  L^2(dr/r)\to L^2(d\lambda/\lambda)}
                       >\frac D{\sqrt{D-1}} .
         \qquad}
$$
范数取正轴光滑紧支测试的上确界，允许无穷。由[余弦尾式](../radial.md#内部长度)，扣除 $d$ 后该算子保持支撑上界。若范数有限，对截断幂 $\mathbf1_{r>\epsilon}r^{-s}$ 重复径向表示的证明，正长度 $\lambda>\epsilon$ 上的输出为 $\lambda^{-s}$ 乘在 $\Re s>0$ 全纯的向量，范数至多上述算子范数。具体在两端以紧支输入逼近，支撑比较给不同下截断的相容性，伸缩给齐次性，比较两份 $dr/r$ 范数即得上盖。在 $\Re s>1/2$ 可同时于普通长度二次范数逼近，故与原算子一致。此向量恰是 $-v(s)$。确实由[二次型稿](../radial.md#二次型与额外上界)的 $\mathcal C\mathcal H$ 等式取伴随，$\mathcal H\mathcal C F=r^{-1}\int_0^r F(t)dt-F(r)$。代入截断幂，在 $r>\epsilon$ 给 $s r^{-s}/(1-s)-\epsilon^{1-s}/(r(1-s))$。后项经 $J_t\mathcal H$ 并去掉 $d$ 后在 $\lambda>\epsilon$ 为零，前项给所称向量。于是若范数有限就有向量延拓，可用上式的严格下界。

单凭 $p$ 的延拓还不能推出 $v$ 有这样的向量延拓，也未从物理输入排除所需的范数增长。
