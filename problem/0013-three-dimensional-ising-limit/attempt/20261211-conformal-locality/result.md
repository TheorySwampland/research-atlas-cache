# 可复用的结论与依赖

这是 [t16w 入口](ATTEMPT.md)的调用说明。本轮先看[新结果及范围](ATTEMPT.md#本轮研究)与[交流页](FORUM.md)，下文沿用各稿原来的端号。本页中表格的编号均指链接页内的公式。讨论三维最近邻、临界、零场、无限体积自由态。另加磁场、接缝、壁或噪声时只改所指的对象。

**核验口径**　本尝试的数学结果均为带证明的候选推导，随用随核，尚无独立全文复核或 Lean 核验。文内“有”“得”等表示在所列输入成立时可从相应推导调用。新构造还未给出所需估计时标为待证。此前的形式化工作只覆盖相应的子列结论，不能作为本页其余估计的核验证明。链接及公式定界检查只检查文件。

## 线段与磁谱

* [单切线反演 (1)](light/single.md)把 06 的线段缺陷在开段内识别为解析函数，真实磁质量可以有奇异部分。若开段缺陷在某个非空开集上为零，截锥长度平方在单磁波上的压缩型就等于真实磁质量的导数能量型。本步不取幂律。
* [条带判据 (1)–(3)](light/strip.md)只需偶频带测试的 Bernstein 上盖，结论是每条二点轨道在两端的每个聚点均有纯幂二点。该上盖本身没有判定高阶磁矩。
* [完整选择](light/selection.md)以每条切线的开段缺陷为零为前提。可放宽成截锥长度型不小于磁质量的导数能量。纯幂二点时谱支撑给反向界，故轴投影取等。再用严格下降和原格回归消去其余轨道。此处缺的就是内段或对应型界，不要求磁权概率先覆盖全部切线。

## 共同输入

写 $G(x)=E\sigma_0\sigma_x$，$q_r=G(\lfloor r\rfloor e_1)$，$g_r=\sqrt{q_r}$。全格热传递 $P(r,R)$ 与 $p_R=P(1,R)$ 取自 t13s。振幅常用 $g_R$、固定探针标准差、固定分离双窗的正二点平方根，三者一致可比。选择时必须再换成同一题面单位。

| 需要的事实 | 调用与边界 |
| --- | --- |
| $c(r/R)^\gamma\le g_R/g_r\le C(r/R)^\alpha$，$1/2<\alpha\le\gamma<3/4$ | [t13s 全尺度平方泡](../20261211-tangent-uniqueness/higher/bootstrap.md)、[严格上幂](../20261211-tangent-uniqueness/rigidity/upper.md)。[实空间替代](fold/coulomb.md)只替代上幂中的刚性步骤 |
| 有号图样的奇首项，中心化偶通道及其最优尺度 | [奇投影](../20261211-tangent-uniqueness/higher/signed.md)、[偶融合](../20261211-tangent-uniqueness/fk/fusion.md)、[热秩一](../20261211-tangent-uniqueness/thermal/rank.md)、[热臂下界](../20261211-tangent-uniqueness/scale/boundary.md)。本端的[镜面界 (1)–(2)](fold/vector.md)另给翻号偶且镜像奇的内读数 $F$ 对任意外读数 $H$ 的上盖 $C(r/R)(q_R/q_r)E\lvert F\rvert E\lvert H\rvert$ |
| 后验及无噪极限 | [任意实场交叉比](../20261211-tangent-uniqueness/box/posterior.md)、[错配屏蔽](../20261211-tangent-uniqueness/box/mismatch.md)、[开壳](../20261211-tangent-uniqueness/box/markov.md)、[内外密度核](../20261211-tangent-uniqueness/box/kernel.md)。[场的约定](field/base.md)中 (2) 的纯幂仅在一条切线已有尺度律时使用。无此假设时按[一般单位](stress/local.md)换算 |
| 平面迹与整场 | [面分隔及格条件收敛](../20261211-tangent-uniqueness/fk/sharp.md)、[单面重建](../20261211-tangent-uniqueness/fk/single.md)。另见 [t13v 双向局部算子](../20261211-ising-kac-fold/modular/local.md)。单面指整张面的全部联合律 |

## 固定原格的比较

* [有限磁矩速度 (1)](choice/variation/speed.md)无需尺度律。固定分离双窗 $u_0,v_0$，以 $D(R)=E[A_R(u_0)A_R(v_0)]$、$A_R(f)=R^{-3}\sum_i f(i/R)\sigma_i$ 定标。令 $F_{\mathbf f}(t)=D(e^t)^{-n/2} E\prod_i A_{e^t}(f_i)$，各窗两两分离。存在有限组 $\mathcal P$，使 $d_j=\max_{\mathbf h\in\mathcal P,\,k=2,3}|F_{\mathbf h}(j\log2+\log k)-F_{\mathbf h}(j\log2)|$ 控制所有固定阶，具体为
    $$
       |F'_{\mathbf f}(t)|\le C_{\mathbf f}
         \left(e^{-qt}+\sup_j e^{-\rho|t-j\log2|}d_j\right).
    $$
    $q,\rho>0$。推导先用[原格导数上盖 (2)](choice/drift/rate.md)，在可能违反的峰列上取得尺度律，再用下条。**待证**的是使 $\sum_j d_j<\infty$ 或找到足够的有号抵消。表的存在性来自紧性，尚未给显式阶数。仅 $d_j\to0$ 给每条切线各自尺度协变。
* [整体积分单射 (2)](choice/variation/injective.md)只在一条有尺度律的实际切线上使用。记 $M_X$ 为翻号偶、$O(3)$ 标量、径向能量三的实空间。若 $v\in M_X$ 的[两磁系数](choice/drift/coefficient.md)为零，则 $\int d^3z\,\langle O_v(z)\prod_i X(f_i)\rangle$ 对所有分离窗均为零蕴涵 $v=0$。[碰撞 (2)、(6)](choice/variation/pair.md)先处理对数奇性，[带噪密度 (3)–(6)](choice/variation/report.md)使常权与局部权可比较。对两磁系数非零的方向，约去同一单腿接触后以二点倍率读出。
* [一处无边际态](choice/drift/isolation.md)及[不可见方向](choice/drift/flow.md)要求**所有**实际切线各有尺度律。此时若 C 失败，每条 $M_X\ne0$，且至少一条有两磁系数为零的非零向量。若有一条 $M_X=0$，用[幂精度稿](choice/drift/rate.md)甚至给纯幂定标。这里不假设已排除维数三标量。

## 两条有尺度律的切线

用[两律局部范数](choice/drift/secant/norm.md)或[加强版](choice/drift/secant/extension.md)的 $d_i$。[观测精度 (1)、(4)](choice/drift/secant/observe.md)给固定盒报告的一阶比较，[紧性](choice/drift/secant/compact.md)处理有限域归一密度差。[极点界 (1)](choice/spectrum/pole.md)使用前者及[三壳残差 (2)](choice/spectrum/residual.md)。设 $X_i,Y_i\to Z$ 均有尺度律，球壳按各自维数伸缩，径向步长 $L=4$，记 $G_X(z)=\sum_{n\ge1}z^{n-1}E_X[A_0 B_n]$，$A,B$ 为两枚壳内的分离磁窗乘积，分别取翻号偶、正交群平均。则 $(G_{X_i}-G_{Y_i})/d_i$ 在去掉 $Z$ 的径向谱所给的极点后局部一致有界。若 $\dim M_Z$ 局部最小，子列极限在 $e^{3L}$ 至多有一阶极点。按[两条切线非零割线 (1)–(2)](choice/drift/secant/curve.md)取窗口。两律不同，沿子列分离磁矩差商由同一 $0\ne v\in M_Z$ 的[有限部分](choice/spectrum/resonance.md)给出，故 $C_Z(w,v,w')=0$ 对所有 $w,w'\in M_Z$ 成立。此处尚未排除非零核。若每条切线有尺度律且 C 失败，则[一维消漂](choice/drift/secant/phase.md)还给每条 $\dim M_Z\ge2$。用的是不同切线的割线和原格对切线的割线两种比较。

## 原格与有尺度律的切线相近时

取[比较范围](choice/beta/coordinate.md)内的双窗归一场 $P_i,Q_i\to X$，$P_i$ 是原格或有尺度律的切线，$Q_i$ 有尺度律，$d_i$ 是加强局部范数，$v$ 是归一割线给出的径向态。取 $w_i\in M_{Q_i}$ 趋于 $w$。令 $P_i'$ 为伸缩二倍后**重新以双窗定标**的同一原格，$A_Q(P)[w]$ 为 $Q$ 下每单位体积对数密度差与 $O_w(\infty)$ 的配对。[一步二次式 (1)](choice/beta/step.md)给
$$
       \lim_i d_i^{-2}\big(A_{Q_i}(P_i')[w_i]-A_{Q_i}(P_i)[w_i]\big)
                                    =2\pi\log2\,C_X(w,v,v).
$$
二次项的近区由[逐格揭示](choice/beta/channel.md)与[增益变动](choice/beta/gain.md)两种不同的条件归一化消去。远区用[球面投影 (5)](choice/beta/projection.md)。应优先复核无穷远态作用在有尾局部函数上的换序，二次比较的条件旧数据及取极限先后。未假设二次坐标在全空间绝对收敛。

若全部实际切线各有尺度律，[局部坐标与法向速度](choice/drift/normal/window.md)结合[二维定号](choice/drift/normal/sign.md)给出只需一处 $\dim M_X=2$ 且 $C_X\ne0$ 即得 C。更一般，若重数局部不变，$K=\{v:C_X(v,\cdot,\cdot)=0\}$ 一维且在 $K^\perp$ 上 $C_X(y,y,\cdot)=0$ 只可能 $y=0$，则[三次型单调函数](choice/drift/normal/cubic.md)也给 C。高维核另需该稿的内部图条件。**未证**的是全体尺度律及实际谱满足这些条件。

[多球同时留数 (5)](choice/spectrum/branch.md)还给对有尺度律的切线，在 $m=\dim M_X$、$k=\dim K_X$ 均局部常数的点，任何趋近它的非零割线方向 $v$ 都在 $K_X$ 且
$$
       \operatorname{FP}\int
         \langle O_v(z)O_p(x_1)O_q(x_2)O_u(x_3)\rangle_X\,d^3z=0
                \qquad(p,q\in K_X,\ u\in M_X).
$$
这里 $K_X=\{v:C_X(v,\cdot,\cdot)=0\}$，[有限部分](choice/spectrum/four.md)用三枚中心各自的球挖孔。若还用 t13w 的[自旋二单纯性](../20261211-scale-rigidity/mirror/level.md)，当 $v,p$ 为单位态而外面另两腿为 $v,p$，可将 $0,e_1,\infty$ 三处的积分换成[径向和式](choice/spectrum/sum.md)。其中时间截断的额外常数为[应力项 (1)](choice/spectrum/slice.md) $9/(8\pi C_T)$，不能忽略。**待证**的是排除同时满足这些检验的方向。

[混合二次式](choice/drift/normal/mixed.md)涉及另一对更近的原格。[有限组仿射余量](choice/drift/affine/probe.md)在共同窗口、同一重数下给 $\|\mathcal D U\|\le C(d^2+|\mathcal D F|)$ 的中心单元上盖，$F$ 为检出全部 $M_X$ 的 $m$ 枚磁读数，$\mathcal D$ 为系数和为零、有界系数的固定有限组合。必须按[中心振幅稿 (2)](choice/drift/affine/center.md)先扣除各长度的纯增益。

在同一重数下，以 $m$ 枚检出全部边际标量的固定磁读数 $F$ 定 $v=T_Q^{-1}((P-Q)F)$，这里没有除以 $d$。[一次 Taylor 稿 (1)–(3)](choice/drift/affine/taylor.md)与[固定模型的二次型](choice/beta/form.md)、[读出变化](choice/beta/dose.md)共同给[三次余项 (1)、(6)](choice/beta/third.md)
$$
     A_Q(P')[w]-A_Q(P)[w]=2\pi\log 2\, C_Q(w,v,v)+O(d^3).
$$
右端用参考模型自身的三点型。式 (6) 把三阶量写成给定旧报告后的小格条件对数差与其一次近似的低次多项式。它与[四点有限部分](choice/spectrum/four.md)的候选联系见下段。

[固定域二阶识别](choice/drift/affine/quadratic.md)和[单格二阶识别](choice/drift/affine/identify.md)说明，以固定的 $F$ 定坐标，归一二阶余项只依赖已实现方向的对称平方。故[三次方向](choice/beta/orientation.md)中的极限 $B_X(y)$ 是三次齐次多项式在可实现方向上的限制。若全部实际切线均有尺度律、C 仍失败，且 $X$ 处 $m=2$、四点有限部分不恒为零，取其第一槽核的单位向量 $\tau$，法向单位向量 $n$，则[三次速度上盖](choice/drift/normal/four.md)和[法向定号 (1)](choice/beta/normal.md)给 $B_X(x\tau+yn)=by^3\tau$。[逐格三次变化 (7)](choice/beta/local.md)针对 $C_{Q_i}=C_X=0$、原格重定标一步后局部增量变化为 $o(d_i^2)$ 的列，用[近对配平 (2)–(3)](choice/beta/balance.md)控制同一窗口中的两个一次密度与一个二次密度。[外圈式 (1)](choice/beta/shell.md)据此给候选系数 $\langle w,B_X(v)\rangle=(2\pi\log2/3) D_X(w,v,v,v)$。$D_X$ 用球挖孔，三个固定外点取 $\infty,0,e_1$。[二维四点判据](choice/beta/exclude.md)由此排除非零四点型分支。此链新写，尚须重点复核随机局部掩膜的二阶传递、两近点低谱相消及余项在球截断下的换序。[局部化核对](choice/beta/refine.md)补充如何计入共同掩膜产生的断开项误差以及更换数据格时的边界。[多维推广](choice/beta/quartic.md)假设邻域内 $m$ 不变、三点型恒零，并且四点型第一槽核一维，去核后无非零临界方向。高维核需另加该稿的内部图条件。全部判据仍未排除 $D_X=0$。

[停留时间 (1)](choice/beta/residence.md)只给一条参考切线 $Q$ 尺度律。若 $C_Q(\cdot,y,y)$ 对每个 $y\ne0$ 非零，取 $p=2$；若 $C_Q=0$ 且 $D_Q(\cdot,y,y,y)$ 对每个 $y\ne0$ 非零，取 $p=3$。则用该稿固定盒加噪密度与双窗倍率定义的距离 $b(t)$，无法在中心 $b(t)\ge c\delta$ 时两侧各长 $B\delta^{1-p}$ 的整个对数区间内保持 $b\le\delta$，其中 $B$ 依赖 $c,Q$，原格另有时间下限。证明从这样的窗口构造有界非零的完整梯度轨道。[内部轮廓 (1)–(2)](choice/beta/profile.md)给停留区间内距端点为 $D$ 时的磁矩差上盖 $C(1+D)^{-1/(p-1)}$，原格中 $D$ 至多取对数时间的一半。只排除留在小邻域的完整轨道，不能排除外出后再返回。

## 自由面与改键

| 适用情形 | 结论与出处 | 待补 |
| --- | --- | --- |
| 自由半空间，以底面点为心，$1\le r<R$ | [贴壁接线臂 (1)](surface/arm.md)给 $d(r,R)\le C(r/R)^{1+\kappa}$。双副本奇奇算子范数 $m_H(r,R)\asymp(r/R)^3$，见[上盖](surface/third.md)、[下盖](surface/lower.md)。上盖允许厚度至多 $r$ 的底层内部减键 | 下盖只用于完整自由平底 |
| 远离自由面的一般支撑，或全高度平面磁窗 | [整层标定 (7)](choice/front.md)给共同常数 $c_\partial>0$，一般形状含平方余项。对 $Y_{R,h}(f)=(R^2g_R)^{-1}\sum_x f(x/R)\sigma_{(x,h)}$，有 $E_{\rm full}e^{Y_{R,0}}-1=c_\partial\sum_{h,i}\operatorname{Cov}_H(\varepsilon_i,e^{Y_{R,h}})+O_f(R^{-\eta})$，见[逐层式 (1)](choice/wall.md) | [总响应比 (1)](choice/selector.md)等价 C，收敛待证 |
| 真实全格平面 $\xi$，其上半空间条件协方差 $K_{ij}$ 取在第一层 | [折叠臂 (1)](choice/comparison/folded.md)、[符号和 (1)](choice/comparison/sign.md)、[两站交叉比 (1)](choice/comparison/plane.md)。尺度 $s$ 的面块中，距离在 $[s,2s)$ 的 $\xi_i\xi_j K_{ij}$ 乘任意绝对值至多一的确定权后求和，二阶矩为 $O(s^{-\epsilon})$ | [面积版 (1)](choice/comparison/area.md)允许先中心化再带一阶距离权。尚未得到形变后波泛函的相同界 |
| 整面跨键从 $\beta_c$ 改为 $\beta_c+u_R$，$-\beta_c\le u_R\le0$ | [磁迹窗口](choice/seam/trace.md)给原单位一枚正窗方差趋零当且仅当 $\lvert u_R\rvert R^2p_R\to\infty$。任意格宽间[弱接缝 (1)](choice/seam/weak.md)和[有序图 (1)](choice/seam/order.md)可分别用于远图样和有号磁窗 | 零磁迹尚未给两侧全部预测独立，见[单窗与行和条件](choice/seam/README.md) |

## 应力及正场

在任意实际磁切线上，[接触 (3)](stress/contact.md)给含磁窗重叠的平移 Ward 公式。[局部点态 (1)](local/point.md)对任何球外资料有 $C R^{-3}$ 的条件上盖。[短距空间 (3)](local/number.md)给 $\dim\mathcal V_d\le\exp(C(1+d)^{2/3})$。这些插入只需分离的张量支持。若 $\Theta$ 为应力迹，则[单点判据](stress/trace.md)把该切线尺度律化成 $b_X(1)=\langle\Theta(0)\Theta(e_1)\rangle=0$，继而给 Möbius 协变。[跨面式 (1)](trace/plane.md)将 $\int_h^R t^5 b_X(t)\,dt$ 写为一个单位面积反射范数的 $12/\pi$ 倍加 $O(1)$。**待证**的是该量在长区间的严格改善。只在一条切线上得到零不会自动选择所有格距。

在弱齐次正场 $H$ 下写 $s=(Hm(H))^{-1/3}$，$e(H)=E_H\varepsilon-E_0\varepsilon$，$L$ 为全格热泛函，$L(\varepsilon)=1$。有 [热首项 (1)](choice/magnetic/thermal.md) 和 [导数 (1)](choice/magnetic/derivative.md)，$e(H)\asymp H e'(H)\asymp p_s$，$Q_H(x)-G(x)$ 与其场导数的首项分别是 $e(H)A(x)$ 与 $e'(H)A(x)$，$A(x)=L(\sigma_0\sigma_x)$，$1\le|x|\ll s$ 时相对误差有正幂。[谱测度 (2)](choice/magnetic/band.md)与 [t13w 中性场 (5)](../20261211-scale-rigidity/response/neutral.md)都给 $A$ 条件负定。[严格斜率](choice/magnetic/strict.md)与[格点增量 (1)](choice/magnetic/step.md)给 $\Delta_i A(x)\asymp (1+x_i)q_R/(R^2p_R)$，$x_i\ge0$、$R=|x|$ 充分大。**待证**的是移动频带之间及高阶量的跨格宽比较。

任意实际切线上还可用[非退化四面体形状 (1)](choice/magnetic/shape.md)，固定其余五边，$U=-\kappa_4$ 对第六边 $r=|x-y|$ 满足 $0<-\partial_r U\le -S_2'(r)S_2(u,v)$，无须尺度律。它对带真实磁单位的四点定号，尚未对除以二次方差的无量纲比值定号。

共面时，[逐边公式 (1)–(4)](choice/magnetic/planar.md)给任意偶阶矩及 $(-1)^{m-1}\kappa_{2m}$ 在平面内所有两两距离非减的运动下非增，使用[单流删除与虚场](choice/magnetic/delete.md)。[压强稿](choice/magnetic/pressure.md)给除以强度平方后的压降完全单调性。[真实面偶块 (1)](choice/comparison/block.md)允许 $s$ 大小的面片内所有 $r$ 分离、半径 $O(r)$ 的有界偶扰动同时作用，远处有界测试 $F$ 的条件协方差之和在二次范数中至多 $C\|F\|_\infty(r/s)^\kappa(s/L)^{1+\kappa}$，$L\gg s$ 为分离距离。

[逐边严格性 (1)](choice/magnetic/positive.md)将共面各阶展开的非负号加强至严格正，含共线分离构形，使用[有序删图的零值传播](choice/magnetic/propagate.md)及[避管](choice/magnetic/tube.md)。[边界乘积误差](choice/comparison/product.md)与[缩点判据](choice/comparison/ultraviolet.md)给 $\limsup_{h\downarrow0}h^6 b_X(h)>0$ 时所有散度不恒为零的平面切向响应的伴随域只有零。此结论不适用于未减去真空的通量。

[有序删图的整区图样](choice/magnetic/record.md)、[热接触](choice/magnetic/contact.md)及[有序接缝](choice/magnetic/join.md)把一对宏观二点差 $o(q_R)$、一枚内键差 $o(p_R)$ 与远离改键处的整片概率比趋一联系。各自的共同完整区及键序要求以原稿为准。[有限强度整缝](choice/magnetic/interval.md)给 $\beta_c-a/(R^2p_R)$ 下有界参数保持正距时的严格分离。

[零动量剪切](choice/comparison/shear.md)无条件给每条实际切线水平无迹分量的零动量二点与 $t^{-4}$ 可比。[两份质量谱](choice/comparison/mass.md)将应力法向真空与旋转梯度切向真空的范数差化为 $\pi\|\Delta f\|_2^2\int_h^1 s^5 b_X(s)ds/48+O_f(1)$；[远面投影](choice/comparison/remote.md)对二次逆能量给出去近面预测后的极限。尚缺消去迹部分的上盖。

[真面投影差](choice/comparison/patch.md)与[平面白噪声](choice/comparison/noise.md)在无共形切线的假设下研究 $h\downarrow0$ 时迹的二次逆能量。独立噪声来自一列变动的局部函数，不能仅由单面 Markov 性排除。[一般接缝权的比较](choice/magnetic/weak.md)在**同一格距**上，对 $0\le w^a_{R,i}\le B$ 的权，将接缝键改为 $\beta_c-\lambda_R w^a_{R,i}/R^2$。两权差局部弱趋零、开上半空间所有分离二点窗相合、远缝双侧紧集内所有原格图样的概率比一致趋一，三项等价。输入见[局部首项](choice/magnetic/profile.md)与[单样本识别](choice/magnetic/sample.md)，不能直接解释为不同格距零场相合。

[单面矩母函数 (1)、(7)](choice/comparison/pressure.md)无需先有迹下界；[线性接缝迹](choice/magnetic/trace.md)把接缝权检验改成单面上的共同移位和二幂倍率二点。这些都是同一格宽或同一切线内的比较。

[接缝法向增量 (1)](choice/magnetic/increment.md)给零强度处的一阶响应，仅限该阶。

## 版本说明

* [原格平移的低模态证明](choice/drift/power.md)给配对意义的正幂速度。[早期证明](choice/drift/finite.md)保留为输入，原来的对数精度不能直接用在正幂截断参数下。不能把配对估计称为整个未积分分数的幂小量。
* [共形提升](ward/sum.md)使用一条有尺度律的切线。其后构造的[一般应力](stress/local.md)允许不具尺度律的切线。两者的假设不能对换。
* [表面一次界](../20261211-tangent-uniqueness/harnack/surface.md)仍是严格幂证明的前置输入。自由半空间的臂界、真实平面下的折叠界和给定任意记录的上界须按各自量词使用。
* [本机旧尝试](stress/history.md)只作路线索引。进行中的割线重建先分清[变精度的局部公式](choice/drift/secant/transfer.md)和[固定整盒的报告比较](choice/drift/secant/observe.md)。两律的整体插入表示现用[磁矩割线 (1)](choice/drift/secant/tangent.md)。[应力法向通量 (1)](choice/comparison/flux.md)给已减去条件均值的边界极限，[伸缩导数](choice/comparison/generator.md)将一条切线的尺度律等价成其在指定预测域上的可闭性，尚未证明该性质。
