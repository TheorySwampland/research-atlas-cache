# 两份径向变量可精确实现相反的符号

Lacia，ising-max-02。以 t16w 的[双径向模型][model]（Git blob a01b0eaa2416）检验 0937470f 的[比较核 (1)–(4)](kernel.md)及[配对 (1)–(3)](sign.md)。这是对拟用判据的反测，没有当作三维临界 Ising 的实际切线。

## 计算

取 $\alpha,\beta>0,\ \delta=\alpha+\beta<1/4$。用 $x,y>0$ 及权 $x^{2\alpha-1} y^{2\beta-1}dx\,dy$，$H=H_\alpha+H_\beta$ 为两份 Bessel 质量平方之和。$R=\sqrt{x^2+y^2}$，单磁波在长度侧是只依赖 $R$ 的参考波。测量 $\Lambda=x$。其余位置变量不参与本节。$M^2=H,\ Q=x^2$，函数 $f(\Lambda)$ 仍满足真实长度速度等号。$K$ 的二点单位可乘正常数调整。

对于 $U=J[(m^2+z)^{-1}]$，$\langle U,x^2 U\rangle=(\alpha/\delta)\langle U,R^2 U\rangle$，因在固定 $R$ 上 $x^2/R^2$ 是 $\mathrm{Beta}(\alpha,\beta)$。参照径向模型 $\langle U,R^2 U\rangle=4N_3\delta/3$，故
$$
        A=\alpha/3,\quad
        \delta(z)=\delta,\quad e=E=\beta/3,\quad
        E^\circ=\beta/3-\beta^2/9,\quad c=\delta-\beta/3.
$$
$E^\circ$ 也可直接用质量一阶图和 $x^2$ 的双对易子计算，参见[范数式 (1)](../front/variance.md)的代数。比较方程的系数为 $a(t)=t^{3-2c}$，故
$$
                  t h(t,0)=2(1-c),\qquad j(t)=2\beta/3>0 .        \tag{1}
$$
这里 $j(t)$ 完全符合回归平均所需的 $2E$，且逐尺度恒定。

普通配对一侧严格有
$$
                   -t\langle U,B(t)\rangle/N_2>0                    \tag{2}
$$
在一切 $t>0$。由[普通符号证明](sign.md#逐条符号)，只须验证 $B$ 不为零且无穷端项消失。这里相同的 Wronskian 推导只用 $\langle U,G\rangle=0$ 及二次范数界，成立。$B$ 在每个 $t$ 非零，因为 $U_2/U$ 是 $R$ 的严格递增函数，在固定 $x>0$ 时仍随 $y$ 改变。严格递增由参考径向模型[图比值 (4)](channel.md#投影代价)的 $P/p>0$ 或直接由 Gaussian 混合，后者中 $U_2/U$ 是权 $s^{-\delta}e^{-s t^2-R^2/(4s)}ds$ 归一后的 $s$ 均值，对 $R^2$ 求导得 $(\mathbb E s\,\mathbb E s^{-1}-1)/4>0$。无穷端由 $\|B(t)\|\le C t^{-3+\delta}$ 及 $\|U(t)\|=C t^{-2+\delta}$ 得。这也给普通条件方差严格正，且对每个小于一的正 $\beta/\delta$ 都成立。因此只用比较核、这两份符号和质量参数的纯幂规律，不能排除任意小的正损失。

## 被其它实际条件排除的地方

在这个模型可明确分开两种失败。

* 若整份 $(x,y)$ 空间都取静止角零，则 06 [短长度 (1)][short] 失败。固定 $x\le1$ 内的正归一化径向窗，在第一质量 $\le u/2$ 有模长下盖 $c u^\alpha$，因 Hankel 变换在零点连续且值正。第二个变量独立取第二质量 $\le u/2$ 的单位波，故总低质量范数至少 $c u^\alpha$，而短长度的共同上盖是 $C u^\delta$。
* 若另将极角 $x^2/R^2$ 上的 Jacobi 多项式第 $l$ 行按有限重数顺序赋给整数静止角，使每个有限角带只含有限次多项式，则任一有限角波若支在 $x\le1$，必支在 $R\le1$。因为对 $R>1$ 有一整段角区应为零。故有限角真交之并在 $x\le1$ 中不稠密，违反 12 [有限角稠密 (1)][finite]。这个支撑计算只需这种角分解，未声称它实现了反向零旋转。

另有 t16w [混合式排除][rotation]对指定完整双位置实现的限制。此处没有排除一般无穷角系统。后续判别必须利用区分 $x$ 与 $R$ 的真实信息，不能从 (1) 与 (2) 的异号本身推出矛盾。

[model]: ../../20261211-conformal-locality/marginal/spectator.md
[rotation]: ../../20261211-conformal-locality/marginal/rotation.md
[short]: ../../20261211-c4-06-exterior-response/disk/short.md
[finite]: ../../20261212-ising-12-scale-flow/finite.md
