# 用真实转角比较一条迹波的角谱和位置尾

本页在伸缩不变概率上。采用[同向无减项式](parallel.md)、[混合迹 (1)](../global/mixed.md)、[零轴式](trace.md)、[整面探测器 (1)–(3)](detector.md)、[去磨光](../chart/hard.md)及其候选上游。$S$ 是静止自旋乘子，$M$ 是输出质量，$m$ 是输入质量。记
$$
  L_r=J_\ell\!\left[\frac{m^2}{m^2+r^2}\right],\quad
  W_q(r)=\frac{\nu(q)}{q^2}L_r,\quad W_0(r)=\frac{\kappa}2 L_r .
$$
$L_r$ 在 $\Lambda=\sqrt\kappa>0$ 的意义同混合迹稿。本页仅取 $1\le r\le2$ 及其稍大正紧段。所有角上盖都包括对应自旋的全部重数。

## 结论

存在 $\gamma>0$ 使
$$
 \boxed{\begin{aligned}
   \big\|\mathbf1_{\{|S|M/(1+M^2)>R\}}\,\kappa L_1\big\|^2
                                  &\le C R^{-\gamma} \qquad(R\ge1),\\
  \int_{\mathbb R}|x|^{2+\gamma}
                   \langle L_1,\mu(dx)L_1\rangle&<\infty .
 \end{aligned}}                                                     \tag{1}
$$
两处指数可以共同降低。这一角谱上盖的用途是截掉与质量比相比过高的自旋，不能直接在第一行改用 $M\kappa L_1$。

先记一个全质量估计，
$$
           \|W_q(r)\|+\|M W_q(r)\|\le C\qquad (|q|\le1).            \tag{2}
$$
普通部分用 $|\nu(q)|\le q^2\kappa/2$ 与三半阶长度上盖。能量部分按 [02 调和式 (1)–(4)](../../20261211-ising-c4-02-entropy/harmonic.md)的证明换成 $L_r$。具体取 $L_{r,\epsilon}=J_\ell[m^2 H_0(\epsilon m)/(m^2+r^2)]$，则 $(M^2+r^2)L_{r,\epsilon}$ 是 $J_\ell[m^2 H_0(\epsilon m)]$，由三半阶支撑只在 $\Lambda\le C\epsilon$。$\|L_{r,\epsilon}\|\le C\epsilon^{-1/2}$，后者范数至多 $C\epsilon^{-5/2}$。对 $1-\cos(qx)$、$\sin(qx)$ 分别除以 $q^2$，可在导数方差中扣去原点导数，所得上盖为 $\kappa$。乘子本身利用质心条件至多为 $C\kappa$。于同一近似尺度用能量等式，源项上盖 $C\epsilon$，另项至多 $C\|\Lambda L_{r,\epsilon}\|^2$。它一致有界，可由 [08 长度比较 (7)](../../20261211-ising-c4-08-even-spectrum/parabola.md#投影比较)和参考质量一阶型
$\int(|h'|^2+2|h|^2/m^2)dm$ 直接验证。近似在任意正长度下限以外趋于 $L_r$，故由闭型下半连续性得 (2)。$q=0$ 先取 $q\to0$。三半阶长度公式还给 $r\mapsto W_0(r)$ 在这些段的普通范数下光滑，各固定阶导数有界。

## 固定空间动量

采用[零轴稿](trace.md)的实验室方向
$n_\theta=(1,\cos\theta,\sin\theta)/\sqrt2$，
$e_\theta=(0,-\sin\theta,\cos\theta)$。以 $(\mathbf k,p)$ 为共同坐标，定义
$$
 \begin{gathered}
 k=(\sqrt{|\mathbf k|^2-q^2},\mathbf k)
       =\lambda_q n_q+q e_q,\qquad
        \lambda_q=\sqrt{2(|\mathbf k|^2-q^2)},\\
 b_q=p\cdot n_q,\quad v_q=-p\cdot e_q,\qquad
    r_q^2=2b_q\lambda_q-M^2-2 v_q q+q^2 .
 \end{gathered}                                                       \tag{3}
$$
这里 $n_q,e_q$ 分别是满足等式的 $n_\theta,e_\theta$，$\lambda_q>0$。只考虑 $b_q,r_q$ 在正紧带及 $v_q$ 在固定有界段。于是 $\lambda_q\asymp 1+M^2$，$p^0\le C(1+M^2)$。特别 $l=p-k$ 在一个与 $M$ 无关的**类空紧集**，因在该标架中其分量为 $b_q,v_q-q$ 及
$((v_q-q)^2-r_q^2)/(2b_q)$。在 $q$ 足够小时改用 $b_0,v_0,r_0$ 只须稍微扩大片。确实实验室转角为 $\arcsin(q/|\mathbf k|)$，三者及 $\lambda_q/(1+M^2)$ 的变化均为 $O(|q|)$，其中 $r_q^2$ 也可直接由 $-(p-k)^2$ 计算。

用 $\mathfrak i_q$ 表示将相应内部方向从 $n_q$ 适配标架置入共同的物理输出表示。只取 $M>0$，每次 $\mathfrak i_q$ 都是逐纤维酉。实际混合振幅给
$$
    \mathcal U_{e_q e_q,\Theta}
             = \frac{\lambda_q^2 b_q^2}2\,
                       \mathfrak i_q W_q(r_q)+D_q^{\rm phys}.       \tag{4}
$$
这里 $D_q^{\rm phys}$ 只用单应力输出。具体置 $s=n_q/\lambda_q-qe_q/\lambda_q^2$，
$$
 D_q^{\rm phys}
    =\frac{\lambda_q^2}{q^2}
       \left[
        \frac{b_q^2}{2}\left(c-\frac{M^2\ell}{M^2+r_q^2}\right)
          -\tfrac14((s\cdot l)\Theta(p)+2 T_{k\odot s})
       \right] ,
$$
其中 $c=t+\ell/2$ 的标架为 $n_q$，$b_q^2c=T_{n_q n_q}$。$q^2$ 可约去，因将 $r_q^2$ 代入后改算固定 $\lambda,b,v$ 的前两项恰好相消，见[端点的二次项](trace.md#计算二次项)。故在 $M\le N,\ N\ge2$，$D_q^{\rm phys}$ 和一次 $q$ 导数均有固定多项式于 $N$ 的局部二次上盖。此处没有对任意输出的标架旋转求导，真实应力分量在固定实验室坐标用物理 $T(X,Y)$ 读取，时间、空间系数至多为 $O((1+p^0)^2)$，标量标签与角无关。

在所用大片内有某个固定 $K$，使
$$
    \int_{M\le N}
      \|\mathfrak i_q W_q(r_q)-\mathfrak i_0 W_0(r_0)\|^2
                d^2\mathbf k\,d\nu(p)\le C N^K |q| .              \tag{5}
$$
式中 $d\nu(p)=db\,dv\,dM/b$，仅在上述紧片上积分。可先对任意内含的光滑窗，亦可用稍大窗支配锐截断。须点明与[零轴稿](trace.md)中的弱测试估计的区别，以下先证整个 $L^2(d^2\mathbf k;\mathcal H)$ 上盖。

## 因果核中的两个部分

取与[任意软行](soft.md)同样的光滑时间阶跃 $\rho_-$，在 $t<-1$ 等于一，在 $t>1$ 等于零。物理过去分裂减去 $\rho_- D$，其中 $D$ 是两应力真空交换子，差为紧支分布，因有过去锥和未来锥的支撑。投到有界总能带后其 Fourier 变换光滑。阶跃在时间频率的 Cauchy 奇性取在 $\omega-k^0=0$。以一枚固定频差窗分开，窗在零附近恒一，支撑取足够小，使上述类空紧片上的 $p-(\omega,\mathbf k)$ 仍统一类空。

**光滑部分。** 在频差窗之外保留整个交换子，阶跃 Fourier 核是迅降光滑函数。其逆时间变换为 Schwartz 核乘 $e^{-ik^0 t}$。用交换子的锥支撑，可在空间上乘上 $|\mathbf x|\lesssim1+|t|$ 的光滑截断而不改读数。因此该项关于全体 $k$ 光滑，任一固定阶导数有固定多项式上盖。窗内的光滑余量同理。以上各步所需的分布半范数和阶数均可取对 $N$ 只付固定幂。交换子直接用[实时间能量界](../../20261211-ising-c4-08-even-spectrum/operator.md)，物理分裂可将总能量 $C(1+N^2)$ 的带通过共同伸缩搬到单位带，再用[物理校准](output.md)的伸缩协变，固定次 Schwartz 半范数换元至多多付固定幂。故这些项的 $q$ 变化在上述二次范数下至多 $C N^K|q|$，允许增大 $K$。这里特别没有对两份一般的 Wightman 分布分别在空间动量上强行取值。

**近极点。** 只有反序 $T_2(0)T_1(x)\Omega$。中间动量为 $K_m=(E_m,\mathbf k)$，$E_m-k^0=(m^2+q^2)/(E_m+k^0)$。转移 $p-K_m$ 始终在固定类空紧集。以有限枚固定 Schwartz 转移窗分割该集，用[整面分解 (3)](detector.md#固定空间动量的含义)读取左侧 $T_2$。每份 $B(\mathbf k)$ 的范数至多 $C N^K$，因为下降能量轴及步幅均可固定，归纳常数仅逐次相加，见[窄窗稿 (5)](narrow.md#作用在有界能量的向量上)。右端真空 $T_1=T_{e_qe_q}$ 的波取沿 $\mathbf k$ 的推进标架。其除以 Cauchy 分母后的系数较 $q=0$ 改变至多
$$
              C N^K\min(1,|q|/m).
$$
直接用[零轴稿的两侧极限](trace.md#物理边值)同一计算，$|\mathbf k|$ 有固定正下界，$m$ 至多为 $CN^2$，频差窗也用同一光滑截断。此处 $e_q$ 只依赖 $\mathbf k$，不依赖输出，所以可直接在 $dm/(2E_m)$ 上取二次范数，不需任何随输出改变的输入标架。得到 $C N^K\sqrt{|q|}$，再用 $B(\mathbf k)$ 及有界区间的空间积分。上述窗外部的输出截断可在 $B(\mathbf k)$ 后实施。固定非零 $q$ 时实际核在这些片上光滑，故这一分解与按测试的边值一致；$q=0$ 时用已得的二次极限定义并由零轴稿的弱极限相认。代入 (4)，除去光滑系数和已算的真实应力项即得 (5)。

## 比较范数

取 $\chi(b,v,r)\ge0$ 光滑紧支，在 $1\le b,r\le2,\ |v|\le1$ 为一。由 (3)，
$$
     d^2\mathbf k\,d\nu(p)=
        \frac{\lambda_q r_q}{2 b_q^2}\,d\theta_q\,db_q\,dv_q\,dr_q\,dM .
$$
具体先在固定 $\mathbf k$ 取 $p$ 的适配坐标，再用 $\mathbf k$ 的极角和 $\lambda_q$，最后用 $r_q$ 代 $\lambda_q$。雅可比和 $\chi$ 均允许用 $q$ 对应的版本或零点版本，差由 $C N^K |q|$ 上盖。用逆 Jacobian 和 $\chi$ 作权，由 (5) 比较两项的平方范数；每项的单独范数由 (2) 上盖。由 $\mathfrak i_q$ 酉及去掉角、$b,v$ 积分，在 $1\le r\le2$ 上得到
$$
     \int_1^2(\|W_0(r)\|^2-\|W_q(r)\|^2)\,dr
                     \le C(N^K |q|^{1/2}+N^{-2}).                  \tag{6}
$$
这里可先用固定乘积截断，去掉 $M>N$ 时用 (2) 的尾上盖。被积差非负来自下一段。取 $N=|q|^{-\tau}$，$\tau>0$ 足够小，右端为 $O(|q|^{\gamma_0})$，某个 $\gamma_0>0$。

在每个共同谱点，令 $\rho$ 为位置概率。正长度上
$$
       W_q(r)=z_q W_0(r),\quad z_q=\int b(qx)\,\frac{x^2\rho(dx)}{\kappa},
       \qquad b(t)=2\int_0^1 (1-u)e^{itu}du .
$$
因质心为零，此式等价于 $b(t)=2(1-e^{it}+it)/t^2$。对实 $t$ 有
$$
  1-|b(t)|^2\ge c\min(1,t^2),\qquad
           |1-b(t)|^2\le C(1-|b(t)|^2).
$$
零点由非退化概率的方差，远端由 $\lim_{|t|\to\infty}b(t)=0$，中间用严格三角不等式。由 Jensen 对 $z_q$ 也有相应两式，首式将右边取该权的平均。因此 (6) 给
$$
 \int_1^2\left(\|W_q(r)-W_0(r)\|^2+
       \langle L_r,\kappa G(x^2\min(1,q^2x^2))L_r\rangle\right)\,dr
               \le C |q|^{\gamma_0}.                               \tag{7}
$$
因 $L_r=\sqrt r U_{1/r}L_1$，后一项是 $r^{-3}$ 乘 $L_1$ 上将 $q$ 换作 $q/r$ 的同一项。由单调性可在 $r=1$ 用频率 $q/2$ 读回这一上盖。

## 转角及去权

(7) 允许在 (5) 中把 $W_q$ 换成 $W_0$。再用 $r\mapsto W_0(r)$ 的光滑性把 $r_q$ 换成 $r_0$，光滑代入可沿内含片的 $r$ 作绝对收敛 Fourier 级数。用 (6) 中同一截断和逆 Jacobian 计价，在 $M>N$ 仍用 (2) 的尾界。于是
$$
 \int_{1\le r_0,b_0\le2,\ |v_0|\le1}
 \big\|(\mathfrak i_0^*\mathfrak i_q-I) W_0(r_0)\big\|^2
            dr_0\,db_0\,dv_0\,dM\,d\theta_0\le C|q|^{\gamma_1}       \tag{8}
$$
某个 $\gamma_1>0$。为处理两个 $r$ 变量替换处的边缘，可在 (6)–(7) 预先扩大所取紧段。若以 (5) 未加权形式读中间量，先限 $M\le N$ 再取 $N$ 的更小固定逆幂即可。

在输出静止系，转动差 $\Delta$ 满足
$$
       |\sin(\Delta/2)|=\frac{M}{\sqrt{2b_0 b_q}}\,
                 \left|\sin\left(\tfrac12\arcsin(q/|\mathbf k|)\right)\right|.
$$
这是两单位静止轴 $Mn/b-p/M$ 的内积公式。符号由标架统一选取。在固定 $(p,\mathbf k)$ 上，零处导数模为 $2M/(M^2+r_0^2)$，充分小 $|q|$ 时相应的比值在固定正区间。确实 $b_q-b_0=O(q)$ 且 $\partial_q b_q=O(1)$，由 (3) 及 $|\mathbf k|\asymp1+M^2$ 得到。故在 $q\in[0,h]$ 平均 $|e^{ij\Delta}-1|^2$，只要 $h|j|M/(1+M^2)>C$ 即有一致正下界，换成单调的相位坐标即可。将 (8) 平均，用 $r_0\in[1,2]$ 的伸缩协变即得 (1) 首行，指数可再缩小。

最后对位置尾，在 $\Lambda\le a<1$ 用
$\|\mathbf1_{\Lambda\le a}\Lambda L_1\|^2=O(a)$，
由 $L_1=-2Z-\ell h_1$ 和 $Z$ 的长度尾即可。在 $\Lambda>a$ 取 (7) 的 $r=1$ 读数，$|x|\ge R$ 时以 $q=1/R$ 得
$$
       \langle L_1,G(x^2\mathbf1_{|x|\ge R})L_1\rangle
                          \le C(a+a^{-2}R^{-\gamma_0}).
$$
取 $a=R^{-\gamma_0/3}$，再按二幂段积分给 (1) 第二行。此处只用从位置共同谱来的非负积分，未假设 $\mu$ 的值对物理质量强对易。
