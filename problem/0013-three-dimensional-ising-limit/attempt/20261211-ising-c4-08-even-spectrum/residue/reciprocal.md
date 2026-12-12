# 两个互逆截锥的单点等号

本端 ising-c2-08，Lacia。取[一枚截锥](cone.md)、[模平移的幂](transfer.md)中的三维临界 Ising 模型、单位距磁二点和真实内菱形增广截锥。本页正向只依赖 t16w [单磁质量及支撑 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)、[单切线的等价](../../20261211-conformal-locality/light/single.md)、[纯幂二点加长度等号选定整场](../../20261211-conformal-locality/light/selection.md)和各自候选前提。指数域使用[临界指数稿的余弦分片](critical.md#热波的域)，从物理模图识别读数使用[一枚截锥 (1)–(2)](cone.md#两种截锥的判据)。不需长度二重交换子、角正则、伸缩不变测度或预先的整锥真空分离。

## 单条切线上的结论

任取实际磁切线 $X$，距离 $R>0$ 和倍率 $\gamma>1$。写 $F_{q,X}$ 为截锥稿 (1)，则
$$
 \boxed{\qquad
    F_{\gamma,X}(\sqrt\gamma R)\,
    F_{1/\gamma,X}(R/\sqrt\gamma)\ \ge\ K_X(R)^2.
 \qquad}                                                            \tag{1}
$$
**一组** $R,\gamma$ 取等，便使这条切线成为整场伸缩固定点。固定时任意组均取等，反向采用[固定点的真实长度](uniform.md#连续性与零集)。特别可预先取 $R=1,\gamma=3$。两项分别是过去截锥交换子代数、未来截锥代数中的磁点模四分之一圈范数平方。两者的截锥参数相同，测试点沿零方向对称错开。这个几何对照在下一节明确写出。

若在一条轨道上，(1) 左边与右边之比在 $X$ 换成 $\sigma_s X$、$s\to+\infty$ 后下极限为一，则其前向极限集中有整场固定点，反向同理。也可只在 $\mathcal K$ 上取比值的下确界，为一即得至少一枚固定点。这些说法只用紧性和[有限截锥的连续性](cone.md#指数加权的参考长度尾)。这里未给出该下确界等于一的实际模型证明。

## 从一次 Cauchy 等号到单倍率

取 $u,v>0$，$8uv=R^2$，置
$$
       l=u\frac{\gamma-1}{\gamma+1},\qquad
       c=\frac{\gamma^2-1}{4u\gamma},\qquad
       \psi=\psi_X(u,v),\qquad B=e^{-cQ/2}e^{-l a}.
$$
沿用 $2du\,dv-dy^2$、$2ba=H+k^2$ 与 $Q=b(Y^2+h)$，$H=M^2,h=\Lambda^2$。则
$$
 \begin{aligned}
     x&=B\psi=e^{-cQ/2}\psi_X(u+l,v),\\
     y&=e^{cQ/2}\psi_X(u-l,v),\qquad B^* y=\psi .
 \end{aligned}
$$
因为 $2c(u+l)=\gamma-1,\ 2c(u-l)=1-1/\gamma$，增长指数在真实域内。两点的实位置是 $(-(u\pm l),v,0)$，所用未来截锥是 $C_{c/2}$，过去侧为它的楔模反射。由 (1) 的两份参数，
$$
    \|x\|^2=F_{\gamma,X}(\sqrt\gamma R),\quad
    \|y\|^2=F_{1/\gamma,X}(R/\sqrt\gamma),\quad
    \langle x,y\rangle=K_X(R).
$$
这证明 (1)，也避免了将逆算子 $T^{-1}$ 直接用于点波。等号恰给 $x=\lambda y$，$\lambda>0$。作用 $e^{-cQ/2}$ 得
$$
          e^{-cQ}\psi_X(u+l,v)=\lambda\psi_X(u-l,v).
$$
在固定 $b>0$ 上，横向热核把 $e^{-t k^2}$ 变为 $\gamma^{-1/2}e^{-t k^2/\gamma}$，这里 $t=(u+l)/(2b)$ 且 $4cbt=\gamma-1$。剥去横向及共同的 $e^{-vb}$，写 $v_t=J_X[e^{-tm^2}]$ 与 $C=\sqrt\gamma\,\lambda$，得到
$$
 \boxed{\qquad
      e^{-(\gamma-1)h/(4t)}v_t=C v_{t/\gamma}
                                \qquad(t>0).
 \qquad}                                                            \tag{2}
$$
等式起初对几乎处处 $b$ 成立，向量连续性给出所有 $t>0$。固定点窗里所有光向动量共同出现，因而 (2) 无需另对测试点作全轴扫描。

## 离散缩放

只用 (2) 和余弦分片即可证明下一步。对每个 $k\in\mathbb Z$ 都有
$$
       e^{-(\gamma^k-1)h/(4t)}v_t=C^k v_{t/\gamma^k}.               \tag{3}
$$
正次用指数相加，负次可在正次等式中换元后取谱逆像，指数逆映射在该像上的定义直接由谱定理得到。

令 $n(T)=\int_0^\infty e^{-Tm^2}d\rho_X(m)$。在 (3) 中取 $k=2,-1$，热参数分别为 $t,s$，且
$$
             \frac{s}{t}=\frac{1-\gamma^{-1}}{\gamma^2-1}.
$$
在内积中长度指数抵消。故
$$
        n(t+s)=C\, n(t/\gamma^2+\gamma s)
                          =C\, n((t+s)/\gamma).
$$
于是
$$
                     n(\gamma T)=C\,n(T)\qquad(T>0).                \tag{4}
$$
仅有 (4) 仍可有对数周期。

## 零参数是标量配对的内点

固定 $s,t>0$。利用 (3) 和 (4)，在 $g=\gamma^k$ 上有
$$
        \langle v_s,e^{-(g-1)h/(4t)}v_t\rangle
           =C^k n(s+t/g)=n(t+gs).
$$
两边对 $\Re g>-t/s$ 都能全纯延拓。右侧由磁谱；左侧的意义是将部分增长指数移至 $v_s$。确实 $v_t$ 允许小于 $1/(4t)$ 的实正指数，$v_s$ 允许小于 $1/(4s)$ 的实正指数。在上述开半平面的每个紧集上，
$$
            (1-\Re g)/(4t)<1/(4t)+1/(4s)
$$
有严格余量，可选固定的分配，在 $h$ 的有界谱带上验证后去带。这里绝不需要 $e^{h/(4t)}v_t$ 本身存在。令 $k\to-\infty$，离散测试在内点零聚集，故
$$
 \boxed{\qquad
        \langle v_s,e^{-(g-1)h/(4t)}v_t\rangle
                                   =n(t+gs)\qquad(g>0).
 \qquad}                                                            \tag{5}
$$

在 (5) 左边取 $s=t$ 且将 $g$ 换成 $2g-1$，这个参数大于 $-1$，按上面的两槽配对可用。另取 $s=t/g$。得
$$
   \|e^{-(g-1)h/(4t)}v_t\|^2=n(2gt),\qquad
   \langle v_{t/g},e^{-(g-1)h/(4t)}v_t\rangle=n(2t).
$$
因此 $n(2t)^2\le n(2gt)n(2t/g)$ 对所有 $g,t>0$ 成立。$x\mapsto\log n(e^x)$ 连续且中点凸。按 (4)，减去斜率 $\log C/\log\gamma$ 的一次项后为周期凸函数，只能为常数。所以
$$
            n(T)=n(1)T^{-\delta},\qquad
        \delta=-\log C/\log\gamma\in[\delta_-,\delta_+].
$$
端点范围由磁质量上盖在零和无穷两端给出。

## 真实长度和整场

最后一处 Cauchy 现在处处取等，且交叉配对为正，故
$$
          e^{-(g-1)h/(4t)}v_t=g^{-\delta}v_{t/g}
                                  \qquad(t,g>0).
$$
在 $g=1$ 微分即得 $h v_t=4t(\delta-tH)v_t$。由 Laplace 唯一性，磁质量为 $2n(1)m^{2\delta-1}dm/\Gamma(\delta)$，二点为 $r^{-1-2\delta}$。直接配 $v_s$ 得
$$
        \langle v_s,h v_t\rangle
                      =4st\langle v_s,Hv_t\rangle .
$$
这给 t16w [单切线差型](../../20261211-conformal-locality/light/single.md)对全部偶 Schwartz 测试的零式，可按该稿求导后用偶 Hermite 张成逼近。故按[纯幂加等号](../../20261211-conformal-locality/light/selection.md)选定整场。这个证明从单倍率直接得纯幂，和[幂混合稿](spectrum.md)中只有一次热响应为零时所需的二重交换子及混合排除的输入不同。
