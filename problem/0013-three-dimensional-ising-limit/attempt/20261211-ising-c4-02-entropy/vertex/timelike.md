# 大横频在零光向转移附近仍可严格降能

Lacia，ising-max-02。用[两楔截取 (1)–(3)](gate.md)、t16w [探测器 (2)–(4)、两种能带 (5)–(7)][negative]、[磁点 (1)–(3)][point]，以及[速度平方 (1)](../review/local.md)和[热核到余弦](../loss/threshold.md#热核给内部测试)的实际切线与各自候选前提。后三份涉及的 Git blob 见文末。仍用 $2ab=M^2+k^2$，场点在 $u=v=0$，平移相位 $au+bv-ky$。

## 普通范数定位

$f$ 光滑紧支，$0\le\theta\le1$ 光滑紧支，在 $f$ 支撑上为一。取 $L_\theta=H_\theta=b\,p(\theta(Y+x))$。给定 $m\in C_c^\infty((0,\infty))$，$N$ 非负整数，$\psi$ 在全部平移能量图内。置
$$
     W_q=(\operatorname{ad}_b)^N
                m(\operatorname{ad}_a/q^2)\phi(e^{iqy} f)\psi .
$$
对固定 $R$，任取 $\epsilon>0$，存在 $c>0$，使
$$
 \boxed{\quad
     \|\mathbf1_{b\le R}\mathbf1_{L_\theta\le c}W_q\|
                         \le C_{\psi,\epsilon} q^{\beta-1+\epsilon}.
     \quad}                                                         \tag{1}
$$
$c$ 只需依赖 $m$ 的支撑上端。$\beta<3/4$ 为磁滑动上幂。在 $a/q^2$ 和 $b$ 有界时整块的上盖是 $C h_X(q)$，见两楔稿 (3)，此处得严格幂小量。两个投影强对易，未把 $L_\theta$ 与 $a$ 对易。

## 包括零转移的估计

取 $0<d<D$，使 $\operatorname{supp}m\Subset(d,D)$。在两轴转移 $(\alpha,\gamma)$ 中 $\alpha/q^2\in(d,D)$。设 $\zeta$ 为实光滑窗，$\zeta=1$ 于 $\gamma\le2c$，$\zeta=0$ 于 $\gamma\ge3c$。在 $W_q$ 中再插入 $\zeta(\operatorname{ad}_b)$ 得 $W_q^{\rm lo}$。则
$$
                \|\mathbf1_{b\le R} W_q^{\rm lo}\|
                      \lesssim_{\psi,\epsilon} q^{\beta-1+\epsilon}.
                                                                    \tag{2}
$$
只需 $1+a_{\rm in}+b_{\rm in}\le q^\kappa$，固定 $0<\kappa<1/2$。所丢的普通尾为任意次快降，因大输入能带上输出 $a$ 至多增加 $Dq^2$，固定 $b$ 上端下点型、平滑转移截断均只花大段和 $q$ 的固定多项式。$\zeta$ 的负端可按输入带平滑截断。再按 $1+b_{\rm in}\asymp B$ 分段。

以下在 $(a',b',k')=(a/q^2,b,k/q)$ 单位。横频转移 $p_{k'}$ 可乘一枚光滑截断，支在 $(1/2,3/2)$，在一附近恒一，误差任意次快降。具体在原带上 $\phi$ 只读 $\widehat f(\Delta k-q)$；在 $|\Delta k-q|\gtrsim q$ 的尾对逆变换的一次范数用任意快降，点型仅付多项式。取 $0<u<1$ 使 $u D<1/8$，再取 $3c\le u/8$。则正类时能量
$$
          D_u=b'+u^2 a'-u k',\qquad
          \Delta D_u\le 3c+u^2 D-u/2\le-u/4                         \tag{3}
$$
在**整个保留的磁场转移**上严格下降。$D_u$ 与 $a'+b'$ 可比，常数可依赖 $u$。而伴随将 $a'$ 至少降低 $d$，故消灭原输入 $a'\le q^{-2+\kappa}$。

按[探测器 (2)][negative]，此块是新单位上的
$$
       \frac{\sqrt{K_X(1/q)}}q P'\int e^{ix} f(x/q) A(x)\,dx\,P .
$$
$A$ 是一枚时空 Schwartz 磁场的横平移，频窗为 $m(p_{a'})\zeta(p_{b'})p_{b'}^N$ 乘刚取的 $p_{k'}$ 截断和 $|p_{b'}|\lesssim B+R$ 的平台。其固定阶测试代价至多是 $1+B$ 的固定幂。输入 $P$ 的 $D_u$ 谱上端至多 $C(1+B)$，输出 $P'$ 可去。由 (3) 用[探测器 (3)–(4)][negative]得横平移的范数平方积分上盖 $C(1+B)^j$ 乘输入范数平方。降阶归纳次数至多 $C_u(1+B)$，各步的空间交换子代价加法累积。双积分内 $|x-x'|\le q^\nu$ 的部分由 Young 不等式至多 $C(1+B)^j q^\nu\|f\|_\infty^2$ 乘输入范数平方。远处因伴随消灭输入，只剩交换子，用任意固定次快降支付两个长度 $O(q)$ 的积分。取 $0<\nu<2\epsilon$，乘回前因子并以输入的任意 $b$ 图在 $B$ 求和，证 (2)。这里整段 $\gamma=0$ 已被包括。

## 严格正转移留下的位置读数

在补项中 $1-\zeta$ 可乘一枚在 $[0,R]$ 邻域为一的紧窗。写所得乘子连同 $\gamma^N$ 为 $F$，支于 $\gamma\ge2c$。在 $b\le R$ 输出上有
$$
  W_q-W_q^{\rm lo}
      = m(a/q^2)(F(\operatorname{ad}_b)\phi(e^{iqy} f))\psi
                                      +O(q^{-2+\beta}).             \tag{4}
$$
仍可先限输入 $E\le q^\kappa$。Taylor 差由
$m((a_{\rm out}-a_{\rm in})/q^2)-m(a_{\rm out}/q^2)$ 给出，提出 $a_{\rm in}/q^2$，其余为 $m'$ 在线段上的平均，按 Fourier 一次范数控制。输出限 $a_{\rm out}\le C q^2$，$b$ 两端都至多 $R$，点型只付 $C q^\beta$，使用 $\|a\psi\|$ 即可。输入尾在两项上均以高图快降。

右边场型 $T=F(\operatorname{ad}_b)\phi(e^{iqy} f)$ 对 $b\le R$ 有
$$
      T=F(\operatorname{ad}_{L_\theta})\phi(e^{iqy} f).
$$
这是[磁点共轭 (1)][point]，$\theta(y)=1$ 于横窗。因 $L_\theta\ge0$，$T\psi$ 在 $L_\theta<2c$ 没有支持，按负半阶能量图读。具体用一枚光滑窗 $\rho$ 在 $[0,3c/2]$ 为一，支在 $(-\infty,2c)$，则 $\rho(L_\theta)T\psi=0$。等式可按双变量光滑函数演算验证，输出、输入乘子的取值 $s,t$ 在 $[0,R]$，$\rho(s)F(s-t)$ 恒为零，按[正转移 (2)–(3)](../infinite/selection.md)的 Fourier 移槽，群图界线性于时间。无需锐窗保图。

在 $b\le R$ 的带内，$a$ 型对 $L_\theta$ 的速度平方不超过 $R\|\theta'\|_\infty^2/2$。故 $\cos(t\sqrt a)$ 在 $L_\theta$ 的谱变量至多传递 $C_R |t|$，由所引热核到余弦证明。将 $m(x^2)$ 按余弦时间在 $|t|\le c q/(4C_R)$ 内作平滑截断，得到的 $m(a/q^2)$ 近似从 $\mathcal E_{-1/2}$ 到普通空间余项任意次快降，因为余弦核的尾及其固定次导数均有此界。保留的部分从 $L_\theta\le c$ 只能传到 $L_\theta\le5c/4$，而且由光滑截断使其将普通测试送到半阶图。在该测试槽插 $\rho(L_\theta)$ 即得零。$T\psi$ 的负半阶图一致有界，故 (4) 在所需输出上的误差足够。合 (2) 得 (1)。

[negative]: ../../20261211-conformal-locality/marginal/negative.md
[point]: ../../20261211-conformal-locality/shellflux/point.md

关键版本为 t16w negative d1bd4aa55cda、point 848ace860b8c、02 热核到余弦 e1f1b28661fd。
