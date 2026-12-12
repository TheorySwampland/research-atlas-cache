# 扣除单磁系数后的统一上盖

采用[实单位球 (1)–(3)](unit.md)和[局域磁压缩 (1)–(3)](jet.md)所引候选输入。另设一族实际切线满足某个 $0<\delta<1/4$ 及任意 $\epsilon>0$ 下的统一上盖
$$
                  m_X(t)\le C_\epsilon t^{\delta-\epsilon}
                                                   \quad(0<t\le1).
                                                                    \tag{1}
$$
例如 t16x [最小磁权 (1)](../../../20261211-ising-kac-fold/mellin/weight.md)的整个紧不变集即满足，因可先在 $X_{[1/t]}$ 上用该稿下盖。全体切线上也可取 $\delta=\delta_-$。$\mathcal T(w)$ 为[实单位球稿](unit.md)的两重上确界，$L(w)=\|(1+\Lambda)^{-\sigma}w\|$，$0<\sigma<1/2$，$H_s(w)=\|M^s w\|$。置 $T_X=J_X e^{-m^2}$。则对任意 $\eta>0$，存在 $\delta<s<1/2$ 和 $C$，使在该族上对一切单磁波 $w=J_X f$ 有
$$
      \boxed{\qquad
          \mathcal T(w)\le \eta L(w)+C
                       \big(|\langle T_X,w\rangle|+H_s(w)\big).
             \qquad}                                                \tag{2}
$$
$s$ 可在充分靠近 $\delta$ 的右邻域内任取。

## 局域 Taylor 系数的首项

对每一固定阶 $j\ge0$，在[磁压缩稿](jet.md)的 $V_R$ 单位球上，存在与质量无关、范数至多 $C_{R,j}$ 的齐次多项式 $A_j^\circ,B_{j-1}^\circ$，使
$$
  \boxed{\quad
     \int_{m\le t}\big(|A_{m,j}-A_j^\circ|^2+
               |B_{m,j-1}-B_{j-1}^\circ|^2\big)d\rho_X(m)
                       \le C_{R,j}\, t^{2\gamma_j} n_X(t)
                                      \quad(0<t\le1).
     \quad}                                                         \tag{3}
$$
$\gamma_j>0$ 可以依赖阶数。这里不需要 (1)。

确实在该稿的复零锥步骤，对 $j\ge2$ 用 t16y [全角实空间 (1)](../../../20261211-scale-rigidity/mirror/real.md#两种实空间) 的首项和严格余幂。取低能带、压回单磁后，空间 $j$ 次导数的最高频正好是与 $m$ 无关的常数乘 $|\mathbf p|^j$。所以在每个所用 $g$ 下，$P_{m,j}(g^{-1}(0,1,-i))$ 可以先减去与 $m$ 无关的有界系数，再获得平方积分上盖 $C(t^{2\gamma}n_X(t)+t^2)$，末项来自更高阶 Taylor 余项。有限组方向恢复全部系数。若用的方向多于维数，固定线性左逆即可，不必先证明极限值满足像空间关系。

为同时处理零阶和一阶，也可对每个 $j$ 只用 $j+2$ 角。具体地取空间第一轴方向的小平移 $u$，把 $\Psi$ 换成
$$
         (\mathscr U(u)+\mathscr U(-u)-2)\Psi .
$$
这仍是稍大固定菱形内的实向量。磁波乘 $2\cos(\mathbf p\cdot u)-2$，在零点恰从二次开始。$j=0,1$ 时总次数 $j+2$ 的源多项式正是
$-(\mathbf p\cdot u)^2 P_{m,j}$。在复零锥上该额外因子未恒为零，去掉其零集后仍可取有限个推进恢复全部 $j$ 次系数。故 (3) 对首两阶也成立。若在 $j\ge2$ 使用这个替代证明，平移乘子较高次项与较低阶系数的乘积由归纳先扣除。

## 去除 $A(w)$

沿用[实单位球稿末节](unit.md#去掉测试和输入截断)的证明。截去 $m>1$ 花 $H_s(w)$，$T_X$ 配对的改动同样有此上盖。低质量上 $\int f\,d\rho_X$ 与 $\langle T_X,w\rangle$ 的差至多 $C H_s(w)$，用 $|1-e^{-m^2}|\le m^2$。对 (3) 中扣掉主项的每个系数，若 $s<\delta+\gamma_j/2$，则用 (1) 在小质量上给
$$
    \left|\int_{m\le1} f(m)(A_{m,j}-A_j^\circ)d\rho_X(m)\right|
          \le C H_s(w)\sum_{k\ge0}2^{-k(\delta+3\gamma_j/4-s)} .
$$
$B$ 的系数相同。故若 (2) 对固定的 $\eta$ 在任意接近 $\delta$ 的 $s>\delta$ 上都失败，可取 $s_i\downarrow\delta$ 与一列 $w_i$，以 $\mathcal T(w_i)=\eta$ 归一后有 $L(w_i)\le1$，$|\langle T_X,w_i\rangle|+H_{s_i}(w_i)\to0$，$\mathcal T(w_i)$ 有正下界。每个固定阶数最终都适用上式。此时[实单位球稿 (3)](unit.md#一致的空间-fourier-局部化)的共同温和分布上盖在这些 $s_i$ 一致，因 $\sup_i s_i<1/2$，从而仍有局部全纯紧性，得到同一矛盾。证明了 (2)。

## 与最小磁权全一假设的接合

若无穷多个固定整数阶的等虚度磁系数在最小磁权的支撑恒为一，可用 t16x [固定交空间 (1)](../../../20261211-ising-kac-fold/generator/escape.md#固定交空间的估计) 控制 $T_X$ 配对。于是把 (2) 的 $\eta$ 先减半，根据所得常数再给该稿的误差，得
$$
          \mathcal T(w)\le\eta L(w)+C_\eta H_s(w)                   \tag{4}
$$
对充分靠近 $\delta$ 的 $s>\delta$ 成立。两份指数可能不同，先截去 $m>1$ 再统一取较小指数即可。对[远参考列 (2)](../../marginal/far.md#结论)的单磁波 $D^k b_i$，取 $\delta<\sigma<1/2$ 则
$$
      \int \mathcal T(D^k b_{i,X})^2\,d\pi(X)\longrightarrow0 .
$$
这里两个上确界都允许随纤维和序号变化。可测性可按实空间的可数生成表和外矩形上的普通稠密表取上确界。此结论控制未加长度截断的源在固定真实菱形上的配对。t16x [变动切线弱零 (1)–(6)](../../../20261211-ising-kac-fold/generator/vacant.md)另给共同光荷上谱交及加长度截断后的强收敛测试，本页不把这两个测试空间相互替代。
