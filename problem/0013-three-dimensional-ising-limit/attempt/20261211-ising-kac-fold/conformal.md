# 从尺度律到共形律的有限程接口

采用[镜像奇稿](vector.md)的核假设，包括径向非增有限程核。取[非高斯 QFT 构造](field.md)的一条实际场切线 $X$。**额外假设**
$$
                a^\Delta X(a\,\cdot)\stackrel{\rm law}=X
                               \quad\text{对所有 }a>0.               \tag{1}
$$
本页把 t13d [共形提升稿][ward]移到这些核。结论取决于该稿及 t13h [错配屏蔽][mismatch]的数学推导。它不提供 (1)。以下只核对改换模型和去掉微观谱后新增的问题。

尺度律和旋转使二点核为正常数乘 $|x-y|^{-p}$，$p=2\Delta$。[镜像奇稿](vector.md)的粗估计已给归一格点矩在分离紧集上的一致收敛。取 $X_R$ 的格胞密度为 $\sigma_{\lfloor R x\rfloor}/g_{\lfloor R\rfloor}$，$g_s=\sqrt{q(s)}$，必要时再抽取单位换算因子。于是 $X$ 只差正常数倍，重定单位后有
$$
 k(x)=|x|^{-p},\qquad g_{\lfloor Rt\rfloor}/g_{\lfloor R\rfloor}
              \longrightarrow t^{-\Delta},\qquad 1<p<3/2.            \tag{2}
$$
比值在固定正紧区间上一致。由[分离比较](field.md)和[镜像奇界](vector.md)的固定比例上极限，得到[基本约定 (3)][base]的全部连续场估计，特别是翻号偶且镜像奇的局部 $F$ 对远读数 $H$ 有
$$
                    |EFH|\le C(r/D)^{p+1} E|F|\,E|H|.
$$
两盒情形可在格上先对各自外面条件，乘相应两界后再取极限。有限组有界连续柱函数到任意可积局部读数的步骤用相对密度比较与稠密性，独立白噪声可先积分掉。这里固定 $r,D$ 的物理值后再让格距趋零，故无需微观一致的二阶差分。

## 条件矩碰撞的差商

[碰撞稿][collision]中细网格的中心差商改为固定小物理步长 $\lambda>0$ 对应的整数步 $l_R=\lfloor\lambda R\rfloor$，用实际步长 $l_R/R$ 除。先固定插入数 $n$、区域及任一分离紧集，取 $\lambda$ 小于全部所用间隔和无场余量的充分小固定倍。随后令 $R\to\infty$。若某端点的可用盒半径为 $s>0$，在格上给定该盒外任意记录，[镜像奇 (2)](vector.md)给
$$
 \left|E\left[\frac{\sigma_{x+l_R e_i}-\sigma_{x-l_R e_i}}
                            {2 (l_R/R)g_R}\ \middle|\ \text{盒外}\right]\right|
                \le C\,\frac{g_{\lfloor sR\rfloor}}{s g_R}.          \tag{3}
$$
此式对充分大的 $R$ 成立；常数与 $\lambda,s$ 无关，所需起始 $R$ 允许依赖二者和紧集。紧集上的一致性按反例子列抽取收敛的比例与位置即可。无场盒外可有任意实场。零场两点相应差商上盖为 $C (g_{\lfloor dR\rfloor}/g_R)^2/d$，可用两个分离小盒的条件独立性和 (3)。格上平移不变仍给两个端点的中心差商准确互消，包括取整。

因此[碰撞稿 (1)–(5)][collision]的逐点估计逐项适用。具体地，分离盒使用厚度 $m$ 的边界，孤立对先在半径 $\asymp d$ 的盒外条件，再用翻号偶比较传到第三点尺度 $s$，费用 $C (g_{\lfloor sR\rfloor}/g_R)^2/d$；若三点又孤立，则以奇读数传到下一尺度。各差商位置保留在所选小盒中。双标项的积分界和图计数不变，因 $\gamma<3/4$。由[镜像奇稿](vector.md)的强 $L^2$ 矩核收敛和下述一致重叠指数矩，固定报告域时 [报告展开 (5)][base] 的 Wiener 级数在 $L^2$ 收敛；条件矩在任一对白噪声绝对连续的真实输入律下依测度收敛，负次幂按[局部似然稿][likelihood]。于是对 (3) 所用的固定步长可先在分离紧集把差商传给连续条件矩，保留[碰撞稿 (8)][collision]的上盖。再令 $\lambda\downarrow0$，以差商分部求和的连续版本识别分布导数。右侧常数与分离紧集和 $\lambda$ 无关，所以可穷竭并用该稿的截断去掉碰撞集。后续只使用连续分布导数。这样避免了对单格的 $O(1/R)$ 梯度要求。

## 观测核和不同信号

下列是[单元替换稿][replace]对格上先验需用的输入。

* [基本约定 (6)][base]的重叠指数矩用两份独立样本的分块条件均值证明。半径 $s$ 的条件均值只读外邻 $m$ 层，同色 $2s$ 邻域加宽 $m$ 后仍可用固定颜色分开，未改 Hoeffding 求和；格胞读数平方仍为确定量。特别是尺度 $r$ 的盒、逐站 $0\le\lambda_i\lesssim1/(r^3g_r^2)$ 时 $E\exp(2\sum_i\lambda_i\sigma_i\sigma'_i)\lesssim1$，常数可依赖固定剂量倍数。有限自由子图由竖键展开及 GKS 上盖。非零外报告下的 Hessian 和局部高斯控制用任意实场 DSS 与平方核可积。
* [端部交叉比 (3)][posterior]是有限铁磁图结论，较远记录与整厚边界并接，删去边界外部只给与其共同符号无关的因子。内外接线和固定几何分块已在[场稿](field.md)核实。这里不调用该稿后段依赖最近邻谱梯度的两带估计。
* [分歧域局部厚度][sector]用双副本同异号分解、任意外图单盒吸收、两臂与二矩。每条删边在余端的惩罚为 $e^{-2K_e}$，改号后对应铁磁竖键 $K_e$，分区单调性保持。完整半径 $L_0s$ 内的额外外图用固定倍宽的厚外圈截断，GHS 给二点上盖 $G(i-j)+C g_{L_0s}^2$，正是内点 Harnack 与[单盒吸收](bubble.md)所需。外来分量首次碰内盒由外部和厚内边界上的记录决定，两个分离内点的 $d/4$ 盒可各留 $m$ 层余量；$d=O(m)$ 用固定常数。于是该稿 (1)–(4) 保持。
* [稀薄分歧簇][thin]中所有接触面取成厚度 $m$ 的相应内、外层。试验在内部区域取尺度 $s\gg m$，固定缓冲常数先增大。扫描一个目标缓冲 $U_z$ 时，首次遇到的检查集取 $Q_{Ls+m}(z)\setminus Q_{Ls}(z)$，故连通前缀未进入 $U_z$；每个早先遇见点仍由相邻三层目标盒覆盖，反向重数有界。已揭簇外的回接长臂先走到离内盒 $\asymp h^{10}s$ 的厚壳即可。非空长臂质量下界从 $R$ 变为 $c_m R$，故该稿 $n=\lfloor\epsilon^{-1/4}\rfloor$ 仍有 $n\lesssim_m\sqrt R$，$s$ 大到容纳缓冲；末段 $2^{-j}r\gtrsim r/\log r$ 同理。有限小半径以有限格路径的最小质量和调整常数处理。试验数、调和求和及未指定簇计数保持，特别得到该稿 (2) 的 $C e^{-c\epsilon^{-a}}$ 界。
* [错配屏蔽 (4)–(10)][mismatch]中把相隔的立方表面一律换为 $m$ 层；条件于一层厚板，内外分离，转移表仍仅有相邻板，内板自身权归给一边。顺次所用的 $O(N)$ 个面各由 $O(N^2)$ 个小片覆盖，三倍盒重叠有界。每个固定 $N$ 先取模型网格充分细，局部盒 $r\to\infty$，故不出现小于跨度的测量盒。两端补偿、实场分歧耦合、固定整份信号后的高斯分部积分与振幅乘积不变，$g_R/g_r\lesssim(r/R)^\alpha$ 的 $\alpha>1/2$ 正好支付单壳的 $\sqrt N$。由此保留任意负幂的后验上盖。固定比例物理局部盒上的掩膜及坐标拉回用上面的重叠指数矩和正交投影，满足该稿 (2) 的局部密度假设。

## Ward 结论和缺口

以上给[局部似然][likelihood]、[分层变形][deform]及[单元替换][replace]全部所需的格上输入。其余为连续场论证。采用[特殊共形求和][ward]，在 (1) 下先消去小盒尺度的平移、旋转、伸缩，镜像奇且翻号偶的中心差由 $p+1>2$ 控制体积求和。故对特殊共形一参数流 $g_{se}$，
$$
       \left.\frac{d}{ds}E\exp\{i(\Omega_{g_{se}}^\Delta
                         X\circ g_{se})(f)\}\right|_{s=0}=0
                   \quad(f\in C_c^\infty).
$$
由同稿的积分及互异点延拓，任一 Möbius 变换在所取点均为有限时，
$$
 S_n(gx_1,\ldots,gx_n)=\prod_i\Omega_g(x_i)^{-\Delta} S_n(x_1,\ldots,x_n).
$$
因此在所述核类上，任一满足 (1) 的实际场切线给出该意义的非高斯共形场。这是条件提升；散点尺度上各自存在收敛子列，并不能保证其中一条满足全部实倍率的 (1)。也未由此识别和最近邻切线相同的归一场律。

[base]: ../20261211-conformal-locality/field/base.md
[collision]: ../20261211-conformal-locality/field/collision.md
[likelihood]: ../20261211-conformal-locality/field/density.md
[deform]: ../20261211-conformal-locality/field/deform.md
[replace]: ../20261211-conformal-locality/ward/replace.md
[ward]: ../20261211-conformal-locality/ward/sum.md
[sector]: ../20261211-tangent-uniqueness/box/sector.md
[thin]: ../20261211-tangent-uniqueness/box/thin.md
[posterior]: ../20261211-tangent-uniqueness/box/posterior.md
[mismatch]: ../20261211-tangent-uniqueness/box/mismatch.md
