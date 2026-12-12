# 二次热流到临界虚平移的收缩

本端 ising-c4-07，Lacia。采用 t16y [位置梯度的 Fourier 表示](../../20261211-scale-rigidity/lacunary/trap.md#定义域与平方余项)、[水平指数矩 (1)](../../20261211-scale-rigidity/sphere/tube.md)、本端[水平乘子 (2)](../review-heat/profile.md)和[统一严格隙](../review-heat/strict.md)及其候选前提。与 t16y 的本征向量估计不同，本页的输入可以是任意真面二次向量。$A$ 为物理能量，$\mathbf P$ 是自伴水平动量，$p=|\mathbf P|$，$P$ 为任意一轴分量，$B=A+Q$ 是 $1+|y|^2$ 最大型域的生成元，$Q$ 只读作 $|y|^2$ 的非负型。$G_s=e^{-sB}$。实空间复化后取 Hermite 内积。

## 结论

对任意实际归一切线、任意真面二次向量 $F$ 与 $s\ge0$，
$$
 \boxed{\qquad
       \|e^{(\tanh s)p}G_s F\|\le\|F\|,\qquad
       \|e^{(\tanh s)P}G_s F\|\le\|F\|.
       \qquad}                                                     \tag{1}
$$
若 $F$ 去常数且水平转动不变，则第二个估计可加强为
$$
 \boxed{\qquad
       \|e^{(\tanh s)P}G_s F\|^2\le C e^{-s}\|F\|^2 .
       \qquad}                                                     \tag{2}
$$
对任意 $m\ge0$，若 $F$ 在每个角频率绝对值 $\le m$ 的直和内且去常数，右边可换为 $C(2m+1)e^{-s}\|F\|^2$。常数不依赖切线。由 (1) 还知同一时间下热流作用于任意面磁窗后，沿这根轴的虚位移可取到 $\tanh s$ 的闭端点。

## 时间变化的乘子

设 $\varphi$ 是有界实 Lipschitz 函数，$\varphi(k)\le |k|$，$|\nabla\varphi|\le1$。记 $\theta=\tanh s$、$U=G_s F$、$Z=e^{\theta\varphi(\mathbf P)}U$。对 $s>0$，因 $U$ 在 $B$ 算子域，动量乘子保持 $B$ 型域，可以直接微分，
$$
 \begin{aligned}
   -\tfrac12\frac d{ds}\|Z\|^2
      &=\operatorname{Re}\langle e^{2\theta\varphi(\mathbf P)}U, B U\rangle
                         -(1-\theta^2)\langle Z,\varphi(\mathbf P)Z\rangle\\
      &= Q[Z]+(1-\theta^2)
                    \langle Z,(A-\varphi(\mathbf P))Z\rangle\\
      &\quad+\theta^2\int(1-|\nabla\varphi(k)|^2)
                    \|\widehat{D Z}(k)\|^2\,d\bar k \ \ge\ 0 .      \tag{3}
 \end{aligned}
$$
第二行按型配对。核对第二个等号，$D$ 取把标记位置移到零点的平移协变表示，故 $\widehat{D Z}=e^{\theta\varphi}\widehat{D U}$。$Q$ 的配对是 Fourier 梯度配对，两槽的梯度分别换成 $\nabla\widehat{D Z}\pm\theta(\nabla\varphi)\widehat{D Z}$，实部无交项。另用 $\|\widehat{D Z}\|^2$ 的总质量为 $\langle Z,A Z\rangle$。非负性由谱锥。按 $G_s$ 的强连续性从零积分，令 $\varphi(k)=|k|\wedge N$ 后单调送 $N\to\infty$，证 (1) 首式。第二式由 $P\le p$ 且二者对易。

带单轴位移的版本还给
$$
  \|e^{(\tanh s)P}G_s F\|^2
     +2\int_0^s\!\Big(Q[Z_u]+(\operatorname{sech}^2 u)
                      \langle Z_u,(A-P)Z_u\rangle\Big)du
                       \le \|F\|^2 ,
    \quad Z_u=e^{(\tanh u)P}G_u F .                                \tag{4}
$$
确实在 (3) 用单轴两侧截断，按 (1) 及支配收敛，逐时刻截断向量趋于 $Z_u$。$Q$ 的项由位置 Fourier 表示的弱下半连续读出。为说明这里闭端点的含义，下面单独核对下半连续。

在 (4) 将 $Q$ 扩充为如下非负二次泛函。去常数后记 $\mathcal U=D A^{-1/2}$ 的等距延拓，$\mathcal U$ 交织水平平移。给任意二次 $Z$，若 $\mathcal U A^{1/2} Z$ 的水平 Fourier 表示作为局部分布存在且其一阶弱导数平方可积，$Q[Z]$ 取这些导数的平方范数，否则记 $+\infty$。对这里的 $Z_u$，若 $A-P$ 型有限，则限制 $p\le R$ 后 $A\le (A-P)+R$，所以所需局部分布存在。对截断的 (3) 取逐时刻下极限时，若其右端有界，则在每个 $p\le R$ 上可先由联合谱乘子收敛及非负 Fatou 得 $Z_u$ 的 $A-P$ 型有限，继而 $\mathcal U A^{1/2}Z_u$ 在此处由标量截断强逼近。事实上对 $P\ge0$ 的截断向量谱乘子不超过极限的乘子；对 $P<0$ 用 $G_u F$ 的 $A$ 型有限。故逐个紧动量球上梯度的弱下半连续性足够，再取球半径无穷。由时间 Fatou 得 (4)。没有在闭端点逐时刻断言 $Z_u$ 有有限的全 $A$ 型。

## 角平均

设 $F$ 转动不变且去常数。$\mathbf P$ 在 $G_s F$ 上的测度仍径向，记 $p$ 的边际为 $\nu_s$。$s\ge1$ 时按角平均，
$$
   \|e^{(\tanh s)P}G_s F\|^2
      \le C\int (1+p)^{-1/2}e^{2p\tanh s}d\nu_s(p).
$$
对 $0\le u\le s$，因 $G_{s-u}$ 在去常数空间谱底的指数衰减，按 (1) 有
$$
     \int e^{2p\tanh u}d\nu_s(p)
             \le e^{-2\lambda_X(s-u)}\|F\|^2 .
$$
在 $p\ge e^{2s}$ 上取 $u=s$，贡献至多 $C e^{-s}\|F\|^2$。在 $e^{2(j-1)}\le p\le e^{2j}$ 上，$1\le j\le\lceil s\rceil$，取 $u=\min(j,s)$。因 $p(\tanh s-\tanh u)\le 2$，每档上盖为 $C e^{-j}e^{-2\lambda_X(s-u)}\|F\|^2$。$p\le1$ 直接用谱隙。$\inf\lambda_X>1/2$ 足够求和，得 (2)，小时间由 (1)。单一角频率的向量有同样的径向谱测度，故有限直和由 Cauchy 得所列因子。

(2) 对 $F=v$ 的结果同 t16y [水平指数矩 (3)](../../20261211-scale-rigidity/sphere/tube.md)同阶，未提升首态自身的幂。用途是对首态之外**整个剩余热流**先作 (2)，从而能在靠近闭端点时一起去掉剩余谱。
