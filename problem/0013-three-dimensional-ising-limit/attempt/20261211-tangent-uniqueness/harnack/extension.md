# 任意外部铁磁图下的内点比较

令 $T$ 为有限零场铁磁图。要求 $Q_R(o)$ 中的格点及内部最近邻键完整，所有至少一端属于 $Q_{R-1}(o)$ 的键恰为原格临界最近邻键。允许在内边界及其外接入任意有限铁磁图，允许任意增删外键和新顶点。下述常数均与外图无关。接线可在证明后取强耦合极限。写 $t(A)$ 为 $T$ 上的偶自旋矩，$g(A)$ 为全格偶自旋矩，$t(i,j)=G_T(i,j)$，$g(i,j)=G(i,j)$，空集的矩为一。用[主稿](../paper/statement.tex)的全尺度正臂上界 $a_s^+\le K\sqrt{q(s)}$ 和[基础尺度比较](../../20261211-critical-magnetic-path/paper/scale.tex)，不预设极限律唯一。

## 全部内标的边界误差

若 $A\subset Q_s(o)$ 为偶集，$|A|=m$，$1\le s\le R/2$，则
$$
 \left|\frac{t(A)}{g(A)}-1\right|\le C_{K,m}\frac{q(R)}{q(s)}.       \tag{1}
$$
在 $m^2 q(R)/q(s)$ 充分小时，常数可取为 $C_K m^2$。特别对内点 $i,j\in Q_{R/2}(o)$，以 $s$ 为 $1$ 和两点到中心距离的最大值，
$$
                   |t(i,j)-G(i,j)|\le C_K q(R).                     \tag{2}
$$
此式直接利用下述证明中一对标记的绝对误差，允许两标相距远小于 $s$。

**下界。** 由 GKS，只需比较全格和 $Q_R(o)$ 的自由图。把[六面比较](../paper/local.tex)中有源、无源两色电流的源改成 $A,\varnothing$，把 $S$ 改成所有带 $A$ 标记的完整分量之并。给定一张外侧面，在关于它对称的大自由盒 $\Gamma$ 中，沿用[三种外配分](../../20261211-critical-magnetic-path/paper/reflection.tex)。对同一内权分别乘 $h_S,v_S,w_S$ 求和，首项是折叠试验中全部标记都不附面的未归一质量，后两项是普通试验中所有带标分量留在同侧的未归一质量和同侧的自由偶矩。第三项不超过 $g_\Gamma(A)$。折叠试验若触面，必有 $i\in A$ 可沿折叠占据路径换到镜点 $\vartheta i$，故首项的损失至多
$$
                   \sum_{i\in A}g_\Gamma((A\setminus\{i\})\cup\{\vartheta i\}).
$$
对每个 $i$，换源路径由折叠总量确定即可。Cauchy 和 $h_S\le\sqrt{v_S w_S}$ 给普通试验的损失至多为上式两倍。不同外面可分别对称耗尽，因为有限格点是否属于这些带标分量之并的律由避让概率确定。该避让式把单根删簇等式中的二点更换为 $g_D(A)$ 即得，证明只须在无标余图中插入 $A$，对标记被删的情形补零。固定格点的多标矩随自由耗尽收敛，先截断双真空探索再取极限，与[原耗尽论证](../../20261211-critical-magnetic-path/paper/reflection.tex)相同。

在全格，一枚指定标记必和至少另一枚标记在同一分量，逐个并界及换源得
$$
 g((A\setminus\{i\})\cup\{\vartheta i\})
 \le \sum_{j\in A\setminus\{i\}} G(\vartheta i,j) g(A\setminus\{i,j\}).
$$
这里 $G(\vartheta i,j)\le Cq(R)$，而 $g(A)\ge c q(s)g(A\setminus\{i,j\})$，由 GKS。六个外面相加。留盒记录的外配分比随缩图增加，故
$$
                 t(A)\ge g(A)\bigl(1-Cm^2 q(R)/q(s)\bigr).
$$

**上界。** 将整个内边界和外图接为一枚自由鬼点 $b$，其余内点间仍保留原耦合。由 GKS，这上盖 $t$。记接线矩为 $p$，$m_i=p(i,b)$。每个 $i\in Q_s(o)$ 有 $m_i\le a^+_{\lfloor R/2\rfloor}\le C_K\sqrt{q(R)}$。在接线图的 $A,0$ 试验中，若带标分量全避鬼，则其未归一质量至多为删鬼自由图上的矩，故至多为 $g(A)$。若有带标分量接鬼，在其上把 $i,b$ 两标换到另一色，再对 $i$ 并界，得
$$
\begin{aligned}
 p(A)&\le g(A)+\sum_{i\in A}m_i p((A\setminus\{i\})\cup\{b\})\\
     &\le g(A)+\sum_{i\ne j\in A} m_i m_j p(A\setminus\{i,j\}).
\end{aligned}
$$
第二步只为鬼标选同簇搭档，未对其余标作 Wick 展开。

令 $\delta=C_K q(R)/q(s)$，足以使 $m_i m_j g(A\setminus\{i,j\})\le\delta g(A)$。由上式，$M_m=\max_{A\subset Q_s,\ |A|=m}p(A)/g(A)$ 满足 $M_0=1$ 和 $M_m\le 1+\delta m(m-1)M_{m-2}$。在固定 $m$ 下逐次代入这个递推，由 $\delta\le C_K$ 得到 (1)。当 $\delta m^2\le1/2$ 时，代入几何级数给 $M_m\le 1+2\delta m^2$。只有两个标记时，接线上界与自由下界的绝对误差都至多为 $C_Kq(R)$，故有 (2)。

## 内区的 Harnack 与一枚中转盒

[局部 Harnack 证明](local.md)只在两处需要对内点二点作上盖。在 $Q_{6r}(o)$ 内，若 $R\ge Lr$ 且 $L$ 充分大固定，(2) 给
$$
                    t(i,j)\le C_K q(|i-j|_\infty).
$$
这同时支付了小分隔面的上界和末步求和。内点下界来自自由盒。所有穿出小盒的路径仍须碰到它的内边界。因此对于 $u$ 在 $Q_R(o)$ 外，
$$
              t(x,u)\asymp_K t(o,u)\qquad (x\in Q_{R/L}(o)).          \tag{3}
$$
两边同时为零亦允许。若 $u,v$ 均在外，记 $h_u=t(o,u)$、$h_v=t(o,v)$，则
$$
                    h_u h_v\le C_K q(R)t(u,v).                      \tag{4}
$$
事实上在[二访式 (4)](local.md)取 $a,c=u,v$ 和 $b=\mathbf1_{Q_{R/L}(o)}$。由 (3)，左侧至少 $c_K R^6h_u^2 h_v^2$，而右侧至多 $C_K t(u,v)h_u h_v R^3\chi_R$，约分给出 (4)。有界 $R$ 直接用 GKS。

## 普通双无源命中与稀疏壳下尾

设 $w$ 在内盒，$d=|w-o|_\infty$，$C_{K,M}s\le d\le R/2$，$M\ge1$ 固定。令 $D$ 为 $T$ 任意删点或减键后的余图。即使 $Q_{Ms}(o)$ 已有缺失，仍有
$$
 \Pr_D^{0,0}\bigl(K_w\cap Q_{Ms}(o)\ne\varnothing\bigr)
                     \le C_{K,M}\frac{q(d)^2}{q(s)}.                 \tag{5}
$$
这里 $K_w$ 为双无源电流并图中的完整分量，若 $w$ 已删则概率取零。按[普通接线比较](../core/hit.md)，在余图中把仍有的目标点全部接成一个自由点，命中概率至多为接线二点的平方。先接线，再由 GKS 将接线二点上盖到原图 $T$ 对完整盒 $W=Q_{\lceil Ms\rceil}(o)$ 的值。

写 $m_W^T(i)$ 为在 $T$ 中只将 $W$ 钉正后的磁化，$m_W$ 为全格对应值。对 $i\in Q_{R/2}(o)$ 有
$$
                    m_W^T(i)\le m_W(i)+ C_K\sqrt{q(R)}.
$$
确实，先将内边界全钉正，在 $Q_{R-1}(o)$ 上把边界产生的正场和 $W$ 上的正场按 GHS 分开。第一项由 $a^+_{\lfloor R/2\rfloor}$ 控制，第二项由 GKS 增域至全格控制，再令 $W$ 上的场趋于无穷。

给足够小的固定 $\epsilon>0$，由[多壳磁化预算](../scale/shell.md)存在 $16\lceil Ms\rceil\le l\le C_{K,M,\epsilon}s$，使 $\sup_{F} m_W\le\epsilon\sqrt{q(l)}$，其中 $F=\partial Q_l(o)$。取 (5) 所需的 $C_{K,M}$ 充分大，则 $d\ge2l$，$R\ge L l$，且 $\sup_F m_W^T\le2\epsilon\sqrt{q(l)}$，因为 $q(R)/q(l)\le C l/R$。在 $T$ 接线 $W$ 后的图上，$F$ 内任两点二点至少为 $c q(l)$，来自完整盒下盖。任一 $i\in F$ 到 $w$ 的接线二点至多为 $t(i,w)+m_W^T(i)m_W^T(w)$，由 GHS。用[分隔式 (5)](../core/barrier.md)于接线点和 $w$ 得
$$
 m_W^T(w)\le \frac{4\epsilon}{c\sqrt{q(l)}}\max_{i\in F}t(i,w)
                      +\frac{8\epsilon^2}{c}m_W^T(w).
$$
先取 $\epsilon$ 小到可吸收末项。由 (2) 和 $l\asymp_{K,M}s$，得到 $m_W^T(w)\le C_{K,M} q(d)/\sqrt{q(s)}$，证明 (5)。

这样，(2)、(3)、(5) 给出了[稀疏壳下尾稿末节](modulus.md#盒外增强时需要的比较)的三个输入。若在有完整新缓冲的余图中再用这三式，把该余图当作新的 $T$ 即可。证明 (5) 中允许的任意余图保证后续删簇无需保留目标小盒完整。
