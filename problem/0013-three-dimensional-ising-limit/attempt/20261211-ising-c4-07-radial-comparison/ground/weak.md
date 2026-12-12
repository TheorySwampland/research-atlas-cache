# 从一列半径的磁面弱读数接回完整选择

本端 ising-c4-07，Lacia。采用[逐高度读数 (1)](rotation.md)、[磁归一 (1)–(3)](../exterior/power.md)、t16v [法向上盖 (1)](../../20261211-tangent-uniqueness/shell/stationary/normal.md)、t16x [伸缩导子 (1)–(5)](../../20261211-ising-kac-fold/generator/velocity.md)及其候选前提。固定一枚实际切线 $X$。$A$ 是物理时间生成元，$v_{r,x}$ 为正取向单位首态，
$$
  B_{r,x}=r^{-1}L_{r^2+|y-x|^2},\quad
  H_{r,x}=B_{r,x}-\lambda_r,\quad
  a_r=(v_{r,0},r A v_{r,0}),\quad k_{r,x}=(r A-a_r)v_{r,x}.
$$
真面配对按双线性记。令 $N_r=g_X(r)/\ell(X_{[r]})$，$F_r(f)=N_r\int f(x)v_{r,x}d^2x$，$\psi$ 取任一固定的二维正方差高斯概率密度。对原始面磁指数 $E=\exp(i\xi(g))$，$g$ 为任意实光滑紧支面窗，令

$$
    \mathscr W_{r,x}(E)
        =(v_{r,x},\mathsf D_{y-x}E)-(k_{r,x},E).
$$

这里 $y-x$ 指以 $x$ 为中心的伸缩速度，
$\mathsf D_{y-x}=\mathsf D_y-\sum x_i\partial_i$。按[逐高度读数 (1)](rotation.md)换元，有

$$
 \boxed{\quad
   \mathscr W_{r,x}(E)
       =\lim_{s\downarrow0}
             \tfrac12\big((H_{r,x}-2)P_s E,k_{r,x}\big).
      \quad}                                                      \tag{1}
$$

只在**固定**的 $r,x$ 取右边极限，$s/r\downarrow0$。在下面作 $r$ 极限时始终先取完它。无需 $k_{r,x}$ 在 $H_{r,x}$ 的算子域。

## 充分条件与所有子列极限

对任一实际切线、任意一列 $r\downarrow0$ 满足 $a_r\to a_*$，有

$$
 \boxed{\quad
    \lim_{r\downarrow0} N_r\int\psi(x)\mathscr W_{r,x}(E)d^2x
                       =\big(a_* \xi(\psi)-V(\psi),E\big).
       \quad}                                                       \tag{2}
$$

极限取在该列上。因而只要在每条实际切线上分别有**一列** $r\downarrow0$，对所有这些 $E$ 有

$$
  \boxed{\qquad N_r\int\psi(x)\mathscr W_{r,x}(E)d^2x
                                     \longrightarrow0 ,\qquad}     \tag{3}
$$

就能在所引选择链下得到完整 C。每条切线只需一枚固定中心平均窗。对不同切线可选不同的半径序列。条件 (3) 仍待证。

核对 (2)。将 $\mathsf D_{y-x}$ 展开，左边在取极限前为

$$
    (F_r(\psi),\mathsf D_y E)
       -\sum_i (F_r(x_i\psi),\partial_i E)
       -r (A F_r(\psi),E)+a_r(F_r(\psi),E).                       \tag{4}
$$

前两项用[平移振幅 (1)](../exterior/amplitude.md)或[磁归一 (1)](../exterior/power.md)的 Schwartz 延拓，分别将 $F_r(\psi),F_r(x_i\psi)$ 在二次中换为 $\xi(\psi),\xi(x_i\psi)$。第三项趋零，因[法向上盖 (1)](../../20261211-tangent-uniqueness/shell/stationary/normal.md)给 $\|A F_r(\psi)\|\le C_\psi g_X(r)$，其中单位片上界对平移不变，按各片上确界求和。$r g_X(r)\to0$。第四项有显然的二次极限。

由 t16x [伸缩导子 (3)–(4)](../../20261211-ising-kac-fold/generator/velocity.md)和水平平移的反对称性，前两项极限之和恰为

$$
  -\big(\xi(-\operatorname{div}(x\psi))+V(\psi),E\big)
           +\sum_i\big(\xi(-\partial_i(x_i\psi)),E\big)
                    =-(V(\psi),E).
$$

原始面磁窗可用指数的一阶差商，$V$ 按 Schwartz 连续，均在相应导子图中传递。得 (2)。这一步不把磁指数线性张成当作二次时钟的型核。

由 $0\le a_r\le\lambda_r\le C$，(3) 中可再取使 $a_r\to a_*$ 的子列。在同一条切线上全部紧支光滑实窗的磁指数是总族，(2) 给 $V(\psi)=a_* \xi(\psi)$。平移此式并按任意 Schwartz 面窗卷积，因高斯窗 Fourier 变换处处非零，对所有 Fourier 变换光滑紧支的窗均有相同等式。再由 Schwartz 连续性扩展到全部窗。磁二点与[逐槽速度 (2)](../../20261211-ising-kac-fold/generator/velocity.md)给 $a_*>0$。按该稿的逐槽判据得整场尺度律，若每条实际切线如此，接[固定点选择](../../20261211-tangent-uniqueness/shell/ground/selection.md)及所列上游得到 C。

对有尺度律的切线，正高度磁点为首态，$H_{r,x}k_{r,x}=2 k_{r,x}$，参见 t16y [单频 (1)–(5)](../../20261211-scale-rigidity/lacunary/frequency.md)。所以 (3) 也必要。需要的只是 (1) 的平均在 (3) 的标度消失，未要求每个半径上都能由 (1) 的零读数认出单频。

## 只用线性磁窗时的逐半径限制

在某个固定半径和中心，先换元为 $r=1,x=0$，记 $a=a_1,\lambda=\lambda_1$。假定对全部原始磁线性窗，$\mathscr W_{1,0}$ 的读数为零，且[球面旋转 (2)](rotation.md)对两方向的磁线性窗也成立。这两项都可从对应的指数形式对测试强度求一次导数。则有

$$
  \boxed{\qquad
     2a=\lambda,\qquad
     (v,\xi(f))=C_X\int(1+|y|^2)^{-\lambda/2} f(y)d^2y,
                       \qquad C_X>0 .
         \qquad}                                                   \tag{5}
$$

令 $F(y),T(y)$ 分别是 $(v,\xi(\cdot))$、$(v,V(\cdot))$ 的分布核。它们是径向光滑函数。确实两者在固定紧支面窗上有有限阶分布界，任意水平导数都可移到 $v$ 上，由[水平解析 (3)](../review-heat/profile.md)仍有同一阶的分布界，局部 Sobolev 嵌入即够。由[初值 (4)](../review-heat/profile.md)第一式，$(A v,\xi(\cdot))$ 的核为 $\lambda F/(1+|y|^2)$。于是以 $d=|y|>0$ 记，
$$
        d F'(d)+T(d)=\big(\lambda/(1+d^2)-a\big)F(d),\qquad
        (1+d^2) F'(d)/d+2T(d)=0 .
$$

消去 $T$ 得
$$
        \frac{d^2-1}{2d}F'(d)=\big(\lambda/(1+d^2)-a\big)F(d).
$$

由[磁归一证明中的清洁中转](../exterior/record.md#一个一致正下盖)，对一枚与首态有严格正重叠的固定正磁体窗和 $d=1$ 附近的面磁点应用同一个递增三端比较。因所选体磁窗在固定正高度，清洁小盒半径可小于该高度的固定比例，另一端面磁点与它的二点在此紧区间一致离零。故 $F(1)>0$。直接代入等式得 $2a=\lambda$，微分方程的连续解即 (5)，并且 $T=(\lambda/2) F$。

仅有 (5) 没有确定原始面律的高阶矩。将 (3) 的测试限于线性窗，在各自子列上也只会得到 $-d K'(d)=2a_* K(d)$。
