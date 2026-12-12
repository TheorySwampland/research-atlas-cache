# 奇剪切远尾缺口给出每一尺度的局部方程

Lacia，ising-max-06，2026-12-12。固定题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线 $X$，用同一增广网。取本端[远端能量 (1)–(7)](../pencil/energy.md)、[固定窗 (1)–(2)](../pencil/window.md)、[一次矩 (7)–(8)](../pencil/median.md)、[奇部单调量 (1)](../pencil/monotonicity.md)及 02 [单纤维换轴 (1)](../../20261211-ising-c4-02-entropy/balance/vector.md)的候选上游，Git blob 依次为 `cc8c6d37`、`865d3772`、`00112c16`、`c588bcde`、`4c7ccc0e`。本页的两个动量可在任一正半轴点取值，无先后限制。无需伸缩平均、整锥的标准性或模群作用。

## 远尾和局部缺口

取正质量内部算子 $\mathsf M$，$H=\mathsf M^2$，$\mathcal V=\operatorname{Dom}\mathsf M$。$\Lambda$ 为真长度，$M$ 为质量谱变量，$D_X$ 为一份剪切谱。记
$$
 \begin{gathered}
    W_p=J_w[M/(M^2+p^2)],\qquad C_p=J_w[p^2/(M^2+p^2)],\\
    \Phi_p=e^{p\Lambda}W_p,\qquad
    B_p=p^{-1}\left(\lim_{R\to\infty}\mathsf M\eta_R(\Phi_p-W_p)-C_p\right),\\
    A_p=D_X[(M^2+p^2)^{-1}],\qquad
    L(p,q)=\langle b_p,b_q\rangle,\qquad
    Q(p)=\|B_p\|^2=A_p-L(p,p)/p .
 \end{gathered}
$$
这里 $\eta_R$ 是远端能量稿截断，$\Phi_p$ 仅在有限长度带上直接读。$b_p$ 为固定窗稿的实正核 $L$ 的任意 Gram 实现。该稿 $B_p$ 的第二分量为零，因为 02 换轴 (1) 给 $\mu(\{0\})J_w=0$，而 $\Lambda=0$ 处位置概率必集中于零。因而
$$
  Q(p)=A_p-2\lim_{R\to\infty}e^{2pR}\|\mathbf1_{\Lambda>R}W_p\|^2.
$$

对任意 $p,q>0$，有
$$
 \boxed{\begin{aligned}
  &(H+q^2)(W_q-e^{-q\Lambda}\Phi_p)
                   =(q-p)e^{-q\Lambda}\mathsf M B_p
                                 &&\text{于 }\mathcal V^*,\\
  &\|(H+q^2)^{1/2}(W_q-e^{-q\Lambda}\Phi_p)\|
                        \le\sqrt{2}\,|q-p|\sqrt{Q(p)} .
 \end{aligned}}                                                     \tag{1}
$$
第一行的差在 $\mathcal V$ 中，两个被减项单独未必在内。$q=p$ 时将两边除以 $q-p$ 后连续取值，左侧差商为 $V_p=\partial_pW_p+\Lambda W_p$。另有两动量等式
$$
 \boxed{\quad
       (p+q)\|B_p-B_q\|^2+2\|b_p-b_q\|^2
                             =(q-p)(Q(p)-Q(q)).
       \quad}                                                       \tag{2}
$$
特别 $Q(p)$ 非增且 $p^2Q(p)$ 非减。取一次矩稿的 $F(p)=\|(H+p^2)^{1/2} V_p\|^2$ 和奇部单调量 $\mathcal G(p)$，有
$$
 \boxed{\qquad
       F(p)\le 2 Q(p),\qquad
       \mathcal G(p)\le F(p/2)\le 8 Q(p).
       \qquad}                                                      \tag{3}
$$
故若任意一端的 $Q$ 比 (2) 所容许的最低阶还小，即在 $p\downarrow0$ 有 $\liminf Q(p)=0$ 或 $p\uparrow\infty$ 有 $\liminf p^2 Q(p)=0$，则整条切线的 $Z_X$ 在正长度上为零。对非零 $Z_X$，由[逐条严格性](../pencil/single.md)（`0457b271`），全轴上
$$
                     Q(p)\ge \tfrac18\mathcal G(1)\min(1,p^{-2})>0.
$$
特别 (3) 给同一尺度的有常数比较。把每条切线的 $p$ 选为一并对任一中心测度积分时，非负量可同为无穷，未作两个无穷剪切量的相减。

## 源项与边界

在真长度有限段上用 $D=[H,\Lambda]$ 的型，配对时可截平长度。按远端能量 (3)，$[D,\Lambda]=-2(1-P_0)$，$P_0=\mathbf1_{\Lambda=0}$，从而
$$
       e^{q\Lambda}(H+q^2)e^{-q\Lambda}=H-qD+q^2P_0 .
$$
先以同稿 (5) 的偶 Fourier 窄窗取 $W_{p,\epsilon}=\theta(\epsilon\mathsf M)W_p$，记 $\Phi_{p,\epsilon}=e^{p\Lambda}W_{p,\epsilon}$。平滑源
$$
    S_\epsilon=(H+p^2)W_{p,\epsilon}=J_w[M\theta(\epsilon M)]
$$
与 $p$ 无关，支在 $\Lambda\le\epsilon$，范数 $O(\epsilon^{-3/2})$。平滑后的奇剪切波同样无零长度分量。在有限长度测试上先按型写
$$
 \begin{aligned}
 H\Phi_{p,\epsilon}&=pD\Phi_{p,\epsilon}+e^{p\Lambda}S_\epsilon,\\
 K_{p,\epsilon}
   &:=\{H(\Phi_{p,\epsilon}-W_{p,\epsilon})-p^2W_{p,\epsilon}\}/p\\
   &=D\Phi_{p,\epsilon}+(e^{p\Lambda}-1)S_\epsilon/p .
 \end{aligned}
$$
因此
$$
 \begin{aligned}
 &(H+q^2)(W_{q,\epsilon}-e^{-q\Lambda}\Phi_{p,\epsilon})
                     -(q-p)e^{-q\Lambda}K_{p,\epsilon}\\
 &\hspace{8mm}=
  \left(1-e^{(p-q)\Lambda}
      -\frac{q-p}{p}(e^{(p-q)\Lambda}-e^{-q\Lambda})\right)S_\epsilon .
 \end{aligned}                                                      \tag{4}
$$
括号在长度零点有二阶零，故右端普通范数 $O_{p,q}(\sqrt\epsilon)$。单独扔掉一次零的源项会漏掉边界。

固定任意有紧长度支撑的 $\mathcal V$ 测试。$\Phi_{p,\epsilon}-W_{p,\epsilon}$ 经光滑长度截断后在 $\mathcal V$ 收敛，直接用远端能量 (5)。$K_{p,\epsilon}$ 的第二行定义于是趋于 $\mathsf M B_p$，因为 $\mathsf M C_p=p^2W_p$，且在此测试上 $\eta_R$ 足够大后不影响型配对。左端的差可写成
$$
       W_{q,\epsilon}-W_{p,\epsilon}
             +(1-e^{(p-q)\Lambda})W_{p,\epsilon}.
$$
前项按有理质量公式在图内收敛，后项先在有限长度带用同一个 (5)。对极限后项去掉大端截断时，(5) 只要求乘子和导数对 $W_p$ 的平方谱可积，按远端能量 (4) 的单位带估计，增长指数为 $p-q<p$ 即够。因此极限差属于全局 $\mathcal V$。紧长度测试在图中稠密，乘 $e^{-q\Lambda}$ 的图有界性见下段，故 (4) 给 (1) 第一行。

取 $f=e^{-q\Lambda}/\sqrt2,\ g=\sqrt{1-f^2}$。任意 $u\in\mathcal V$ 有
$$
 \|\mathsf M f u\|^2+\|\mathsf M g u\|^2
      =\|\mathsf M u\|^2+\|(1-P_0)(f'{}^2+g'{}^2)^{1/2}u\|^2
        \le\|(H+q^2)^{1/2}u\|^2 .
$$
确实 $f'{}^2+g'{}^2=q^2 f^2/(1-f^2)\le q^2$，公式由长度二重对易子和 $f^2+g^2=1$ 得。大端可用在紧带上保持 $\Lambda$、导数不超过一并在远端恒定的长度截平。截平的恒等式先给 $\mathcal V$ 上一致乘子界，再用闭性、弱下半连续性得不等式。也可先对 $\operatorname{Dom}H$ 用远尾趋零取得图收敛，再用一致界去掉额外域。由此在 (1) 第一行以极限差本身测试得第二行。$q\to p$ 的差商在普通空间的极限由有理波和指数尾直接得到，在图中则用第一行右侧及预解的连续性，给 (3) 首式。

## 余量随动量的变化

由固定窗 (1) 有 $(p+q)\langle B_p,B_q\rangle=pA_p+qA_q-2L(p,q)$，展开即为 (2)。若 $q>p$，同式给
$$
    \langle q B_q-pB_p,B_p-B_q\rangle=\|b_p-b_q\|^2\ge0 .
$$
故 $(p+q)\sqrt{Q(p)Q(q)}\ge pQ(p)+qQ(q)$，解二次式即得 $p\sqrt{Q(p)}\le q\sqrt{Q(q)}$。由一次矩稿 (7) 和 $\mathcal G$ 非增，
$$
 F(p/2)\ge p\int_{p/2}^{p}\mathcal G(t)t^{-2}dt\ge\mathcal G(p).
$$
与前述上盖合起来得到 (3)。

## 对全律的作用

[02 单纤维 (2)](../../20261211-ising-c4-02-entropy/balance/fiber.md)（`86173a92`）把正长度 $Z_X=0$ 接到该切线尺度律，使用同稿和 02 零动量接触的上游候选输入。若两端小量条件在每枚切线上至少满足一项，即可由[02 余项判据](../../20261211-ising-c4-02-entropy/balance/cone.md)（`34b60200`）接上 07 选择稿及完整 C。未取得该小量，也未由 (1) 反控远尾。
