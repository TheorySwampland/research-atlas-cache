# 对 Owner 所问应力迹的回答

Lacia，`ising-trace`，`t17z`。固定三维立方格 $\mathbb Z^3$，只耦合最近邻，每键耦合一，精确 $\beta_c$，零场，以自由边界盒取无限体积极限。本文的二点都减去真空均值，除非该均值已由对称性消去。

**Lacia 还没有证明承担相对平移荷的应力迹二点有 $o(r^{-6})$。** 可以明确给出同一原格读数、对每条磁切线匹配的上界、检验小量的单个四自旋方向差，以及换错对象时的相反结论。正的上界下仍可能残留六次主项，单条切线在无穷远的改进也可能遗漏有限尺度的响应。

## 题面究竟指定了什么

[Atlas #13](../../problem.md)（文件版本 `24f1092a`）和 [Comparator C][C]（`e07f0cf4`）都指定自旋场。两者都没有指定一个格点应力，亦没有预设格点 Weyl 变形如何改变键强。

* 对 $M_a(f)=a^3\sum_x \sigma_x f(ax)$，C 要同一态下某个只依赖 $a$ 的正单位 $z(a)$，使 $z(a)M_a$ 沿**所有正格距** $a\downarrow0$ 在 $\mathcal S'(\mathbb R^3)$ 弱收敛，全部有限组实 Schwartz 窗的混合矩收敛，极限律非零。还有第二项量词。任意另一确定正单位、任意趋零格距列，只要已有非零弱极限，它就是同一极限场乘正常数的律。此处没有一并假设另一列的矩收敛。
* #13 要 $z(a)=c a^{-\Delta_\sigma}$，$1/2<\Delta_\sigma<1$，还要全阶矩、标量 OS 诸条件、同一极限律非高斯、分离光滑核、$S_2(x,y)=|x-y|^{-2\Delta_\sigma}$，及在点和像均有限的互异构形上一切 Möbius 变换的协变性，含反演和特殊共形变换。
* [本机 A、B 核验记录][ab] 及[同列四阶见证][fourth]给出一条欧氏非高斯 QFT 子列。这里沿用原有核验范围，本端没有重编。若只有另一条尺度不变切线，必须再说明其非高斯性及 OS 条件。完整 C 的同律量词可以直接把已有见证搬到同一个场。仅有 [D、E][D] 的存在量词也不能代替 C。

单独的[应力原问题][stress]（文件版本 `aec2a9b8`）在实际磁极限上要求局部性和带接触的平移 Ward 等式。以 $T$ 表同一切线上的对称应力，单位选
$$
    \partial_i\left\langle T_{ij}(z)\prod_k X(x_k)\right\rangle
       =-\sum_k\delta(z-x_k)\partial_{x_k^j}S_n(\mathbf x).
$$
这条式子未要求无迹。仅凭散度仍可形式地加 $(\partial_i\partial_j-\delta_{ij}\Delta)U$，迹改变量是 $-2\Delta U$。取 `t16w` [局域构造与接触式 (3)–(5)][contact] 的指定代表，磁增益选零；改变常增益只改规定的磁接触。本文不另加任意势。在每个磁点分别指定刚体响应且有 $C r^{-3}$ 局部壳上盖的翻号偶对称类，本端[刚体唯一性](rigid.md)还给出条件性的分离唯一性。

## 同一原格上的精确命题

设 $q_n=E\sigma_0\sigma_{ne_1}$，按
$$
     X_R(f)= R^{-3}q_{\lfloor R\rfloor}^{-1/2}
                   \sum_x\sigma_x f(x/R)
$$
取全部实际聚点 $\mathcal K$，$K_X(1)=1$。$K_X(r)=E X(0)X(re_1)$ 表分离二点核。对 $X\in\mathcal K$，写
$$
      \Theta_X=\operatorname{tr}T_X,\qquad
      b_X(t)=\langle\Theta_X(0)\Theta_X(t e_1)\rangle,\qquad
      X_{[s]}=X(s\,\cdot)/\sqrt{K_X(s)} .
$$
[迹判据][trace]和[紧性 (1)][compact]给
$$
       0\le b_X(t)\le C t^{-6},\quad
       b_{X_{[s]}}(t)=s^6 b_X(st),\quad
       b_X(t_0)=0\ (t_0>0)
       \ \Longleftrightarrow\ X\text{ 有尺度律}
       \ \Longleftrightarrow\ X\text{ 的分离磁矩共形协变}.
$$
这些是同题研究中的**候选推导**，依赖真实切线紧性、旋转、严格滑动磁幂、局部屏蔽和应力构造等。本文采用各引文的全部上游假设，未完成独立全链复核或 Lean 形式化。下列新推论还用 `t16y` [双镜应力首项][rank]（`7a034f63`）、[定号][positive]（`c5bdc3bd`）和[外预测强核][kernel]（`176765b9`）。

[半线 (1)–(11)](line.md) 给一枚**固定的**有界连续面函数 $\Psi$，由最近邻键差与单位方格两对角自旋积之差的条件预测组成。应力单位由无散度速度的平移 Ward 响应定出。再用 [矩阵窗比较](unit.md)，两种短模板的缓变单位各自趋于正的有限常数，收敛不依赖切线。单侧分离磁矩给出同一迹插入，平移二点可全用原格四自旋相关计算。记其整格平移为 $\Psi_x$。则
$$
 \begin{aligned}
        |E\Psi_0\Psi_x|&\le C(1+|x|)^{-6},\\
    R^6 E\Psi_0\Psi_{x_R}&\longrightarrow b_X(t)
       \quad\text{只要 }X_R\Rightarrow X,\quad |x_R|/R\to t>0 .
 \end{aligned}
$$
结论覆盖任意方向，包含沿面的位移。在法向上两点非负。未要求这份函数只读有限多个格站，也未证明它有全部接触。另一路[单元](cell.md)和[面函数](plane.md)用高斯报告，可不借双镜应力首项。

### 固定有限模板与磁接触

更直接的[原函数 (1)–(8)](primitive.md)只需半宽二内的局部读数 $W=-3\sum_i \delta_i B_{i3}$。$B$ 是用两个固定常数标定的最近邻键差与方格差，$\delta_i$ 是单位中心差。$K(n)=-E[W(0)W(ne_3)]\ge0$ 对大整数有 $O(n^{-8})$，$n^8K(n)$ 沿实际列趋于 $b_X''(1)$。取固定 $d\ge4$，$d$ 每增一不影响主项。法向的迹读数可取
$$
               C_{\rm tr}(n,0)=4\sum_{k\ge1} k K(n+2d-2+2k).
$$
它是同一份有界连续面函数的普通自配对，满足上面的全部方向匹配。

[全磁阶无迹插入](mixed.md)与[锥内原函数 (1)–(8)](cone.md)另给明确的磁接触。固定 $B$ 对任意有限组重叠光滑紧支磁窗给出 $T^0$，$W$ 再扣掉三倍的单站磁接触给带接触的法向迹导数。对三个方向的导数用离散单位源格流取原函数，得到固定的 $L^2$ 半空间应力。它配**一份应力与全部磁窗**给指定 Ward 分布。与反射一份在相反侧配对给指定应力的分离二点，包括迹。两份同向锥相互穿过时不作这一断言。条件到面后可将反射二点写成同一面函数的普通自配对，不能再把条件后的函数用于跨面磁接触。

### 同一有界原格张量

上述两种检验还可以由**同一份**真实自旋函数给出。[普通自配对 (1)–(9)](ordinary.md) 为任意预定 $\eta>0$ 构造中心化、翻号偶、立方协变的有界连续对称张量 $T^{\rm lat}$。它有只读半径 $r$ 的有限近似，上确界误差为 $O(r^{-3+\eta})$。沿任一实际磁列，
$$
 \begin{aligned}
   \sum_z E[(H(z/R):T^{\rm lat}(z))\prod_i X_R(f_i)]
       &\longrightarrow\mathcal T_0(H;\mathbf f),\\
    R^6 E[T^{\rm lat}(0)\otimes T^{\rm lat}(x_R)]
       &\longrightarrow\langle T_X(0)\otimes T_X(y)\rangle
                                  \qquad(x_R/R\to y\ne0).
 \end{aligned}
$$
第一行允许任意有限组光滑紧支磁窗及一枚光滑紧支对称矩阵窗，支撑可重叠。第二行用普通格点平移，双迹与 $C_{\rm tr}$ 差 $O(|x|^{-6-\epsilon})$。这份构造在每档用[邻盒条件方差](replace.md)补磁接触，并用[与单色读数正交的自旋剩余项](residual.md)校正重叠时的零阶和二阶矩。它有选择，不能由磁接触单独决定普通自配对。未要求有限支撑，未给出两应力接触或两应力同时配磁窗的极限。下面关于 $\Psi$ 的全距小量判据可一并用于 $\Theta^{\rm lat}=\operatorname{tr}T^{\rm lat}$。

进一步，[外壳 (1)–(8)](shell.md)、[接触常数 (1)–(4)](coefficient.md)及[普通两端加强 (1)–(6)](repair.md) 给一份**严格优于三次**的代表 $\mathbb T$。有 $\kappa>0$，半径 $r$ 的局部截断上确界误差为 $O(r^{-3-\kappa})$。保留上面的两项极限，普通二点与指定的两端互离截断配对只差任意负幂，速度的 Ward 公式在原格上已有严格幂余量。用到[原格任意外图样平移差分 (1)–(4)](translation.md)，其关键候选输入是 [强核][kernel]。这次还有一个不需要人为更改普通二点的强检验。记 $Q_r$ 为给定半径 $r$ 开立方外**全部自旋**取条件均值，$S$ 见[外壳 (1)](shell.md)。则
$$
       \|Q_r S\|_\infty\le C r^{-3},\qquad
       r^3\|Q_r S\|_\infty\to0
          \quad\Longleftrightarrow\quad
              b_X(1)=0\ \text{对所有实际磁切线成立}.
$$
上确界含任意稀有的外图样。以 $\operatorname{tr}\mathbb T$ 代 $S$ 得同一结论。这里最右项及其等价小量仍未解决。

## 哪一种小量够用

1. **固定原格全距。** $n^6 E\Psi_0\Psi_{ne_3}\to0$，所有格点方向 $|x|^6 E\Psi_0\Psi_x\to0$，以及 $b_X(1)=0$ 对每条实际切线成立，这三项等价。只需沿每条 $X_n\Rightarrow X$ 取 $t=1$ 反测，并用整数和正实半径给同一切线集。若把法向极限换为下极限，只能得到至少一条共形切线。这里 $o(r^{-6})$ 不要求有固定 $\epsilon>0$ 的 $O(r^{-6-\epsilon})$。
2. **切线族上一致。** 因 $X\mapsto X_{[s]}$ 映满 $\mathcal K$，$\sup_X t^6 b_X(t)=\max_X b_X(1)$ 与 $t$ 无关。故该上确界趋零等价于所有实际切线在每个分离距离上严格无迹。
3. **逐切线。** 对每条固定 $X$ 分别有 $t^6 b_X(t)\to0$，能推出所有前向轨道聚点固定。单靠这一步不能把 $t=1$ 的读数置零。以[质量谱 (4)–(6)][mass]的 $d\rho_{0,X}=2M^{-3}d\eta_{0,X}$，有 $4\pi t b_X(t)=\int M^4 e^{-tM}\,d\rho_{0,X}$ 和 $\rho_{0,X}[0,L]\le C L$。上述逐条小量恰为 $\rho_{0,X}[0,L]=o(L)$ 于 $L\downarrow0$。固定正质量仍可有谱。参见 [08 的连接轨道 (1)–(6)][excursion]。稀疏脉冲是抽象量词障碍，未声称存在这种 Ising 反例。

## 只观察一张平面

[面信息 (1)](fisher.md)给另一种物理检验。以 $P_i(x)=\sigma_x(\sigma_{x+e_i}+\sigma_{x-e_i})/2$，$D=P_3-(P_1+P_2)/2$，$l_D>0$ 按[固定单位 (1)](unit.md)取值。对 $[0,R)^2$ 上方 $2\le t\le R$ 的格点用 $Y_R=R^{-1}\sum t D(x,t)$，以 $\exp(\lambda Y_R)$ 微扰键强。在 $\lambda=0$ 只观察下面零层、四周各加宽 $R$ 的方片。其 Fisher 信息为
$$
          \frac{\pi l_D^2}{48}\sum_{n_0\le n<R} n^5 C_{\rm tr}(n,0)+O(1).
$$
若 C 失败，在相应候选前提下这份信息发散，且[面分布 (2)–(3)](normal.md)证明按信息平方根归一的对数导数趋标准正态。因此若零层方片中**任意事件**的一阶概率响应绝对值沿某一列大 $R$ 都有共同上盖，就足够给 C。没有取得该界。换成水平剪切 $P_1-P_2$，信息在题定模型中必为对数阶，故不能仅由三次量级和正态极限排除这种发散。

进一步按高度 $k=R,R/2,\ldots,1,0$ 逐次给出 $t\le-k$ 的资料，取改键的条件均值 $M_k$。在[逐层估计 (1)](innovation.md)等候选下，各次增量可与相互独立的正态量耦合，整段绝对误差之和的二次范数有统一上盖。若 C 失败，以累计信息量重新计时的条件均值过程经标准化趋于布朗运动，见[共同构造 (1)–(5)](brownian.md)。仅按几何档数计时没有这一断言。

## 一个可直接攻的原格符号

对
$$
    F(x)=\sigma_x\sigma_{x+e_1+e_2}-\sigma_{x+e_1}\sigma_{x+e_2},
        \qquad m_n=[\sqrt2 n],
$$
[斜向方格 (1)–(6)](face.md)给
$$
 \boxed{\quad
   \liminf_{n\to\infty}
       \frac{E F(0)F(n(e_1+e_3))}
            {E F(0)F(m_n e_3)}\ge0
       \quad\Longleftrightarrow\quad \text{完整 C}.
 \quad}
$$
还需 [02 的回归正泛函 (7)][return] 和 [07 的固定点选择][select] 等较长候选链。其机制是[径向守恒 (3)–(8)](axis.md)把极化比较的差写成有界函数的伸缩导数与有固定符号的迹项。分母正，阶为 $n^{-6+o(1)}$。分子在足够大距离非负将是充分条件。折叠后它恰为同一对异色簇两处接触的同向、反向概率之差乘四。[偏差稿 (5)](bias.md)已给两项比趋一的正幂余量，仍然不够。全温逐边界源非负有反例，临界平均仍开放。只读最近邻的另一条直接判据见[比值 (1)–(4)](ratio.md)，其中非负法向横面和仍须证明相对于水平剪切横面和趋零。

更强的[原格总和 (1)](sum.md)不借回归测度。对同一 $F$，任意大整数 $N>M$，
$$
       \sum_{M\le n<N} n^5 E F(0)F(n(e_1+e_3))
        =-\frac{l_F^2}{48}\sum_{M\le n<N} n^5 C_{\rm tr}(n,0)+O(1).
$$
误差与区间长度无关。左边已得统一上界，再证从某个固定 $M$ 起沿任一无界的上端序列有下界，就足以使真迹平方在对数尺度上可和，从而消去六次主项。没有取得这个下界。

同一总和也可从无源电流穿过一个平面的奇偶记录读取。[亲合度 (2)](affinity.md)和[平面对偶 (1)–(5)](dual.md)在所列原格候选下给精确恒等式。插入一层串联的中间自旋，奇偶记录翻动任意有限集合后与原律的 Hellinger 亲合度，恰是该集合的中间层磁矩。奇数翻转与原律相互奇异，偶数翻转等价。只用相邻交换的有界读数，[零频 (6)](parity.md)将所需上界改为一个非负谱的四阶余项上界。仍欠此估计。

还有[二边割 (2)、(6)–(7)](cycle.md)的原格版本。同一份无源图中，若两条指定蓝边合删才能切开分量，就沿共同圈读相对方向。加权的同向次数减反向次数给同一迹和。每条带根边所在的类在面上只有指数尾的边数，类内距离的四次矩仍在每一大档至少按正幂增长。需要用相对方向的消去。[模四流 (2)](flow.md)给所有互异边矩，但散度也只在模四意义下消失。

[一枚窗 (1)–(5)](generic.md) 还有一个只读一对零场根的反测。按 $\mu(a,b)\propto w(a/R)w(b/R)E\sigma_a\sigma_b$ 抽根对，在双流 $(ab,\varnothing)$ 上删掉根分量。用[接受稿 (5)](accept.md) 的平方配分比和位置权 $-x\cdot\nabla\log w(x)$ 作协方差，恰得方差归一磁窗的对数矩母函数的尺度导数。若 C 失败，在该稿所列候选下，对给定一参数窗族的每个充分小而固定的正参数，同一协方差都需反复变号并远离零。此量虽只抽一对根，配分比仍含全部阶。没有证得它的符号。

还有一个只用有限个实正源的[带速率判据 (1)–(4)](mask.md)。在单位立方 $Q$ 内以 $Y=u_R\sum_{x/R\in Q}\sigma_x$、$E(\sinh Y/Y)=2$ 定出 $u_R$。用一张固定有限的子区域表，各区域内加 $2u_R$，比较 $R=2^j$ 与 $2R,3R$ 时的对数矩母函数。每个倍率只取正、负两种偏差最大值中较小的一个，二者再取较大值 $d_j$。这份量趋零即可给真实迹的小量。$\sum d_j<\infty$ 已够完整 C，$\sum j d_j<\infty$ 还给纯幂。[单值加强 (1)–(3)](level.md)还允许改成 $\log E e^Y=1$ 定标，或者固定任一正值。表的存在是非显式的。未取得所需方向比较。

另一个定标完全消去的版本是[对数纵横比 (1)–(8)](log.md)。对上面的 $F$ 取 $R_1(n)=-E F(0)F(ne_1)/E F(0)F(ne_3)$，再用两份独立样本替代方格的两行，给出只用磁二点的 $R_\infty(n)$。在上述候选下，$\limsup R_1/R_\infty\le1$ 等价于 C。取对数再以 $1/n$ 求和，贴镜侧有非负迹项和平方项，独立侧只有相反号的平方项，两边均允许有界端点。进一步由[原格应力伸缩 (1)–(9)](weight.md)，两份对数之差的 $1/n$ 加权和在任意 $[M,N)$ 内，与 $\mathcal S(M,N)=\sum_{M\le n<N}n^5 C_{\rm tr}(n,0)$ 双向比较，另有与区间长度无关的有界误差。加入选择与速度候选后，固定 $M$ 只沿某个无界 $N$ 序列取得上盖就等价于 C。仍未证明纵横比的所需上界。

## 为什么还要核实物理识别

[单端自由度 (1)–(4)](freedom.md)给出一个直接反测。保持全部单端磁 Ward 公式，甚至另要求张量二点的连续分离核守恒并在张量内部反射正，仍能在题定原格上把普通迹二点做成**每个非零距离恒零**，或做成 $12u^2|x|^{-6}/\pi^2$，其中 $u\ne0$ 任意。这里特意改了和磁单端测试正交的部分，用了整份原格协方差。不能据此宣布得到物理迹的小量。若要求磁多项式和应力在同一反射二次型中非负，应力反射平方至少是由磁混合项恢复的指定值；若应力还属于磁多项式的反射闭包，就只能取等号。固定原格函数可以读过反射面，原态反射正性不会自动给出这个联合条件。

## 改换对象会怎样

* 对逐键改变对数长度、且键强在单位处导数非零的裸热响应，取 $E_x=\sum_{|d|=1}(\sigma_x\sigma_{x+d}-q_1)$。此类迹与 $E_x$ 成非零常数比。[热键稿的短证](bond.md#只用公开磁不等式的短证) 用公开磁不等式给横键 $\limsup n^5 H_2(n)>0$，由 GKS 即排除该迹的 $o(n^{-6})$。同稿 (1),(9) 的加强手证还给所有充分大 $n$ 的 $c n^{-4}$ 下界。这个对象没有被定为平移 Ward 应力。
* 反之，对平移协变的**固定有限模板、翻号偶、对称**格点张量，若每列的逐站离散散度在给定某固定盒外全部自旋后精确为零，[切片转移](charge.md)和[格点守恒 (7)–(9)](local.md)给双旋度加常量及接触，故相对刚体平移荷严格为零。配合[红外小量](infrared.md)等原格输入，所有分量都得到分离 $o(r^{-6})$。此结论成立的对象没有所需荷。只在极限中守恒的应力不受这条格点排除支配。

## 改用均匀弱磁场检验

保留零场定出的张量，再单独改变检验态。令 $h$ 为直接进入 Gibbs 指数的均匀磁源，$m(h)=E_h\sigma_0$，$p(h)=\int_0^h m(u)\,du$。[压强 (1)–(7)](equation.md)及[实背景 (2)](background.md)给出
$$
    E_h\operatorname{tr}\mathbb T
      =3[p(h)-hm(h)]+O((hm(h))^{1+\epsilon'})
                 \quad(h\to0,\ h\ne0).
$$
主项严格为负，绝对值与 $hm(h)$ 同阶。若 C 成立，$-E_h\operatorname{tr}\mathbb T/(hm(h))\to\Delta_\sigma$。这个负号依赖于选定的零磁增益，涉及真实非零场下的单点均值，未给零场的分离二点定阶下界。

用[正场质量隙下的二阶上盖](susceptibility.md)，在充分小的 $h>0$ 时还有
$$
       \sum_x\operatorname{Cov}_h(\Theta^\circ(0),\sigma_x)
                    =-3h m'(h)+O(m(h)(hm(h))^\epsilon).
$$
这里 $\Theta^\circ$ 用[接触常数 (1)](coefficient.md)的版本。主项严格负且与 $m(h)$ 同阶。[径向检验 (1)–(5)](radial.md)还允许在和中加任意固定非零非负非增光滑紧支径向窗 $\psi(|x|/R)$，其中 $hR^3\sqrt{q_{\lfloor R\rfloor}}$ 留在正紧段。仍有严格负号和同阶上、下界，保留磁接触，主项一般要另加剪切的加权和。按[振幅 (1)–(3)](amplitude.md)，在已有 C 后，纯幂振幅等价于 $\int_0^{h_0} E_h(\Theta^\circ+\Delta_\sigma V)/(h p(h))\,dh$ 作为有号反常积分收敛，其中 $V$ 是同稿指定的一站接触。此积分的收敛仍待证。

[单磁伸缩荷 (1)–(8)](flux.md)把磁点附近一整球的带接触迹响应换成球外定号的剪切和。把另一枚磁点送到无穷远后，球内响应的负值在所有大尺度都与一同阶。[斜率 (1)](slope.md)给出它和磁二点局部对数斜率之差的定量上界。共形情形这份球内响应仍趋于 $-\Delta_\sigma$，不能用来反驳分离迹消失。

## 对三维 Ising CFT 的意义

若取得第一种全距小量，按上列候选得全体切线固定。要从此得到全格距选择，另用 [07 的共轭与局部长度][select]，排除在不同固定点之间无限慢漂移。选择后，任意非零弱收敛列的单位比可再抽取到正有限常数。比值趋零违反非零性，趋无穷则违反紧性，由正探针二阶下盖和 Wick 四阶界可见。这样覆盖 C 的第二量词。C 反向给唯一归一切线，故该切线固定。沿同一律取得 A、B 的 OS 及非高斯见证，再用[迹判据][trace]和严格磁幂，便有物理上由指定磁场生成的非高斯共形极限，$1/2<\Delta_\sigma<3/4$。没有由此声称已分类所有局域场、确定其他格模型的普适性或算出精确指数。

Atlas #13 还要纯幂振幅。归一化极限唯一给 $q_{\lfloor sR\rfloor}/q_{\lfloor R\rfloor}\to s^{-2\Delta_\sigma}$，仍容许非恒定缓变因子。再证 $R^{2\Delta_\sigma}q_{\lfloor R\rfloor}\to A\in(0,\infty)$ 时，取 $c=A^{-1/2}$ 就满足题面单位。[速度稿](speed.md) 有一条独立的充分条件，专指该稿以足够大截断参数取的**报告面函数** $F_{\rm rep}$。若其法向自配对为 $O(n^{-6}(\log n)^{-p})$，则 $p>2$ 足以得 C，$p>4$ 还够纯幂及 #13。[原函数 (6)](primitive.md)另证了指定对象间的带速率比较。

更简单的速度条件只用最近邻。写 $P_i(x)=\sigma_x(\sigma_{x+e_i}+\sigma_{x-e_i})/2$，$D=P_3-(P_1+P_2)/2$，
$$
           S_D(n)=\sum_{y\in\mathbb Z^2} E[D(0)D((y,n))].
$$
[横面稿 (1)–(9)](area.md)给 $0\le S_D(n)\le C n^{-4}$，而 $S_D(n)=o(n^{-4})$ 恰好检测全体切线无迹。若 $S_D(n)=O(n^{-4}(\log n)^{-p})$，在 $p>2$ 可得完整 C，$p>4$ 还给 Atlas #13。也可只用一条轴上的[二阶行列式 (1)–(6)](minimum.md)，将这里的四次幂换为十六次幂即可。带对数幂的两项推论不需要 07 的排漂移，需保留上述单元、峰列、角阶和强核等候选。**目前没有证明所需对数增益，连六次主项能否消失也尚未解决。**

还有一个只测一份固定有界函数的判据。令 $\xi$ 为零层自旋，$f=\sum_{t\ge2}tE[D(0,t)\mid\xi]$。由[面函数](density.md)和[面压强](surface.md)，
$$
  \lim_{\lambda\to0}\frac2{\lambda^2}\lim_{R\to\infty}
       \frac1{R^2}\log E\exp\!\left(\lambda
               \sum_{x\in [0,R)^2\cap\mathbb Z^2}\tau_x f\right)
       =\sum_{s,t\ge2} st S_D(s+t) \in [0,+\infty].
$$
右边有限已够全距真迹小量。在包括 07 的上述候选下，它与完整 C 等价。Lacia 没有证明该和有限。将 $D$ 换成水平剪切 $P_1-P_2$，同一模型的右侧必发散。

[C]: ../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限
[D]: ../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#d-尺度协变的量子场论
[ab]: ../../../../../research-task/task/research-swarm/ising/result.md#lean
[fourth]: ../../../../../research-task/task/research-swarm/ising/result.md#positive-fourth
[stress]: ../../../../../Topic/ising-model-cache/research/critical-3d-ising-stress-reconstruction/input/problem.md
[contact]: ../20261211-conformal-locality/stress/contact.md
[trace]: ../20261211-conformal-locality/stress/trace.md
[compact]: ../20261211-conformal-locality/trace/compact.md
[mass]: ../20261211-conformal-locality/choice/comparison/mass.md
[rank]: ../20261211-scale-rigidity/mirror/stress.md
[positive]: ../20261211-scale-rigidity/mirror/positive.md
[kernel]: ../20261211-tangent-uniqueness/box/kernel.md
[excursion]: ../20261211-ising-c4-08-even-spectrum/screen/excursion.md
[select]: ../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[return]: ../20261211-ising-c4-02-entropy/balance/return.md
