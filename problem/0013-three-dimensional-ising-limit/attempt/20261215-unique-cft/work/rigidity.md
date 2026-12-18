# 从取等场到局部无漂移

沿用[本次目标](../ATTEMPT.md)、[取等集与局部端点 (2)](../../20261214-absolute-magnetization/work/landing.md)和[势的上盖与端值](../../20261214-absolute-magnetization/work/closure.md)。记固定探针方差为一的磁律为 $Y_t$，$t=\log R$。$K$ 是紧的聚点集，$G\subset K$ 是取等场的闭集。本文给出两个彼此独立的充分条件。用于实际临界原格的未证输入见末节。

## 条件性结论与核对顺序

[固定弧收尾 (4)](rigidity-close.md)给出一份新的条件性纸面证明。假定下列实模型输入，它可从**每一枚实际取等场**旁的解析分块推出局部无漂移。没有要求全部切线先各自有尺度律。此前的 07 [全阶源共轭](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)和[形式势实现](../../20261211-ising-c4-07-radial-comparison/drift/potential.md)均不作这份推导的前件。这里仍有实模型前件、有限环推导、解析几何步骤需要逐项验证，不能作已证 Lean 结果使用。

| 核对顺序 | 所得结论 |
| --- | --- |
| [后验](rigidity-posterior.md)、[整格平移](rigidity-shift.md)、[分离差分](rigidity-smooth.md) | 给定粗字母后逆向读一个小区域，在模常数读数上收缩。构造有限环固定期望，取得位置一致的多项式界与任意高差分。 |
| [线性谱](rigidity-spectrum.md)、[初级态](rigidity-primary.md) | 球面伸缩和整胞周期求积给单位圆上只有半单的一。该空间与能量三的翻号偶初级标量同构。 |
| [远处不可见读数](rigidity-null.md)、[一次标记](rigidity-mark.md) | 条件到远盒外后快降的读数可逐层提升。用其商空间建立同时传递径向标记和分块微分的有限矩阵。 |
| [分离核](rigidity-profile.md)、[外部](rigidity-far.md) | 不用非零参数下的场论，逐阶从格点构造分离光滑核、短距展开和内外求积界。 |
| [沿弧一次响应](rigidity-arc.md)、[单腿系数](rigidity-flux.md)、[Ward 归纳](rigidity-induction.md) | 沿复形式固定弧只微分一次 Gibbs 期望。三点式定出每枚标记的矩阵变化。固定同一内半径，用相邻外倍率的线性组合消去低能幂项。 |
| [反对称差上盖](rigidity-close.md)、[局部长度](rigidity-curl.md) | 对所有复弧同时取系数，整依赖加有限维解析逼近得到反对称差上盖。对局部一形式用锥收缩与梯度不等式，得到可求和的步长。 |

另有不依赖上述整链的备选量词。[实际段](rigidity-actual.md)只要求每个实际步骤上有随残差受控的配对。[标记传递](rigidity-pass.md)允许冗余标记与核方向。[两窗 Ward](rigidity-ward.md)用十个生成元的有限线性组合检验配对对称性。[固定环](rigidity-jet.md)陈述更强的一般有限环自伴条件，沿弧收尾只用它的解析图和有限环定义。

## 原格输入的进展

[格面薄层](rigidity-collar.md)与[双磁窗](rigidity-transfer.md)给出了在任意磁弱极限上抽共同耦合、恢复完整双端密度并证明其局部可测的 Lean 路线。它覆盖任意正距的最大范数内外框。沿这一耦合，[固定磁窗](rigidity-finite.md)用有限组非负磁测试统一逼近任意有界奇读数的跨圈预测。先前的[双端报告](rigidity-kernel.md)可作另一条纸面推导。[逐字母选择](rigidity-letter.md)处理另一项任务，经固定格胞分离估计后，[硬钉填缝](rigidity-seam.md)用远端权重的条件对比控制整圈剩余格站。这些结论只涉及底层原格估计。上表的解析图、变形谱与局部无漂移仍需分别构造和验证。

## 取等场上的辅助步骤

[单臂拼合](rigidity-aperture.md)给出脉冲表的两侧接缝与盘外侧的拼合法。[正有界带](rigidity-level.md)从常数填缝、反单调、正距加法和递降连续性直接证明角轮廓的最大最小加法。它没有处理无界二次轮廓的恢复。

## 一张势的临界值

取口径序列 $\epsilon_j\downarrow0$，在整数时刻记 $M_j(n)=M_{\epsilon_j}(n)$。设对每个 $j$，在 $n\ge T_j$ 时有

$$
  M_j(n)\le B_j<\infty,\qquad
  M_j(n+1)-M_j(n)\ge-\delta_j,\qquad
  1\le L_j\to\infty,\quad L_j\delta_j\to0.
$$

$L_j$ 取整数，$T_j\to\infty$。使用如下两个条件。

* 若 $K\setminus G\ne\varnothing$，则有固定 $d>0$，对所有充分大 $j$，存在无穷多个 $n$ 使 $M_j(n+1)-M_j(n)\ge d$。
* 对任意子列和 $n_j\ge T_j+L_j$，若 $\sup_{|s|\le L_j}|M_j(n_j+s)-M_j(n_j)|\to0$，则 $M_j(n_j)$ 有进一步子列收敛到某个 $c(Q)$，$Q\in G$。

第一条在有连续时间的严格增量和有界平移稳定性时由一段固定长的偏离得到。确实在每次偏离时有长度至多一、长度有共同正下界的严格增量段，其中至少一半落在某个单位格内，补足该整格的损失至多 $\delta_j$。第二条从[端值 (3)](../../20261214-absolute-magnetization/work/closure.md)取得时，整数 $L_j$ 可取原文所需窗口长度再加四。由连续时间的单侧速度下盖，整数之间的摆幅至多为端差绝对值加 $2\delta_j$，用中间一格的微分中值定理即得导数趋零的时刻。这样无需对每个落在 $G$ 上的原格序列都宣布势值收敛。

**引理。** 若 $K\setminus G\ne\varnothing$，则实数集 $c(G)$ 含有长度至少 $d/2$ 的闭区间。

固定大 $j$，按大小排列满足第一条的整数。相邻两次严格增量之间必有任意晚的间隙 $[a_j,b_j]$ 使 $M_j(a_j)-M_j(b_j)\ge d/2$。否则从某个时刻起每次相邻访问的起点间净增至少 $d/2$，与上界 $B_j$ 矛盾。取一个此类间隙。以下为简洁写 $M,L,\delta$。

在间隙取最大值时刻 $p$，再在 $[p,b_j]$ 取最小值时刻 $q$，于是 $M(p)-M(q)\ge d/2$ 而 $q-p\ge d/(2\delta)$。当 $\delta=0$ 时已直接矛盾。对充分大 $j$，$[p,p+2L]$ 上 $M(p)-2L\delta\le M\le M(p)$，$[q-2L,q]$ 上 $M(q)\le M\le M(q)+2L\delta$。用第二条先后抽取端点，共同子列上 $M(p)\to u,\ M(q)\to v$，$u,v\in c(G)$ 且 $u-v\ge d/2$。这里不需下界或不同 $j$ 之间的共同上界。

固定 $v<r<u$。在 $[p,q]$ 中取首次 $M(w)\le r$ 的整数 $w$。充分大时 $M(p)>r+2L\delta$，故 $w>p+2L$。对 $w-2L\le s<w$ 有

$$
    r<M(s)\le M(w)+(w-s)\delta\le r+2L\delta,\qquad
    r-\delta<M(w)\le r.
$$

中心 $w-L$ 的极限值是 $r$，窗口摆幅趋于零。第二条给 $r\in c(G)$。这是逐个 $r$ 取进一步子列，不要求同一批磁律极限同时适用于所有水平。证毕。

**推论。** $c(G)$ 无内点时 $K\subset G$。若再有一族分离 $G$ 的连续实读数，每个读数在 $G$ 上的像均无内点，则 $K$ 是单点。事实上 $K$ 连通，任一读数在 $K$ 上的像是实区间，故为单点。特别地，$G$ 可数就足够，完全不需先证明临界值函数 $c$ 连续。仅有 $G$ 全不连通并不保证 $c(G)$ 无内点，Cantor 集的连续像也可能是区间。

## 局部端点的标量证书

若上述无内点输入不可得，可直接验证[局部端点 (2)](../../20261214-absolute-magnetization/work/landing.md)。在某一 $Q$ 的邻域 $U$，固定一族连续实读数 $A$，能在 $G\cap U$ 上分离场律。以下条件允许各 $A$ 分别选步长 $h>0$ 和误差函数。对充分晚且 $Y_{[t,t+h]}\subset U$ 时，要求

$$
\begin{aligned}
  A(Y_{t+h})-A(Y_t)&\le B_+(t+h)-B_+(t)+r(t),\\
  A(Y_t)-A(Y_{t+h})&\le B_-(t+h)-B_-(t)+r(t).
\end{aligned}
$$

其中 $\lim_{t_0\to\infty}\sup_{t\ge t_0}\sum_{k\ge0}|r(t+kh)|=0$，且每个 $B_\pm$ 沿晚期趋于 $G\cap U$ 中某一点的端列趋零。逐项相加，由取等场的有界时间平移固定性，右端不足一步时移回最后一个整步，不改末端极限。两端读数相同，故场律相同。只验证一侧时还可用两张不同的证书或改一组分离读数来定反向。

在逐点有全局定量误差时，只需检验符号型差分。令 $S_p(e)=\operatorname{sgn}(e)|e|^{1-p}$，$0<p<1$。对任意 $u<v$，

$$
 S_p(v)-S_p(u)\ge(1-p)\frac{v-u}{\max(|u|,|v|)^p}.
$$

这由分段积分得到，包括跨越零的一步。因此若沿任意所需离散轨道段，存在实数 $E_i$、$v_i\ge0$，满足

$$
 E_{i+1}-E_i\ge a v_i^2,\qquad
 \max(|E_i|,|E_{i+1}|)^p\le b v_i,\qquad
 |A_{i+1}-A_i|\le C v_i+|r_i|,
$$

则可同时用 $B_+=B_-=\frac{bC}{(1-p)a}S_p(E_i)$。只须两端的 $E$ 趋零。若另有格律到 $A_i$ 的读出，只要求两端的 $A_i$ 各自趋于相应 $A(Q)$，中间不需逐步读出等于磁矩。

## 不能由取等场各自的共形性略去的部分

闭合到 $K\subset G$ 后仍要防止慢漂移。同题[高斯慢漂实例](../../20261202-comparator-b-d/work/drifting-conformal-tangents.md)中的每个切线都有伸缩律和共形性，格律有平移对称性、正关联和反射正性，仍出现了一整个维数区间。它未满足最近邻 Ising 规格，也无严格负四阶累积量。

即使先限定所有取等场共享维数，单就极限场性质仍可有连续的不同场。设有一个单位二点、满足欧氏严格四阶不等式的非高斯标量 CFT 磁场 $X$，取独立副本 $X_1,X_2$。对 $0\le\theta\le\pi/4$ 置

$$
        Y_\theta=\cos\theta\, X_1+\sin\theta\, X_2 .
$$

二点系数不变，分离 $n$ 点核由系数乘各分拆块的原核得到，仍满足相同维数的共形变换。欧氏四阶累积量恰乘以 $\cos^4\theta+\sin^4\theta$，故仍严格负，同时逐点区分这个参数区间。$W_4^{\rm T}$ 在张量积理论的相同线性组合下按同一规律变化。这只区分“单个极限满足的性质”和“同一原格可实现哪些极限”。它没有证明这样的区间由 Ising 模型实现。

## 未消去的实模型前件

* 在每一取等场旁，需要 07 [允许报告](../../20261211-ising-c4-07-radial-comparison/channel/letter.md)、[逐级复合](../../20261211-ising-c4-07-radial-comparison/channel/iteration.md)、[输出增益](../../20261211-ising-c4-07-radial-comparison/flow/gain.md)、[整胞后验](../../20261211-ising-c4-07-radial-comparison/flow/analytic.md)、[解析分块](../../20261211-ising-c4-07-radial-comparison/flow/map.md)及其候选输入。尤其逐字母屏蔽要能同时给定任意先前整胞，卷积支撑须有连通指数界。
* 需要[末段重启与单射](../../20261211-ising-c4-07-radial-comparison/flow/fixed.md)中把实际原格端点送入同一张图的部分，以及[精确报告](../../20261211-ising-c4-07-radial-comparison/spectrum/lift.md)、[核方向收缩](../../20261211-ising-c4-07-radial-comparison/flow/memory.md)、[条件投影](../../20261211-ising-c4-07-radial-comparison/spectrum/project.md)。关于不动点集合含解析弧及到集合距离的估计没有用到。
* 取等场上还需[磁场共形性](../../20261214-absolute-magnetization/work/ward.md)、[球面分隔与正紧传递](../../20261211-conformal-locality/radial/space.md)。后者的真空唯一、翻号偶非真空能量严格大于一、其中反演奇部分能量严格大于二，在求一次响应、局部标记及移动小球时起作用。上文线性谱本身不用这些低能隙。
* [取等集](../../20261214-absolute-magnetization/work/landing.md)的严格势增及平窗端值还要另接原格几何与极限场前件。首节的无内点路线并未从原格证明 $c(G)$ 无内点或 $G$ 可数。第二条路线给出有前件的替代，未从已验的磁场子列结论直接推出上述分块、后验或球面条件。
