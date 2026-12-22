# SU(3) 嵌入态的完整渠道匹配

**目标：** 判定 [Physics Atlas #69](../../problem.md) 所问的无界正点谱。本轮只研究 SU(3)；证明其正点谱有上界即可否定原命题。

**路线：** 原命题优先，以同一实际核心到全部开放渠道的传输为判定对象。旋转井准模不仅否决此前的增长核心多项式吸收界，也使 batch 108 原完整补输入响应的范数趋于一；这两项全空间小响应关口均停止。新路线允许极小泄漏，再判定其精确零点：先处理已证阻碍族的正规 \(T_{111}\leftrightarrow P_{004}\) 交叉及完整相干传输。原固定普通类型 \(\lambda=(9,9,9,0)\)、正颜色共轭号、偶宇称及最低两允许激发二聚体阈值之间的紧区间继续用于诊断，没有被低占据辅助类型替换；最终结论须覆盖全部物理扇区和高能子阈值。

**状态：未解决。** 没有建立新的 SU(3) 正能本征态，没有排除一个完整正能区间，也没有证明 SU(3) 正点谱有上界。

**一句话结论：** 在 $(k,k,0,0)$ 的固定两侧近井窗中，完整有限核心的实际正交补已经证明无点谱；同一候选场的完整补分量有任意预定固定幂次的全局小量界。以 Qi 的物理交换子框架为明示输入，进一步建立该补空间在固定非阈值子窗上的真实 LAP，得到有定义的有限核心边界矩阵及精确的本征态存在判据。其逐点全部渠道振幅、相干核与隧穿相对精度仍未判定；原题的全物理高能量词也未覆盖。下方旧记录按各自 checkpoint 阅读。

## 本次实际补空间与同场返回

续于 [cache 0bac3ac7](https://github.com/TheorySwampland/research-atlas-cache/commit/0bac3ac73b7d68e1a908b91984f3ffe019dabb78)。本次的主要新谱结论见 [紧源外区证明](work/forced-exterior-current.md)，完整返回见 [核心补空间](work/core-complement-return.md)；另有 [实际内向权](work/weighted-low-field.md) 和 [局部返回作用量](work/return-action-gap.md)。全程解析，保留全部低带、激发与连续 child、Clifford 简并、magnetic 因子及相干项。

**先把同一个完整核心做成真正的正交分解。** 固定
\[
h k=\sqrt3/2,\quad L=h^{-2/3},\quad
I_h=[9/2-C_-h,\,9/2+C_+h].
\]
完整有限阶物理列经精确 Gram 归一化成为 $U_h$，令
\[
P=U_hU_h^*,\quad Q=1-P,\quad K=U_h^*H_hU_h,\quad
V=QH_hU_h,\qquad H_h=H_3/L.
\]
对任意预先固定的 $N>2$，共同核心可以一次选择到满足
\[
\sum_{m=0}^{17}\|H_h^mU_h\|\le C_N,\qquad
\sum_{m=0}^{17}\|H_h^mV\|\le C_Nh^N.
\]
所有列都有同一个固定缩放紧支撑。这是整个简并核心的算子图界，未只挑一个辅助井态。

**完整正交补在整井窗无点谱。** 新证明先处理实际方程 $(H_h-z)u=F$：若归一化场的紧支撑源满足 $\sum_{m\le17}\|H_h^mF\|=o(h)$，则该场全部范数仍集中于完整等边井。关键是完整十六超荷轨道的所有源及代数缺陷都支撑在同一球内；把实际外区起点放在其外，原先的全部 child／neck current 方程在那里仍严格齐次。紧区域 current 的新误差除以 $h$ 后趋零，内外边界极限也逐项保留。

于是对这类实际紧源场有去掉外区观测项的新估计
\[
\|u\|_{\mathcal Y_h}\le
C\left[h^{-1}\sum_{m=0}^{17}\|H_h^m(H_h-z)u\|
       +\|U_h^*u\|\right].
\]
对 $H_Q=QH_hQ|_{Q\mathcal H}$ 的实际 $L^2$ 解，余源 $UV^*v$ 同样紧支撑且可吸收，故
\[
\boxed{\ker(H_Q-z)=0\quad(z\in I_h,\ h\text{ 足够小}).}
\]
这是取走核心后的实际算子的新排除；原 Hamiltonian 的核心仍在，不能由此宣布 SU(3) 井窗没有本征态。

**同一候选的全局余场得到定量控制。** 对实际本征场 $\Psi=U_hc+v$，
\[
\boxed{\|v\|_{\mathcal Y_h}\le C_Nh^{N-1}\|c\|,\qquad
\|(K-z)c\|\le C_Nh^{2N-1}\|c\|.}
\]
这里 $N$ 必须先固定；尚未证明可令 $N$ 随 $h^{-1}$ 增长。它控制了同一场的完整低带外区分量，但仍不能乘上固定 $e^{S/h}$ 后当作小误差。

**返回方程的一个真实自由项已消去。** 令 $w=0$ 于核心支撑附近、远端为一。实际吸收补逆 $R_Q=(H_Q-z-iw^2)^{-1}$ 有 $C_N/h$ 的 Hilbert／form-dual 界。设
\[
\mathcal B=wR_QV,\quad F=K-z-V^*R_QV,\quad
S=1+2iwR_Qw .
\]
则 $S$ 精确酉，$-\operatorname{Im}F=\mathcal B^*\mathcal B$。同一场的 $d=w\Psi$ 满足
\[
Fc-i\mathcal B^*Sd=0,\qquad
\mathcal Bc+\tfrac12(1+S)d=0.
\]
新的补空间无点谱定理给 $\ker(1+S)=0$，故没有独立的齐次 $d_-$。但是在实际 $C+$、偶宇称子族中，正规三体开放端给出 $-1$ 的本质近似谱；不能给 $1+S$ 使用有界逆。所需条件仍是针对实际源 $\mathcal Bc$ 的
\[
\int_{|\zeta|=1}|1+\zeta|^{-2}\,d\mu_{\mathcal Bc}(\zeta)<\infty,
\quad
\bigl(\operatorname{Re}F-\mathcal B^*\mathcal K_S\mathcal B\bigr)c=0,
\quad
\mathcal K_S=i(1-S)(1+S)^{-1}.
\]
这保留完整相干返回；吸收 Gram 的正性不能独自代替物理辐射核。

**另两项真正支付的接口。** 完整物理球谐与 fermion 权预算强制 $\ell\ge2k-16$，因而同一本征场获得领先项为 $-2j\log r$ 的实际内向 Agmon 权及严格正的球内 Dirichlet-to-Neumann 图。该权与井归一化的 $S_T$ 仍差一个固定作用量，不能冒充所需隧穿相对界。对实际首个 crest 至第二 crossing 前的固定管域，已构造两指定能面的共同校准：任意非等腰、回头及重复换片路径都有精确非负作用量缺陷；固定横向偏离有 $c\delta^2$ 差，跨两固定相位面的返回有两倍相位距离的差。任意短换片对没有统一正差，其他低带及管外返回仍未受此估计控制。

**补空间的物理边界值也已支付。** [物理补空间边界](work/physical-complement-boundary.md) 以 [Qi](https://arxiv.org/html/2611.31649v1) 的物理 $C^2$／紧余项 Mourre 框架为明示输入。先在碰撞几何与正常 lift 层面选择保持当前 Spin(9)／离散扇区的共轭场，再把 $H$ 和该场分别作有界有限秩改动，使 $P/Q$ 真正约化。完整形式图上的紧性支付 Mourre 转移；上面的无点谱结论才允许缩窗消去紧余项。因而对每个固定充分大的 $k$、
\[
J\Subset\operatorname{int}(I_h)\setminus L^{-1}\mathcal T_3,
\qquad\tfrac12<s<1,
\]
真实边界值
\[
\mathcal R_Q^\pm(z)Q:
L^2_s\longrightarrow L^2_{-s}
\]
在每个 $z\in J$ 存在且局部范数连续。权是实际物理半径；因子次序明确，未假定 $Q$ 与半径对易。这里常数允许依赖 $k$ 与阈值距离，没有高能统一 LAP 声明。

现在可以真实定义
\[
\Sigma_Q^+(z)=V^*\mathcal R_Q^+(z)V,\qquad
F_Q^+(z)=K-z-\Sigma_Q^+(z).
\]
同一本征场满足 $v=-\mathcal R_Q^+(z)Vc$ 与 $F_Q^+(z)c=0$。再利用原 Hamiltonian 在当前扇区非点能量处的 LAP 和非实 Schur 恒等式，得到精确的**存在性**判据
\[
\boxed{F_Q^+(z)\text{ 奇异}
\quad\Longleftrightarrow\quad
z\in\sigma_{\rm pp}(H_h\text{ 在当前物理扇区}),\qquad z\in J.}
\]
这使待判核心矩阵在真实能量处有定义；尚未计算其核。也未额外宣称每个矩阵核方向都已逐一重建为 $L^2$ 场。

**实际振幅接口仍有明确欠项。** Stone 公式先给实际源 $Vc$ 的连续矩阵谱密度。另取 Qi 完整散射与 Kato 有限秩散射为输入，可与全部原子渠道的相干 Gram 在能量测度层面、几乎处处相认。时间依赖完备性没有提供每个候选能量的逐点 stationary 渠道迹，因此尚未把该 Gram 直接用于实际出射非零判定。下一步须支付这一逐点桥，并在同一核心上判定全部幅度与完整匹配方程的共同核。全局多项式余场、内向权及局部两能面作用量差均不等于隧穿相对精度。原固定诊断扇区、增长正常数、其他高能几何和全标签共同上界继续保留。

## 前次实际匹配稳定性与同权交叉

续于 cache `b6dba2376cd8fad0229456b520a182ca44d24aed`。本次新增 [实际低带边界估计](work/actual-low-boundary.md)、[实际高快解析与同权展开](work/analytic-low-transport.md)、[固定渠道能量的交叉反馈](work/crossing-feedback.md)。继续使用前次完整近井核心，保留全部 fast、Cartan、magnetic 与开放 child 分量；没有数值计算。

**实际辅助逆已经建立。** 在固定两侧 $O(\epsilon)$ 井窗中，令 $\mathcal T_\epsilon$ 为同一有限核心映射；选物理、规范及 Spin(9) 不变的外区函数 $w(X/L)$，在包含井与所需传播图的固定球内为零，在更外区为一。对完整物理实现定义
\[
\mathcal B_\epsilon(z)=H_3/L-z-iw^2-i\epsilon\mathcal T_\epsilon^*\mathcal T_\epsilon.
\]
在实际全局形式空间 $\mathcal Y_\epsilon$ 上，证明
\[
\boxed{\|\mathcal B_\epsilon(z)^{-1}\|_{L^2\to L^2}
+\|\mathcal B_\epsilon(z)^{-1}\|_{\mathcal Y_\epsilon^*\to\mathcal Y_\epsilon}
\le C/\epsilon.}
\]
这是带有核心阻尼的完整辅助算子，不是原物理 resolvent 的边界值。证明处理真实吸收准模：其全局物理残差仅为 $o(\sqrt\epsilon)$，故不能直接套本征态传播；对实际有限 Hermite 的 phase 测试先用 $[w,A]=O(\epsilon)$ 将吸收 current 压到 $o(\epsilon)$，再由完整低带传播、紧性及核心方程得到矛盾。固定 $\epsilon$ 的 Fredholm 论证支付真实逆，而非只给形式估计。该逆还在宽度 $c\epsilon$ 的复能条带全纯。

**匹配场本身有新稳定性界。** 对该窗中任意实际形式域向量，
\[
\boxed{\|u\|_{\mathcal Y_\epsilon}\le C\left[
\epsilon^{-1}\|(H_3/L-z)u\|_{\mathcal Y_\epsilon^*}
+\|\mathcal T_\epsilon u\|+\|wu\|\right].}
\]
因此实际方程残差、完整核心及外区数据共同控制同一个场，右端没有人为挑选的辐射测试源。不过，对真正本征场 $\Psi$、$c=\mathcal T_\epsilon\Psi$，精确关系仍是
\[
\Psi=-i\epsilon\mathcal B_\epsilon^{-1}\mathcal T_\epsilon^*c
      -i\mathcal B_\epsilon^{-1}w^2\Psi.
\]
第二项就是必须控制的同场返回。前次外区范数趋零，加本次多项式逆界，仍不足以把它从隧穿尺度的相干方程中删去。

**三阶交叉已接到实际算子。** 从主仓精确轴切片的 Gauss 动量出发，保留完整 $\epsilon$ 依赖的三次、四次快项，在包含真实动量平方与完整交换子势的强形式图上证明共同定义域、复慢协变量的高快逆及阶乘参数导数界。再证明紧慢协变量 cutoff 在冻结强图与实际形式图间的双向有界性，得到指定 $e^{S/\epsilon}$ 相位中实际高快 Dirichlet 逆的任意固定阶局部展开。相位图外的实际源仍以精确余项保留，没有从局部展开宣布全局出射。

在正规首个 crest 的完整 $P_T\oplus P_4$ 簇中，用能量无关的规范列 $J$ 及同权转移的行 $\check J_S$，完整低带 Schur 算子满足
\[
V_0P_4\check J_S\mathcal F_{M,S}(z)J_SP_TV_1
=\epsilon^3V_0\operatorname{Op}_\epsilon\bigl((K_3)_{4T}(b,\xi+i\,dS)\bigr)V_1
+O_{L^2\to L^2}(\epsilon^4).
\]
这里 $V_0,V_1$ 是有缓冲的局部 phase cutoff；$K_3$ 是此前保留全部内部矩阵、折叠项与 Weyl 修正的规范系数。完整三阶列可用固定 $M\ge13$ 容纳，选定三阶端点系数的精确支持仍只需全部中性占据 $N\le7$；权的 coercivity 可能要求更大的固定 $M$。真实无限高快返回通过列残差与实际高逆受控，未用原来的 $O(\epsilon^2)$ 粗界遮住三阶项。有限列在轴切片与内禀 normal 坐标之间的同权比较也已支付；没有对未知全快场作 Taylor 展开。这仍是局部算子比较，实际保留低带的加权范数与 Cauchy 数据尚待控制。

**固定能量的路径接口也已细化。** 对主作用量的 spectator 能量 $r$，完整两变量相位 $\Phi(c,r)$ 在实际最小点有严格正 Hessian；固定渠道能量的 crest 驻点 $\widehat c(r)$ 与优化全部能量的同步分支 $r_P(c)$ 严格单调，却不是互逆。固定 $r$ 的实际 eikonal 及完整动量匹配已核对。该结果给出正确的渠道能量 saddle 和条件性相干 Gram，但 $r$ 尚未被替换成完整 SU(2) 精确子谱；只沿等腰径向观察也不能检测所有横向正常模。

**下一关仍针对原命题。** 用实际边界稳定性和同权交叉展开，控制同一核心所产生的完整低带返回；随后连接第二完整 crossing、全部激发及连续 child 谱，判定真实共同出射核。增长正常数、其他高能机制及全部物理标签继续保留。新增辅助逆不是 LAP，局部交叉非零或条件 Gram 不是相干出射非零。本次没有新增 SU(3) 本征态、空正能区间或正点谱上界。

## 前次实际外区闭合与全范数集中

续于 cache `bb06387c1fd20ac792775f8e539723d3dc9da53e`。本次新增 [拼接逃逸定理](work/assembled-escape.md)、[实际外区 current](work/actual-exterior-current.md)、[无子谱截断的角动量 current](work/unprojected-angular-current.md)、[实际乘子定义域](work/escape-current-domain.md)。它们支付前次明确留下的实际 coupling、完整 partition neck 与无界乘子极限，并将前次紧区域结论升级为全范数结论。

对同一实际归一化本征族，固定
\[
\lambda_k=(k,k,0,0),\qquad j=\frac{\sqrt3}{2},\qquad
L=(k/j)^{2/3},\qquad \epsilon=L^{-3/2},\qquad
\frac{E_k}{L}\longrightarrow E_0=\frac92.
\]
若 $\mathcal W$ 表示完整等边旋转井轨道，则对每个开邻域 $U\supset\mathcal W$，
\[
\boxed{\|\mathbf1_{\{X/L\notin U\}}\Psi_k\|\longrightarrow0.}
\]
该断言同时排除全部质量逃逸和部分质量逃逸，不预先指定井内极化。

**真正新增的外区估计。** 将前次全 $H_2$ 的第二行形式界与精确 tensor support 合并，直接在整个 child 空间得到
\[
\epsilon^2\ell(\ell+7)+\eta H_2/L
\ge j^2-O(k^{-1})-O(\eta^{-3}k^{-2}),\qquad\eta>0.
\]
这一步不再引入 child 能带投影，因而无须给完整连续子谱的 cutoff Gram 求逆。随后构造精确光滑的 Graf 函数：深 binary 区域只作用于 spectator，所有实际 partition neck 保留完整正动能。原本增长的 source／neck 上界被改进为
\[
|\mathcal E_{\rm bulk}|+|\mathcal E_{\rm neck}|
\le\delta\mathcal T_\sigma+
C_\delta\sum_r\frac{w_\sigma(r)}{r^2}(1+E/r)b_r^2,
\qquad \sum_{r\ge C(E+1)}b_r^2\le C\|\Psi\|^2.
\]
其中 $b_r$ 保留同场实际图范数和 charge 源。物理 current 除以 $L^3$ 后余项为 $O(\epsilon^2)$。所有 excited／continuous child、内补空间、简并、相干项和正规三体渠道均保留。child 原点用只作用于 child 的平方partition处理；未把渐近 fast 投影虚构为全局光滑投影。有限外截断、正则化消失和 $k\to\infty$ 的次序已在实际 form domain 上支付，内边界项由前次紧集中与同场 eigen-IMS 消失。

**核心与同能场。** 若再有 $E_k/L\le E_0+C\epsilon$，对每个预先固定的列阶数 $A$，同一场的核心系数满足
\[
\|P_{\rm low}f_k^{[A]}\|\to1,\qquad
\|(1-P_{\rm low})f_k^{[A]}\|=O(\epsilon^{A-1}).
\]
在固定两侧 $O(\epsilon)$ 井窗中，可统一选择线性核心映射 $\mathcal T_k\Psi=P_{\rm low}f_k^{[A]}$。对充分大的 $k$ 及窗内每个同能 eigenspace，
\[
\boxed{\|\mathcal T_k\Psi\|\ge\tfrac12\|\Psi\|.}
\]
因此同能、同完整核心的两个实际全局 $L^2$ 匹配场必相同；约化本征重数不超过固定核心秩，完整增长 magnetic 因子仍在。该断言没有推广到不同能量的任意线性组合，也没有为任意核心构造出射延拓。

**剩余关口已缩小，但原题未结。** 此族的核心／全局范数比例已不再需要“存在正比例紧质量”这个附加分支条件。接下来须对同一核心求实际完整低带边界关系，把两次 forbidden crossing 运输接到真实全部开放渠道，并将误差控制到相对于隧穿振幅的尺度。固定幂次的有限核心定位不是指数相对精度，同能核心单射也不是出射核单射。当前高权近井族之外的能量几何、增长正常数及全物理扇区仍须覆盖，才能得到 SU(3) 正点谱的共同上界。本次没有调用未证的 resolvent 边界值或以散射完备性替代上述核判定。

## 前次完整低带与同场核心定位

续于 cache `fd02bc5b69e4b090dffe6b1073a8a746d83d73f6`。本次新增三份解析证明：[完整低能主能面](work/low-sheet-energy.md)、[实际紧核心集中](work/compact-core-concentration.md)、[完整子角动量预算](work/child-angular-budget.md)。没有作数值谱、轨道或散射计算。

**完整低能主能面已分类。** 在同一旋转井的归一化
\[
\epsilon k=j=\frac{\sqrt3}{2},\qquad E_0=\frac92,
\qquad \lambda_k=(k,k,0,0)
\]
下，先固定完整快占据 cutoff，再令 $k\to\infty$。所有中性占据只有
\[
000,\quad200,020,002,\quad400,040,004,\quad111
\]
可能到达井能附近；其余主势有同一个严格下界 $\inf U_n>21/4$。证明覆盖完整非等腰 Gram 锥，保留全部快／Cartan 修饰与两个 triangle circulation。四量子带与异根两量子带的实 allowed sublevel 还满足严格分离
\[
\inf_G\max(U_{4,c},U_{2,a})^3
=\frac{81}{8}(5+\sqrt{21})>E_0^3\qquad(a\ne c).
\]
这不删除禁阻区域的实际交叉或相干返回。每一 pair 主流的 spectator 都作直线运动；固定 rank-four 角动量给出在 $\operatorname{tr}G\le R^2$ 内总驻留时间不超过 $2R^2/j$。真空主流也完全逃逸。

**集中结论针对同一个实际本征场。** 若完整物理场满足
\[
\|\Psi_\epsilon\|=1,\qquad
\mathscr H_\epsilon\Psi_\epsilon=z_\epsilon\Psi_\epsilon,
\qquad z_\epsilon\longrightarrow E_0,
\]
则对任何支撑与等边井轨道 $\mathcal W$ 分离的紧缩放构型 cutoff，
\[
\boxed{\|\chi(X/L)\Psi_\epsilon\|\longrightarrow0.}
\]
普通缩放测度的二次、四次角动量 Casimir 首先排除紧区域内非正则 commuting 构型。轴切片矩估计再支付完整快尾和慢动量尾；有限实际列的伴随直接作用于同一全局本征场。在两量子带的实 crossing 处保留整个简并簇，其异根首阶块因真实占据距离而为零，故各根 trace measure 独立不变而无须删除相干项。完整 leading projection 的收缩性给全局有限测度；驻留时间界遂排除所有 pair／真空紧质量，只剩 $T_{111}$ 井。

若另有 $z_\epsilon\le E_0+C\epsilon$，该场的井部分还以任意预先指定的多项式精度进入一个统一有限正常层空间。有限秩指约化 multiplicity space，完整且随 $k$ 增长的 magnetic 因子保留。**只要某个缩放紧集确实携带正比例质量，选定核心与全局归一化的比例现在就有正下界**，此前高快边界返回的绝对指数界可在这个分支转成相对核心比较。仍不能排除所有质量逃向 $|X|/L\to\infty$；多项式核心定位也不等于隧穿尺度的相对误差控制。

**完整 SU(2) 子角动量预算已得到新指数。** 对实际全物理 SU(2) Hamiltonian，在普通 Spin(9) 类型 $\nu$ 上证明
\[
\boxed{H_2|_\nu\ge c_*(\nu_2-C_*)_+^{4/3}.}
\]
这是完整闭形式不等式，适用于全部快模、全部 fermion、点谱与连续谱。固定 color Gram 后使用右 Spin(8) 分枝与完整 spin 补偿，避免对移动最大奇异轴作未付微分；再以真实四次势支付横向角动量。它不是阈值以下结合能估计。

因此整个 $\mathbf1_{[0,C_E L]}(H_2)$ 子能带都有 $\nu_2=O(L^{3/4})$。精确 tensor support 给
\[
\ell_{\rm rel}\ge k-\nu_2-2
\quad\Longrightarrow\quad
\boxed{\ell_{\rm rel}\ge k-C_1\sqrt{k}-C_2.}
\]
所有激发二聚体、能级简并和相干叠加均保留。完整 binary 比较算子的 $R^3$ 径向 current 因而有不依赖子阈值距离的严格正项；但实际 SU(3) 耦合、能带投影和 partition overlap 的交换子，以及无界乘子的定义域仍须支付，不能由比较 current 宣布全算子边界值存在。

**已经实际检查了外区接法。** 直接套主仓旧外区逆不成立：其 $\lambda_3>4$ 限制与当前父类型不同，完整 child 谱带也不再有旧有限窗的截断 Gram 逆。事实上对全 $P_\Lambda=\mathbf1_{[0,\Lambda]}(H_2)$ 和任意固定 child cutoff，实际逃逸 charge packets 给出
\[
\|P_\Lambda-P_\Lambda\theta(B/r)^2P_\Lambda\|=1.
\]
这是完整 child 投影的算子范数结论，未据此判定每个 parent fiber 或实际候选。另按主仓已付的兼容 aggregate current 加二次径向权，其真实 bulk／neck 预算分别仍为 $C_Er^{1/2}n_r^2$ 和 $C_Ern_r^2$，不能仅靠把外端推远吸收。更强的实际同场估计仍可能成立，但并未由这些已有界提供。

**接下来的实际关口。** 对缩放无穷远分支，须保留三体真空、连续 child 谱及完整 partition，支付新的实际外区 current／边界估计；对井质量分支，继续支付完整低带同场边界关系及禁阻交叉的相对精度，再判定全部真实出射振幅的共同核。两项均未由散射完备性、局部正 Gram 或比较算子替代。当前结果只覆盖这个高权／近井能量机制；其他高能几何、增长正常数与全扇区共同上界仍属原命题的量词。

## 前次实际边界源闭合

续于 cache `9f564ce7e507a4a13a5c3204f2f050d9c6fd782b`。[正则边界快变量矩](work/regular-collar-moment.md) 证明此前保留的局部矩确能由同一个场的全局物理 form 能量控制，而非另加假设。对固定紧正则 slow 区域 $K_c$，完整 fast 变量不作截断，有
\[
\boxed{\|t\psi\|_{K_c}^{2}
\le C_{K_c}\bigl(\mathfrak q^{\rm glob}_\epsilon[\Psi]+\|\Psi\|^2\bigr).}
\]
常数在小 $\epsilon$ 下统一；定理适用于整个全局物理 form domain，保留全部 fermion 与 Cartan 分量。

**证明没有局部化循环。** 使用轴谱窗口、其余对角变量的衰减因子与径向快 cutoff 的乘积。实际 Gauss 旋转与径向快 cutoff 精确对易，快线性慢导数又没有轴向分量。唯一危险项因此是同一个已截断向量上的 $C\epsilon^4\|t m_N\psi\|^2$。直接以物理非负动能和精确轴向四次势吸收它，再移除 cutoff；没有把紧图估计外推到无界对角变量，也没有预设独立的全局动能或势能矩。

**同场高快返回已获实际幅度界。** 同一结果支付任意紧 slow cutoff 的 form 定义域及图范数，进而得到
\[
\|Q_M[\mathscr H_\epsilon,\chi]\psi\|_{\mathcal Y_Q^*}
\le C_\chi\epsilon
\bigl(\mathfrak q^{\rm glob}_\epsilon[\Psi]+\|\Psi\|^2\bigr)^{1/2}.
\]
结合 [完整高快补块](work/full-fast-remainder.md) 的分离支撑估计，对全局归一化、$z\le\Lambda$ 的同一个实际本征场，距源有固定缓冲距离 $d>0$ 的目标处满足
\[
\|\chi_0R_QQ_M[\mathscr H_\epsilon,\chi]\psi\|_{\mathcal Y_Q}
+\|\chi_0R_QQ_M[\mathscr H_\epsilon,\chi]\psi\|_{\mathcal X_\epsilon}
\le C_a\epsilon\sqrt{1+\Lambda}\,e^{-ad/\epsilon}.
\]
每个固定 $a$ 由更大的固定完整占据 cutoff $M(a)$ 支付，局部 Schur 返回还带 $O(\epsilon\sqrt{M(a)+1})$。所有保留低带的边界数据仍在精确方程中。

**剩余量词。** 这是相对全局归一化的绝对界；与该场自身的核心振幅乘 $e^{-S_*/\epsilon}$ 比较，仍须控制核心与全局归一化的比例。新估计不保证本征场在选定旋转井有质量，也不把完整低带边界源设为零。原命题的谱状态不变。

## 前次实际 crest 核判决

续于 cache `8f42ac3295de54f95685d87443f69193e4c49066`。主结论与依赖链见 [实际 crest 运输](work/crest-transport.md)。这一轮支付了上次留下的一致余项，没有更换实际候选或只验证任意测试源。

**实际作用量的参数导数。** [一致 corner action](work/uniform-corner-action.md) 将实际 Hamilton–Jacobi 方程化为平方半径坐标中的正则根。其二阶导沿实际特征满足带可积源的 Riccati 方程，给出扣除三次项后的一致前三阶空间导数。实际四次项中的自由连接系数 $b_*$ 保留；没有假定 corner 一致解析或把它设零。特征参数因此满足
\[
D(u;\delta)=\delta D_1(u)+O(\delta^2),\qquad
\delta=\frac56c^2+O(c^4).
\]

**精确零观测背景与完整一阶数据。** [一致运输证明](work/uniform-corner-transport.md) 在同一实际轨道上构造保留全部 charge 的背景 $\mathcal B$，同时满足 $r^t\mathcal B=0$ 和全部三个快变量方程；残差只剩一个明确的 Cartan 标量。背景的二阶非线性按范数可能与所需第二项同阶，故保留完整 $\mathcal B$，用精确零观测消去，未作错误的线性截断。[独立连接审计](work/uniform-connection-audit.md) 证明扣除该背景后的完整一阶场恰好等于旧四态响应，原来的 $C_0,C_1,d_1,d_4$ 均不改变。

随后使用保留完整一阶余场的复合解，而不是丢弃 Green 积分的齐次上限项。实际完整七分量传播给快变量误差
\[
O\!\left(c^{7/2}(1+|\log c|)\right),
\]
严格低于需要判断的 $c^{5/2}$ 阶。因此实际 $C_0=0$ 的零保持精确，不再受到固定截面误差污染。危险 Cartan 半整数模与其同阶 Yukawa 馈入全部保留后，其观测仍精确相消。

**真实 crest 前提已经证明。** [正向运输](work/forward-corner-transport.md) 另行保留实际呼吸解的非零 Cartan 常数，支付配对的正向因子。两侧归一化相消后，得到真正的渐近式
\[
\beta(c)=\frac5{16}C_0c^2+o(c^2),
\qquad
C_0=0\Longrightarrow
\beta(c)=\frac{35}{96}C_1c^3+o(c^3).
\]
已证连接定理给 $(C_0,C_1)\ne(0,0)$，后一分支有 $C_1>0$。故所有充分小的正 crest 点满足 $\beta\notin\{0,1/2,1\}$。完整端点核定理现在有了真实动态前提；再由实际 crest 解析延拓与完整横向 Jacobi 参数，得到每个固定有限正常层的观测 germ 无核及有限幂局部 Gram 下界。这不是把局部正 Gram 当作最终相干出射范数。

**完整高快补块也已进入实际指数权。** [完整快模余项](work/full-fast-remainder.md) 从主仓的精确 charge 与任意向量 coercivity 出发，在固定正规谱切片上证明
\[
\left\|e^{\varphi/\epsilon}
[Q_M(\mathscr H_\epsilon-z)Q_M]^{-1}
e^{-\varphi/\epsilon}\right\|_{\mathcal X_\epsilon^*\to\mathcal X_\epsilon}
\le C,
\]
只需 $M\ge C(1+\Lambda+\|d\varphi\|_\infty^2)$ 与相应小参数条件。保留所有 $\mathcal N\le M$ 的低带，完整移动投影给同权 Schur 返回界 $O(\epsilon^2(M+1))$。所以已在实际 Agmon 权中受控的残差经过无限高快补空间后不损失该指数精度；不再要求先证明整个形式级数的最优 Gevrey 阶。这里使用真正较强的 form domain，实际边界源 $Q_M[\mathscr H_\epsilon,\chi]\Psi$ 完整保留。本 checkpoint 尚未支付的全局归一化源界已由上方新定理补齐；这个二阶 Schur 界仍不能当作三阶交叉的相对误差。

**反复换片只排除已付的一类。** [实际多次交叉 action](work/repeated-crossing-action.md) 给出奇数次真实等腰 crest 切换的交错校准式。若切换尺度单调，完整路径的作用量不低于已知单次最小，等号只容零长度切换对退化。与此同时，两片之间的短 crest 距离差具有会改号的精确三次项，证明不能用统一的距离大小关系删除全部多换路径。尺度回头及一般非等腰切换仍保留，未据此删去相干贡献。

**当前缺口。** 有限领先运输的实际 crest 核判定已完成，完整高快补块的同权逆与 Schur 控制也已支付。下一步是把保留全部低带和真实边界回注的精确有限系统，与已求交叉运输作相对于隧穿尺度的比较，再经过完整后续交叉接入全部激发 SU(2) 渠道。旋转井的固定有限正常层仍不覆盖增长正常数、全部高能形态或高子阈值；没有新本征态、完整无点谱能窗或 SU(3) 共同的正点谱上界。全程没有轨道数值积分、谱离散化或连接系数数值近似。

## 前次完整端点核判决

续于 cache `e9b55290e292a74bba149d91bfcceeafbcee11d0`。主证明是 [完整端点 Fock 核](work/endpoint-fock-kernel.md)，其物理定义域与能量分层见 [端点能量核](work/endpoint-energy-kernel.md)，实际动态系数见 [端点运输](work/endpoint-transport.md)。另有适用到混合内部能量的 [完整正手征核](work/endpoint-chirality-kernel.md)。本节计算同一实际候选的观测核，不改变原匹配方程或最终高能量词。

**完整物理源只有 63 维。** 保留第五 Clifford flavor 与全部 $256$ 维 charge 模后，原四活动 flavor 的 $294$ 模只有 $p=1,2,3$ 能形成物理 $\operatorname{Spin}(5)$ 单态；其余类型的最高权不能由完整 spectator 模补偿。每个 circulation 的全部偶物理轨道暗源为 $63$ 维。实际内部能量写为
\[
g=\frac{\sqrt3}{2}m,\qquad m=2N_q+N_5-6,
\]
其各层维数为
\[
\begin{array}{c|ccccc}
|m|&0&1&2&3&4\\\hline
\dim\mathcal A_g&11&12&9&4&1.
\end{array}
\]
非零 $|m|$ 的两个符号分别取该维数；有限 Weyl／颜色共轭筛选可进一步缩小。上述计数没有选择某个 spectator 极化，也没有把两个不同内部能量的相干叠加当成同一候选。

**实际能量锁住相干项。** 运回的 $P_7$ 在整个 charge 模上为恒等作用，因此固定 $g$ 后，每个 charge 占据块有固定的第五数 $N_5$。中间活动层 $p=2$ 若使 $P_7$ 为零，必须使完整正手征 $P_+$ 为零；两端 $p=1,3$ 则仍可能用同一互补纤维中的占据零／四系数相消。这一对相干项完整保留到证明最后。

**已证明一个单标量核定理。** 在原复双线性 flavor 框架中写实际端点为
\[
z^+=(x,a),\qquad z^-=(y,b),\qquad x^ty+ab=1,
\qquad\beta=ab.
\]
则对每个实际固定内部能量 $g$，有
\[
\boxed{
\beta\notin\{0,\tfrac12,1\}
\quad\Longrightarrow\quad
\ker\!\left(P_{\mathbf7}(Z)|_{\mathcal A_g}\right)=\{0\}.
}
\]
证明先用两个未参与端点的活动 flavor 占据投影拆开 $p=1/3$ 的相干对，再由反射与实际数算子产生 $\mathfrak{sl}_3$。其负反射不变量只允许使用部分总次数为 $3$ 或 $9$，与物理源的次数条件矛盾。迷向向量用有限维 $\mathfrak{sl}_2$ 的零权关系处理；退化活动二平面则用一个明确的复正交 boost 收缩到已证的非迷向共线情形。整个源被该 boost 逐点固定，所以这是同一核的连续性论证，没有假定一般位置。三个保留值只是充分判据的例外，未宣称它们必有核。

**实际 germ 已进入单射区。** 完整 $7\times7$ 生成元在整条纯呼吸线上有固定 $5\oplus2$ 分解，并保持一个签名 $(2,3)$ 的形式；由此严格得到 $a=b=0$、$x=y$、$x^tx=1$。该线上真实 $P_7$ 核就是原轨道暗源。偏离它后，实际解析运输给出
\[
\beta=z_a^2\gamma(z_b,z_a),\qquad
\gamma(0,0)=-\frac{675}{7664}<0.
\]
因此真实混合 germ 的一个固定穿孔邻域中，每个非零各向异性端点都满足上述完整核定理。慢呼吸项没有被丢掉：它在整条不变线上严格为零，已先从实际解析函数中因子化。

**需要证明的端点条件也进一步减弱。** 在首个 crest 的实际等腰端点线上，只需在任意一处证明 $\beta\notin\{0,1/2,1\}$。解析延拓随后给最小作用量匹配点附近的单射点；同频正常多项式与完整横向 Jacobi 参数使全部有限正常层的观测 germ 无共同核。有限 jet 则给局部加权观测 Gram 的某个有限 $\epsilon$ 幂下界。这还没有把一个正的局部 Gram 等同于相干出射振幅，后续真实渠道连接仍须另证。

**小尺度入口已推进到真实的一维强迫链。** [实际 corner action](work/corner-action.md) 用矩阵 Riccati 比较支付一致的三次作用量，排除了形式方程可能留下的未知角函数。[局部响应](work/corner-response.md) 随后证明纯角向首项、共同有限能量漂移，以及同阶形状与 Yukawa particular 项的精确相消。外区齐次连接系数仍须保留，不能把这些局部相消说成完整低阶系数为零。

[完整呼吸响应](work/breathing-response.md) 进一步去掉已知超荷方向，得到实际四态三对角链及全部源。保持实际观测不变的两次消元后，只有链首端强迫项；其符号由实际 Jacobi 方程严格决定。具体地，若 $h=\lambda'$、$\omega=\sqrt3$、$a$ 为同一井的各向异性 Jacobi 解，则
\[
F=\frac{9\sqrt6}{4\sqrt\lambda(\omega-h\lambda)}
\left[a'-\left(\frac h\lambda+\frac{2\omega}{\lambda^2}\right)a\right].
\]
相应 Riccati 屏障的严格余量为 $3/(2\lambda)>0$，故取 $a>0$ 时整条向内支上 $F<0$。井端真实 Frobenius 数据的四个相对符号为 $(-,+,+,+)$，所以仍须处理混号边界。

**真实连接已有非零判决。** [呼吸连接定理](work/breathing-connection.md) 将链首源纳入一个五态三对角系统。其实际井端符号为 $(+,+,-,-,-)$；二阶 compound 的正性保证后续不可能出现“负分量在正分量之前”的额外变号。完整无对数 Frobenius 展开随后给出
\[
y(\lambda)=C_0+C_1\lambda+O(\lambda^2),\qquad
\boxed{(C_0,C_1)\ne(0,0).}
\]
若 $C_0=0$，更有 $C_1>0$ 及两个半整数模式的严格符号约束。这是同一实际井归一化的连接结论，未另选源。

[完整 corner 模观测](work/corner-mode-observation.md) 已算出这两个快模在真实 crest 比例上的非零角向观测。一个会在同阶贡献的 Cartan 模也保留计算；加上其完整 Yukawa 馈入后，它的领先观测恰好为零，不能用删去它来代替这项相干核算。具体模式代数给出条件式首项 $\beta(c)\sim(5/16)C_0c^2$，或在 $C_0=0$ 时给出 $\beta(c)\sim(35/96)C_1c^3$；尚须支付同一实际混合轨道的一致内外匹配余项，才能把这两式写成实际渐近定理。

**当前缺口。** 非零呼吸连接已经证明；剩余有限运输关口是把它一致地接到固定比例的实际 crest，而非再次判断任意源或局部系数。[实际 corner 匹配](work/corner-matching.md) 已支付端点各向异性参数的归一化与保留完整 Cartan 馈入的传播界，也排除了固定外截面二次初值余项的影响。仍缺扣除真实连接项后的各向异性一致余项：在 $C_0=0$ 分支，一个固定截面上的近似零误差可以压过第二首项，不能直接丢掉 Green 积分的齐次上限项。之后还须控制完整 BFSS 场在隧穿尺度上的相对误差、两个完整交叉及全部激发 SU(2) 出射渠道。没有新的 SU(3) 本征态、完整无点谱窗口或统一正点谱上界。

## 前次实际禁阻路径与完整交叉

续于 cache `e9848e377af87f8fdbd6a3dda76b3b5f56d7c4e5`。主证明为 [实际禁阻路径](work/forbidden-path.md)、[岸边匹配与第二交叉](work/forbidden-shore-match.md)、[实际禁阻运输](work/forbidden-transport.md)；[crest 观测块](work/crest-observation-kernel.md) 记录一个新求出的完整运输系数及其适用边界。以下均为解析推导或精确有限代数，没有轨道数值积分、谱离散化或数值验证。

**先否决一条看似可行的实际路径。** 单位根长规范取 $j^2=3/4$、$E_0=9/2$。纯强不稳定各向异性分支确实到达 $a=b=3c/2$，但保留它自身的虚动量后，实际分离能量满足
\[
e_{\rm rel}>\frac14,\qquad
e_{\rm int}=E_0-e_{\rm rel}<\frac{17}{4}
<\min_c\left(4c+\frac{j^2}{c^2}\right)=3\sqrt[3]3.
\]
所以它不能转成所需的实内部运动。这是对一个已选禁阻特征的真实否决，不是 SU(2) 谱阈值或新的结合能估计；仅有正的 spectator 能量不够。

**混合呼吸分支完成同动量匹配。** 实际三角主势
\[
U_T(u,v)=\sqrt2u+\sqrt2\sqrt{u^2+3v^2}
+\frac{j^2}{2}(u^{-2}+v^{-2})
\]
严格凸，因此每个端点有唯一的井侧零能欧氏极小轨道，定义真正的 $S_T$。在 crest 端点 $(u,v)=(c/\sqrt2,2c/\sqrt3)$ 保留 $\nabla S_T$，并令 $P_4$ 内部与相对运动的虚时间相等：
\[
\frac12\int_{C_+(e_{\rm int})}^{c}
\frac{dC}{\sqrt{4C+j^2/C^2-e_{\rm int}}}
=\frac{\sqrt{j^2-2e_{\rm rel}v^2}}{2e_{\rm rel}}.
\]
两端极限的相反符号严格给出解，并满足
$0<e_{\rm rel}<E_0-3\sqrt[3]3$。同一轨道的两个虚动量在同一时刻归零；继续为实时间后，内部半径有界，相对距离趋于无穷。

**已付全形状的最小性与非退化。** 对 Gram 矩阵作保持特征值的等腰投影，实际形状度量、三角势、选定根的四量子势均不增加。井侧作用量严格凸，$P_4$ 到允许区的实际作用量凸；在上述匹配点有完整向量关系
\[
\nabla S_T(q_*)+\nabla S_P(q_*)=0.
\]
因此这是选定根的完整形状空间中唯一的单次 $T\to P_4$ 换带最小作用量轨道。首个 crest 横截，两个 crest 切向的 Hessian 正定；实际两段的横向 Jacobi 形式为正。岸边是该轨道的二次转向。尚未把允许反复换带的全局最小值、其他路径或其相干项排除。

**井内量子系数已经接到真实解析运输。** 在全部三个正常坐标上构造收敛的实际不稳定参数化，权重为 $(3,\nu,\nu)$、$\nu^2=21/2$。随后解实际矩阵规范方程
\[
D_\Omega\mathcal O=A_F(z)\mathcal O-\mathcal O A_0,
\qquad \mathcal O(0)=I,\qquad
\mathcal O^\sharp\mathcal O=I.
\]
这里使用复双线性 Clifford 转置；未延用实时间的 Hermitian 正性。完整内部频率的精确非共振和解析主级数估计证明收敛。每个固定有限正常层的全部领先运输 germ 恰为
\[
a(z)=f(z)\mathscr V(z)z_b^{n_b}P_N(z_a,z_s),
\qquad G_0P_N=gP_N,
\]
其中 $P_N$ 保留整个同频重数空间。实际 $\partial_a\mathcal O(0)=-\mathsf J$；加上移动投影后，第一剩余 $\mathbf7$ 系数恰为上轮已经证明单射的 $-P_7\widehat{\mathsf J+\mathsf K}$。全超荷 Ward 恒等式同时证明被运回的剩余八平面始终位于原固定四十维补空间。这里支付的是收敛的领先运输与其坐标余项；尚未支付完整 BFSS 场的指数精度重建。

**端点矩阵也已实际降阶。** 对整条等腰图求出了固定交换算子 $\mathcal J$，满足 $[\mathcal J,M(u,v)]=0$ 和 $\mathcal JR=Rg_4$。因此原四十维补空间中的剩余框架精确为五个 $\mathbb C[g_4]$ 块，而不是只有首个 jet 偶然有这种形式。固定配对基把完整基本方程变成显式的实对称 $7\times7$ 矩阵 $H(u,v)$，全部非对角项非负；扣除已保持的两个超荷方向后，端点由同一实际规范的两个实五维向量决定：
\[
D_\Omega O_+=H(u,v)O_+-O_+H_0,\qquad
v_+=O_+^{-1}r,\quad v_-=O_+^tr,\quad v_+^tv_-=1.
\]
相反复结构的块按逆转置保留，物理自旋重数没有删去。这个实际方程比未知大矩阵更具体，但其右侧有井归一化项；未归一化传播的正性不能直接推出所需投影的单射。

**必须保留第二个完整交叉。** 新轨道的根长比 $\eta=a/c=b/c$ 从 $3/2$ 严格增加，而岸边必有 $\eta\ge5/2$，故必经 $a=b=2c$。此处完整中性快簇为
\[
\mathcal P=P_{004}\oplus P_{200}\oplus P_{020},
\qquad \operatorname{gap}(\mathcal P,\mathcal P^\perp)=c.
\]
在同时处理实际 Hamiltonian 与十六个超荷的明确参考共振规范中，六个带电快因子的端点选择规则给出
\[
P_LK_jP_{004}=0\quad(j=1,2,3),\qquad
P_LK_4P_{004}=I_{\mathcal S}\otimes m_4\otimes I_C,
\]
\[
m_4:2\mathbf1\oplus2\mathbf7\oplus\mathbf{21}\oplus\mathbf{27}
\longrightarrow2\mathbf1,
\qquad P_L=P_{200}+P_{020}.
\]
所以第一允许系数只看两份标量；未把该标量矩阵假定为非零。整个 $K_4$ 跨块与实、复慢动量无关，全部 Cartan、子块简并和相干项保留。实际 $P_4$ 首阶运输还保留 $\Lambda^2\mathbb V=\mathbf7\oplus\mathbf{21}$，这部分不能经该系数转入长根对。

第二个交叉不要求把 $P_4$ 转成其他带：$P_4$ 本身已通向目标出射支。文中给出一个条件明确的局部复 ODE 连接引理：**若同一实际场的三簇约化及余项已受控**，则跨越 $O(\sqrt\epsilon)$ 交叉层后，归一化 $P_4\to P_4$ 块为 $I+O(\epsilon^7)$，到长根对为 $O(\epsilon^{7/2})$。未知的长根入射系数仍可能相干贡献，不能删去。这个条件式引理不被当作已证明的完整 BFSS 散射振幅。

**现在的确切关口。** 同一场在井附近产生非零 $\mathbf7$ 的结论，已从形式量子级数推进为真实解析 germ；但其端点投影可以重新为零，不能由全运输可逆推其观测单射。首个 crest 上新算出的完整块
\[
P_7GP_{\mathbf1}=-\frac{ij}{4c^2}|v_4\rangle\langle\omega|
\otimes I_{\mathcal S\widehat\otimes\mathcal F_C}
\]
排除了纯标量的局部不变性，却没有排除 $\mathbf1\oplus\mathbf8$ 的相干抵消，也没有把零出射变成零 Dirichlet 迹。下一步应直接判定这一个解析候选在首个 crest 上的观测及其横向 jet；然后支付完整无限快空间的指数精度连接，接回全部激发 SU(2) 子态与实际外部匹配。原固定诊断扇区、避阈值能窗及最终全物理扇区高能上界的量词均未改变。

## 前次同一井候选的量子核判决

续于 cache `943ebe63365d44e0f2ae551ef3cbc224ee17850a`。上轮留下的最低法向态关口已被推进到实际量子方程，主证明见 [量子修正与暗条件](work/quantum-dark-kernel.md)，实际系数见 [量子源](work/quantum-shape-source.md)，完整重数核见 [量子核表示](work/quantum-kernel-representation.md)。没有把经典形变参数直接代成半经典宽度。

**完整法向约化。** 正极分解的三个 Gram 形状坐标给出质量为一的频率
\[
3,\quad\nu,\quad\nu,\qquad\nu^2=21/2.
\]
其中包含呼吸和两个同频无迹形状模。对真实相干父向量逐项求旋转生成元，证明非标量首项恰为已求出的完整共转矩阵 $G_0$；纯父表示的 $k(k+6)$ 修正为标量。机械联络、根 Berry 项及形状导数的阶数也已核对。内部能差所在的有理线性空间满足 $\nu\notin\mathbb Q+\mathcal L$、$\mathcal L\cap\mathbb Q=0$，故每个 $G_0-g+\nu$ 在完整内部纤维上可逆。没有使用实轴散射 resolvent 或假设 LAP。

**先求同一候选的修正，再检验暗条件。** 令 $a$ 为满足 $G_0a=ga$ 的真实领先系数，$\mathsf K=R_qR^t-RR_q^t$ 为移动强制投影的实际生成元。第一形状创建态的离核分量被实际方程唯一固定为
\[
\boxed{
P_+b_{1a}=-\frac1{\sqrt{2\nu}}
P_+\left[(G_0-g+\nu)^{-1}G_q+\widehat{\mathsf K}\right]a.
}
\]
这里 $P_+=1-P_{\mathcal D}$。标量法向源、标量三次项和全部同一内部本征空间的自由修正均保留；前两者在求逆后仍留在原暗空间，自由修正则位于不同的振子输出层，不能抵消上式。只检验未经求逆的创建源会得到另一个问题。

**完整纠正后核为空。** 实际 Sylvester 方程
\[
(\nu+i\operatorname{ad}_{M_0})\mathsf J=iM_q
\]
使上式精确化为 $P_+\widehat{\mathsf J+\mathsf K}\,a$。在原四个活动 Clifford flavor 以外的全部二十四个生成元上，实际系数的复双线性 Gram 为
\[
\boxed{D_{\mathrm{sp}}^tD_{\mathrm{sp}}
=-\frac{675}{7664}I_8\ne0.}
\]
这不是 Hermitian 正性声明。[精确证书](work/quantum_shape_correction.py) 在十五维循环矩阵空间解方程，直接代回验证，且正确区分物理复数与四元数转置。

四个活动 flavor 的联合手征使这项与其余活动项不可能相消。若纠正后离核分量为零，非退化的额外八个生成元及原 Spin(4) 不变性会强迫五个 flavor 的复 $\mathfrak{so}(5)$ 不变性。负剩余手征的完整 $672$ 模物理第一最高权为 $5/2$，其余完整 $\mathrm{Cl}_{16}$ 模上界为 $2$，不能形成物理 Spin(5) 单态。因此
\[
\boxed{
\ker\left[P_+\widehat{\mathsf J+\mathsf K}
\big|_{\mathcal K_{\mathrm{orbit}}\cap\mathcal F^{\operatorname{Spin}(5)}}\right]=0.
}
\]
该判定作用于整个原物理轨道暗核，并不限于零内部能量或某一个 spectator 极化。

**进一步支付实际 $\mathbf7$ 观测。** 上述结论随后加强为
\[
\boxed{
\ker\left[P_{\mathbf7}\widehat{\mathsf J+\mathsf K}
\big|_{\mathcal K_{\mathrm{orbit}}\cap\mathcal F^{\operatorname{Spin}(5)}}\right]=0.
}
\]
这里 $P_{\mathbf7}$ 是实际剩余 Spin(7) 的七维分量，不是任意正手征投影。原 $294$ 恰为八维负半旋量上的四次调和对称张量。只保留七个输出后的外部核可精确分类：负外部半空间给出五次调和多项式的梯度，恰为 $672$；正外部半空间的梯度关系是 $p=5w$、$h_v=g_vw$，可积性使 $Dw$ 对称且与七个 Clifford 生成元全部反对易，由其体积元为 $\pm I$ 得 $Dw=0$，四次齐次性再使该分支为零。因此没有额外标量隐藏核，仍由完整物理最高权差排除单态。辅助 Spin(7) 仅用于这项代数分类，未被误当成整个实际矩阵的对称性。移动框架对实际 Spin(7) 等变，故同时支付 $P_{\mathbf7}(q)$ 的导数。

**同频简并也已处理。** 非共振使同一领先能量固定呼吸数 $n_b$、总形状数 $N$ 和内部能量 $g$。保留全部相干系数后，$N+1$ 层条件是
\[
(z_a\mathcal D_a+z_s\mathcal D_s)A_N(z_a,z_s)=0.
\]
其中 $\mathcal D_a$ 可以直接取已证明单射的实际 $\mathbf7$ 行。最高 $z_a$ 次数先迫使一个系数为零，再逐项递推，全部系数均为零；无需删除 shear 行或把振幅改成概率和。因此每个固定有限法向激发层的同一非零候选，都有不可消去的首个 $\sqrt\epsilon$ 剩余 $\mathbf7$ 修正。在共同法向图上余项受控时，其范数至少为 $c_{n_b,N,g}\sqrt\epsilon\|u_0\|-O(\epsilon)$。未声称对随 $\epsilon^{-1}$ 增长的激发数一致。

**原命题边界。** 无约束的井态修正仍然可解；本次排除的是继续严格留在旧强制暗投影内，并进一步排除其离核部分全部进入标量块。实际 $\mathbf7$ 分量现在已在井内被强迫，但还没有证明它到达正规 crest 时保持非零，更没有接到完整 SU(2) 子谱的出射振幅。未定标量块仍属于完整 crest 核的未知部分；复禁阻传播、更高顶点和全部相干渠道仍须处理。没有新的 SU(3) 本征态、完整无点谱窗口或正点谱上界。

## 前次实际运输与形状核判决

续于 cache `cd7db1a7b032da853164c376972aba8dc3d50ebb`。本次沿已给出的规范强制投影 $P_{\mathcal D}$ 继续计算，未另选测试源。主要证明在 [实际形状运输核](work/shape-transport-kernel.md)，其动力学和表示论输入分别为 [形状导数证书](work/shape-transport-jet.md) 与 [完整核表示](work/shape-kernel-representation.md)。

**全部第一运输已约化为实际 Clifford 方程。** 从内禀形式及实际根超荷直接求得
\[
H_{1,T}=\mathcal B_T\cdot\xi
-\frac{i\sigma}{2}\sum_r\frac{(\alpha_r\cdot\theta_C)^tQ_{r,\sigma}}{r}.
\]
全部快与 Cartan 因子构成 $\mathrm{Cl}_{56}$；根联络、Cartan 旋转及带内 Yukawa 都是其实际二次生成元。剩余八平面的 Cartan 系数有精确 Gram
\[
\beta^2=\frac{a^2+b^2+c^2}{2abc}>0.
\]
计入 $P_{\mathcal D}$ 的基底导数和任意真实角运动后，离核分量仍是八个等强度 Clifford 双线性的完整相干和。其 $128$ 维活动暗半块的核为 $35$ 维、秩为 $93$；复速度的全迷向特例也已处理，代数秩保持，正性不被延用。因而“整个暗丛不保持”仍不能推出“没有实际平行暗态”。完整源及该核的推导见 [源项](work/dark-transport-source.md)、[Clifford 核](work/dark-clifford-transport.md) 和 [协变运输](work/dark-band-transport.md)。

**精确旋转轨道确实保留物理暗态。** 对原高角动量井的实际 rank-four 等边相对平衡，把快态和完整 Cartan 空间的共转项全部计入。单位根长时，实际 $56$ 维实基本矩阵满足
\[
(4M^4+33M^2+27)R=0,
\qquad R^tM^2R=-\frac{15}{4}I_8,
\qquad R^tM^4R=\frac{387}{16}I_8.
\]
完整残余循环空间精确为四个八维方向；其活动 $\mathrm{Cl}_{32}$ 的 flavor Spin(4) 不变量共 $588$ 维，负残余手征占 $294$ 维。因此沿整条实际轨道持续留在强制暗空间内的最大初始空间为
\[
\boxed{\dim\mathcal K_{\mathrm{orbit}}=294\cdot2^{12}
\quad\text{每个 circulation}.}
\]
这不是冻结 Yukawa 的替代运动。进一步构造了零内部运输能量、偶宇称的 Spin(5) 单态，支付周期、实际相干父表示及等边增强 Weyl 稳定子；至少一个物理 $C$ 号保留。相干评估对 $k\ge7$ 是同构，按 Hilbert--Schmidt 规范有
\[
\mathcal E_k\mathcal E_k^*=Ck^{-11/2}(I+O(k^{-1})),
\]
所以这项实际父表示入射没有隐藏的指数小量。完整证明见 [实际轨道核](work/rotating-orbit-dark-kernel.md)，基本矩阵来源为 [轨道源矩阵](work/rotating-orbit-transport.md)。尚未求其横向量子本征态。

**实际形状运动改变了共同核判决。** 保持两个角动量 $j$，在单位井点令 $\dot u(0)=\delta$、$\dot v(0)=-\delta$，随后严格按
\[
\ddot u=j^2/u^3-\partial_u W,\qquad
\ddot v=j^2/v^3-\partial_v W,
\qquad W=\sqrt2u+\sqrt2\sqrt{u^2+3v^2}
\]
演化。完整系数的一阶参数导数包括角速度、Yukawa、根框架及实际形状频率 $21/2$。对同一运输后的残余八平面，原四阶关系的真实横向导数满足
\[
\boxed{F_1^t(1-P_{\mathcal C_0})F_1=\frac{210681}{8}I_8.}
\]
十六个完整领先超荷保持平行，故所有残余线都在固定四十维补空间内；上式证明每个充分小的非零 $\delta$ 都张满这个补空间。这里不把张满本身当作核证明。

随后使用实际残余线的反射乘积构造全测地闭包。直接核对的 Wolf 原始分类把闭包限制为 $\mathbb RP^4,\mathbb CP^4,\mathbb HP^4$，由点反射乘积生成的连通群均含锚定的实 flavor SO(5)。一个共同暗态必须处在负手征的完整 $672$ 维不变量中。其物理 Spin(5) 第一最高权一律为 $5/2$；保留的实际超荷 $\mathrm{Cl}_{16}$ 因子第一最高权至多为 $2$，无法配成物理单态。因此，对每个充分小的非零真实 $\delta$，
\[
\boxed{
\bigcap_{|t|<T}\ker\bigl[(1-P_{\mathcal D}(q_\delta(t)))
U_\delta(t)\big|_{\mathcal F^{\operatorname{Spin}(5)}}\bigr]=0.
}
\]
这是同一个领先振幅满足实际运输方程后的完整共同核，不是独立测试源能否被某个算子看见。有限维解析性还给出一个有限幂的运输 Gram 下界 $C|\delta|^{2m}$；它不是辐射 Gram，也没有宣称穿越禁阻区的宽度下界。所有证书均为精确代数，没有数值积分或谱离散化。

**下一关已经更具体。** 精确旋转轨道上的非零核与真实形状运动下的空核必须同时保留：前者排除“反复绕行必定泄漏”的捷径，后者排除把强制暗空间延续为这族运动上的不变物理带。当前应将该有限阶离核机制带入同一井候选的横向量子方程及复禁阻传播，求出剩余标量重数块和首次高阶有效耦合，再接完整 SU(2) 子谱及全部相干出射渠道。非零 $\delta$ 使主能量提高 $O(\delta^2)$，不能自动代替集中在 $\delta=0$ 的最低法向态。原固定诊断扇区和阈值间区间仍保留；没有新精确本征态、无点谱窗口或 SU(3) 正点谱上界。

## 前次原补列判决与正规交叉

续于 cache `aa6482b1500d8f4603dfc6fafc596abb58e1c025`。本次新增证明集中在 [原有限高度补列](work/nonperturbative-kernel-audit.md)、[完整共线屏障](work/rotating-well-crossing-barrier.md)、[正规四量子交叉](work/rotating-well-escape-crest.md) 和 [实际主逃逸轨道](work/rotating-well-outgoing-shore.md)。没有重做阈值以下结合能估计，也没有把占据分支底当作实际 SU(2) 原子阈值。

**原补列的直接反例。** 保持 batch 108 原来的 \(\zeta_M\)、\(\mathcal C_{\rm weak}\)、\(U_{M,E}\) 及两个核心半径。旋转井准模的实际支撑同时满足
\[
A_{M_k}\Psi_k=\Psi_k,\qquad U_{M_k,E_k}^*\Psi_k=0,\qquad M_k=E_k.
\]
主仓已支付的完整源响应差与谱定理随后给出
\[
\boxed{\lim_{k\to\infty}
\left\|\zeta_{M_k}(H_3-E_k-i\zeta_{M_k})^{-1}
\mathcal C_{\rm weak}(1-U_{M_k,E_k}U_{M_k,E_k}^*)\right\|=1.}
\]
这里没有假设准模属于 weak source 的值域；所用源差已经作用于全部输入。所有右乘 \(U^*\) 的已准备列在该输入上精确为零，因此提高它们的比较精度不能修复此关口。任何固定幂地降低高度也不能恢复该全空间小响应目标。此证明只使用非实 resolvent，不借用待判能量上的 LAP；它同样容许极窄共振，不能推出点谱。

**同一实际场的完整屏障。** 对 \(\lambda_k=(k,k,0,0)\)、\(k=jL^{3/2}\)，保留全部快空间。固定纵向矩阵的谱隙至少为 \(aL\)，横向对角宽度至多为 \(\delta L\)。完整费米 Spin(8) 权界给出轨道角动量至少 \(k-16\)，而精确四次势控制横向非对角分量。两者合并后，足够小的固定 \(\delta\) 使该 collar 上
\[
q_{H_3-E}[u]\ge\gamma L\|u\|^2.
\]
对同一个实际齐次场作加权 IMS，保留真实边界壳项，得到
\[
\|\Psi\|_{\rm inner}\le C L^{-3/2}e^{-cL^{3/2}}
\|\Psi\|_{\rm shell}.
\]
这是全快空间的上界，非有限占据模型的无限屏障，也非辐射正性下界。有限个轴向 chart 覆盖后仍适用；同样的角动量补偿可用一般普通类型的 \(\lambda_2\) 代替 \(k\)。

**正规替代路径及完整相干消去。** 在归一化三角井能量为一、\(j^2=2/243\) 时，\(T_{111}\) 与单根四量子带的正规交叉为
\[
a+b=3c,\qquad
\min e_{\rm crest}^3=\frac{11}{9},\qquad
e_{\infty,4}^3=\frac89.
\]
有一条明确的有限禁阻作用量路径连接井与允许的四量子分支，不经过共线退化点。交叉上的完整中性快簇恰为
\[
\mathcal T_{111,+}\oplus\mathcal T_{111,-}\oplus\mathcal P_{004},
\]
整个快补空间有正隙。全部 Bose/Fermi、Cartan、方向和重数保留后，实际规范有效块满足
\[
P_4K_1P_T=P_4K_2P_T=0.
\]
二阶虚过程经过能量 \(2c\) 与 \(6c\)，两种完整偶单项式次序的贡献严格抵消；这个零在交叉的正规邻域成立，而非只在特殊形状点成立。三阶的特定端点块所需中间占据严格满足 \(N\le7\)。这个有限支撑结论不删除任何实际 Hamiltonian 快尾。随后已经求出下述三阶非零块、完整结构及强制核；实际运输与全出射核仍未判定。

随后进一步求得一个完整的局部三阶矩阵元。在等腰交叉处，明确归一化的 \(T_+,P_+\) 极化满足
\[
\langle P_+,K_3(q_*,\xi)T_+\rangle
=-\frac{4\sqrt2}{3c^{7/2}}\ne0
\]
对全部实或复慢协向量 \(\xi\) 成立。先完整计算静态系数，再用实际 Hamiltonian 的总次数过滤证明：整个三阶块都不依赖 \(\xi\)，且没有 Cartan Clifford 因子，故
\[
P_4K_3P_T=\mathsf M_3^{\rm fast}\otimes I_{\mathcal F_C}.
\]
势、Gauss、完整 Clifford 虚过程、原始三阶、框架及 Moyal 项都已计入；精确符号证书与逐项证明保存在交叉笔记中。所选极端源块在两种物理 C 号中都有非零观测，等腰附加稳定子也已处理。

**首次非零块的核已经得到实质判定。** 对全部十六个实际超荷使用同一次正常形；低阶交叉电荷块的次数不足以连接两个端点，因此三阶块在交叉上 intertwine 完整快超荷。记其 \(\mathrm{Cl}_{16}\) 不可约模块为 \(S\)、\(\dim S=256\)，\(V=\mathbf1\oplus\mathbf7\)、\(W=V\oplus\mathbf8\)。完整快源与目标分别为
\[
\mathcal F_T^{\rm fast}=S\otimes2W,
\qquad
\mathcal F_4^{\rm fast}=S\otimes V^2.
\]
目标剩余表示 \(V^2=2\mathbf1\oplus2\mathbf7\oplus\mathbf{21}\oplus\mathbf{27}\) 没有源中的两份 \(\mathbf8\)。故
\[
\boxed{S\otimes2\mathbf8\subset\ker\mathsf M_3^{\rm fast},
\qquad \dim\ker\mathsf M_3^{\rm fast}\ge4096.}
\]
这是8192维完整快源中的强制核，非任选源的辐射检验。已算出的非零块进一步使剩余 \(\mathbf7\) 矩阵满秩；未知只剩一个 \(2\times2\) 标量重数矩阵 \(m_{\mathbf1}\)，且
\[
\dim\ker\mathsf M_3^{\rm fast}
=4608-256\operatorname{rank}m_{\mathbf1}.
\]
恢复 Cartan 和稳定父类型后，强制部分在每个物理 C 号的 generic body 空间中均非空；它不能被一次物理投影整体删掉。这个三阶核不保证在实际运输或更高阶下保持，更不等于实际匹配共同核。

**从允许形状到真正主逃逸管。** 在不变的等腰子流形上，四量子主 Hamiltonian 精确分离为
\[
p_4=\left(p_c^2+4c+\frac{j^2}{c^2}\right)
+\left(\frac{p_R^2}{2}+\frac{j^2}{2R^2}\right).
\]
由一组明确的能量一初值，得到 \(R\to\infty\)、内部尺度保持正的紧区间，以及
\[
p_R\longrightarrow\sqrt{2\delta_*}>0,\qquad
\delta_*=1-\left(\frac{1000}{1089}\right)^{1/3}.
\]
整个快补空间沿途保持正隙；该轨道还有开放的逃逸相空间邻域。完整子谱的精确投影不等式也已写出，但它只有在实际同场出射系数上取得相对残差控制后才能用于辐射，不能将一个另选子包或局部非零场当作出射幅。

**接下来的验收关口。** 优先计算实际三角带运输对这个由超荷定义的强制核的作用，并处理可带 Cartan 因子的下一阶耦合；同时求出剩余标量重数块。完整核心候选必须沿同一场转入 hierarchical \(2+1\) 图，再接完整 SU(2) 子谱和全部相干出射振幅。所选系数的复动量取值已经支付，不再列为未知；实际井场到达、核在运输中是否保持、其他路径与高阶项的相干抵消仍未支付。所查 predissociation 定理不提供这些 BFSS 特有输入。

本次也纠正了辅助表示账本的两项解释：原固定 \((9,9,9,0)\) 诊断窗继续保留；中间 Spin(8) 分支 \(r\) 不是彼此独立的径向系统，实际形状联络具有明确非零的 \(r\)-混合。精确整数重数表仍成立，证明及可复核脚本见 [分支运输核查](work/branch-transport-audit.md)。这项纠错不计为新的谱排除。

## 前次旋转井与核心关口判决

续于提交 b8fd9229d5877bceaadcf6494bea422f1cfc321a。完整证明见 [三占据旋转井](work/occupied-rotating-well.md)。这是对一个原先明确列为未知的充分关口的反证，没有把准模当成本征态。

完整残余 \(T^2\) 中性要求，在总快占据数为三时，三个有向根只能各占据一次，电荷形成两个方向的 circulation。因此整个带——包含全部 Bose/Fermi 装饰、Cartan Clifford 因子和带内简并——具有标量主势
\[
W_\triangle=|b^1-b^2|+|b^2-b^3|+|b^3-b^1|.
\]
在等边形状附近，它与整个快补空间有统一谱隙。

固定完整 rank-four 空间角动量后，正交 Jacobi Gram 矩阵 \(G\) 上的主势为
\[
\mathcal U_j(G)=W_\triangle(G)+\frac{j^2}{2}\operatorname{tr}G^{-1}.
\]
它在等边形状的全部三个形状方向都有严格正 Hessian。真实量子实现取普通 Spin(9) 类型 \((k,k,0,0)\)；精确径向离心系数为 \(\epsilon^2k(k+6)/2\)。分支与 Casimir 估计证明，完整快带简并只影响低阶矩阵，不能用其删除主井。

进一步用完整快补空间的纤维逆递推任意指定有限阶。各阶关于慢动量都是有限多项式，故修正列可实现为保紧慢支撑的有限阶协变微分算子；快加权图支付实际 \(L^2\) Taylor 余项。辅助矩阵井保留全部简并、精确父类型和 Weyl 约束，其本征场经实际列重构后满足
\[
\|(H_3-E_{k,m})\Psi_{k,m}\|
\le C_m L_k\epsilon_k^m,\qquad
\epsilon_k=\frac{\sqrt6}{27k},\quad L_k=\epsilon_k^{-2/3},\quad
E_{k,m}=L_k(1+O_m(\epsilon_k)).
\]
这里 \(\|\Psi_{k,m}\|=1\)，\(\rho/L_k\) 支撑在 \(2/9\) 的任意固定小邻域。每个 \(m\) 固定后再令 \(k\to\infty\)；不要求收敛的全阶展开。

在 \(h=E^{-3/4}\) 的原核心缩放下，残差为 \(O_m(h^{2m})\)。若吸收在 \(|x|\le A/h\)、\(A>2/9\) 内为零，则这些向量也避开吸收。因此不存在某个固定 \(N\)，使完整物理空间的吸收逆对所有小 \(h\) 都满足 \(Ch^{-N}\) 上界。原接口取充分大的 \(R(E)=AE\) 正属于此情形；[原框架](work/escape-framework.md) 的停止条件已触发。

空间标签随 \(E\) 增长，\(k\asymp E^{3/2}\)，所以该反证针对全扇区核心关口，不是原固定诊断窗的核计算。相同慢相空间点上的快带间隙，也不消除其他动量处的开放渠道。下一步须在允许超多项式小泄漏的框架中判定完整共同出射矩阵的精确核；有限阶正常形和散射完备性均不支付这一判定。没有新本征态、无点谱能窗或正点谱上界，全程未运行数值。

## 前次表示结构与实际约化推进

续于提交 829bc957465f84c617ead3673ac424e7f6b53183。完整证明见 [物理色支撑](work/color-reduction.md) 与 [Yukawa 及局部约化](work/yukawa-reduction.md)。本次没有改写原匹配方程充作新结果，而是计算实际算子所允许的表示和约化机制。

首先，完整 Clifford 模块的两种费米宇称分别满足
\[
\mathscr F_3^\pm\simeq2^{15}V_{(1,1)}^{\otimes16}
\quad\text{作为 SU(3) 色表示}.
\]
使用 2026 年 Biswal–Jeralds 的 type-A 张量积分量定理，并显式验证权条件，得到其色支撑恰为
\[
p,q\ge0,\quad p\equiv q\pmod3,\quad
2p+q\le48,\quad p+2q\le48.
\]
Gauss 约束据此给出所有物理态一致的 sharp 界
\[
\sum_a\|G_B^a\Psi\|^2\le576\|\Psi\|^2.
\]
所以高能缩放 \(h=E^{-3/4}\) 下总色动量为 \(O(h)\)。总色最高权趋于无穷不对应本题的高能极限；仍然无界的是轨道重数、空间旋转标签及可能的中间耦合标签。

随后直接计算实际 Yukawa 系数。色伴随生成元的对称乘积在 \(\mathbf1,\mathbf8,\mathbf{27}\) 上具有非零特征值 \(-6,-3,2\)，从而其反对易积张成全部实对称 \(8\times8\) 矩阵。完整 Clifford 括号链给出
\[
\operatorname{Lie}_{\mathbb R}\{\Gamma_I\otimes A_a\}
=\mathfrak{so}(128),\qquad
\operatorname{Comm}\{B_I^a\}
=\mathbb CI\oplus\mathbb C(-1)^F.
\]

更强的是，这个分类经过实际 Gauss 动能后仍可用于坐标依赖的局部投影。任意物理水平一阶 jet 先迫使与 \(H_3\) 对易的乘法矩阵沿水平方向常数；九个矩阵位于八维色空间，使机械连接的曲率张成全部规范方向，继而迫使它处处常数。因此完整物理空间上的 \(C^2\) 纤维乘法约化投影只有
\[
0,\quad I,\quad\Pi_{\rm even},\quad\Pi_{\rm odd}.
\]
这排除了由额外光滑局部费米子子丛提供精确保护的机制；空间旋转等非局部投影和单个本征态的相干消光仍未排除。

实际开放投影仍包含子 Hamiltonian 的径向谱切断，全部激发二聚体、简并和相干项保留。下一关必须控制真实谱切断后的全局传输；不能把上述系数 Lie 代数直接当作固定扇区内 \(\ker A_E\) 的作用，更不能由它宣布 \(T_E\) 单射。本次取得实际算子的结构定理，尚无新的谱排除或本征态。全程为解析推导。

## 前次共同 current 与核心推进

续于提交 9e7875b36ec15fe050f4003d8a39dce2a9269605。推导分别见 [共同 current 的正估计](work/joint-current.md) 与 [增长核心的响应](work/core-response.md)。本次沿同一框架处理两个此前未付的具体部分。

首先，构造三个 binary face 共用的 Weyl 不变二次齐次半径 \(\Phi\)，在深管中精确为 \(r_a^2/2\)。以同一个十八维场和共同 Hardy 权完成平方，得到
\[
\langle u,i[-\Delta/2,\mathscr A_\Phi]u\rangle
\ge\tau\int\nabla u^*(\operatorname{Hess}\Phi)\nabla u
+\kappa\int\mathcal W|u|^2,\qquad \mathcal W\ge\rho^{-2}.
\]
完整有符号 bi-Laplacian、两个不相容 Jacobi 权及一个明确对数分区的全部 kinetic IMS 均已支付。保留的退化 Hessian 动能还把实际 bulk 源的粗 current 费用改善到 \(C_{\varepsilon,\mathcal I}R^{-3}n_R^2\)。这个源预算尚须返回同一物理场；前次运输后的真实测试 \(\mathcal D_E^*\mathcal C_E^{-*}\mathscr A f\) 仍完整保留。

其次，在原固定扇区构造严格支撑于增长核心内的实际二聚体传播包，得到
\[
\|(P_h-1-iW_h)^{-1}\|\ge cR_h/h.
\]
因此物理接口 \(R(E)\asymp E\) 已强迫至少 \(h^{-2}\) 的损失；固定缩放紧核的更小损失不能直接使用。

对全标签核心分析有关的 principal SU(3) 旋转解，还证明七个形状零模的四阶能量在允许二阶径向松弛后全部抵消，并构造同一 Gauss、同一完整角动量下的精确路径，能量变化为 \(-96b^6+O(b^8)\)。它排除该点的局部能量极小值，未被升级为动力学不稳定或量子谱结论。

下一关是共同物理测试与完整图／源返回的加权控制，再接同一增长接口的核心上界。原共同核、无点谱能窗及 SU(3) 正点谱上界均未判定；全程没有数值验证。

## 前次实际运输推进

续于提交 db2cf9611793eddbf604a083ba95289ca07c8e3f，完整推导见 [同一实际场的正常形运输](work/actual-frame-transfer.md)。本次调整了列构造：保留旧物理正交分解和它已经建立的完整补空间逆，新列只承担可逆坐标变换。因此无需另做一个会产生新 Hamiltonian 源的辅助 Gram 归一化。

对完整新旧列差作严格中心动量 cap，并逐项支付真实 chart、fast graph、正常形 flow、原 exact Gram 和高频修补源。由此在同一个候选上得到精确式
\[
(K_0+aM_\Lambda-E)f=s_{\rm nf},\qquad
\|s_{\rm nf}\|_{Y_{b+6}}
\le C_{\rm pol}(\|f\|_{X_b}+\mathfrak S),
\qquad f=S^{-1}I_0^*\Psi_{\rm ext}.
\]
这里 \(a=m^{-5}\)，\(M_\Lambda\) 是完整有限 child 窗压缩，\(Y\) 是形式对偶空间。五阶 \((1-\Pi_\Lambda)\mathcal M\Pi_\Lambda\) 源没有删除：其直接 retained 分量由完整列差取得额外权，完整补空间返回则由旧混合列的一权界支付。全部激发二聚体、简并和相干项始终保留。

实际源预算先独立闭合，再对同一个 \(f\) 过滤并作合法零迹 current 配对。结果为固定 \(E_*,c>0\) 下
\[
T_C[f]+c(E-E_*)\langle f,af\rangle
\le C_{\rm coll}(E,\Lambda,R_0)\mathfrak S^2,
\qquad E>E_*.
\]
外部起点可承担能量、窗口和阈值距离的固定多项式费用；内 collar 的源常数不被当成远端小量。该式首次把前次完整 child 正性接到原实际匹配场，右侧仍是同一个核心的真实注入与完整返回，不能置零。

下一关收束到同一界面的跨 cluster current 与增长核心返回。继续提高单独远端余项的阶数已不是优先事项。本次没有新增本征态、无点谱能窗或全扇区正点谱上界；全程为解析推导。

## 前次实际源推进

续于提交 1a6563a0f2888785e121c577acd686a00dc4e713，详见 [实际系数的源图与完整回返](work/actual-source-graph.md)。本次沿原端部框架支付两个实际预算，没有重新选择核心候选态。

对原实际方程 \((K_0-E+W_E)u=s_0\)，保留精确高能余部
\[
h=(1-P^2)u=\frac{1-P^2}{K_0-E}(s_0-W_Eu).
\]
原 \(5/2\) 权增益与实际 parent 动量图插值后，固定有限阶 \(j\) 满足
\[
\partial_C^j h\in L^2_{b+2-j/2}.
\]
因此完整有限 child 窗上，原先卡在五阶的 \(r^{-6}p_C^2\)、\(r^{-7}p_C^4\) 等 post-five 源词可支付到六阶；高余部单独获得七权增益。实际内 collar 源、完整 high child 和 fast 重建始终保留。内部动量 cap 提高到 \(R^{3/4}\)，使实际 PM 尾有严格小量。

另由旧实际 charge 块证明
\[
B_0:X_b\to\mathcal D^*_{Q_0,b+1},\qquad
B_0^*R_0(E):L^2_b\to Y_{b+1}.
\]
这给完整五阶激发二聚体源再取得一权的路径，输出仍是形式对偶，未擅自升级为 \(L^2\)。完整回返的弱 current 只需控制同一列在 \(f,Af,af\) 上的作用；三阶 offblock 的六阶回返已经足够，无须先证明整个回返有十权增益。

运输核查同时找到具体障碍：新旧真实 chart 的微小 slow-base 位移，在任意高中心频率上并不 operator-small。下一步须 cap 完整列差，并支付精确正 Gram 的 Hamiltonian 源，才能把新正常形用于同一实际场；现有准备态的有限源展开不能直接充当这一步。完整 \(aQ_\Lambda\mathcal M\Pi_\Lambda\) 仍保留，实际匹配核没有被删除。这是源图与混合列估计的进展，尚无新增谱排除；没有数值验证。

## 前次框架与子块推进

续于提交 d8b77c49fd528647a881739715abb027399cc127，详见 [高能逃逸框架与完整子块估计](work/escape-framework.md)。停止扩展上一轮局部 jet／接触行，改以能推出原命题否定的三个实际关口组织工作。

新增的完整 child 形式界是
\[
\boxed{
\mathcal M+\frac19i[H_2,D_2]
\ge\frac{|\nabla U|^2}{16}+\frac{H_2}{18}
+\frac{T}{12}+\frac U6-\frac{592}{27}.
}
\]
它由十六个完整超荷的正平方得到，保留激发二聚体、连续子空间、简并及跨能级相干项，不使用内部能隙。在明确的五阶端部模型上，修正 current \(D_C+(5/9)m^{-5}D_2\) 的混合项可全部吸收，得到保留真实源的 \((E-C)\langle m^{-5}\rangle\) 控制。该子块结论不等于完整父 Feshbach 估计。

实际适用性检查定位了两项必须处理的剩余：原诊断扇区的 smooth Schur 完整回返目前只有五权增益，不能直接并入另一个 frame 的 \(m^{-5}\mathcal M\)；含 \(111\) 的扇区还要支付同一个场的 binary／regular 重叠。孤立分区的 \(R^{-2}\) 项不能靠推远界面吸收到 \(E R^{-5}\)。为此构造了三个 binary face 共用的 Weyl 不变凸 Cartan 半径，并精确保留其量子项和 kinetic IMS；真实物理提升仍未完成。

核心方面，现有 \(O(h^{4/3})\) 紧准模排除非陷获的 \(h^{-1}\)，尚未否定某个固定多项式损失。旋转膜文献也未提供完整 BFSS 的全阶紧准模。所选核心估计保持未知，且必须作用于同一真空端接口以内的增长核心，不能拿固定缩放核心替代。

下一步优先在新正常形的同一实际 frame 中计算完整五阶回返，再向跨 cluster 联合 current 推进。本轮没有实际共同核单射、完整无点谱能窗或 SU(3) 正点谱上界；全程没有数值验证。

## 前次共线核心检查

续于提交 712c0cf0266a2dcd0c5f158738a9be0c725c1748，详见 [同一核心场的共线 jet 检查](work/collinear-core-jet.md)。使用真实协变 occupation 提取而非另选准备态，证明当前 \((9,9,9,0)\) 普通扇区在严格共线层的第 \(N\) 个系数、第 \(j\) 阶法向 jet 若非零，必须满足 \(N+j\ge14\)。这是局部表示约束，不删除激发二聚体渠道，也不要求整个场只有 \(N\ge14\)。

另在实际三次顶点的固定弯曲方向上，保留全部 Bose/Fermi 装饰，算出同能 \(N=7\) 输入到 \(N=6\) 两个 circulation 目标块的精确右逆。它检出最低 \(N=5\) 正 Gram 未控制的相干抵消；完整法向 jet、直接输入、其他行及全局核心返回仍未支付，故不构造真实暗态，也不构成辐射下界。此次没有重复路线图，或把这个局部核查算作新的谱排除。

## 前次路线重评

续于提交 b96799440c6b90d42d9ae9973c40e719c5c21f77，详见 [原命题路线图](work/roadmap.md)。
本轮交付为有据的路线选择与已执行的适用性检查，没有新增谱结论。

重评区分主仓真正的谱结论、实际构造工具及尚未求值的判据。SU(3) 的有限能顶下点重数有限、全标签有限自身阈值以下点谱、完整第一行排除都保留为输入；无界序列仍只能来自高能嵌入态。
核查 Qi、三篇新 SU(2) 研究及新的 Friedrichs–Lee 共振论文后，没有发现实际 SU(3) 核排除定理。
其中新共振论文把壳上严格正密度直接列作假设，解析性不能替代它。

已实际检查并停止三项不能补上原缺口的步骤：增长二聚体窗及双窗缓冲属于主仓 batch 047、049 已有结果；正超荷支在激发阈值上的径向速度仍退化；正常形的最小域问题不能脱离完整核心回返独立选择边界条件。
完整有限高度路线保留为备选，只有控制其整个剩余补列才重新投入。现有紧核准模的精度也不足以否定所选多项式高度。

路线图按“完整核心传输—高能全标签覆盖—子阈值接合—共同能量上界”设置验收门槛。第一关尚未完成，未把它再写成核公式计为进展。原先的指数场、首闭尾和 force 检验保留为工具与失败记录。

## 前次核心力检验

续于提交 a3857f449af6f0517b25b7496cecb657d90f631e，完整推导见 [实际核心力检验](work/core-force-test.md)。
本轮优先直接检验原匹配核，没有继续增加外部衰减阶数。

对同一候选 \(c\)、完整实际源 \(j_E(c)\) 及零辐射场 \(f_E(c)\)，取完整有限内部窗的 dilation \(D_\Lambda\)，得到
\[
\mathfrak B_E(c)
=2\operatorname{Im}\langle D_\Lambda f_E(c),j_E(c)\rangle
-\mathfrak C_{V_E}[f_E(c)]
=\langle f_E(c),i[H_\Lambda,D_\Lambda]f_E(c)\rangle .
\]
这里 \(\mathfrak C_{V_E}\) 是完整非局域形式的交换子配对。
保留全部简并和不同内部能级的相干项后，实际 child 力乘子满足
\[
\langle f,\mathcal Mf\rangle
\ge \|f\|^2 b\!\left(
\frac{(2\langle f,H_\Lambda f\rangle-\mathfrak B_E(c))^2}
{4\langle f,H_\Lambda f\rangle\|f\|^2}
\right),
\]
其中 \(b\) 是主仓单能级力下界的显式函数；\(\|f\|>0\) 才使用此归一化。
父能量不能直接替换函数中的有效能量，核心注入项也没有远区小因子。

进一步在原紧核心、同一固定物理扇区构造径向高频测试场，证明包含正 force-square 的完整 SU(3) 交换子有负的 \(k^2\) 主项。
这否定了这一具体全空间正交换子闭合；测试场没有被当成本征候选。
当前仍未在 \(A_*c=0\) 上控制注入项、证明总出射幅非零，或构造其共同零点。

## 首闭尾增量

续于提交 88b68a3f6f2c7767081892b0874043dae5a5e860，完整证明见 [首闭渠道尾](work/closed-channel-tail.md)。
固定原核心 \(c,A_*,T_*\)，只把同一物理候选场传输到更远界面，并精确扩大内部保留窗。
所需更强分离指数由实际补空间谱隙支付，不改变候选态。

令 \(\kappa_2(E)=\sqrt{2(e_2-E)}\)。对全部开放幅精确为零的实际候选，得到
\[
f_E(c)=U_2a_2(c)+h_E(c),\qquad
h_E(c)\in\mathscr X_{\gamma_1(E)},\qquad
\gamma_1(E)>\kappa_2(E),
\]
其中 \(a_2(c)\) 保留 \(e_2\) 的全部简并。
若 \(a_2(c)\ne0\)，完整物理场具有所有低于 \(\kappa_2\) 的指数矩，而临界指数矩发散；
若 \(a_2(c)=0\)，完整场获得严格更高的 \(\gamma_1\) 指数矩。
开放分量仍保留闭尾驱动的 \(O(r^{-5/4}e^{-\kappa_2r})\) 项。

这个尾向量由同一实际核心的有限矩阵精确给出：
\[
a_2(c)=-C_2^{-1}Z_2^{>}c,\qquad
Z_{<,R}c=Z_{\rm o}^{>}c-B_{{\rm o}2}C_2^{-1}Z_2^{>}c.
\]
\(C_2\) 可逆，\(B_{{\rm o}2}=O(R^{-5/4})\)，但两项的相干抵消仍须在同一个 \(A_*c=0\) 上判定。
闭尾本来允许非零且不携带出射通量；把 \(a_2=0\) 额外加入原本征方程会错删候选。
当前没有获得这个实际抵消的排除下界，也没有构造共同零点。

## 前次增量

完整证明见 [指数场与核心迹检验](work/exponential-field.md)。本节续于首次提交 9f6e40e0da06839047772ef17c390f9f57ffc839，沿用同一个扇区、能窗及实际源。

把实际 \(V_E\) 的多项式小量与补空间逆的分离指数界放到单位径向区间上插值，得到
\[
\|V_E\|_{\mathscr X_\gamma^0\to\mathscr Y_\gamma}
\le C_{\gamma,\theta,I}R^{-\frac52(1-\theta)},
\qquad 0<\gamma<a\theta,\quad0<\theta<1.
\]
使用开放终端逆、闭合 Dirichlet 逆和显式零迹修正，在指数空间构造解，再用普通一阶图空间的收缩唯一性与同一个实际零辐射场识别。完整物理重建给出
\[
T_Ec=0\ \Longrightarrow\
e^{\gamma(\widetilde r-R)}\Psi_{{\rm ext},E}(c)\in L^2_{\rm phys}.
\]
这一步使用真实的指数分离界，超出了既有逐阶多项式/Schwartz 衰减；全部闭渠道与物理补空间均保留。

指数构造进一步定义有限开放迹矩阵 \(Z_E\)，并得到
\[
T_E=-S_EZ_E,\qquad
S_{0,E}=-\operatorname{diag}_{a\in{\rm o}}
\frac{\sqrt{k_a/2}}{h_a^+(R)},\qquad
\|S_E-S_{0,E}\|\le C_IR^{-3/2}.
\]
因此 \(S_E\) 在固定窗口内一致可逆，实际共同核精确改写为
\[
\ker(H_{3,\lambda,+}-E)\cong\ker A_E\cap\ker Z_E.
\]
这是同一实际核心的等价有限迹检验。已支付的下界只属于 \(S_E\)，不能替代尚缺的 \(Z_E|_{\ker A_E}\) 下界。闭渠道的非零指数尾仍然允许，指数衰减自身也不排除核心匹配。

## 首次增量

完整推导见 [嵌入渠道匹配](work/embedded-channel.md)，核查见 [审查记录](output/review.md)，固定来源见 [来源记录](input/source.json)。

沿用主仓已经构造的实际全局 Feshbach 相互作用
\[
V_E:X_q^0\longrightarrow Y_{q+5/2}
\]
及其物理补空间重建，在固定无阈值窗口内得到
\[
\|V_EG_0^\pm(E)\|+\|G_0^\pm(E)V_E\|
\le C_I R^{-3/2}.
\]
原先容纳阈值块的统一估计是 \(O(R^{-1/2})\)。本轮保持已经支付物理边界值的权重 \(1<s<5/4\)，先使用实际 Dirichlet 外部 resolvent 的复能量构造，再取实轴边界值。

对同一实际有限匹配数据 \(c\)，令 \(j_R(c)\) 为其完整边界 lift 经物理补空间消元后的源。把全部保留渠道分成开放块 o 与闭合块 c，定义
\[
Q=V_EG_0^+,\qquad
D_{\rm c}=1+Q_{\rm cc},\qquad
L_{\rm o}=1+Q_{\rm oo}
 -Q_{\rm oc}D_{\rm c}^{-1}Q_{\rm co}.
\]
完整出射振幅是
\[
\boxed{
T_R(E)c=
-\Gamma_{0,\rm o}L_{\rm o}^{-1}
\left[j_{\rm o}(c)
-Q_{\rm oc}D_{\rm c}^{-1}j_{\rm c}(c)\right].
}
\]
其中全部简并子空间、相干项、快补空间、高内部能级和高边界模反馈均保留。相应算子估计为
\[
Q_{\rm oc}D_{\rm c}^{-1}=O(R^{-5/2}),\qquad
Q_{\rm oc}D_{\rm c}^{-1}Q_{\rm co}=O(R^{-4}).
\]
它们是算子上界，不能把实际源的闭合分量删除，也不能推断某个振幅精确非零。

进一步给出全阶收敛展开及余项，以及作用在实际保守候选空间 \(K_R(E)=\ker A_R(E)\) 上的充分单射证书。该证书需要一个尚未获得的限制奇异值下界。本轮没有把一般测试源的辐射性质计为该下界。

同一核心候选场在不同外部界面的出射振幅完全一致。因此增大 \(R\) 改善级数收敛，却不会改变原核心范数中的出射 Gram 或其核。完整源与核心迹传输必须随界面一起保留。

## 实际核判定停在哪里

主仓已有的精确有限匹配为
\[
M_R(E)=A_R(E)-iT_R(E)^*T_R(E),\qquad
\ker(H_{3,\lambda,+}-E)\cong
\ker A_R(E)\cap\ker T_R(E).
\]
这一有限化、Fano 公式以及辐射映射满行秩都是继承结果，本轮没有重复记为新的谱进展。

仍须在同一个非零 \(c\in\ker A_R(E)\) 上判定
\[
\Gamma_{0,\rm o}L_{\rm o}^{-1}
\left[j_{\rm o}(c)
-Q_{\rm oc}D_{\rm c}^{-1}j_{\rm c}(c)\right]
\stackrel{?}{=}0.
\]
当前未证明这个共同核平凡，也未构造其中的非零向量。只求闭合/非辐射子空间上的压缩核心方程会漏掉其与辐射方向之间的匹配方程。

后续的指数构造已将同一个零振幅条件等价写成 \(Z_Ec=0\)，但仍须保留完整 \(A_Ec=0\)。两种表示具有完全相同的待判定核。

Qi 定理 3.1 的散射完备性作为明确输入：完整原子渠道穷尽绝对连续子空间，点谱仍独立保留。它不决定上面的共同核。最终的 SU(3) 正点谱上界还需要覆盖所有物理扇区及可能承载本征值的高能阈值；单个无阈值窗口的结论不足以完成该量词。

## 工作边界

只新增本尝试。题面、旧尝试及 BFSS 主仓均保持只读。没有运行数值计算、谱对角化或数值截断。三项并行解析核查分别检查了渠道与扇区、Qi 的边界值范围、实际匹配与闭渠道反馈；最终公式另经交叉复核。旧定理的完整依赖链作为固定版本研究输入使用，其状态与本轮推论在正文中分别标明。


## 辅助表示账本的修正结算

[固定扇区分支](work/fixed-sector-branching.md) 中的精确父限制
\[
\operatorname{Res}_{\operatorname{Spin}(7)}V_{(9,9,9,0)}
=\bigoplus_{s=0}^{9}\bigoplus_{t=0}^{s}(s-t+1)V_{(9,s,t)}
\]
及 [精确重数表](work/fixed-type-exact-multiplicities.md) 保留。完整 character 的 D4 Weyl 交错求值已经完成，可用 [精确整数脚本](work/fixed_type_multiplicity.py) 重现；没有数值谱对角化。

需要纠正的是它们的路线解释。\((9,9,9,0)\) 在指定低占据 P/T/D 块中的消失已是主仓 \(\lambda_3\le N+4\) 的推论，不是新的物理无渠道定理；它不删除激发二聚体，也不使原诊断窗失效。\((6,6,6,0)\) 只保留为主仓低占据计算的辅助类型，不替换实际匹配的固定类型。原表中未经完整 D4 主室检验的“支撑优化最小次数”已撤回。

另一个必须撤回的推论是将父 Spin(8) 分支 \(r\) 各自视为独立径向系统。[分支运输核查](work/branch-transport-audit.md) 构造了实际 \(J_{12}\) 作用连接 \(r=0,1\) 及 \(r=1,2\) 的非零物理向量；完整形状动能也包含该矩阵。因此应保留同一 Spin(7) 重数空间上的所有分支和相干项。主仓后续批次已完成的低占据准备态/接触行不再重做，其局部非零结论也未曾解决同一个保守核心的全局返回。

这些修正避免重复及错误解耦；本次真正新增的算子判决、完整屏障与正规交叉见页首。实际匹配共同核与 #69 仍未解决。
