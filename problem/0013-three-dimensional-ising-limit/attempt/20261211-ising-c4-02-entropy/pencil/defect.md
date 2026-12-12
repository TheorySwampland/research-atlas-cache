# 联络偏差与位置差的二择一

ising-02，Lacia。沿用[二原子定量间隙](gap.md)的候选输入，**去掉 $Cd=0$**。取伸缩不变概率，单个剪切谱系数有限，$d\ne0$，应力列按 $\|d\|=1$ 同时重标。此时仍有 $D\ge1$，由[径向传递 (1)](../../20261211-ising-c4-08-even-spectrum/radial.md)在 $s=1$ 得出。记 $T=iC$，
$$
       \eta=\|T d\|_{\mathcal V_A^*}
            =\tfrac13\|(1+A)^{-1/2}(A-9/4)d\| .
$$
第二个表达式由[角方程 (8)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)，按型理解。这里不要求 $d$ 在 $A$ 的算子域。

## 结论

单个偏振谱常数 $D$ 仍取归一后的值。对绝对常数 $c,C>0$，
$$
   \boxed{\begin{aligned}
     |B-\pi/2|&\le C\sqrt D\,\eta ,\\
     \eta\ge c D^{-1/2}
        &\qquad\text{或}\qquad J_0/B-1\ge c D^{-11}.
   \end{aligned}}                                                  \tag{1}
$$
等价地，可在第二个选择中使用 $J_0-B\ge c' D^{-11}$，调整常数即可。这里 $0<B=(\pi^2/4)\mathbb E|X|\le\pi^2/4$，不能先使用 $\mathbb E|X|=2/\pi$。特别 $J_0=B$ 会强迫角谱相对 $9/4$ 有可量化的偏差。尚未证明这两项都足够小。

## 带联络源的方程

记 $D_\lambda=\lambda\partial_\lambda$，
$$
   v_c=\sigma d\,(1-(1+\lambda)e^{-\lambda})/\lambda,\quad
          w=v_1-v_c,\qquad K=1-\partial_\lambda^2+2/\lambda^2 .
$$
由[伸缩积分式 (4)](../balance/virial.md#局部方程和可积性)的局部方程及角方程，
$$
   \boxed{\quad
    K\langle Fd,w\rangle=-\lambda^{-2}\Big(
        \langle [A,F]d,w\rangle+
                 2\langle FTd,(D_\lambda-2)w\rangle\Big).
      \quad}                                                       \tag{2}
$$
此处用 $F=1$ 或固定的实 $F=\nu(g)$，$g\in C_c^\infty$。验证时有
$$
   \mathsf M^2+1=
      K+\lambda^{-2}\left(A-9/4-2T(D_\lambda-1/2)\right).
$$
将 $A-9/4$ 移到第一槽 $Fd$，得到 $[A,F]d-3FTd$，$T$ 斜 Hermitian 且与 $F$ 按型对易，所以其余项为 $2\langle FTd,(D_\lambda-1/2)w\rangle$。在正轴开带 $(1+\mathsf M^2)v_1=Z$，而 $K v_c=Z$，$v_c$ 的附加项只含 $Td$，与 $Fd$ 配对由[乘子循环压缩 (1)](../../20261211-ising-c4-08-even-spectrum/ward/cyclic.md)消失。故得 (2)。

需要的统一图估计为
$$
       \int_0^\infty\big(
          \|w\|_{\mathcal V_A}^2+\|D_\lambda w\|_{\mathcal V_A}^2\big)
                  d\lambda\lesssim D .                            \tag{3}
$$
$v_c$ 一项由 $A(d)=9/4$ 直接成立。$v_1$ 的底空间至二阶 Euler 导数范数由真实有理质量波受 $C\sqrt D$ 控制。按伸缩积分式的图证明，$z=Z_1$ 时
$$
     \mathcal L D_\lambda v_1=\lambda^2(D_\lambda+2) z,
               \qquad \mathcal L=\lambda^2\mathsf M^2 .
$$
右边的二次范数受 $C\sqrt D$ 控制，因为[接触长度表达 (3)](../contact.md)给 $\lambda^2 Z_p$ 的固定一次 $p$ 导数相同上盖，$\partial_p Z_p|_1=(1+D_\lambda)z$。例如对参考长度输出用尾投影比较，再乘 $4R^3dR$ 积分，所需输入的二次矩加权范数有限，$D$ 只来自剪切嵌入。取双端截断 $\chi$，要求 $\chi,D_\lambda\chi$ 一致有界，则
$$
 \|\mathsf M(\lambda\chi D_\lambda v_1)\|^2
  =\Re\langle\chi^2D_\lambda v_1,\mathcal L D_\lambda v_1\rangle+
                \|\partial_\lambda(\lambda\chi)\,D_\lambda v_1\|^2
  \lesssim D .
$$
由[角型符号比较](../balance/virial.md#局部方程和可积性)得到 $D_\lambda v_1$ 的角图界。$v_1$ 本身同理，得 (3)。

## 两次读取

先取 $F=1$。按[解核 (8)](gap.md#真长度上的解核)的 $k=1$ 估计，以 (3) 控制 (2) 的右边，得到
$$
                 \int_0^\infty \lambda |\langle d,w(\lambda)\rangle|
                                d\lambda\lesssim\sqrt D\,\eta .
$$
按[接触和式 (1)](../sum.md)及 $Z_1=(1+\lambda)e^{-\lambda}Z-w$，
$$
        2B=\langle Z,\lambda^2 Z_1\rangle
               =\pi-\sigma\int_0^\infty\lambda\langle d,w(\lambda)\rangle
                                                                 d\lambda .
$$
这给 (1) 第一行。下文只需考虑 $\sqrt D\,\eta$ 小于足够小的固定常数，因此 $B$ 有绝对正下界。

再令 $F$ 取[解核稿的截断测试](gap.md#真长度上的解核) $\nu(\chi(\cdot/n)g_\lambda)$ 的实虚部，$g_\lambda(y)=(1-e^{i\lambda y})/\lambda$。角乘子有一致图上盖，因为 $|g_\lambda|\le |y|$，截断后的导数模有界，可直接用[角型式 (4)](gap.md#角型的一阶对易子)。所以 $\|FTd\|_{\mathcal V_A^*}\lesssim\eta$。该稿 (2) 仍然成立，其证明中 $a(hd)$ 所用的恰是[乘子循环压缩 (1)](../../20261211-ising-c4-08-even-spectrum/ward/cyclic.md)，不必有 $Ad=9d/4$ 的算子式。$h=h(Q)$ 时可先用多项式，再取图极限。多项式逼近至一阶已在 $d$ 上给图收敛，由同一压缩式可见。

令 $\delta=(4/\pi^2)(J_0-B)=\mathbb E[\mathbf1_{XX'>0}|X-X'|]$。同号间距与角尾只需共同二阶矩及同号动量式，故[角梯度与角尾 (5)–(6)](gap.md#由同号间距控制角梯度)完全保留。由于 $0\le\delta\le1$，仍可取同样的 $H=\delta^{-1/4}$。在 (2) 的两项分别用解核稿 $k=3/4,0$，按相同方式解限，得到
$$
      |\langle N,w\rangle|
         \lesssim\sqrt D\Big((R\delta+\tau(R)+\sqrt\delta)^{1/4}
                                                     +\eta\Big).
$$
而 $\Re\langle N,w\rangle=\sigma^2\mathbb E[X\arctan X]$，仍由接触和式及第二极点消元得出。由 $\mathbb E|X|=4B/\pi^2$ 与 Cauchy，右边有绝对正下界。使 $\sqrt D\,\eta$ 的门槛足够小，便能去掉上界中这项。余下与[间隙稿末节](gap.md#配对的正下界)完全相同，得 (1) 的第二行。
