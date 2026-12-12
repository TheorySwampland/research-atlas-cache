# 小邻域内递增精度的报告一次式

固定有尺度律的实际切线 $Q$，取[短窗稿](../bootstrap.md)的单位及 $b,\rho,z$。记 $\Delta=\Delta_Q$，$\beta=3/2-\Delta$。设实际切线轨道 $P_t$ 在 $t$ 两边各长 $20\delta^{-1/8}$ 的区间有 $b\le\delta$，$\delta\downarrow0$。在中心记 $v=z(t)$。本页用[停留稿 (2)–(3)](../../choice/beta/residence.md)、[一次 Taylor 稿 (2)、(5)](../../choice/drift/affine/taylor.md)、[虚拟分数](../../choice/drift/affine/virtual.md)与[虚拟增量](../../choice/drift/affine/unit.md)，不要求 $Q$ 的三点型非退化。均按候选输入使用。

令 $K$ 为 $\delta^{-1/10000}$ 以下最大二幂，$h=1/K$。在固定开壳 $A=\{1<|x|<e\}$，按同一实际场取有限组报告
$$
                 N_j+K^\beta P_{t+s_j}|_A .
$$
$s_j$ 是固定的有界实数，几何壳 $e^{s_j}A$ 分开，白噪声独立。记联合律为 $\pi^P$，把实际场换为 $Q$ 的联合律为 $\pi^Q$。对任何一致有界的报告测试 $F$，
$$
 \begin{aligned}
       \operatorname{Hell}(\pi^P,\pi^Q)&\le C\delta^{9/10},\\
       (\pi^P-\pi^Q)F
           &=\mathscr D_v^\# F+O(\|F\|_\infty \delta^{3/2}),\\
       \mathscr D_v^\# F
           &=\mathscr D_v F-4\pi c_Q(v)\sum_j s_j\mathscr G_j F .
 \end{aligned}                                                       \tag{1}
$$
$\mathscr D_v$ 是在一份 $Q$ 上、按确定的 $Q^{[s_j]}=e^{s_j\Delta}Q(e^{s_j}\,\cdot)$ 读取各壳时的虚拟分数配对。$\mathscr G_j$ 只将第 $j$ 壳的信号乘 $e^u$ 并在 $u=0$ 求导，噪声不变。$F$ 可依赖 $\delta$。下面特意保留小的强度幂，因固定精度一次式本身不足以证明 (1)。

## 一枚共同大盒

在单位坐标的固定大盒 $D$ 内，以报告长度 $h_0=c h$ 读取高数据 $Z=N+h_0^{-\beta}P_t$，对 $Q$ 同样作此读出。$c>0$ 固定足够小，以后各壳只须向固定紧参数区间内的低强度退化。记两份大盒律为 $p,q$。有
$$
 \operatorname{Hell}(p,q)\le C\delta h^{-3}(1+|\log h|)^{32},
 \qquad
        |(p-q)\Phi-\mathscr D_v\Phi|
                  \le C\delta^{3/2}\|\Phi\|_\infty .                \tag{2}
$$
第一式由[整盒报告 (1)](../../choice/drift/secant/observe.md)。第二式的具体费用如下。对每个有限窗口先用原格逼近 $P_t$，再传递所需固定报告律。按停留稿，比较下限取 $\delta$ 后局部范数 $d$ 在 $\delta$ 与 $C\delta$ 之间。高数据域外取[观测几何](../../choice/drift/secant/geometry.md)的长度
$$
       \ell(x)=\max(h_0,\min(e^{10S},|x|_\infty h_0/C_D)),
             \qquad S=\delta^{-1/1000},
$$
$C_D$ 使 $D$ 仍处于常数段。所有用到的对数长度绝对值至多 $11S$，远小于窗口余量。令 $\Lambda$ 为半宽 $2^{4S}$ 的大立方。分别在内数据按模型条件生成、外数据为独立纯噪时作比较，外端计算域先取足够大。先在有限域计算再耗尽。

给定外端 $w$，在 $\Lambda$ 内从全假到真取单格对数差的和 $T$，平均假噪。令 $T_v$ 为同一方案的虚拟增量和。按[仿射整盒稿 (1)](../../choice/drift/affine/observe.md)的证明只保留一次，$|\Phi|\le1$ 时得
$$
       (p-q)\Phi
          =E_w\operatorname{Cov}_{Q_w}(\Phi,T)
                +O\big(\delta^2 h^{-6}(1+S)^{66}+2^{-c_1 S}\big).  \tag{3}
$$
确实每层 $O(h^{-3})$ 格，一共 $O(1+S)$ 层，每格二次范数代价 $C\delta(1+S)^{32}$，在两份条件律上均按 $w$ 平均，由[允许输入提升](../../choice/drift/secant/lift.md)。条件对数密度差只比 $T$ 少一个给定 $w$ 的常数，常数夹在两份条件均值之间。故展开指数的一次式，余项按两份条件二阶矩上盖。目标盒相对外端的影响是 $O(2^{-c_1 S})$，按零场远端比较即可。按 Taylor 稿 (2)、(5) 的任意对数长度版，同一条件输入下 $T-T_v$ 的一次范数至多
$$
                    C \delta^2 h^{-3}(1+S)^{82}.
$$
所有单格局部估计已在允许的径向几何上给出，$S\le d^{-1/40}$ 对小 $\delta$ 成立。两项显式幂均为 $O(\delta^{3/2})$。

最后对 $T_v$ 用[虚拟增量 (3)](../../choice/drift/affine/unit.md)的证明。这里锥参数是 $C_D/h_0$，核对其影响如下。在半宽 $2^{5S}$ 内每层至多 $C h^{-3}$ 片，每片按虚拟增量稿 (1) 及其局部积分的证明花 $C\|v\|(1+S)$，盒外远端用偶混合。内部格距计算域边缘至少 $c_2 S$ 个观测长度。中心层号在 $2S$ 以外者，与 $\Phi$ 的条件协方差用 $c_3 S$ 个观测长度截断后有 $O(2^{-c_4 S})$ 的端表因子，内区条件到外部真实报告或纯噪的差也由同一端表比较上盖。各处截断余项可取 $C_N\|v\|(1+S)S^{-N}$，由该稿 (1) 与有限盒版本；求和额外的 $h^{-3}$ 及 $S$ 都是 $S$ 的固定幂。故 $E_w\operatorname{Cov}_{Q_w}(\Phi,T_v)=\mathscr D_v\Phi+O_N(\|v\| S^{-N})$。这一步只改该稿的计数上盖，无须假定高增益的全盒密度对纯噪参照一致有界。以上每个 $\delta,h$ 固定后将原格传到实际切线，报告密度强收敛由[切线紧性](../../trace/compact.md)，$v$ 只由固定磁读数给出。得 (2)。

## 壳的单独增益

把大盒高数据退化到指定各壳的观测。一个壳的退化为 $\lambda Z+\sqrt{1-\lambda^2}N'$，包含先作的等距换元。$\lambda$ 与 $1-\lambda$ 均有固定正下界。若模型为 $Q$，把 $F$ 与大盒上的任一 $U(Z)\in L^2(q)$ 配对，则
$$
 \left|\partial_{\log\lambda}
       E_Q\!\left[U(Z)F(\text{各退化报告})\right]\right|
            \le C h^{-3/2}\|U\|_2 \|F\|_\infty .                    \tag{4}
$$
按[增益变化 (5)](../../choice/spectrum/residual.md)证明。固定场和其它壳的独立噪声，相关参数导数在第 $n$ 阶 Gaussian 混沌上乘 $n\lambda^n$，二次范数有界。均值变化用 $N'$ 分部积分，把信号换成给定 $Z$ 的后验均值，其平方范数的均值至多 $C h^{-3}$。先对 $N'$ 积分，用 $\|F\|_\infty$，再对 $U$ 和该后验均值用 Cauchy 即得 (4)。对一般有界 $F$ 用有限投影先积分参数区间，再作二次逼近；只需积分后的 Lipschitz 结论。

大盒的虚拟分数有 $\|S_v\|_2\le C\|v\|h^{-3}(1+|\log h|)$，单壳纯增益分数有 $\|S_{\mathscr G_j}\|_2\le C h^{-3}$。这是[局部虚拟分数 (6)](../../choice/drift/affine/virtual.md)在 $h$ 单位分割固定盒及一圈余量的直接结果，外尾仍用偶混合。纯增益也可直接用[局部乘法微分](../../stress/local.md)。在 $Q$ 下改某个退化参数 $\log\lambda$，一阶导数正是大盒高密度上的纯增益分数同退化测试的配对，因该壳的信号改幅可在退化前进行。故 Hellinger 速度至多 $C h^{-3}$，由平方根密度导数的二次范数及条件 Jensen 即得。再用 (4) 于单壳分数给任意两退化参数的二阶变化上盖 $C h^{-9/2}\|F\|_\infty$。对虚拟一次项只需以 $U=S_v$ 使用 (4)。

按[双窗倍率](../../choice/drift/affine/virtual.md)及[一次 Taylor](../../choice/drift/affine/taylor.md)，所需 $\lambda$ 从 $Q$ 的取值改到 $P$ 的取值时，$\log\lambda$ 增量为 $-4\pi c_Q(v)s_j+O(\delta^2)$。先在 (2) 对两律作 $P$ 的退化，再在 $Q$ 上退回；有号一次项的参数改动以及无号项的二次误差至多 $C \delta^2 h^{-9/2}(1+|\log h|)$。用 (2) 的 Hellinger 上盖及增益速度即证 (1)。
