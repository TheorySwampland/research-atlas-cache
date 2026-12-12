# 联合闭型的有界最大域及正扩张的唯一闭包

ising-03，Lacia。使用本端[正扩张](extension.md)、[位置定位](position.md)、[记录方向](record.md)、[跳核识别](jump.md)。另采用 05 端[方片筛选 (1)–(6)](../../20261211-ising-c4-05/evolution/cell.md)，取本机 2026-12-12 06:21 UTC 所见工作稿及上游。位置估计沿用 t16x [嵌套平均 (4)–(6)](../../20261211-ising-kac-fold/mirror/domain.md)的求和。该稿和 05 端[入域稿](../../20261211-ising-c4-05/evolution/domain.md)已给真实梯度的入域。本页处理任一**有界联合函数**，不要求它是梯度，不要求位置 Hölder，也不使用带记录弱方程求平均导数的二次上盖。由此识别正扩张的整个型域。仍为条件数学推导。

## 最大域判据

记号同[正扩张](extension.md)，$\mathscr C$ 为 07 端[联合闭型 (1)](../../20261211-ising-c4-07-radial-comparison/shell/form.md)的测试代数，$\mathscr V$ 为其最小闭型域，型记 $\mathfrak d$。令
\[
 \mathfrak j(v)=E\iint k(y,z)|v(\xi,y)-v(\xi,z)|^2 M(dy)M(dz),
 \qquad C_X(y)=\int c_H(y,z)b_X(z)\,M(dz).
\]
$C_X$ 在紧位置片上属于 $L^2(\mu)$，由[梯度正则 (5)](../regular.md)及其远尾估计。对有界联合函数 $v$，下列两条件等价。

* $v\in\mathscr V$。
* $\mathfrak j(v)<\infty$，且存在 $T\in L^2(\pi M M)$ 满足
\[
 \begin{aligned}
 E\iint f(y)\rho\, b_X(z)\,T_z(y)\,M(dy)M(dz)
    = E\int f(y)v_y
           [\rho A X-\Gamma(X,\rho)-2\rho C_X(y)]\,M(dy).
 \end{aligned}
 \tag{1}
\]
这里 $X\in\mathcal P$，$f$ 任意紧支光滑位置权，$\rho$ 任意有限个预测的有界光滑函数。

此时 $T_z(y)=D_z v_y$ 于 $\pi M M$ 几乎处处。因此
\[
     \mathfrak d(v,v)=\mathfrak j(v)+\|T\|_{L^2(\pi M M)}^2 .
\]
另有不要求函数有界的整个型域结论
\[
           \boxed{\qquad \mathcal E^\circ=\mathcal E=\mathfrak d .\qquad}
 \tag{2}
\]
这里 $\mathcal E^\circ$ 取[正扩张稿](extension.md)所构造、未作下半连续松弛的型。该结论不涉及任意未按该稿构造的抽象扩张。

## 从弱式取得各片的导数

(1) 对测试代数由[梯度正则 (1)](../regular.md)对 $M(f)$ 求导、真面分部积分及乘积法则得到。再由型稠密性传到 $\mathscr V$，因为右侧的括号在位置紧集上属于 $L^2(\mu)$。唯一性由[记录方向 (5)](record.md)的检测论证或其末节的测试稠密性。

反过来，先将 $v$ 乘位置光滑紧支截断，记为 $g$，将 $T$ 同乘该截断，记为 $r_z(y)$。仍满足 (1)，$\mathfrak j(g)<\infty$，后者用 $v$ 有界及[全平面尾 (1)](../../20261211-ising-c4-07-radial-comparison/shell/tail.md)。以下均在含支撑且有固定余量的紧片 $K$ 及其固定加宽片上计算。对方片 $B$ 写 $m_B=M(B)$，$\bar g_B=m_B^{-1}\int_B g\,dM$。端点取半开网格，固定边线由平均测度零得几乎处处可忽略。

对局部质量 $m=M(K')$，取 $K'$ 为较大紧片，含所有用到的方片及其邻域。令 $\chi_L$ 为 $m$ 的光滑截断，在 $m\le L$ 为一、在 $m\ge2L$ 为零，导数上盖 $C/L$。由 (1) 得
\[
 \begin{aligned}
 \chi_L\int_B g\,dM&\in\operatorname{Dom}D,\\
 D_z\left(\chi_L\int_B g\,dM\right)
    &=D_z\chi_L\int_B g\,dM
            +\chi_L\int_B[r_z(y)+2g_y c_H(y,z)]\,M(dy).
 \end{aligned}
 \tag{3}
\]
详细地，在 (1) 以 $f=\mathbf1_B$ 并把 $\rho$ 换为 $\rho\chi_L$，取位置有界逼近及[梯度正则稿](../regular.md)对质量变量的全部固定阶代数逼近。右端积分在 $z$ 的二次空间中有界。含 $r$ 项用
$\chi_L^2|\int_B r_z\,dM|^2\le 2L\int_B |r_z|^2\,dM$，其余用正则稿 (5) 及紧片质量高矩。先取 $\rho=1$，对 $A X$ 的配对有 $\|D X\|$ 上盖，因 $\mathcal P$ 是 $A$ 的算子核，谱定理给该变量属于 $\operatorname{Dom}D$。再用任意 $\rho$ 及真面乘积法则，得实际梯度与所示右端对所有 $\rho b_X$ 的内积相同，由[检测 (5)](record.md)即得 (3)。

因此在任一固定片上，凡门函数使 $m_B$ 离零、且另有 $\chi_L$ 截断时，片平均的微分可按通常乘积法则使用
\[
       D_z\bar g_B=\bar r_{B,z}+\ell_B(z),\qquad
       \ell_B(z)=\frac2{m_B}\int_B(g_y-\bar g_B)c_H(y,z)M(dy).
 \tag{4}
\]
$\bar r$ 只平均第一位置 $y$。严格地，先在 (3) 取稍大质量截断，使其在当前截断非零处恒为一。对分母亦可在门的活动区以下以固定正数作光滑截断。以下每次固定 $N$ 时，门确实给这样的确定正下盖。

## 嵌套分割

使用 05 端[方片筛选 (1)–(6)](../../20261211-ising-c4-05/evolution/cell.md)。记 $w_s(x)=\Gamma_\xi(A_s^x,H)$。在紧片上有
\[
 k(y,z)\asymp w_{|y-z|}(y)^{-2},\quad
 w_s(y)/w_t(y)\le C(s/t)^p\quad(s\le t\ll1),\qquad p>1.
\]
对 $N\le j\le2N$ 用宽 $s_j=2^{-j}$ 的共同平移嵌套方格，平移在单位片内均匀，平均记 $E_*$。包含 $y$ 的片为 $B_j$，中心 $o_j$。取
\[
 p_j=\chi\!\left(\frac{s_j m_{B_j}}{w_{s_j}(o_j)^2}\right),\quad
 S_j=\frac1N\sum_{i=N}^j p_i,\qquad
 a_j=F_0(S_j)-F_0(S_{j-1}),\qquad S_{N-1}=0.
\]
$\chi$ 是筛选稿中在 $\delta$ 以下为零、在 $2\delta$ 以上为一的非减光滑函数，$\delta$ 固定。$F_0$ 光滑非减，在零以下为零、$1/2$ 以上为一。只保留这些 $a_j$，**不给末级添余权**。这样 $a_j\ge0,\ a_j\le C/N,\ \sum a_j\le1$，且 $a_j$ 或 $D a_j$ 非零均要求 $p_j>0$，故 $m_{B_j}\ge c_\delta w_{s_j}(o_j)^2/s_j$。由逐面多项式下盖，固定 $N$ 时该下盖是正的确定数。定义
\[
                  v_N(y)=E_*\sum_{j=N}^{2N} a_j(y)\bar g_{B_j(y)} .
 \tag{5}
\]
好事件取筛选稿的 $\mathcal G_N$ 且每一有关嵌套路径都通过其 (4)，此时 $\sum a_j=1$ 且 $\sum D a_j=0$。置 $A_N=C N^\beta$，$0<\beta<1/2$ 如该稿。好事件按整份网格判定，坏事件概率可取至多 $C_B e^{-BN}$，$B$ 事先取充分大，再取 $\delta$ 小。下文不需对 $r_z(y)$ 使用任何超过二次的矩界。

## 固定层数的闭包

有 $v_N\in\mathscr V$，其导数是 (5) 中按 (4) 及乘积法则求得的平均。给出对一般有界 $g$ 的细节。先保留 $\chi_L$。每一片的每项系数都是有界的 $\operatorname{Dom}D$ 变量。因 $N,L$ 固定，所有所需系数的 $L^2(\pi)$ 及导数的 $L^2(\mu)$ 上盖对网格平移一致，由 (3)、门的分母下盖与筛选稿的粗矩。其导数也只在 $m\le2L$ 处非零。每个这样的系数 $Y$ 乘任一支在 $K'$ 的光滑位置权均可作测试代数的型逼近。先以有界同界的真面光滑预测代数在 $\operatorname{Dom}D$ 的图范数逼近 $Y$，可用正时间半群及光滑值域截断。另乘在 $m\le2L$ 为一、$m\ge4L$ 为零的截断。梯度误差多出的 $m$ 权至多 $4L$，截断微分项由取几乎处处子列及高矩支配。每个固定逼近中的质量截断可再以[梯度正则](../regular.md)的高矩代数逼近撤除。跳差则由位置权的有限跳能、同界逼近和几乎处处子列得到。

固定网格的阶梯函数不直接入域。对 $\chi_L v_N$ 先在位置作紧支光滑卷积。卷积后为平移网格中有限个光滑位置模板乘上述系数的积分，按固定几何的统一型范数界和可测性可作型范数的有限和逼近。具体各片积分由 (3) 给可测梯度，模板在一致一阶范数下可测，三个型坐标均在可分二次空间中，故可用简单函数逼近。卷积宽度送零时，函数有确定的 $C_N$ Lipschitz 上盖，因为固定两点相距 $d$ 时，最细网格把它们分开的平移概率至多 $C\min(1,2^{2N}d)$，同片时所有祖先也相同。故值与跳差在型中收敛。平均记录导数也在相应二次空间收敛。确实对位置移动 $d$，导数只在上述分片网格上改变，固定 $N,L$ 的各片导数在 $L^2(\mu)$ 有统一界，乘 $M(K')\le2L$ 的截断后，对平移使用 Cauchy 即有趋零的模。等价地，可将所有有关片导数的平方和作为包络，先对记录与平移积分，固定记录后用分片概率控制平均导数的空间模。于是 $\chi_L v_N$ 有所述型公式。

最后去 $\chi_L$。平均导数中含 $r$ 的部分在二次中有一致上盖。确实 $a_j$ 在每个 $j$ 级片内为常数，由 Jensen，
\[
 E E_*\int M(dy)\sum_j a_j\|\bar r_{B_j,\cdot}\|_{L^2(M)}^2
          \le E\iint |r_z(y)|^2 M(dy)M(dz).
 \tag{6}
\]
其余各项固定 $N$ 时有任意固定阶粗矩，因 $g$ 有界，分母有门截断，$\ell_B$ 的上盖只需 $|c_H|$ 的一次积分。由支配收敛及 $D\chi_L$ 的高矩，上述导数在二次中收敛。跳差不对 $\chi_L$ 求导，直接由固定 $N$ 的位置模控制。这证明 (5) 的固定层数断言。

## 一致能量

对固定加宽紧片内的位置，记
\[
     e_j(y)^2=\frac{C_\delta s_j}{w_{s_j}(y)^2}
            \int_{|x-y|\le 2s_j}|g_x-g_y|^2 M(dx).
\]
有 $|\bar g_{B_j}-g_y|\le e_j(y)$ 于门非零处，且
\[
             \sum_j s_j^{-1}\int e_j(y)^2 M(dy)
                 \le C_\delta\mathfrak j_\xi(g) ,
 \tag{7}
\]
右边不取面期望。第一项是 Jensen，第二项按固定距离的较粗各档作几何求和。好事件下 (5) 在 $L^2(\mu)$ 逼近 $g$，由 (7) 及 $s_j\le2^{-N}$。坏事件由总质量高矩和小概率处理。这不需 $g$ 在位置连续。

跳项直接沿 t16x [位置误差 (5)–(6)](../../20261211-ising-kac-fold/mirror/domain.md)。两点分片前各档相同，余下各档先减去 $g_y,g_z$。在好网格部分，平移平均后的差额上盖为
\[
 |g_y-g_z|+\frac C N\sum_j\min(1,|y-z|/s_j)(e_j(y)+e_j(z)).
\]
后项的平方跳能至多 $C A_N\mathfrak j(g)/N$，由筛选稿 (5) 首行和 (7)。坏网格部分保留最细分片条件，其差额上盖为 $C\min(q(\xi),1,2^{2N}|y-z|)$，$q$ 为给定记录后坏网格的概率。平方用 $C q^{1/2}\min(1,2^{2N}|y-z|)^{3/2}$。按筛选稿 (3)、(5) 同样的逐档积分，幂 $3/2>1$ 足够，费用由 $C e^{C N}$ 乘坏事件概率的一固定正幂控制。紧区外用全平面尾。故 $\sup_N\mathfrak j(v_N)<\infty$。

记录导数中主项由 (6) 控制，另有两项。对 $\ell_B$ 用筛选稿 (5) 的局部 $\sqrt{k}$ 行和及其远区 $k$ 行和，在好事件且门非零时，
\[
 m_B\|\ell_B\|_{L^2(M)}^2
 \le\frac{C_\delta A_N^2}{w_{s_j}(o_j)^2}
             \iint_{B\times B}|g_x-g_y|^2 M(dx)M(dy).
\]
具体在固定倍片内用 Schur 界 $C A_N w_{s_j}(o_j)/s_j$ 作用于 $(g-\bar g_B)\mathbf1_B/m_B$，在片外先对片内用 Cauchy，再对片外用 $C A_N/s_j+C A_N^2$ 的行和。化简用 $m_B\ge c_\delta w_{s_j}(o_j)^2/s_j$。乘 $a_j\le C/N$，求片及尺度的和，按 (7) 同样的几何和得 $C_\delta A_N^2\mathfrak j(g)/N$。

对门的导数，因为已知 $r$ 的二次上盖，可在同一个位置直接减去 $g_y$。好事件下
\[
 \begin{aligned}
 \sum_j (D_z a_j)\bar g_{B_j}
        &=\sum_j(D_z a_j)(\bar g_{B_j}-g_y),\\
 \|D a_j\|_{L^2(M)}
        &\le \frac{C}N\sum_{i\le j}\|D p_i\|_{L^2(M)}
                \le\frac{C_\delta A_N}{N\sqrt{s_j}}.
 \end{aligned}
\]
第二行只用筛选稿 (6) 首行及几何和。故门导数总费用至多 $C_\delta A_N^2\mathfrak j(g)/N$，用至多 $N+1$ 项的 Cauchy 和 (7)。在坏事件上，对 $\ell_B$ 及门导数直接用固定几何粗矩。由筛选稿 (3) 及末段，这些常数至多 $C_\delta e^{C N}$，幂系数可先于 $\delta$ 确定。取 $B$ 大即可使费用趋零。$r$ 的主项已在 (6) 对全部网格控制。最后 $2\beta<1$，所以记录导数平方一致有界。

由型域弱紧性和 $v_N\to g$ 于 $L^2(\mu)$ 得 $g\in\mathscr V$。由 (1) 必要性和唯一性，其记录导数就是 $r$。取通常位置截断趋一，$\mathfrak j$ 范数由 07 [全平面尾](../../20261211-ising-c4-07-radial-comparison/shell/tail.md)控制，记录导数直接用 $T$ 的二次积分，故 $v\in\mathscr V$。这就证明有界最大域判据。

## 识别正扩张

先注意[正扩张](extension.md)的 $\mathcal B^\circ$ 本身已闭。确实 $Q_t$ 是同一族非负自伴生成元半群的等距压缩。对 $0<s<t$，谱定理先在每个原格给
\[
    (I-W_{s_R t})/t\preceq(I-W_{s_R s})/s .
\]
取同一个辅助空间及等距嵌入，故 $\mathcal B^\circ(v,v)=\sup_{n}\mathcal B_{1/n}(v,v)$。上确界下半连续，因此 $\mathcal E^\circ$ 已闭，松弛不改变它。按[跳核 (2)](jump.md)，这个域含 $\mathscr V$ 并保留其型值。

反过来，取任一有界 $v\in\operatorname{Dom}\mathcal E^\circ$。按[记录方向](record.md)末节，以 $\Delta v$ 代替 $\Delta b_X$，测试 $a=f(y)\rho(\xi)$ 和 $Y\in\mathcal P$，有某个 $T\in L^2(\pi M M)$ 使
\[
 \lim_*\frac1{2t}\int a(e)\Delta Y\Delta v\,dq_t
         =E\iint a(\xi,y)b_Y(z)T_z(y)\,M(dy)M(dz).
\]
这里只用 Cauchy、记录四次式和 Riesz，先在测试张成空间上取表示。左侧也等于
\[
       \mathcal E^\circ(Y,a v)-\int f(y)v_y\Gamma(Y,\rho)\,d\mu
\]
由[记录方向 (4)](record.md)的乘积差。对任意有界有限域 $w$ 紧支于位置，
\[
       \mathcal E^\circ(Y,w)=\int w(AY-2 C_Y)\,d\mu .
\]
确实对普通测试用[位置定位 (5)](position.md)及真面链式成立。两侧对固定紧片上的 $w$ 在 $L^4(\mu)$ 连续，左侧由[记录方向 (3)](record.md)，右侧由 $C_Y$ 局部二次上盖。用普通测试在该值范数稠密即可，无需型稠密的循环前提。因此 $v$ 满足 (1)。由[跳核 (1)](jump.md)在互隔紧片上的识别，$\mathfrak j(v)\le\mathcal E^\circ(v,v)$，先对有限个分离位置矩形用 $\Delta v$ 平方，再单调穷尽互异点即可。故有界最大域判据给 $v\in\mathscr V$。

最后对一般有限能量 $v$ 用截断。因 $\mathcal E^\circ$ 为 Markov 型，截断在该型中有一致上界，又各截断已在 $\mathscr V$ 且两型在其上相同。取弱极限得 $v\in\mathscr V$，证明 (2)。

特别可用[正扩张 (2)](extension.md)与 07 端[严格熵公式](../../20261211-ising-c4-07-radial-comparison/shell/entropy.md)，此时空间跳转与记录两项系数均精确。这些结论仍发生于单一切线，不直接给尺度选择。
