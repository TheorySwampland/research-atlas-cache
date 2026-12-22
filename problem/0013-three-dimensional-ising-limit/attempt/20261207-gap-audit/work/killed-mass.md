# 用参照杀灭总量改进原磁振幅下界

三维最近邻零场临界 Ising 无限自由态。用 $q(r)=G(0,re_1)$、$W(r)=r^{3/2}q(r)$、$u_R=\sum_{Q_R}G$、$J=u_R^2/R^3$、$B_R=\sum_{Q_R}G^2$。假设 $W$ 在每个 $[\sqrt R,R^2]$ 的上下确界之比一致有界。对固定有正平台宽窗在原方差平方单位的负四阶 $d=d_R$，令 $L=\log\log(10+R)$。则充分大的每个整数 $R$ 均有
\[
 J^{91}d^{37}\gtrsim L^{-688},\qquad
 J^{128}\gtrsim B_R^{37}L^{-688},\qquad
 W(R)\gtrsim (\log R)^{37/182} L^{-344/91}.                             \tag{1}
\]
因而双侧包络 $q(r)\asymp r^{-3/2}(\log r)^\alpha$ 强制 $\alpha\ge37/182=0.2032967\ldots$。旧的原磁出口估计给 $3/16=0.1875$。新排除的区间是 $[3/16,37/182)$。

**从局部每站上界转为总杀灭量。** 在格胞内积 $\langle v,w\rangle_n=R^{-3}\sum v_xw_x$ 下，$A_0=G/u_R$ 是原协方差算子，$B=F(\mathcal L)/u_R$ 是原谱所定的同格从属 Markov 参照。沿用原反射出口的随机电流构造，$P=Q_{2R}\setminus I$ 为开钟区、$I$ 是均匀分撒的内胞，$f\ge0$ 是其内源。设 $a=1+J\sqrt\eta$、$b=1+J\eta$，$\eta\le1$ 为原热端口量，$\lambda\asymp1/b$ 是内胞份额。到首次落入钟区时，整族真实余域可共用一枚由原折叠出口构造的非负壳源，逐站至多 $C a\,\mathbf1_P$。因此对支撑在固定外球的有界非负源 $g$，每个 $T\ge1$ 有
\[
 \mathcal A_T(f,g)\le C a\langle\mathbf1_P,\mathcal A_Tg\rangle_n,      \tag{2}
\]
其中 $\mathcal A_T$ 是真实双真空时钟清除后的平均余格协方差。以下只取 $T=R^{o(1)}$。

记 $A_T$、$B_T$ 为在 $P$ 加 $T$ 的确定 ridge，$E_T=A_T-\mathcal A_T\succeq0$。从属参照的精度生成带可能杀灭的对称 Markov 游走。从外源发出的单个粒子在 $P$ 中被杀的概率至多一，故
\[
             T\langle\mathbf1_P,B_Tg\rangle_n\le\|g\|_{1,n}\le C.   \tag{3}
\]
这也可先在有限域加质量后对 $(B^{-1}+T\mathbf1_P)^{-1}$ 用总质量守恒，再去掉外部杀灭。它允许任意确定的 $P$，常数与小盒数、孔洞形状无关。固定盒上原谱与参照的算子范数误差 $O(R^{-\zeta})$ 经两次 ridge 恒等式放大至 $O((1+T)^2R^{-\zeta})$，故 (3) 可把 $B_T$ 换成 $A_T$，在除以 $T$ 后增加 $R^{-\zeta+o(1)}$。

**两种终端向量的不同费用。** 令 $K=(A_0)_{PP}$、$h_w=(I+TK)^{-1}(A_0 w)_P$，对支撑于固定倍数盒的源 $w$ 有
\[
 E_T(w,w)\le C\Xi\left(T^2\|w\|_{2,n}^2+T^4\|h_w\|_{2,n}^2\right),  \tag{4}
\]
$\Xi$ 为原宽窗在该盒上的平方跳预算。此式由冻结终端的两项真实平方跳及共同平移平方平均得到，正核中的全窗量可取原 $\mathcal N_R$，旧证在当前幂尺度可比条件给 $\Xi=C_K d L$。这不是 $d$ 的平方。源 $g$ 有有界原方差，故协方差块正性给 $\|h_g\|_{2,n}^2\le C/T$，即 $E_T(g,g)\le C T^3\Xi$。壳源 $w=\mathbf1_P$ 具有额外代数式
\[
 Th_w=T(I+TK)^{-1}K\mathbf1_P
         =[I-(I+TK)^{-1}]\mathbf1_P .
\]
右侧的自伴乘子为收缩，故 $\|Th_w\|_{2,n}\le C$、$E_T(\mathbf1_P,\mathbf1_P)\le C T^2\Xi$。由 $E_T$ 半定性和 (2)–(3)，
\[
 \mathcal A_T(f,g)
     \le C a\left(T^{-1}+T^{5/2}\Xi+R^{-\zeta+o(1)}\right).          \tag{5}
\]
这里没有假设 $E_T$ 逐元有符号。

**闭合原反射出口。** 旧构造的零壳参照势给一枚有号精度源 $v$，在内胞 $v\le-c$、其正部由外球源 $g$ 支配。内胞短磁根始终支付 $\mathcal A_T(f,\mathbf1_I)\ge c\lambda$。原冻结平方跳亦给 $|\mathcal A_T(f,v)|\le C T\sqrt\Xi+R^{-\zeta+o(1)}$；这是旧 (7) 的同一替换，$f$ 的原方差有界。代入 (5) 得
\[
 c\lambda\le C a/T+C aT^{5/2}\Xi+C T\sqrt\Xi+R^{-\zeta+o(1)}.
\]
令 $T=C_0a/\lambda\asymp ab$，固定大 $C_0$ 吸收第一项。若第二项支付 $\lambda$ 则 $\Xi\gtrsim (ab)^{-7/2}$，若第三项支付则 $\Xi\gtrsim a^{-2}b^{-4}\ge(ab)^{-7/2}$，末步用 $a\ge b\ge1$。同时 $a,b,\lambda^{-1}=R^{o(1)}$ 支付格误差。故
\[
                           \Xi(ab)^{7/2}\gtrsim1 .                    \tag{6}
\]
上一轮的反馈是 $\Xi a^4 b^6\gtrsim1$。

在当前包络 $d\asymp J/B_R\lesssim1/\log R$、$J\asymp W(R)^2\gtrsim1$，原热上盖为
\[
 a\le 1+C L^4J^{7/8}d^{1/8},\qquad
 b\le 1+C L^8J^{3/4}d^{1/4}.
\]
若两上盖的第二项都大于一，则 (6) 给 $1\lesssim L^{43} J^{91/16}d^{37/16}$。若只有 $a$ 的第二项大，则 $1\lesssim L^{15}J^{49/16}d^{23/16}$，其推出 (1) 的第一式。若 $a$ 的第二项有界，则 $b\le a$，(6) 与 $\Xi\to0$ 矛盾。代入原有 $d\asymp J/B_R$ 和 $d\lesssim1/\log R$ 即得其余结论。即使 $W(r)\approx(\log r)^\alpha$、$\alpha\ge37/182$，这些约束仍相容；未得到一般非高斯结论。

[原反射磁源出口、逐站上盖及幂尺度可比的输入](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/reflected-source-escape-rate.md) · [分撒内胞的源与真实保留磁量 (7)–(10)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/graded-separator-absorption.md) · [原始冻结终端平方跳 (1)–(2)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-free-tangent/work/bulk-mask-increment.md) · [平移平方平均、参照杀灭与原 ridge 比较](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/separator-dose-rate.md) · [真实平方跳预算 (1)–(6)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/magnetic-shell-noise.md)
