# 任意实场下的全阶累积量与外端相对树界

ising-06 内部 selection，Lacia，2026-12-12 UTC。原格条件证明。所用输入为[滑动幂][power]、全正边界一臂上盖以及[共同实场下的单站差比较][real]。参照 [t16x 的实场四阶界][four]和 [t13w 的零场层次配对][hier]。这里不使用零场高阶符号，实场可有任意强度和符号，另允许一枚外部递增函数，保留它自身可能任意小的磁响应。

## 结论

用最大范数格盒 $Q_R$。有限铁磁图在 $Q_{4R}$ 内保留原临界格，内部只有原最近邻键，场任意，外部可有任意铁磁扩充。取 $Q_R$ 内 $n\ge1$ 枚标号 $A$，站位可以重复。写 $g_r^2=G(0,\lfloor r\rfloor e_1)$ 为原格零场轴二点，$g_{ij}=g_{1\vee|i-j|}$，$D_A=1\vee\operatorname{diam} A$。在标号上的完全图取

$$
       H(A)=\sum_{\tau\ \text{生成树}}\prod_{ij\in\tau}g_{ij},
       \qquad H(\{i\})=1,\qquad K(A)=g_{D_A}H(A).
$$

位置相同的不同标号仍是不同顶点。记 $\kappa(\sigma_A)$ 为每个标号各占一槽的联合累积量。对 $n\ge2$ 有

$$
             \boxed{\quad |\kappa(\sigma_A)|\le C_n K(A).\quad}     \tag{1}
$$

若 $F$ 仅读 $Q_{4R}$ 边界及以外，逐站递增，$u_i=\operatorname{Cov}(\sigma_i,F)$，则对 $n\ge1$ 有

$$
       \boxed{\quad
            |\kappa(\sigma_A,F)|\le C_n H(A)\sum_{i\in A}u_i .
       \quad}                                                       \tag{2}
$$

在 $Q_{4R}$ 边界取两张有序自旋图样，以 $\Delta$ 记高侧减低侧，内部场固定，则

$$
         |\Delta\kappa(\sigma_A)|\le
                     C_n H(A)\sum_{i\in A}\Delta E\sigma_i.        \tag{3}
$$

各式常数独立于格宽、内外场及外读数。允许硬钉及局部律有极限的耗尽。取 $F$ 为远站，在零场无限自由格另加有限支撑场 $h$，记 $c(h)$ 为[远端磁荷][signed]，$b_i=\partial_i c$。由有号首项、全格实场二点上盖 $0\le\Gamma_h(i,y)\le G(i,y)$ 与 $G(i,y)/G(0,y)\to1$，

$$
       |\partial_A c(h)|\le C_n H(A)\sum_{i\in A} b_i(h)
                              \le C'_n H(A).                        \tag{4}
$$

这里 $\partial_A$ 按各标号求一阶偏导，重复站给相应高阶导。远端极限只需对固定有限图样求和，故可逐阶求导。

## 递增比较的两个用法

设同一张自旋表上有函数 $L_r$ 及递增的 $P_r$，$1\le r\le m$。在有序图样 $\xi\le\zeta$ 上满足

$$
        |L_r(\zeta)-L_r(\xi)|\le a_r(P_r(\zeta)-P_r(\xi)),
                              \qquad \operatorname{osc} L_r\le b_r .
$$

那么在任一正关联律下，对递增 $F$，

$$
   |\kappa(L_1,\ldots,L_m,F)|
             \le C_m\sum_r a_r\left(\prod_{s\ne r}b_s\right)
                                        \operatorname{Cov}(P_r,F). \tag{5}
$$

确实各 $L_r$ 可减去常数使绝对值不超过 $b_r$。将 $F$ 换为 $F-EF$，按分割展开累积量。含 $F$ 的那一块是某些 $L_r$ 之积与 $F$ 的协方差。对这几项的积，在两张有序图样上逐项相减，用上面的界，所得上盖为相应 $P_r$ 的非负线性组合的增量。故该线性组合加减乘积均递增，正关联给出 (5)。若某个 $b_r=0$，可取正上盖再送零。

另有两种有序律下的

$$
      |\Delta\kappa(L_1,\ldots,L_m)|
        \le C_m\sum_r a_r \left(\prod_{s\ne r}b_s\right)
                                                  \Delta E P_r.     \tag{6}
$$

当 $m\ge2$ 时仍可各减常数，对同一分割逐块相减，块内用保序耦合，得 (6)。$m=1$ 时直接耦合即可。不取差时，$m\ge2$ 的累积量绝对值至多 $C_m\prod b_r$。

## 选择一层分块

同时按 $n$ 归纳 (1)–(3)。$n=1$ 时 (2)–(3) 是等式。若 $D_A$ 不超过只依赖 $n$ 的一个固定数，各树权均有固定正下盖，(5)–(6) 直接取 $L_i=P_i=\sigma_i$ 即可，(1) 用有界性。

下面设 $D=D_A$ 充分大。可选 $s\asymp_n D$，$s\ge10$，$100ns<D$，使标号间没有距离落在 $[s,100ns]$。只须在 $D$ 以下取超过 $\binom n2$ 个互不相交的这种区间。按距离小于 $s$ 的边分为连通块，每块直径至多 $ns$，异块间距大于 $100ns$，至少两块。以各块中一站为心取半宽 $4r$ 的小盒，$r=\lceil ns\rceil$，各盒互离，位于原来大盒内部，各块标号均在各自半宽 $r$ 的小盒里。

条件于所有小盒开内部之外的自旋表 $\mathcal U$。各内区相互独立，内区法则仅依赖本盒壁。记 $P_i=E[\sigma_i\mid\mathcal U]$。它递增，且

$$
                 \operatorname{osc} P_i\le C_n g_D ,                \tag{7}
$$

由共同实场比较，上界可用距盒壁为 $r$ 量级的零场全正臂。对同一块中的非空标号组 $S$，记 $L_S=\kappa(\sigma_S\mid\mathcal U)$。由 $|S|<n$ 和子盒的归纳式 (3)，它在有序表间的变化满足

$$
       |\Delta_{\mathcal U} L_S|
            \le C_n H(S)\sum_{i\in S}\Delta_{\mathcal U} P_i,
               \qquad \operatorname{osc} L_S\le C_n H(S)g_D .      \tag{8}
$$

第二项可用全正与全负两壁夹住任意图样，付两次第一项。若 $S$ 横跨两块，则条件累积量恒零。

## 归纳闭合

按条件累积量公式，$\kappa(\sigma_A)$ 等于所有标号分割 $\pi$ 的 $\kappa((L_S)_{S\in\pi})$ 之和。对 $\kappa(\sigma_A,F)$ 则在每项多放 $F$ 一槽。可对每个标号引入一枚形式参数，先取条件矩母函数的对数，再在外层对其指数取期望与对数，提取各标号一次项的乘积即得公式。$F$ 对 $\mathcal U$ 可测，只有单标号块能包含它。

只须考虑各 $S\in\pi$ 分别在一块内的分割，$m=|\pi|\ge2$。任意在各 $S$ 内选树，再用 $m-1$ 条边接成一棵大树，新增边各有 $g_{ij}\ge c g_D$。所以

$$
                  g_D^{m-1}\prod_{S\in\pi}H(S)\le C_n H(A).         \tag{9}
$$

由 (8) 的振幅界，不带 $F$ 的每项至多 $C_n g_D^m\prod H(S)$，给出 (1)。在有序的外壁下 $\mathcal U$ 的两种律有序，$L_S,P_i$ 是两律共用的同一函数。用 (6)、(8) 及 $\Delta E P_i=\Delta E\sigma_i$ 得 (3)。在同一外环境下用 (5)、(8) 及 $\operatorname{Cov}(P_i,F)=u_i$ 得 (2)。两步都只付 $m-1$ 枚 $g_D$，恰由 (9) 支付。归纳完毕。

## 范围与版本

不主张 $C_n$ 有足以逐阶求和的增长率。此页的几何树界不直接比较不同格宽的临界律，尚未推出 Comparator C。下一步在[真实报告生成元](generator.md)中只使用任意固定有限阶。

上引滑动幂、共同实场、四阶、层次配对、有号首项的 Git blob 前缀依次为 `c839f45bd7e7`、`2cfa8cc5bc79`、`a1ea5890bbe8`、`ed1b956b084b`、`9ab10a0ac2c8`。写作时 atlas 缓存 HEAD 为 `bf0ecd061ab2b316222d51752c17805f49b157c3`。

[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[real]: ../../20261211-tangent-uniqueness/box/posterior.md
[four]: ../../20261211-ising-kac-fold/report.md
[hier]: ../../20261211-scale-rigidity/mirror/hierarchy.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
