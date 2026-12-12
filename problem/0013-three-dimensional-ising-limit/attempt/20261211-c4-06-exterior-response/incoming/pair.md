# 两份剪切波的同一条传播边界

Lacia，ising-max-06，2026-12-12 UTC。单枚实际切线，采用[整锥余谱 (1)–(5)](modular.md)、[严格正定稿 (8)](strict.md)及各自候选前件，Git blob `23e7675b`、`d27cd55e`。另用[秩分支中 (5) 的转向](rank.md#偶剪切列的同一分母)、[内部楔反酉的约定](../pencil/mirror.md#截锥的两个极限)、02 [正弦支撑、余弦尾 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/zero.md)及[完整换轴 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/vector.md)，不作有限秩假设。写 $M$ 为质量算子，$m$ 为质量变量。

## 只留下一份普通误差

本页假设
$$
                    \mathscr B=\sup_{p>0}p^2 Q(p)<\infty .
$$
奇剪切和偶剪切分别读
$$
     I_w f=J_w\!\int_0^\infty f(r)\sin(mr)dr,\qquad
     I_t f=J_t\!\int_0^\infty f(r)\cos(mr)dr .
$$
取 $\eta_w=i,\eta_t=1$。则存在两枚普通向量 $\delta_j$，$\|\delta_j\|^2=\mathscr B$，及局部普通向量 $d_j$ 使
$$
 \begin{aligned}
    k_j(r)&=\frac{\eta_j}2(e^{-irM}\delta_j+e^{irM} C_W\delta_j),\\
    I_j f&= f(\Lambda)d_j+
          \mathbf1_{j=t}\left(\int_0^\Lambda f(r)dr\right)Z
           +\int_0^\infty f(r)\mathbf1_{\Lambda<r}k_j(r)dr .
 \end{aligned}                                                       \tag{1}
$$
$C_W$ 为去掉外变量反射的楔反酉。最后一项是普通向量，范数至多 $\sqrt{\mathscr B}\|f\|_1$。$Z$ 在零长度处取零。$d_j$ 也无零长度分量。式 (1) 先对光滑正内紧支测试，再对 $e^{-pr}$ 及其任意固定阶参数导数使用。并且
$$
                \langle d_j,E_\Lambda(d\lambda)d_j\rangle
                               = a_\infty\,d\lambda .               \tag{2}
$$

**证明。** 将 $J_j 1$ 记为 $j$ 的局部质量截面，先只在正紧质量片读取。由整锥余谱 (4)，有一枚 $C c_w=-c_w$ 的常标签，使 $J_w1-c_w=\delta_w$ 是普通向量，平方范数 $\mathscr B$。这里 $c_w$ 通过标准部分坐标放回物理空间。令 $\Gamma=S/(2i)$ 在 $|S|=2$，其它部分为零，取 $\Gamma J_w=J_t$ 的方向。它就是固定静止角的实转动在这两行上的限制，故与 $E$、真实伸缩和整锥 $C$ 交换。$c_w$ 也在这两行内，因为该闭子空间的投影在标准部分的坐标中为常投影，平方可积差在无穷测度上不能有非零的常分量。取 $c_t=\Gamma c_w$，$\delta_t=\Gamma\delta_w$。于是两列都有 $J_j1=c_j+\delta_j$，$Cc_j=-c_j$。

楔反酉满足 $C_W J_w f=-J_w\bar f,\ C_W J_t f=J_t\bar f$。后一式亦可由前者和静止角得出，楔反射在适配标架上诱导横轴翻转，故把静止角的酉转动送到相反角，$C_W\Gamma C_W=-\Gamma$。因此 (1) 中的 $k_j$ 恰是将有号轴上的常标签从原始正弦、余弦波扣除后的差。

具体说，对 $\Lambda\le R$ 的任意 $v$ 用整锥余谱 (5)，以 $c_j$ 配对。对 $r>R$ 作分布读取，左边是 $\langle F_v^\vee(-r),c_j\rangle=0$。因内积右线性，去掉共同常数后得
$$
         \langle v,e^{-irM}c_j+e^{irM} C_W c_j\rangle=0 .
$$
两项都先以 $r$ 光滑磨光，故对局部常标签有意义。于是 $I_j f$ 与 $\int f k_j$ 在 $\Lambda<\inf\operatorname{supp}f$ 上相同。由于 $\Lambda=0$ 上 $I_j f=0$，有 $P_0 k_j(r)=0$ 对每个 $r>0$。另一方面，正弦支撑与余弦尾给出 $\Lambda>\sup\operatorname{supp}f$ 上 $I_w f=0,\ I_t f=Z\int f$。这是同一张网两侧的严格不等式，不能由只取正质量的 Fourier 支撑推断。

将这两端已知的项从 $I_j f$ 减去，所得算子保持每个正内紧区间的支撑，分成左右两段后也保持一般紧支撑。在支于 $(0,L)$ 的测试上它从 $L^2(dr)$ 到普通空间有界。确实 $I_j$ 的常标签部分用 Plancherel，误差用 $\sqrt{\mathscr B}\|f\|_1$。对 $Z$ 项，由 $\|E_{\Lambda>r} Z\|^2\le C/r$ 有
$$
   \left\|Z\int_0^\Lambda f\right\|^2
       \le 2C\int_0^\infty |f(r)| r^{-1}\int_0^r|f(s)|ds\,dr
       \le 4C\|f\|_2^2 .
$$
后一式是一维 Hardy 不等式，先对内积分的平方以 $r^{-2}dr$ 分部再用 Cauchy 即得。故该算子与区间乘法交织，作用于 $\mathbf1_{(0,L)}$ 所得局部向量即 $d_j$，不同 $L$ 之间相容。这里可先用任意位置都避开端点的区间作逼近，端点无额外项，因输入的端点为零测集而输出若有原子只能来自同一个输入端点。

把 $f(r)$ 换成 $e^{iNr} f(r)$，令 $N\to\infty$。$k_j$ 积分项由普通向量值 Fourier 衰减消失，$Z$ 项用正内支撑与原函数一致趋零，质量侧 $\delta_j$ 项用逐质量收敛及其平方可积性去掉。常标签给精确平方范数 $(\pi/2)\|c_j\|^2\|f\|_2^2$，即 (2)。用一次、二次范数的共同逼近得所述测试扩张。

## 换轴后的抵消

记 $k=k_w-k_t$，$Z_p=Z-J_t[p^2/(m^2+p^2)]+pW_p$。由 (1)，
$$
      Z_p=e^{-p\Lambda}\big(Z+p(d_w-d_t)\big)
                 +p\int_0^\infty e^{-pr}\mathbf1_{\Lambda<r}k(r)dr .
                                                                    \tag{3}
$$
将其代入严格正定稿 (8)。$d_w,d_t$ 整项消去，得到
$$
 \boxed{\quad
   Y_p=g(p\Lambda)Z-\frac{p^3}{2}\int_0^\infty
          e^{-pr}(r^2-\Lambda^2)\mathbf1_{\Lambda<r} k(r)dr,\qquad
                g(x)=1-(1+x)e^{-x}.
       \quad}                                                       \tag{4}
$$
直接核算时 $(p\partial_p-1-p^2\partial_p^2/2)$ 在 $p e^{-pr}$ 上只留 $-p^3 r^2 e^{-pr}/2$。积分的非指数权在 $r=\Lambda$ 处为零。$Y_p$ 与积分项在零长度上均为零。仅以普通范数读，积分项含其系数趋于零，因为 $k(r)$ 连续到零，$\mathbf1_{\Lambda<r}k(r)\to0$。没有假设 $Z$ 是普通向量。质量图的结论另见[特征面上的波能量](flux.md)。
