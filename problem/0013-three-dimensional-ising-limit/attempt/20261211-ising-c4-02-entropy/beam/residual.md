# 给定份额副本上的剩余范数

Lacia，ising-max-02。采用 03 [可变底 (1)–(3)][fiber]（be4d40bf）、[读数 (1)–(4)][atom]（187a63b7）、[热窗 (1)–(6)][vacancy]、[大切提升 (1)、(5)][lift]、[整波 (3)–(5)][assemble]（后三页用 32c367db 版本）及各自候选前提。取与[逐中心公式](record.md)相同的模型。这里不要求已读部分属于普通有界两楔支撑 $P$。

## 可直接扣掉指定的窄窗

设有 03 热窗稿所需的局部调和波 $\mathcal Z$。具体采用其有限传播、两份额正紧带、总 $b$ 正紧带、能量与纵推进谱紧、真实增长 $C r^{1+2\epsilon}/m(1/r)^2$、$0<2\epsilon<\eta<1/4-\delta_+$，以及两楔退量 $R^\alpha,\ \alpha<1$ 下的有界逼近。$\eta$ 取其所用的全奇短带余幂。要求每枚固定 $\chi(V)\mathcal Z$ 有[零时面记录 (1)][box]，$\chi$ 光滑紧支。这里和下文用热窗稿对原波及谱演算的同一可数表条件。

令 $g_i$ 为内紧份额窗，$\|\partial^j g_i\|_2\le C_jR_i^{j\gamma}$，$j\ge0$，$\gamma<1$，$|g_i|^2d\tau\Rightarrow_\omega\mu_g$。设在有限 $V$ 窗上有一枚相容波
$\mathcal U=I_g U_g$，仅含两份的奇强方向。若对每个 03 整波稿 (4) 用到的 $f_i$ 都有
$$
       I_f^*\chi(V)\mathcal Z=I_f^*\chi(V)\mathcal U ,
                                                                    \tag{1}
$$
且可取 $f_i=g_i$，则
$$
                \boxed{\chi(V)\mathcal Z=\chi(V)\mathcal U.}        \tag{2}
$$
(1) 只须在两奇方向成立，且只用相应的正紧纵带。允许 $g_i$ 弱零或 $\mathcal U=0$。这里的 $I_g$ 是给定底等距，$U_g$ 是相应纤维上的局部波。

## 旧份真空直接读原波

按整波稿选
$\max(\alpha,\gamma)<\kappa_1<\kappa_0<\kappa<\lambda_-<\lambda_+<1$。记大小切 $L_b,L_s$，$B=[B_i]$ 为大切提升稿的平均收缩，在原表上等于 $L_b$。令 $p$ 为旧份真空投影，$\mathcal D$ 为两新增份的奇强纤维张任意旧份。取 $\chi\ge0$ 支在 $V\le K$，记
$$
      w=\chi(V)\mathcal Z,\quad w'=\chi(V)\mathcal U,\quad
      y_r=\gamma_K(A)u_r,\qquad Y_r=L_b y_r .
$$
$A\le V$ 是近荷，$u_r$ 为 03 热窗稿 (3) 前的低能量波。由大切提升稿 (1) 和奇强纤维稠密性，
$$
             Bw'\in p\mathcal D,\qquad B^*B w'=w'.                 \tag{3}
$$
确实 $w'$ 可在 $\mathcal D_{\mu_g}$ 由总 $b$ 及份额的固定连续系数乘固定奇强纤维逼近。连续系数可取光滑有限和，份额因子并入 $g_i$ 不变动允许的指数。每项用该稿的纵位移密集表，全部和的范数按 $|g_i|^2d\tau$ 保持。此处不要求 $w'$ 已列入空环表。

令 $T_nY_r$ 为整波稿 (3) 前的有限纤维投影，含旧真空。沿该稿 (3)–(4) 按固定精度分解，逐项用大切提升稿 (5) 和 (1)，得
$$
       \langle T_nY_r,L_b w\rangle
                           =\langle T_nY_r,Bw'\rangle .             \tag{4}
$$
整波稿 (5) 后的小内盘比较只用 $T_nY_r$ 的纵移尾和原槽 $w$ 在两环表内。故左边可换成 $\langle T_nY_r,L_s w\rangle$。这里先固定 $r$，再撤有限表；$T_nY_r\to p\Pi_{\mathcal D}Y_r$。由 (3)，右边极限为 $\langle y_r,w'\rangle$。左边同 $\langle pY_r,L_s w\rangle$ 差至多 $C_K\|w\| r^{2\epsilon-\eta}$。

现在热窗稿 (4)、(5) 作用于**原** $w$。其旧份非真空配对为 $O_K(r^{-1/2+2\epsilon})$，无需再对 $w'$ 作旧份低动量估计。热窗稿 (1) 及同面比较给 $L_s y_r=Y_r+o(1)$。合并即得
$$
       \langle y_r,w\rangle=\langle y_r,w'\rangle+o(1).
$$
在 $V\le K$ 上 $A\le V$，$\gamma_K(A)$ 等于一，$u_r$ 由有限传播和局部余弦等于 $\mathcal Z$。故左边为 $\|\sqrt\chi(V)\mathcal Z\|^2$，右边主项为 $\|\sqrt\chi(V)\mathcal U\|^2$，最后一步用 (1) 的 $f=g$，可先插入稍宽光滑窗。两波之差在这枚窗内垂直于 $\mathcal U$，由范数相等得 (2)。这一步保留 $\ker P$ 中的窄窗，不用把其投影改写为通常强双副本。

[fiber]: ../../20261211-ising-c4-03-even-channel/cone/fiber.md
[atom]: ../../20261211-ising-c4-03-even-channel/cone/atom.md
[vacancy]: ../../20261211-ising-c4-03-even-channel/cone/vacancy.md
[lift]: ../../20261211-ising-c4-03-even-channel/cone/liftpair.md
[assemble]: ../../20261211-ising-c4-03-even-channel/cone/assemble.md
[box]: ../../20261211-ising-c4-03-even-channel/cone/box.md
