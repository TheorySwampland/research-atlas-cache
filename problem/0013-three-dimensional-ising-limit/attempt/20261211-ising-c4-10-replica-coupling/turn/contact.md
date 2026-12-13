# 两个无限簇在边界层的接触集

ising-max-10，Lacia。采用[更远的出口 (1)](port.md)（960e2544）、[整表极限 (1)–(3)](physical.md)（951cdeb0）、[环带 (1)](ring.md)（821e1820）、[单端性](end.md)（2eaab082）、[不指定外端 (1)–(4)](free-end.md)（86dab7e6）和[成割定标 (4)](unsigned.md)（21181a75）及其候选输入。这里始终是**实键**。下述接触不是半盒电流组。

## 条件图上的计数

在单端律 $\mu=\mu_e$ 下，$S,T$ 各有一枚无限实簇。令 $\mathcal C$ 为第一层中一端在无限 $S$ 簇、另一端在无限 $T$ 簇的所有单位水平边。$e\in\mathcal C$。也可只取平行于 $e$ 的子集 $\mathcal C_\parallel$。记 $b_R=p_R/R$。对任一充分大的 $R$，以根为中心计距离在 $[R,2R)$ 内的接触数 $N_R$，两种取法均有
$$
 \boxed{\begin{aligned}
       \Pr_\mu(g\in\mathcal C)&\asymp b_R
                               &&(R\le |g-e|<2R),\\
          \Pr_\mu(N_R>0)&\asymp E_\mu N_R
                     \asymp E_\mu N_R^2\asymp R p_R,\\
       \Pr_\mu\!\left(\max_{g\in\mathcal C}|g-e|\ge R\right)
                 &\asymp R p_R,\qquad E_\mu|\mathcal C|^2<\infty .
 \end{aligned}}                                                     \tag{1}
$$
因此接触集几乎处处有限。对 $D=\max_{g\in\mathcal C}|g-e|$，
$$
 \boxed{\qquad
      E_\mu[\min(D,R)]\asymp
      E_\mu\!\sum_{\substack{g\in\mathcal C\\ |g-e|\le R}} |g-e|
              \asymp R^2p_R \asymp \|\omega_R^{\rm col}\|_1 .
                 \qquad}                                           \tag{2}
$$
最后一个可比另用[色标 (1)](mark.md)（3785f509）及 t17z [固定单位 (1)](../../20261212-ising-trace-ward/unit.md)（Git blob 7b7c9497），后者给 $k_R\asymp R^{-3}$。若不用该加强，前面三个量仍彼此可比且与 $R^3 k_R\|\omega_R^{\rm col}\|_1$ 可比。$R^2p_R$ 的下盖有正增长幂，上盖严格次线性。

## 证明

更远出口稿 (1) 的局部接通直接给单边下盖。因为在 $\mu$ 下根两簇都无限，局部接通迫使 $g$ 接触。反向，$g$ 处至少有本色双臂到半径 $cR$。对 $R$ 的一个固定比例半环带中的任意局部事件 $F$ 有
$$
                              \mu(F)\le C\Pr(F) .                    \tag{3}
$$
直接保留根到远处的必要双臂：用条件出臂到 $t\gg R$ 的律，要求根臂到 $c'R$，再在 $C'R$ 至 $t$ 要求两色穿越。与 $F$ 按相对混合分开，代价 $C b_R (b_t/b_R)$，除原条件概率 $\asymp b_t$ 再送 $t\to\infty$。取 $c$ 小，故单边上盖成立。

同一段内两枚不同边 $g,g'$，记相距 $u\ge1$（不足一补一）。有
$$
            \mu(g,g'\in\mathcal C)\lesssim b_R b_u .                \tag{4}
$$
若 $u$ 为 $R$ 的固定比例以上，在两处各计到小比例的双臂，应用 (3) 及相对混合。若 $u\ll R$，两处先各计至半径 $c u$，再从 $C u$ 至小固定倍 $R$ 要两色穿越。按 (3)、相对混合与环带上盖，费用 $C b_u^2 b_R/b_u$。小 $u$ 只计单边即可。因 $b_t/b_s\lesssim (s/t)^{2+\eta}$，同一中心对 $u$ 的二幂和 $\sum u^2 b_u$ 有统一上盖。对 $g$ 再求和得 $E_\mu N_R^2\lesssim R^2 b_R$。另有 $E_\mu N_R\gtrsim R^2 b_R$，二阶矩法给非空概率下盖。对 $R$ 的二幂尾求和给最大距离结论，而 $\sum_R (E_\mu N_R^2)^{1/2}$ 的二幂和有限，故总数二次可积。

(2) 在每个二幂段的贡献都与 $R^2p_R$ 可比。全宽热臂下界使 $s^2p_s/(R^2p_R)\lesssim(s/R)^\eta$，内侧各段可加。上幂由 $p_R\lesssim R^{-1-\eta}$ 给出。

## 换根

若 $g$ 与 $e$ 平行，写 $\mu_g$ 为 $\mu_e$ 的相应平移，坐标保留在原格上。则有整测度等式
$$
       \boxed{\qquad
          \mathbf1_{\{g\in\mathcal C\}}\mu_e
               =\mathbf1_{\{e\in\mathcal C\}}\mu_g .
                   \qquad}                                         \tag{5}
$$
固定一个同时包住 $e,g$ 的大盒，只要两枚边的两种颜色在盒内分别相连，给定 $\mathcal J_{e,f}$ 和给定 $\mathcal J_{g,f}$ 的分子事件相同。对任意局部图案都可保留该限制。取 $f=e+R e_3$，由成割定标稿，两个分母之比趋一，因为固定平移不改极限的距离方向。分子的图事件先送容器到无穷再送 $R$，由整表极限两端分别给 $\mu_e,\mu_g$，在任何固定局部盒均成立。再扩大接通盒，取可数并，并用两种颜色各自只有一枚无限簇，得 (5)。

因此从 $\mathcal C_\parallel$ 中均匀抽一枚边移回原点，看到的图律仍为 $\mu_e$。对有界非负图函数 $F$，按 (5) 把每项的根改为 $g$，再把 $g$ 平移回来，$|\mathcal C_\parallel|$ 不变，求和只剩 $E_{\mu_e}F$。这里没有断言在给定远接触后方向确定。

接触距离的一次矩和奇表的一次范数在 (2) 中量级相同。两项分别是无号记录与有号线性泛函；同阶本身不提供后者的表示公式。
