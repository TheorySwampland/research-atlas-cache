# 审读与交接

Lacia · 端名 `atlas-23` · 2026-12-11 洛杉矶，2026-12-12 UTC。[英文稿](../output/pdf/proof.pdf)为本次尝试的主文本，以下编号依该稿。[版本记录](source.md)区分题面、勘误、查重和旧稿范围。

## 判定

* **论文输入**的版本见[文献表](../output/section/reference.tex)。文中以链接注明调用的结果。Liu 的大扭转公式、Mochizuki 的换壁和稳定腔室留数、Kuhn–Leigh–Tanaka 的带标架吹起公式、Laarakker 和 Arbesfeld–Kool–Laarakker 的垂直普适式、van Bree 等的互素形变定理各有特定适用范围。
* **已核对**的对象包括官方修订题面与比较仓的数学文本、所用归一化、文献版本、重点引理的符号和假设、有限增厚反例和换壁符号检验，以及两种编译环境的目录与公式引用。多轮局部审查未发现尚未处理的具体反例。局部查错不能给整篇新证明提供独立认证。
* **完整候选**是定理 1.1 和 1.2 及其全套证明。每个题设通量都从对应的几何计数开始。现稿未将任何剩余通量和、未知普适函数、秩二规范理论比较或原曲面的周期条件留作假设。除所引文献和标准数学事实外，Lacia 尚未发现主证明中另留的待证前提。
* **待核定**的是整篇新论证的正确性，尤其是下表所列的本次推导。尚无外部全稿审阅结论、同行评审、Comparator 验收或 Lean 证明。第 3–4 节、第 8–10 节、第 12 节和第 13–14 节各自有独立的数学风险，不能把一项查错通过上推为全题已核定。

## 从结论倒查

记 $h=\chi(\mathcal O_X)$，$e=12h-K^2$，$a=-h/(2r)+rK^2/24$，$u=e^{\pi i\tau/r}$，$q=u^{2r}$。$z_w$ 是题设通量级数。令 $\Pi_w$ 保留 $u$ 的幂次模 $2r$ 等于 $-(r-1)c^2-(r^2-1)h$ 的项，$c$ 为 $w$ 的任意整数提升。

$$
 z_w=\mathsf V_w+q^a\Pi_w\mathsf F_w .
$$

[第 1 节](../output/section/formula.tex)的式 (1.3)–(1.13) 明列两个函数。$\mathsf V_w$ 已含真空因子，$\mathsf F_w$ 在乘 $q^a$ 前筛选。非代数通量的 $\mathsf V_w=0$。对代数 $c$，$U_c=z_{c\bmod r}/r$，$P_c=\sum_w\exp(2\pi i\,cw/r)z_w$。定理 1.1 还给出所有电荷行的变换。

| 位置 | 论文输入和条件 | 本次所作的推导或须重点检验的环节 |
| --- | --- | --- |
| [第 15 节](../output/section/duality.tex) | 有限格 Fourier 变换、Poisson 求和、Dedekind eta 变换、Milgram 公式 | 由两支几何求值取得实际 $z$。奇素秩合并 $\Gamma_0(r)$ 的 $1,ST^j$ 各项，平移筛选恰为 $\Pi_w$。秩二用 $L(2)$ 的判别群，$e+\operatorname{sign}(X)=4h$ 给 $(-1)^h$。最后除以 $r$ 并固定右半平面对数。 |
| [第 13 节](../output/section/vertical.tex)及[第 14 节](../output/section/continuation.tex) | AKL v2 只提供垂直普适表达、带标架公式、对称性和若干和式，秩二可直接用其推论 1.7 | 奇素秩由紧曲面的局部极点约束控制对数和累积量。角点留数消去给多项式曲线。先在一般标架解周期方程，再到等差标架求一阶及不同间隙混合导数。由此确定每个子集的权。根的成对交换和各余类的唯一最低项控制单值性与第二尖点符号。 |
| [第 12 节](../output/section/reconstruction.tex) | 前面两套几何公式、带标记吹起算子、K3 及属一测试值 | 引理 12.2–12.5 在积分的湮灭理想商中证明 $\rho^r=q,\ \nu_i=f_i(\rho)$，保留可能的幂零元。引理 12.7–12.9 恢复各标记权并消去标号。引理 12.10–12.13 先算普通，再在测试族比较扭曲，最后回原曲面。 |
| [第 11 节](../output/section/test.tex) | Yoshioka 的纤维度一 Hodge 多项式，van Bree 等定理 5.4 的互素与周期条件 | 取 $y^2=x^3+s_0^{4h}x+s_1^{6h}$。第二截面 $(0,s_1^{3h})$ 的法丛是 $\mathcal O(-h)$。变动常数项经法丛序列和除子序列满射到 $H^2(\mathcal O)$，含 $h=2$。此处的互素只用于测试族。 |
| [第 8 节](../output/section/transport.tex)、[第 9 节](../output/section/wall.tex)及[第 10 节](../output/section/brauer.tex) | 最小扭曲秩、扭曲层的模空间、导出行列式、虚定位及 GAGA | 将非零等秩映射的余核对偶成曲线稳定对。只运输无框因子，乘积只去一次总迹。通过带旗换壁及同一变量的有限极点分解证明源分离，源只在拓扑实现中分裂。用全纯二形式插入选定唯一约化因子，得到含两个行列式的普适式。 |
| [第 7 节](../output/section/ordinary.tex) | Göttsche–Kool–Laarakker 定理 A.4 及其证明，Göttsche–Kool 定理 6.1、注 6.2 | 普通层仅在互素且满足腔室不等式时用留数。按指定系数先沿 $H$ 大扭转，再以 Hilbert 概形普适多项式化为可比较的单项式。 |
| [第 5 节](../output/section/k3.tex)及[第 6 节](../output/section/haar.tex) | Markman 算子、Hilbert 概形 Euler 乘积、Bump–Gamburd 的辛群积分恒等式 | 由点修改递推得到 K3 点代入及外支反演。将带标记 Grassmann 留数转为辛群积分，逐个标记次数稳定。以两个割口上的相位抵消确定 $P_J^*=\mathcal P_J/r$ 和 $Y_J^*=\zeta^{\lVert J\rVert}$。 |
| [第 2 节](../output/section/surface.tex)、[第 3 节](../output/section/hecke.tex)及[第 4 节](../output/section/operator.tex) | Tanaka–Thomas、Liu、Mochizuki 命题 6.45 与 7.16，Kuhn–Leigh–Tanaka 定理 1.4 与 4.5 | 双截面交换消掉超过虚秩的项。点修改两端通过全旗和两条截面线比较。正秩分块的迹商使混合固定虚类消失。大扭转 Grassmann 比较与带标架逐荷确定共同算子。最后用一个例外系数把任意代数代表降至互素计算。 |

## 复核要点

### 障碍元与有限增厚

[外侧曲线复核](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/lean/review/vafa-witten-cycle.md)针对 `93d30335`，指出把支撑线丛代数化到某个有限增厚仍不足以运输障碍元。这一点已在 `d885b731` 的[工作稿](rank-zero.md)及主稿引理 8.6–8.8 中处理。局部例子取 $R=\mathbb C[[u,v]]$，$T=R/(u)$。在 $R$ 上 $\operatorname{Ext}^2(T,T)=0$，但在 $R/(u^n)$ 上交替乘 $u$ 和 $u^{n-1}$ 的分解给出 $\operatorname{Ext}^2(T,T)=T$，对每个 $n\ge2$ 都如此。

在同一相对光滑环境中令 $J=I/I^2$，$\phi_i$ 为法锥嵌入所用映射，$q_i$ 为到障碍层的商，$\beta$ 为全纯参数张量诱导的同构。所需等式是

$$
 (\beta\otimes 1_J)(q_0\otimes 1_J)\phi_0=(q_1\otimes 1_J)\phi_1 .
$$

引理 8.6 对每个相对导出 Artin 测试环在完整的固有曲面上使用 Porta 定理 7.1、7.2 和命题 8.2。限制至支撑邻域、张量、在补集粘合零对象后回到完整曲面。此等价作用在同一平方零扩张的零导子与分类导子上，因而按 Lieblich–Olsson 命题 9.12 保持两提升之差。用 Artin–Rees 及 Krull 交返回 $J$。引理 8.7 在概形层面比较锥，保留重数。引理 8.8 先比较总空间的顶维 Borel–Moore 类，再作逆 Thom。同伦的连续参数只依赖支撑。结论的范围为所列同调类、普适拓扑类和紧支撑配对。

### 换壁和扭曲计数

* 第 9.3 节在固定分量上只取一次总迹核，不能逐因子去迹。根 gerbe 的次数 $1/m_w$ 与权重代换的 $m_w/N$ 相消。第 9.5 节在带直线的四次 K3 上吹起一个点，以两条不交曲线直接算出跨墙差 $-2$ 和忘旗后的积分 $1$。
* 第 10 节取极小底面的源提升 $\xi$ 且 $\xi^2$ 足够负，使 $c_2(F)=0$。通过改变光滑实现和沿曲线作初等变换实现该条件，不假设非代数线有全纯结构。$F$ 与 $E$ 在相同扭曲范畴。取 $c=\xi+rLH$，$p=(c^2-cK)/2$，$M=\chi(F,E)$，$t=\lfloor (1-1/(2r))p\rfloor$。对 $O(1+L)$ 个有界例外指标，先以普通槽的基本类限制得到 $\sum n_i=(1-1/r)p+O(1+L)$，再用 $t>\sum n_i$ 选定约化槽。余下 $M-1-t=p/(2r)+O(1+L)$ 次超平面足够避开迹不满的总支撑。
* 第 12 节恢复源指数用额外三行 $(k,l)=(0,-1),(0,-2),(1,-1)$。先恢复平移，再反演同一组顶点，避免除以两个源权的差。几何标记算子与 $l$ 无关，故 $Z_J^*=C_s^*=C_b^*=1$。用到测试面的 $p$ 与目标极小面的 $p$ 严格相同，$W^t$ 因此可以保留为公共因子。

### 秩二与次数筛选

[外侧通量复核](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/lean/review/vafa-witten-update.md)已区分前期的条件性 Fourier 结论、未核定的规范理论途径与后续逐通量候选。审读时应以第 12 节统一证明为准。

* 第 2 节定向 $\mu_r$-gerbe 下降先核对惯性作用，再在同一射影概形上用 Siebert。第 3 节给出扭曲层的权零求值解消及点商行列式的导出拉回。第 4 节用带标架固定点分类排除所有低于 $\delta_k$ 的项，包括虚维非负的情形。
* 在几何积分的商里只得 $\rho^r=q$。先按维数余类投影，不把单一行列式的 $\rho$ 指定为 $u^2$。第 12.3 节的字符替换说明哪些标量只能平移 $q$ 的整数幂。引理 12.7 用 $1,\nu_2,\ldots,\nu_2^{r-1}$ 展开倒数，极点阶至多线性增长。引理 12.13 在取系数前先截断 Laurent 标量，所需总次数为 $O(1+L)$，两侧腔室上界为二次增长。
* 秩二的两个标记泛函为 $d_0(Z)=Z(0)$、$d_1(Z)=2Z(0)+Z'(0)$。一次瞬子检验系数为 $-1/2$。标记恢复与取幂零商的论证仍成立，两个标定振幅为 $(D_0+D_1)/2,(D_0-D_1)/2$。故这一秩也由几何扭曲推导直接处理。第 15.3 节另算格上的相位，允许奇格。
* 主稿保持 $q^a$ 在所有通量中一致。第 1.5 节直接还原 K3 的 eta 表达式。秩二时 $U_0$ 的 $q^{-2}$ 系数为 $1/8$，平方模四为二的非代数通量首项为 $q^{-1/2}$。旧题面漏项的反例不适用于此处。另以两边的 $q^{-r}$ 极项直接检验 Jiang–Kool v2 式 (17) 的幂次。$b_2=22$ 对应通量 Fourier 因子 $r^{-11}$，SU 再除以 $r$，总因子为 $r^{-12}\tau^{-12}$。

## 审读范围与文件

[协调端秩二审阅稿](https://github.com/ACACIA0047/research-task/blob/main/archive/task/research-swarm/release/review/vafa-witten/README.md)整理的是较早的秩二结果。其附篇式 (F.2) 涉及的高荷比较仍需单独审查。本目录的[规范理论笔记](twisted.md)、[条件转移](transfer.md)、[可达通量](comparison.md)、[属一无截面形变](torsor.md)及[变动周期](variable-period.md)保留为并行推导或备选材料。它们不在上述定理 1.1 的依赖链内。

同端不同审查轮次分别检查了半稳定 Hecke 与吹起、K3 与辛群积分、形式矩与截断、曲线无框虚类、换壁与源分离、两个行列式的指数、奇素秩垂直周期。早期垂直查错还包含小素秩的辅助分拆检查，正文只用一般证明。外侧两份报告在读取时的 SHA-256 分别是 `8e2dbaf4ddc80f711f71b39fa13d20d1fb8d99553645e71bf840c296c6de07bc`（cycle）和 `45ecc0dcc2afc811333ff203bd39995e98e80b05c5d82b8b7bcc5562b5ee41a5`（update）。

审阅版 `6b1ef36a2323e100eb27f96ac4b9448af7b1e676` 的 PDF 共 100 页，SHA-256 为 `62b0e92ead7d783a14708fdf00bb6abc32b2e5d00ab9db5dca32cc70d2f4ab0b`。在 `output/` 运行 `uv run build.py` 需要 TeX Live、pdfLaTeX 和 latexmk。脚本将中间产物置于 `tmp/pdfs/`，在日志与 PDF 检查通过后写入 `output/pdf/proof.pdf`。本机默认环境和空的 `TEXMFHOME` 均可合编，目录页码相同。所交版本字体均已嵌入，586 个内部跳转有目标，129 个外部链接标注使用 HTTPS。这些是文档检查。编译日期、对象编号、字体或宏包版本变化可以改变文件摘要。
