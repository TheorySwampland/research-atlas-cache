# 一次薄层改动与固定非线性空间平均

本页采用[两团检验 (1)–(6)](calibration.md)、[单门振幅放大 (1)–(4)](amplifier.md)、t13s [全尺度幂](../../20261211-tangent-uniqueness/rigidity/upper.md)、[局部读数平滑](../../20261211-tangent-uniqueness/transport/tree.md)和[平面迹](../../20261211-tangent-uniqueness/fk/trace.md)的候选输入。目标是先在每条实际切线上得到尺度律。**仍缺下述等度连续性。**

## 实验

固定垂直于第一坐标的空间面 $P$，和垂直于第三坐标的面 $\Pi$。令 $\sigma,\tau$ 为同一三维临界原格的独立副本。$c_R$ 是真实体窗标准差，沿用[两团稿](calibration.md)的 $A_{R,z}$。当需要区分平面时写上标 $P$ 或 $\Pi$。

全部递推使用[放大稿](amplifier.md)选定的一枚非负光滑径向空间概率窗 $f$ 与同一枚函数 $\psi(u)=(1+t^2)\tanh(tu)/t$。先固定 $t>0$ 充分小，各层均不变。另取 $s>0$，$e^{2s}$ 只取二或三，以及[两团稿](calibration.md)的任意 $g,\theta,L$。第一步采用面 $\Pi$。在该面取一枚光滑紧支概率窗 $f_0$，严格正于 $g,g_{[L]}$ 分别按 $e^{\pm s}$ 缩放后的支撑。令 $W_h$ 为两团稿 (6) 的配平正弦组合。对 $\epsilon>0$、整数 $h$ 和各个 $z\in P\cap\mathbb Z^3$ 定义
$$
 \begin{split}
 D_{h,z}^\Pi&=A^\Pi_{h,z}(\sigma;\cdot)-A^\Pi_{h,z}(\tau;\cdot),\\
 B_{h,z}&=A^\Pi_{h e^s,z}(\sigma;\cdot)
                        - A^\Pi_{h e^{-s},z}(\tau;\cdot),\\
 H_0^\epsilon(z)&=c_h\left[D_{h,z}^\Pi(f_0)
                                     +\epsilon W_h(B_{h,z})\right].
 \end{split}                                                       \tag{1}
$$
$H_0^0$ 表取 $\epsilon=0$。于是逐站表上
$$
                     |H_0^\epsilon(z)-H_0^0(z)|\le\epsilon c_h .
$$
$g,\theta,L,s$ 固定以后，对所有充分小的 $\epsilon$ 和充分大的 $h$，首层在 $\sigma$ 上递增，在 $\tau$ 上递减。确实 $W_h$ 的两个标量系数之绝对值和至多一，余弦导数至多 $\theta$，两套 $c_{h e^{\pm s}}/c_h$ 一致离零，各格权被 $f_0$ 的固定倍上盖。此结论对实值输入也成立。

选递增的整数半径 $h<R_1<\cdots<R_n$，只在**同一张空间面**内递推
$$
  H_j^\epsilon(z)=c_{R_j}\psi\left(
      \frac1{R_j^2 c_{R_j}}\sum_{x\in P\cap\mathbb Z^3}
                         f(x/R_j)H_{j-1}^\epsilon(z+x)\right),
                         \qquad 1\le j\le n.                       \tag{2}
$$
除 (1) 外没有一层改变格站的时间坐标。无论递推多深，最终只读 $|x_1|\le C_{g,\theta,L,s,f_0}h$ 的薄层。相对最外尺度，层厚趋零。输出 $Z^\epsilon=H_n^\epsilon(0)/c_{R_n}$ 保持两侧单调，绝对值至多 $(1+t^2)/t$。以
$$
          S_R=A^P_{R,0}(\sigma;f)+A^P_{R,0}(\tau;f)
$$
作最后一次空间读数。所测只是一项普通期望
$$
 \mathcal E_n(\epsilon)=
   \limsup_{h\to\infty}\limsup_{R_1\to\infty}\cdots
             \limsup_{R_n\to\infty}
     \left|E\big[S_{R_n}( Z^\epsilon-Z^0 )\big]\right| .           \tag{3}
$$
半径极限由右向左逐层取，每次固定其余内半径。$E S_{R_n} Z^0=0$ 由交换两层精确成立。没有通过增加切口数或挑选稀有标签事件放大读数。

## 结论及量词

存在仅依赖归一化及放大稿的 $f,t$ 的 $D,c_*>0$。置 $n_\epsilon=\lceil D\log(1/\epsilon)\rceil$，取充分小的正 $\epsilon$。有以下二分。

* 若所有实际切线各自有尺度律，则对每个 $s,g,\theta,L,f_0$，每个固定 $n\ge1$，在所有充分小的 $\epsilon$ 上 $\mathcal E_n(\epsilon)=0$。这里小量门槛可与 $n$ 无关。
* 若有任意一条实际切线没有尺度律，则存在一组固定 $s,g,\theta,L,f_0$ 使
  $$
                   \liminf_{\epsilon\downarrow0}
                              \mathcal E_{n_\epsilon}(\epsilon)\ge c_* .
                                                                    \tag{4}
  $$

因此要得到全部尺度律，只须对上述两倍率、每组固定的窗和正弦参数，证明
$$
                   \liminf_{\epsilon\downarrow0}
                               \mathcal E_{n_\epsilon}(\epsilon)=0. \tag{5}
$$
再依赖 07 端[排除慢漂移的候选链](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)，(5) 即与 Comparator C 等价。不使用该链时，(5) 只与所有实际切线各自有尺度律等价。在必要性方向，从 C 直接得到每条切线的尺度律，见主端[单边比值稿](../plane/ratio.md)。

## 任一固定层的极限

对固定的原格局部奇函数 $H$，记两份磁荷
$$
               a=\ell_\sigma E_\tau H,\qquad b'=-\ell_\tau E_\sigma H .
$$
沿得到任意实际归一切线 $X$ 的整数 $R\to\infty$，将 $H$ 在 $P$ 上平移，令
$$
           U_R=\frac1{R^2 c_R}\sum_{x\in P\cap\mathbb Z^3}
                                          f(x/R)\tau_x H .
$$
则
$$
      U_R-a A^P_{R,0}(\sigma;f)+b'A^P_{R,0}(\tau;f)
                                                  \ \to0\quad(L^2). \tag{6}
$$
$H$ 可在固定的三维盒中，未要求原始输入只读 $P$。证明按[原格局部投影](lattice.md#原格的投影与逐圈估计)，将两磁荷皆零的残差置于两个相距 $r$ 的位置，各投到半径 $c r$ 的体壳，协方差绝对值至多 $C_H g_r^2 r^{-2\eta}$。有限个近距直接用局部有界性。格面求和、支付 $c_R^{-2}$ 后由 $2\beta<2$ 得 (6)。此步不需要微观 $H$ 在任一层单独翻号时为奇。

由 $\psi$ 的有界导数、$c_R\ell_\sigma,c_R\ell_\tau$ 在固定倍 $R$ 支撑上的一致一次范数上盖及面迹收敛，$c_R\psi(U_R)$ 的两份磁荷趋于
$$
             \big(P_X(a,b'),P_X(b',a)\big).
$$
同样，若本层就是最后一层，则终端实数趋于
$$
          \Theta_X(a,b')=E[(U+V)\psi(aU-b'V)] ,
                      \quad U=X(f),\quad V=Y(f).                   \tag{7}
$$
这些右端对固定紧范围内的振幅和切线连续。由 Wick 和 $\psi$ 的有界导数，交换给 $\Theta_X(a,a)=0$，且在[放大稿](amplifier.md)的振幅方框内
$$
           \Theta_X(a,b')=(a-b')\big(v+O_R(t^2)\big),
                           \qquad v=E U^2\ge c>0 .
$$
此式中的 $R$ 是振幅方框上端。证明可对 $a$ 求导，使用 $|\psi'(u)-1|\le C t^2(1+u^2)$，再积分。故可在最初取 $t$ 时保证 $|\Theta_X(a,b')|\ge c'|a-b'|$ 一致成立。

## 初始信号及其迭代

沿得到任意实际切线 $X$ 的微观半径列 $h\to\infty$，(1) 的两磁荷趋于
$$
       a_0=1+\epsilon c\,\mathcal L_A E_B W(A-B),\qquad
       b_0=1+\epsilon d\,\mathcal L_B E_A W(B-A) ,                 \tag{8}
$$
$A,B,c,d,W$ 取[两团稿 (1)–(2)](calibration.md)的含义。格概率窗 $f_0$ 的质量趋于一。其余项正是该稿 (6) 后的单位换算。因 $W$ 有界、支撑固定、$s$ 固定，(8) 对所有 $X$ 在充分小 $\epsilon$ 下落在 $[1/2,2]^2$，且
$$
                          a_0-b_0=\epsilon Q_s(W).
$$

固定 $n$，(6) 对每次固定内半径都成立。故 (3) 可等价为对初始 $X$ 和每层的实际切线 $X_1,\ldots,X_n$ 分别取上确界。具体地，由 (8) 起步，前 $n-1$ 步按相应 $P_{X_j}$ 更新，末步取 $|\Theta_{X_n}|$。证明由外向内归纳。固定剩余步数时，由最后一步往前，上确界是输入两振幅的连续函数，因为取上确界的切线集紧、被取函数联合连续。前一层沿任一半径列抽到切线后，(6) 或 (8) 给对应振幅，其余层已由该连续函数计算。反向沿给定切线列取半径即可。因此无需一次同时交换 $n$ 个非一致极限。

所有切线有尺度律时，(8) 两项都是一，因为 $P(W)=0$。任何后续选择保持两侧相等，故 (7) 恒零。反之由[两团检验 (3)](calibration.md)及二、三倍的不可公度性，存在一枚 $X$ 和一组给定参数使 $|Q_s(W)|>0$。取它作为初始切线即可。从初值差 $\epsilon|Q_s(W)|$ 出发，根据[放大稿 (4)](amplifier.md)，在至多 $C t^{-2}(\log(1/\epsilon)+C_{Q_s(W)})$ 步后，较小对较大的比值不超过 $1/2$。其后不会恢复，而较大振幅有统一正下界。取固定足够大的 $D$，在全部充分小 $\epsilon$ 下用 $n_\epsilon-1$ 步就够。最后一层 (7) 给统一正下界，得 (4)。

判据的困难在于 (2) 虽是有界单调更新，逐步的普通 Lipschitz 上盖为 $1+t^2>1$，且每层还要换成该层的磁单位。不能从 (1) 的逐表小量或对任一固定深度的连续性直接推出 (5)。
