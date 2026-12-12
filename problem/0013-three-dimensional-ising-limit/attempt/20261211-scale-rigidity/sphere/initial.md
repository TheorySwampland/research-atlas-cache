# 无穷远磁源对双楔测试的初值

固定题定原格的一条实际磁切线 $X$，$K_X(1)=1$，取 $G=g_X(r)=\sqrt{K_X(r)}$。采用 10 [高频源 (1)–(3)][source]、[入口 (1)–(5)、(8)][inlet]、[壳下盖 (4)][green]、[三列角宽 (5)][sector]，05 [大推进尾 (1)][tail]，t16v [双楔图核 (1)–(3)][core]，本端[局域算子远尾 (1)–(4)](local.md)及全部候选前提。此页把磁子空间的测试扩大到整份双楔测试，保持起始切线固定。后续[内部质量](rest.md)用到本页的零配对。

## 结论

令 $Y=X_{[r]}$，$r=(\epsilon^{-1}+\epsilon)/\sqrt2\to\infty$，$R=r^2$，$sR=1+\epsilon^2$，$\theta=1-s$。在 $Y$ 上取无穷远磁源的预解 $U=(A_Y+Q_Y)^{-1}\Lambda_\infty$，$Q_Y=D_Y^*|y|^2D_Y$ 为真面二次位置型，$U^+$ 为切掉低水平动量盘的预解，$D_0^+=(A_Y+Q_Y)U^+$。沿所取列假定 10 入口 (1)，即
$$
        \int_{3/R}^1 x^{1/4}\,
             \frac{K_Y(1/\sqrt{Rx})}{\sqrt{Rx}}m_Y(Rx)\frac{dx}x
                    \le C_1 .
$$
其中 $m_Y$ 只用无穷远源。$Z_s=e^{\theta P_Y}U^+$，$P_Y$ 为第一轴动量。用 $X$ 的坐标
$$
    A=(a+b)/\sqrt2,\quad P=(b-a)/\sqrt2,\quad
    2ab=M^2+k^2,\quad (H_h z)(b,k)=z(b/h,k),
$$
有 $A_Y=rA,\ P_Y=rP,\ Q_Y=Q_X/r$。非真空空间是 $L^2(db\,dk/b;\mathcal K)$，$\Lambda$ 表内部长度。$H_h$ 是 $e^{-i(\log h)J}$，$J=-i b\partial_b$。取 10 入口中的任一弱极限
$$
   H_\epsilon(sP_Y Z_s/G)\ \rightharpoonup\
      Z'(b,k)=e^{-b-k^2/(2b)} b^{1/2}e^{-b\Lambda^2/2} C .
$$
$C$ 为相容的内部初值，不是二次位置型。令 $\tau=\beta-1/4<1/2$，$\beta<3/4$ 为滑动磁上幂。由 10 壳下盖 (4) 和入口 (2)，
$$
  \|e^{-x\Lambda^2/2} C\|^2\le C_2\max(1,x^{-\tau}),\qquad
  \|\mathbf1_{\Lambda\le L}C\|\le C_3(1+L)^\tau .                    \tag{1}
$$
故对 $\tau<d<1/2$，有 $(1+\Lambda)^{-d}C\in\mathcal K$。

取右楔内紧局域有界算子，经小的紧支光滑 Poincaré 卷积后作用于真空，所得向量记为 $z$，允许复线性组合。去真空分量。对任意充分大的固定整数 $N$，有
$$
 \boxed{\qquad
     \int_0^\infty
          \big\langle [(ab)^N z](x,0),C\big\rangle\,\frac{dx}x=0 .
       \qquad}                                                       \tag{2}
$$
方括号先在联合谱上作用，再取 $k=0$ 的迹。大整数只为支付有限的推进代价。尚未由此识别长度分布或控制入口假设。

## 测试图

取实 Gaussian 概率核 $w$，令 $\psi=\int w(t)H_{e^t} z\,dt$，$\phi=(ab)^N\psi$。注意 $ab$ 在纵向推进下不变。对任意固定多项式 $L(a,b)$，由 05 大推进尾，
$$
 \begin{aligned}
  \|H_h L\psi\|+\|(A/h) H_h L\psi\|
        +h^{-1/2} Q_X[H_h L\psi]^{1/2}&\le C_{L,\psi}\qquad (h\ge1).
 \end{aligned}                                                       \tag{3}
$$
前两项直接用谱。第三项可把每个单项式移到 Gaussian 内部光滑局域元上，代价是权乘 $e^{nt}$。它仍为平移的 Gaussian 乘常数，另一楔表示仍可作 $i\pi$ 平移，故 05 尾稿末节的绝对可积上盖原样成立。下文在任意 $h>0$ 用[局域角宽 (4)](local.md#低水平动量和角宽)时，也可先把 $(ab)^N$ 作用在原来的紧局域元上。

记 $\mathcal V=H^1(\mathbb R_k;\mathcal K)\cap L^2(dk;\operatorname{Dom}\Lambda)$，和图范数。对 $\zeta=z,\psi$ 及任意 $L$ 有
$$
               \int_0^\infty \|(L\zeta)(x,\cdot)\|_{\mathcal V}^2
                                                   \,dx <\infty .
$$
这是 t16v 图核稿 (2) 对紧楔光滑元及其平移导数的上盖，光面荷加 $b$ 为 $b(1-\partial_k^2+\Lambda^2)$。Gaussian 情形用推进协变积分。给定 (1) 中的 $d$，由 Fourier 变换及
$\int_\mathbb R (1+\lambda^2+t^2)^{-1}dt=\pi/\sqrt{1+\lambda^2}$
有连续嵌入
$$
    \mathcal V\longrightarrow C_0(\mathbb R_k;\operatorname{Dom}(1+\Lambda)^d).
                                                                    \tag{4}
$$
因而 $(ab)^N\zeta$ 在 $\mathcal V$ 范数下关于 $dx/x$ 可积。近零提出 $x^N$ 后用 $a^N\zeta$ 的 $dx$ 二次界，无穷端直接用二次界。这也证明 (2) 有意义。

## 沿实推进微分

定义
$$
              I_r(h)=G^{-1}\langle H_h\phi,Z_s\rangle .
$$
用 10 高频源 (3) 的式子
$$
       [Q_Y+(1-\theta^2)A_Y+2i\theta J]Z_s=e^{\theta P_Y}D_0^+ .
$$
把 $J$ 移到测试，故
$$
  2\theta G\,|\partial_{\log h} I_r|
      \le |Q_Y(H_h\phi,Z_s)|
        +2s\,|\langle A_Y H_h\phi,Z_s\rangle|
        +|\langle H_h\phi,e^{\theta P_Y}D_0^+\rangle| .             \tag{5}
$$
只在开管内使用。若以一次位置型读 $J$，它在一侧为群导数域、两侧有真面能量和位置型时与弱导数相同，可先用水平紧频截断及推进导数的型配对，参见 t16v [推进 (2)][boost]。具体地，该稿给出算子核上的等式。若要将第一槽的 $J$ 和 $\sqrt A$ 图同时逼近，可将 $J$ 核上的近似另作用 $e^{-tA}$，所得仍为正高度核。固定 $t>0$ 时推进多出的 $tP e^{-tA}$ 为有界算子，故近似在两图收敛。随后 $t\downarrow0$，该多出项强趋零。一次位置型另一槽只需有界 $Q_Y$ 型。

全程 $\|Z_s\|+Q_Y[Z_s]^{1/2}\le C$。

先取 $r^{-\kappa}\le h\le r^\kappa$，$\kappa>0$ 足够小。真面梯度 Fourier 微分的 $Q_Y$ 范数换到 $X$ 单位付 $r^{-1/2}$。在 $Z_s$ 槽用 $e^{c p_Y\varphi^2}$ 权，$p_Y$ 为水平动量模，$\varphi$ 为相对第一轴的夹角。由径向 $U^+$ 和 10 三列 Gram 逐半径比较，$c>0$ 足够小时加权范数仍有界。在测试一槽用反向权和局域角宽 (4)，故
$$
       |Q_Y(H_h\phi,Z_s)|\le C_N r^{-3/4}(h+h^{-1})^{D_1}.
$$
第二项有 $C_N r^{-1}(h+h^{-1})$ 上盖。源在 $p_X\le 2/r$。该盘上 $\|H_h\phi\|$ 的局部范数至多 $C_N r^{-1}(h+h^{-1})^{D_2}$。事实上写 $\phi_1=(ab)^{N-1}\psi$，$ab=(A^2-P^2)/2$，故以 $\sqrt A H_h\phi_1$、$\sqrt A A^2 H_h\phi_1$ 在该盘的范数控制，分别覆盖 $A\le1$ 及 $A>1$。用 $D_X$ 与水平乘子交织，再用局域角宽 (4) 首行，$A^2$ 穿过推进只多付固定二次多项式。这里 $D_1,D_2$ 独立于 $N$。因 $G\gtrsim r^{-\beta}$，先取 $0<\kappa<1/2$ 让这三项除以 $G$ 后仍有严格正幂，积分代价趋零。

起点 $h=r^{-\kappa}$，$P_Y<-\sqrt r$ 部分的 $Z_s$ 指数小。其余在推进前满足
$a\le h^2 b+\sqrt2 h/\sqrt r\le C h^2(1+b)$，故 $H_h\phi$ 在此区范数至多 $C_N h^{2N}$。以下固定 $N$ 使 $\kappa N>\beta+1$。于是
$$
                             I_r(r^\kappa)=o(1).                    \tag{6}
$$

## 从中间段到检测尺度

对 $L$ 充分大，一枚光滑径向截断 $\chi_L$ 在 $p_Y\ge L$ 为一，在 $p_Y\le L/2$ 为零，用 10 入口 (7) 的位置分部得
$$
     \|\chi_L Z_s\|^2+ Q_Y[\chi_L Z_s]
                         \le C L^{-1/2}m_Y(L/2).                    \tag{7}
$$
确实范数用 10 高频源 (3) 的角平均，负 $P_Y$ 亦由同一角平均上盖。以 $\chi_L^2 Z_s$ 测 (5) 前的方程，源为零。实部中位置截断的代价为 $O(L^{-2})$ 乘过渡带的 $A_Y$ 型，$J$ 交换子代价为 $O(L^{-1})$ 乘同一型。该带的 $A_Y$ 型由 $W(p)^2\le C e^{-2p}/p$ 及角平均至多 $C\sqrt L\,m_Y(L/2)$。非负全带 $A_Y$ 项可删，故得 (7)。不需把 $s$ 换成 $1/L$。

现令 $r^\kappa\le h\le \rho/\epsilon$，其中 $0<\rho<1/4$ 固定。以光滑分割在 $P_Y/(rh)$ 的绝对值上取二幂带 $\ell\gtrsim1/h$，剩余中心带宽 $O(1/h)$。在任一非中心带令 $\eta_\ell$ 为其乘子，$\phi_{h,\ell}=\eta_\ell H_h\phi$。有
$$
   \|\phi_{h,\ell}\|+(rh)^{-1}\|A_Y\phi_{h,\ell}\|
        +(r/h)^{1/2}Q_Y[\phi_{h,\ell}]^{1/2}
                          \le C_N\min(1,\ell^N).                   \tag{8}
$$
中心带用 $\ell=1/h$ 的同式。对 $\ell\le1$，在 $H_h$ 后用
$$
                 H_h b=(\sqrt2P_Y/(rh)+h^{-2}a_{\rm in})H_h ,
$$
这里 $a_{\rm in}H_h$ 表 $H_h a$。即对输入 $b^N$ 作二项展开，$j$ 项为水平乘子 $\eta_\ell(\sqrt2P_Y/(rh))^{N-j}$ 乘 $h^{-2j}H_h a^{N+j}\psi$ 及组合系数。乘子范数至多 $C_N\ell^{N-j}$，动量导数多付 $C_N/(rh\ell)$。在位置型中后者乘 $\sqrt{rh}$，与 $(h/r)^{1/2}$ 之比至多 $C/(h\ell)$。用 (3) 及 $h^{-2}\lesssim\ell$ 即得。$\ell>1$ 不展开直接用 (3)。中心带同样计算。分割可先取有限和，因水平乘子及其导数的截尾在能量与位置图中趋零。

中心带在 (5) 计入源也只需 $C_N h^{-N}/G$，积分为 $o(1)$。非中心带不读源。把 $Z_s$ 换成 $\chi_L Z_s$，$L=c rh\ell$，$c$ 充分小使两份乘子在动量空间留有余量，位置型的交叉项也不变。由 (7)、10 入口 (2) 得
$$
    G^{-1}\big(\|\chi_L Z_s\|+Q_Y[\chi_L Z_s]^{1/2}\big)
       \le C (r/(h\ell))^{1/4}
                      \max(1,(r/(h\ell))^{\tau/2}).
$$
(5) 中两个配对由 (8) 分别乘 $(h/r)^{1/2}$ 和 $C h/r$，再乘 $\min(1,\ell^N)$。对 $\ell$ 作几何和，余 $C_N(h/r)^{1/4-\tau/2}$。令 $\gamma=1/4-\tau/2>0$，用 (6) 得
$$
              \limsup_{r\to\infty}|I_r(\rho/\epsilon)|
                               \le C_N \rho^\gamma .                \tag{9}
$$

## 零横动量的迹

固定 $\rho$，在 $|sP_Y|\ge\delta$ 用光滑截断除去 $sP_Y$。经 $H_\epsilon$ 后测试为 $H_\rho\phi$，有界乘子以 $sP_Y=b-\epsilon^2 a$ 强趋对应的 $b$ 乘子。所删 $|sP_Y|\le2\delta$ 部分，以 (8) 的范数项和 (7) 估计，只读 $\ell\lesssim\delta/\rho$ 及中心带。中心带为 $o(1)$，余下的二幂和在固定 $\rho$ 时随 $\delta\downarrow0$ 消失。故
$$
   \lim I_r(\rho/\epsilon)
     =\int\big\langle \phi(b/\rho,k),Z'(b,k)\big\rangle
                                                 \frac{db\,dk}{b^2}.
$$
取 $b=\rho x,\ k=\sqrt{\rho x}\,v$，该积分等于
$$
   \int e^{-\rho x-v^2/2}
          \big\langle\phi(x,\sqrt{\rho x}\,v),
                          e^{-\rho x\Lambda^2/2}C\big\rangle
                                                       \frac{dx}x\,dv .
$$
(1)、(4) 及 $\mathcal V$ 的一次积分界同时证明绝对收敛及可支配取限。由 (9) 令 $\rho\downarrow0$，得 (2) 对 $\psi$ 成立。最后 $(ab)^N$ 与 $H_{e^t}$ 对易，$dx/x$ 在伸缩下不变，(4) 给绝对可积性，故 Gaussian 平均的左边正是 $z$ 本身的左边。这就可对尚未推进卷积的局域元单独使用 (2)。

[source]: ../../20261211-ising-c4-10-replica-coupling/orbit/source.md
[inlet]: ../../20261211-ising-c4-10-replica-coupling/orbit/inlet.md
[green]: ../../20261211-ising-c4-10-replica-coupling/orbit/green.md
[sector]: ../../20261211-ising-c4-10-replica-coupling/orbit/sector.md
[tail]: ../../20261211-ising-c4-05/energy/tail.md
[core]: ../../20261211-tangent-uniqueness/shell/ground/core.md
[boost]: ../../20261211-tangent-uniqueness/shell/ground/boost.md
