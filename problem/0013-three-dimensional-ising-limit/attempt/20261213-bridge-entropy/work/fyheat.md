# 体热键对全阶磁连通量的严格下盖与临界导数判据

## 1　结论

沿用[升温树稿](eyhottree.md)、[电流避管稿](fyavoid.md)的模型与候选前提。记 $R\to\infty$ 为 $m$ 枚磁点的直径，$m$ 固定偶数，$K=(-1)^{m/2-1}\kappa_m$，$\mathcal W$ 为[多尺度稿 (1)](eytree.md)价格。允许任意碰撞和重合。取 $L\ge R$，$e$ 到磁团的最近距离在 $[cL,CL]$，$\beta_c-B/T_L\le\beta\le\beta_c$。以下为纸面候选。
$$
 \boxed{\qquad
             D_e K\asymp \mathcal W\,p_L^2/p_R .
       \qquad}                                                       \tag{1}
$$
常数可看 $m,c,C,B$。特别，热键在任意**分离**物理位置都给严格增量，即使所有磁点远在同一侧。对互离形状，临界缩放后逐点热磁混合核在所有非碰撞构型严格有号。保持所给尺度后送 $e$ 至无穷远，相应的连通热荷也不退化。

令 $\xi=\xi(\beta)$ 为严格升温的真实相关长度，假设 $\xi\ge R$。记 $s$ 在下式取 $R,2R,4R,\ldots$。则
$$
 \boxed{\qquad
   \partial_\beta\log K(\beta)\asymp
             \frac{1}{p_R}\sum_{R\le s\le \xi}s^3p_s^2 .
       \qquad}                                                       \tag{2}
$$
在 $\beta_c$，左导数存在于扩展正实轴，仍按 (2) 取 $\xi=\infty$。因此对于任意上述阶数、位置，临界左导数无穷当且仅当临界比热无穷。有限时则精确估到比热级数的**尾和**，不是截至 $R$ 的部分和。此处没有判定比热在哪一支。

## 2　互离形状的所有阶只用同一个正事件

先设两两距离 $\asymp R$，任选两点 $x,y$，其余配成 $(a_1,b_1),\ldots,(a_n,b_n)$，$m=2+2n$。在[虚角路径 (3)](dypath.md)中取键 $ij=e$ 对角 $x$ 的一次导数，再取其余全部角的导数。补图磁化和指数函数的各项系数非负，故只保留 $y$ 导数落在补图磁化、余下各对各取一份指数内的二次项，得到
$$
      D_e K\ \ge\ 2^n \mu\!\left[\prod_{k=1}^n
                                  \Delta_U G_{a_k b_k}\right] .
$$
可先取有限图再耗尽。由[电流避管 (2)](fyavoid.md)，这至少为 $c(p_L^2/p_R)q_R^{n+1}$。上盖由各点独立预测和同稿 (5)。若各代表站有一条或两条腿、代表站间互离且至少两个代表，仍然成立，只须用[多尺度稿 (8)](eytree.md)消去重腿。所有乘积项同号，导数也同号，每个非平凡末端因子都适用刚证的估计。

## 3　带远热键恢复局部临界

写 $H=p_L^2/p_R$。一般碰撞下沿用[升温树稿第 2–3 节](eyhottree.md)的恢复法，只需验证其 (4)–(5) 中远测试键的费用可从 $p_R$ 改成 $H$。$L\asymp R$ 时原证明已足够，以下令 $L/R$ 超过固定大常数。

在包括局部还原段的任意实剖面 $|J_f-\beta_c|\le B/T_L$ 上，若 $F$ 是支于磁团固定倍 $R$ 范围的偶读数，则
$$
                    |\operatorname{Cov}(A_e,F)|
                                  \le C H\,\|F\|_\infty .           \tag{3}
$$
确实 $F$ 去常数后投往小常数倍 $L$ 壁付 $C p_L/p_R$，中心化 $A_e$ 另付 $C p_L$，用[稀疏改键 (2)][ann]。对磁团 $W_{\{1,\ldots,m\}}$ 先按升温树稿 (3) 预测付 $C\mathcal W$，即得 (1) 上盖。在还原段内测试一枚局部改变键 $f$ 时，取同稿的带一枚热变量的 $W_{\{1,\ldots,m\},\{f\}}$。它与 $A_e$ 的协方差就是混合累积量，由对数生成式先求 $J_e$ 导数。故
$$
         |D_fD_e K|\lesssim H\,p_{l_f}\mathcal W,\qquad
           l_f=1\vee\operatorname{dist}(f,\{\text{磁点}\}).
$$
于是还原的总误差为 $C\epsilon^\omega H\mathcal W$，与该稿 (4) 同型。

还原后，用该稿 (5) 中临界 $D_{A_i}^0$ 的小壁预测，再对外期望求导。每份误差先投影到互离壁，各标签分拆的费用仍受[多尺度稿 (4)](eytree.md)控制。含远导数的那一份期望用 (3)，奇测量的期望和导数均为零。故导数误差为 $o_\epsilon(H\mathcal W)$，主项是同一系数 $A_*$ 乘代表站系统的导数。由第 2 节和 $A_*g_R^k\asymp\mathcal W$，移去两边的还原帽、先定小 $\epsilon$ 再送 $R\to\infty$ 即得下盖。与升温树稿相同，这在任一假设退化列上给矛盾。

## 4　临界远荷

在临界全格写 $\mathscr L$ 为[热秩一][rank]按近邻键取一的热泛函。按[升温树稿第 1 节](eyhottree.md)的多项式，记 $W_A$ 为全体磁标签的**概率归一化密度**在全体变量处的系数，未取对数。因
$$
         D_e\kappa_m=\operatorname{Cov}(W_A,A_e),
$$
将 (1) 除以一个固定原点附近键与 $A_e$ 的协方差 $\asymp p_L^2$，先固定各格点再送 $L\to\infty$，由秩一公式得
$$
       \boxed{\quad
          (-1)^{m/2-1}\mathscr L(W_A)
                           \asymp_m \mathcal W/p_R .
          \quad}                                                    \tag{4}
$$
这里除法分母的估计用[电流避管 (3)](fyavoid.md)，秩一余项在每个固定构型都消失。等价地，把 $\mathscr L(\exp X(f))/E\exp X(f)$ 作全阶导数，所得偶阶核带号严格为正，沿实际切线上互异点取连续单位时也有同一结论。后者用 t1 [热单位 (3)][in]或先把远键保持在固定大倍半径，归一后由热秩一余幂统一送远。此处为避免碰撞处的非必要表述，切线点核仅在互异点使用。

## 5　真实热导数和比热尾和

严格升温下 $\beta_c-\beta\asymp1/T_\xi$，$K\asymp\mathcal W$，分别由 t1 [质量][mass]和[升温树稿 (1)](eyhottree.md)。固定格距先按该稿末节把 $\partial_\beta K$ 换成逐键导数之和。半径 $O(R)$ 内由同稿 (2) 上盖为 $C T_R\mathcal W$。对 $R\le s\le\xi$ 每个二进尺度，相对于一枚固定磁点取半径 $[4s,8s)$ 的壳。用 (1)，各壳贡献恰为
$$
                     \asymp \mathcal W\,s^3p_s^2/p_R.
$$
各项非负，首壳已付近区费用。剩下超过常数倍 $\xi$ 的远键，$W_A$ 先投到 $O(R)$ 付 $C\mathcal W$，再按[稀疏改键 (2)][ann]传至小固定倍 $\xi$，若两尺度可比则不必再传，费用总为 $C\mathcal W p_\xi/p_R$。远热键开同尺度壁付 $C p_\xi$。两者按[有洞实混合 (3)](hottube.md)再得 $C e^{-c\,\operatorname{dist}(e,A)/\xi}$。故尾部至多 $C\mathcal W \xi^3 p_\xi^2/p_R$，末壳吸收。得到 (2)。

固定充分大 $R$ 和构型，$\beta\uparrow\beta_c$ 时各局部矩趋于临界自由态矩，由零场自由耗尽和 GKS 单调交换两个上确界。各固定键导数亦收敛。若级数有限，上段估计给趋近临界时一致消失的远尾，故导数趋于临界逐键和，再由中值定理得左导数。若发散，导数趋于正无穷，同样适用中值定理，临界逐键和本身亦由 (1) 发散。比热为临界热键协方差行和，用[电流避管 (3)](fyavoid.md)分壳即得到所述等价。

这使全阶磁响应的临界不可微性只剩下一个公共来源。若试图以补温后的有号线性组合消掉这份公共响应，则需要对下一项另行判断符号。

[ann]: ../../20261213-single-source-dynamics/work/annulus.md
[rank]: ../../20261211-tangent-uniqueness/thermal/rank.md
[in]: ../../20261212-ising-cft-independent/input.md
[mass]: ../../20261212-ising-cft-independent/mass.md
