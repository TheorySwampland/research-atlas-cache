# 在整个环境中保留首态方程

用[水平反测](ultraviolet.md)的同一等距 $V$、环境及 $A$，并用[压缩铅笔 (1)–(6)](pencil.md)。环境只是 Hilbert 空间模型，未给出 Ising 概率实现。以下构造二次位置型 $Q$，使每个正 $r$ 下的 $Q+r^2 A$ 为闭型，并有
$$
   \boxed{\qquad
        Q+r^2 A\ge drI,\qquad (Q+r^2A) w_r=dr w_r,\qquad
               \dim\ker(Q+r^2A-dr)=1 .
      \qquad}                                                       \tag{1}
$$
这里写成算子等式时用型和的自伴算子。甚至可让 $Q$ 来自一枚平移交织梯度的完整二次位置型，见[位置实现](pencil-frame.md)。

## 按能量正交

记环境的固定纤维为 $\mathscr H$，$A=k\mathcal A$，$\mathcal A\ge I$ 不依赖 $p$。$\mathscr E=\operatorname{Dom}\mathcal A^{1/2}$ 用能量内积，$\mathscr E_0=L^2(a\,d\mu)$。保留 $d\sigma(p)=k^{d-2}d^2p$，仍略去共同常数。按[压缩 (2)](compression.md)，
$$
       \|Vf\|_{\mathscr E}^2=\|f\|_{\mathscr E_0}^2+\epsilon T[f,f]
                         \asymp\|f\|_{\mathscr E_0}^2 .
$$
故有闭直和 $\mathscr E=V\mathscr E_0\oplus_{\mathscr E}\mathscr Z$。$\mathscr Z$ 在低能区 $1<a<L_0$ 没有分量。分解
$$
                     \Psi(p)=V\phi(p,\cdot)+\eta(p) ,
                    \qquad \eta(p)\in\mathscr Z .                 \tag{2}
$$
$\phi(p,a)$ 与[压缩稿](pencil.md)的 $\phi(p,E)$ 按 $E=ka$ 对应。$\eta$ 的导数均按固定的纤维坐标计算。这个分解在 $A$ 的型内正交，但在状态内积中可能有交叉项。这一点是下一式选交叉项的原因。

先用 $\phi$ 光滑，$k$ 在正紧段，$a$ 取有界支撑且允许延伸到一，$\eta$ 用 $k$ 在正紧段的光滑有限秩 $\mathscr Z$ 值函数。置
$$
 \begin{aligned}
  Q[\Psi]={}& Q_0[\phi]+\epsilon Q_1[\phi]\\
       &+\int\left(k\|\nabla_p\eta\|_{\mathscr E}^2+
                                \frac M k\|\eta\|_{\mathscr E}^2\right)d\sigma\\
       &-2d\,\Re\int k^{-1}
                  \langle\eta,V\partial_a\phi\rangle_{\mathscr H}\,d\sigma .
 \end{aligned}                                                       \tag{3}
$$
$M$ 为固定大常数。由于交叉项只在 $a\ge L_0$ 出现，$E\ge L_0 k$，由 (1) 型的高能估计得
$$
  \int k^{-1}\|\mathbf1_{a\ge L_0}\partial_a\phi\|_{L^2(\mu)}^2d\sigma
                                                   \le C Q_0[\phi].
$$
因此 (3) 与去掉 $\epsilon Q_1$ 及末项后的非负型等价。末项只含 $V$ 的状态范数，不需要 $V^*$ 保持能量域。

## 完整的下盖

考虑 $Q+r^2A-drI$。其 $\phi$ 项由[压缩铅笔 (6)](pencil.md)下盖 $\mathcal T_r^0/2$。其交叉项恰为
$$
       -2d\,\Re\int k^{-1}
                 \langle\eta,V(\partial_a+rk)\phi\rangle_{\mathscr H}
                                                        \,d\sigma ,
$$
所以在 $\phi=h_r$ 上精确消失。并且
$$
 \int k^{-1}\|\mathbf1_{a\ge L_0}(\partial_a+rk)\phi\|_{L^2(\mu)}^2
                                  d\sigma\le C\mathcal T_r^0[\phi].
$$
确实减去 $h_r$ 分量以后，左侧由 $Q_0+r^2 A_0$ 的常倍控制，后者由[压缩铅笔 (2)](pencil.md)控制。$\eta$ 项中 $dr\|\eta\|_{\mathscr H}^2$ 用 $(r^2 k/2+C_d/k)\|\eta\|_{\mathscr E}^2$ 上盖。因此选 $M$ 充分大，Cauchy 吸收交叉项后，
$$
  Q[\Psi]+r^2 A[\Psi]-dr\|\Psi\|^2\ \ge\
         \tfrac14\mathcal T_r^0[\phi]
         +c\int\big(k\|\nabla_p\eta\|_{\mathscr E}^2+
                         (k^{-1}+r^2 k)\|\eta\|_{\mathscr E}^2\big)\,d\sigma .
                                                                    \tag{4}
$$
所有常数可与 $r$ 无关。

在 $Q+A$ 的型闭包中 $w_r=Vh_r$ 确实在域内。先按 $E$ 截在正紧段，费用由[压缩铅笔 (1)](pencil.md)后的讨论控制。再在 $k$ 靠零时取对数截断，固定 $E$ 支撑下 $p$ 导数的额外平方积分至多为 $C/|\log\delta|$，例如在 $\delta^2<k<\delta$ 取对数线性，稍作平滑。$k$ 远离零后 $a$ 自动有界。由 (5) 型的消去（见[压缩铅笔](pencil.md)）与上述交叉项，$w_r$ 在 (4) 的左侧为零。反之 (4) 取零强制 $\eta=0$，$\phi$ 是 $h_r$ 的倍数。型闭包中的分解由 $A$ 及正交性给出，型和闭性的另一种直接核对见[位置实现](pencil-frame.md)。这证明 (1)，并且在首态正交补上有固定倍 $r$ 的谱隙。后一句用 (4) 控制 $\Psi$ 与 $V$ 所乘 $\phi$ 的 $h_r$ 投影之差，该投影属于首态直线。

## 水平相位

将任意向量按水平动量乘 $e^{ip\cdot x}$。式 (3) 的二次项只来自 $Q_0,Q_1$ 的水平导数平方与 $\eta$ 的水平导数平方，恰为 $|x|^2 A$。其余为一次项或零次项。因此存在两个对称型 $J_i$，有
$$
         \tau_x^* Q\tau_x=Q+2x\cdot J+|x|^2 A,\qquad
                 \tau_x^*J_i\tau_x=J_i+x_i A .
$$
$Q_{x}=\tau_x Q\tau_x^*$ 的相应首态为 $w_r^x$，尺度参数和中心的所有本征方程互测均成立。若要另加一维真空，可在该方向把两个型都取零，(1) 始终在真空正交补上读。这些型关系没有给出 $J_i$ 与物理时间的 Lorentz 运动方程。
