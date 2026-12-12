# 用同一个尺度比较一小段原格运动

本页以 $P_t$ 表固定双窗归一的实际格胞场，$\mu(t)$ 表格站版本。$t=\log R$，两者在固定紧支窗的磁矩差 $O(e^{-t})$。令 $a(t)$ 是[幂精度稿](../rate.md)的原格迹窗范数，固定充分小 $\rho>0$，取
$$
     H(t)=\sup_{s\ge t_0} e^{-\rho|s-t|}
                              \max\{a(s),e^{-q s}\},\qquad
                   0<q<\min(\rho,\lambda)/2 .
$$
可取 $\rho$ 小于速度稿的共同指数权的一半。假设每条实际切线各自有尺度律。按[慢峰稿](../secant/phase.md)，$a(t)\to0$，故 $H(t)\to0$，且 $\log H$ 为 $\rho$-Lipschitz。各组固定支撑分离的光滑磁读数 $F$ 都有 $|\partial_t F(\mu(t))|\le C_F H(t)$，对共同固定倍率的窗一致。

固定 $b>0$。以下考虑满足
$$
 t_i\to\infty,\quad P_{t_i}\to X,\quad \epsilon_i\downarrow0,
 \quad\epsilon_i\ge t_i^{-3},\qquad
          H(t_i+s)\le C\epsilon_i\quad
                           (|s|\le b\epsilon_i^{-1/8})              \tag{1}
$$
的任意一列，$b$ 可任意小，必要时把 $\epsilon_i$ 乘固定常数使所用窗口足够大。取固定 $l>0$，通常 $l=\log2$。设 $M_Y$ 在 $X$ 附近维数常数，因而在三附近有共同带宽，如[能带稿](../band.md)的证明。相应减小 $\rho$。取任意尺度协变切线 $Q_i\to X$。

## 速度向量

取子列后存在 $u\in M_X$，使对每个固定分离读数 $F$，
$$
  \lim_i \frac{F(P_{t_i+l})-F(P_{t_i})}{\epsilon_i}
          = l\, L_X(u;F),                                          \tag{2}
$$
其中 $L_X(v;F)=B_v^{\rm ren}(F)$ 用[割线稿 (1)](../secant/tangent.md)的双窗单位，有限线性组合按线性延拓。若 $H(t_i)/\epsilon_i$ 有固定正下界，则 $u\ne0$。

若 $H(t_i)/\epsilon_i\to0$，用 $\log H$ 的 Lipschitz 界可取 $u=0$。其余情形先取子列 $H(t_i)/\epsilon_i\to c>0$。取 $s_i$ 使 $a(s_i)e^{-\rho|s_i-t_i|}\ge(1-o(1))H(t_i)$，由 (1) 及其外指数尾可知 $|s_i-t_i|$ 有界，且 $s_i$ 的归一磁律仍趋于 $X$。由[加权峰与范数比](../band.md)，$a(s_i+w_i)/a(s_i)\to1$ 对任意有界 $w_i$。该稿只在取得带宽时用了维数一；这里局部常数维数给同一带宽，归一插入在整个 $M_X$ 中，尺度换算和范数比较均不变。带宽只需在固定相邻尺度极限 $X$ 处使用。再由[原格速度稿 (4)、(5)](../../variation/speed.md)，$F'(\mu(t_i+s))/a(s_i)$ 在固定紧区间上一致趋于同一个 $L_X(v;F)$，$v\ne0$。该处若不使用全时刻加权峰上盖，超出 (1) 的范围也可用 $C e^{-c' \epsilon_i^{-1/8}}/\epsilon_i\to0$ 控制。积分即得 (2) 及非零性。

## 两原格作为割线

取公共指数
$$
              \Delta_i^*=-\tfrac12
                   \left.\frac{d}{dt}\log D(e^t)\right|_{t=t_i} ,
$$
$D$ 为未归一的双窗二点。由固定光滑窗的尺度微分和磁矩极限，$\Delta_i^*\to\Delta_X$。令 $p(t)=\tfrac12\partial_t\log D(e^t)$。对 $|s|\le1$，$p(t+s)-p(t)$ 是固定倍率双窗对数比的导数的一半，在 (1) 的内半窗至多 $C\epsilon_i$。这是双窗比在该处有固定正下界及速度上盖的结果。逐步相加并积分，对 $t=t_i$ 或 $t_i+l$ 有
$$
  \left|\log\!\left(e^{\Delta_i^* w}
        \sqrt{D(e^{t+w})/D(e^t)}\right)\right|
                   \le C\epsilon_i(1+|w|)^2
                          \qquad (|w|\le b\epsilon_i^{-1/8}/3).      \tag{3}
$$
以 $P_{t_i+l},P_{t_i}$ 的次序按公共指数换单位，取比较下限 $h_i=C_b\epsilon_i$，其中 $C_b$ 足够大。由 (3) 和速度上盖，整个[加强割线范数](../secant/extension.md)的窗口条件成立。记这个范数为 $d_i^\rightarrow$。则
$$
                    C_b\epsilon_i\le d_i^\rightarrow
                                           \le C'\epsilon_i .        \tag{4}
$$
反设右式不成立，令 $d_i^\rightarrow/\epsilon_i\to\infty$。按[两切线割线稿](../secant/curve.md)末段选近极大中心，取该处的对数长度 $w_i$ 及归一因子 $d_i^\rightarrow(1+|w_i|)^{32}$。两个原格的各分离磁矩差在该尺度至多 $C_F\epsilon_i(1+|w_i|)^2$，因为平移相位只花格距误差，单位按 (3)，两时刻相差固定 $l$。故所有归一割线消失，与[局部检出](../secant/detect.md)矛盾。

于是[割线公式](../secant/tangent.md)可直接除以 $\epsilon_i$ 使用。参考双窗的差为零，(2) 和[整体积分单射](../../variation/injective.md)说明所得插入必为 $l u$，也包括 $u=0$ 的情形。用[无穷远系数 (2)](charge.md)，若 $w_i\in M_{Q_i}$ 在该稿意义下趋于 $w$，得到
$$
    \boxed{\quad
       \lim_i\frac{A_{Q_i}(P_{t_i+l})[w_i]
                      -A_{Q_i}(P_{t_i})[w_i]}{\epsilon_i}
                    =l\,\langle w,u\rangle .\quad}                  \tag{5}
$$
这里的 $A_Q$ 只用线性平均的局部势单元。两端始终各用自身的双窗单位，未拿 $Q_i$ 的幂代替实际的原格倍率。

## 与匹配切线比较

现对 $P_{t_i}$ 和 $Q_i$，用 $Q_i$ 的维数 $\Delta_{Q_i}$ 而非 $\Delta_i^*$。取
$$
   h'_i=C_b\epsilon_i+\sup_{|w|\le1}
       \left| e^{w\Delta_{Q_i}}
              \sqrt{D(e^{t_i+w})/D(e^{t_i})}-1\right| ,
$$
相应的加强范数记为 $d_i$。它趋零，且窗口条件由[相位稿 (2)](../secant/phase.md)原样得到。抽子列，
$$
          \frac{F(P_{t_i})-F(Q_i)}{d_i}\longrightarrow L_X(v;F)
                                                    \quad(v\in M_X).
                                                                    \tag{6}
$$
若 $\epsilon_i/d_i\to0$，则 $v\ne0$。否则所有归一差为零，参考窗的紧倍率族也一致，由强预紧得 $h'_i=o(d_i)$。再在近极大中心用[相位稿](../secant/phase.md)末段的消去，矛盾。

反过来，若 $H(t_i)/\epsilon_i$ 有正下界，则必有 $\epsilon_i/d_i\to0$。确实，若沿子列 $\epsilon_i\gtrsim d_i$，按[割线倍率恒定 (4)](../secant/tangent.md)及 $Q_i$ 伸缩律，每个 (2) 的左边都为零，与 $u\ne0$ 及整体积分单射矛盾。因此在平峰窗口上，两份相邻原格的距离严格低于原格与任一附近共形切线间的距离量级。
