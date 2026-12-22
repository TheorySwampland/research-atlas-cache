# 带号弦差上盖所迫出的原四点窗口

令 $K=\frac12\log 2\,\log(3/2)$、$E(N)=-\sum_{n=2}^N(\log n)c_n/n$、$W(r)=r^{3/2}q(\lfloor r\rfloor)$，其中 $q$ 是三维最近邻零场临界无限自由态的轴向两点。用仓内的原格电流、谱参照及磁热比较，可得

$$
 \limsup_{N\to\infty}\frac{E(N)}{K\log\log N}<\frac{89}{390}
 \quad\Longrightarrow\quad p_*<\frac32 .                            \tag{B1}
$$

这里 $p_*=\liminf[-\log q(n)]/\log n$。严格分支给方差归一原磁场的非高斯子列。更具体地，若 $p_*=3/2$ 且 $E(N)\le C\log\log N$ 于全尾成立，则在**每一个**充分大的指定截止 $R$，

$$
 W(R)\ge c\,(\log R)^{89/390}(\log\log R)^{-5}.                     \tag{B2}
$$

下证用的是带号部分和的单侧上盖。选出的四点检查窗位于 $\log R$ 以前长 $O(\log R/\log\log R)$ 的一段。已有 $1/4$ 的原格振幅下盖采用每个 $[\sqrt R,R^2]$ 上一致的最大最小比。本证明另选短一些的区间，只需这些区间自身有一致比值。各处的原格电流及谱结论均沿用所引研究稿的证明状态。[严格幂分支的四源证明](../20261205-four-source-bubble/four-point.md) · [幂窗可比时的原格界 (9)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/surviving-clock-magnetic-noise.md)

## 从指定截止向左选择区间

沿用前稿的正轴转移 $Q$、三角核 $k$ 及面积 $K$，令 $d=\log 3$、$f(t)=\log Q(e^t)$、$H(t)=K^{-1}\int_0^d k(u)[f(t+u)+\frac32(t+u)]\,du$。逐格积分的误差绝对可和，又有 $K H''(t)=(1-\theta)f(t)+\theta f(t+d)-f(t+\log 2)$。故全实数尾部有

$$
 H(t)-tH'(t)=K^{-1}E(\lfloor e^t\rfloor)+O(1),\qquad
 H(t)-C\le\log W(e^t)\le H(t-d)+C .                                \tag{B3}
$$

后两侧利用 $Q$ 非增及 $|Q'(s)|/Q(s)=O((1+\log s)/s)$ 处理取整。端点情形 $p_*=3/2$ 给 $\limsup H(t)/t=0$。若 $E(\lfloor e^t\rfloor)/K\le b\log t+C$，则由 $-(H/t)'=(H-tH')/t^2$ 积到实现上极限的一列，得 $H(t)\le b(\log t+1)+C$。因此某个固定 $M>0$ 满足 $W(r)\le C(\log r)^M$。临界反射下盖 $1\le Crq(r)\sum_{j\le Cr}(j+2)q(j)$ 给 $W(r)\ge c(\log r)^{-M}$，因为后一个和至多 $C\sqrt r(\log r)^M$。从而 $|H(t)|\le C\log t$，且 (B3) 给 $H'(t)\ge-C(\log t)/t$。这几步允许 $E$ 有任意大小的负向偏离。[三角核及分格误差](endpoint-cost.md) · [Duminil-Copin–Panis，定理 1.3](https://arxiv.org/html/2404.05700v2#S1.SS1) · [反射下盖的轴向壳求和](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/marginal-shell-scale.md)

固定大整数 $R$，置 $T=\log R$、$L=\log T$。在 $[T-2T/L,T-T/L]$ 上，上述导数下盖使 $H$ 的向下变差不超过常数。两端高度之差至多 $CL$，故总变差至多 $C'L$。均分为 $\lceil L\rceil$ 个闭区间，每段长度 $\asymp T/L^2$，至少半数的总变差不超过 $2C'$。任选这样一段，将两端各削去固定长度 $d+2$。由 (B3)，其上全部 $\log W(e^s)$ 的最大最小差至多一个固定常数。记该段中心为 $\log r_0$，取 $B\asymp T/L^2$，使 $[\log r_0-8B,\log r_0+8B]$ 包含于削过的区间。所取比例固定，比较常数对 $R$、区间及中心均一致。于是

$$
 W(r)\asymp W(r_0)\quad (|\log(r/r_0)|\le8B),\qquad
 W(R)\ge c W(r_0).                                                    \tag{B4}
$$

末式是把 $H'\ge-CL/T$ 从该段中心前移固定距离的一点积至 $T$，再用 (B3) 的两侧。若一列 $T$ 另满足 $H(T)\ge\lambda\log T$，同一变差论证可放在前方 $[T+T/L,T+2T/L]$，其全部良段还保持 $\log W\ge\lambda\log T-O(1)$。此前振幅低谷不影响这一选取。

## 同一段上的真实磁化四点

置 $u_r=\sum_{Q_r}G$、$h_r=u_r/r^3$、$J_r=u_r^2/r^3$、$\mathcal B_r=\sum_{Q_r}G^2$，其中 $Q_r=[-r,r]^3\cap\mathbb Z^3$。$d_r^\square$ 表足够宽的一枚固定比例立方磁窗 $Y$ 的 $-\kappa_4(Y)/\mathop{\rm Var}(Y)^2$。改变任意预定固定的窗宽只改统一常数。下文任何内部半径都可取整。全局的双侧对数幂粗界与 MMS 壳比较给

$$
 r^{3/2}(\log r)^{-C}\lesssim u_r\lesssim r^{3/2}(\log r)^C,\qquad
 \mathcal B_r\lesssim(\log r)^C .
$$

在 $|\log(r/r_0)|\le 6B$ 上有 $u_r\asymp r^{3/2}W(r_0)$、$h_r\asymp q(r)$、$J_r\asymp W(r_0)^2$。上界逐壳相加，早于 $r_0e^{-8B}$ 的部分仅花 $T^C e^{-cB}$ 的相对费用。下界只需固定比例壳。相同计算给 $\sum_{Q_{Cr}}G^{3/2}\lesssim r^3 h_r^{3/2}$ 和 $\sum_{j\le Cr}(j+2)q(j)\lesssim \sqrt r\, W(r_0)$。原格谱的全角相对误差与 $G\succeq c C_*$ 可用在这里，$C_*$ 是原零横动量磁谱给出的同格参照。其低频阶 $|k|^{-3/2+o(1)}$ 严格高于角向误差 $O(|k|^{-1})$。[原谱与格磁量比较](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md)

在 $|\log(l/r_0)|\le B$ 的全部整数上，一致有

$$
 d_l^\square\le D_T=C L^4/T .                                        \tag{B5}
$$

写明原电流局部投影所得的速率。对每个这样的 $l$，用 $H_0=B$ 作原近宏观区间的对数半宽，它的四倍扩区仍在 (B4) 内。仓内原证明 (10) 中的历史量 $M_l$ 只用 $\mathcal B_{l^4}$、$\log\log l$ 及 $[\sqrt l/4,4l^4]$ 上的 $|\log W|$，本处 $M_l\le C L$。取 $n=\lfloor T/L^4\rfloor$ 个二幂等级为一实块，$n(1+M_l)=o(H_0)$、$M_l=o(H_0)$、$H_0=o(\log l)$。全部实块及空隙所需宽度至多 $C n[1+M_l]$。固定几何下，(B4) 在整片局部区间给这些块的 $J$ 比一致的上下界。[原根的有序访问与给定区间的投影 (6)–(11)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/ordered-shell-magnetic-charge.md)

具体地，原一访、二访与外部已开钟的比较给该稿 (6) 的 $n^{-k/2}$ 壳权，$k$ 是所测连续块数。同根四标的 (8) 同时给内窗站数的二矩。按首次达标层交换平衡荷与真实访问站，每张距锚 $t$ 的倍径壳合计至多 $C u_l\min\{1,(t/l)^\eta\}/n$，其中 $0<\eta<1/2$ 固定。在 $l e^{-H_0}\le t\le C2^j l$ 的各层相加，至多 $C(1+j)u_l/n$。局部投影的几何权 $a_j\le C2^{-j/2}$ 给总费用 $C/n$。该稿在总窗正规假设下推得的 (9) 不单独用于本处。对于早于 $c l e^{-H_0}$ 的站荷，真实三访费用为 $C u_{c l e^{-H_0}}\mathcal B_{Cl}/u_l\le CT^C e^{-3H_0/2}$。对于 $s_j=2^j l\ge c' l e^{H_0}$ 的远投影，(11) 的原格零延拓费用至多

$$
 C\sum_{s_j\ge c'l e^{H_0}}
          [q(c s_j)/h_l]^2\mathcal B_{C s_j}
       \le C T^C \sum_{s_j\ge c'l e^{H_0}}(l/s_j)^{5/2}
       \le C T^C e^{-2H_0}.
$$

最后两个不等式用全局对数幂包络，$\log s_j=\log l+\log(s_j/l)$，余下的对数幂可由 $(s_j/l)^{1/2}$ 支付。局部磁势及三腿 $3/2$ 范数中早于外缘缓冲的尾项同样由 $T^Ce^{-cH_0}$ 控制。故总上盖为 $C/n+CT^Ce^{-cH_0}$，得到 (B5)。这项估计针对每枚选出的原格区间与区间内的所有固定倍宽窗。

同一段另给磁谱的宏距跳率下盖。记 $\Psi=1/F$，$F$ 为给出 $C_*=F(\mathcal L)$ 的 Stieltjes 函数，$\mathcal L$ 是格 Laplacian。对任一列上述中心 $l$ 和每个固定 $z>0$，$l/\sqrt z$ 最终在同一受保护区间中。$F(l^{-2})\asymp u_l$ 和 (B4) 使 $u_l\Psi(z/l^2)$ 的全部极限值介于 $c z^{3/4}$ 与 $C z^{3/4}$ 之间，两常数对 $z$ 也统一。若无一固定紧谱带可在全部这些中心保住固定正权，逐步扩大谱带取反例列，令完全 Bernstein 表示的缩放测度以 $(1+\lambda)^{-1}$ 作紧化。只在零、无穷保权的极限给仿射函数，违反上述全正轴界。于是从属格精度 $u_l\Psi(\mathcal L)$ 在 $l\le|x|_\infty\le5l$ 的非对角项至多为 $-c/l^3$。六面折叠出口的总预算 $A_0$ 由前述轴和给 $A_0\le C(1+J_l)$。作为独立的较短检验，该稿 (6a) 直接得 $d_l^\square\ge c(1+J_l)^{-20}$。与 (B5) 已经给 $W(r_0)\gtrsim (T/L^4)^{1/40}$。[同格质量带与格跳](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/separator-dose-rate.md) · [给定谱带的实际分胞出口 (6a)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/graded-separator-absorption.md)

## 融合热键和同温有限区间

以下取 $l$ 在 $r_0$ 的任意预定对数幂倍率内，写 $J=J_{r_0}$。取充分大的固定 $m$，令 $s_l=l/T^m$。在这个尺度用 $\eta_l$ 记原近邻键热导 $\partial_{J_e}G(a,b)$ 除以两种跨配对磁腿积之和的上确界，距离范围由 $s_l/2$ 到固定倍 $l$。以 $X_T$ 上盖原格清除中任意确定测试所需的归一磁势平方跳率。则有

$$
 \eta_l\le C L^8(D_T/J)^{1/4},\qquad X_T=C L D_T,\qquad
 A=1+J\sqrt{\eta_l},\quad I=1+J\eta_l .                             \tag{B6}
$$

先核热键。令 $p_b$ 为固定原键的自旋积与宽盒磁化平方的协方差除以 $u_b^2$ 所得的量。它满足 $c/\mathcal B_b\le p_b\le C(d_{Cb}^\square/J_b)^{1/4}$，由原首次命中的四次方界。固定几何的三组分离端点热导除以 $q(b)^2$ 至多 $C p_{Cb}\log^6(2+1/p_{Cb})$。该点态估计的反射差分只需固定倍率二点可比以及六维截断阶数 $O(\log(2+1/p_{Cb}))=O(L)$。在 $c s_l\le b\le Cl$，(B4) 提供了该可比性与 $J_b\asymp J$，(B5) 同时上盖 $d_{Cb}^\square$。两端距不齐时在 Gram 向量间插 $O(L)$ 枚固定倍率中继点，对距离作三角不等式再平方。这给 (B6) 首式。为核平方跳，半径 $v\ge l/T^m$ 的倍径壳各付 $C(J_v/J_l)\sqrt{d_l^\square d_{Cv}^\square}\le C D_T$，共 $O(L)$ 壳。更近的端点一次用 $G^{3/2}$ 近壳行和，费用至多 $C\sqrt{d_l^\square}[T^{-3m/4}+T^C e^{-cB}]$。$m$ 预先取大故得所述 $X_T$，同样适用于该窗的所有固定平移。[原热键的一、四次方比较](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/thermal-shell-separation.md) · [融合点值及两段出口 (5)–(8)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/reflected-source-escape-rate.md) · [平方跳率的近端求和 (3)–(6)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/magnetic-shell-noise.md)

同一 $\eta_l$ 用在六面折叠、均匀选面位的原自由出口。其近项行列质量由 $I$ 支付，远项逐位移密度由 $CA/l^3$ 支付。在距镜深度 $j\ge s_l$ 的和中使用 $q(cj)\lesssim W(r_0)j^{-3/2}$，两种原端口上盖取小给 $\sum j^{-3/2}\min(j/l,\eta_l)\lesssim l^{-1/2}\sqrt{\eta_l}$。深度 $j<s_l$ 先用同一局部包络求裸权，低于 $l e^{-B}$ 的部分改用全局对数幂，所得额外密度至多 $Cl^{-3}[J T^{-m/2}+T^C e^{-cB}]$。近根裸核的行和至多 $C J u_{C s_l}/u_l=O(J T^{-3m/2})$。取 $m$ 大于全局对数包络所需的固定倍数，第一项可并入 $A$，第二项为 $o((1+J)^{-1})$。因此按磁量 $\lambda=u_\ell/u_l\asymp I^{-1}$ 布置的分离内胞给小于 $1/2$ 的近项收缩，首次落入强钟区的确定源逐站至多 $CA$。这里同一张实际删域中的 Simon–Lieb 首出可以反复使用。真实留胞的源加真空根在有限弱钟后保住 $c/I$ 的磁权。前段谱带下盖使远势扫回的有号源在内胞有固定负下盖，原格与参照在这些盒上的初始误差只花负空间幂乘固定对数幂。[有限弱胞、原留胞质量及有号端 (2)–(6)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/ordered-magnetic-shell-passage.md)

最后在中心 $l=\lfloor r_0\rfloor$ 使用实际强钟行和估计。设无量纲终剂量 $\tau\ge I$，$r$ 取 $u_r\asymp u_l/\tau$。上文各量及选用的 $\tau$ 至多为固定的 $T$ 幂，故 $r/l\asymp\tau^{-2/3}$。保护盒使用 $L_1=\tau^{2/11},L_2=\tau^{6/11}$，于是 $L_2r/l=O(\tau^{-4/33})$。在 $r,L_1r,L_2r,\ell,l$ 的所有固定倍尺度，(B4)–(B6) 同时成立。逐胞源读数给强区首出后的一阶行和上盖和两端比较

$$
 m_\tau\le C[\tau^{-1}+\sqrt{\tau^{8/11}X_T}+\tau^{19/11}X_T],
 \qquad c/I\le C[A m_\tau+\tau\sqrt{X_T}]+O(l^{-\zeta}).            \tag{B7}
$$

给出局部使用原证明 (2)–(6) 的误差核对。母盒的实际行和 $F_x$ 在保护盒内相对变化 $O(L_1r/l)$，所需切向磁腿和为 $O(l^{1/2}W(r_0))$，低于 $l e^{-B}$ 的部分有空间因子 $e^{-cB}$。强钟区内一枚近端的参照杀死地址逃费为 $C L_1^{-3/2}$，用 $u_r\Psi((L_1r)^{-2})$ 即得。两真实端的保护钟替换项是 $C L_2^{9/2}X_T$，因为局部剂量 $u_{L_2r}/u_r\asymp L_2^{3/2}$ 且 (B6) 对该保护盒也成立。真实源加真空根走出保护盒的六镜费用是 $C L_1^3 L_2^{-3/2}$，只读 $q(cL_2r)$。其余为原强区边缘体积的 $\tau^{-1/2}+L_1r/l+I(L_1r/l)^3$。这些就是强钟自项的全部费用，故 $\tau E(b,b)\le C[\tau^{-3/11}+\tau^{27/11}X_T]+O(l^{-\zeta})$，此处 $E(b,b)$ 指该稿相对钟率向量 $b$ 的预解误差二次型。在同一张图对 $E(b,1)$ 作 Cauchy–Schwarz 并用 $E(1,1)\le C\tau^2X_T$，得到 (B7) 第一式。第二式用刚才的留胞正量和有号远端平方误差。如此使用的 $\mathcal B_l$ 仅为热键截断提供对数幂上盖。$J_l/\mathcal B_l$ 同实际 $d_l^\square$ 的双侧比较并非本步的输入。[两处近磁端的实际强钟行和 (2)–(6)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/magnetic-exit-scale-balance.md)

若下式 (B8) 的左侧沿一列趋零，先抽取 $AI$ 有界或 $AI\to\infty$ 的子列。有界时取 $\tau=L\to\infty$，于是 $A/\tau\to0$，而每个固定 $m'>0$ 都有 $X_T\tau^{m'}\to0$，与 (B7) 的 $c/I$ 冲突。无界时取 $\tau=C_0AI$，$C_0$ 为充分大的固定常数，故 $L_1,L_2$ 均趋于无穷且 $L_2r=o(l)$。保护盒可按原证明取整。若 $X_T\tau^{30/11}$ 和 $X_T A^2 I^4$ 同时趋零，(B7) 乘 $I$ 后的 $AI/\tau$ 可由 $C_0$ 吸收，其余各项趋零，同样矛盾。因此一致有

$$
 X_T\max\{(AI)^{30/11},\,A^2 I^4\}\ge c .                           \tag{B8}
$$

把 (B5)–(B6) 代回，写 $w=W(r_0)$，有

$$
 X_T\lesssim L^5/T,\quad
 A\lesssim1+L^{9/2} T^{-1/8}w^{7/4},\qquad
 I\lesssim1+L^9 T^{-1/4}w^{3/2}.
$$

检验 $w\le T^{89/390}L^{-5}$。在右端全部换上此上界时，两括号的非恒定项都随 $T$ 的正幂增长，故可吸收常数一。第一项 $X_T(AI)^{30/11}$ 的 $T$ 幂为零，$L$ 幂为 $5+(30/11)(27/2-65/4)=-5/2$。第二项 $X_T A^2 I^4$ 的 $T$ 幂是 $19(89/390)/2-9/4<0$。两者都趋零，违反 (B8)。故每张良段中心有 $W(r_0)>T^{89/390}L^{-5}$。由 (B4) 达到指定原截止，证得 (B2)。

在 (B1) 的前件下，取严格介于该上极限与 $89/390$ 之间的 $b$。若 $p_*=3/2$，(B3) 给 $W(R)\le C(\log R)^b$，与 (B2) 冲突。$p_*>3/2$ 已由临界反射预算排除。更精细地，只要 $E(N)/K\le(89/390)\log\log N-b_1\log\log\log N+O(1)$ 于全尾成立且 $b_1>5$，也有同一结论，因为 $T\int_T^\infty\log\log s\,ds/s^2=\log\log T+O(1/\log T)$。原临界态的 $E(N)$ 是否满足其中之一仍待证明。若要接用旧稿的 $1/4$，还需要固定端点在半径 $O(\sqrt l)$ 内保有至少常倍历史平方泡的磁势。这里 (B4) 的左端 $l e^{-O(T/L^2)}$ 远大于 $\sqrt l$，(B5) 只估各壳上荷的总和。两项在空间位置和量词上皆有差距。

## 原截止上的有限区间检验

(B2) 也对相隔许多尺度的正、负贡献给出一个有限区间结论。假设 $p_*=3/2$ 且 $g=\limsup E(N)/(K\log\log N)<\infty$，置 $a=89/390$、$F(t)=E(\lfloor e^t\rfloor)$。对于每个固定 $\lambda>1$，

$$
 \liminf_{T\to\infty}
 \frac{\lambda T}{(\lambda-1)K\log T}
       \int_T^{\lambda T} F(s)\,\frac{ds}{s^2}
       \ \ge\ \frac{\lambda a-g}{\lambda-1}.                         \tag{B9}
$$

证明只需 $U(T)=T\int_T^\infty F(s)ds/s^2$。端点恒等式给 $U(T)=C+KH(T)+o(1)$，把 (B2) 在三角平均的全段中代入即得 $U(T)\ge K[a\log T-5\log\log T]-O(1)$。从 $g$ 的定义积分得 $\limsup U(T)/(K\log T)\le g$。左侧积分在除以 $K\log T$ 前恰为 $[\lambda U(T)-U(\lambda T)]/(\lambda-1)$，所以两个截止间所有负贡献都已保留。[整数带号端点等式 (3)](signed-endpoint.md)

特别地，取 $\lambda>g/a$ 以及 $0<h<(\lambda a-g)/(\lambda-1)$。每个充分大的 $N$ 在 $N\le n\le N^\lambda$ 都有一批 $E(n)\ge h K\log\log N$ 的整数，其 $1/n$ 权重之和至少为 $c\log N$。因为 $F(s)/(K\log T)$ 在这些区间的一致上盖为 $g+o(1)$，(B9) 迫使超阈值集合占正的 $ds/T$ 份额，取整只损失两个端格。因而即使 $g$ 较大，只要有同样宽的幂窗违背这项带号平均的下界，也能排除端点。

同一假设还迫使实际立方平方泡在每个大截止满足

$$
 \mathcal B_R\ge c(\log R)^{284/195}(\log\log R)^{-10}.               \tag{B10}
$$

在 $\sqrt R\le j\le R$ 的各层用 MMS 给出的 $G(z)\ge q(3j)$，再对 $c j^2 q(3j)^2$ 求和，(B2) 给指数 $1+2a=284/195$。因此在端点，若 $\liminf\log\mathcal B_R/\log\log R<284/195$，必有 $\limsup E(N)/\log\log N=+\infty$。这也给一个容许任意有限 $g$ 的排端点条件，只需再有一列实际平方泡低于该幂次。若实际 $\mathcal B_R=(\log R)^{1+o(1)}$，MMS 及下指数的定义已给 $p_*=3/2$。此时上面的无界正向偏离与按泡平均的 $\limsup\mathcal M(\log R)/\log\log R\le0$ 同时成立。[原轴与立方平方泡、带号平均 (3)、(5)、(7)](signed-bubble.md)
