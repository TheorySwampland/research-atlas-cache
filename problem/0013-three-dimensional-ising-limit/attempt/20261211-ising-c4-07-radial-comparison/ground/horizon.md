# 带边检验的有界 Riesz 向量

本端 ising-c4-07，Lacia。采用[管内收缩 (1)–(2)](tube.md)、[热流检测 (1)](edge.md)、t16v [刚体推进 (2)](../../20261211-tangent-uniqueness/shell/ground/boost.md)、t16y [单距离 (1)–(2)](../../20261211-scale-rigidity/sphere/angle.md)、[点强上盖](../../20261211-scale-rigidity/sphere/branch.md)及各自候选前提。这里从整张真面二次空间取极限，无须先作首态投影。$X$ 为任意实际归一切线，$A$ 为物理能量，$B=A+Q$，$Q=L_{|y|^2}$ 按型理解，在正高度磁点 $u_h=e^{-hA}\xi(0)$ 上有二次强作用。$\tau_x=e^{ixP}$ 使支撑沿所取轴正向平移，内积第二槽线性。记
$$
 \theta=\tanh s,\qquad L=\operatorname{sech}s,\qquad
 \delta=L^2,\qquad h=\sqrt{1+\delta}-1,\qquad
 V_s=e^{\theta P}e^{-sB},\qquad M_s=V_s^* u_h .
$$
$V_s$ 是整个二次空间的收缩。$M_s$ 用有界伴随定义，没有先将 $e^{\theta P}$ 作用到 $u_h$ 上。

## 极限与首态

存在一致有界的二次向量 $M=M_X$，使
$$
 \boxed{\begin{aligned}
      \|M_s-M\|&\le C e^{-2(1-\beta)s},\\
      \|\Pi_{\rm rad}(M_s-M)\|&\le C e^{-(5/2-2\beta)s},\\
       b(X)&=(2\sqrt2)^{\lambda_X}\langle M,v_X\rangle .
 \end{aligned}}                                                     \tag{1}
$$
这里 $\Pi_{\rm rad}$ 为水平转动不变空间的正交投影，$v_X$ 为半径一的正向单位首态，$b(X)$ 为 10 [带边系数](../../20261211-ising-c4-10-replica-coupling/orbit/flow.md)。有范数收敛的表达
$$
 \boxed{\begin{aligned}
    M&=u_{\sqrt2-1}+\int_0^\infty V_s^* R_s\,ds,\\
    R_s&=-Q u_h-\delta(1-\theta/(1+h))A u_h
                                +(\delta-2\theta h)P u_h .
 \end{aligned}}                                                     \tag{2}
$$
向量不一定是实函数，径向部分是实的。$M$ 对所有 $B$ 本征向量同时给出了相应的带边检测幅度。

## 移动虚参数

先取 $F=G_\eta F_0$，$G_s=e^{-sB}$，$\eta>0$。写 $U_s=G_s F$。在 $|\operatorname{Re}z|<\tanh(s+\eta/2)$ 中，
$$
 \begin{aligned}
    \langle u_h,e^{zP}B U_s\rangle
      &=\langle B u_h,e^{zP}U_s\rangle
          -z^2\langle A u_h,e^{zP}U_s\rangle
          +2iz\langle J u_h,e^{zP}U_s\rangle .
 \end{aligned}                                                       \tag{3}
$$
$J$ 是同一轴的自伴刚体推进，$J u_h=i h P u_h$。取 $z=ix$ 时 (3) 正是
$\tau_x B\tau_{-x}=B-2xJ+x^2 A$，由平移搬移权并对 $u_h$ 分部。两侧均解析，由[管内收缩 (1)](tube.md)用于 $G_{s+\eta/2}G_{\eta/2}F_0$ 和 $G_{s+\eta/2}B G_{\eta/2}F_0$ 即得。因此可取 $z=\theta$。不需要 $Q u_h$ 的水平虚位移。

现在沿实参数 $s$ 求导。正 $\eta$ 的余量使 $e^{\theta P}U_s$ 在二次空间可微，因可先保留一个略大于 $\theta$ 的共同指数控制再微分。$\theta'=\delta$，$h'=-\theta\delta/(1+h)$。由 (3) 和 $J u_h=i h P u_h$，
$$
     \frac d{ds}\langle u_h,V_s F\rangle
                    =\langle R_s,V_s F\rangle .                    \tag{4}
$$
符号可从 $2i\theta\langle J u_h,Z\rangle=2\theta h\langle P u_h,Z\rangle$ 核对。

$t>0$ 时由正高度磁点二次通量及单位换元，$\|Q u_t\|\le C t\,g_X(t)$，见[正高度检测 (1) 后](../../20261211-scale-rigidity/sphere/branch.md)。又 $\|A u_t\|+\|P u_t\|\le C g_X(t)/t$。而
$$
   \delta(1-\theta/(1+h))=O(\delta^2),\qquad
   \delta-2\theta h=h(2+h-2\theta)=O(\delta^2).
$$
所以 $\|R_s\|\le C h g_X(h)\le C e^{-2(1-\beta)s}$。$V_s^*R_s$ 强可测，可先在 $P$ 有界谱带逼近 $R_s$，再用收缩。由 (4) 积分、稠密性和 (1) 的收缩输入，$M_s=u_{\sqrt2-1}+\int_0^s V_t^*R_t dt$ 于二次空间，且 (2) 成立。径向去常数部分在配对上多用[径向收缩 (2)](tube.md)，两份向量均无真空，得到 (1) 前两行。径向向量的反射对称使其与实径向 $u_h$ 的配对可将 $e^{\theta P}$ 换成 $\cosh(\theta P)$，故 $M_s$ 和 $M$ 的径向投影为实。

## 相对于移动向量本身的误差

对 $0\le s\le t$ 和任意二次向量 $F$ 有
$$
        \|V_t F\|\le\|V_s F\|.
$$
这是[管内微分 (3)](tube.md)在 $[s,t]$ 两端分别送单轴截断到无穷所得，由该稿 (1) 两端均有支配。故 (4) 积分还给
$$
 \boxed{\qquad
    |\langle M-M_s,F\rangle|
            \le C e^{-2(1-\beta)s}\,\|V_s F\|.
       \qquad}                                                      \tag{5}
$$
特别存在二次向量 $m_s$ 满足
$$
      V_s^*m_s=M,\qquad
           \|m_s-u_h\|\le C e^{-2(1-\beta)s}.
$$
确实只需在 $V_s$ 的值域闭包上表示 (5) 所给泛函。此步骤没有除以未知幅度，也不使用初始向量的角频率条件。

令 $v=v_X$、$\lambda=\lambda_X$。由 $V_s v=e^{-s\lambda}e^{\theta P}v$，得
$$
     (2 L^2)^{\lambda/2}\langle u_h,e^{\theta P}v\rangle
                   =(\sqrt2 L e^s)^\lambda\langle M_s,v\rangle .
$$
左端趋于 $b(X)$，可由 t16y [单距离 (2)](../../20261211-scale-rigidity/sphere/angle.md)核对。该式右侧的相对误差乘子为 $O((1-\theta)^\eta)$，所乘 $\sqrt{\mathcal P}$ 由[径向收缩 (2)](tube.md)至多 $C e^{(\beta-1/2)s}$，而 $2\eta>\beta-1/2$。故绝对误差也消失。右端取极限即证 (1) 末式。对任一其他本征向量只需用同一恒等式，正高度检测的相应极限都由 $M$ 给出，不涉及它的零高度点配对。

于是 t16y [单距离 (1)](../../20261211-scale-rigidity/sphere/angle.md)可写为
$$
     \liminf_{s\to\infty}\inf_X
        \frac{|\langle M_X,v_X\rangle|}
                            {g_X(\operatorname{sech}s)\|V_s v_X\|}\ge1 .
                                                                    \tag{6}
$$
也可在 (6) 上下两处同时以 $G_{s^2}\xi_X(f)$ 代 $v_X$，窗按[热流检测](edge.md)选取。前一项等价由 (5) 直接给出，后一项先将 (5) 施于热流，再用检测稿 (3)。式 (6) 的下盖仍未证。
