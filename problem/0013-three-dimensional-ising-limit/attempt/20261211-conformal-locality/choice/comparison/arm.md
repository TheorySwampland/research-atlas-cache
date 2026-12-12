# 真实平面上分歧实簇的两尺度穿越

在[真实面臂](folded.md)的设定下，先给出从全格自由态抽得的平面 $\xi$，再取两份独立上半空间条件样本。对 $1\le r<R$，记
$$
       A(r,R)=\Pr(Q_r^+\longleftrightarrow_D \partial Q_R^+),
$$
其中 $Q_r^+=Q_r(0)\cap\{x_3>0\}$，外壁只取最大范数半径为 $R$ 的部分，概率包括平面平均。允许只计从内盒最后离开至外壁首次到达的一段路径。有
$$
 \boxed{\qquad A(r,R)\asymp \frac rR\frac{g_R}{g_r}.\qquad}         \tag{1}
$$
相对于任意给定平面记录的[贴壁幂](../../surface/arm.md)，这里的平均多用了真实折叠的结构。

## 下界

取 $x$ 在竖轴上高度约 $r/2$，$y$ 在高度 $2R$，有界 $r$ 可取 $x$ 高度一。[折叠恒等式 (2)](folded.md)和轴向二点的凸性给
$$
      \Pr(x\longleftrightarrow_D y)
       =\tfrac12(G(x,y)-G(\theta x,y))\ge c(r/R)q_R .
$$
确实用 $[2R,KR]$ 上的割线即可，固定大 $K$ 使 $q_{KR}\le q_{2R}/2$。除 $A(r,R)$ 的中间穿越外，两端还须分别走出半宽 $c r,cR$ 的分开完整盒。中间穿越可只读这两盒之外。给出平面及两盒外部记录，[有号实臂上盖](../../../20261211-tangent-uniqueness/fk/sector.md)给两端 $C g_r g_R$ 的费用，有界内端半径用一即可。所以下界成立。

## 两处内部盒的命中

上界只需 $R/r$ 大于一个固定常数。固定小 $\delta>0$。取中心在 $\partial Q_{2r}^+$ 和 $\partial Q_R^+$、高度分别至少 $\delta r$ 和 $\delta R$ 的两枚小盒 $J,J'$。半宽为 $c_\delta r,c_\delta R$，使每盒及其大固定倍缓冲完整，且仍互相远离。记 $H$ 为两盒之间有一枚共同 $D$ 实簇。则对任意充分大固定整数 $N$，
$$
      \Pr(H)\le C_{\delta,N}\frac rR\frac{g_R}{g_r}
                   +\frac{C_\delta}{N} A(r,\lfloor R/4\rfloor)
                      \quad\text{若同时要求从 }Q_r^+\text{ 出发}.     \tag{2}
$$
确切地，左边在本式取 $H$ 与 $Q_r^+\to\partial Q_{\lfloor R/4\rfloor}^+$ 发生的交。以下说明为何不需对一组已预先接线的外端假设比较。

给出 $J$ 的一枚大倍数完整缓冲之外的域标及外外键。可另给出平面及外部一致域符号，不过不指定任何分歧域符号。把外部所有碰到 $J'$ 并走到所删缓冲邻层的不同 $D$ 连通分量记为 $C_a$，数目为 $N_*$。每个分量任取一枚代表。若 $H$ 发生，至少一枚代表在补齐内部后连入 $J$。在 $N_*\le N$ 时，用[有号点命中](../../../20261211-tangent-uniqueness/fk/sector.md)中 $f_i\ge c g_s p_4$ 对每枚代表逐一比较。从外部看，$N_*$ 与代表都已固定。对任一 $x\in J$，每次代表连到 $x$ 都使 $C_x$ 碰到 $J'$，即使几枚外部分量在内部相接，也至多重算 $N$ 次。因此
$$
     g_r\Pr(H,\ N_*\le N)\le C_{\delta}N\Pr(C_x\cap J'\ne\varnothing).
$$
在 $J'$ 再用一次同一命中估计，任取 $y\in J'$，
$$
      g_R\Pr(C_x\cap J'\ne\varnothing)
           \le C_\delta\Pr(x\longleftrightarrow_D y)
           \le C_\delta(r/R)q_R .
$$
末步用真实折叠差与全格一阶差分，因 $x$ 离平面至多 $C r$。

另一方面，$N_*$ 不超过在 $J'$ 的一个固定大倍数局部盒内、从 $J'$ 穿到该盒内壁的不同内部实簇数。每枚外部分量都贡献其中一枚，且不能共用。选局部盒保留完整缓冲，并避开 $Q_{\lfloor R/4\rfloor}$。此内部计数在任意外无号记录下的条件期望至多 $C_\delta$。可用[站镜半环带中的计数](../../../20261211-tangent-uniqueness/defect/mirror-cone.md)或[半环带计数](../../../20261211-tangent-uniqueness/harnack/half.md)同一删簇证明。这里盒完全离开平面，初始盒占外盒比例可取足够小。由于近端穿越可只读该盒之外，Markov 界给 (2) 的末项。

## 吸收靠近镜面的出口

固定截断 $M$，在 $1\le r<R\le M$ 上取
$$
                 B_M=\sup A(r,R)(R/r)g_r/g_R .
$$
半径比有界的项统一有界。若 $r$ 有界，$Q_r^+$ 的各格点用[根的单站上盖](folded.md)相加即可，常数允许依赖 $\delta$ 所定的起始门槛。

一条所需路径穿过 $\partial Q_{2r}^+$ 和 $\partial Q_R^+$。这两张面高于上述门槛的部分各用固定数目小盒覆盖，两个触点均在高处时，(2) 合计费用至多
$$
          C_{\delta,N}(r/R)g_R/g_r
             +(C_\delta/N) A(r,\lfloor R/4\rfloor).
$$
外触点落在底边条时，用 $O(\delta^{-1})$ 枚半宽 $C\delta R$ 的片。根先到 $R/4$，再在远离此段记录的每片周围用严格贴壁臂。这与单站证明完全相同，费用至多 $C\delta^\kappa A(r,\lfloor R/4\rfloor)$。

若内触点落在 $\partial Q_{2r}^+$ 的底边条，只需 $O(\delta^{-1})$ 枚半宽 $C\delta r$ 的片。每片离外触点至少 $R/2$，将其中心移到镜面即可按同一个 $A(\lceil C'\delta r\rceil,\lfloor R/2\rfloor)$ 上盖。这里以平面真实平均下的水平平移不变性换心。除以 $(r/R)g_R/g_r$，内边条总费用至多
$$
                           C\delta^\alpha B_M ,
$$
因为 $g_r/g_{\lceil C'\delta r\rceil}\le C\delta^\alpha$。所取内端门槛可要求 $\delta r\ge 10$。

综上有 $B_M\le C_{\delta,N}+(C\delta^\alpha+C\delta^\kappa+C_\delta/N)B_M$。先取小 $\delta$ 再取大 $N$，送 $M\to\infty$ 即证 (1)。这一吸收允许一次缩小内半径和一次缩小外半径，未假定较长区间有任何预先给定的幂指数。
