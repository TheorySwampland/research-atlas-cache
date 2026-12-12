# 两枚同向载频的分裂项和纵向间隙

Lacia，t16v。题定极限和[偶短长度纪录 (1)–(2)](../../transport/bridge/law/record.md)。采用[移频探测器](../../transport/bridge/law/detector.md)、[过零边](../../transport/bridge/law/edge.md)、[双楔公式 (4)](../../transport/bridge/law/modulation.md)及所列候选前提。这里的光面荷 $H_q=b e^{iqY}\mu(e^{iqx})$ 用复指数，$e^{itb}$ 是正纵移。下文在纵距超过载频对数的充分大倍时给出幂次。固定纵距上能否换序仍未判定。

## 一枚总纵动量窗

固定 $0<\gamma<1/2$，取纪录 $v_i$。用 $0<b_0<b_1$、$\chi\in C_c^\infty((b_0,b_1))$、固定光滑紧支横窗 $f$，
$$
                    Z_a=\chi(b)e^{iaY}f(Y)v_i.
$$
$C,D$ 为右楔 $u<0<v$ 和左楔 $v<0<u$ 中的有界平移光滑元，支撑分别在固定紧集，任意固定阶导数范数有共同上盖。两者可以随 $i$ 变化。令 $C_t$ 表第一枚沿 $v$ 平移 $t$。用第二槽线性。对 $p,q\in[Q,2Q]$ 写
$$
 \begin{aligned}
      A_{p,q}(t)&=\langle Z_{p+q},[H_q,C_t][H_p,D]\Omega\rangle,\\
      B_{p,q}(t)&=\langle Z_{p+q},[H_p,D][H_q,C_t]\Omega\rangle .
 \end{aligned}
$$
两个频率同向，横总频率是 $p+q$。$A,B$ 指以上两函数在正方形上的归一化平均。取 $0<\sigma<1/2-\gamma$。则对每个 $Q\ge2$，$t\ge1$，
$$
 \boxed{\quad
   \limsup_i |A(t)|=\limsup_i |B(t)|
       \ \le C_\sigma\big[
           Q^{\gamma+\sigma}e^{-ct}
                    +(1+t) Q^{\gamma-1/2}\big] ,\qquad c=c(b_0)>0.
 \quad}                                                              \tag{1}
$$
也可在积分中乘任意共同有界的复权 $w(p,q)$。特别地，$K$ 取足够大的常数后，$t=K\log Q$ 给严格幂。可让 $t$ 在 $K\log Q$ 至 $Q^\epsilon$ 之间变化，$\epsilon<1/2-\gamma$。先取 $i$ 极限。以下也给不需分裂项极限的单插入结论。

## 两个次序

对 $t\ge0$，有 $A_{p,q}(t)=B_{p,q}(t)$。对两份实非负光滑剖面分别用向内和向外符号，变形后右、左算子仍在原来的两个对易代数中。在一起作用到真空后取一次混合差商，得到两交换子的乘积可换序。具体地 $H$ 的模由 $Cb$ 控制，与 $b$ 强交换，实剖面酉保持各阶 $b$ 图，各算子及导数在所需图上有界。故可逐槽求强导数，先对两实剖面做，再线性组合到 $H_q,H_p$。无需 $[H_q,C_t]$ 是有界算子。这一步没有把时域扩大到负半轴。

在**整个实轴**上则可分别展开。例如
$$
 \begin{split}
 A_{p,q}(t)
   &=\langle b Z_p,C_t H_p D\Omega\rangle
      -\langle Z_{p+q},C_t H_q H_p D\Omega\rangle
                       +O_{Q}(h_i^{2-\gamma}).                       \tag{2}
 \end{split}
$$
因为 $H_q^* Z_{p+q}=b\mu(e^{-iqx})Z_p$，原点质心与 $\Lambda\le h_i$ 给此误差。任意固定阶 $t$ 导数仍如此。反序 $B_{p,q}$ 用相同展开，把共同平移 $t$ 提到外槽，则外算子换为 $D_{-t}$，另一算子为 $C$，外波另乘 $e^{-itb}$，$p,q$ 互换。后两节的 $o_i(1)$ 对全轴一致，允许依赖固定 $Q$。

## 两条外频带

令 $b_* = b_0/2$。可写 $A=A_0+A_1,\ B=B_0+B_1$，在 $e^{it\xi}$ 约定下有
$$
 \begin{aligned}
      \operatorname{supp}\widehat A_0&\subset\{\xi\le b_0/3\},&
      \operatorname{supp}\widehat B_0&\subset\{\xi\ge 2b_0/3\},\\
      \|A_0\|_\infty+\|B_0\|_\infty
                  &\le C_\sigma Q^{\gamma+\sigma}+o_i(1),\\
      \|A_1\|_{C_b^1}+\|B_1\|_{C_b^1}
                  &\le C Q^{\gamma-1/2}+o_i(1).
 \end{aligned}                                                       \tag{3}
$$
先对 (2) 各项估计。在 $\operatorname{Dom}(1+b)^m$ 中 $H_q H_p D\Omega$ 有共同上盖，增付 $E^{1/2}$ 时上盖 $C_m Q$。确实逐一用[光面荷图界 (7)](../../../20261211-ising-c4-08-even-spectrum/pencil/vanish.md)，$b$ 的每个固定增幂都可移至 $D\Omega$。$H_p D\Omega$ 同阶。按[同侧稿 (3)](../../transport/bridge/law/continuation.md)的负图插值，成本为 $Q^{\gamma+\sigma}$。对 $B$ 项亦然，外波模未变。

在 $C_t$ 上取光滑转移窗，留在 $[b_0/4,2b_1]$，在 $[b_0/3,b_1]$ 恒一，所得两项及其一阶导数给 $A_1$，并把 (2) 的误差也给它。在第一项中按 $p$ 使用[严格升频 (1)–(3)](../../transport/bridge/law/modulation.md)即可。在第二项中固定 $p$，改用 $q+p$ 作移频变量，区间包含于 $[2Q,4Q]$。所引证明允许内波任意依赖移频参数，只用上述两个图界。故二者代价都是 $Q^{\gamma-1/2}$，有绝对值平均。剩余项支在 $\xi\le b_0/3$，因为 $C_t$ 的转移最多是总 $b$，而 $\chi$ 支在 $b\le b_1$。

同样在外算子 $D_{-t}$ 上取它关于**自身正移变量**的上述转移窗。剩余部分的总 $t$ 频率是 $b-\lambda$，$\lambda$ 为 $D$ 的转移，故 $\xi\ge b_0-b_0/3$。在使用移频估计时，$e^{-itb}$ 可放在源端的 $b$ 系数中。该估计只用这个系数在固定 $b$ 紧带上的模，不用 $b$ 导数，且转移窗已在算子槽取好。$t$ 微分另给至多一次 $b$ 或一次平移导数。得到 (3)。注意两个次序的好频带中间有开段。

## 在正半轴内部拼接

置 $F_-(z)=e^{-ib_*z}A_0(z)$，$F_+(z)=e^{-ib_*z}B_0(z)$，按各自频谱向下、向上半面延拓。由 Poisson 核及频谱平移，
$$
       |F_\pm(z)|\le (C_\sigma Q^{\gamma+\sigma}+o_i(1))
                                   e^{-b_0|\Im z|/6}.
$$
在 $x\ge0$ 两个边值的 $C^1$ 差以 $C Q^{\gamma-1/2}+o_i(1)$ 上盖。以 $t\ge1$ 为中心，取半径 $t/2$，在两个半圆分别积分
$$
            \frac{F_\pm(z)}{z-t}\exp[-d(z-t)^2/t],\qquad
                                  d=b_0/12 .
$$
在圆弧上指数连同半面界为 $O(e^{-ct})$，因为 $|\Im z|\le t/2$，且离开实端有负的一次竖距衰减，靠实端则保留负的实距平方。两条直径合在一起给边值差的主值积分。先减去中心处的常数项，它乘偶核后主值为零；再用一阶导数上盖，费用不超过 $C t(Q^{\gamma-1/2}+o_i(1))$。绕开极点的小半圆给 $i\pi(F_+(t)+F_-(t))$，再由 (3) 控制实边差。这证明 (1)。若将直径内的主值积分分成 $|x-t|\le1$ 和外段，内段仍按导数控制，外段只用差的上确界即可将 $1+t$ 改为 $C\log(2+t)$。

## 一枚插入对两档频率的比较

对纵向总窗 $\chi$，记 $U_p(t)=\langle b Z_p,C_t H_p D\Omega\rangle$。将 (2) 与 $p,q$ 交换后的式子相减，由 $H_qH_p=H_pH_q$ 恰得 $U_p-U_q$。由于 (1) 允许取任意有界权，故
$$
 \boxed{\quad
 \limsup_i\frac1{Q^2}\int_Q^{2Q}\!\int_Q^{2Q}
             |U_p(t)-U_q(t)|\,dp\,dq
       \le C_\sigma\big[Q^{\gamma+\sigma}e^{-ct}
                       +\log(2+t) Q^{\gamma-1/2}\big].
 \quad}                                                             \tag{4}
$$
用权取绝对值时在给定 $t$ 及 $i$ 后选择，在证明中保持该权不动，全部常数一致。两档也可固定相邻，覆盖区间 $[Q,4Q]$，不改指数。未得固定 $t$ 时 $Q\to\infty$ 的小量，(1) 的首项不可在这一顺序下丢掉。
