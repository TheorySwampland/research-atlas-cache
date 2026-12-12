# 两条光线的相位曲率与高自旋截断

ising-c4-02，Lacia。取伸缩不变概率和增广网，使用 [完整向量等式](../../20261211-ising-c4-07-radial-comparison/global/vector.md)、[调和波](../harmonic.md)、[长度上盖](../contact.md) 的候选前提。另一路 [06 的复零点](../../20261211-c4-06-exterior-response/light/zero.md) 和 [指数上盖](../../20261211-c4-06-exterior-response/light/exponential.md) 在相反号上有较强的不带质量范数的估计。本页允许**同号和异号**，在全质量能量范数中读，使用两个偏导数的不交换性。

## 结论

以 $j$ 为 [07 静止标架的自旋](../../20261211-ising-c4-07-radial-comparison/global/angle.md#内部表示)，$M$ 是输出质量，$S$ 是乘 $j$ 的算子。对 $qr\ne0$ 置
$$
 \begin{split}
    d_0&=\max(|q|,|r|),\qquad
    D_{d_0}=(1+M^2/d_0^2)^{1/2},\\
    \mathscr C&=
         \frac{|S| M\,|q r|\,d_0}{(M^2+d_0^2)^2},
       \qquad P_L=\mathbf1_{\{|S|\ge3,\ \mathscr C\ge L\}} .
 \end{split}
$$
则 $L\ge1$ 时
$$
       \boxed{\displaystyle
        \|D_{d_0}P_L\nu(q)Z_r/q^2\|
             \le C d_0^{-3/2}\exp(-c L^\gamma),\quad
     \gamma=
       \begin{cases}
            1/2,& |q+r|\ge d_0/4,\\
            1/3,& |q+r|<d_0/4 .
       \end{cases}}                                                   \tag{1}
$$
$C,c>0$ 与两实动量及带内的质量和自旋无关。若只在固定正质量环带和固定两动量紧区使用，则高自旋按任意逆幂消失。在 $|q|\ll|r|\asymp1$ 时，衰减发生在 $|j|M/(1+M^2)$ 明显大于 $(1+M^2)/|q|$ 的区域。这不包括 [角增量 (5)](../../20261211-ising-c4-07-radial-comparison/wave/gram.md#剩下的是转动) 的整个临界区域。

## 单个复参数的能量界

先固定实动量 $q\ne0$。在 $z$ 属于实 $r\ne0$ 的复盘 $|z-r|<|r|/4$ 上，令
$$
    Z_z=Z-J_t\frac{z^2}{m^2+z^2}
                    +J_w\frac{m z}{m^2+z^2},
$$
$m$ 为输入质量，$Z=J_t1$ 按长度截断。则
$$
       z\longmapsto D_{d_0}\nu(q) Z_z/q^2
              \quad\text{全纯且范数至多 } C d_0^{-3/2}.              \tag{2}
$$
确实在正长度紧带，[长度式 (3)](../contact.md#零质量边界值) 中的 $|r|$ 改为 $\operatorname{sgn}(r)z$，再由有理输入和全纯唯一性得到同一式。故
$$
           \|\mathbf1_{\Lambda>l} Z_z\|\le
                  C l^{-1/2} e^{-c|r|l},\qquad
           \|\Lambda^k Z_z\|\le C_k |r|^{1/2-k}\quad(k=1,2).
$$
第一条直接在参考尾上积分即得，第二条由第一条。取 $g(x)=1-\cos(qx)$ 或 $\sin(qx)$，则
$$
   |G(g)|\le C\min(1,q^2\Lambda^2),\qquad
       0\le\Gamma_g\le C q^2\min(1,q^2\Lambda^2).
$$
这里 $\Lambda^2=\kappa$，$G(g)=\mu(g)$。由 [调和近似 (4)](../harmonic.md#调和近似) 将质量波换为 $Z_z$，有
$$
    \|M G(g) Z_z\|^2+\Re(z^2)\|G(g) Z_z\|^2
                             =\langle Z_z,\Gamma_g Z_z\rangle .
$$
原论证的输入 $(M^2+z^2)Z_{z,\epsilon}$ 仍支于 $\Lambda\le C\epsilon$，因子 $z$ 留在第二个源系数。$G(g)^2=O_q(\Lambda^4)$ 仍消去该项。先对同一截断、再对两个截断之差应用型式即可在质量图范数去掉截断。因 $\Re(z^2)>0$，右侧给出两种上盖
$$
 \begin{split}
    \|G(g)Z_z\| &\le C\min(|q|^2 |r|^{-3/2},|q|^{1/2}),\\
    \|M G(g)Z_z\|&\le C\min(|q|^2 |r|^{-1/2},|q|^{3/2}).
 \end{split}
$$
每行后一项用 $l=1/|q|$ 分割长度尾求和。于是 (2) 的数值上盖成立。全纯性先在原 Hilbert 空间用 $v_z$ 的有理式及 $\nu(q)Z$，再用质量有界谱段配对和上述局部有界性即可。交换 $q,r$ 同样成立。

## 两个纯方向

在 $q'=q(1+x),\ r'=r(1+y)$ 上取 $|x|,|y|<1/32$，$s=q'+r'$。记
$$
 F(x,y)=D_{d_0} P_L\,\nu(q') Z_{r'}/(q')^2,\qquad
 G(x,y)=D_{d_0} P_L\,\mathcal J\nu(r') Z_{q'}/(r')^2,
$$
$\mathcal J$ 是静止横反射。由 [完整向量式](../../20261211-ising-c4-07-radial-comparison/global/vector.md)，所有剩余应力项在此带上都为零，故
$$
              F=e^{iS\theta(s,M)}G,\quad
 e^{i\theta}=\frac{s-iM}{s+iM},\qquad \partial_s\theta=\frac{2M}{s^2+M^2}.
$$
置
$$
        X=\partial_y,\qquad
        Y=\partial_x-iS q\,\partial_s\theta(s,M).
$$
于是 $X^n F=\partial_y^n F$，$Y^n F=e^{iS\theta}\partial_x^n G$。两者分别由 (2) 的 Cauchy 估计控制到任意阶。不对 $\nu$ 的参数作高阶求导。下文可先另截到有限自旋和正紧质量。此时从两个纯方向角度用分布导数定义即够，需要混合导数时可先在内区间磨光。由于截断后相位光滑，$\partial_y^n F,\partial_x^n F$ 都局部二次可积到任意阶，通常的局部 Fourier 估计也给联合光滑。最后去掉这两项谱截断。

## 曲率估计

对矩形内紧支目标向量 $w$，其各点取值均在 $P_L$ 谱带。在 $L^2(dx\,dy)$ 上有
$$
   L^{2\gamma}\|w\|^2
                      \le C(\|Xw\|^2+\|Yw\|^2).                     \tag{3}
$$
因
$$
              [X,Y]=4i S q r\,\frac{M s}{(M^2+s^2)^2},
$$
若 $|q+r|\ge d_0/4$，则 $|s|\ge c d_0$ 且符号固定。先按自旋正负分开，对每份有
$c L\|w\|^2\le|\langle w,[X,Y]w\rangle|\le 2\|Xw\|\|Yw\|$。这给第一种情形。

当 $|q+r|<d_0/4$，$|q|,|r|\asymp d_0$。令 $\eta=L^{-1/3}$，取有界实光滑乘子 $b(x,y)$，在 $|s|\ge \eta d_0$ 等于 $\operatorname{sgn}s$，其余处 $s b\ge0$，一阶导数受 $C/\eta$ 控制。计入 $\operatorname{sgn}(S q r)$ 后，将 $b w$ 与 $[X,Y]w$ 配对，得
$$
    c L\eta \|\mathbf1_{\{|s|\ge\eta d_0\}}w\|^2
       \le C\big( E^2+\eta^{-1}\|w\|E\big),\qquad
       E^2=\|Xw\|^2+\|Yw\|^2 .
$$
这里导数只落在 $b$ 或 $w$ 上。对每个 $x$，内条 $|s|<\eta d_0$ 的 $y$ 长度至多 $C\eta$。将 $w$ 延零后，以相邻等长条上的值作基点用微积分基本定理，得
$$
  \|w\|^2\le C\|\mathbf1_{\{|s|\ge\eta d_0\}}w\|^2+C\eta^2\|Xw\|^2.
$$
合并并用 Young 不等式吸收即是 (3)。两处都不需要 $\mathscr C$ 有有限上界。

## 迭代与恢复点值

在上述矩形中取截断 $\chi_n$，在一个固定内矩形上恒一，$0\le\chi_n\le1$，至第 $n$ 阶各偏导数的上确界至多 $(C n)^m$，$m$ 为阶数。可分别用稍大内区间的指示函数与 $n$ 枚宽度 $c/n$ 的光滑概率核卷积，求导时每个核只付一次。由 (2) 及 Leibniz 公式，$w=\chi_n F$ 满足
$$
         \|X^n w\|+\|Y^n w\|\le C(C n)^n d_0^{-3/2}.
$$
对 $X$ 用一维 Fourier 插值，对 $Y$ 先酉地乘 $e^{-iS\theta}$ 再用同一插值，分别得 $\|Xw\|\le\|w\|^{1-1/n}\|X^n w\|^{1/n}$ 及 $Y$ 版本。代 (3) 得
$$
            \|w\|\le C\left(\frac{C n}{L^\gamma}\right)^n d_0^{-3/2}.
$$
取 $n$ 为 $L^\gamma$ 的小正倍数取整，有界 $L$ 则直接用 (2)。这是固定内矩形上的指数型二次范数上盖。点态函数 $\|F(x,y)\|$ 的 $y$ 向 Lipschitz 上界由 $F$ 的单向解析性得，$x$ 向用 $\|F\|=\|G\|$ 和 $G$ 的解析性，两者都是 $C d_0^{-3/2}$。因此若中心值为 $b d_0^{-3/2}$，在半径 $c b$ 内至少保持一半，故 $b$ 仍按略小指数常数衰减。用单调谱穷尽解除辅助截断，即得 (1)。

**范围。** $|q+r|$ 在零附近会失去一阶曲率，因此保留 $1/3$ 的较弱指数。此页未从角度估计中消去 $q\to0$ 或 $r\to0$ 时的尺度损失，未证 $B=0$。
