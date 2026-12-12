# 高横动量的旋转与一份局部能量恒等式

ising-c4-02，Lacia。用本端 [接触项](contact.md) 与 [调和波](harmonic.md)，以及 ising-c4-07 的 [完整两光线等式 (1)–(5)](../20261211-ising-c4-07-radial-comparison/global/vector.md)、[调和内积](../20261211-ising-c4-07-radial-comparison/wave/gram.md)。假设 [剖面速度饱和](review/local.md)，所用增广网、伸缩不变概率和上游条件如各该稿。下文用 $v$ 表总横动量，$v_q$ 仍是接触稿的质量波。所有算子作用于内部空间。

ising-c4-06 同期独立得到[能量极限](../20261211-c4-06-exterior-response/light/energy.md)和[一维等距式](../20261211-c4-06-exterior-response/light/isometry.md)。本页 (4) 用高频弱极限的支撑局部性作极化，(7) 直接在有理式中扣去二次式。

## 结论

记 $\iota$ 为交换测度 $\mu$ 的等距膨胀，即在较大的 Hilbert 空间 $\mathcal L$ 上有位置乘法 $X$，$\iota^*g(X)\iota=G(g)$。可用简单函数张量对按 $\mu$ 配对完备化。对 $q\in\mathbb R$ 定义
$$
       A_q=q^2\big((e^{-iqX}-1)\iota Z-e^{-iqX}\iota v_q\big),
                   \qquad A_0=0 .                                  \tag{1}
$$
$\iota Z$ 只在与 $\Lambda$ 对易的正长度紧带上解释，膨胀也可先按长度分解。前一项在去谱带后存在，因为 $\|(e^{-iqX}-1)\iota Z\|^2=2B|q|$，$B$ 见[调和波 (2)](harmonic.md)。故 $\|A_q\|\le C|q|^{5/2}$ 且连续。令
$$
           g(x)=\int_{\mathbb R}\varphi(q)e^{iqx}dq,\qquad
                g\in C_c^\infty(\mathbb R\setminus\{0\}).
$$
则有常数 $c\ge0$ 满足
$$
 \boxed{\quad
 \left\|\int\varphi(q)A_q\,dq\right\|_{\mathcal L}^2
             =c\int |g'(x)|^2\,\frac{dx}{|x|^4} .\quad}             \tag{2}
$$
另有测度极限。取任意偶光滑概率密度 $\rho$，紧支于 $1<|v|<2$，以 $\mathop{\rm av}_L$ 表权为 $\rho(v/L)\,dv/L$ 的平均。则在离开零点的开集上
$$
    \mathop{\rm av}_L v^2\langle Z_v,\mu(dx)Z_v\rangle
                       \ \longrightarrow\ c|x|^{-4}dx              \tag{3}
$$
为模糊收敛。常数在 [二动量核](pairing.md) 中算出。单独 (2) 未排除 $B>0$。

## 一份高频读数

写 $E_v(w)=\|w\|^2+v^{-2}\|Mw\|^2$，$M$ 为质量。以下先用实剖面证明，双槽再复化。取 $u\in\operatorname{Dom}M$，或取 $u=Z$ 及
$$
                   u_*=J_w[M/(1+M^2)].
$$
后两种输入只用支在离零紧集的实窗 $l$，$G(l)u$ 在图域中有意义。对 $Z$ 用 [调和稿 (1)](harmonic.md)，对 $u_*$ 用同一证明，$(M^2+1)J_w[M H_0(\epsilon M)/(1+M^2)]$ 支在 $\Lambda\le C\epsilon$，范数 $O(\epsilon^{-3/2})$。可给 $u_*$ 乘 $i$ 取内部实结构的实型。考虑读数 $G(e^{ivx}l)u$，对有限多份这样的读数有
$$
 \lim_{L\to\infty}\mathop{\rm av}_L
     E_v\left(\sum_i G(e^{ivx}l_i)u_i\right)
                  =\left\|\sum_i l_i(X)\iota u_i\right\|^2 .        \tag{4}
$$

先证单份。对 $u\in\operatorname{Dom} M^2$，可允许 $l$ 为任意实 $C_b^\infty$。平均 $v$ 与 $-v$，即相加余弦与正弦两项。由 [内部型 (3)](harmonic.md) 的等号及该稿 (4) 的精确二重对易子，零阶能量 $G(l\cos vx)^2+G(l\sin vx)^2$ 恰消去导数方差里平方项的首阶。合并后为
$$
  \langle u,G(l^2)u\rangle+O_l\big((\|M^2u\|+\|u\|)\|u\|/|v|\big)
$$
于 $|v|\ge1$。对一般质量型域可由图逼近，算子从质量图到 $E_v^{1/2}$ 一致有界，见 [调和稿](harmonic.md#内部型) 的图连续性，亦可将实窗写成有界相位的正弦。具体 $\|M G(f)u\|\le C(\|f\|_\infty\|Mu\|+\|f'\|_\infty\|u\|)$，先归一 $f$ 的上确界再用相位 Fourier 展开。两种特殊输入由调和式直接算出，支撑离零时 $\langle u,G(\mathbf1_{\operatorname{supp} l})u\rangle$ 有限，导数和余项按同一上盖。相同极限对这三类输入的固定线性组合和离零紧窗也成立。具体将特殊输入同时作上一节的谱近似，双对易子的剩余项 $\langle M^2u_\epsilon,G(f)^2u_\epsilon\rangle$ 在与普通向量相混时，普通向量先取 $\operatorname{Dom} M^2$。特殊输入的点支撑部分由 $G(f)^2=O(\Lambda^4)$ 消去，余项一致有界。最后再按图逼近。

对两槽，先假设实窗紧支且支撑正距分离。将 $G(e^{ivx}l_i)u_i$ 与 $MG(e^{ivx}l_i)u_i$ 作为 $v$ 的温和向量分布，它们的 Fourier 支撑均在 $\operatorname{supp} l_i$。第一项显然，第二项可在 $\operatorname{Dom}M$ 测试上先把 $M$ 移过去再延拓，范数增长至多一次。因此两槽的内积关于 $v$ 的 Fourier 支撑远离零，和平均窗、平均窗除 $v^2$ 配对均迅速趋零。支撑结论也可把向量分量投影到有限维后取极限，保留多项式上盖。

对任一有限输入表，取子列使可数个稠密测试的全部极化配对收敛。单份实窗界和 Cauchy 给出各槽在 $L^2(\langle u_i,\mu(dx)u_i\rangle)$ 上的连续延拓，复窗先按实、虚部作估计。正距分离使两槽极限由同一点的乘积决定。确实在任一离零紧环上以各份控制测度之和为有限参考测度，正距分离可用正则性延至任意不交 Borel 集。先对简单函数逐集合用同窗的向量极化，再按二次范数稠密性，得到 (4)。普通向量允许窗触及零或不紧支，按单份估计与截断取极限，并用离零紧环穷尽来处理与特殊输入的交叉项。若两槽都是普通向量，此论证可直接在含零的紧集进行。极限唯一给原平均收敛。

## 换轴前后

令 $r=v-q$，$\mathscr R(v)$ 为 [07 完整等式](../20261211-ising-c4-07-radial-comparison/global/vector.md) 的换轴酉。它与 $M$ 对易。设
$$
 \begin{split}
   X_v &=\int\varphi(q)r^2\nu(q) Z_r\,dq,\\
   W_v^0 &=\int\varphi(q)q^2\nu(r) Z_q\,dq,\qquad
   P_\varphi=\int\varphi(q)q^2 v_q\,dq,\\
   W_v &=W_v^0+P_\varphi .
 \end{split}
$$
由于 $\int q^j\varphi(q)dq=0$ 对全部非负整数 $j$ 成立，$W_v$ 在长度紧带上等于
$$
        -\int \varphi(q)q^2 G(e^{i(v-q)x}) Z_q\,dq .
$$
该式在解除长度截断时可用下列展开
$$
        W_v=G(e^{ivx}g''(-x))Z+
                    \int\varphi(q)q^2G(e^{i(v-q)x})v_q\,dq .       \tag{5}
$$
把 $v_q$ 换成 $v_q+q u_*$ 后，余下的 $u_*$ 项有 $g'''(-x)$ 型离零紧窗，而 $v_q+q u_*$ 在 $\operatorname{Dom}M$ 中，其图范数在 $q$ 上至多多项式增长，按显式质量波直接平方积分。$P_\varphi$ 也在该图域中。(4) 对连续积分用双重积分和支配收敛，每份 $e^{-iqx}$ 与一次导数的上盖仅多一个 $1+|q|$。得到
$$
      \lim_{L\to\infty}\mathop{\rm av}_L E_v(W_v)
                =\left\|\int\varphi(q)A_q\,dq\right\|^2.           \tag{6}
$$
这里 $W_v$ 的膨胀读数是 $-\int\varphi(q) A_q\,dq$，负号对范数无影响。

再证
$$
          E_v(X_v-\mathscr R(v)W_v)\longrightarrow0 .               \tag{7}
$$
由 07 完整等式，差在 $t,w$ 两个标签上。先看 $+$ 行，在质量变量 $z=iM$ 写为
$$
 D\int\varphi(q)q^2\left\{
   \frac{r^2-(v-z)^2}{(v+z)^2}\frac{q}{q-z}
                 -\frac{r^3}{(v+z)^2(r+z)}\right\}dq .
$$
负行换 $z\to-z$。对第一项，把 $r^2-(v-z)^2=(z-q)(2v-q-z)$ 代入，积分恒为零。第二项将 $r^3/(r+z)$ 扣去多项式只剩 $-z^3/(r+z)$。在 $|q|\le |v|/2$，扣去该倒数关于 $q$ 的二阶 Taylor 多项式后，余项模至多 $C |q|^3 (|v|+M)^{-4}$，因为 $r=v-q$。全轴也可用精确余项 $q^3/((v+z)^3(v-q+z))$，以便扣去的多项式积分严格为零。用 $|v-q+z|\ge M$，余项在乘回 $z^3/(v+z)^2$ 和能量权平方根后至多
$$
             C |q|^3\,M^2/(|v|(|v|+M)^4).
$$
此上盖的质量二次范数趋零，证 (7)。

## 大动量第一侧

加强 07 的 [式 (5)](../20261211-ising-c4-07-radial-comparison/global/vector.md#总动量固定先磨光一条轴) 到
$$
   E_v\big(X_v+v^2 G(g)Z_v\big)=O_g(|v|^{-1}).                       \tag{8}
$$
为此对 $r$ 与 $v$ 同号且 $|r|\asymp |v|$，$W=Z_r-Z_v$，用 [调和内积稿 (3)](../20261211-ising-c4-07-radial-comparison/wave/gram.md#另一侧在质量能量下局部-lipschitz) 中的近似等式换任意有界实窗 $f$ 满足 $f(0)=0$。得
$$
 \|(M^2+r^2)^{1/2}G(f)W\|^2
       \le\|f''\|_\infty^2\|\Lambda W\|^2
            +|v^2-r^2|\,\|G(f)Z_v\|\|G(f)W\| .
$$
按 [长度表达 (3)](contact.md) 对 $r$ 求导和参考投影比较，
$$
       \|\Lambda W\|\le C|r-v|\,|v|^{-3/2},\qquad
       \|\kappa W\|\le C|r-v|\,|v|^{-5/2}.
$$
用 $\nu(q)$ 的实虚两窗及 $|G(f)|\le C q^2\kappa$ 得
$$
 E_v\big(r^2\nu(q)Z_r-v^2\nu(q)Z_v\big)^{1/2}
                  \le C |q|^2 |r-v|\,|v|^{-1/2}.
$$
其中处理前系数变化时用 $\|M\nu(q)Z_v\|\le C q^2 |v|^{-1/2}$，是 [调和 (1)](harmonic.md) 对两实窗的直接应用。对 $|q|>|v|/2$ 用 $\|\nu(q)Z_r\|\le C|q|^{1/2}$ 和 $\|M\nu(q)Z_r\|\le C|q|^{3/2}$。后者来自同一调和式的方差上界 $C q^2\min(1,q^2\kappa)$ 和 $Z_r$ 的一致长度尾 $\|\mathbf1_{\Lambda>l}Z_r\|\le C l^{-1/2}$。Schwartz 尾足够。用 $\int\varphi(q)\nu(q)dq=-G(g)$ 即证 (8)。

对实 $g$，由精确速度饱和及 [调和证明](harmonic.md#调和近似) 可将该稿 (1) 取等号，故
$$
 E_v(v^2G(g)Z_v)
     =v^2\langle Z_v,G(g'^2)Z_v\rangle-v^2\|G(g')Z_v\|^2 .
$$
第二项为 $O_g(v^{-2})$，用 [07 的未加权界 (3)、(5)](../20261211-ising-c4-07-radial-comparison/global/vector.md) 于 $g'$。由 (6)–(8) 和 $\mathscr R(v)$ 保质量，左边平均趋于 (2) 的左边。

## 确定测度

因此 (3) 左侧的正测度在每个导数平方 $g'^2$ 上有极限。任意离零紧集都被有限个这种平方之和从下控制，故测度有局部一致上界。两个子列极限对一切实 $g'h'$ 配对相等。它们的差 $\tau$ 必为零。的确在任一离零小区间内令 $h'=1$，用内支撑 $g$ 得 $\tau$ 在该区间为 Lebesgue 测度的倍数，再取 $h=g$ 得常数为零。

极限与取平均的 $\rho$ 无关。令 $a>0$，由伸缩
$$
    \langle Z_{av},\mu(f) Z_{av}\rangle
      =a\langle Z_v,G(f(\cdot/a)) Z_v\rangle .
$$
将平均尺度 $L$ 换成 $aL$ 得极限测度按三次齐次。偶平均与反射使正负半轴相同。由对数轴上平移不变测度的唯一性，得到 (3)。代回得 (2) 对实 $g$ 成立。若 $g$ 实，则 $\overline{\varphi(q)}=\varphi(-q)$，内部实结构把 $Z_q$ 变成 $Z_{-q}$，故 $\int\varphi(q)A_q\,dq$ 为膨胀实结构的不动向量。实极化后复化即可。

**核验范围。** 本页为条件推导，重点是能量平均 (4) 及两边误差的质量权。没有把 $v$ 与 $M$ 各自趋于无穷的极限互换。
