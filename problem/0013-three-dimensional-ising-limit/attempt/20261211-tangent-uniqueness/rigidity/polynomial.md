# 任意固定次数的最高阶有号磁核下界

固定原三维最近邻临界零场自由态。令 $G$ 为二点矩阵，$g$ 为谱密度，$d_*k=(2\pi)^{-3}d^3k$。本页把[二次磁窗下界](quadratic.md)推广至每个固定次数。对 $m\ge2$，设 $B$ 为 $(\mathbb Z^3)^m$ 上有限支撑实对称核，写
$$
  P_B(\sigma)=\sum_{x=(x_1,\ldots,x_m)}B(x)\prod_{i=1}^m\sigma_{x_i},
  \qquad \mathfrak D=\bigcup_{i<j}\{x_i=x_j\}.
$$
令 $\|B\|_{G,m}^2=\langle B,G^{\otimes m}B\rangle$。采用[双侧严格滑动界](upper.md)及[原格接线臂](../core/wired.md)。

**定理。** 对任意次数严格低于 $m$ 的实自旋多项式 $Q$，均有
$$
      \boxed{\quad
      E|P_B-Q|^2\ \ge\
            c_m m!\inf_{a:\,\operatorname{supp}a\subset\mathfrak D}
                               \|B-a\|_{G,m}^2 .\quad}             \tag{1}
$$
右边 $a$ 取全部有限支撑核，常数 $c_m>0$ 可依赖 $m$。这项下界是高斯场 Wick $m$ 阶核在扣去所有碰撞位置张量后的剩余方差乘 $c_m$。对 $Q$ 也允许取所有低次多项式在 $L^2$ 的闭包。无限格上的 $Q$ 可读取任意远处的站。

证明的三个要点为单层 FK 独立赋号、多个最近距离的混合 Hardy 估计，以及在乘积空间中同时控制所有碰撞对角附近的截断费用。

有限图系数由 [check.py](check.py) 作有理数枚举。在本目录运行 `uv run python -B check.py`，核对本页的最高 Walsh 系数与不交簇概率比较，并核对[二次稿 (2)](quadratic.md)及[双域稿 (3)](pair.md)的常数。脚本不检验无限格推论。

## 最高次符号与直径

给定零场单层 FK 分簇，每枚簇有独立公平符号，记簇为 $C$。有限簇性由[单臂上盖](../core/wired.md)和[全尺度泡界](../higher/bootstrap.md)得到。若 $C_1,\ldots,C_m$ 互异，则 $P_B$ 在这 $m$ 枚符号的乘积方向上的系数为
$$
             m!\,B(C_1,\ldots,C_m)
          =m!\sum_{x_i\in C_i}B(x_1,\ldots,x_m).
$$
$Q$ 在该方向的系数为零。由这些符号乘积的正交性，改用有序簇组计数，
$$
    E|P_B-Q|^2\ge m!\,E\!\sum_{C_1,\ldots,C_m\ \mathrm{互异}}
                                    B(C_1,\ldots,C_m)^2.             \tag{2}
$$
实际上，任意 $m$ 个两两不交的确定有限连通集同时成为完整 FK 簇的概率，都至少为各自成为完整簇的概率乘积。先看有限图。用公平独立自旋先验的配分 $Z_T$，一枚确定站集 $C$ 恰好成簇的概率写成
$$
       w(C)\,\exp\left(-\sum_{e\in\partial_E C}J_e\right)
                              \frac{Z_{T-C}}{Z_T} .
$$
这里 $w(C)$ 为内部自旋和内部 FK 键连通的未归一权，$\partial_E C$ 为所有出边。跨界闭键连同原自旋作用的权为 $e^{-J_e}$，不依赖两端符号。多枚不交簇联合时，各内部因子相乘，跨簇闭键只计一次，因而闭键因子至少为各自的乘积。补图的配分比按逐簇删除分解，每次在较小宿主上的删除比只会增大，由[子列稿的配分比单调性][ratio]。最后耗尽。特别地 (2) 的右边可以直接用各自独立试验抽到的簇替换，只保留两两不交的项，系数仍为 $m!$。

以下固定足够大的 $A$，只留两两满足
$$
       C_i\cap C_j=\varnothing,\qquad
       \operatorname{dist}(C_i,C_j)\ge
                            A\max(\operatorname{diam}C_i,\operatorname{diam}C_j)
                        \quad(i\ne j)                              \tag{3}
$$
的独立簇组。这一额外的距离要求用于下面构造对偶窗。

沿用[小分歧簇稿](coercive.md#按簇直径分带)的尺度 $s_j=D^j$、分带 $j\ge0$ 和核 $K_j$，改用单层 FK。令
$$
 K_j(x)=\Pr(0,x\text{ 同在第 }j\text{ 带的一枚簇}),
 \qquad \mu_j=\sum_x K_j(x),\qquad P_j=K_j/\mu_j .
$$
第零带只有单点，$P_0=I$。同样有 $\mu_j\asymp\chi_{s_j}$。确实，原点簇在 $Q_r$ 内的质量的期望为 $\chi_r$，三阶矩至多 $C r^3\chi_r^2$，直径超过 $s$ 的概率至多 $C\sqrt{q_s}$。逐字使用该稿 (6) 的证明即可。

## 用最近距离分配 Hardy 权

写 $\chi_r=\sum_{|x|\le r}G(x)$，$b(r)=1/\chi_{1\vee r}$，以最大范数计距。对 $S\subset\{1,\ldots,m\}$，写
$$
   \mathcal E_S(v)=\int |\widehat v(k_1,\ldots,k_m)|^2
                    \prod_{i\in S}\frac1{g(k_i)}
                    \prod_{i=1}^m d_*k_i,\qquad
   \mathcal E_m=\mathcal E_{\{1,\ldots,m\}} .
$$
令 $d_i(x)=1\vee\min_{j\ne i}|x_i-x_j|$。若 $v$ 在 $S$ 内任意两坐标重合时为零，则
$$
                \sum_x |v(x)|^2\prod_{i\in S} b(d_i(x))
                               \le C_m\mathcal E_S(v).              \tag{4}
$$
允许 $S$ 外的坐标不受任何限制，并可在计算中先固定它们。

每个 $i\in S$ 指向其余坐标中距它最近的一个，平手取标签最小者。没有长度大于二的有向圈，因为沿圈距离只能非增，故都相等。若圈长大于二，在圈内最小标签的后继处，平手规则迫使它回指这个最小标签。按有限多种指向图分类，固定图后将右向边各自的距离权保留，丢掉该指向图的区域限制。每个没有入边的 $i\in S$ 只在自己的一个权中出现，固定其它坐标，用[单点 Hardy 界](coercive.md#逆能量和-hardy-界)消去它。余维三时这一步不需零值。按同稿 (4) 用差分表示新得的单变量能量，对其它坐标的零值限制仍成立。依次做至只余二环，每个二环使用[二变量碰撞 Hardy 界](quadratic.md#对偶与混合-hardy-估计)，所需的零值恰是已保留的限制。最终是各独立变量的能量乘积，得到 (4)。

## 同时截断所有接近的坐标

以下截断中使用欧氏模长以便光滑求导，固定倍径比较保证与其它距离约定相容。取光滑非减 $\xi$，在 $[0,1]$ 为零，在 $[2,\infty)$ 为一。对 $i=1,\ldots,m$ 置
$$
 \eta_{i,r}(x)=\prod_{j\ne i}\xi(|x_i-x_j|/r),\qquad
 \phi_{\mathbf l}(x)=\prod_i(\eta_{i,r_i/2}-\eta_{i,r_i}),
          \qquad r_i=2^{l_i},\quad l_i\ge0 .
$$
写 $v_{\mathbf l}=\phi_{\mathbf l}v$。若 $v|_{\mathfrak D}=0$，则 $\sum_{\mathbf l}v_{\mathbf l}=v$。各份支撑上 $d_i(x)\asymp r_i$。下面证明
$$
   \sum_{\mathbf l}\sum_S
        \left(\prod_{i\notin S} b(r_i)\right)
                      \mathcal E_S(v_{\mathbf l})\le C_m\mathcal E_m(v).
                                                                         \tag{5}
$$

仍令 $J(h)=\sum_{s=2^j\ge1,\ |h|\le s}b(s)s^{-3}$。以 $\Delta_E$ 表示在 $E$ 的每个坐标各作一次位移为 $h_i$ 的前差分，$h_B$ 表示只移动 $B$ 的位移向量。要用的截断估计为，对任意不交标签集 $E,T$，
$$
 \sum_{h_E}\prod_{i\in E}J(h_i)\sum_{\mathbf l}
       |\Delta_E\phi_{\mathbf l}(x)|^2\prod_{j\in T}b(r_j)
                        \le C_m\prod_{j\in E\cup T} b(d_j(x)).       \tag{6}
$$

先看固定 $\mathbf l$。若 $|h_i|\le c r_i$，将该差分写成一阶方向导数的积分。对其余差分用端点展开。混合导数在有贡献之处每次对第 $i$ 个变量求导的费用至多 $C_m/r_i$。确实，若求导落在第 $j$ 个因子的 $i,j$ 距离项，便有 $|x_i-x_j|\lesssim r_j$，而所有有贡献的因子又要求 $d_i(x)\asymp r_i$，故 $r_i\lesssim r_j$。每个因子连同各阶导数的支撑都在对应闭带内。若中间点落在所有相应闭带内，把小位移撤回，其两两距离仍可比，因为每个距离至少为该对两个半径最大值的固定倍数。取 $c$ 足够小，由此
$$
 |\Delta_E\phi_{\mathbf l}(x)|\le
      C_m\sum_{B\subset E}\mathbf1_{\{d_i(x+h_B)\asymp r_i\ \forall i\}}
                    \prod_{i\in E}\min(1,|h_i|/r_i).                \tag{7}
$$
端点展开中 $|h_i|>cr_i$ 而小于 $r_i$ 的部分将 $1/c$ 并入常数。对固定 $B$ 和所有位移，指标中的 $\mathbf l$ 仅有有界多种。故平方求和后可用 $d_i(x+h_B)$ 替换右边各半径。

为对位移求和，固定 $B$ 后重新按原距离划分，令 $L=\{i\in E:|h_i|>c\,d_i(x)\}$。先固定 $L$ 内的大位移，记
$$
     e_j=\min\left(d_j(x),
           \min_{i\in L}\{1\vee|x_j-x_i-h_i|\}\right)
                       \quad(j\in(E\setminus L)\cup T).
$$
$L$ 为空时内层最小值为无穷。$T$ 中的标签不动，端点权至多 $C b(e_j)$。对 $j\in E\setminus L$，若 $|h_j|\ge e_j/4$，(7) 的第 $j$ 个因子可用 $4\min(1,|h_j|/e_j)$ 控制。否则 $d_j(x+h_B)\gtrsim e_j$，因为其他小位移最多只改变原距离的固定小比例。大位移若未在 $B$ 中出现，保留原位置即可。故所有小位移可独立求和，按
$$
                 \sum_h J(h)\min(1,|h|/e)^2\lesssim b(e)
$$
的界，每个小位移只付 $C b(e_j)$。

剩下的是大位移把某些距离显著缩小的费用。对 $j\in(E\setminus L)\cup T$，
$$
    b(e_j)\le C b(d_j)+
        \sum_{i\in L}
          \mathbf1_{\{1\vee|x_j-x_i-h_i|<d_j/4\}}\,
                                        b(|x_j-x_i-h_i|).
$$
这里 $d_j=d_j(x)$。所有能接受第二项的球 $Q_{d_j/4}(x_j)$ 两两不交，因为此时 $d_j>4$，且两中心间距至少为这两个原距离的最大值。展开乘积时，每个大位移至多被一个小球使用。若 $i\in L$ 被分给 $j$，记 $r=|x_i-x_j|\ge\max(d_i,d_j)$，则
$$
  \sum_{|x_i+h-x_j|<d_j/4}J(h)b(|x_i+h-x_j|)
       \lesssim \frac{b(r)}{r^3} d_j^3 b(d_j)
       \lesssim b(d_i)b(d_j).
$$
第一步用 $|h|\asymp r$ 及 $p_+<3$。未分配的大位移直接付 $\sum_{|h|>cd_i}J(h)\lesssim b(d_i)$。这证明 (6)。

现对 (5) 的每个 $S$ 用差分能量等价式。在乘积差分中，设 $E\subset S$ 的差分落在截断上，$W=S\setminus E$ 的差分落在 $v$ 上，$T$ 为 $S$ 的补集。相应乘积为
$$
                   (\Delta_E\phi_{\mathbf l})(x+h_W)\,\Delta_W v(x).
$$
先对 $\mathbf l,h_E$ 求和，由 (6) 只需支付 $E\cup T$ 的最近距离权，在 $x+h_W$ 处取值。固定 $W$ 的位置和位移，$\Delta_W v$ 仍在 $E\cup T$ 内任意两个坐标碰撞时为零。因此可用 (4)，最近距离中的外部位置用已移到的 $W$ 坐标。最后对 $W$ 的位置与位移求和，正好由完整乘积能量上盖。有限项相加得到 (5)。

## 独立簇的对偶估计

对每个 $r_i$，选最大 $J_i\ge1$ 使 $s_{J_i}\le c_A r_i$，无此项则取 $J_i=0$。定义
$$
   W_{l_i,j}=
   \begin{cases}
       P_{<j}(I-P_{j+1}),&j<J_i,\\
       P_{<j},&j=J_i ,
   \end{cases}
    \qquad P_{<j}=P_0\cdots P_{j-1}.
$$
令 $w_{\mathbf j}=\sum_{\mathbf l}(\bigotimes_i W_{l_i,j_i})v_{\mathbf l}$，只求各 $j_i\le J_i$ 的项。则
$$
 v=\sum_{\mathbf j}\left(\bigotimes_i P_{j_i}\right)w_{\mathbf j},
 \qquad
   \sum_{\mathbf j}\frac{\|w_{\mathbf j}\|_2^2}{\prod_i\mu_{j_i}}
                             \lesssim_m\mathcal E_m(v).             \tag{8}
$$
第一式逐变量望远镜，第二式把[单变量乘子上盖](quadratic.md#使用两份紧支卷积)相乘再用 (5)。每个变量支撑扩张至多 $2c_A r_i$（当 $J_i=0$ 时不扩张），所以 $d_i$ 的固定倍径比较仍保留，给出对 $\mathbf l$ 的有限重叠性。取 $c_A$ 足够小，凡第 $j_i$ 带的簇组在 $w_{\mathbf j}$ 上的总和非零，必满足 (3)。

对 $\langle B,v\rangle$ 代入 (8)，按独立簇的定义，每项为
$$
       (\prod_i\mu_{j_i})^{-1} E_\otimes
          \sum_{C_i\text{ 第 }j_i\text{ 带}}
                 B(C_1,\ldots,C_m)w_{\mathbf j}(C_1,\ldots,C_m).
$$
Cauchy 的第一因子平方至多 $C_m E|P_B-Q|^2/m!$，由 (2) 后的不交簇比较。第二因子平方至多为 (8) 的费用，因为张量积概率卷积为收缩。因此
$$
             |\langle B,v\rangle|^2\le
                 C_m \mathcal E_m(v)\,E|P_B-Q|^2/m!
                           \qquad(v|_{\mathfrak D}=0).
$$
与[二次稿 (4)](quadratic.md#对偶与混合-hardy-估计)相同，有限支撑零迹核在乘积逆能量中的对偶恰为扣除全部碰撞支撑核的范数。逐点取值连续，逐变量的伸缩截断一致有界，因而该稠密性证明无需改变。由此得到 (1)。

## 连续场中的不同次数

取任一实际场切线 $X$，谱为 $s$。取实对称 $B\in C_c^\infty((\mathbb R^3)^m)$，以 $P_B(X)=X^{\otimes m}(B)$ 表示测试。设 $\mathcal P_{<m}$ 为所有次数严格低于 $m$ 的磁窗多项式的 $L^2$ 闭包。对每个实光滑紧支且避开全部碰撞的 $v$，
$$
 \operatorname{dist}_{L^2}(P_B(X),\mathcal P_{<m})^2
 \ \ge\
       c_m m!\,\frac{|\int B v|^2}
           {\displaystyle\int|\widehat v(k_1,\ldots,k_m)|^2
                   \prod_i\frac{d_*k_i}{s(k_i)}} .                  \tag{9}
$$
使用 $X_R=(R^3\chi_R)^{-1/2} M_R$ 规范，格上权分别取 $B(x/R)/(R^3\chi_R)^{m/2}$ 与 $(\chi_R/R^3)^{m/2}v(x/R)$，由[逆能量收敛][energy]的乘积版本与场矩收敛即得。光滑紧支核可先作有限个张量积之和逼近，Wick 控制全部固定阶误差。对低次多项式逐个取极限后再取其闭包即可。

特别地，若 $B$ 非零，可在其不为零且避开碰撞的区域取测试，故 $P_B(X)$ 与一切低次观测的闭包有严格正距离。这比单独要求一组有限维投影没有多项式恒等式多出了对**全部**低阶磁场资料的统一比较。

[energy]: ../../20261211-critical-magnetic-path/paper/energy.tex
[ratio]: ../../20261211-critical-magnetic-path/paper/reflection.tex
