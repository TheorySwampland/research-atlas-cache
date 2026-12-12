# 在反向二次荷远离零的测试上消掉盘模群

Lacia，ising-max-02。题定实际磁切线的增广网，接 12 [嵌套条带 (1)、(4)][strip]（Git blob 7368423aaa9f）、[局部模尾 (1)](../domain.md)（5a6c0dfdbf11）、t16w [单磁支撑](../../20261211-conformal-locality/light/scalar.md)及其候选前提。这里盘的直径先固定为一，旧几何坐标 $u_0=t-x,\ v_0=t+x$，物理动量用 $2ab=k^2+M^2$。$K_O=-\log\Delta_O/(2\pi)$，$U_O(t)=e^{itK_O}$。

## 一致到全部盘模时间

$D=D_1$ 为 02 [两投影稿](hankel.md)的相切开盘，$W$ 为切楔。设 $w\in\bigcap_j\operatorname{Dom}K_W^j$ 满足
$$
       \mathbf1_{B\ge b_*} w=w,\qquad b_*>0,\qquad
       B=\tfrac a{\sqrt2}(Y_-^2+\Lambda_-^2).
$$
这里 $b_*$ 表示荷的下界。任意实 $s\ge1$，任意非负整数 $N,j$，有
$$
 \boxed{\qquad
     \sup_{\tau\in\mathbb R}\left|
       \partial_s^j\langle w,U_W(-s)U_D(s+\tau)v\rangle\right|
       \le C_{N,j,b_*}\,e^{-Ns}
        \|(1+|K_W|)^l w\|\,\|(1+|K_D|)^l v\| ,
 \qquad}                                                            \tag{1}
$$
某个有限 $l=l(N,j)$，$v$ 在右边图域即可。导数固定 $\tau$。只用 $D$ 包含于反向截锥和该截锥的模式。允许 $w$ 为任意单磁光滑紧窗，在 $(a,n,m)$ 中支于 $a,m>0,\ n\ne0$。$n$ 是 $y=k/a$ 的酉 Fourier 频率，因
$$
        B=(n^2/a+a\Lambda_-^2)/\sqrt2,
$$
可取该窗支撑上的 $\min n^2/(\sqrt2 a)$。楔推进在此是正倍率变量的实伸缩，固定窗用到的图范数关于实际切线一致。

证明。记被微分的标量为 $f(s)$。由嵌套条带，以 $z=s-iu$ 向下延拓到 $0<u<\pi$，右槽先取 $U_D(\tau)v$。在最左侧提出 $\exp[-i(e^z-1)B]$，得
$$
           |f(s-iu)|\le \|w\|\|v\|e^{-b_* e^s\sin u}.              \tag{2}
$$
实边界上至 $l$ 阶导数一致受 (1) 两个图范数的乘积控制。只须把楔导数移到左侧，盘导数与 $U_D(\tau)$ 对易。

对 $0<u\le1/2$，至 $l-1$ 阶复导数亦受同一上盖。给一个边界论证。对 $f(z)\exp[-(z-s)^2]$ 在实边与 $\Im z=-1$ 间用 Cauchy 公式，竖边送远。上边积分的各导数在实参数上分部，分母只有一次。近实点减掉分子在 $s$ 的值，余项用再一次导数即可。常数项在对称小段上积分一致有界。下边分母留有正距。去掉 Gaussian 的导数就得所述估计。

取 $u=e^{-s/2}$，先令 $s$ 充分大。半径 $u/2$ 的复盘内由 (2) 有 $\exp(-c b_* e^{s/2})$，Cauchy 使中心各固定次导数只多 $u^{-1}$ 的固定幂。从该中心向实边作 Taylor，至多用 $l=2N+j+3$，最后一项用上段至边界的导数界。得 (1)。有界 $s$ 段直接用实边导数界。没有把模群在实边的弱解析估计当作向量范数估计。

## 点波的图

设 $\eta_h=e^{-h(a+b)}\Phi_X,\ 0<h<1/8$。有
$$
 \boxed{\qquad
      \|(1+|K_D|)^l\eta_h\|\le C_l g_X(h),\qquad
                             g_X(h)=\sqrt{K_X(h)} .
 \qquad}                                                            \tag{3}
$$
先换单位至 $X_h$，化为在 $D_h$ 上估计 $\eta_1$ 的图，盘直径为 $1/h$。$a+b=\sqrt2 E$，$E$ 为通常时间能量。用空间半径 $\delta$ 的实光滑概率面窗作用于零时磁点，得到 $A_\delta\Omega$，有 $\|A_\delta\Omega\|\le C\delta^{-\beta}$，由面二点及滑动上幂。它从属于固定半径的菱形，在左、右两侧取两枚固定半径的内菱形，盘和盘对易侧对所有小 $h$ 分别包含它们。因此[局部模尾 (1)](../domain.md)给
$$
 \|\mathbf1_{|K_{D_h}|>L}e^{-\sqrt2 E}A_\delta\Omega\|
                    \le C\delta^{-\beta} e^{-\gamma L}.
$$
若半径小于 $\sqrt2$，把局部模尾证明中三份虚参数留在固定正紧集即可。普通范数中去面窗只付 $C\delta$，因空间动量至多 $E$ 且 $E e^{-\sqrt2 E}\Phi$ 有共同范数上盖。取 $\delta$ 为小常数乘 $e^{-\gamma L/2}$，得到共同指数尾，换回即 (3)。以上也可用从属集内小窗实乘法的有界谱截断，去截断只需热作用前的二次范数。

## 直接后果

取 $0<\theta\le1$ 固定。在 $s\ge\theta\log(1/h)$ 上，(1) 对 $v=\eta_h$ 的左端为 $O_{j,n,\theta,w}(h^n)$，$n$ 任意。特别可令 $\tau=\log h$，分别在 $s=-\log h$ 取值和一次导数。前者是大推进后原磁波的小量，后者给
$$
        \langle w,U_W(\log h)(K_W-K_D)\eta_h\rangle
                                                     =O_n(h^n).     \tag{4}
$$
$\eta_h$ 属于两份模生成元域，楔侧可用同一模尾。后续[真实模群的误差](window.md)将比较两轴几何荷在同一测试上的值。

[strip]: ../../20261212-ising-12-scale-flow/strip.md
