# 三次变分值的磁荷相对误差有正幂速度

Lacia，ising-09。接[原格相对变分 (1)–(6)](relative.md)、[切线传递 (1)–(3)](continuum.md)，改用[定量外势 (4)–(6)](../packet/exterior.md)、[三标幂模 (1)](../packet/kernel.md)及所引候选输入。只给出一个正指数，不主张最优。

## 结论

沿用[原格稿](relative.md)的 $e,V,Q$，允许站距下限 $L=1$。存在常数 $\alpha_0>0$ 使
$$
                   |V-Q|\le C e^{\alpha_0} Q .                     \tag{1}
$$
对实际切线的任意正倍数 $Z$，亦有
$$
  \boxed{\quad |V_Z(h)-Q_Z(h)|\le C\, e_Z(h)^{\alpha_0}Q_Z(h),
        \qquad e_Z(h)=\sup_{x,r>0}
                    \sqrt{K_Z(r)}Q_Z(h|_{B_r(x)}) .\quad}           \tag{2}
$$
$h$ 是非负有界紧支体密度，$V_Z$ 为[三次变分](../deform/value.md)的值。无须指定 $Q_Z(h)/|h|$ 下盖。这里误差相对磁荷，未对 $\min(Q_Z(h),|h|-Q_Z(h))$ 断言同一速度。

## 只作一层停止

沿用原格稿的极大、极小子表，记极端比 $z=V/Q$，$c_0\le z\le C_0$。所选子表的 $e$ 可按原表上盖。设 $\gamma_1>0$ 为[定量外势 (6)](../packet/exterior.md)的误差指数，$\xi>0$ 为[三标幂模 (1)](../packet/kernel.md)的指数。选 $\lambda>0$ 足够小，令
$$
      \tau=e^\lambda,\qquad \delta=\tau^4,\qquad B=\tau^{-1}.
$$
下文 $e$ 是小荷参数而非自然常数。可取 $\xi\le1$，并要求 $2\lambda\le\gamma_1,\ (2+8\beta)\lambda<2$，$\beta$ 为滑动上幂。于是 $e^2=o(\tau)$。对停止半径和末胞使用[原格稿 (3)](relative.md#停胞和切边)及相同的低势单站修改。写 $\mu$ 为磁荷分配，$P=P_\chi(\mu)$ 为截后三次项，$B_0$ 为低势站集。则
$$
 \begin{aligned}
   &c_1\tau\mu(H\setminus B_0)\le P\le C\tau Q,\\
   &\mathbb E\left|\sum_C Q_C-Q-P\right|
                       \le C(\tau^2+e^{\gamma_1})Q\le C'\tau^2 Q .
 \end{aligned}                                                       \tag{3}
$$
第二行直接用定量外势式，因每个 $T_i(r_i)\le C\tau$ 且局部 $e_i\le e$。第一行的下盖在高势站处只扣 $C e^2$，仍可吸收。按[原格稿 (4)–(5)](relative.md)，末胞去掉相对宽度 $\delta$ 的壁带后有
$$
     \mathbb E\sum_C(Q_C-Q_{C^\circ})+
       \mathbb E\sum_C \frac{(Q_{C^\circ}-\mu(C^\circ))^2}{Q_{C^\circ}}
                                      \le C\tau^2 Q ,              \tag{4}
$$
用 $\sqrt\delta=\tau^2$，零分母项略去。

## 同胞搬运的速度

当 $w(C)\le C_2\mu(C)$，且 $w,w'$ 在每胞有相同质量，沿[同胞搬运](relative.md#同胞内搬运)的证明，
$$
        |P_\chi(w)-P_\chi(w')|
              \le C \big(B^{-\xi}\tau+e^2\log(2+B)\big) Q .
                                                                    \tag{5}
$$
确实直径至少 $B$ 倍最大停止半径时，耦合移动的相对距离至多 $C/B$，故幂模直接给首项。余下任一侧 $\chi\ne0$ 时，该侧直径在最大停止半径的 $1/2$ 至 $C B$ 倍之间。以给出该最大半径的站为首标，每个二幂层其余两标的质量平方乘二点至多 $C e^2$，因为每胞总量受 $\mu$ 上盖且停止半径为一阶 Lipschitz。层数为 $O(\log(2+B))$。这也适用于只在耦合后直径跨越截断的项。

若 $w$ 支在内缩末胞，对 $P_\times(w)-P_\chi(w)$，按最大停止半径 $r$ 的端点求和。另一胞的内站距首标至少 $\delta r/22$，故二点上盖至多 $C \delta^{-2\beta}g(r)^2$，另两标均在半径 $r$ 内。总误差至多 $C\delta^{-2\beta} e^2 Q$。取 $\lambda$ 如前，这一项为 $O(\tau^2 Q)$，(5) 则为 $O(\tau^{1+\xi}Q)$。

## 同时保留低势站的增量

在极大比 $z\ge1$ 情形，逐胞取原格稿 (2) 的质量上盖，删至与 $z\mu$ 共同的胞质量，截断势至多 $C\tau$，要删的总质量期望至多 $C\tau Q$，后者由 (3) 得到。用 (5) 后，原格稿的上侧估计为
$$
          (z^3-z)P+(z-1)\sum_{i\in B_0}p_i
                                    \le C\tau^{1+\xi}Q .
$$
在极小比 $z\le1$ 情形，对内缩末胞试用等总量 $z\mu(C^\circ)$ 的缩小极大点。低势单站多出的准确增量为
$\frac12 z(1-z^2)\mu(i)^3/p_i^2$，而 $p_i/\mu(i)\le\exp(C\tau+C e^2)$。因此用 (3)–(5) 得
$$
           (z-z^3)P+c_2(1-z)\mu(B_0)\le C\tau^{1+\xi}Q .
$$
两式左端均至少为 $c_3 |z-1|\tau Q$，用 (3)、$c_0\le z\le C_0$ 和 $p_i\ge\mu(i)$。故 $|z-1|\le C\tau^\xi$。取 $\alpha_0=\lambda\xi$，得 (1)。对不很小的 $e$ 只用常数比较。固定有界体窗按[格胞传递 (2)–(3)](continuum.md)即得 (2)，误差中的 $e$ 可用上极限。没有把任意固定窗的收敛速度也当作共同幂速。

## 小胞内的直接比较

令 $C$ 的直径至多 $r_J$，$\nu$ 为胞内体密度，$M=|\nu|>0,\ x=Q_X(s\nu),\ y=Q_Y(\nu)$，$s$ 足够大。设 $e_X(s\nu)\le e$。由同支撑容量比较，$e_Y(\nu)\le C e$。由[小支撑的共同短距常数 (4)](ratio.md#小支撑上可以精确使用共同短距常数)，有只依给定两场的 $\delta_J\downarrow0$ 使
$P_Y(w)\ge(c-\delta_J)P_X(w)$ 在整个胞内对全部非负窗成立。于是
$$
  \boxed{\quad
      y\le\frac{M}{\sqrt{1+c(M/x)^2}}
                        +C\big(e^{\alpha_0}+\delta_J+s^{-2}\big) M .
  \quad}                                                             \tag{6}
$$
确实在 $V_Y$ 的倒数式取极小概率方向，按[磁荷比 (1)](ratio.md)分出 $X$ 和质量项，
$$
        V_Y(\nu)^{-2}
               \ge (c-\delta_J)V_X(s\nu)^{-2}
                           +\frac{1-(c-\delta_J)/s^2}{M^2}.
$$
用 (2) 及 $c-\delta_J\ge c/2$ 得 (6)，反解时只损失固定相对误差，不要求 $M/x$ 预先有界。$\delta_J$ 不断言有幂速，可先作为[共同长区间](../entropy/scale.md)的预给包络。
