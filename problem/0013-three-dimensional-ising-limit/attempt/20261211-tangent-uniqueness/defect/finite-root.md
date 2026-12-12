# 离观测区固定倍距离的一枚粗根与一枚随机细根

采用[原格历史稿](../transport/mesh.md)的临界自由态输入。这里直接读原来的差，不用预先知道任一倍率的单位比。两层 $\sigma,\tau$ 独立，$R\ge1$ 为整数，$k$ 是正整数倍率。写
$$
       B_i=k^{-3}\!\!\sum_{v\in\{0,\ldots,k-1\}^3}\tau_{ki+v},
       \qquad Z_i=\sigma_i-B_i,\qquad
       o=\lceil M R\rceil e_1 .
$$
$M$ 取充分大的固定数。设 $F$ 只读 $|i|_\infty\le R$ 的 $Z_i$，逐站递增、翻号奇。定义
$$
 \lambda(R,k)=\inf_{-E[B_o F]>0}\frac{g_k E[\sigma_o F]}{-E[B_o F]} .
$$
两边的有向响应均非负。检验 $\lambda(R,k)\ge\lambda$ 等价于
$$
              E[(g_k\sigma_o+\lambda B_o) F]\ge0                 \tag{1}
$$
对全部上述 $F$ 成立。给定独立均匀的 $v$ 后读 $\tau_{ko+v}$，最后平均，这正是第二项。因此对原始全格，同一观察量在只钉一枚粗根或只钉一枚随机细根后即可检验 (1)。其奇性限制可以通过取奇部删去。这里的 $\lambda$ 是**两种条件期望差之间的权比**，不要求给一枚自旋施加强于钉死的场。

## 结论

对任意 $\delta>0$，令 $N_\delta(R,k)$ 是 $[1,R]$ 中含有某个 $d(\mu_t,\mu_{kt})\ge\delta$ 的二幂区间数。则
$$
  \boxed{\quad \lambda(R,k)\le C_\delta
       \left(\frac{g_R g_k}{g_{kR}}\right)^2
                        e^{-c_\delta N_\delta(R,k)} .\quad}         \tag{2}
$$
$M$ 及式中常数都可以与 $k$ 无关。特别地，以下两项共同足以得到 C。

1. 固定 $k=2,3$，分别有 $\limsup_{R\to\infty}\lambda(R,k)>0$。
2. 存在一列 $R\to\infty$，使 $\liminf_{k\to\infty}\lambda(R,k)\ge R^{-o(1)}$。

这里没有证明上述两项的下界。与[字典序](../transport/lex.md)的区别在于 (1) 只问**一组格胞平均差**的上集，源也只涉及各一枚站。

## 测试归一和单枝选择

把 $\tau$ 翻号，仍用 $B$ 表翻号后的格胞平均，此时输入 $Z_i=\sigma_i+B_i$。用[极值稿](extremum.md)的 $\alpha,\beta$。对 $K$ 充分大固定，令 $H(s)=\max(-1,\min(1,s/K))$，
$$
                 V_i=\sigma_i+H(B_i/g_k).
$$
这是 $Z_i$ 本身的递增奇函数。确实 $\sigma_i=-1$ 的值域止于零，$\sigma_i=+1$ 的值域始于零。在两段重叠的 $Z_i=0$ 处，若 $K g_k\le1$ 则两式都给零。若 $K g_k>1$，就改用 $V_i=Z_i$。后一种情形只有有界个 $k$。

初值满足
$$
    \alpha(V_i)=1,\quad \beta(V_i)\asymp 1/g_k,\qquad
    \|P_X V_i\|_2\le C,\quad \|P_Y V_i\|_2\le C g_k\beta(V_i),      \tag{3}
$$
其中 $P_X V=V-E[V\mid\tau]$，$P_Y V=V-E[V\mid\sigma]$。这是因为 $\ell(B_i)=1$，$\|B_i/g_k\|_2\le C$。$H(B_i/g_k)$ 与 $B_i/(K g_k)$ 之一阶范数差至多 $C/K^2$，其磁荷差由[有号磁投影 (2)](../higher/signed.md)至多 $C/(K^2g_k)$。取 $K$ 足够大得 (3)。

从 (3) 开始，按[原格分解](../transport/mesh.md)第 1–4 步及[相对平滑](../transport/tree.md)式 (3)–(9)，在好区间分支。**每次只走一支**。若两层分给正支的比例为 $p,q$，则 $|p-q|\ge d_\delta>0$，两者均在 $[1/4,3/4]$ 内。故可选一支，使该步的 $\alpha/\beta$ 至多乘 $1-d_\delta$。非分支步只作正平滑。只用 $t\le c_\delta' R$，取 $c_\delta'$ 使最后支撑半径至多 $R$，仍能使用至少 $c_\delta N_\delta-C_\delta$ 个好区间。最后再以同一个预先固定的光滑概率窗在半径 $R/4$ 平滑一次，使
$$
  \frac{\alpha(F)}{g_k\beta(F)}
           \le C_\delta e^{-c_\delta N_\delta},\qquad
  \|P_X F\|_2\le C_0\alpha(F) g_R,\quad
  \|P_Y F\|_2\le C_0\beta(F) g_{kR}.                                \tag{4}
$$
这里 $C_0$ 可在选 $\delta$ 前固定。只须让 $c_\delta'$ 再小，最后的平滑使之前依赖于 $\delta$ 的二阶界在[相对平滑 (3)](../transport/tree.md)中多乘的 $(r/R)^\eta$ 足够小。若 $R$ 未超过只依赖 $\delta$ 的门槛，初值直接在半径 $R/4$ 平滑即可，$N_\delta$ 有界。有限个小半径可直接用 (3)。两种平滑的格点权总和都取一。最终 $F$ 仍为原始差的递增奇读数，不需估计它的绝对振幅或叶片总数。

## 远根与极限顺序

在第一层对 $E[F\mid\sigma]$ 用[单点远端 (2)](../transport/charge.md)。它的二阶范数由 (4) 的 $P_X$ 项控制，因为 $EF=0$。在第二层对 $E[F\mid\tau]$ 同样处理。取 $M$ 使 $C C_0 M^{-\eta}\le1/2$，则
$$
      E[\sigma_o F]\asymp_M \alpha(F) g_R^2,\qquad
        E[B_o F]\asymp_M \beta(F) g_{kR}^2
$$
在第二层已翻号的记号下成立。后一式对所有细根偏移逐项成立后平均。代入 (4) 得 (2)。

第一项下界由定倍比较和 (2) 给出两个倍率分别满足 $d(\mu_t,\mu_{kt})\to0$。此处另需这两个倍率的二点单位比有**整列**极限，才能处理 (2) 的前因子。由 (1) 对任意固定有限 $F$，沿成功的 $R\to\infty$ 把根送远，得 $\alpha(F)\ge c_k\beta(F)$。这里 $g_k$ 固定，且 $G(ko+v)/G(o)$ 有一致正下界。于是[磁荷极值 (2)](extremum.md)使 $u_R/u_{kR}$ 有整列正极限。通过 $k=2,3$ 的复合与逆、对数尺度上一致连续性，扩到所有实倍率 $s>0$。单位比的对数连续性可在粗格场的高斯窗作变量代换，再用导数包络及二点行和。所得乘法函数必为 $s^{-\Delta}$。任意切线都在这个同一幂下伸缩，故由[分离核紧性](../scale/plane.md)也有
$$
       \lim_{k\to\infty}g_{kR}/g_k=R^{-\Delta}
                           \qquad(\text{每个固定 }R).
$$
按二幂望远镜，$\log g_R/\log R\to-\Delta$。因此
$$
           \lim_{k\to\infty}(g_Rg_k/g_{kR})^2
                        =R^{2\Delta}g_R^2=R^{o(1)} .
$$
若有两枚不同聚点，按[原格稿的慢漂移论证](../transport/mesh.md)，先固定 $R$，存在任意大的 $k$ 使 $N_\delta(R,k)\ge c\log R$，其中 $\delta>0$ 与 $R$ 无关。这和第二项下界及 (2) 矛盾。
