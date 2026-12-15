# 由两个圆角的端值排除全格距轨道的反复偏离

**候选命题。** 对[题定](../../../problem.md)临界零场最近邻模型，沿用下列工作所引的原格及极限网前件，则固定一张非零非负光滑窗、按方差为一归一的磁化场沿全部正实格距趋于同一非退化磁律，即 C。这里给出惰性验证下的纸面推导，依赖的前件含同题其他尝试中的候选结果。本文没有核验那些长链，也不由 C 单独推出指定常数的纯幂振幅。

[结论及依赖次序](result.md)给出同一场的归一化与 Comparator A–E 的关系。下文保留回归稿版本。另有[取等集上的短证明](landing.md)，用已得的取等场和 07 的局部长度，替换本文最后一节使用的近固定点几何。

## 用到的输入

* [回归稿的近固定点几何][return]、[实格距的紧倍率换元][mesh]、[消漂移][end]。特别若 C 失败，则有非固定的实际切线。任一双向整数轨道若在给定的固定集小邻域内，必为固定点。原格晚时间中，全程趋近固定集的轨道段，其直径也趋零。
* [内探头 (6)–(8)](inner.md)所接的[接触传递][transfer]、[净损失][net]、[条带率传递][strip]、[取等刚性][turn]及其前件。使用的是单条实际极限上的带权版本。定量下盖用[保留正脉冲长度](finitearm.md)。
* [零直长圆角势](fillet.md)、[改变角度](transport.md)、[从内角恢复整臂](polygon.md)及汇合后的[移动角表 (1)–(11)](lift.md)。原格上的正方形和多边形估计分别见[横向截带](rectangle.md)和[两端固定点](crown.md)。
* [真圆修补和单环消元 (74)–(103)](disk.md)。这里可以只用[整段上盖 (1)–(9)](collar.md)的较弱误差界，因而采用其曲切口和固定场空间保角搬运前件，尤其[完整直臂分片][saturate]、[接回切口][restore]、[凹口反转][reverse]、[固定场保角搬运][inversion]、[薄环远部 (8)](interior.md)、[沿环滚动 (1)](roll.md)。固定场的保角搬运可接[分离迹与 Möbius 提升](../../20261211-conformal-locality/stress/trace.md)及其局部估计前件。在本证明实际用到的取等场处，也可由[菱形模公式](diamond.md)和[磁矩 (8)](ward.md)得到。所需的首斜率条件按移动角表稿末节换成两重极限。以下只用 (97) 的两参数版本与 (103)，不用先假设该稿的 (86)。

记 $Y_t$ 为格单位长度 $e^t$ 的归一磁律，$\mathscr F$ 为实际极限中的伸缩固定集。写 $M_\epsilon$ 为[移动角表](lift.md)中的时间卷积和独立倍率平均。它的未卷积量在两半径 $R,r$ 上为
$$
       \frac{b(R)+b(r)}2+
         \pi(R+r)\int \rho_\epsilon(\beta)\,
                              I_*(R,r;\beta,l=0)\,d\beta .
$$
$b$ 是圆盘熵减周长项，$I_*$ 是两个相反方向圆角在公共切点处的水平分力。$\epsilon$ 是转角上限。下文始终在一次访问及其后的间隙中使用**同一个** $\epsilon$。只在比较两个角上限时沿短时间窗变化。

## 每张小角表有上界

取光滑概率权 $\mu$ 支于物理参数 $(R,r)=(1,1)$ 的一小邻域，使 $(R,r),(R,R+2r)$ 均在 $(1/4,6)^2$ 内，$1/2<R/r<2$。将 $(\log R,\log(R+2r))$ 上的像密度记作 $\chi$。固定充分小的 $\epsilon>0$。在 $\beta\in[\epsilon/4,\epsilon/3]$ 用光滑概率权，密度由 $C/\epsilon$ 上盖。[单环消元 (103)](disk.md)和[正多边形 (1)](polygon.md)给
$$
       \left|\int \chi\, k*\mathbf E_\beta H^\beta\right|
             \le C_\epsilon[1+k*S^{m_\epsilon^*}+Z_\epsilon] .     \tag{1}
$$
$H^\beta$ 是[移动角表 (9)](lift.md)的原始量，即单环式左侧的一半。$Z_\epsilon$ 含有该稿 $I^2$ 上的全部倍率及 $V_\epsilon=-\beta\rho_\epsilon'$ 的平均，在上述角窗的权足以支付出现的 $W/\beta$。固定正倍率段内物理半径与对数半径的密度可相互上盖。

因角单调，$H_{\epsilon/4}\le \mathbf E_\beta H^\beta$。将 $\epsilon/4$ 换回 $\epsilon$，按[角度传输 (2)](transport.md)沿对数角积分，费用至多 (1) 右边的固定倍。具体对 $\epsilon/4\le d\le\epsilon$，角权 $h_d\le C_p h_\epsilon$，而
$$
     \int_{\epsilon/4}^{\epsilon} V_d(\beta)\,d\log d
           \le C_p V_\epsilon(\beta).
$$
后式由 $V_d=-\beta\partial_\beta\rho_d$ 直接积分。幂项用非增截断，截断的导数项积分至多为 $C_p\epsilon^{-p}\beta^{p-1}\eta(\beta/\epsilon)$，其中 $\eta$ 是固定高端截断。由[移动角表 (1)、(3)](lift.md)，可把 $\chi$ 平均的 $A_\epsilon$ 换为 $M_\epsilon$，得到
$$
        M_\epsilon(t)\le C'_\epsilon[C''+\partial_t M_\epsilon(t)] .
$$
乘适当的递减指数并向正无穷积分，因[势的增长上盖](fillet.md)至多为多项式，遂有
$$
                \sup_{t\ge1} M_\epsilon(t)<\infty .                \tag{2}
$$
不需要上盖对 $\epsilon$ 一致。这个推导只在固定角度使用原格粗界。

## 在长的近固定段上确定端值

取 $\epsilon_j\downarrow0$ 及满足[移动角表 (4)–(5)](lift.md)的列 $t_j$，包括晚时刻条件、$\partial_t M_{\epsilon_j}(t_j)\to0$ 及朝两端长 $L_j=10(1+v_*^{-1})(1+|\log\epsilon_j|)$ 的小变差。设 $Y_{t_j}\to Q$。则
$$
                 M_{\epsilon_j}(t_j)\longrightarrow c(Q)          \tag{3}
$$
为只由 $Q$ 和一次所选的固定测试决定的有限值。

证明。固定 $\eta>0$ 和 $\beta\in[\eta/4,\eta/3]$ 的光滑平均，$\chi$ 取 (1) 的同一张。时间权 $\varphi$ 为足够短的固定光滑概率平均。先送 $j\to\infty$，再送 $\eta\downarrow0$。由移动角表稿的 (4)、(8) 和末节，[单环稿](disk.md)需要的两端整臂及正距曲切口传递、帽中短扫误差、(85) 和 $W_s/\beta$ 上盖均适用。这里时间平移只对物理半径作共同倍率变化。辅助半径用 (97) 前的 $u=R$，两端读数只涉及 $(r,R),(R+2r,R),(R+2r,r)$ 三种满秩换元，所以 (8) 的倍率平均没有取对角迹。

由单环 (97)，$\chi\varphi$ 加权后 $2H^\beta$ 与 $J_N^*-P_N(\beta)$ 的差在上述顺序下消失。第一项由有限个完整接触量传递。第二项用[整段上盖 (7)](collar.md)和[沿环滚动 (1)、(4)、(9)–(11)](roll.md)在两列上互相夹住，也可先由[固定内角 (1)](interior.md)传递，再用 (82)–(83) 的正弦余量去端。两者极限都只取决于 $Q$ 及测试。于是[移动角表 (9)](lift.md)给出 (3)。没有交换随格距缩小的角度和固定物理图的极限。也没有断言所有趋于 $Q$ 的磁列都给同一圆盘绝对熵。

## 反复偏离会迫使上界失效

反设 C 失败。若没有固定点，[移动角表的严格增量](lift.md)已与 (2) 矛盾。否则按[回归稿 (3)][return]及[临界值第 3 节][turn]，选充分小的 $d>0$。把满足 $\operatorname{dist}(Y_n,\mathscr F)\ge d$ 的晚期整数从小到大记为 $n_i$。它们有无穷多个，由非固定实际极限及紧倍率换元。存在统一 $0<\tau_0<1/3$，在 $[n_i,n_i+\tau_0]$ 上到固定集仍至少为 $d/2$。严格性给充分小的所有 $\epsilon$ 和充分晚的这些段上，$M_\epsilon$ 都至少上升固定的 $\Delta>0$，否则取 $\epsilon_j\downarrow0$ 和反例时刻即矛盾。

由 (2)，对每个充分小的固定 $\epsilon$，任意晚都可取一个间隙 $[n_i+\tau_0,n_{i+1}]$，其 $M_\epsilon$ 净下降至少 $\Delta/2$。否则每次访问至下一次至少净上升 $\Delta/2$。令 $\epsilon_j$ 取二幂趋零，选这些间隙的起点晚于 $T(\epsilon_j)+10L_j$ 且趋于无穷。由[移动角表 (1)](lift.md)，各间隙内
$$
                   \partial_t M_{\epsilon_j}\ge-C\epsilon_j^\nu .
$$
故间隙长度至少为 $c\epsilon_j^{-\nu}$，删去两端各 $5L_j$ 后仍净降至少 $\Delta/3$。

在每个删短间隙上，磁律趋近固定集的最大距离趋零。否则抽出反例时刻，以附近整数为时间零取极限，得到一条非固定的双向整数轨道全留在回归稿的固定点小邻域，矛盾。由同稿的短段直径性质，删短间隙的磁律直径趋零。取子列后，整段均趋于同一枚固定极限 $Q$。

在删短间隙中取一个最大值时刻 $p_j$，再取其后的最小值时刻 $q_j$。两值仍差至少 $\Delta/3$，二者距离至少为 $c'\epsilon_j^{-\nu}$。在 $p_j$ 以后的 $4L_j$ 上，由单侧导数下盖及最大性，势的摆幅至多 $4C L_j\epsilon_j^\nu$。在 $q_j$ 以前的 $4L_j$ 上用最小性和同一导数下盖得到相同结论。这两个量均趋零。分别在 $p_j+2L_j$、$q_j-2L_j$ 附近的单位窗内，按积分中值取导数趋零的时刻。平滑时间核允许用通常的导数，或取 Lebesgue 点。所得两列均有 (3) 要求的长窗，且都趋向 $Q$，故两势值之差趋零。这与其差至少 $\Delta/3-o(1)$ 矛盾。

因此在所列前件下，C 成立。由原格紧性和统一矩界，整场的收敛与有限组混合矩收敛相容。按[零场三阶矩](third.md)和[绝对磁化](absolute.md)，可改取固定非负窗的绝对三阶矩立方根或绝对一阶矩为单位。纯幂单位还需控制一个正标量随尺度的累计变化。

[return]: ../../20261211-ising-c4-02-entropy/balance/return.md
[mesh]: ../../20261211-tangent-uniqueness/transport/mesh.md
[end]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[transfer]: ../../20261214-fixed-point-subtraction/work/transfer.md
[net]: ../../20261214-fixed-point-subtraction/work/net.md
[strip]: ../../20261214-fixed-point-subtraction/work/striprate.md
[turn]: ../../20261214-fixed-point-subtraction/work/turn.md
[saturate]: ../../20261214-fixed-point-subtraction/work/saturate.md
[restore]: ../../20261214-fixed-point-subtraction/work/restore.md
[reverse]: ../../20261214-fixed-point-subtraction/work/reverse.md
[inversion]: ../../20261214-fixed-point-subtraction/work/inversion.md
