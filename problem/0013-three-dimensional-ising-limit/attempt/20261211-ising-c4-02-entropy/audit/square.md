# 换轴波的角二次矩与去窗

本端 ising-c4-02，Lacia。限于伸缩不变概率下的增广网，使用 [07 完整换轴式 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/global/vector.md)、[07 正则性与导数](../../20261211-ising-c4-07-radial-comparison/wave/regular.md)、[07 有号估计 (5)–(6)](../../20261211-ising-c4-07-radial-comparison/wave/signed.md)、[本端调和波](../harmonic.md)、[和式 (1)](../sum.md) 和 [位置角窗](../spin.md) 的全部候选前提。本页为条件推导。采用高频前件时另用 [质量联合 (7)](../review/joint.md#概率下的剖面混合)。

## 结论

$M$ 为内部质量，$J=MS$ 的号按换轴约定 $\mathscr R'(s)=2iJ(s^2+M^2)^{-1}\mathscr R(s)$。写
$$
 A=\pi D/4,\qquad D_v=(1+M^2/v^2)^{1/2},\qquad
 L_v=-2J/(v^2+M^2),\qquad r_v=v^2/(v^2+M^2).
$$
记 $G(g)=\mu(g)$，$\nu(p)=1-G(e^{ipx})$，$Z_p$ 见 [接触 (1)–(3)](../contact.md)。对 $p\ne0$ 令 $Y(p)=p^{-2}\nu(p)Z_1$。有
$$
  \boxed{\displaystyle
      \frac{t}{2}\sum_{\epsilon=\pm1}
                \|D_1 L_1 Y(\epsilon t)\|^2
                       = A+O(\sqrt t)\qquad(t\downarrow0).}        \tag{1}
$$
因此 [07 有号稿 (5)](../../20261211-ising-c4-07-radial-comparison/wave/signed.md#参数导数的消去) 的阶在两侧总量上是准确的。这里的 $A$ 取决于无迹应力的二点常数 $D$，即使 [角尾稿 (2)](../spin.md#结论) 中的 $B$ 为零也可以非零。

进一步，沿用 [位置角窗 (1)](../spin.md#结论) 的 $T_v(g,0)=-v^2 G(g)Z_v$、$A(g)$、$\iota,X$，以及 [联合稿](../review/joint.md) 的原子质量 $W$。若 $g\in C_c^\infty(\mathbb R^\times)$，$\psi\in C([0,1])$，$f$ 连续且 $|f(x)|\le C(1+|x|)$，则
$$
 \boxed{\displaystyle
  \lim_{R\to\infty}\operatorname{av}_R
       \|D_v\psi(r_v) f(L_v) T_v(g,0)\|^2
         =\|\psi(W) f(X) A(g)\|^2 .}                              \tag{2}
$$
这里 $\operatorname{av}_R$ 仍是两侧的偶光滑平均。实 $g$ 或 $\psi(0)=0$ 时按 [联合稿末段](../review/joint.md#概率下的剖面混合) 的同一适用范围可去平均。特别可直接取 $f(x)=x$。不含 $T_v(0,1)$ 的纯抛物线项，未用有限窗极限冒充这一项的全角二次矩。

## 单一频率的导数

以下 $q\ne0$ 固定，$V=|v|$ 充分大，$s=v+q$，写
$$
   U_v(q)=\frac{v^2}{q^2}\nu(q) Z_v,\qquad
   W_v(q)=\mathscr R(s) U_v(q)
          =\nu(v)Z_q-v^2\mathscr R(s)\mathcal E(q,v).               \tag{3}
$$
右端 $\mathcal E$ 是 07 换轴式的真实应力余项。对 $q$ 在正距紧段上有
$$
   \|D_v U_v(q)\|\le C_q\sqrt V,\quad
   \|D_v \partial_v U_v(q)\|\le C_q V^{-1/2},\quad
   \|D_v\partial_v(v^2\mathscr R(s)\mathcal E(q,v))\|
                                          \le C_q V^{-1/2}.         \tag{4}
$$
第一、二项按 [07 正则稿 (4)](../../20261211-ising-c4-07-radial-comparison/wave/regular.md#绕开真实应力余项求导) 的压力参数求导论证，保留 $\Gamma_g\le C_q\kappa$，亦见 [高频慢输入 (4)](../spin.md#移动慢的输入)。具体地 $\|\kappa Z_v\|=O(V^{-3/2}),\|\Lambda Z_v\|=O(V^{-1/2})$，各导数多一份 $V^{-1}$。故 $\|D_v\nu(q) Z_v\|\le C_q V^{-3/2}$。在相应的导数能量式中，平方上盖为
$$
    \|(M^2+v^2)^{1/2}\nu(q)\partial_v Z_v\|^2
      \le C_q\big(\|\Lambda\partial_v Z_v\|^2+
                  V\|\kappa Z_v\|\|\kappa\partial_v Z_v\|\big)
         \le C'_q V^{-3}.
$$
实虚部分开即可。末项因两个真实输出行分别受 $C_q(V^2+M^2)^{-1}$ 控制，导数多 $V^{-1}$，换轴也仅作用在自旋 $\pm2$ 上，$\|D_v\mathcal E\|\le C_q V^{-3/2}$。

在固定正质量紧带、有限自旋上对 (3) 求 $v$ 导数。由 (4)、
$\nu'(v)Z_q=-i G(xe^{ivx})Z_q$ 的强质量图导数，解除谱带得
$$
    \left\|D_v\Big(L_s\mathscr R(s) U_v(q)
                      -G(xe^{ivx})Z_q\Big)\right\|
                                      \le C_q V^{-1/2}.             \tag{5}
$$
在这里 $L_s$ 作用于换轴后的向量，若移到另一侧须反号。导数的存在可直接用 [07 正则稿 (4)](../../20261211-ising-c4-07-radial-comparison/wave/regular.md#绕开真实应力余项求导) 的差商证明，按伸缩把固定 $q$ 换到一。它对每个有限 $v$ 成立，没有要求二阶导数。$L_s/L_v$ 在共同谱中的对应比例为 $(v^2+M^2)/(s^2+M^2)=1+O_q(1/V)$，在零谱上也按此取值。

## 两个符号一起读

对实可测 $k$ 写 $\mathrm{Var}_\mu(k)=G(k^2)-G(k)^2$，对复 $k$ 取实虚两份相加。以下方差总在同一标量概率上算。取实 $h=x$ 或实光滑离零紧支窗 $h=f$，$g(x)=h(x)e^{i Vx}$。由 [调和能量 (1)](../harmonic.md#结论) 及 [饱和](../review/local.md)，
$$
 \frac12\sum_{\epsilon=\pm1}
         \|D_V G(h e^{i\epsilon Vx}) Z_q\|^2
  = (1-q^2/V^2)\big(\|G(\Re g) Z_q\|^2+\|G(\Im g) Z_q\|^2\big)
            +V^{-2}\langle Z_q,\mathrm{Var}_\mu(g')Z_q\rangle .     \tag{6}
$$
此处两符号恰好消去复剖面的混合项，不能单凭实剖面式逐点推断一个符号。$h=x$ 时可先截断再用 $\Lambda Z_q$ 和导数方差支配取极限。$g'=i Vg+h'e^{i Vx}$，故 $V^{-2}\mathrm{Var}_\mu(g')$ 可在该期望中换成 $\mathrm{Var}_\mu(g)$，误差 $O_q(V^{-1/2})$。对紧窗第二项的方差有界，$h=x$ 时
$$
 \langle Z_q,\mathrm{Var}_\mu(e^{iVx})Z_q\rangle
          \le \|(e^{iVX}-1)\iota Z_q\|^2\le C_q(1+V).
$$
末步用 $Z_q=Z-v_q$、$\|(e^{iVX}-1)\iota Z\|^2=2BV$ 和 $v_q$ 的普通范数。余项按方差的 Cauchy 界处理。把 $\mathrm{Var}_\mu(g)$ 和两份普通范数相加，得到
$$
   \frac12\sum_{\epsilon=\pm1}
         \|D_V G(h e^{i\epsilon Vx}) Z_q\|^2
         =\|h(X)\iota Z_q\|^2+O_q(V^{-1/2}).                       \tag{7}
$$
在 $h=x$ 取 $\|X\iota Z_q\|^2=\|\Lambda Z_q\|^2=A/|q|$。由 (5) 与换轴保质量、反转 $L_s$ 的性质，
$$
   \frac12\sum_{v=\pm V}\|D_v L_v U_v(q)\|^2
                     =\frac A{|q|}+O_q(V^{-1/2}).                  \tag{8}
$$
取 $q=1$，按质量伸缩，$v=V$ 的 $U_V(1)$ 对应 $\sqrt V Y(1/V)$，$D_V,L_V$ 对应 $D_1,L_1/V$。负侧再作横向反射，对应 $Y(-1/V)$，$L_1$ 变号不影响范数。代入 (8) 即 (1)。

## 二次矩的紧性

对任一实 $f\in C_c^\infty(\mathbb R^\times)$，有
$$
    \frac12\sum_{v=\pm V}\|D_v f(L_v) U_v(q)\|^2
                      \longrightarrow \|f(X)\iota Z_q\|^2 .         \tag{9}
$$
事实上以 $f(x)=\int \eta(t)e^{itx}dt$ 表示，$\int\eta=0$。按 [换轴平移 (3)](../spin.md#把自旋谱乘法化成换轴) 的相位比较，$f(L_s)$ 可换为
$\int\eta(t)\mathscr R(s)\mathscr R(s+t)dt$，误差 $O_q(V^{-1})$。以 $L_s$ 代 $L_v$ 的误差也是 $O_{f,q}(V^{-1})$，因为比例误差一致且窗紧支。由 (4)，在 $D_v$ 图范数有
$$
     \mathscr R(s) f(L_v)U_v(q)
              =\int\eta(t) W_{v+t}(q)dt+O_{f,q}(V^{-1/2})
              =-G(e^{ivx} f(x))Z_q+O_{f,q}(V^{-1/2}).
$$
第一步先在 $|t|\le V/2$ 用 (4) 估计 $U_{v+t}(q)-U_v(q)$，积分尾用迅降及 $W_w(q)$ 在 $w$ 无穷处的图多项式上盖。若 $w$ 在零点附近，可保留 $U_v$ 的有界酉表达，只把 $\nu(w)Z_q$ 的积分延到全部实轴，此项由 [07 正则稿](../../20261211-ising-c4-07-radial-comparison/wave/regular.md) 有局部图上盖。第二步用 (3)，应力余项因 $\int\eta=0$ 及 (4) 消去常项。用 (7) 即得 (9)。

将 $f(x)$ 换为 $x\chi(x)$，$0\le\chi\le1$ 在离零紧环内逼近一。由 (8) 与 (9)，两侧符号的非负尾同时得到
$$
    \lim_{K\to\infty}\limsup_{|v|\to\infty}
      \| D_v L_v\mathbf1_{\{|L_v|>K\}} U_v(q)\|=0 .                 \tag{10}
$$
有限环已读完 (8) 的极限总量，所以无须假设单个符号的总量先有极限。此论证也能控制接近零的二次矩。

## 积分横窗

对 $V=|v|\ge2$ 还有
$$
             \|D_v L_v U_v(q)\|\le C(1+|q|^{-1/2})\qquad(q\ne0).     \tag{11}
$$
按 (8) 中的缩放换元，使用 [07 有号上界 (5)–(6)](../../20261211-ising-c4-07-radial-comparison/wave/signed.md#参数导数的消去)，即得到 (11)。负侧作同一反射。对 $g(x)=\int\varphi(q)e^{iqx}dq$，
$$
     T_v(g,0)=\int q^2\varphi(q) U_v(q)dq,\qquad
         X A(g)=\int q^2\varphi(q) X e^{-iqX}\iota Z_q\,dq .
$$
前式用 $g(0)=0$，后式按 [高频波 (1)](../high.md#结论) 的扣除和 $g''(0)=0$，先在位置紧环再用 $\|X\iota Z_q\|^2=A/|q|$ 即可。故两积分在所需图中绝对收敛。由 (10)–(11) 与支配收敛，$T_v(g,0)$ 有同一角二次尾紧性。最后在 [联合稿 (7)](../review/joint.md#概率下的剖面混合) 先对 $f$ 作紧截断。二次尾紧性支付所有至多一次增长的 $f$，右侧由 $X A(g)$ 的范数支付。去平均同理。即得 (2)。

**界限。** (1) 是去掉外部角窗的全二次矩，不能据此把 $Y(p)$ 的极限 $\kappa Z_1/2$ 放入 $J$ 的一阶或半阶域。二次矩的一部分可以随剖面截止外移。
