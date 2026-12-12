# 真面预测的链式法则与二次变差

**ising-c4-05，条件证明。** 用[法向通量的正性](normal.md)、[平方标定](square.md)与[随机测度](measure.md)及其输入。$u_J=E[J\mid\xi]$，$J$ 表任意有界正高度紧支读数。$L_f=-\mathcal R_3(f)$，$L_1=A$，记
$$
                    M_f(F,G)=\int f\,dM^{F,G}.
$$
$M_1$ 表整面总量，不是某一平面点的密度。

**结论。** 任取 $u=(u_{G_1},\ldots,u_{G_n})$ 及在其值域的一个闭长方体邻域上 $C^1$ 的实函数 $\psi$，对光滑紧支面权 $f$ 或 $f=1$ 有
$$
 \boxed{\quad
       E[\psi(u)L_f u_F]=
              E\sum_j\partial_j\psi(u)M_f(F,G_j) .
       \quad}                                                      \tag{1}
$$
当 $\psi$ 为 $C^2$ 时，$\psi(u)\in\operatorname{Dom}A$，且
$$
 \boxed{\quad
 A\psi(u)=\sum_j\partial_j\psi(u)A u_{G_j}
                    -\sum_{i,j}\partial_{ij}\psi(u)M_1(G_i,G_j).
       \quad}                                                      \tag{2}
$$
因此 $M_1$ 是真实面半群的平方场算子，采用非负生成元号。若 $\xi_t$ 为平稳面过程，$u_F(\xi_t)$ 有连续版本，
$$
       N_t^F=u_F(\xi_t)-u_F(\xi_0)
                         +\int_0^t Au_F(\xi_s)\,ds
$$
为连续平方可积鞅，且
$$
       \boxed{\quad
          [N^F,N^G]_t=2\int_0^t M_1(F,G)(\xi_s)\,ds .
        \quad}                                                     \tag{3}
$$
该结论只对预测及其指定函数断言，不假设原始面磁场在型域内。

## 与支撑外的面读数相乘

先证对任意有界面函数 $b$，若它只读取到 $\operatorname{supp}f$ 有正距的区域，则
$$
       E[b u_G L_f u_F]= E[b M_f(F,G)].                              \tag{4}
$$
支持区域可先取去掉有限个闭方片的平面，通过缩小未读邻域覆盖一般情形。局部证明时令 $B$ 以 $y$ 为心、半宽 $r$，取 $f\ge0$ 支在 $B$，取 $r$ 远小于上述正距。使用[平方标定稿 (3)–(7)](square.md)的几何，$L$ 的宏观半径另取到远小于该正距。取 $H=A_1^y$。在格上将 (4) 中的 $b$ 记为 $W$，以免与重权因子混淆。该稿 (3) 中把 $K_{FG}$ 乘 $W$，把 $N_FN_G$ 也乘 $W$，但保留 $E K_{LL}$ 不变，误差乘 $\|W\|_\infty$。这是同一份重权混合，因为 $W$ 只读外端底面。同样在该稿 (6) 的分子插入 $W$，分母不变。传到连续式 (3)、(5) 的位移读数中，$W$ 仍只读不动的 $D_0$，故先传递有界连续面柱函数，再由等上界逼近得到
$$
 E[b u_G L_f u_F]=
     E_f(H,H)\bigg[\frac{E[b V_r^{F,G}(y)]}{e_0(A_1,A_1)}
                                   + O(\|b\|_\infty r^\eta)\bigg].    \tag{5}
$$
$V_r$ 沿用[随机测度稿](measure.md)的记号。近端 $V_r$ 以 $d(r)$ 而非新的单位标定。误差在固定紧集和固定正距余量下对 $y$ 一致。

由 (5) 和 $E|V_r^{F,G}(y)|\lesssim1$，左边关于 $f$ 是绝对值受常数倍面积支配的分布，可记其有界密度为 $q_b(y)$。具体可先在各个小片内用 $e_z(H,H)$ 的一致有界性，再用非负光滑分割求和。固定 $r$ 后在每个 $y$ 以趋点权测 (5)，得几乎处处 $q_b(y)=E[b V_r^{F,G}(y)]+O(\|b\|_\infty r^\eta)$。沿可数二幂 $r$ 取极限，按[随机测度 (1)](measure.md)即证 (4)。

## 平移各片中的预测函数

仍取 $f\ge0$ 支在一枚半宽 $r$ 小方片 $B$。令 $w_j=E[G_j\mid X_{P\setminus 2B}]$。在[法向稿 (3)–(5)](normal.md)的格上位移试验中，令 $v_j=E[G_j\mid\xi_D]$。在每一张给定外表下，对各内片的**全部图样**，
$$
                     |v_j-w_j|\le C r^\alpha .                    \tag{6}
$$
因为与 $G_j$ 的支撑有固定正距，给定外表后再用[任意共同场相对表](../../20261211-tangent-uniqueness/box/posterior.md)比较 $2B$ 与该支撑。给出全体 $2B$ 时同样成立，所以传到连续场亦有 $|u_{G_j}-w_j|\le C r^\alpha$。

取一枚正参考磁窗 $H$，在同一宏观方片内选择同一个，按[法向稿 (7)–(8)](normal.md)有 $|\nabla_i v_j|\le C\nabla_i v_H$，其中 $v_H=E[H\mid\xi_D]$。故
$$
       \left|\nabla_i\left[\psi(v)-\sum_j\partial_j\psi(w)v_j\right]\right|
                      \le C\omega(C r^\alpha)\nabla_i v_H ,
$$
$\omega$ 为 $\nabla\psi$ 在长方体上的一致连续模。将指定片升高，给定整面后，余处输入不动。由法向稿 (9) 的两次 FKG，此余量与 $F$ 作条件协方差时绝对值至多 $C\omega(Cr^\alpha)K_{HH}$。对升高、降低的差以及非负权取[法向稿 (3)、(5)](normal.md)的极限，得到
$$
  \left|E[\psi(u)L_f u_F]-\sum_j E[\partial_j\psi(w) u_{G_j}L_f u_F]\right|
                   \le C\omega(Cr^\alpha) E_f(H,H).
$$
格上先对有界连续柱函数做，$w,v$ 的收敛使用片迹强收敛。一般 $F,G_j$ 用固定支撑稍扩大的等上界柱函数二阶逼近，$L_f u_F$ 的收敛见法向稿末节，故此步可以先不涉及随机测度。

第二项用 (4)，再用 (6) 将 $w$ 换为 $u$，误差按正半定性支付至多 $C\omega(Cr^\alpha)(E_f(F,F)+\sum_j E_f(G_j,G_j))$。对固定紧支 $f$ 用非负光滑分割拆成半宽 $r$ 的各片，参考窗仅需有限个。求和再送 $r\downarrow0$ 即得 (1)。有号 $f$ 取两非负权之差。取趋一的截断时，左端由[通量稿 (1)、(3)–(5)](../../20261211-conformal-locality/choice/comparison/flux.md)的远环和收敛到常权，右端由 (2) 型均值公式 [随机测度稿](measure.md) 及正半定性控制。

## 从真空配对到生成元域

$M_1(F,G)$ 属于二阶空间。确实，取半径 $R\gg1$ 的二幂环带，$M^F$ 的环带质量一次范数为 $O_F(R^{-4})$，由[平方标定稿 (8)](square.md)及 (2) 的均值公式。八次范数至多 $C_F R^2$，逐单位格用[随机测度稿 (5)](measure.md)，其常数只依赖读数高度余量和上确界。两者插值给二次范数 $O_F(R^{-4/7})$，可按二幂求和。交叉项由极化。

在 (1) 中取 $f=1$。将 $\partial_j\psi(u)u_F$ 作为测试与 $A u_{G_j}$ 配对，再对 $j$ 求和，给出
$$
  E[\psi(u) A u_F]
       = E\bigg[u_F\bigg(\sum_j\partial_j\psi(u) Au_{G_j}
                       -\sum_{i,j}\partial_{ij}\psi(u)M_1(G_i,G_j)\bigg)\bigg].
$$
右侧括号属二阶空间。$u_F$ 的域为 $A$ 的算子核，因为含 $e^{-bA}v$，$v$ 为有界紧支面柱函数，先固定 $b>0$ 作二阶稠密逼近，$Ae^{-bA}$ 有界，随后可在 $A$ 的图范数送 $b\downarrow0$。故 (2) 由自伴性成立。

## 过程

按[单面 Markov 性及半群](../../20261211-tangent-uniqueness/fk/sharp.md)，$N_t^F$ 的鞅性由
$e^{-tA}u_F-u_F=-\int_0^t e^{-sA}A u_F\,ds$ 给出。对 $v,w\in\operatorname{Dom} A$，
$$
   |\langle v,(e^{-tA}-I+tA)w\rangle|
                   \le (t^2/2)\|Av\|_2\|Aw\|_2 .
$$
令 $U=u_F$。对 $E[(U(\xi_t)-U(\xi_0))^4]$ 展开，用 (2) 对 $U,U^2,U^3,U^4$，常数项与一次项消去，故四阶矩为 $O_F(t^2)$。由平稳性和 Kolmogorov 判据得到连续版本。漂移积分在有限时间绝对收敛，因而鞅也连续。对 $u_Fu_G$ 用 (2) 及 Markov 性得到相同的鞅分解，再用连续半鞅乘积公式比较有限变差项即证 (3)。

本页没有从一次微分律推出伸缩导数 $D$ 的可闭性。$L_f$ 是法向算子，$D$ 使用切向算子。
