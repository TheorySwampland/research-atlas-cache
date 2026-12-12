# 远端磁荷的精确标记

采用[一次法向导数](normal.md)及其输入。另用 03 端[逐图样秩一与端点局部化 (2)、(6)–(7)](../../20261211-ising-c4-03-even-channel/annealed.md)、[重权混合 (1)](../../20261211-ising-c4-03-even-channel/mixing.md)和主端[远磁荷 (2)](../plane/charge.md)。下文在一枚实际切线上推导，未假设尺度律。

## 标记的局部存在

取一枚总质量一的非负光滑体窗 $\varphi$，支于 $\{z_3\ge c,\ |z|\le C\}$，$0<c<C$。记
$$
    F_L=X(\varphi_L),\quad \varphi_L(z)=L^{-3}\varphi(z/L),
            \quad p_L(y)=p_{F_L}(y)
$$
其中 $p$ 见[一次导数 (3)](normal.md)。对任意有界片 $D$ 内的位置和真面记录的联合读数 $U(y,\xi)$，定义
$$
     \eta_L(U)= E\int_D U(y,\xi)\frac{N^{F_L}(dy)}{p_L(y)} .
$$
这是一族正测度，位置边际为面积。对 $D$ 半径 $r$ 并在原点附近、$L\ge C_* r$，有与 $\varphi$ 无关的正测度 $\eta$，满足
$$
 \boxed{\quad
       \eta_L(U)=\eta(U)\big[1+O((r/L)^\delta)\big]\qquad(U\ge0).
       \quad}                                                       \tag{1}
$$
$C_*,\delta>0$ 与误差常数允许依赖 $c,C$，$r$ 为包住 $D$ 及原点的方片半宽，$\delta$ 可统一。适用所有非负可测 $U$。$\eta$ 在各有界片相容，平移、面内旋转及翻号不变，位置边际仍为面积。对固定有界片，$\eta$ 的记录边际对原真面律有二次可积密度。最后一项只对**将位置积分掉以后**的记录边际成立。

## 固定倍率的比较

计算 $\eta_L$ 时可将 $N^{F_L}$ 换成物理尺度 $h$ 的近端 $A_h^y$，权改用
$$
        W_{h,L}(y)=
        \frac{\Gamma_\xi(A_h^y,F_L)}
                          {E\Gamma_\xi(A_h^y,F_L)} .                 \tag{2}
$$
在 $U=f(y)J(\xi)$、$f,J$ 有界时，送 $h\downarrow0$ 即得 $\eta_L$。这是[一次导数 (1)、(3)](normal.md)，因为 $g(h)E\Gamma_\xi(A_h^y,F_L)/h$ 在紧片上一致趋于正连续 $p_L(y)$。

固定 $y\in D$，比较两枚窗口 $F_L,F'_{L'}$，$L'\in[L,2L]$，支撑均如上。回到原格，宏观尺度均乘同一格半径，略去整数取整。作两项比较时，$A_h^y$ 的磁单位任意同取，两枚远窗的磁单位也可各自改为远尺度的 $1/g_L$。取 $0<h\le r$，$R=c_0L$，$c_0$ 充分小只依赖 $c,C$ 与秩一稿的 $M$。原格参考站以 $y$ 为水平中心，近高 $h$，远高 $R$，各自除轴距二点平方根，记其条件协方差为 $b$。对 $B=F_L,F'_{L'}$ 有
$$
             \Gamma_\xi(A_h^y,B)/b
                  =L_0(A_h^y)N_0(B)+O((r/L)^\delta) .              \tag{3}
$$
下面核对各因子的范围。$L_0$、$N_0$ 有统一正的上、下界，因两端的移动均是固定倍高度的清洁 Harnack，见 03 端[点标记 (5)–(6)](../../20261211-ising-c4-03-even-channel/mark.md)所用的端点比较及 05 端[贴壁稿 (1)–(3)](../../20261211-ising-c4-05/wall.md)。对 $B$ 的单站用不穿过真面的清洁路径，代价只随 $c,C,c_0$。按窗正权积分即可。读数需作有界化时，远窗中每一站可先在它自己的清洁小盒壁上预测；各站到近端与真面有固定比例余量。对近窗同理。

置 $x=r/L$。取局部化半径
$$
      u=r x^{-1/3},\qquad v=R x^{1/3},\qquad
      t=h x^{-\theta},\qquad T=R x^\theta
$$
其中 $0<\theta<1/3$ 足够小。$L_0$ 只读距 $y$ 至多 $u$ 的底面，$N_0$ 只读 $v$ 外。03 端[端点局部化 (7)](../../20261211-ising-c4-03-even-channel/annealed.md)给 $L_0$ 误差
$$
       C\big[(h/t)^\gamma+(t/u)^\lambda(t/h)^A\big]
                    \le C(x^{\theta\gamma}+x^{(1/3-\theta)\lambda-\theta A}).
$$
$N_0$ 误差有同一上盖。这里 $\gamma,\lambda>0$、$A<\infty$，故可选取正幂。这就给 (3)，其中 $L_0$ 与外窗的选择无关。底面在 $y$ 附近半宽 $2r$ 内的全部记录都属于 $u$ 内端。

按 $b\,d\pi/E b$ 重权，此时在这两端之间有[重权混合 (1)](../../20261211-ising-c4-03-even-channel/mixing.md)。对非负 $J$ 仅读 $D$，将 (3) 乘 $J$ 后求期望。误差对重权下的 $E J$ 为相对正幂，因为主项有统一正下界。对 $J=1$ 也做一次，得
$$
   \frac{E[J\,\Gamma_\xi(A_h^y,B)]}{E\Gamma_\xi(A_h^y,B)}
      =
   \frac{E[J b L_0(A_h^y)]}{E[b L_0(A_h^y)]}
                          [1+O(x^\delta)] .
$$
右端主项与 $B$ 无关，故两枚外窗的左端逐 $y$ 有相对误差 $O(x^\delta)$。其中 $\delta$ 可缩小。

传递格极限时只保留两窗左端的相对比较。固定 $h,r,L,L'$，由[整面条件强极限](../../20261211-tangent-uniqueness/fk/sharp.md)及 Wick 截断先对非负有界连续柱函数 $J$ 传递。按窗正权积分，前式可取两枚 $A_h^y$ 为同一固定的光滑窗。两层的分母与各自单位有关，传极限时各层同乘的因子在商中抵消。于是对任意非负有界 $f$，先积分 $f(y)\,d^2y$ 再送 $h\downarrow0$ 得 $\eta_L(fJ)$ 与 $\eta_{L'}'(fJ)$ 的相对比较。按柱函数逼近、单调类以及不交矩形的可加性，比较适用于给定有界片上的联合正测度。故对全部 $U\ge0$ 有
$$
                   \eta_{L'}'(U)
                       =\eta_L(U)[1+O((r/L)^\delta)] .            \tag{4}
$$
此处 (3) 的常数不依赖微观高度 $h\le r$，没有交换两个无一致控制的极限。

## 远端极限

(4) 对相邻二幂及任意档内半径均成立。相对误差二幂可和，故在有界片内有总变差极限，且 (1) 对全部非负读数成立。固定足够大的 $L$，结合[一次导数 (4)](normal.md)得记录边际的二次密度界。对 $D$ 和更大片取同一个窗族，得到相容性。固定平移或面内旋转只改变所用的外窗，仍可用同一组 $c,C$ 的放宽版，故极限不变。翻号不改变条件协方差。由记录边际的二次密度，同一有界片内的固定多项式读数均可使用，且对 $L$ 充分大有一致可积性。

## 远端磁荷

记 $\mathcal L_X$ 为主端的[远端磁荷](../plane/charge.md)。对于任一真面磁柱多项式 $G$，
$$
               \boxed{\quad \mathcal L_X G
                        =\eta\big(\nabla_y G(\xi)\big).\quad}       \tag{5}
$$
事实上 $A u_{F_L}=-u_{\partial_{\rm shift} F_L}$，其中 $\partial_{\rm shift}$ 把读数沿正法向平移后求导。因此
$$
     A u_{F_L}
        = u_{X(\partial_3 \varphi_L)},\qquad
     p_L(0)=\int K(|z|)\partial_3\varphi_L(z)\,d^3z
                                  \asymp K(L)/L .
$$
后一等式用 (3) 的二点表达、分离导数上盖与严格径向斜率下盖。下盖也可由 $K$ 的凸性和滑动幂取得，取充分大的定额 $M$ 使 $K(MR)\le K(R)/2$，则 $-K'(R)\ge K(R)/(2(M-1)R)$。对有界 $y$ 有 $p_L(y)/p_L(0)\to1$ 一致。由[远腿相对估计 (2)–(3)](../../20261211-tangent-uniqueness/transport/charge.md)，原格远站可在 $L$ 量级高处逐站取同一首项，对有号窗 $\partial_3\varphi_L$ 的误差以绝对窗求和，至多 $O_G(L^{-\gamma}K(L)/L)$。面磁窗传递用[主端 (2)](../plane/charge.md)的同一做法。因此
$$
      \mathcal L_XG
        =\lim_{L\to\infty}\frac{E[(A u_{F_L})G]}{p_L(0)}
        =\lim_{L\to\infty}\eta_L
             \left(\frac{p_L(y)}{p_L(0)}\nabla_yG\right).
$$
应用 (1) 即得 (5)。

(5) 的权 $\eta$ 只从一份真面记录的条件协方差构造，与 05 端[正高度读数的原格远端标定 (4)](../../20261211-ising-c4-05/evolution/height.md)的极限顺序及读数域不同。
