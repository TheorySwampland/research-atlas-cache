# 相隔长方盒的交替投影给出磁荷的多项式上盖

取临界原格的有限子图，允许任意实场、预先钉住部分站及减弱非负耦合。记 $\nu$ 为此律，$G,g_r,q_r$ 仍为完整无限格零场的量。采用[整盒外向影响 (3)–(4)](corner.md)、[任意实场极端赔率](../../box/posterior.md)、[接线臂](../../fk/mixing.md)与[滑动幂](../../rigidity/upper.md)，均保留原稿的候选状态。

## 结论

$V$ 为一枚轴平行长方盒，最长边站数为 $R$，最短边站数至少 $R/4$。$S\subset V$ 是有限观测集，不含已钉死的站。$H$ 是 $\sigma_S$ 的递增函数。设 $1\le r\le R$ 满足
$$
          \max_{i\in S}\sum_{j\in S:\,0<|j-i|_\infty<r}
                                      G(i,j)\le\tfrac12 .          \tag{1}
$$
$r=1$ 总可取。写 $T=\sum_{i\in S}E_\nu\Delta_i H$，$\Delta_i$ 是正负两值的半差。取 $y$ 距 $V$ 至少 $8R$，$o$ 为 $V$ 内任何一站。存在与几何和实场无关的固定常数 $C,\gamma<\infty$ 使
$$
 \boxed{\quad
         0\le\operatorname{Cov}_\nu(\sigma_y,H)
                \le C G(o,y)(R/r)^\gamma T.
 \quad}                                                            \tag{2}
$$
尤其在原模型先自由耗尽再把 $y$ 送远，得
$$
                          \ell(H)\le C(R/r)^\gamma T.              \tag{3}
$$
该式对同一张观测表上的任意递增读数成立。若只问一般读数，可以在 (2) 的绝对值版右侧取 $\sum_i E_\nu|\Delta_i H|$，见下文底层证明。

## 允许交替投影的一类局部读数

对 $f$ 只用 $V$ 内的自旋，记 $\operatorname{osc}_U f$ 为两图样在 $U$ 外相同时函数值之差绝对值的上确界。取 $0<\delta<\epsilon$，$\epsilon$ 来自[外向影响 (3)](corner.md)。定义
$$
      M_V(f)=\sup_{\substack{z\in V\\1\le s\le R}}
               g_s(R/s)^\delta\,\operatorname{osc}_{Q_s(z)}f .
$$
用 $s=R$ 有 $\operatorname{osc} f\le M_V(f)/g_R$。固定一部分自旋，余读数限制在边长较小的一个子长方盒 $V'$ 内，所得 $M_{V'}$ 不超过原 $M_V$。必须把子盒外**所有原读数用到的坐标**都固定才使用这项结论。

令 $A\subset V$ 是三条边均至少为 $c_0 R$ 的整长方盒，$P_A f=E_\nu[f\mid\sigma_A]$。有
$$
                           M_V(P_A f)\le C_{c_0} M_V(f).            \tag{4}
$$
若 $Q_s(z)$ 与 $A$ 相交，可把中心移到 $A$ 中一点、半径放大两倍，定倍代价可吸收。$s$ 与 $R$ 可比时仅用总振幅。固定该新中心 $x$，考虑只在 $A\cap Q_s(x)$ 内改变给定图样。把 $f$ 中半径 $u$ 以内的所有变量换成预定常数，得到 $f_u$。则 $f-f_s$ 的绝对值至多为 $M_V(f)(s/R)^\delta/g_s$。对 $u=s,2s,4s,\ldots$ 到覆盖整个 $V$ 为止，$f_u-f_{2u}$ 只读 $Q_u(x)$ 以外，其绝对值至多为 $C M_V(f)(u/R)^\delta/g_u$。由[外向影响 (3)](corner.md)，两图样下这一项的条件平均之差至多
$$
          \frac{C M_V(f)}{g_u}(u/R)^\delta
                 (s/u)^\epsilon\, g_u/g_s
         =\frac{C M_V(f)}{g_s}(s/R)^\delta(s/u)^{\epsilon-\delta}.
$$
二幂求和有界，这就是 (4)。若只有普通体臂 $C g_u/g_s$，这里的严格余幂就会丢失。

若 $A,C_1\subset V$ 的各边均至少为 $c_0 R$，且相距至少 $c_0 R$，则对只读 $C_1$ 的 $f$ 还有
$$
  M_V(P_A f)\le C_{c_0} g_R \operatorname{osc} f,\qquad
  \operatorname{osc}(P_A f)\le \theta_{c_0}\operatorname{osc} f,
                          \qquad \theta_{c_0}<1 .                  \tag{5}
$$
第一项在小片改变时直接用 (3) 的远端取 $C_1$，大块改变时只用总振幅。第二项用[任意实场极端交叉比](../../box/posterior.md)的有限分块版。分成固定个相对间距足够大的小片逐片改值，$C_1$ 的条件律在任意两个 $A$ 图样下的密度比双向有常数上界，故总变差至多为严格小于一的常数。两式对调 $A,C_1$ 后同样成立。

## 底层估计

若当前 $V$ 的最长边站数 $R\le r$，在 $\sigma_S$ 上取投影 $\bar f=P_S f$。有
$$
                 \sup_{i\in S}\|\Delta_i\bar f\|_\infty
                                               \le C M_V(f).       \tag{6}
$$
用 (4) 的同一逐圈展开，起点 $s=1$。这次只改变单站 $i$，可给定其它任意稀疏站。其对 $Q_u(i)$ 外整份图样的总变差影响至多 $C g_u$，由极端赔率撤场、删去给定站后补图，并接线 $Q_u(i)$ 的内壁所得单点正臂上盖。故每一圈至多花 $C M_V(f)(u/R)^\delta$，求和即 (6)。未要求 $P_S f$ 保留 (4) 中的整块范数。

对 $H$ 递增，$C M_V(f)\sum_i\sigma_i\pm\bar f$ 由 (6) 都递增。用 FKG，再以[前缀稿](prefix.md)的记号写 $c_i=\operatorname{Cov}_\nu(\sigma_i,H)$，
$$
           |\operatorname{Cov}_\nu(f,H)|
                     \le C M_V(f)\sum_{i\in S} c_i .
$$
给定 $S\setminus\{i\}$，$\sigma_i$ 条件均值 $m_i$ 关于每一站 $j$ 的半差在 $[0,G(i,j)]$ 内。故 $\sum_{j\ne i}G(i,j)\sigma_j-m_i$ 递增。由全协方差及 FKG，
$$
                0\le c_i\le E_\nu\Delta_iH+
                                          \sum_{j\ne i}G(i,j)c_j .
$$
由 (1) 求和吸收，得到底层界
$$
             |\operatorname{Cov}_\nu(f,H)|\le C M_V(f)\,T.          \tag{7}
$$

一般 $H$ 的绝对梯度版可用 $\sigma_S$ 边际上的单站热浴 $P_i$，记 $N=|S|$，$P=N^{-1}\sum_i P_i$，非空时定义。若 $\|\Delta_i J\|_\infty\le L$，则 $\|\Delta_i P_jJ\|_\infty\le L(1+G(i,j))$ 于 $j\ne i$，$j=i$ 时为零。故 $P$ 将最大半差收缩因子至少为 $1/(2N)$，即新上盖为 $(1-1/(2N))L$。在
$$
   \operatorname{Cov}_\nu(\bar f,H)
       =\sum_{m\ge0}E_\nu[((I-P)P^m\bar f)H]
$$
中逐项取条件协方差，得到上界 $2\max_i\|\Delta_i\bar f\|_\infty\sum_i E_\nu|\Delta_iH|$。收敛由几何收缩给出。这也证得一般版的 (7)。

## 递归

当 $R>r$ 且 $R\ge 12$，沿一条最长边在两端各截下站数 $\lfloor R/3\rfloor$ 的长方盒 $A,C_1$。它们满足 (5)，删去其一后的子长方盒仍有最长边与最短边之比至多四。取 $A_0,A_1,\ldots$ 交替为 $A,C_1$，置 $f_0=f$、$f_{j+1}=P_{A_j}f_j$。由 (4)、(5)，
$$
                \sum_{j\ge0}M_V(f_j)\le C M_V(f),
                     \qquad\operatorname{osc} f_j\to0.             \tag{8}
$$
事实上第一步用 (4)，其后每步的范数由上一步总振幅乘 $C g_R$ 上盖，总振幅按固定因子衰减。反复作全协方差分解，
$$
 \operatorname{Cov}_\nu(f,H)=
      \sum_{j\ge0}E_\nu\big[\operatorname{Cov}_\nu
                                      (f_j,H\mid\sigma_{A_j})\big]. \tag{9}
$$
每个内层只剩 $V\setminus A_j$ 的一对读数，背景图允许多一组固定钉值。条件于该图样后底层的 $T$ 改为未给站的平均梯度总和，外平均后至多为原 $T$。这是因为被保留的单站半差仍在原来的两枚自旋值上计算。几何 (1) 对每个子集保持。因此每下行一层，(7) 所需常数至多按 (8) 乘固定因子。

$R<12$ 且 $R>r$ 时，可直接对 $S$ 的边际单站热浴做有界步数的收缩。若允许任意大实场，只需对每一站取该站外场偏好的符号，条件概率至少为 $(1+e^{12\beta_c})^{-1}$，即使给定所有其它站亦然。故枚举 $S$ 的一轮随机扫描有一致正概率重置到同一张表。便可在一般版 (7) 的级数中用振幅的几何衰减，单站半差由振幅上盖。这套常数仅依赖固定盒大小。

每三次切最长边，最长边站数至多乘 $3/4$，或已经进入上述有界情形。合并 (7)–(9) 得
$$
      |\operatorname{Cov}_\nu(f,H)|
           \le C (R/r)^\gamma M_V(f)\sum_{i\in S}E_\nu|\Delta_i H|.  \tag{10}
$$
最后以 $f=E_\nu[\sigma_y\mid\sigma_V]/G(o,y)$ 代入。由[外向影响 (4)](corner.md)和定倍比较，$M_V(f)\le C$。这给出 (2) 和一般版，原模型直接得到 (3)。

## 规则阵列

若 $N$ 站互距至少 $c_1 R/N^{1/3}$，则半径 $r$ 内的非对角二点行和至多
$$
                   C_{c_1}N q_R\,(r/R)^{3-2b}
$$
其中 $b<3/4$ 是滑动磁幂上端。按二幂壳作分离计数即可。把 $r$ 取为 $cR(1+Nq_R)^{-1/(3-2b)}$ 向下取整并至少取一，$c$ 充分小，得到
$$
             \boxed{\quad
                \ell(H)\le C_{c_1}(1+N q_R)^{C'} \sum_i E\Delta_i H .
                  \quad}                                          \tag{11}
$$
同样在二维正方形阵列上，把 $3$ 换成 $2$ 并取间距 $c_1 R/\sqrt N$ 就够，使用 $2b<2$。

对[热浴稿 (3)](heat.md)的两层读数，粗指标为上述规则阵列时，可以把其中的 $A_k$ 换为 $C(1+N q_{kR})^{C'}$。原格量 $A_k$ 在行和有界时常数可能更好。这一新上盖在任意大的读取强度下仍只有多项式损失。尚未把它改为[磁荷极值](../extremum.md)所问的固定倍率一致正下盖。
