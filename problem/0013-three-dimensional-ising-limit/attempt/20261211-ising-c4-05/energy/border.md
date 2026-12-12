# 实时间磁波的真面远端型

**ising-05 第四批，Lacia，2026-12-12 UTC，条件证明。** 采用[复高度 (1)–(7)](tube.md)、[原点测量 (1)](origin.md)、[实预解换元 (3)](resolvent.md)、03 [远能量 (1)、(4)–(5)](../../20261211-ising-c4-03-even-channel/plane/energy.md)及其候选前件。固定实际切线 $X$。真面梯度经平移送回单点空间记为 $H_\zeta(y)=(\nabla\zeta)(y)$。用 $A_R=\{R<|y|<2R\}$，$j^\circ=j_X^\circ\asymp |y|^{-6}$。

## 结论

存在非负 Hermite 型 $B_\infty$，使下列波的任意两槽满足
$$
 \boxed{\quad
      \lim_{R\to\infty} R^4\int_{A_R}
          \left| \langle H_\zeta(y),H_\psi(y)\rangle
                        -j^\circ(|y|)B_\infty(\zeta,\psi)\right|d^2y=0 .
 \quad}                                                             \tag{1}
$$
允许的波包括下列各类。

* 实时间 Schwartz 磁波 $\zeta_\varphi=\phi(\varphi)\Omega$，按测试的 Schwartz 拓扑连续。
* 正实高度的局部有界读数的预测及其复高度版本 $P_z F\Omega$，$\Re z>0$。两槽都是正实高度的局部面读数时，$B_\infty$ 恰是 03 的 $B_X^\circ$，以实槽极化至复槽。
* 在单磁谱上取紧支光滑面动量包络 $\eta(p)$ 乘质量窗 $uG(u)$，其中 $u=(1+m^2)^{-1}$，$G\in C^\infty[0,1]$。特别允许任意固定 $q>0$ 的实预解 $f_q=(m^2+q)^{-1}$、其各次幂和相位窗 $e^{-(a+it)m^2}$，$a>0$。

型只依赖波本身，且同时平移两槽或旋转两槽不变。证明中还得到以下一致上盖，$p(\zeta)$ 在各类中分别取测试半范数，复高度另付[复高度 (1)](tube.md)的 $T(z)$ 固定幂，
$$
         \|H_\zeta\|_2+\sup_{R\ge1} R^2\|1_{A_R}H_\zeta\|_2
                                \le p(\zeta).                      \tag{2}
$$
末类中固定包络及其动量紧支集，只需 $G$ 的有限阶导数。

## 复高度与实时间边界

先考虑两槽 $\zeta=P_{\bar z}F\Omega,\ \psi=P_w G\Omega$，其中 $F,G$ 为局部有界面乘法。两槽也可各自改用光滑紧支面磁窗的乘法。对后者使用[复高度 (7)](tube.md)，前者用 (1) 和固定支撑换元。两者都给 (2)。在正实高度，(1) 的结论由 03 的远能量及正高度磁窗清洁壳立即成立。

令 $J_R=\int_{A_R}j^\circ(|y|)d^2y\asymp R^{-4}$。取
$$
       B_R(z,w)=J_R^{-1}\int_{A_R}
                        \langle H_\zeta,H_\psi\rangle d^2y .
$$
由 (2)，这是两变量右半平面上的局部有界全纯族，故 $R\to\infty$ 的局部一致极限由正实段上的值唯一确定。记为 $B_\infty$。再对任意依赖 $R$ 的可测 $|l_R|\le1$，取
$$
     R^4\int_{A_R} l_R(y)
                \big[\langle H_\zeta,H_\psi\rangle
                               -j^\circ(|y|)B_\infty(\zeta,\psi)\big]d^2y .
$$
同理局部一致趋零。对给定 $(z,w)$ 及任意半径列取消去相位的 $l_R$，这给出 (1) 中的绝对值。对正实或复高度的 Schwartz 面磁窗用小片分割后截断。[复高度稿 (7)](tube.md)的证明给 (2) 对尾的统一小量。

说明取闭包的合法性。将 (2) 左侧记为 $\|\zeta\|_{\rm far}$。对一般两槽，带任意上述 $l_R$ 的第一项按 Cauchy 至多 $\|\zeta\|_{\rm far}\|\psi\|_{\rm far}$，无权的 $B_R$ 因 $J_R\gtrsim R^{-4}$ 也有同一上盖的固定倍。故 (1) 传至该半范数下的闭包。实时间 Schwartz 磁波就在这个闭包中。确实，固定 $\epsilon>0$，
$$
        P_\epsilon\zeta_\varphi=
              \int P_{\epsilon-it}\xi(\varphi(t,\cdot))\,dt
$$
可用有限和逼近，尾由复高度的多项式上盖，紧段由同一上盖及 Cauchy 导数估计。送 $\epsilon\downarrow0$ 时，除能量范数的强收敛外，还需 (2) 中环带的一致性。对 $A\zeta_\varphi$ 用复高度稿 (2) 末段同一个 Taylor 估计即可。具体地，$A\zeta_\varphi$ 是时间导数测试的波乘固定相位，故 $\|P_u A\zeta_\varphi\|_{\rm far}$ 在 $0<u\le1$ 一致有界。对 $u$ 积分后取下端极限给
$$
           \|(1-P_\epsilon)\zeta_\varphi\|_{\rm far}
                                             \le C_\varphi\epsilon .
$$
此处 $C_\varphi$ 只需固定阶半范数。

$B_R$ 是非负型，故极限亦然。对于固定平移，环带的对称差是两条固定宽度的边带，落在有限个可比环带内。由 (1) 和 $j^\circ(r)\lesssim r^{-6}$，这些边带乘 $R^4$ 后的配对为 $o(1)$。因此同时平移不改变 $B_\infty$，旋转不变性直接由积分区域和能量协变性得到。

## 质量窗的延拓

对单磁波 $\psi(p,m)=\eta(p)f(m)$，有
$$
              \widehat H_\psi(p)=\eta(p)W(p)f .
$$
对 $\eta$ 支在固定紧集、$f$ 为偶光滑紧支，先将 $f(m)$ 写成 $m^2$ 的函数，向负半轴平滑延拓且截断。用 $E^2-|p|^2$ 代自变量，并乘 $\eta(p)$。这在实时间动量 $(E,p)$ 上为光滑紧支，壳上取值给所需波。取有限个半范数只需 $f$ 的有限个半范数，由偶 Taylor 公式和半轴延拓。故 (2) 对这类波成立。

取固定的低质量段和 $L=1,2,4,\dots$ 的光滑质量分割，$L$ 档支在 $L/2\le m\le2L$，形如
$$
                L^{-2} F_L(m/L),\qquad
      F_L(t)=\frac{L^2}{1+L^2 t^2}
              G\!\left(\frac1{1+L^2t^2}\right)\chi(t) .
$$
这里 $\chi$ 是分割使用的同一偶光滑函数。$F_L$ 有共同紧支和各阶半范数上盖。令 $\eta_0$ 为一枚紧支光滑包络，使 $\eta_0(p/L)$ 在 $\eta$ 支撑上为一。先以 $\eta_0(p/L)$ 代 $\eta(p)$，记所得梯度为 $H_L$。在新切线 $X_{[1/L]}$ 上用上段紧支测试和[标架换元](resolvent.md#换元与高质量尾)，得到
$$
   \begin{aligned}
       \|H_L\|_2&\le C L^{-3/2}g_X(1/L),\\
       \|1_{|y|>R}H_L\|_2&\le C L^{-7/2}g_X(1/L)R^{-2},
                                               \qquad R\ge1 .
   \end{aligned}                                                     \tag{3}
$$
第一式的幂为质量窗的 $L^{-2}$、标架的 $L^{-1/2}$ 和面动量二次换元的 $L$ 之积。第二式另用新坐标中的半径 $LR$。$\eta_0(p/L)$ 改回 $\eta(p)$，等于把 $H_L$ 与固定 Schwartz 核卷积。平移 $|x|\le R/2$ 时用第二式，剩余平移用第一式乘 $C_n R^{-n}$，$n$ 任意。两份系数因 $g_X(1/L)\lesssim L^\beta$、$\beta<3/4$ 可和。故 (2) 在固定 $G$ 半范数下成立，各档有限和也在该半范数左侧收敛到目标。这给 (1) 的第三类。

也可以取 $\psi(p,m)=uG(u,p)$，$G$ 在 $[0,1]\times\mathbb R^2$ 光滑且在固定的 $p$ 紧集外为零。为明确半范数，取包住紧集的稍大方框，在框内作关于 $p$ 的光滑周期 Fourier 展开，再乘一枚在原支撑为一的光滑紧支截断。上段对每枚包络的费用至多是其固定个半范数之和，故对平面 Fourier 指标仅有固定多项式代价。各系数的 $u$ 导数由在 $p$ 上分部获得的任意逆幂控制。这证明同一结论。
