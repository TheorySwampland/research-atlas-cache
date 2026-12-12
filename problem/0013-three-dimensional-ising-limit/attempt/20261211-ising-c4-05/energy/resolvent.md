# 一个实预解窗的角频率判据

**ising-05 第三批，Lacia，2026-12-12 UTC，条件证明。** 采用[单侧全纯延拓 (1)–(5)](holomorphic.md)、[角频率弱极限 (1)](../boost/spin.md)、[真实梯度换元 (3)](rank.md)、02 的[内部位置换元 (2)](../../20261211-ising-c4-02-entropy/balance/ward.md)、t13t 的[单切线磁质量和长度图 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)、[单线公式 (1)](../../20261211-conformal-locality/light/single.md)及[一阶调和矩的选择 (1)–(4)](../../20261211-conformal-locality/escape/length/average.md)。这些输入仍是候选。记号沿用全纯延拓稿，$\rho_X$ 是原切线的真实磁质量测度。$K_X(1)=1$，不要求纯幂。$Q_R^X$ 中固定任一光滑正半轴紧支非负概率权 $\alpha$。

## 角频率与判据

置 $f_q(m)=1/(m^2+q)$，$q>0$，$f=f_1$。则
$$
 \boxed{\quad
  \lim_{R\to\infty}Q_R^X(f_q,f_q)
   =\lim_{R\to\infty}\int\alpha(s)\sum_{j\in\mathbb Z}
                 \frac{j^2}{R^2s^2}\|\Pi_j W^X_{Rs} f_q\|^2 ds
     =\|\Lambda_X J_X f_q\|^2 .
 \quad}                                                             \tag{1}
$$
$J_X$ 是单磁质量嵌入，$\Lambda_X^2$ 是内部横向概率的二阶矩。预解窗没有质量上截断，也无需角频率截断。以下**一枚固定质量窗的下界**若对每条实际切线成立，则给完整 Comparator C，
$$
 \boxed{\qquad
      \lim_{R\to\infty} Q_R^X(f,f)
                  \ \ge\ \int_0^\infty\frac{4m^2}{(1+m^2)^4}\,d\rho_X(m) .
 \qquad}                                                           \tag{2}
$$
此页未得 (2) 的符号。

## 换元与高质量尾

用 $\lambda>0$ 作长度单位，$X'=X_{[\lambda]}$，$g_X(\lambda)=\sqrt{K_X(\lambda)}$。磁二点的 Laplace 分解给
$$
         d\rho_{X'}=(\lambda g_X(\lambda)^2)^{-1}
                                  (m\mapsto\lambda m)_*d\rho_X .
$$
真面单点能量空间的换元由[真实梯度 (3)](rank.md)给出，且与绕标记点的平面旋转交织。特别地存在等距识别 $U_\lambda$ 使
$$
        W_r^X[F(\lambda\,\cdot)]
           =\sqrt\lambda\,g_X(\lambda)\,U_\lambda W_{\lambda r}^{X'}F
              \quad\text{对几乎处处 }r>0 .
$$
确实在 $F(m)=e^{-t\sqrt{\lambda^2r^2+m^2}}$ 上用[单磁角分解 (4)](../boost/spin.md)。原坐标的磁点向量按单点能量密度付 $\lambda^{-3/2}g_X(\lambda)$，再乘 Fourier 积分的面积 $\lambda^2$。先用可数正 $t$ 再按 Laplace 唯一性及两侧等距延拓。因而
$$
 \begin{aligned}
   Q_R^X(F(\lambda\,\cdot),F(\lambda\,\cdot))
      &=\lambda^3g_X(\lambda)^2\,Q_{\lambda R}^{X'}(F,F),\\
   \|\Lambda_X J_X[F(\lambda\,\cdot)]\|^2
      &=\lambda^3g_X(\lambda)^2\,\|\Lambda_{X'} J_{X'}F\|^2 .
 \end{aligned}                                                      \tag{3}
$$
第二式亦由[内部位置换元](../../20261211-ising-c4-02-entropy/balance/ward.md)及磁点的显式质量波得到。确实物理长度在新单位下除以 $\lambda$，磁质量换元酉从新到旧送 $F$ 至 $F(\lambda\,\cdot)/(\sqrt\lambda\,g_X(\lambda))$。

选[全纯延拓稿](holomorphic.md)首节例子的实函数 $\chi$，归一使 $\chi(0)=1$。令
$$
             \eta(z)=\frac{\chi(z/4)-\chi(z)}{z},
$$
在零点连续延拓。$\eta$ 仍属该类。用二幂 $L=1,2,4,\ldots$ 得
$$
       f_q(m)=\frac{\chi(m^2+q)}{m^2+q}
                   +\sum_L L^{-2}\eta((m^2+q)/L^2).               \tag{4}
$$
这是逐点望远镜。第一项用全纯延拓稿 (2)，固定正实 $q$ 在分子中作平移，只有分母的参数需作全纯延拓。余项在新单位 $\lambda=1/L$ 下的窗为 $F_L(m')=\eta(m'^2+q/L^2)$。它们有该稿要求的一致半范数，故由 (3) 和该稿 (1)、(5)，每个余项的 $Q_R^X$ 半范数至多为
$$
           C_q L^{-7/2}g_X(1/L)\max(1,L/R),\qquad R\ge1 .
$$
常数在 $q$ 的正紧段有共同上盖。特别地，式中 $R/L<1$ 的小端使用的是该稿 (5)。同一窗的 $\Lambda_X J_X$ 半范数有不含最大值的上盖，由长度图连续性或逐项取极限。由于 $g_X(1/L)\lesssim L^\beta$，$\beta<3/4$，各档上盖一致可和。质量二次空间的上盖也可和，使用 $C_q L^{-5/2}g_X(1/L)$。

对 (4) 的每一有限前段，分子合为 $\chi((m^2+q)/(4L^2))$，故可直接用全纯延拓稿 (2)。$Q_R^X$ 的角导数是闭算子与有界映射的复合，具体用 $f\mapsto W_{Rs}f$ 在 $\alpha(s)\,ds$ 下的等距，随后乘以 $j/(Rs)$ 的直和闭算子。$\Lambda_X$ 也闭。故前述可和上盖确认两边闭型读到的正是 $f_q$，并容许先取角频率极限，再送有限前段至全体，证 (1)。同[原角频率稿末段](angle.md)的截断相减可得 $j^2/(Rs)^2$ 一致可积。

## 从预解窗到一阶调和矩

写
$$
          D_X(q)=\int |f'_q|^2\,d\rho_X-\|\Lambda_X J_X f_q\|^2 .
$$
此处 $D_X$ 只指这个预解差。由 (3) 和 $f_{\lambda^2 q}(\lambda m)=\lambda^{-2}f_q(m)$，
$$
             D_{X_{[\lambda]}}(\lambda^2 q)
                        =\lambda^{-7}g_X(\lambda)^{-2}D_X(q).       \tag{5}
$$
若 (2) 对全部实际切线成立，用 $\lambda=q^{-1/2}$，得各条实际切线上的全部 $D_X(q)\le0$。

设 $\tilde L_X$ 为[一阶调和矩稿](../../20261211-conformal-locality/escape/length/average.md)的高斯平滑。直接有
$$
     \boxed{\quad
          \tilde L_X(r)=\frac{\sqrt\pi}{4}\int_0^\infty
                    q^{5/2} e^{-qr^2/4}D_X(q)\,dq .
     \quad}                                                        \tag{6}
$$
确实按该稿 (4) 之前的 $\widetilde{\mathcal T}_r$，对两项分别取向量
$$
       A_t=\partial_m e^{-tm^2},\qquad B_t=\Lambda_X J_X[e^{-tm^2}] .
$$
平滑后作用于各自 Gram 核的权为
$\sqrt\pi\,\Gamma(7/2)/(4(s+t+r^2/4)^{7/2})$，以 $q$ 作 Laplace 积分则为 (6) 的权另乘 $e^{-q(s+t)}$。$A_t,B_t$ 范数按[单切线质量上盖 (3)](../../20261211-conformal-locality/light/scalar.md)至多为
$$
             C\big(t^{(1-\delta_-)/2}+t^{(1-\delta_+)/2}\big),
     \qquad 0<\delta_-\le\delta_+<1/4 .
$$
故加绝对值后，内层两范数各自的 Laplace 积分平方至多为 $C(q^{-3+\delta_-}+q^{-3+\delta_+})$，乘 $q^{5/2}$ 后在零端可积，远端由 $e^{-qr^2/4}$ 处理。$A_t$ 的 Laplace 积分是 $f'_q$，$B_t$ 的积分由闭图正是 $\Lambda_X J_X f_q$。后者在质量二次空间还用 $\|e^{-tm^2}\|\le C(t^{-\delta_-/2}+t^{-\delta_+/2})$。这证明 (6) 的常数和取限次序。由 (5) 得 $\tilde L_X(1)\le0$，应用所引一阶调和矩判据即得目标，条件仍是 (2)。

## 一份只含同一角标架的比较

令 $\mathcal J=\sum_j j\Pi_j$，$P_\ell(m)=\ell/(\ell^2+m^2)$。将 (2) 改写成
$$
 \begin{split}
 \lim_{R\to\infty}\int\alpha(s)
    \left[\left\|\frac{\mathcal J}{Rs} W_{Rs} P_1\right\|^2
           +\left\|\partial_\ell W_{Rs}P_\ell|_{\ell=1}\right\|^2\right]ds
                    \ \ge\ \int\alpha(s)\|W_{Rs}P_1\|^2 ds .
 \end{split}                                                       \tag{7}
$$
右侧对 $R$ 无关。确实逐质量有
$$
              |\partial_m P_\ell|^2+|\partial_\ell P_\ell|^2
                                  =|P_\ell|^2/\ell^2 .
$$
而 $W_{Rs}$ 对质量变量等距，$\ell$ 导数在质量二次空间连续。式中两种导数一为角标架内的旋转，一为同一预解参数的普通导数。尚未取得这两个方向的联合下界。
