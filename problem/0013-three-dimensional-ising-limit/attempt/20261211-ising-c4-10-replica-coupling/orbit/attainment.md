# 从预解的正通量重建一份取等初值

ising-10，Lacia。采用[共同导数 (1)–(3)](common.md)、[径向投影 (1)–(6)](quotient.md)的全部候选输入，最后用 t16y [取等识别 (1)](../../20261211-scale-rigidity/lacunary/saturation.md)。始终固定 $X,z$，假设共同导数 (3)。本页先证明径向型域和点源读数，然后给出所需初值的增长及全重数调和性。所有初值的磁标定固定为一。

## 用正解改单位

令 $r=\Lambda$，$p=|U|_r^2$，$E(0)=m_z$，记
$$
       f(r)=\exp\left(-\int_0^r E(s)/p(s)\,ds\right),\qquad
       C^\circ=\frac{1}{m_z f(r)} U,\qquad
       w(r)=\frac{p(r)}{m_z^2 f(r)^2}.
$$
$C^\circ$ 先按每个紧长度截断定义。由前页 $R=\infty$，$p,p^{-1}$ 局部可积到零端，故 $f$ 在这样的区间绝对连续并严格离零，$w,w^{-1}$ 有相同的局部可积性。$P_U$ 约化质量。写 $\mathcal D_w$ 为[径向能量](tracebound.md)的完整一阶图。则
$$
 \boxed{\begin{aligned}
    \mathcal H_U\cap\mathcal V &=\{g(\Lambda) C^\circ:g\in\mathcal D_w\}
                                              \ \subset \mathcal G,\\
    \mathcal D(g C^\circ)&=g' C^\circ,\qquad
    \langle\Phi,g C^\circ\rangle=g(0),\qquad
    \|M(g C^\circ)\|^2=\int |g'|^2 w\,dr .
 \end{aligned}}                                                       \tag{1}
$$
的确，前页 (3)、(5)、(6) 给任一 $aU\in\mathcal V$ 以 $g=m_z f a$，有 $g'C^\circ=(a'-Ea/p)U$，即 (1) 的导数和能量。反向先取光滑紧支且近零为常数的 $g$，则 $a=g/(m_z f)$ 在每个紧段可积一阶，$a'$ 在 $p$ 权下平方可积，因为 $E^2/p$ 可积。用前页 (4) 后的逼近得到 $aU\in\mathcal G$。再用 t16y [径向图稠密性](../../20261211-scale-rigidity/lacunary/density.md#完备的径向变分)得全域。该稠密性只用 $w,w^{-1}$ 的局部可积性，点值连续也由此给出。

## 增长先从点源极小元取得

对于任意 $t>0$，$I[(m^2+t^2)^{-1}]\in\mathcal H_U$。在 $\mathcal V$ 内以 $\langle\Phi,v\rangle=1$ 约束极小化 $\|Mv\|^2+t^2\|v\|^2$，极小元恰是此预解除以 $m_{t^2}$。用 (1) 得
$$
           \boxed{\qquad D_w(t)=1/m_{t^2}=t^2/n_X(t).\qquad}        \tag{2}
$$
这一步尚未使用 $C^\circ$ 的任何远端上盖。$w\,dr$ 总质量无穷，否则 (1) 以 $g=1$ 给非零普通零质量向量。径向极小元的正性、递减与一次积分上界只用 (1) 的一维型，见 t16y [正通量 (4)](../../20261211-scale-rigidity/lacunary/density.md)。故[相对能量 (3)–(5)](tracebound.md)的证明可直接用于 (2)。该证明只用极小元、普通质量图和点源，完全不需要 $C^\circ$ 在全轴上先有分布配对。得到
$$
          \int_0^R w\,dr\ \asymp\
                \frac1{R K_X(R)}\qquad(R>0).
                                                                    \tag{3}
$$
于是 $C^\circ$ 的截断范数至多 $C (1+R)^{\beta-1/2}$。在任一 $\operatorname{Dom}(1+\Lambda)^s$、$s>\beta-1/2$ 上给出连续泛函。

## 全重数的零质量式

若 $h\in\operatorname{Dom}H$ 有紧长度支撑，则 $Hh$ 的长度支撑也在同一闭带内，因可用 $\cos(tM)$ 的二阶差商及有限传播。令 $\chi$ 光滑紧支，在包含该支撑及零的稍大区间为一。由 (1) 和共同导数 (1)，
$$
        \langle C^\circ,Hh\rangle
          =\mathfrak m(\chi C^\circ,h)
          =\langle\chi' C^\circ,\mathcal D h\rangle=0 .
$$
最后用 $\mathcal D h$ 在 $h$ 消失的开带为零。对 $\cos(tM)h$ 应用该式，任一有界时间段可共用长度截断，二阶导数为零，故配对常数。紧长度的普通向量用 $\psi(\epsilon M)$ 磨光，$\psi$ 偶 Schwartz、$\psi(0)=1$ 且 Fourier 紧支，仍有共同长度上盖。最后按 (3) 和 t16y [余弦长度图 (2)](../../20261211-scale-rigidity/sphere/rest.md)传到整个长度图。得到
$$
 \boxed{\qquad \cos(tM)C^\circ=C^\circ,\qquad
                    \langle C^\circ,I F\rangle=F(0).
        \qquad}                                                     \tag{4}
$$
第二式先取 $F$ 偶 Schwartz、Fourier 紧支。$\psi(\epsilon M)\Phi$ 属单磁型域，有共同紧长度支撑。对它应用已证调和式和余弦反演，
$$
     \langle C^\circ,I[F(m)\psi(\epsilon m)]\rangle
           = F(0)\langle C^\circ,\psi(\epsilon M)\Phi\rangle .
$$
右端末个因子趋于一。确实 $\psi(\epsilon M)\Phi$ 在长度 $O(\epsilon)$ 内，故可把 $C^\circ$ 换成固定 $\chi C^\circ$，再用 $\psi(\epsilon M)\Phi\to\Phi$ 于质量型对偶及 (1)。左侧用固定长度截断下的普通强收敛。一般偶 Schwartz 窗在 Fourier 变量分片，用 (3) 和单磁余弦支撑，其余尾快降。

于是 $C^\circ\in\mathcal C_X$，且 (2) 对全部正 $t$ 成立。按 t16y 取等识别 (1)，$X$ 整场尺度固定。这就证明[共同导数 (3)–(5)](common.md)。其中从一次取等到固定依赖 t16y 的径向正则性及出射波、02 的整锥模群识别等候选稿。前两节把任意多份初值逼近取等转成一份实现取等，不依赖出射计算。
