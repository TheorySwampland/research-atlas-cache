# 有限减键强度的整面严格序

采用[整缝窗口](../seam/trace.md)、[有序热接触](contact.md)与[接缝图样](join.md)的工作输入。令 $\mathcal D_R=R^2p_R$。在同一原格把全张水平接缝的垂直键改为

$$
                J_i=\beta_c-a_i/\mathcal D_R .
$$

先取常数 $0\le a^+\le a^-\le B$，记两态为 $+,-$，它们分别对应较强和较弱的键。允许强度随 $R$ 变化。

**结论。** 当 $a^--a^+\ge\delta>0$ 时，有一致的严格差

$$
 \boxed{\quad
     \Delta G(x_R,y_R)\ge c q_R,\qquad
     \Delta E\,\varepsilon_{x_R}\ge c p_R,
       \quad \Delta= (+)-(-).
 \quad}                                                             \tag{1}
$$

此处 $x_R/R,y_R/R$ 位于开正半空间的固定紧集，第一项要求两者距离有正下界；也可把 $y_R$ 换成 $\theta y_R$，此时不要求原来的 $x_R,y_R$ 之间有间距。常数可依赖 $B,\delta$ 及几何。若 $a^\pm$ 有界而 $a^--a^+\to0$，则远离缝的任意固定双侧紧集上，全部原格图样之比一致趋一。

不必要求常数强度。对于严格下界，只需在一个固定宏观面片中逐键满足 $0\le a_i^+\le a_i^-\le B$ 和 $a_i^--a_i^+\ge\delta$，在其它位置保持有序且 $0\le J_i^-\le J_i^+\le\beta_c$。面片可为任意预定开圆盘。特别地，常数强度的**上图** $a^+$ 有界、下图任意更弱且留出 $\delta$ 时，(1) 仍成立，只须将下图先换成 $a^++\delta$。此处没有证明两份 $a^\pm\to\infty$ 的图相合。

## 可用的两个幂

由[热窗 (2)](../seam/sheet.md)、[外幂 (1)](../../../20261211-tangent-uniqueness/thermal/wedge.md)、热臂准乘与严格磁滑动幂，有 $\alpha>1/2$，$b=2-2\alpha<1$，$\eta>0$，使

$$
       c(s/t)^b\le\mathcal D_s/\mathcal D_t\le C(s/t)^\eta,
       \qquad q_t/q_s\le C(s/t)^{2\alpha}\quad(1\le s\le t).        \tag{2}
$$

关键是 $2\alpha>b$。取固定正整数 $k,N$ 满足

$$
                2\alpha k>(k+1)b,\qquad
                     (N+1)\eta>(k+1)b .
$$

取小常数 $\lambda>0$，最后才固定其大小。设 $L=\lfloor\lambda R\rfloor$，$r=\lfloor\lambda^{k+1}R\rfloor$，$\mu=\mathcal D_L/\mathcal D_R$。取面片内固定中心，只在以此为中心半宽 $L$ 的方片中保留两图改变，其他键先恢复为临界。取高度 $r$、水平相距 $r$ 的同侧两点 $x,y$，都在中心附近。

## 由原点斜率传到整段

在截片中令 $w_i=(a_i^++a_i^-)/2$，$\delta/2\le w_i\le B$，取 $\gamma=\delta/(2B)$。于是

$$
             a_i^+\le (1-\gamma)w_i
                     \le (1+\gamma)w_i\le a_i^- .
$$

按 GKS，只需比较 $a_i(t)=t w_i$ 在 $t_\pm=1\mp\gamma$ 的值。令 $F_R(t)=G^{\rm patch}_t(x,y)/q_r$。它在 $[0,2]$ 非增。由[带磁标的热级数](../seam/trace.md)式 (4) 的证明，沿任一上述有界片权方向，$G^{\rm patch}/q_r$ 的片强度参数在 $|z|<c_B$ 有一致解析上盖，参数 $z$ 乘 $w_i/\mathcal D_L$。允许两枚磁标距离远小于片径，因为原上盖正比于 $G(x,y)$。因此代入 $z=t\mu$ 展开到固定 $N$ 阶，

$$
     F_R(t)=P_R(t)+O_{B,N}(\mu^{N+1}),\qquad
     \deg P_R\le N,\qquad
     -F'_R(t)=-P'_R(t)+O_{B,N}(\mu^{N+1})\quad (0\le t\le2).      \tag{3}
$$

对导数可先把 $t$ 留在固定复邻域。未改动图给

$$
               -F_R'(0)\ge c\delta\,\mathcal D_r/\mathcal D_R .
$$

事实上只保留离两枚磁标距离均可比于 $r$ 的 $c r^2$ 枚键，每枚协方差至少为 $c q_r p_r$，由[双臂分离 (1)](../../../20261211-tangent-uniqueness/thermal/separation.md)。对次数至多 $N-1$ 的任一多项式 $Q$，

$$
             |Q(0)|\le C_{B,N,\delta}
                               \int_{t_+}^{t_-}|Q(t)|\,dt .          \tag{4}
$$

这是固定次数的有限维范数等价，由区间长度下界及端点紧性可取统一常数。令 $Q=-P'_R$，使用 $-F'_R\ge0$ 得

$$
      F_R(t_+)-F_R(t_-)
           \ge c_{B,N,\delta}\mathcal D_r/\mathcal D_R
                              - C_{B,N,\delta}\mu^{N+1}.             \tag{5}
$$

只用一阶 Taylor 时余项未必足够小。高阶式 (4) 允许保留全部中间阶，不需要知道它们各自的符号。

## 恢复整面

两图从方片恢复到实际的整面时，$G(x,y)$ 改变均至多 $C q_L$。因为它们分别与各自截片图有共同的固定比例 $L$ 内区，所有键至多临界，用[整缝稿 (1)](../seam/trace.md)证明中的 GKS、GHS 与正臂比较即可。除以 $q_r$ 后由 (2)、(5) 得

$$
             \Delta G(x,y)/q_r
            \ge c \lambda^{(k+1)b}
                          -C\lambda^{(N+1)\eta}-C\lambda^{2\alpha k}.
                                                                    \tag{6}
$$

先固定 $\lambda$ 使右端严格正，再令 $R$ 充分大。此时 $r$ 是 $R$ 的固定正比例，故已在一对分离内点有固定正差。由[传播](propagate.md)、[内键](contact.md)和[精确镜像](join.md)得到 (1)。

## 有界常数强度的连续端

若 $a^--a^+\to0$，且两者保持有界，先抽出原磁场收敛及 $a^\pm$ 同时收敛子列。用[有限热强度稿](../seam/entire.md)中同一枚正体窗所定单位 $\lambda_R^\star\asymp p_R^{-1}$，再抽取 $p_R\lambda_R^\star$ 的正极限。上述两图的整面参数 $-a^\pm/(p_R\lambda_R^\star)$ 于是有同一非正极限。故任一内窗归一方差差趋零。由[双侧图样](join.md)得所述微观相对结论，子列任意即可。
