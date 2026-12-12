# 实际磁场径向空间的初级特征标

假定同一实际磁切线有[额外 E](primary.md)。采用[球面柱](sphere.md)及 t16w [径向传递](../20261211-conformal-locality/radial/space.md)。令 $g\in O(3)$，$\eta=\pm1$，$u=e^{-t}$。$Z_\eta(t,g)$ 为[球面迹](mirror.md)。记
$$
                         B(u,g)=\det(1-u g).
$$
初级态指在该径向 Hilbert 空间内有确定 $D$ 能量、被三个特殊共形生成元同时杀掉的向量。每份不可约多重态以
$(\Delta,j,\chi,\varepsilon)$
标志，其中 $\Delta$ 为能量，$j$ 为非负整数自旋，$\chi=\pm1$ 为空间中心反演的本征值，$\varepsilon=\pm1$ 为磁翻号本征值。记其空间特征标为 $\chi_{j,\chi}(g)$，取 $\rho_\varepsilon(+)=1,\ \rho_\varepsilon(-)=\varepsilon$。则
$$
 \boxed{\begin{aligned}
        B(u,g) Z_\eta(t,g)
         &=B(u,g)\\
         &\quad+\sum_{\text{非真空初级多重态}}
          \rho_\varepsilon(\eta)\,u^\Delta
            \left(\chi_{j,\chi}(g)
                 -\mathbf 1_{\{j\ge1,\ \Delta=j+1\}}\,
                                     u\,\chi_{j-1,-\chi}(g)\right).
 \end{aligned}}
 \tag{1}
$$
求和包含重数，$t>0$ 绝对收敛。下文给出径向定义域及代数核查，无需预先假定初级态张成或只有某些指定的守恒流。

## 在有限能量空间上使用无穷小变换

在稠密域 $\mathcal D$ 取严格球内、避开原点的光滑紧支磁窗多项式的径向向量。平移生成元 $P_i$ 取沿 $e_i$ 的实导数，$K_i$ 取反演共轭的负平移导数，$M_{ij}$ 取将 $e_i$ 转到 $e_j$ 的生成元，$M_{ji}=-M_{ij}$。由[反射伴随论证](../20261211-conformal-locality/radial/primary.md#一个可闭性论证)，$P_i$、$K_i$ 互为形式伴随，$M_{ij}$ 反自伴于此域上的配对意义。这些算子与伸缩导数 $D$ 都保持 $\mathcal D$，只微分窗，不微分分离核。直接微分
$X(x)\mapsto\Omega_g(x)^{\Delta_\sigma}X(gx)$
及其乘积给
$$
 \begin{aligned}
    &[D,P_i]=P_i,\qquad [D,K_i]=-K_i,\qquad [P_i,P_j]=[K_i,K_j]=0,\\
    &[K_i,P_j]=2\delta_{ij}D+2M_{ij},\qquad
          [M_{ij},P_k]=\delta_{ik}P_j-\delta_{jk}P_i .
 \end{aligned}
 \tag{2}
$$
例如 $K_i$ 的点坐标微分为 $2x_i(x\cdot\partial+\Delta_\sigma)-|x|^2\partial_i$，对状态标签作平移求导得到所示混合交换子。小参数变换在紧支撑上均合法。

记 $E_\lambda$ 为 $D$ 的谱投影，缺失能量取零。由
$P_i e^{-tD}F=e^t e^{-tD}P_iF$
对 $F\in\mathcal D$ 成立，左配 $G\in\mathcal D$，作谱分解，得
$$
                  \langle K_i G,E_\lambda F\rangle
                        =\langle G,E_{\lambda+1}P_i F\rangle .
 \tag{3}
$$
事实上两边的指数级数绝对收敛，谱离散，依次比较最低指数即得，可能的负指数项在另一边没有时也必为零。因 $E_\lambda\mathcal D$ 等于整个有限维本征空间，(3) 唯一定义
$P_i E_\lambda F=E_{\lambda+1}P_i F$，
不依代表。$K_i$ 同理降一级，且二者在所有有限谱和上互为伴随。转动和 $D$ 保持各谱层。对导数的有限乘积可从右至左反复使用上述关系，故 (2) 在有限谱和上亦真。这避免把一般峰值向量先放进闭算子的定义域。

## 初级及唯一可能的短表示

在每一层取全部 $P_i$ 作用于前一层所得空间之正交补，正是初级空间。向下迭代有限步，任一态由初级态和互相可换的 $P_i$ 生成。两份相互正交的初级不可约多重态的所有后裔仍相互正交。将一侧的 $P_i$ 移给另一侧，用 (2) 向右移去所有 $K_i$ 即可。空间中心反演使 $P_i$ 变号，磁翻号与它对易。

固定一份初级 $V_j$。先在自由多项式空间 $\operatorname{Sym}(\mathbb C^3)\otimes V_j$ 上取 $P_i$ 为乘坐标，$K_i$ 由 (2) 逐个移至最右并令其杀掉初级。由于 $P_i$ 交换，交换相邻两枚时的差由 (2) 的 Jacobi 恒等式为零，故规则一致。映到实际后裔的核保持所有这些操作。一级的 Gram 矩阵是 $(2\Delta\delta_{ij}+2M_{ij})_{ij}$，在总自旋 $j'$ 上等于
$$
                     2\Delta+j'(j'+1)-j(j+1)-2 .
$$
这由向量与 $V_j$ 的旋转平方和展开得到，取 $-\sum_{i<j}M_{ij}^2$ 为角 Casimir。故 $j\ge1$ 必有 $\Delta\ge j+1$，且一级零空间只在取等时出现，为一份 $V_{j-1}$。标量中除单重常数态以外，$\Delta\ge\Delta_\sigma>1/2$，由[径向间隙](../20261211-conformal-locality/radial/space.md#传递与离散谱)。

在自由空间及其任一不变商中，
$$
                D(D-3)-\sum_{i<j}M_{ij}^2-\sum_i P_iK_i
$$
为常数 $\Delta(\Delta-3)+j(j+1)$，因以 (2) 直接展开它与 $P_i$ 对易，初级处取上述值。若核在 $n\ge1$ 级首次出现，自旋 $j'$ 的任一初始核代表在此商中也是初级，必须有
$$
                 n(2\Delta-3+n)+j'(j'+1)-j(j+1)=0 .
 \tag{4}
$$
当 $1\le n\le j$ 时 $j'\ge j-n$，左端至少 $2n(\Delta+n-j-2)$，仅 $n=1,\Delta=j+1,j'=j-1$ 可为零。$n>j\ge1$ 时即使 $j'=0$ 也严格正。$j=0$ 时，$n=1$ 必有 $j'=1$，$n\ge2$ 则用 $\Delta>1/2$，两处都严格正。

一级零子空间被 $K_i$ 杀掉，因 (2) 的一级 Gram 恰给它们在零级的所有分量。它生成的形式子模自身为自由多项式模，因为新最低态 $(\Delta+1,j-1)$ 严格超过相应下界，任何关系都会违反同一 (4)。先除去这份子模后，剩余核若再有最低级，仍违反 (4)。这同时排除了额外的高阶零关系。真空由平移不变性单独给一维。自由后裔的特征标因子是 $B(u,g)^{-1}$，由三个向量本征值的几何级数。一级消去的一份自旋降低一、空间反演号改变、磁号不变。于是得到 (1)，绝对收敛由[临界正时间迹类](sphere.md)及各实际初级均为实际态得到。
