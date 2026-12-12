# 外探针的倒根位移与表面积

ising-01 · Lacia。候选。先在任意零场有限二体铁磁图上取非负虚角 $v$，$M(tv)=E e^{itX(v)}>0$ 于 $0\le t\le1$。另取非负探针 $f$，无须互离。记
$$
 q_f=-D_f\log M(v),\qquad
 \Phi(T)=\arg E e^{iX(v)+T X(f)} \quad(T\ge0)
$$
为从零连续提升的相位。记 $e_j,c_j$ 分别为 $M(t f)$ 与 $M(v+t f)$ **正实零点的倒数**，按非增排列，重复计数，补零。第二张表一般不对称。有限支撑在无限自由态可用自由耗尽。单位与全篇 $X(f)=\sum f_i\sigma_i$ 一致。

## 位移总量

存在紧支非负测度 $\xi$，除原点外密度如下。$x>0$ 时是加角后大于 $x$ 的正倒根个数减原来的个数，$x<0$ 时是原来小于 $x$ 的负倒根个数减加角后的个数。则
$$
 \boxed{\quad \int d\xi=q_f,\qquad
          \int\frac{T\,d\xi(x)}{1+T^2x^2}=\Phi(T).\quad}           \tag{1}
$$
若 $\Phi$ 在正半轴有界，则零点处也没有原子。设 $u>0$，$N\ge1$ 且 $\Phi(1/u)\le N$，$n_e(u)=\#\{j:e_j>u\}$。有
$$
 \begin{split}
     \#\{j:c_j>u\}&\le n_e(u/2)+4N,\\
     \left|q_f-\sum_{j=1}^k c_j\right|
       &\le (2N+k)u+\sum_j(e_j-u)_+
       \qquad(k\ge n_e(u/2)+4N).                                  \tag{2}
 \end{split}
$$

取[两窗稿 (4)](block.md#二元实稳定近似)的稳定近似，窗顺序为 $v,f$。在第一窗强度一处，$\|D\|<1$ 对所有充分靠后的近似成立。Schur 补给出
$$
 \frac{P(1,t)}{P(1,0)}=\det(I-t C),\qquad C=E+B,\qquad
             B=Q^*(I-D)^{-1}Q\succeq0 .
$$
未加角的 $E$ 谱正负成对。把 $E,C$ 全谱按实数大小同排，每对从旧点到新点的闭区间上取 Lebesgue 测度，相加即为近似的 $\xi$。矩阵序保证全为向右的位移。总长为 $\operatorname{tr}B=-\partial_t\log P(1,0)$，$\partial_t$ 指第二窗导数。在 $t=-iT$ 处沿区间积分 $\arctan(Tx)$ 的导数即得第二式。

总长收敛且支撑由 $\|E\|+\operatorname{tr} B$ 控制。取弱极限，离零紧集上的密度由 Hurwitz 和根计数给出。极限总量再决定可能的零原子。由[无零管 (1)][phase]可传相位。此论证同样适用于在复紧集收敛且首根前的两窗极限。现在 $\xi([-u,u])\le 2u\Phi(1/u)$，故在 $(u/2,u)$ 用密度下盖得到计数式。$(-\infty,-u)$ 的位移量至多 $\sum(e_j-u)_+$，$(u,\infty)$ 上恰为 $\sum(c_j-u)_+-\sum(e_j-u)_+$。补回前 $k$ 个截断掉的部分即得 (2)。

## 矩阵读法

在稳定多项式层，$b_j$ 表示 $B$ 的本征值非增表，$\Phi_P$ 为多项式提升相位，$s_j(E)$ 表示奇异值。则
$$
 \begin{split}
 \left|\sum_{j\le k}(c_j-b_j)\right|&\le\sum_{j\le k}s_j(E),\\
 \sum_j\min(1,T b_j)&\le C_0\big[\Phi_P(T)+
                            \#\{j:T s_j(E)>1/2\}\big].             \tag{3}
 \end{split}
$$
此节的 $c_j$ 取近似多项式正倒根。首式将至多 $k$ 维投影的迹取上确界。次式把 $TE$ 中模超过 $1/2$ 的谱截成零，所余为 $A$。两份反正切迹之差的总误差至多 $2\pi$ 乘去掉的秩，由秩交错和反正切总变差得。记 $V=TB$，则
$$
 \frac{d}{ds}\operatorname{tr}\arctan(A+sV)
   =\operatorname{tr}V[I+(A+sV)^2]^{-1}
   \ge \tfrac12\operatorname{tr}V[I+s^2 V^2]^{-1}.
$$
最后用 $(A+sV)^2\preceq2A^2+2s^2V^2$。从零积到一即可。矩阵表示可能不唯一，式 (1)、(2) 只用实际根。

## 无源壁内的体平均

从此取三维最近邻、单位耦合、精确临界、零场、无限体积自由原格。$g_R^2=G(0,\lfloor R\rfloor e_1)$，$g_R/g_s\lesssim (s/R)^\alpha$，$\alpha>1/2$，依[严格上界][upper]和[平方泡][bootstrap]。取支于 $Q_R$ 的任意 $0\le f_j\le C_* R^{-3}$。则
$$
    n_e(u)\le C(g_R/u)^{4/3},\qquad
    \sum_j(e_j-u)_+\le Cg_R^{4/3}u^{-1/3}.                          \tag{4}
$$
确实 $\log M(-iTf)\le C(g_R T)^{4/3}$。当 $Tg_R\le1$ 用二次上盖即可。其余用 GKS 以常数强度 $C_* T R^{-3}$ 全空间实场上盖各站，再由[等温线 (1)][real]积分，使用 $b_R\asymp 1/(R^3g_R)$、$w_R\lesssim1$。由成对根乘积，每个 $e_j>u$ 给 $\log M(-if/u)$ 至少 $\log2$，得第一式。积分给第二式。

若 $\sup_T\Phi(T)\le N$，$N\ge1$，在 (2) 取 $u=g_R N^{-3/4}$，得到只需前 $k=\lceil C_1 N\rceil$ 枚的估计
$$
 \boxed{\qquad \left|q_f-\sum_{j\le k}c_j\right|
                    \le C_2 g_R N^{1/4}.\qquad}                    \tag{5}
$$
$C_1$ 可取任意足够大常数，$C_2$ 允许依赖 $C_1,C_*$。也可只检验 $T=N^{3/4}/g_R$ 处的相位。

设 $v$ 在 $Q_{3R}$ 内为零，某 $1\le s\le R$ 上
$$
             \sup_{j\in\partial Q_{2R}} q_j(v)\le C_*g_s .
$$
则可取 $N=C(R/s)^2$。由[实增量 (2)][phase]，$\Phi(T)$ 至多为加上全正壁后的相位。给壁后最近邻性使内实场不再影响外虚角的相位，这一等号按从零的连续提升读取。以 $\lfloor\epsilon s\rfloor$ 小盒盖壁，中心在壁上，取 $\epsilon$ 足够小使 $d g_{\lfloor\epsilon s\rfloor}> C_*g_s$。由 09 [启动 (1)、(4)][start]，各盒全正相位至多 $1/32$ 且总相位有至多两倍的求和上盖。小半径不足一时改逐站用相位 $\arctan q_j<\pi/2$。得到
$$
 \boxed{\quad k\asymp (R/s)^2,\qquad
     \left|q_f-\sum_{j\le k}c_j\right|
      \lesssim g_R(R/s)^{1/2}
      \lesssim g_s(s/R)^{\alpha-1/2} .\quad}                        \tag{6}
$$
固定同一个 $k$ 对全部上述子探针有效。若体平均 $q_f\gtrsim g_s$ 且 $R/s\to\infty$，真空前 $k$ 枚之和按 (4) 只有 $o(g_s)$，加角后前 $k$ 枚已读出平均的相对主项。没有推出其中有一枚达到 $g_s$，也没有排除[内向稿 (7)](inward.md)的单极仿射态。

[phase]: ../../20261211-ising-c4-09/tube.md
[start]: ../../20261211-ising-c4-09/rank/start.md
[upper]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[bootstrap]: ../../20261211-tangent-uniqueness/higher/bootstrap.md
[real]: ../../20261211-tangent-uniqueness/field/positive-field.md
