# 原格迹的一次方与场律变差

Lacia，`ising-trace`。条件推导，正文依赖另列。上游取 `9e928d817caae81fef916d128451eaac71e89860`。这里不把各项候选当成独立已验证事实。目标是在给出一个能证明的衰减率时，区分能否越过整场选择和纯幂定标两道门槛。

下文 $F$ 是[面函数 (4)][face]，$C(n)=E F F_{n,0}$。$C(n)$ 是固定原格的二点。无参的 C 指 [Comparator C][target]。选足够大的固定 $a_*$ 于[单元 (2)][cell] 和 $F$，具体余量见下。记

$$
      d_j=2^{3j}\sqrt{C(2^j)},\qquad t_j=j\log 2 .
$$

在[单元稿][cell]的候选前提外，加上 t16w [峰列的外侧检出 (1)–(4)][peak] 及 [归一化微分 (1)][isolate] 所用输入，则有以下结论。

1. $\sum_{j\ge1} d_j<\infty$ 足以推出完整 C。等价的前件是 $\sum_{n\ge1} n^2\sqrt{C(n)}<\infty$。
2. $\sum_{j\ge1} j d_j<\infty$ 还给出母题的纯幂振幅。在同一极限上使用 [迹判据][trace] 及其共形提升、OS 和 B 的已核验见证、严格滑动幂，即给 [#13 原题][atlas]。特别地 $C(n)\le C_0 n^{-6}(\log n)^{-p}$ 中 $p>2$ 足以做第一步，$p>4$ 足以做第二步。这里不需要在伸缩协变切线上排除三维偶标量。
3. 再用 07 [有限阶共轭][select]、[局部停留 (3)][stay] 和 t16w [整体检出][detect] 等后述候选，若 C 成立，则存在 $0<r<1$ 使 $\sum_j d_j^r<\infty$。从而在这组较强前提下，$d_j\to0$、$\sum_j d_j<\infty$、$\sum_j d_j^2<\infty$ 和 C 等价。后一平方和等价于 [面函数 (9)][face] 中 $\|(I-P)^{-3}F\|_2<\infty$。这条加强使用实际模型的运动规律，一般正谱没有这个等价。

三项均未给出本模型上前件的证明。第 1、2 项无需用第 3 项的解析分块与局部势。

## 定量去拼接

给定 $N>0$ 可选 $a_*$ 足够大，使一切 $|x|\asymp R$ 下，$F_x$ 表整格平移，有

$$
 R^6\, |E F F_x-E A_R(0)A_R(x)|\le C_N(\log R)^{-N}.               \tag{1}
$$

这是[面函数 (2)][face] 的原格间加强，未定量比较 $X_R$ 和某一条极限场。先交换端点使法向非负。取 $t=\log R$，选 $K>N+2$ 使 $K\min(3,m-3)>N+1$。按该稿 (7b) 只留 $Rt^{-K}\le D_i,D_j\le Rt^K$，在 $R^6$ 单位下误差 $O(t^{-N-1})$。对所有保留档，$s(D_i)/R\le C t^{-a_*+K}$，$R/s(D_i)\le C t^{a_*+K}$，截断半径 $O(Rt^{K-a_*/2})$。取 $a_*>2K+2$、$(a_*-K)\eta>N+3$，在 [window (6)][window] 中的任意阶两项取足够大幂。因此在宽度 $\epsilon R$ 的窗上把 $A_{D_i}$ 改成 $A_R$，差投到本窗四倍盒边界的上确界至多 $C t^{-N-2}\|H\|_{C^2}$。对另一端只用 $O(1)$ 上盖。所有 (7) 中心距离至少 $cR$。用[单元第二步][cell] 的同一去窗，保留 $c'R$ 的镜间余量即可，一端带差的点配对在 $R^6$ 单位下仍至多 $C t^{-N-2}$。保留档对共 $O((1+\log t)^2)$ 个。

此时可直接对原格函数 $E A_R(0)A_R(x)$ 望远镜。低端 $Q(\tau_{D_{\min}})-I$ 的误差由 $m$ 次格差分上盖，乘 $R^6$ 后为 $O(t^{-mK})$。高端每份平移至少 $2D_{\max}\gtrsim R t^K$，用宽度 $\epsilon D_{\max}$ 的 [window (6)][window] 再去窗，上盖 $C D_{\max}^{-6}$。这只要求 $D_{\max}/s(R)$ 在固定对数幂范围。故 (1) 成立。对档间任意交叉公式也可同样取近似。以上只在可比距离上比较各个**原格**读数，并未从定性弱收敛推出一个速度。

## 峰的反射检出

取

$$
 a(t)=\sup_{\|H\|_{C^6}\le1}\left\|
       E\left[\sum_z H(z/e^t)A_{e^t}(z)\mid \mathcal E_{e^t,0}\right]
                                           \right\|_2
$$

为 [window (7)][window]，$H$ 光滑紧支在单位开立方，$\mathcal E$ 读四倍盒外。取 (1) 的 $N>10$，并把 $a_*$ 再增大到满足 [probe (3)][probe] 的余量。存在 $M,c,t_0$ 使 $s\ge t_0$ 时，只要

$$
       a(s)\ge s^{-3},\qquad
       \sup_{|w|\le M} a(s+w)\le 2a(s),                             \tag{2}
$$

就有 $d_{\lfloor s/\log 2\rfloor}\ge c\,a(s)$。

若否，取 $M=i,c=1/i,s_i\to\infty$ 的反例列。记 $R_i=e^{s_i}$、$a_i=a(s_i)$。由 [峰列 (2)–(4)][peak]，取一条实际磁场切线，在固定分离窗下 $O_i(H)=\sum H(z/R_i) A_{R_i}(z)/a_i$ 给出非零外侧插入 $O$。这里该稿 (1) 中系数一改成二。全部固定小片有 $L^2$ 局部壳代表，费用至多常数倍的 $C^6$ 范数。非零性来自微观内外相对密度核的强收敛，不能只用弱紧性。这里没有使用径向谱或已知尺度律。

任意 $n\ge\lfloor R_i\rfloor$，由 $C(n)$ 单调及反例条件，$R_i^6 C(n)=o(a_i^2)$。取 $n=\lceil 2R_i\rceil$，由 (1) 得

$$
        R_i^6 E A_{R_i}(0) A_{R_i}(ne_1)=o(a_i^2).                 \tag{3}
$$

取零点附近一枚小窗 $H$，另取全部支撑在 $x_1>4$ 的磁积。在 $x_1$ 约 $2R_i$ 的格镜反射，用 Cauchy 逐站估计。每个 $A_{R_i}(z)$ 的反射自配对距离至少 $n$，故由该**固定**单元的面转移正性及 (3)，反射范数为 $o(a_i R_i^{-3})$。磁积的反射范数由其普通二次范数控制。对 $z$ 求和得 $O(H)$ 对这种单侧磁积为零。

说明这已违反外侧非零。$O$ 在任何小片上有 $L^2$ 局部壳代表，平移小片可使用同一代表平移。对分离的磁窗也可选各自的壳代表。逐一平移这些代表时，在小邻域内所有替换同时有效，因壳之间仍有余量。按 [stress/kernel 的分方向半群论证][kernel]，这类配对在各个中心联合实解析。仅 $O$ 所在的一个代表是二次可积，其余可有界，故任意切开的一侧仍有足够的二次范数。用 $C^6$ 的紧支八阶原函数表示一维点质量，三坐标分别卷积并将导数放在平移参数上，可识别分离点解析核。此处只使用连续磁场的各平面反射正性，无须预知 $O$ 有旋转标量性。固定阶互异点构形连通，核于是恒零。固定 $H$ 时，外侧磁积可能在磁腿之间出现碰撞，但由相对密度上盖和一份壳代表的一阶范数，绝对磁矩由通常配对上盖控制，磁腿对角无质量。具体地在极限把磁窗以小方片的非负单位分割拆开，把含相交或相邻一对的小窗乘积先求和再取 $L^2$。平方展开后，每一磁腿上的测试可取绝对值，由磁矩的正测度性质及 Wick 上盖，全部此类项为 $2n$ 阶的局部可积配对核在至少一对相距 $O(\epsilon)$ 的集合上的积分上盖，故趋零。与 $O(H)$ 的 $L^2$ 壳代表配对即可。故全部外磁积配对都为零。由磁窗指数矩及柱函数稠密，外侧读数全为零，与 [peak (4)][peak] 矛盾。得 (2) 的结论。

## 速度估计与振幅

反复走至 $M$ 邻域内一个大于两倍的 $a$，直至 $a(s)<s^{-3}$ 或满足 (2)。起点 $t$ 大时过程在 $O(\log t)$ 步内停止，因为在下阈值以上开始而 $a$ 有界。停止位置 $s=t+O(\log t)$，途中无须 $a$ 连续。由总步数至少 $|t-s|/M$ 可得某个 $\rho>0$ 使

$$
            a(t)\le C\left[t^{-3}
                       +\sup_{j\ge1}e^{-\rho|t-t_j|}d_j\right].     \tag{4}
$$

对固定分离双窗 $u,v$ 非负非零，写 $M_R(f)=R^{-3}\sum_z \sigma_z f(z/R)$，$D(R)=E M_R(u)M_R(v)$，
$L_{\mathbf h}(t)=D(R)^{-k/2}E\prod_{l=1}^k M_R(h_l)$。由 [isolation (1)][isolate] 的原格微分估计，在 (4) 中再卷积一次指数权，减小 $\rho$ 后有

$$
       |L_{\mathbf h}'(t)|\le C_{\mathbf h}
                   \left[t^{-3}+\sup_j e^{-\rho|t-t_j|} d_j\right]. \tag{5}
$$

这里把原稿的 $t^{-2}$ 改为 $t^{-3}$ 只需在 [probe (3)–(6)][probe] 和 [isolation (2)][isolate] 的辅助参数中将所有 $t$ 的幂改为 $(t^2)$ 的同次幂，包括选定 $a_*$ 时乘二。$a(t)$ 仍按真实对数半径计算，$a(\log r)$ 仍在相邻的 $\log r=t+O(\log t)$ 取值。误差底项成为 $t^{-4}$，与 (4) 合并给 (5)。保持紧支、正分离余量和有限阶光滑上盖时常数一致。微分中必须保留同腿磁接触的抵消，正是使用该稿的原因。

若 $\sum_j d_j<\infty$，(5) 可积，全部分离归一磁矩收敛。Wick 上盖排除对角质量，二阶半范数及高阶矩上盖允许截断到 Schwartz，有限维指数矩给矩决定性。用场律紧性和标准差单位可比性给出全网格非零收敛。任意正单位下弱收敛的非零列，其相对单位不能趋零或无穷，由非零极限及紧性即得；再抽相对单位的收敛子列得同一场的正常数倍。这里 $D(R)^{-1/2}$ 可在有限小半径随意延为正数。得到完整 C。由 $C(n)$ 单调在二幂块求和即得第 1 项的等价前件。

若 $\sum j d_j<\infty$，(5) 乘 $t$ 后仍可积。令 $u^{(l)}(x)=l^{-3}u(x/l)$，$v$ 同样。$L_{u^{(l)},v^{(l)}}(t)=D(lR)/D(R)$，$1\le l\le2$ 一致。由 C 下的归一化伸缩律，其极限是 $l^{-2\Delta}$。从 $t$ 到无穷积分 (5)，所得比值误差在 $t=k\log2$ 可和，且对 $l$ 一致。故 $\log(R^{2\Delta}D(R))$ 在二幂时刻收敛，任意两倍间的额外误差趋零。其极限为有限实数。设 $A>0$ 为 $R^{2\Delta}D(R)$ 的极限除以 $\iint u(x)v(y)|x-y|^{-2\Delta}dxdy$。则纯幂磁场常数是 $A^{-1/2}$。同一全律中的非高斯性用 B 及单位比较，分离核共形性由 [trace][trace]，维数由 [严格滑动幂](../20261211-tangent-uniqueness/rigidity/upper.md) 在 $(1/2,3/4)$ 中。故得第 2 项。

## 用回程估计加强必要条件

本节另用 07 [局部停留][stay] 的较强 $r<1$ 版本、t16w [speed (3)–(5)][speed] 的峰列检出及其上游。这一依赖更重。设 C 成立，则全部实际归一切线是同一伸缩不动点。取停留稿所用固定 $b>1$ 和时刻 $s_h=\log R_0+h\log b$。对每个固定分离磁积，$L_{\mathbf h}(s_{h+1})-L_{\mathbf h}(s_h)$ 属于 $\ell^r$，因为任意晚的有限段都在适用邻域，常数不依赖终点。中心采样与格站坐标的偏移为 $O(e^{-s_h})$，由光滑性和 Wick 上盖可和。

以下用固定有限组 $b$ 倍率差的最大值检出带权峰。按 [speed 的有限组证明][speed]，极限切线已经有尺度律，故无需该稿以二、三倍差来先取得这一假设。[speed (4)–(5)][speed] 的环带余量在全部相邻尺度需要统一指数上盖，故这里加强 (2) 的固定窗条件。

固定小 $\rho>0$，取满足 $a(s)\ge s^{-3}$、$a(s+w)\le 2e^{\rho |w|}a(s)$ 对所有允许 $w$ 的位置。若对任意小 $\rho$ 都无固定有限表和检出常数，取 $\rho_i\downarrow0$ 的反例。峰列的局部费用在每个固定倍率上的上极限至多两倍，故 [双向谱](../20261211-conformal-locality/choice/drift/spectrum.md) 仍给非零维数三偶标量 $v$。令 $\rho_i<\min(\zeta/2,\alpha)$，则任一固定近、远截断以外的总余量除 $a(s)$ 至多 $C(\tau^{\zeta/2}+L^{-\alpha})$ 加 $o(1)$，来自 [isolation][isolate] 中半径 $u$ 的 $u^\zeta$ 及 $u^{-2\alpha}$ 余量。选定的 $t^{-4}$ 底项除 $a(s)$ 也趋零。故 [speed (4)–(5)][speed] 的归一磁矩导数除 $a(s)$ 在每个固定有界平移区间趋于常数 $L_v(\mathbf h)$。对包含 $s$ 的整步区间积分，得到 $(\log b)L_v(\mathbf h)=0$ 对全部 $\mathbf h$，由 [speed (5)][speed] 和 [整体检出][detect] 矛盾。

取已获固定 $\rho$，上确界 $\sup_s e^{-\rho|s-t|}a(s)$ 超过 $C t^{-3}$ 时，其 $3/4$ 近似实现点必晚且满足上述带权条件，因 $e^{-\rho|s-t|}s^{-3}\le C' t^{-3}$。因此 (4) 右侧可改用这些倍率差的指数包络。必要时将 $r$ 增大至 $(1/2,1)$。得到

$$
       \sum_h\sup_{s_h\le t\le s_{h+1}}a(t)^r<\infty .              \tag{6}
$$

最后由 [window (7)][window]，把两份小窗投到各自四倍边界时，$L^2$ 范数可取 $C(a(t+\log\epsilon)+t^{-5})\|H\|_{C^6}$，$t=\log R$，$\epsilon$ 是固定小片宽度。换到同一 $A_R$ 只付 [window (6)][window] 的误差，$a_*$ 取得足够大。用 [单元第二步][cell] 的各方向差分论证，(5) 型点质量分解改成八阶，用 $\prod_{j=1}^7(t+ja)/7!$ 取代三次多项式，得到一致 $C^6$ 窗。反射向量只需这两端的普通二次范数。故 $R^6 E A_R(0) A_R(R e_1)$ 至多 $C(a(t+\log\epsilon)+t^{-5})^2$，取 $R=2^j$。由 (1)、(6) 得 $\sum d_j^r<\infty$。反向由第 1 项，或从 $d_j\to0$ 用 [单元稿][cell]、[面函数][face]、[迹判据][trace] 及 07 [排慢漂][select]。这才得到第 3 项。没有从 $o(n^{-6})$ 直接推纯幂振幅。

[face]: plane.md
[cell]: cell.md
[target]: ../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限
[atlas]: ../../problem.md
[peak]: ../20261211-conformal-locality/choice/drift/peak.md
[window]: ../20261211-conformal-locality/choice/drift/window.md
[probe]: ../20261211-conformal-locality/choice/drift/probe.md
[isolate]: ../20261211-conformal-locality/choice/drift/isolation.md
[trace]: ../20261211-conformal-locality/stress/trace.md
[kernel]: ../20261211-conformal-locality/stress/kernel.md
[select]: ../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[stay]: ../20261211-ising-c4-07-radial-comparison/orbit/length.md
[detect]: ../20261211-conformal-locality/choice/variation/injective.md
[speed]: ../20261211-conformal-locality/choice/variation/speed.md
