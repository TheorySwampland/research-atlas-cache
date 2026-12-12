# 高斯重权下的跳核余项和负谱泄漏

采用 t16y [小片与传播 (1)–(3)][spread]、[实幂截断 (2)–(4)][cut]，本端[跳率 (1)][rate]、[位置乘法 (3)][axis]和[高斯重权 (2)–(3)](source-shift.md)及其候选输入。以下**不使用**高斯重权的能量微分公式。取统一严格自由壁臂幂 $1<p_*<3/2$，
$$
           \delta=2p_*/3\in(2/3,1),\qquad \tau=1-\delta .
$$
这里 $a\ge1$，$\mathfrak h$、$K_{\rm m}$、$\mathscr I$、$\mathscr N$ 沿用高斯重权稿，$w(y)=(1+|y|^2)^{1/2}$。

## 距离平方

对 $wF\in\operatorname{Dom}\sqrt{K_{\rm m}}$ 的任意复标记向量，记
$$
    H(F)=\|F\|^2+\sum_i\|y_i F\|^2,\qquad
    D_0(F)=\mathfrak h(F)+\sum_i\mathfrak h(y_i F).
$$
有
$$
 \boxed{\quad
    E_\pi\iint |y-z|^2 k(y,z)|F_y F_z|\,M_2(dy) M_2(dz)
                    \le C a^\tau[H(F)+a^{-1}D_0(F)] .
       \quad}                                                      \tag{1}
$$
因此 $\mathscr I$ 绝对可积，且用 $a=1$ 在 $wF$ 的型范数下连续。连续性可由非负核的双线性上盖看出，对两个归一输入 $F,G$ 将 (1) 用于 $|w F|+|w G|$ 除以 $w$，取模在联合型连续有界是由跳型和记录型的绝对值不等式、势项不变得到的。

令 $l=a^{-1}$。由[位置乘法][axis]，$H(F)+l D_0(F)$ 控制 $\mathcal N_l(wF)^2=\|wF\|^2+l\mathfrak h(wF)$，把 $wF$ 展开成 $w^{-1}F+\sum_i(y_i/w)y_i F$ 即可；反向同理。对 $|y-z|\le l$ 用 $2|F_y F_z|\le |F_y|^2+|F_z|^2$，按[跳率 (1)][rate]二幂求和，仅付 $C l\mathcal N_l(F)^2$。对 $l\le d\le1$ 的各距离档 $d\le|y-z|<2d$，用[传播稿 (2)][spread]，费用至多 $C d(d/l)^\tau\mathcal N_l(F)^2$。

当 $d\ge1$，若两半径均大于 $d/8$，对两槽各除以 $w$，在该档费用至多 $C a^\tau d^{-1+\tau}\mathcal N_l(wF)^2$。若较小半径在 $b$ 档，$1\le b\le d/8$，最内取一，另一半径与 $d$ 可比。先以 $C/(bd)$ 支付两份 $w$ 倒数，再用[传播稿 (3)][spread]在小半径端取 $b$ 的固定倍，代价至多
$$
      C d(d/l)^\tau (b/d)^{1-\tau}(bd)^{-1}\mathcal N_l(wF)^2
              = C a^\tau d^{2\tau-1}b^{-\tau}\mathcal N_l(wF)^2 .
$$
只在 $d$ 足够大时用此式，余档直接用原来的 (2)。因 $0<\tau<1/3$，两份二幂和均有界。此证未在型内乘尖锐位置截断。

## 靠近物理谱锥

设 $F=DV_{a,t}$ 为[高斯重权稿](source-shift.md)的磁热流梯度。取 $1\le t\le2$，有
$$
 \boxed{\qquad
       \mathscr N\le C a^\tau H(F)+ C_N a^{-N}
                              \qquad (N<\infty) .
        \qquad}                                                     \tag{2}
$$
对标记水平平移，记 $p=|\mathbf P|$，它与 $K_{\rm m}$ 强对易。在 $p\le 8a$ 段，按一元指数的中值定理，
$$
       (P-K_{\rm m})_+
       \le(p-K_{\rm m})_+\le e^8 a\, B_+,\qquad
             B=e^{-K_{\rm m}/a}-e^{-p/a} .
$$
此处 $B$ 只表示本节的有界自伴算子。$F$ 属于梯度闭像，故 $B_+F=0$。

取 $\epsilon=a^{-\delta}$，$j(x)=\sqrt{x_+}\,\chi(x/\epsilon)$，$\chi$ 为在一以下为零、二以上为一的光滑截断。对标记位置有
$$
                  \|[y,j(B)]F\|\le C\sqrt\epsilon\,H(F)^{1/2}.
                                                                    \tag{3}
$$
核对所用小量。由[传播稿 (1)][spread]及 $e^{-p/a}$ 的 Lipschitz 界，在位置图范数上有
$$
 \|[y,B]G\|\le C a^{-\delta}\|G\|^\delta
                           (\|G\|+\|yG\|)^{1-\delta}.
$$
沿有界算子的酉群积分，如[实幂截断 (2)–(3)][cut]，得
$$
   \|[y,e^{iuB}]F\|\le C |u|\epsilon(1+|u|\epsilon)^{1/\delta-1}
                                                   H(F)^{1/2}.
$$
在 $x\asymp d$ 的光滑分割上 $j$ 是 $\sqrt d$ 乘紧支光滑模板，缩为 $x/d$ 后各阶共同有界。仅有 $c\epsilon\le d\le 2$，用 Fourier 积分每档为 $C\epsilon d^{-1/2} H(F)^{1/2}$，求和得 (3)。$\epsilon$ 不小时可直接用 $0\le B_+\le1$。由于 $j(B)F=0$ 且 $\sup|\sqrt{x_+}-j(x)|\le C\sqrt\epsilon$，故
$$
                  \|B_+^{1/2}y F\|^2\le C\epsilon H(F).
$$
这给 (2) 的低段。$p>8a$ 段只付 $p$，此时 $|X|\ge p/2$。由[高斯重权 (3) 后](source-shift.md#用普通虚移给出图)的两方向正负指数，$\|e^{\eta\cdot X}y F\|$ 有关于 $a$ 的多项式上盖，所以高段代价比任意给定负幂更小，证 (2)。没有把全标记热流当作有谱锥的物理热流。

[spread]: ../../../20261211-scale-rigidity/sphere/spread.md
[cut]: ../../../20261211-scale-rigidity/sphere/cutoff.md
[rate]: ../../harnack/rotation/rate.md
[axis]: ../../harnack/rotation/axis.md
