# 两个光面之间的二次输运

本端 ising-03，Lacia。2026-12-12 UTC。采用[送远光面的剖面与模酉](outgoing.md)及原稿列出的候选输入。固定任一实际切线。下文的有限面比较不要求整锥标准，不要求伸缩不变平均。$W_2$ 是实轴概率间的二次 Wasserstein 距离。此处比较的是同一向量下两张光面的平均横向位置，未把它们当作两次可同时观测的随机变量。

## 结论

用 $A(s)=e^{isa}$ 和 $Q=H_{y^2}$ 的原记号。令 $D_s$ 是 $V_+\cap\{u<s\}$ 的模生成元，$K_{s,0}(t)=e^{itD_s}$。取任意测试向量 $\psi$，要求 $\psi\in\operatorname{Dom}b$，$b_\psi=\langle\psi,b\psi\rangle>0$，在所用正参数 $s$ 上有
$\psi\in\operatorname{Dom}D_s$ 及 $A(-s)\psi\in\operatorname{Dom}\sqrt Q$。定义 $k(s)=\langle\psi,D_s\psi\rangle$，以及实轴概率
$$
       \eta_s(g)=b_\psi^{-1}
             \langle\psi,A(s)H_{g(\,\cdot\,/s)}A(-s)\psi\rangle .
$$
归一性与有限二阶矩由 $H_1=b,\ H_{y^2}=Q$ 的谱积分得到。则
$$
  \boxed{\qquad
       \frac{b_\psi W_2(\eta_s,\eta_r)^2}{2(1/s-1/r)}
                    \le k(r)-k(s)\qquad (0<s<r).
       \qquad}                                                      \tag{1}
$$
可以对任意分割合计左边，仍由两端之差上盖。若对全部大 $s$ 有上述域，且 $k_*=\lim_{s\to\infty}k(s)<\infty$，则
$$
  \boxed{\quad W_2(\eta_s,\eta_\infty)
           \le\left(\frac{2(k_*-k(s))}{s b_\psi}\right)^{1/2}
             =o(s^{-1/2}) .\quad}                                   \tag{2}
$$
这里 $\psi$ 自动落在整锥标准部分，$\eta_\infty(g)=b_\psi^{-1}\langle\psi,\mathcal E(F)\psi\rangle$，$F(\omega(w))=g(w)/d(w)$，先用紧支连续 $g$。因式 (2) 已给概率极限，极限积分不缺质量。若 $\psi$ 为 07 的[归一虚时迹波](../20261211-ising-c4-07-radial-comparison/orbit/deficit.md#整锥模期望给出虚部的极限)，可在相同候选前提下对伸缩不变测度直积分应用 (1)，此时用同一 $\psi$ 的中心积分测 $\eta_s$。虚时波在各有限面有上述域由该稿的 Gaussian 图界。若其 $K_*<\infty$，还可用 (2)。没有证明 $k_*$ 的模型上盖。

## 任意终点的剖面

固定 $r>s$ 及有界连续 $g$。对 $\tau=1/s-1/r$，记
$$
       Q_\tau g(x)=\sup_y\{g(y)-(x-y)^2/(2\tau)\}.
$$
先在 $r$ 面取剖面 $f_r(z)=z^2/(2r)+g(z/r)$，区域是 $A(r)$ 平移的 $W_{f_r}$。将该区截在 $u<s$，精确得到 $A(s)$ 平移的 $W_{f_s}$，
$$
        f_s(z)=\sup_\zeta\left\{f_r(\zeta)
                         -\frac{(z-\zeta)^2}{2(r-s)}\right\}
                    =\frac{z^2}{2s}+(Q_\tau g)(z/s).
$$
第一式由两级上确界中关于中间横坐标的严格负二次配方得到，第二式令 $\zeta=ry$ 直接展开。无需 $g$ 凸。$Q_\tau g$ 有界连续，所需的两份区域和光面位移都可使用 08 [二次剖面 (1)](../20261211-ising-c4-08-even-spectrum/ward/profile.md)。

对应生成元在给定 $\psi$ 上分别为
$$
               D_r-A(r)H_{g(\,\cdot\,/r)}A(-r),\quad
               D_s-A(s)H_{Q_\tau g(\,\cdot\,/s)}A(-s).
$$
直接对[相对模酉 (4)](outgoing.md#精确的抛物线切口)求导即可，额外生成元的绝对值均不超过 $\|g\|_\infty b$。区域包含给较小区模对数生成元较小的型序。具体两个实空间的 Tomita 图包含，故小区域的 $\Delta$ 型较大。对正预解作序比较再按对数积分即可，$\psi$ 已在两个对数的算子域。于是
$$
            b_\psi\{\eta_r(g)-\eta_s(Q_\tau g)\}
                                     \le k(r)-k(s).                 \tag{3}
$$

## 一维对偶

说明左边取有界连续 $g$ 的上确界恰给 (1)。用任意耦合积分可见不超过输运代价。反向先把两份概率都截到 $[-R,R]$，截断指将超出的值送到最近端点。取共同均匀分位数参数的耦合，其支撑是单调图。存在凸函数 $h$，其次梯度包含这份图，即 $y\in\partial h(x)$，$x$ 来自第一边 $\eta_s$，$y$ 来自第二边 $\eta_r$。可在两侧用同一分位数配对，取单调关系的右连续补全再积分，允许原子对应的竖直段。两端外延用斜率 $\pm R$。在 $[-R,R]$ 取
$$
                   g(y)=\big(y^2/2-h^*(y)\big)/\tau ,
             \qquad h^*(y)=\sup_x(xy-h(x)).
$$
$h^*$ 在该段只需对 $|x|\le R$ 取上确界，故 $g$ 为 $2R/\tau$-Lipschitz。两端外取常值。对截断耦合中的每对 $(x,y)$，$g(y)-(x-y)^2/(2\tau)$ 达到 $Q_\tau g(x)$，因 $h(x)+h^*(y)=xy$，而段外测试点投回端点不减。故对偶值等于这个耦合的代价。$Q_\tau g$ 同样为 $2R/\tau$-Lipschitz，平移两个上确界的试探点即得。把两边概率换回未截断者，代价式的误差至多为 $2/\tau$ 乘两份二阶尾矩之和，趋于零。分位数耦合的截断代价由支配收敛趋于原耦合的代价。这给所需下界，从而证明 (1)。

## 端点

当 $k_*<\infty$ 时，(1) 给 $W_2$ 的 Cauchy 性。一维可直接用共同分位数函数在 $L^2(0,1)$ 的完备性得到极限，再令 $r\to\infty$ 得 (2)。还要识别极限。按[07 整锥标准部分 (5)](../20261211-ising-c4-07-radial-comparison/orbit/entropy.md#整锥内的标准部分)的预解积分，固定一个有限截口作下盖，整锥第一图块在 $\psi$ 上的对数几率有有限绝对一阶矩。确实各正预解差单调且积分由 $2\pi(k_*-k(s_0))$ 控制，固定截口已有有限的绝对一阶矩。故 $\psi\in E\mathcal H$。由[送远光面 (1)](outgoing.md)在有界 $b$ 带的强极限，继而用 $b\|g\|_\infty$ 支配尾部，即得 $\eta_\infty$ 的读法。
