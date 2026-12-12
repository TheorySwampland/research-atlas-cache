# 角谱尾中有限质量与逸散质量的分离

本页采用不变概率、[主端的单侧二次剖面 (1)–(3)](../global/quadrant.md)与 [06 的质量和自旋联合极限 (1)](../../20261211-c4-06-exterior-response/scalar/spin.md)。这些稿件及上游均为候选。以下将两者合用，标出[探测器问题](detector.md)在无质量截断时须排除的额外项。

令 $\rho_\omega$ 为内部位置共同交换表示中的标量概率，底测度为 $d\pi(\omega)$。以 $\rho_\omega$ 的原子质量
$w(\omega,x)=\rho_\omega(\{x\})$ 定义
$$
 t(\omega,x)=\sqrt{1/w(\omega,x)-1}\quad(w>0),\qquad
 t(\omega,x)=\infty\quad(w=0).
$$
沿用 $Y=\kappa Z_1/2,\ D=(1+M^2)^{1/2},\ A=2MS/(1+M^2)$，$S$ 是[换轴](../global/vector.md)的静止自旋乘子。$G(g)=\int g(x)\mu(dx)$，$Z$ 在 $\Lambda=\sqrt\kappa>0$ 上定义。把 $\mathbb R^\times$ 上的联合正测度写成
$$
    d\zeta(\omega,x)=\|Z(\omega)\|^2\,\rho_\omega(dx)d\pi(\omega).
$$
这里的 $\|\cdot\|$ 可含重数纤维。$Z$ 的长度尾和 $\mu\{|x|>s\}\le\min(1,\kappa/s^2)$ 使 $|x|>s>0$ 上的总量有限。

## 联合尾

对任何连续 $\psi$ 在 $[0,\infty]$ 上和任何 $F\in C_c(\mathbb R^\times)$，有
$$
 \boxed{\displaystyle
 \lim_{v\to\infty}v\langle DY,\psi(M)F(A/v) DY\rangle
                 =\int\psi(t(\omega,x))F(-x)\,d\zeta(\omega,x).}     \tag{1}
$$
普通 Hilbert 内积中去掉 $D$ 时，右边乘 $w$。证明为将[主端二次剖面](../global/quadrant.md)的 $f=y^2/2$ 取代 $y^2$。截断到 $|y|/v$ 的离零紧环时，按[缩放](../global/sign.md)所用的酉换元，额外插入的 $\psi(M)$ 变成 $\psi(M/v)$。用 06 的联合极限即可。剖面两端截断误差在 $F(A/v)$ 支撑上按主端二次剖面稿第二节统一小，额外只乘 $\|\psi\|_\infty$。限制 $x$ 在 $F(-x)$ 支撑后，该稿 (3) 中的 $B_f$ 在膨胀空间趋于 $Z$，故右边也是 (1)。普通范数式用 $\psi/(1+M^2)$，即乘 $w$。

有一个有限正测度 $\sigma$ 在 $[0,\infty]$ 上，使
$$
     (t,x)_*\zeta=\sigma(dt)\,\frac{dx}{x^2},
           \qquad \sigma([0,\infty])=B/\pi,\qquad \sigma(\{0\})=0 .  \tag{2}
$$
确实伸缩按相同比例放大位置概率的自变量，保原子质量 $w$ 及 $t$，且 $Z$ 保持长度次数 $-1/2$。可先以两个条件独立取样的重叠及其高次版本实现 $w$ 的多项式，再一致逼近 $\psi(t)$，从而无须指定底空间逐点的伸缩实现。于是每个非负 $\psi$ 给 $x$ 上次数 $-1$ 的测度。横反射使两侧系数相等，$\sigma$ 可取为限制到 $x>1$ 后的 $t$ 边际。总量由 $B=\Re\langle Z,\nu(1)Z\rangle$ 及 $\int(1-\cos x)dx/x^2=\pi$。$t=0$ 要求 $w=1$，概率的零质心使 $x=0$，不在当前读数内。

## 临界半阶增量

若 $L\to\infty$，由 (1) 和[有号稿 (1)](../wave/signed.md)的整个角尾上界，
$$
 \begin{aligned}
 L\langle DY,\psi(M)\mathbf1_{|A|>L}DY\rangle
                     &\longrightarrow 2\int\psi\,d\sigma ,\\
 L\langle DY,\psi(M)(2-2\cos(A/L))DY\rangle
                     &\longrightarrow 2\pi\int\psi\,d\sigma .        \tag{3}
 \end{aligned}
$$
第一式先截 $|A|/L<T$，所余 $O(T^{-1})$，有限端点无原子。第二式再截 $|A|/L>\epsilon$，小端用 $A^2/L^2$ 与同一角尾上盖，费用 $O(\epsilon+L^{-1})$。这也允许将相位 $A/L$ 换为 $\mathscr R(1+1/L)\mathscr R(1)$ 的实际相位，即
$$
              A\int_0^{1/L}\frac{1+M^2}{(1+s)^2+M^2}\,ds ,
$$
因其与 $A/L$ 之比一致为 $1+O(1/L)$，紧环上误差趋零。由 $D,A$ 与 $M$ 对易，(3) 的各个 $\psi$ 可用连续逼近换成边界 $\sigma$ 零测的质量段。

故在 $Z$ 所见的 $\rho_\omega$ 上，有限正质量部分正好读出全部条件原子，**质量趋于无穷的部分正好读出全部弥散读数**。没有质量趋于零的额外部分。若仅把两个紧窗上的普通范数改成小量，尚不能排掉 $\sigma(\{\infty\})$。将普通范数的矩抽到图范数中的误差恰为此项。若能另证下面任一等价条件，即可消去该项，
$$
 \lim_{N\to\infty}\limsup_{L\to\infty}
      L\|\mathbf1_{M>N}\mathbf1_{|A|>L} DY\|^2=0,\qquad
 \mathbf1_{\{w=0\}}\,\zeta=0 .                                     \tag{4}
$$
此处的有限质量指 (1) 左侧 $Y=Y_1$ 的内部质量，未将有界整体能量与有界静止质量混同。

## 一个只用固定入射波的充分条件

置 $U_v=G(e^{ivx})$。取一族在 $L^2(\pi)$ 的整个内部空间中稠密的向量 $h$，各自属于 $\operatorname{Dom}M$。若
$$
    \lim_{N\to\infty}\limsup_{v\to\infty}\operatorname{av}_{v\le|s|\le2v}
       \big\|\mathbf1_{M>N|s|}\,(M/s)U_s h\big\|^2=0                  \tag{5}
$$
成立，则几乎处处 $\rho_\omega$ 纯原子，特别有 (4)。实质上，对固定 $h$，(5) 等价于 $\rho_\omega$ 在 $h$ 所见部分纯原子。由 [06 的无权质量极限 (1)](../../20261211-c4-06-exterior-response/scalar/mass.md) 对 $(1+m^2)\psi(m)$，$\psi$ 连续紧支，得
$$
   \lim_{s\to\pm\infty}
      \langle U_s h,(1+M^2/s^2)\psi(M/|s|)U_s h\rangle
       =\int_{w>0}\psi(t)\|h(\omega)\|^2\,d\pi(\omega)\rho_\omega(dx).
$$
负向可由反射恢复。取 $\psi=1$ 时，[06 的一般能量平均 (2)](../../20261211-c4-06-exterior-response/light/isometry.md)给双侧平均下极限 $\|h\|^2$。矩形窗可由光滑窗逼近，因为该稿的乘子图上盖一致。两式相减并穷尽紧支质量比，特别在大比端 $(M/s)^2$ 与 $1+(M/s)^2$ 渐近等价，得到断言。右边的欠量是有界正乘子，故可由全系延至所有 $h$。

(5) 的一个充分版本是某个 $\epsilon>0$ 下的 $\|M^{1+\epsilon}U_s h\|\le C_h(1+|s|)^{1+\epsilon}$。即便只对 $Z$ 使用，先取 $\Lambda$ 正长度紧带再作图逼近即可，只要所用向量的闭张成包含各段 $Z$。[02 的额外四分之一阶](../../20261211-ising-c4-02-entropy/audit/quarter.md)对固定横窗有严格指数，但其证明中横窗的二阶导数使此处的频率指数仍过大。本页未证明 (4) 或 (5)。
