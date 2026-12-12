# 共同谱上界朝单一光向的极限

Lacia，t16x。题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任一实际切线，取增广网并去真空。记号用[推进 (1)–(2)](boost.md)及 02 [主项 (1)–(3)][velocity]。采用 12 [双频窗 (1)][two]、[两向预算 (1)–(2)][triangle]、[单向锐带 (1)][sharp]、08 [截锥对偶 (1)–(2)][profile]及其各自候选前提。另用 12 [偏差比较 (1)][combine]，此项只在涉及 $V$ 时需要。

## 结论

对固定空间方向 $n$，写 $K=K_n$，$U_s=\exp(isK)$，约定 $U_s Q_n U_s^*=e^s Q_n$。置
$$
        P(s)=e^{-s}U_s P U_s^*,\qquad
        Y=\log P,\qquad
        A(s)=U_s A U_s^* \quad(A=D_i,V_\nu).
$$
$P(s)$ 随 $s\ge0$ 在谱序下递减。在每个 $l>0$，
$$
 \boxed{\qquad
   \mathbf1_{P(s)\le l}\ \uparrow\ \mathbf1_{Q_n\le l},\qquad
   \mathbf1_{P_i(s_i)\le l_i}\ \longrightarrow\ \mathbf1_{Q_n\le l}
                      \quad\text{强}.
       \qquad}                                                       \tag{1}
$$
第二式允许实际切线 $X_i\to X$、$s_i\to+\infty$、$n_i\to n$、$l_i\to l$。强比较按 07 [共同面表][local]。未声称 $P_i(0)$ 逐切线连续。

对 $a=\langle E\rangle_v,b=\langle P\rangle_v$ 均有限的单位向量，$v$ 去真空，内积型有
$$
 \boxed{\begin{aligned}
    \int_0^\infty\langle 1-D_n(s)\rangle_v\,ds
        &=\langle\log P-\log Q_n\rangle_v
               \le C+\log(ab),\\
   \tfrac12(1-D_n(s)) &\le 1-4\mathbf V(s)\cdot n
                                         \le 5(1-D_n(s)).
 \end{aligned}}                                                      \tag{2}
$$
常数与方向、实际切线无关。$a+b$ 有共同上盖时，两个非负被积量的尾积分对这三者及单位向量一致趋零。相同条件下有
$$
 \boxed{\qquad
       (D(s),4V_0(s),4\mathbf V(s))v
                 -(n,1,n)v\longrightarrow0\quad\text{范数一致}.
       \qquad}                                                       \tag{3}
$$
固定切线、固定方向时，对任一普通向量有 (3)。只是在无穷推进端取等。中段可有正损失，且这里的 $1-D_n$ 包含速度方向改变的费用。

## 递减与固定切线

$U_s$ 将每根光荷换成另一根荷乘以至多 $e^{|s|}$ 的因子，见 t16y [传播 (5)][tube]。故 $Q_n\le P(s+t)\le P(s)$ 为谱序，$s,t\ge0$。若 $x$ 同时在 $Q_n\le c,\ Q_{-n}\le d$ 内，则
$$
                     x\in\{P(s)\le c+e^{-2s}d\}.                    \tag{4}
$$
这是对 $U_s^*x$ 的两向预算。12 锐带 (1) 说明固定 $l$ 时这些 $c<l,d<\infty$ 的向量在 $Q_n\le l$ 中稠密，得第一式。不交换锐投影。

## 截锥极限与跨切线的双频窗

先说明固定推进在强比较下收敛。07 [固定变换][fiber]给固定时刻面磁指数酉、平移和绕心旋转，按本端[楔对偶 (1)](../modular/wedge.md)，在两个对楔用这些指数酉的有限乘积即可强逼近两个标准实空间。由下面的实图论证得楔模群强收敛，即有固定推进。群参数趋定值也成立，对模群在模谱两端截断，对其余群由共同测试的强连续性。

由此有 $Q_{n,i}\to Q_n$ 强预解。固定轴后，在 08 截锥对偶 (1) 中取 $g=y^2$。截锥 $W_g$ 和对区 $j_W W_{-g}$ 均以内菱形生成，07 [共同有界区域提升][local]及固定实群变换给出两个区域的真空标准实空间中每个向量的强逼近，支撑留内余量。具体可逐有限乘积先取内菱形有界元和伴随的强提升，再取实部，最后以共同有界强星逼近和对角选列闭合。两个标准实空间互为辛补，所以两个正交实分量都能强逼近，实正交投影强收敛。Tomita 实图为 $(x+iy,x-iy)$，其中 $x,y$ 属同一实空间，故图投影也强收敛。第一对角块给 $(1+\Delta_g)^{-1}$，其极限没有零和一本征值，截去两端即得固定模酉强收敛。按 08 (1) 除掉普通推进，得 $e^{itQ_{n,i}}$ 在一段实 $t$ 上的强收敛，故为全部 $t$。楔模共轭也强收敛，可用几何反射，或在模谱紧段先把图中的 Tomita 算子乘回 $\Delta^{-1/2}$。纵推进伸缩保证正端无原子。

为了在 (4) 让切线变化，需把 $d$ 固定到取列之后。以下给出可直接提升的稠密表。在 12 [双频窗 (1)][two] 的 $\widehat W(s_1,s_2)$ 上取有界支撑的二次窗，限 $U s_1\le c,V s_2\le d$，其中 $U,V$ 为该稿的两个纵坐标上盖。保留任意横向导数、足够大的阻尼阶数和任意点数，允许再作纵推进和楔共轭，随推进同步改变两预算。每个固定表项均可强提升至 $X_i$，保留相同 $c,d$。确实在非零实 $(z_1,z_2)$ 上，该稿 (3) 前的截断把测试写成共同 Schwartz 磁词，负图阶及常数可在实际切线上共取。固定 Schwartz 磁词的强比较可用[实时间能量 (1)–(4)](../modular/energy.md)的热时表示。在每段正热时下，热半群在共同面表上强收敛，面乘法先以有界柱截断，按全阶矩和 Markov 收缩在各有限次范数撤截断。由实时间磁词的共同温和界，实部平移的 Schwartz 涂抹可在热时管内取实边。具体可先对各差频率固定紧窗，正热时的指数因子在正锥紧窗可除掉，任意实平移的热时向量用有界热时量的全纯延拓取得强收敛（配强表测试取弱收敛，二倍词给范数）。最后按共同 Schwartz 尾去频窗，得所需逐点强收敛。$h(z_1)h(z_2)$ 付完 (3) 的多项式，取阶数使余项二次可积。由支配收敛和 Plancherel 即得表项强收敛。谱上端仍由每个实际切线上的双频窗公式给出。

说明只用这份表的稠密性。以 $F_l$ 为表项 $c<l$ 的闭复张成，记
$$
               \mathbf1_{T\le l}\mathcal H=\bigcap_{b>l}F_b .
$$
总表稠密由双频窗稿 (2) 后的结论，$T$ 有光荷的推进齐次性与楔实结构，且 $\mathbf1_{T\le l}\le\mathbf1_{Q_n\le l}$。在 12 [有序链 (1)][filter] 中以 $T$ 代 $\widetilde Q$，该证明需要的频率条件仍然成立。事实上先取 $U s_1<l$ 的有界矩形，二次窗任取即得该处 $\widehat W$ 几乎处处在 $T\le l$。取可数个有理 $l$ 和扩张矩形，得 $T\le U s_1$ 的逐频条件。于是有序链、12 锐带稿从全阶横导至截锥包含的证明及末段反向谱序原样给出 $T=Q_n$。这里没有先假设任意两方向交向量都能保上端地连续提升。

故 $F_l=\mathbf1_{Q_n\le l}\mathcal H$，用正端无原子从内逼近。固定每个 $c<l$ 的表项再取 $i\to\infty$，由 (4) 最终在 $P_i(s_i)\le l_i$。正交补则由 $\mathbf1_{P_i(s_i)\le l_i}\le\mathbf1_{Q_{n,i}\le l_i}$ 和前面的强预解收敛控制。合即 (1)。变方向只需预先旋转，连续性仍由共同面表给出。

## 对数差的精确积分

对 $Y$ 用 02 主项稿的有界推进对易子，得
$$
     \log P-\log P(S)=\int_0^S (1-D_n(s))\,ds                       \tag{5}
$$
为有界正差。可先在 $e^{izY}$ 上写 $U_s$ 的强导数公式，将 $e^{-isz}$ 一并微分，积分后除以 $iz$ 再令 $z\to0$。有界误差和群差商判别域给 $\operatorname{Dom}\log P(S)=\operatorname{Dom}Y$，也给 (5)。在型域用谱截断逼近，因为两算子相差有界，绝对值的半阶图域相同。这一点也可由共同一阶图的复插值得到。

小光荷端使用横向不确定性。$b_0=(E-\mathbf p\cdot n)/2$，在其适配标架 $Q_n=b_0(Y_\perp^2+\Lambda^2)$，$Y_\perp=i\partial_k$。逐 $b_0$ 在 $|Y_\perp|\le\sqrt{r/b_0}$ 与 $|k|\le2\sqrt{Lb_0}$ 之间用一维 Fourier 的 Hilbert–Schmidt 上盖，内部乘单位，得
$$
         \|\mathbf1_{Q_n\le r}\mathbf1_{E\le L}\|
                               \le C(rL)^{1/4}.
$$
这两份较大投影无需保留质量与长度条件。对 $ra\le1$，取 $L=a(ra)^{-1/3}$，则
$$
     \|\mathbf1_{Q_n\le r}v\|^2
                \le C(rL)^{1/2}+2a/L\le C'(ra)^{1/3}.               \tag{6}
$$
故 $\langle\log Q_n\rangle_v\ge-\log a-C$。大端由谱序和 $P$ 的期望控制，尤其 $\langle\log P\rangle_v\le\log b$。这些界一起保证 (5) 在所给向量上可用。令 $S\to\infty$，由 (1) 及对数两端的一致可积性得 (2) 首式。次式是 12 偏差比较。

若 $a+b$ 有共同上盖，任一反例列按切线紧性和本端[全角图 (7)](whole.md)取 $v_i$ 强收敛的子列，也令 $n_i\to n$。由 (1) 和 $Q_{n_i,i}\to Q_n$，$P_i(s_i)$、$Q_{n_i,i}$ 在 $v_i$ 上的谱律趋于同一极限。式 (6) 和共同大端上盖使对数差趋零。这正是 (2) 从 $s_i$ 开始的尾积分，故尾一致消失。

最后证明 (3)。对每个强收敛的 $v_i$ 和变方向，$U_t v_i-v_i$ 在 $t=0$ 有一致连续模。因此 (2) 的被积量在整个实轴等度连续，利用尾积分即得 $1-D_{n_i}(s_i)$ 的期望趋零。以 $|D|\le1$ 及 $4|\mathbf V|\le4V_0\le1$ 控制平方与垂直分量，得 (3)。固定切线下有限两型的共同域稠密，例如先作 $E$ 的平滑谱截断再作 $P$ 的内支光滑截断，末步由 02 主项稿的链式保能量型。

[velocity]: ../../20261211-ising-c4-02-entropy/front/velocity.md
[two]: ../../20261212-ising-12-scale-flow/cone/twovariable.md
[triangle]: ../../20261212-ising-12-scale-flow/cone/triangle.md
[sharp]: ../../20261212-ising-12-scale-flow/sharp.md
[filter]: ../../20261212-ising-12-scale-flow/cone/filter.md
[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
[combine]: ../../20261212-ising-12-scale-flow/combination.md
[tube]: ../../20261211-scale-rigidity/traceprobe/tube.md
[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[fiber]: ../../20261211-ising-c4-07-radial-comparison/massless/fiber.md
