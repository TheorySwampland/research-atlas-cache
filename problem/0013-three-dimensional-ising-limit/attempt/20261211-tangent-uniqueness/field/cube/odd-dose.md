# 有界平方势上的真实几何速度

使用[法向两腿 (1)–(2)](odd-shell.md)、[瘦三角求和 (3)–(6)](lower.md)和 10 端[反号单流 (3)–(6)](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md)等候选输入。记号如[逐剂量稿](dose.md)。对任意 $L\ge1$，$f_L=f\mathbf1_{\{U_f\le L\}}$。这里 $L$ 是平方势上限，非伸缩倍率。则
$$
       \boxed{\qquad B(f)\ge c e^{-C L} E_3(f_L).\qquad}           \tag{1}
$$
这给[弱源式 (7)](lower.md#三点能量中短边所占份额)的任意有限阈值版。凭同一公式，任意固定 $t>0$ 时也可把 $f_L$ 中的 $U_f$ 换成 $U_{tf}$，此时右侧改为 $c\exp\{-C L/\min(1,t)^2\}E_3(f\mathbf1_{\{U_{tf}\le L\}})$。理由是磁荷在正射线的非减和凹性。

## 只撤下一小份正源

记 $r=|x-y|$，$k_0(r)=-K'(r)/r$，$J_f(x,y)$ 为反号两腿再加远磁腿的负截断核，归一同[实速度稿 (3)](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md#两点正测度和填回其它内场)。对任意 $0\le h\le f$ 有
$$
 \boxed{\quad
 J_f(x,y)\ge K_f^\perp(x,y)\int h s_f
    -\int h(u)\big[k_0(r)-D_u J_0(x,y)\big]\,du .
 \quad}                                                             \tag{2}
$$
右侧方括号非负。事实上在有限图、固定两高度、远端站 $o$ 的情形，单流删除余图记为 $D$，完整图记为 $G$，配分比为 $R_D$。用 GKS、GHS，
$$
 \begin{aligned}
   m_o^G(f)-m_o^D(f)
     &\ge m_o^G(f)-m_o^G(f-h)
                           -\big(m_o^D(f)-m_o^D(f-h)\big)\\
     &\ge \sum_u h_u\big[\Gamma_f^G(o,u)-G_D(o,u)\big].
 \end{aligned}
$$
这里 $G_D$ 表余图的零场二点。以原图反号两腿的零场二点乘 $R_D(f)$ 作权平均。第二项用 $R_D(f)\le1$，删除概率与 $f$ 无关。零场反号二点乘 $E_D G_D(o,u)$ 恰为零场反号二点乘 $G_G(o,u)$ 减去 $J$ 在零处的第 $u$ 方向导数，两者中远端的归一均用完整图。余图不含 $o$ 或 $u$ 时相应磁化、二点取零。

按[三标权的极限次序](../../../20261211-ising-c4-10-replica-coupling/tilt/triple.md#极限顺序)先在两标互离紧集上用上述式子。方括号的格上版本以完整图二点乘零场反号二点上盖，远端归一后对 $u$ 在固定紧集及两标分离时有一致界。可以去掉 $u$ 与两标的碰撞带，再在分离处读零场核。先做固定的 $h$，按可数稠密的 $0\le h\le f$ 及一次范数连续性，得几乎处处 $(x,y)$ 对所有此类 $h$ 均有 (2)，因此允许随后按两标选取 $h$。

## 瘦三角上几乎没有余图磁腿

由[零场求和 (5)](lower.md#两标很近时的零场三标权)的证明，若 $\tau<1/4$ 且 $|x-u|\le \tau r$，则
$$
 \begin{aligned}
      D_uJ_0(x,y)+D_xJ_0(u,y)
              &= k_0(r)+k_0(|u-y|)+O(\tau^\gamma k_0(r)).
 \end{aligned}
$$
两项各不超过自己的对应零场二点，因为余图零场二点非负。因此
$$
       0\le k_0(r)-D_uJ_0(x,y)\le C\tau^\gamma k_0(r).            \tag{3}
$$
这里必须保留零场求和的完整主项，只知两项之和有某个正比下盖尚不足够。

## 局部下盖

令 $U_f(x),U_f(y)\le L$，在 (2) 取 $h=f_L\mathbf1_{B(x,\tau r)}$。由[法向两腿 (1)–(2)](odd-shell.md)，有
$$
     J_f(x,y)\ge k_0(r)\,[c e^{-C L}-C'\tau^\gamma]\,
                                  \int_{B(x,\tau r)} f_L(u)\,du .
$$
取 $\tau=c_1e^{-C_1 L}$ 使括号至少保留首项一半。按[几何速度 (5)](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md#两点正测度和填回其它内场)，
$$
     2B(f)=\iint |x-y|^2 f(x)f(y) J_f(x,y)\,dx\,dy.
$$
将两点均限在 $U_f\le L$，用非负性及 $r^2 k_0(r)\asymp K(r)$，得
$$
 B(f)\ge c e^{-C L}
    \iiint_{\{|x-u|\le\tau |x-y|\}} K(|x-y|)
                              f_L(x) f_L(y) f_L(u)\,dx\,dy\,du .
$$
按[短边份额 (6)](lower.md#三点能量中短边所占份额)，此三次积分至少是 $c \tau^p E_3(f_L)$，$p$ 为固定常数。具体取每个直径 $[l,2l)$ 档中盒边长在 $[c_2\tau l,2c_2\tau l]$，将质量最大盒重复，与离它至少 $l/4$ 的一盒配对。新三角均有 $|x-u|\le \tau |x-y|$。给定这两盒，另一盒在固定倍 $l$ 内，至多 $C\tau^{-2}$ 种选择，变换后直径档的重数有界。于是只损失 $\tau$ 的固定次幂，证明 (1)。

此下盖的费用随 $L$ 指数增加，因而尚不能覆盖硬屏上 $U_f$ 发散的情形。
