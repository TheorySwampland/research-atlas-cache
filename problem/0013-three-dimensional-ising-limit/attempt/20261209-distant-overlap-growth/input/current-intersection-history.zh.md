# Current Intersection History

## 结论

* `exp[c√(log log r · log log log r)]` 的主要来源是**原最近邻电流的共同访问、局部唯一穿越、环间换源混合、随机标点、四源倒数计数**，再以最近邻的真实厚壳清除与非局部高斯逆协方差的冲突反推磁振幅。2026-11-30 的 Lorentzian 稿已无条件给出半径 $X$ 以内的最大振幅下界，并把当前的归一化泡图与它在此前各尺度的最大值联系起来；12-08 的 source-flow 稿复用同一环机制，改用固定 Binder 窗的判据，定位到晚窗口。不能把这两份证明算成两次独立的相遇增益。
* 实际有更强的另一版：12-03 的 Yang–Mills transfer 以**泡图首次翻倍、远小于固定幂的保护间隔**得到对数幂峰（无条件上极限；全高斯反设下每个大前缀），12-05 又在全高斯反设下定位到任意固定幂窗。这正是应避免重复攻克的部分。
* 已有人将增强作为输入：二点重整化的 `tree-rate` 显式用半径上限以内的最大振幅估计真实 FK 簇尾和磁场振幅。另有 12-08 的两次稀有失败换源将加权访问估计推进，把联合误差从 `(log s)^(-1/2)` 降到 `(log s)^(-1)`，并实际推出更强的场与热钟界；同日 source-flow 的晚窗已用于场、导数及长度峰；12-09 Atlas 已把旧峰换成调键图中的峰及可续用的相对增益次数。**尚没有查到在两份原增广根簇的真实早段低交点历史下，能统一保证后段加权访问、继而无条件提高上述指数或取得固定倍率迭代的完成稿。** Atlas 最新 conditional-current-intersection 只立题；但前述两环乘法及单根钟的相对条件估计已相当接近。已找到的是向场、热、调后模型及记录递推的传递，尚未找到将增强幅度代回条件交点估计并封闭下一轮更强无条件两点下界的循环。
* 所有这些是仓内原稿的证明主张或条件推论，非独立审定的定理。它们还未达到每个半径的上述指数增强，更未达到严格幂隙或原模型非高斯子列。特别不能从增广根簇相遇的高概率直接推出未增广两电流的四点缺口下界。

## 记号与主链

限于三维单位最近邻、零场、精确临界无限自由态。记 $G(x)=\langle\sigma_0\sigma_x\rangle$，$q(r)=G(re_1)$，$Q_r=[-r,r]^3\cap\mathbb Z^3$，$\chi_r=\sum_{Q_r}G$，$B_r=\sum_{Q_r}G^2$（平方泡），$A(r)=r^{3/2}q(r)$，$H_r=\chi_r/r^{3/2}$，$J_r=H_r^2$。较新的平面分离稿给 $H_r\asymp A(r)$ 及全格定比壳比较；早稿只用当时已有 MMS（轴向单调与 $\ell^1/\ell^\infty$ 比较）、反射与红外界，不应倒填后来的假设。$p_*=\liminf_{r\to\infty}(-\log q(r))/\log r$，剩余上端点为 $p_*=3/2$。$U_4$ 是四自旋连通矩，$d_R=-\kappa_4(M_R)/\operatorname{Var}(M_R)^2$ 为固定正光滑磁窗的归一缺口。$\limsup d_R>0$ 足以交付非高斯子列；仓内反泡下界 $d_R\gtrsim J_R/B_R$ 已处理 $p_*<3/2$，因此全高斯反设要求 $q(r)=r^{-3/2+o(1)}$ 且 $B_{2r}/B_r\to1$。[反泡下界及分支][anti]；[平面比较][sep]。

具体用两份独立试验 $0x+\varnothing,0z+\varnothing$（有源流加各自独立真空），$K_x,K_z$ 为两张正支撑并图的完整根簇，$T=K_x\cap K_z$。定义环权

$$
 Z_{m,b}=\sum_{v\in T,\ m<|v|_\infty\le b}\frac1{B_{|v|_\infty}},
 \qquad
 \Theta=\sum_{m<r\le b}\frac{B_r-B_{r-1}}{B_r}\asymp\log(B_b/B_m).
$$

远源位移比误差为 $\xi$ 时，一访给 $EZ=(1+O(\xi))\Theta$；二访（保住径向顺序主项的系数一）给 $\operatorname{Var}Z\le C(1+\Theta+\xi\Theta^2)$。故 $P(Z<\Theta/2)\lesssim(1+\Theta)^{-1}+\xi$。近半径配对用 $G^2$ 的行和，中远配对的主项合计恰为 $\Theta^2+O(\Theta)$，其余按壳求和。这是 **11-30 的核心新估计**，不是独立假设各壳访问。

在两侧护环把真实根簇访问转为只读环边的唯一穿越事件；坏率由骨架晚返和剥离真空穿越的 $Cs^2t^2q(t/2)^2$ 控制。固定幂 $t=s^h$ 下，反设窗口内 $q(t)\lesssim t^{-5/4}$ 即可支付。标记各点概率 $1-e^{-\lambda}$，则有 $c\Theta B_m$ 个共点时漏标率至多 $e^{-c\lambda\Theta B_m}$。对固定标集用部分源单调性移回四条带源腿（根律交集 $T_4$），再平均标记，比较负 Laplace 泛函；积分 $e^{-\lambda}d\lambda$ 给倒数交点数。逐交点切换利用 $1_{T\ne\varnothing}=\sum_{u\in T}|T|^{-1}$，得原 $-U_4$ 的树图上界。这里增广相遇越充分，**倒数越小，四点上界越强**；这和直接给原带源四点找相遇下界是两件事。

最后把分离树图的改进系数记为 $e(d)$（最小端距 $d$）。积分四腿只付 $J_R$，近碰用交叉 Wick 配对，典型为 $d_R\lesssim R^{-1}+J_R e(\sqrt R)$。在反证选定的低振幅记录上，它与**实际最近邻清除**比较：真实删簇壳的内外传输随钟剂量 $t$ 衰减，而同格 ridge 协方差 $(C_R^{-1}+t1_S)^{-1}$ 的非仿射逆谱留有跨壳跳。小四阶使二者相近，矛盾。不能仅用高斯性或 bubble 发散代替这笔局域性费用。

## 独立增量的时间线

以下日期采用原提交显示日期（原仓有两种时区）；链接钉定本次读取的提交或已移除稿的最后可读提交。

* **10-27，phase-2 session 2（`51cc9777`）**：[current-pressure.md][cp] CP7–CP12、CP13–CP25、CP36。在双侧常数 $G\asymp r^{-3/2}$ 下，中环一、二访给固定正相遇率，四层保护把全图相遇变为局部可测；Panis 定性混合允许任意远的隔离，部分换源与确定性环计数给指数于可用环数的倒数收益。原用途是排除有界 $P(h)/h^{4/3}$，限制非高斯纯幂 $1/2<\Delta_\sigma<3/4$。未定量环距。10-29 的 [early-marked-current.md][early] EM22–EM28 已有给定完整原流后的 iid/Poisson 访点续生与有选择测度的相对误差；它处理的是下一次随机读站而非后续空间环，且选择后独立性明确丢失。
* **11-30，Lorentzian 第一批（`5ad20bcb`、`1e19e162`、`d09cd215`）**：[marginal-current-tree.md][mct] (1),(3)–(5) 扩到原临界树图的定性改进；[stopped-shell-contact.md][stop] (1) 在有界平方边际给原跨壳根占用的真正 Laplace 界 $Ct^{-1/2}$；[marginal-shell-scale.md][mss] (2),(6),(7) 把有界幅度记录和非局部 Gaussian 精度对照，得到全截止 $B_R/\log R\to\infty$。这是反推两点的局域性桥，而不是另一次相遇估计。
* **11-30，定量混合和非规则环（`6b016169,2d1ed69b,eaa2994e,630f9bbc`）**：[logarithmic-current-mixing.md][mix] 把 Panis 换端误差定为 $C/\sqrt{\log n}$，适用对数端点；[bubble-growth-window.md][bgw] (1)–(2) 两层转换解决任意远端，在 $B_{r^H}\ge(1+\eta)B_r$ 的全尾条件下得固定正对数幂的轴峰。[sparse-bubble-jump.md][sparse] 保留稀疏大跳整个中段，不从中段切保护层；[local-bubble-jump.md][local] (1)–(6) 把控制限于截止 $X$ 之前，舍弃远换源中心另付树图尾，得无条件 $\log(2+\max_{r\le X}A(r))\gtrsim\sqrt{\log\log X}$。真正新增是有限截止量词及环数 $\gtrsim N/(1+\log M)$，$N=\log\log X,M=2+\max_{r\le X}A(r)$，无需全尾上包络。
* **11-30，三份接续（`ddc4fc5f,4573af9c,1708ef31`）**：[bubble-weighted-intersection.md][weighted] (1),(3)–(5) 得上述精确中心化方差及 $e(d)\lesssim (1+\log B_{d^{1/10}})^{-1}$，独立于规则变化；[bubble-amplitude-budget.md][budget] (2) 用 $\sum_i2^{-2\eta|i-n|}H_{2^i}^2$ 从实际 $B_X/\log X$ 选尺度，据此控制逆谱估计中的误差；[iterated-bubble-growth.md][iter] (1),(3)–(5) 合并得每个截止 $B_X/[\log X(\log\log X)^\sigma]\to\infty$，$\sigma>0$ 固定。这是全尺度平均增益，与峰值不同。
* **11-30，标记多宽环（`ab3b4a51`）**：[marked-bubble-annulus.md][marked] (1)–(5) 是所问指数的原命题。写 $f(r)=\log(2+B_r/\log(2+r))$，$F(X)=\max_{3\le r\le X}f(r)$。有
  $$
  f(X)F(X)\ge c N\log(2+F(X)),\qquad F(X)\ge c'\sqrt{N\log N}.
  $$
  在反设下按 $\log B$ 首增 $F$ 切中环，固定幂空档也至多花 $F+O(1)$，故 $k\asymp N/F$。一次局部漏标率由常数降为 $C/F$，联合为 $(C/F)^k+U^{-2K}$，其中 $U=2+C\sqrt{B_X/\log X}$，标记稀疏度 $1/U^K$；$K$ 任取预固定。于是 $E_4|T_4|^{-1}\lesssim U^{-K}$，压倒实际精度费用 $U^{O(1)}$。平衡 $k\log F$ 与 $f(X)$ 正产生平方根乘三重对数。MMS 给出半径上限以内的最大轴向振幅下界。取得最大值的半径仍未知，$F$ 与 $f$ 可以不同。

* **12-03，Yang–Mills transfer（`5138ef9e,fa15189c,6408d72c`）**：[magnetic-annulus-guard.md][guard] (1)–(10) 在平方端点利用真实两端薄访问的局部减耦合（锐长度）、完整簇厚度和有序返回，改善保护成本；对 $q=r^{-3/2}(\log r)^{\pm o(1)}$ 可取半径比 $D=\exp[(\log n)^a]$，混合误差 $(\log n)^{-a/2+o(1)}$，保护区丢失的泡量 $o(B)$. [adaptive-bubble-doubling.md][doubling] (1)–(5) 在全高斯加低幅前缀反设 $M(X)=(\log X)^{o(1)}$ 下，首翻倍间去掉保护层仍有 $cB$ 增量，保住 $c\log\log X$ 个完整环，给 $e(d)\lesssim(\log X)^{-\gamma}$，同一前缀重新选非仿射跳谱和清除，推出全高斯必有每个大前缀 $M(X)\ge(\log X)^\alpha$。末式 (5) 再由全尾低振幅强迫全场高斯而矛盾，得到**无条件** $\limsup\log(2+A(r))/\log\log r>0$。固定正对数幂强于原峰，但无条件部分仅上极限；不能视为无条件每个截止的改进。这个独立增量是缩短保护距离、首次翻倍，不是把旧标记失败率简单平方。
* **12-05，Yang–Mills transfer（`6190fdf4,56c31829,74e37af0,635f771d,47906c1a`）**：单个实际根的外钟条件估计（下节详述）进入 [localized-magnetic-root-projection.md][projection] (2)–(9)，保留原窗内访问与容量的联合量；[reflected-source-escape-rate.md][escape] (9) 在 $[\sqrt R,R^2]$ 幅度一致可比这一额外条件下逐径给 $A(R)\gtrsim(\log R)^{3/16}(\log\log R)^{-65/16}$。[power-interval-magnetic-peak.md][powerwindow] (1)–(5) 在全高斯反设下，任意固定 $0<a<b$，每个大 $[R^a,R^b]$ 有 $(\log R)^{c_{a,b}}$ 峰；三次真实首出恢复指定端，绕过窗口前的巨大泡。[ordered-shell-magnetic-charge.md][orderedclock] (1)–(9) 将全尾双侧慢变 $q(r)\asymp r^{-3/2}\ell(r)$ 的分支判为全高斯，且对 $\ell=(\log r)^\alpha e^{b(\log r)^\gamma}$、$0<\gamma<1$ 给 $d_R\asymp J_R/B_R\asymp(\log R)^{\gamma-1}$。这几项以同一删域磁势与容量替代四源逆交数；不是无条件的原两点强下界。
* **12-07/08，Atlas gap-audit（`5824bb8,daffd60`）**：[bubble-density.md][density] (2),(9)–(12) 极大函数选中心并用有限频带真实跳，对同一窗给 $d_r\gtrsim D^{-92}$，再与旧树图同宽上盖冲突；[averaged-exit.md][averaged] (1)–(2) 以确定均摊出口将所有截止、固定幂外环和可变内截止的平均泡下界从迭代对数 $1/100$ 提到 $1/33$。例如 $0<\theta<1/2$ 时 $B_X-B_{X^\theta}\gtrsim_\theta\log X(\log\log X)^{1/33}$；边际支可取任意 $\theta<1$。内截止 $r_0$ 的代价仅是有效长度 $\log[X/(r_0(1+B_{r_0}))]$ 减低阶项（还可换成近期指数加权泡）。[past-bubble.md][past] (1) 对每个二幂截止 $j$ 的近期泡 $E_j=1+\sum_{i\le j}2^{-\epsilon(j-i)}A(2^i)^2$ 给 $E_j\gtrsim(\log j)^{(1-\epsilon)/1400}$，并有邻近真宽的正向四阶。这条估计直接约束由近期尺度贡献的平方和。同题 [Coulomb endpoint exclusion][coulomb] 用 Coulomb 切线与反泡图的矛盾排除 $p_*=1$，给全尾 $q(r)\le C r^{-1-\delta}$（继承两项仓内证明），因此 12-08 的局部混合命题也有全尺度适用的入口。
* **12-08，source-flow（`bb9bf9c0,57c824cc,f6e98912,a0b5b07f,24677572`）**：[all-scale-marginal-amplitude.md][allscale] (1),(3)–(7) 用平面删键所得滑动下指数 $>1$ 及低振幅历史最小记录，给每个现时 $H_R/[1+\log B_{R^{1/25}}]^\sigma\to\infty$，包括整个定比壳，不只是历史平均。另以 [binder-amplitude-rigidity.md][binder] (1)–(5) 建立固定窗 $(2+H_R)^K d_R\to0$ 强迫 Coulomb GFF 的定量接口；[marked-current-amplitude-peak.md][peak] (3)–(7) 用原标记环反证全尾低包络，推出同级指数的无条件上极限，$V_{2R}/V_R\to2^5$ 与 $V_R=R^{9/2+o(1)}$ 冲突。[magnetic-amplitude-window.md][window] (1)–(5) 才是另一个真正新增量：局部二点幂衰减 $q(v)\le C v^{-1-\delta}$ 即可在该保护区内换端，对任意 $0<\alpha<1$ 和 $B_t\le(\log X)^\alpha$ 的起点，$\max_{t\le r\le X}H_r/e^{a_\alpha\sqrt{N\log N}}\to\infty$，一致于 $t$；又对任意 $0<b<1$，在 $[\exp((\log X)^b),X]$ 内给 $B_r/\log r$ 的同级峰。后者以平方平均舍去稀少大幅层，再比较末段的方差斜率。它仍不是每个指定幂窗 $[X^\theta,X]$ 的同级峰。
* **12-08 至 12-09，真正复用及新立题**：二点 unit 的 [tree-rate.md][treerate] (1)–(6) （`06e6f8dc`）明确接入标记前缀结论，选 $m_r=r^3\sqrt{q(r)}$，用零场 FK 截断一矩把 $A(r)^{2/3}$ 传给同一体积截点的簇尾峰和实场磁化峰；其 (4)–(6) 还用多个宽环按实际泡增长上指数作场界。[critical-response.md][rare] （`7b9d79a1`）改进两环稀有失败，见下。随后 [thermal-drift.md][thermal] (2) 将该系数传到真实亚临界源律的热钟；[critical-magnetization-crossover.md][cross] 取晚窗口的同一个格壳去定场、长度、导数；Yang–Mills 的 [thermal-peak-return.md][thermalpeak] 亦已利用已有振幅下界估计此前各尺度的最大温宽。Atlas [clean-bulk-bound.md][clean] CB3,CB9–CB10 （`19644e4`）证明实际删图 $h(r)\ge c q(r)$，把原峰移入调后模型；[annulus-budget.md][relative] B5–B7 （`ef660d1`）进一步从振幅达到此前二幂尺度最大值的半径出发，找下一个振幅至少增至 $(1+\eta)$ 倍的二幂半径，累计至少 $c_\eta\sqrt{\log n\log\log n}$ 次（$n=\log_2R$），但等待上界是 $\exp[Ch^2/\log(2+h)]-n$，$h=1+\log[2+(1+\eta)A(R)]$，不是固定步数。最新 [conditional-current-intersection/ATTEMPT.md][new] （`54b16db`）仅有入口，未有第二段估计原稿。

## 条件失败：最应接的三个命题

1. **首选：12-08 [critical-response.md][rare] (2)–(4)，直接同一两份增广根。** 令 $E,F$ 为内外局部失败，$E$ 支撑于 $Q_s$，$F$ 支撑于 $Q_{s^{D_0}}^c$。若对许可换源点 $u_i$ 的切分律分别有 $\mathbf P^{0u}(E)\le p,\ \mathbf P^{uy}(F)\le p'$，则
   $$
   x=\mathbf P^{0y}(E\cap F)
     \le pp'+O(s^{-1})+C\sqrt{x/\log s}
     \quad\Rightarrow\quad x\le C(pp'+1/\log s).
   $$
   关键是 Panis 一访转换权的二矩 $E(U-1)^2\le C/\log s$ 与 **事件自身的 $x$** 同取 Cauchy–Schwarz，不能先把事件抹去。原稿已对平移开的两个中根重做加权一、二访，且保留独立标记。设 $n=\log\log d$，$g(s)=\sup_{r\ge e^s}\log(2+B_r)/\log r\to0$（端点支），取内、外两环 $\Theta_1\gtrsim\log n,\Theta_2\gtrsim n$，积分所有 $\lambda$ 的漏标乘积得
   $$
   e(d)\lesssim n^{-1}\big[1/\log n+g(n)\big].
   $$
   已实际代入 $M(H)/H^{1/3}\gtrsim[n_H/(1/\log n_H+g(n_H-2))]^{1/3}$，$n_H=\log\log(1/H)$；热钟对应四次根。**这是完成的联合上界，不是所有失败历史的条件独立**：除以真实 $P(E)$ 后残误差为 $1/[P(E)\log s]$，且 $p$ 是转换律的上界，不能直接取成原 $P(E)$。新 attempt 最该从此式起步，而不是重新推单环 Chebyshev。

2. **可迁移：12-05 [magnetic-shell-potential-tail.md][potential] (3)–(7)，及 [ordered-shell-magnetic-charge.md][orderedclock] (4)–(6)。** 这是一个完整源根（或同端双源并簇），不同于两独立根的交集。按 $q(2^j)$ 给实际访问加权，固定对数幂包络下，交替实块与空档各 $n\asymp\sqrt{\log R\log\log R}$ 个二幂壳；$X_i$ 为本块势，$\mu_i\asymp nJ_R$。外块已开钟的真实权 $F=\exp(-\sum_{j>i}vX_j)$ 下有
   $$
   E_f[F(X_i-\mu_i)^2]\le C nJ_R^2 E_fF+C\mu_i^2 e^{-cn}.
   $$
   以两个真实首出卷积恢复指定远端，得全段势 $<c B_R$ 的概率 $\le C e^{-c\sqrt{\log R\log\log R}}$。后稿更在同一余图上控制 $E[G_D(0,z)G_D(z,f)]\ge(1-Cn^{-2})G(z)E G_D(z,f)$，连极小外钟存活率也不必用绝对误差除回；逐层 $p_i\le(C/n)p_{i-1}$。方向是外钟到内块的软条件；交换锚点不等于给定同一两簇早环硬失败，应重新建立双簇交点的四腿权或条件删域恒等式。尤其不能用一根的势低尾当作两根公共点低尾。
3. **反推接口：** [marked-bubble-annulus.md][marked] (2)–(5)、[binder-amplitude-rigidity.md][binder] (1)–(5)、[all-scale-marginal-amplitude.md][allscale] (4)–(7)。若能为真实局部低访问史 $E$ 证明下一宽环的联合失败界 $P(E\cap I^c)\le e^{-h(\Theta)}P(E)+\varepsilon$，并支付累计 $\varepsilon$、远端、标记稀疏度，则在旧 $k\asymp N/F$ 布局中，反证预算由 $k\log F$ 变为 $k h(F)$。形式上 $fF\gtrsim Nh(F)$（需完整证明新的保环、计数与精度误差）。$h(F)\asymp\log F$ 只是旧指数；$h(F)\asymp F^\delta$ 才可能迫出 $F\gtrsim N^{1/(2-\delta)}$。另一条是缩短保护间隔并使其泡费小于一个翻倍单位，从 [adaptive-bubble-doubling.md][doubling] (2) 开始；欲去掉全高斯反设，需同一有限低幅窗口足够的真实厚度与任意远端估计。两条线都应保留 $f$ 和 $F$ 分开，而不是假设历史低峰决定当前振幅。若目标只是每宽的增益，优先将新的 $e(\sqrt R)$ 填入 $e_R=R^{-1}+H_R^2e(\sqrt R)$ 的低幅历史最小记录检验。

## 旁证、反例与损失

* **固定宽度的硬障碍。** [annulus-budget.md][relative] B1–B4：在未出现新峰的 $[R,2^LR]$，$\Theta\le\log(1+CL\max A^2/B_R)$；重置权为 $A(R)^{-2}$ 或 $(B_r-B_R)^{-1}$，旧两访近对行和仍花 $\gtrsim B_R/A(R)^2$。在端点固定 $L$ 的 $\Theta\ge a$ 指标只有零密度，幂护环本身需 $\gtrsim\log R$ 个二幂步。这些是旧证明的预算，不是实际条件方差的下界。要可续用的固定倍尺增幅，需新几何；同 attempt [folded-current.md][folded] F1–F5 是精确的触面换源及下一块输入，缺倒数层可用出口数的下尾。
* **正向四点的瓶颈。** 12-05 Atlas comparator [anti-bubble-weight-obstruction.md][weightob] 证明在真实 SQ 四分离探针上，任意确定非负权（含窗外根）即使用精确全二访矩，最优 Paley–Zygmund 仍只到 $J_R/B_R$；[successful-current-revisit-budget.md][successob] 在幅度幂窗可比支，成功记录中亦有固定份额的亚宏观 distinct revisit，二访仍付整泡。Atlas [ordered-bubble.md][ordered] (1),(3) 改为真实本色首到停步再走，保留实际余图混合泡 $B_{23}+B_{24}$ 与磁腿存活 $s_\eta$；有正原磁份额的前缀满足 $s_\eta\gtrsim1$、混合泡 $O(A^2)$ 即闭合，尚未给这项供给。它是相遇下界路线，不能反用独立增广比较。
* **已停或并入的改图路线。** Atlas [local-interaction-tuning/ATTEMPT.md][tuning] 明确标记已停止，转入 scale-polyline；从 Atlas 历史取回已删的 [multiscale-return/bubble.md][oldmulti]（`0659c2a`）(1),(3),(4)：任意空间多层弱键或真实双真空站钟，若对数幂边际且总剂量乘 $\chi_R/|D|$ 至多对数幂，则保持原平均泡的 $1-O(\log\log R/\log R)$；真正新目标是四臂同一报告的中位倒数 $E(1/N_{\rm med})$。删泡法不能忽略原磁腿供应。旧 [forced-magnetic-contact/ATTEMPT.md][forced] 对图论上强迫共点的所有删/弱键模型已有趋零传导上界，原图允许绕路仍待估；[calibrated-spin-tree/ATTEMPT.md][tree] 同号构造虽精确匹配六两点，撤同号后的原磁腿不足。这些是对设计或证明工具的限制，不是原模型非高斯性的反例。相关 Atlas 旧 attempt 的目录删除/合并见 `85e5e76,a47840a,806104b`；有限盒结果不能当作无界尺度的证明。
* **两点工具的反例。** [past-bubble.md][pastcounter] 末节用分离的 Yukawa 质量 $F(t)=\sum_n b_n/(t+L_n^{-2})$ 构造同一正格谱，有 $p_*=3/2$ 且 $E_{j,\epsilon}$（$0<\epsilon<1$）甚至很快增长，却有有界的 $A(2^j),H_{2^j},E_{j,1}$ 子列，且 $A(R)^2/B_R\to0$。因此只用过去峰、近期泡估计或正谱不足以保证逐径/固定倍率增强。该例不满足原 Ising 的完整四阶清除及换源结构，**不是原 Ising 的反例**。
* **其它独立启动。** [current-ergodic-intersection.md][ergodic] (1)–(8) 用共同点质量输运与尾平凡，在 $rq(r)\to0$ 下两原有源 IIC 并图一端；定根、送远端到无穷的原四点接通率趋一（稿给无条件推论），无宏观分离根随尺度增长的速率。对当前环问题可借重根但不替代定量混合。[root-intersection.md][fkroot] (1) 用两份独立普通 FK 原点簇的公共体积 $O$，$p_*<3/2\iff E O^s=\infty$ 对某个 $0<s<1$；[retained-cluster-growth/intersection-tail.md][retained] (5)–(7) 把该分数矩写成逐层可加增量，端点全高斯下增量 $s^{-3/8+o(1)}$（矩指数 $3/4$），每层可选不同裁图。它给独立的严格幂隙检验。若要定出固定振幅而非峰，另有 [three-radius-amplitude.md][three] 的 $[q(n)^5/(q(n^2)q(n^3))]^{1/3}$ 判据，真实有限界仍未证。

## 检索边界

两仓均按 `AGENTS.md` 只读：Ising cache（`a25e2032`）的 31 个 unit 的入口/状态索引、导航索引、sidecar 与相关 work 原稿；Atlas cache（`54b16db`）的 #13 题面、17 个现存 attempt 入口及相关原稿，也按全仓关键词排查 #64、#89 与其它题。使用 `git ls-files`、双语关键词、公式及交叉引用反查、`git log --all --name-only`、删除记录及 `git show <commit>:<path>` 追溯历史。Atlas #13 历史另有 7 个已删除或并入 attempt，读取其入口及与本机制直接相关的旧稿；不将导航摘要或有限数值重复计为独立增量。原仓的引用指向更早的非 cache 仓库和外部论文处，只记录其在本调查原稿中的依赖，不把外仓未读原稿说成已复核。本稿未作逐行证明审定；所有“已得”指可定位的仓内书面推导。

[anti]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md
[sep]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md#L1-L16
[cp]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/current-pressure.md#L91-L338
[early]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-conformal-limit-phase-2-session-4/work/early-marked-current.md#L434-L514
[mct]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/marginal-current-tree.md
[stop]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/stopped-shell-contact.md#L1-L16
[mss]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/marginal-shell-scale.md#L64-L95
[mix]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/logarithmic-current-mixing.md
[bgw]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/bubble-growth-window.md
[sparse]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/sparse-bubble-jump.md
[local]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/local-bubble-jump.md
[weighted]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/bubble-weighted-intersection.md#L1-L70
[budget]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/bubble-amplitude-budget.md#L19-L46
[iter]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/iterated-bubble-growth.md
[marked]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/marked-bubble-annulus.md
[guard]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/magnetic-annulus-guard.md
[doubling]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/adaptive-bubble-doubling.md
[projection]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/localized-magnetic-root-projection.md
[escape]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/reflected-source-escape-rate.md
[powerwindow]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/power-interval-magnetic-peak.md
[orderedclock]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/ordered-shell-magnetic-charge.md#L1-L75
[allscale]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/all-scale-marginal-amplitude.md
[binder]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/binder-amplitude-rigidity.md
[peak]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/marked-current-amplitude-peak.md
[window]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/magnetic-amplitude-window.md
[treerate]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-two-point-renormalization/work/tree-rate.md
[rare]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-two-point-renormalization/work/critical-response.md#L15-L77
[thermal]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-two-point-renormalization/work/thermal-drift.md#L13-L27
[cross]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/critical-magnetization-crossover.md#L56-L72
[thermalpeak]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/thermal-peak-return.md#L104-L115
[potential]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/magnetic-shell-potential-tail.md#L1-L70
[ergodic]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/current-ergodic-intersection.md
[fkroot]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-two-point-renormalization/work/root-intersection.md
[three]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-two-point-renormalization/work/three-radius-amplitude.md#L1-L15
[density]: https://github.com/TheorySwampland/research-atlas-cache/blob/54b16db05b8688973fbc21c6ab3e26f19faa61b9/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/bubble-density.md
[averaged]: https://github.com/TheorySwampland/research-atlas-cache/blob/54b16db05b8688973fbc21c6ab3e26f19faa61b9/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/averaged-exit.md#L1-L15
[past]: https://github.com/TheorySwampland/research-atlas-cache/blob/54b16db05b8688973fbc21c6ab3e26f19faa61b9/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/past-bubble.md#L1-L19
[clean]: https://github.com/TheorySwampland/research-atlas-cache/blob/54b16db05b8688973fbc21c6ab3e26f19faa61b9/problem/0013-three-dimensional-ising-limit/attempt/20261208-fast-decaying-interaction/clean-bulk-bound.md#L134-L155
[relative]: https://github.com/TheorySwampland/research-atlas-cache/blob/54b16db05b8688973fbc21c6ab3e26f19faa61b9/problem/0013-three-dimensional-ising-limit/attempt/20261209-relative-annulus-gain/annulus-budget.md
[new]: https://github.com/TheorySwampland/research-atlas-cache/blob/54b16db05b8688973fbc21c6ab3e26f19faa61b9/problem/0013-three-dimensional-ising-limit/attempt/20261209-conditional-current-intersection/ATTEMPT.md
[folded]: https://github.com/TheorySwampland/research-atlas-cache/blob/54b16db05b8688973fbc21c6ab3e26f19faa61b9/problem/0013-three-dimensional-ising-limit/attempt/20261209-relative-annulus-gain/folded-current.md
[weightob]: https://github.com/TheorySwampland/research-atlas-cache/blob/54b16db05b8688973fbc21c6ab3e26f19faa61b9/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/anti-bubble-weight-obstruction.md
[successob]: https://github.com/TheorySwampland/research-atlas-cache/blob/54b16db05b8688973fbc21c6ab3e26f19faa61b9/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/successful-current-revisit-budget.md
[ordered]: https://github.com/TheorySwampland/research-atlas-cache/blob/54b16db05b8688973fbc21c6ab3e26f19faa61b9/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/ordered-bubble.md#L1-L22
[oldmulti]: https://github.com/TheorySwampland/research-atlas-cache/blob/0659c2a867c260d2285bc435ad10406b5fc02d61/problem/0013-three-dimensional-ising-limit/attempt/20261205-multiscale-return/bubble.md
[forced]: https://github.com/TheorySwampland/research-atlas-cache/blob/b808d938371f1ff01a72d0efa5cdd71eaf1a59db/problem/0013-three-dimensional-ising-limit/attempt/20261205-forced-magnetic-contact/ATTEMPT.md
[tree]: https://github.com/TheorySwampland/research-atlas-cache/blob/02657095fc0f9b4aed2ef6477483aeeda7ed8c0b/problem/0013-three-dimensional-ising-limit/attempt/20261205-calibrated-spin-tree/ATTEMPT.md
[retained]: https://github.com/TheorySwampland/research-atlas-cache/blob/54b16db05b8688973fbc21c6ab3e26f19faa61b9/problem/0013-three-dimensional-ising-limit/attempt/20261206-retained-cluster-growth/work/intersection-tail.md
[coulomb]: https://github.com/TheorySwampland/research-atlas-cache/blob/54b16db05b8688973fbc21c6ab3e26f19faa61b9/problem/0013-three-dimensional-ising-limit/attempt/20261207-coulomb-endpoint-exclusion/ATTEMPT.md
[tuning]: https://github.com/TheorySwampland/research-atlas-cache/blob/54b16db05b8688973fbc21c6ab3e26f19faa61b9/problem/0013-three-dimensional-ising-limit/attempt/20261205-local-interaction-tuning/ATTEMPT.md
[pastcounter]: https://github.com/TheorySwampland/research-atlas-cache/blob/54b16db05b8688973fbc21c6ab3e26f19faa61b9/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/past-bubble.md#L87-L130
