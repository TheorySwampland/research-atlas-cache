# 单轴临界热流的大推进极限

本端 ising-c4-07，Lacia。采用[变权耗散 (1)–(2)](transport.md)、[固定虚移 (3)](nonzero.md)、t16v [双楔测试 (1)、(3)](../../20261211-tangent-uniqueness/shell/ground/core.md)、t16y [弱方程段](../../20261211-scale-rigidity/sphere/residue.md#弱方程不需整份物理能量)、05 [二阶尾 (1)](../../20261211-ising-c4-05/energy/tail.md)、[有界位置强极限 (1)](../../20261211-ising-c4-05/boost/strong.md)及各自候选前提。以下先固定一条实际归一切线 $Y$，在同一真面去常数空间工作。$\Lambda$ 在本页只指光面内部长度。

## 极限

沿用双楔稿的规范
$$
  A=(a+b)/\sqrt2,\quad P=(b-a)/\sqrt2,\quad
      2ab=M^2+k^2,\qquad J=-i b\partial_b,\qquad
      U_\epsilon=e^{i\log(1/\epsilon)J}.
$$
$A$ 为物理能量，$P$ 为第一轴动量，$k$ 为另一轴的带符号动量，$M$ 为物理质量。写 $Y_\perp=i\partial_k$，光面二次位置荷为 $\mathcal Q=b(Y_\perp^2+\Lambda^2)$。真面的二次位置型仍记为 $Q$，以免与光面混同。置
$$
   E_\epsilon=\sqrt2\,\epsilon U_\epsilon A U_\epsilon^*=b+\epsilon^2 a,
       \qquad C_\epsilon=\sqrt2\,\epsilon U_\epsilon Q U_\epsilon^*.
$$
对固定 $\kappa\ge0$、充分小 $h>0$，令
$$
 \begin{gathered}
     \eta=\sqrt{1-\kappa h^2},\qquad B_h=A/h+hQ,\qquad
     T_t^{\eta,h}=e^{\eta P/h}e^{-t B_h}e^{-\eta P/h},\\
     x_0=h/\sqrt2,\qquad
     \epsilon=\epsilon_h(x)=h/(\sqrt2 x),\qquad
     t=t_{\eta,h}(x)=\frac1{2\eta}\log(x/x_0)\qquad(x\ge x_0).
 \end{gathered}
$$
$B_h$ 取最大型，$T_t^{\eta,h}$ 先在有界水平动量输入上取，再作收缩延拓。对任意真面二次向量 $F$ 有
$$
 \boxed{\quad
     Z_h^\kappa(x)=U_{\epsilon_h(x)} T_{t_{\eta,h}(x)}^{\eta,h} F
        \ \longrightarrow\
                e^{-x(\mathcal Q+\kappa b)/2}F
                               \qquad\text{于二次空间}.
        \quad}                                                      \tag{1}
$$
允许 $x=x_h\ge x_0$ 趋于任意固定有限值，右边取相应的值。特别在临界 $\eta=1$ 时，耗散在固定推进图上恰是内部长度及横向位置的热流。本页证明 $\kappa>0$，$\kappa=0$ 在[闭端点](channel-limit.md)给出。这里不要求平面首态或任何谱的单频性。

## 有限参数的弱演化

先取 $\kappa>0$，固定容许的 $h$。在没有实推进的坐标中，$T_t^{\eta,h}$ 具有型
$$
     \mathfrak b(W,Z)
       =h Q(W,Z)+\kappa h A(W,Z)
                 +2i\eta\langle J W,Z\rangle .                     \tag{2}
$$
末项对任意型输入按一次位置型理解，在 $W$ 也在 $J$ 算子域时为所写的通常配对。确实在[正向输运 (2)](transport.md)中将封顶前的指数换为 $\eta P/h$，故只有一个坐标导数且 $\Delta P=0$。余下 $A$ 系数为 $(1-\eta^2)/h=\kappa h$。$J$ 的配对取物理平移支撑的符号 $\tau_z=e^{izP}$。

说明 (2) 如何用于真实半群。令 $\mathcal V=\operatorname{Dom}\sqrt{A+Q}$。取初值 $F$ 有界水平动量支撑。先用指数 $\eta((-N)\vee P\wedge N)/h$，如[固定虚移 (3)](nonzero.md)及变权稿的实部计算，给出
$$
   \|T_t^{\eta,h}F\|^2
      +2h\int_0^t (Q+\kappa A)[T_u^{\eta,h}F]\,du\le\|F\|^2
$$
于送截断后。可先在固定 $u$ 用 Fatou 得收缩和未截断的二次向量，再用支配收敛、型下半连续传递。相同证明在任意初值 $e^{\eta P/h}Z$、$Z\in\operatorname{Dom}e^{\eta P/h}$ 成立，因为截断初始范数用 $\|Z\|+\|e^{\eta P/h}Z\|$ 支配。故半群律在此稠密类成立，可延至全空间，零端用紧动量测试弱收敛及收缩给强连续性。

对水平动量紧支的 $\mathcal V$ 测试作弱配对时，在有界时间区间二次可积的 $\mathcal V$ 弱极限已由上式给出。截断充分大时与测试相乘的变量只用截断内部，按 (2) 可识别微分式。水平动量截断取光滑同心圆盘，在 $\mathcal V$ 图中逼近由 Fourier 梯度及有界乘子的乘积律，故微分式对全部型测试成立。初值取极限时用上述耗散不等式于输入差。于是 $T_t^{\eta,h}F$ 在有界时间段的 $\mathcal V$ 范数平方可积，其弱时间导数在型对偶中平方可积，因 (2) 各项对固定 $h$ 在 $\mathcal V$ 有界。对自身作测试的能量等式可由时间卷积后分部得到，下面只需不等式。

取 t16v 双楔稿的测试核 $\mathcal D$。对 $\psi\in\mathcal D$，以 $U_\epsilon^*\psi=e^{-2i\eta t J}\psi$ 为第一槽。该测试在二次空间连续可微，且在每个有限时间段内 $\mathcal V$ 范数平方可积，由 05 二阶尾上盖及实推进的能量换元。可先沿时间卷积作测试，因两份时间导数分别落在二次空间及型对偶，取极限给通常的乘积微分。测试的导数在第一槽作用恰消去 (2) 的末项。于是
$$
 \boxed{\begin{aligned}
    \partial_x\langle\psi,Z_h^\kappa(x)\rangle
        &=-\frac1{2\eta}(C_\epsilon+\kappa E_\epsilon)
                                    (\psi,Z_h^\kappa(x)),\\
    \|Z_h^\kappa(x)\|^2+
       \frac1\eta\int_{x_0}^x(C_{\epsilon_h(y)}+\kappa E_{\epsilon_h(y)})
                                    [Z_h^\kappa(y)]\,dy
        &\le \|F\|^2 .
 \end{aligned}}                                                     \tag{3}
$$
这里 $dx/dt=2\eta x$，$h/(\sqrt2\epsilon)=x$，所以第一行系数为 $1/(2\eta)$。同样可在任意子区间取两端的耗散不等式。

## 在固定的推进坐标中取极限

固定有限 $L>0$，在 $[0,x_0]$ 上先把 $Z_h^\kappa$ 延成初值 $F$。对每个 $\psi\in\mathcal D$，
$$
           \sup_{0<\epsilon\le1}
              (C_\epsilon+\kappa E_\epsilon)[\psi]<\infty.
$$
确实 $E_\epsilon\le b+a$，位置项采用双楔核的统一二次尾和总能量上盖。由 (3) 及 Cauchy，$\langle\psi,Z_h^\kappa(x)\rangle$ 在 $[0,L]$ 有共同 $1/2$ 次模。结合 $\mathcal D$ 稠密和范数上盖，在任一 $h\downarrow0$ 列可再取子列，于 $[0,L]$ 一致弱趋连续弱轨道 $Z$，$Z(0)=F$。

记 $D_h(x)=E_{\epsilon_h(x)}^{1/2}Z_h^\kappa(x)$，在 $x<x_0$ 补零。由 $\kappa>0$，它们在时间二次空间有界，弱趋 $b^{1/2} Z$。在 $x$ 离零和 $a,b$ 有界的测试上将乘子移到测试槽即可识别，再用稠密性及闭性。对任意时间子区间 $I\subset[0,L]$，
$$
 \begin{aligned}
   \int_I(\mathcal Q+\kappa b)[Z(x)]dx
   &\le\liminf_{h\to0}\int_{I\cap[x_0,L]}
          (C_{\epsilon_h(x)}+\kappa E_{\epsilon_h(x)})[Z_h^\kappa(x)]dx,\\
   \int_{I\cap[x_0,L]}
          (C_{\epsilon_h(x)}+\kappa E_{\epsilon_h(x)})
                              (\psi,Z_h^\kappa(x))dx
   &\longrightarrow\int_I(\mathcal Q+\kappa b)(\psi,Z(x))dx
                               \qquad(\psi\in\mathcal D).
 \end{aligned}                                                       \tag{4}
$$
为证，依[双楔核 (3)](../../20261211-tangent-uniqueness/shell/ground/core.md#弱极限中的型配对)将真面位置平方先换成有界连续非负 $f_N$，在半径 $N$ 内不变，递增趋向原权。引入归一位置算子 $Q_{f_N}^{\rm pos}$，截断型由 $D_h$ 两槽和中间的 $U_\epsilon Q_{f_N}^{\rm pos} U_\epsilon^*$ 给出。此中间算子及其非负平方根在时间二次空间上强收敛，因每个固定 $x>0$ 有 05 有界权强极限，且固定 $N$ 后一致有界。由时间二次空间的弱下半连续性和 $f_N$ 单调性，得到首行。第二行的固定槽 $E_{\epsilon_h(x)}^{1/2}\psi$ 强趋 $b^{1/2}\psi$ 于时间二次空间。去掉 $f_N$ 的尾用该测试的 05 二次尾一致消失与 (3) 的全积分上盖作 Cauchy。此处没用变化时间两槽的尾同时消失。

## 唯一性和强极限

由 (3)、(4)，对全部 $\psi\in\mathcal D$ 及 $0\le x\le L$ 有
$$
      \langle\psi,Z(x)-F\rangle
             =-\tfrac12\int_0^x(\mathcal Q+\kappa b)(\psi,Z(y))dy.
$$
$\mathcal D$ 在 $\operatorname{Dom}\sqrt{\mathcal Q+\kappa b}$ 的型图稠密。确实 $\kappa>0$，与 $\mathcal Q+b$ 型等价。在 $b$、$Y_\perp$ 和内部 $\Lambda$ 的表示中先截三个变量，再对 $\log b$ 磨光，就得到也在 $J$ 算子域的型逼近，最后用双楔核 (1)。故微分式传到全型域。限制到任意有界的末端谱带后为有界系数的线性演化，得 $Z(x)=e^{-x(\mathcal Q+\kappa b)/2}F$。这使全部子列极限相同。

若 $x_h\to x>0$，先在 $[0,x-\varepsilon]$ 取 (4) 首行，再放宽到 $x$。由 (3) 及极限半群的精确能量恒等式，
$$
     \limsup\|Z_h^\kappa(x_h)\|^2
        \le\|F\|^2-\int_0^x(\mathcal Q+\kappa b)[Z(y)]dy
        =\|Z(x)\|^2 .
$$
若 $x=0$ 直接用收缩性。结合一致弱收敛，证 (1) 的 $\kappa>0$ 部分。
