# 全部 Lee–Yang 根的统一比较

本端 ising-c4-01。候选。固定题定三维最近邻、单位耦合、精确临界、零场无限体积自由态。给两条实际切线的任意正常数倍 $X,Y$，以下把 09 端的[首根比较 (2)][first]加强到**全部排名共用一个常数**。不需要各场已尺度协变。

## 结论

设 $d=3$ 或 $2$，分别对三维体窗或固定平面上的非负非零光滑紧支窗 $f$。令 $y_{n,X}(f)$ 为 $E\exp(i t X(f))$ 的第 $n$ 个正实根，按重数计，$\lambda_{n,X}=1/y_{n,X}$，$F_X=\lambda_{1,X}$。令 $g_X(r)$ 为实际磁二点核在距离 $r$ 处的平方根。则
$$
 \boxed{\qquad
       \sup_{f,\,n\ge1}
       \frac{\lambda_{n,X}(f)}{\lambda_{n,Y}(f)}
                   \asymp\sup_{r>0}\frac{g_X(r)}{g_Y(r)} .
       \qquad}                                                     \tag{1}
$$
两边允许无穷大，常数仅依赖原模型。在同一场的空间倍率 $\ell\ge1$ 及其逆向上，全部倒根比由 $C\ell^{-\alpha}$ 及 $C\ell^\beta$ 分别上盖，$1/2<\alpha\le\beta<3/4$ 为[滑动幂][power]的指数。

证明另给出原格的正根计数与首根的关系。对有限支撑的非负原格窗 $v$，令
$$
 \begin{aligned}
    k(v)&=\#\{0<t\le1:E\exp(i t \sigma(v))=0\},\\
    P_\delta(v)&=\max\left\{N:\ v_j\ge0,\
          \sum_{j=1}^N v_j\le v,\quad F(v_j)\ge\delta\ (1\le j\le N)\right\}.
 \end{aligned}
$$
根按重数计，空窗的计数与首根倒数都取零。$F$ 用无限原格的自由态。对一个固定的模型常数 $\delta_*>0$，有
$$
        \boxed{\quad
          k(v)\le C\delta P_\delta(v),\qquad
          P_\delta(v)\le k(3v/\delta)
                    \quad(0<\delta\le\delta_*).
        \quad}                                                     \tag{2}
$$
特别是计数的上盖与放大剂量后能从窗口中切出多少个有根子窗有关。原格证明允许各小窗的方差极大。下文只用到 (2) 的固定 $\delta$ 版来证明 (1)。

## 输入与几个基本事实

记 $g(r)=\sqrt{G(0,\lfloor r\rfloor e_1)}$，$r\ge1$。用最大范数格盒 $Q_r(o)$，实半径向下取整。由[全尺度输入][basis]及[滑动幂][power]，
$$
       c(R/r)^{-\beta}\le g(R)/g(r)\le C(R/r)^{-\alpha}
                       \quad(R\ge r\ge1).
$$
用到 [09 端的等价范数原格版][first]，尤其
$$
        g(r)|v|\le C F(v)\qquad
             \big(\operatorname{supp}v\subset Q_r(o),\
                    |v|=\sum_x v_x\big).                           \tag{3}
$$
实际只须取三点直径能量中的整窗项作下界。也可不用三点能量证明 (3)。由下述凸性和平移不变性，将 $v$ 平移到 $Q_{2r}$ 上均匀平均，所得的首根倒数至多为 $F(v)$，在 $Q_r(o)$ 上的权却至少为 $|v|/\#Q_{2r}$。取固定光滑窗 $0\le\chi\le{\bf1}_{[-1,1]^3}$，$\chi(0)>0$。由 t13s [全尺度四阶缺口 thm:field](../../20261211-tangent-uniqueness/paper/statement.tex)，对 $T=\sum_x\chi(x/r)\sigma_x$ 有 $-\kappa_4(T)/(6E T^2)\gtrsim r^6 g(r)^2$，小半径直接用单站。Lee–Yang 乘积给 $F(\chi(\cdot/r))^2\ge-\kappa_4(T)/(6E T^2)$，故得 (3)。另用 $F$ 在非负锥上单调、次可加，或由三点能量双边界对有界份数求和。次可加见[首根凸性][angle]与[无零管](../angle/tube.md)，对有限支撑用自由耗尽。删站、删键使 $F$ 不增，直接在[有号无零管](../angle/tube.md)用原图作比较，删站补零权孤立点即可。沿正窗放大的各排名存在，原格支持有限时可由[任意相移的最大间隙 (10)][gap]得到，实际切线的情形用有限窗逼近和同一结论。

两项关键输入如下，均对任意有孔的有限自由域有效。

* [小实场增量](../covariance/increment.md)。令 $M_h(z)=E_h e^{i z\sigma(u)}$，$u\ge0$，实场 $h$ 任意。若 $F(u)$ 和 $m_b(u)=E_b\sigma(u)$ 都足够小，$b\ge |a|$，则 $|z|\le2$ 时
  $$
                   |\log M_{h+a}(z)-\log M_h(z)|\le C m_b(u).       \tag{4}
  $$
  这里 $F(u)$ 用该域的无场自由图。在 $|z|\le4$，两份对数的差的虚部由 [09 端有号相位 (2)][signed] 和 [加鬼稿 (1)][ghost] 上盖于 $C m_b(u)$，再从零值用圆盘解析估计即得 (4)。
* [边界磁化 (1)–(2)](../audit/hole.md)。沿外部集合 $W$ 的邻键施加全正边界，余壁自由。在距 $W$ 至少 $r$ 的点处磁化至多 $C g(r)$。若 $W\subset Q_r(o)$，距中心 $D\ge3r$，则至多 $C g(D)^2/g(r)$。上游用 t13s 的[一枚接线盒 (3)][hit]。

## 计数下盖

有限连通铁磁图上，$M(w)=E e^{i \sigma(w)}$ 的实零面沿正方向有一致的穿越取向。为方便，先把各个 $v_j$ 略微改成处处正。由 [09 端条件角 (3)][gap]，取同一站 $a$ 的提升角 $\theta_a(w)$，其从零起，沿正方向严格递增，穿过半奇数倍 $\pi$ 恰对应 $M=0$。从任意实 $w$ 沿 $v_j$ 前进长度严格大于 $2/F(v_j)$，开段内必有根，由[最大间隙 (10)][gap]。沿逐段路径每添一份就至少多过一次零。最后若有非负余量再加上，提升角不减。故 $F(v_j)\ge\delta$ 时 $3v/\delta$ 的正径向路径至少过 $N$ 次零。可先在大连通自由盒内让 $F(v_j)>0.9\delta$，再在各段加任意小的全正扰动，因长度有余量，撤掉扰动和送盒极限时按重数保留所有 $[0,1]$ 内的根。整函数在零等于一，故无根落到零。$P_\delta$ 有限，因为 $F(v_j)\le(2/\pi)|v_j|$，后者也可由 $\cos$ 在 $(-\pi/2,\pi/2)$ 严格正直接得。由此有 (2) 第二式。

## 逐次切出最小半径的盒

以下 $\delta$ 固定足够小，常数独立于 $v,\delta$。先将 $v_x\ge\pi\delta/2$ 的各站单列，记其集合为 $H$，$A=\sum_{x\in H}v_x$。令剩余权 $w=v{\bf1}_{H^c}$。每一步若 $F(w)<\delta$ 就停止。否则取有格点中心 $o_j$ 满足
$$
                     F(w{\bf1}_{Q_{r_j}(o_j)})\ge\delta
$$
的最小整数半径 $r_j$。它至少为一，因为单站在当前权下不够。记此时的 $w$ 为 $w^j$。按任意固定 $B\ge1$，所有半径 $B r_j$ 的格盒 $Q$ 满足
$$
               F(w^j{\bf1}_Q)\le C_B\delta,\qquad
                       w^j(Q)\le C_B\delta/g(r_j).                  \tag{5}
$$
确实可用有界数目半径 $r_j-1$ 的盒覆盖，$r_j=1$ 时用单点，最后用 (3)。

选 $2r_j\le R_j\le3r_j$ 整数使
$$
        \sum_{x\in Q_{12r_j}(o_j)}
                w^j_x g(1\vee||x-o_j|_\infty-R_j|)\le C\delta.     \tag{6}
$$
均匀平均这些半径即可。对每个 $x$，括号中 $g$ 的平均至多 $C g(r_j)$，因为 $\beta<1$ 使得 $\sum_{a=1}^{12r}g(a)\le C r g(r)$。再用 (5)。现在移去整个 $B_j=Q_{R_j}(o_j)$ 中尚存的权，进入下一步。$r_j$ 非减，步骤数 $N$ 有限。按选出的原小盒内的当时剩余权，得到 $N$ 份和不超过 $v$ 的首根倒数至少 $\delta$ 的窗。每枚重站可切成 $\lfloor 2v_x/(\pi\delta)\rfloor$ 份，每份首根倒数至少 $\delta$。两种子窗共用的权不超过原窗，所以
$$
                  N+A/\delta\le C P_\delta(v).                     \tag{7}
$$

## 同时条件化与每张壁的总影响

取含全部盒和支撑的充分大有限自由格 $\Lambda$。依次划区
$$
 \begin{aligned}
      D_j&=B_j\setminus\left(H\cup\bigcup_{i<j}B_i\right),\\
      S_j&=D_j\cap\partial B_j,\qquad U_j=D_j\setminus S_j,\\
      U_\infty&=\Lambda\setminus\left(H\cup\bigcup_{i\le N}B_i\right),
          \qquad S=H\cup\bigcup_{j\le N} S_j .
 \end{aligned}
$$
$\partial$ 取最外一层格点。即使后一个中心落在先前的孔内，域之间仍无直接边，因为从 $U_i$ 到 $B_i$ 以外至少需两步。给定 $S$ 上的自旋，各 $U_j$ 条件独立，以下 $j$ 包含 $\infty$。写 $u_j=v{\bf1}_{U_j}$。自由图上的 $F_{U_j}(u_j)\le C\delta$，由 (5)、停止条件与删图。且
$$
                          v(S)\le A+C\delta N                       \tag{8}
$$
由 (6) 在壁上的项得到。

每枚重站单列为一张壁，先于其余各壁，半径参数取一，中心为站本身。对每张壁 $i$ 与每个域 $j$，把从该壁到域的每枚邻边在域端产生的正场相加，记为 $b_{ij}$。置
$$
                m_{ij}=E_{U_j,b_{ij}}\sigma(u_j).
$$
其它边界全部自由。关键是对每一张壁 $i$ 都有
$$
                   \boxed{\qquad \sum_j m_{ij}\le C\delta.\qquad}   \tag{9}
$$
普通壁只会影响 $j\ge i$ 的域，因为 $j<i$ 时从 $U_j$ 到 $B_j$ 外部至少需两步，而 $S_i$ 在 $B_j$ 外。以下把半径 $r_i$、中心 $o_i$ 记为 $r,o$。对普通壁，$x\in Q_{12r}(o)$ 对全和的贡献由远壁估计及 (6) 上盖于 $C\delta$。确实每个 $x$ 只出现一次，使用它所属域中的权，至多是 $w^i_x$。对重站，邻近这段只含有界多个非重站，每个权小于 $\pi\delta/2$。

在 $D\le |x-o|_\infty<2D$，$D=12r\cdot 2^k,\ k\ge0$，小盒磁化界给上盖 $C g(D)^2/g(r)$。其中有限 $j$ 若有 $b_{ij}\ne0$ 且 $U_j$ 碰此环，必有 $r_j\ge D/12$。事实上从环内点经该盒内的壁邻点到 $o$，距离至多 $6r_j+1+3r$。于是**环内相关各域的权合计**至多 $C\delta/g(D)$。为见此，取首个半径至少 $D/12$ 的步骤，在它之前剩下的权在任意半径严格小于 $D/12$ 的盒内都有 $F<\delta$。若无此步骤，直接用停止时的权。用固定个数半径 $\lfloor D/24\rfloor$ 的格盒覆盖该环并按 (3) 求和，小半径用单站即可。因各步骤半径非减，这一张剩余表同时包含环上所有相关的 $u_j$，包括 $u_\infty$。故整层代价至多 $C\delta\,g(D)/g(r)$。按 $\alpha>0$ 求和即得 (9)。本步只对有邻边的域计费，避免了把大批远离小孔的早期小盒重复计入。

## 除去每域自身的配分

取 $\delta_*$ 小到使上述 $F_{U_j}(u_j)$ 及每个 $m_{ij}$ 足以应用 (4)。令 $M_{j,h}$ 由 $U_j,u_j$ 定义。给定壁上符号，实际条件场为 $h_j=\sum_i a_{ij}$，其中 $|a_{ij}|\le b_{ij}$。从零实场开始，逐张壁加入，每一步的已有实场允许任意。由 (4) 及 (9)，
$$
           \sum_j|\log M_{j,h_j}(z)-\log M_{j,0}(z)|
                     \le C\delta(N+\#H)\qquad(|z|\le2).
$$
所有界与给定符号无关。条件独立及 (8) 遂给
$$
             \left|
             \frac{E_\Lambda e^{i z\sigma(v)}}{\prod_j M_{j,0}(z)}
             \right|
                \le\exp\{C(A+\delta N)\}\qquad(|z|\le2).            \tag{10}
$$
分母在该盘无零，比值在零等于一。Jensen 圆盘公式将 $|z|\le3/2$ 中的零点数上盖于 $C(A+\delta N)$，可取介于 $7/4$ 与 $2$ 之间无边界根的半径。送自由耗尽时 $v$ 支撑有限，整函数局部一致收敛，故 $[0,1]$ 上的根按重数仍受此界。由 (7) 得 (2) 第一式。若 $A=N=0$，也可直接用停止条件。

## 全部排名的变分式与传递

对原格及实际切线均定义
$$
            A_n(f)=\sup_{\sum_{j=1}^n h_j\le f}
                          \min_{1\le j\le n} F(h_j),
$$
其中各 $h_j\ge0$，实际切线用可测密度，$f$ 仍取光滑紧支。取 $\delta_0\le\delta_*$ 使 $C\delta_0\le1$。则有
$$
           \boxed{\qquad \tfrac12 A_n(f)\le\lambda_n(f)
                              \le\delta_0^{-1} A_n(f).\qquad}       \tag{11}
$$
下盖由逐段穿越证明直接得到，将 $3$ 换成任意大于 $2$ 的常数后取极限。这个方向无需阈值足够小。实际切线上把每份固定可测密度用原格的相应格胞权实现。由二点一致可积和 Wick 传递首根及按重数的正根下盖，长度预留任意小余量即可。原格的上盖用 (2) 第一式于 $v=y_n(f)f$，得到 $P_{\delta_0}(v)\ge n$，即证。

为证实际切线的上盖，固定 $\varepsilon>0$，在取切线的格列上用格胞权 $v_s$ 实现 $(1+\varepsilon)y_n(f) f$。对平面取格面上的二维格胞，任意固定朝向先用旋转不变性。由整函数收敛，充分晚有 $k(v_s)\ge n$。由 (2) 可选 $n$ 份 $w_{j,s}$，和至多 $v_s$，各有 $F(w_{j,s})\ge\delta_0$。沿子列把各份按与 $v_s$ 相同的单位还原成分片常值密度，取弱星极限 $h_j$，有
$$
                   0\le\sum_{j\le n} h_j\le (1+\varepsilon)y_n(f) f,\qquad
                   F_X(h_j)\ge\delta_0 .                           \tag{12}
$$
为核对后式，分片密度有共同紧支与一致上盖。考察弱星收敛密度与极限密度之差的格上二阶矩，离开对角时用二点核一致收敛和乘积测度弱收敛，距离小于 $\eta$ 的部分至多 $C_{f,n,\varepsilon}(\eta+s^{-1})^{d-2\beta}$。因此读数之差在二次范数趋零。固定极限密度可先用光滑逼近，同样的估计使读数随格列收敛。由 Wick 指数矩与局部一致整函数收敛即得 (12)。平面传递亦见[面迹][trace]。除以 $(1+\varepsilon)y_n(f)$，再让 $\varepsilon\downarrow0$ 得 (11)。

在实际切线上，$A_n$ 中还可只用两两支撑正距的非负光滑子窗。先将 $h_j$ 在细网格的每格内积分。按各个积分，把相应格内 $f\,dx$ 划成互不相交的份，余量弃去。这样 $f$ 在每份上的限制弱星趋于对应的 $h_j$。对每一级划分取不交紧核心，另选不交开邻域，使损失的 $f\,dx$ 质量及增加的质量之和趋零，在核心和邻域之间取光滑截断乘 $f$。前述二阶矩证明允许这样逼近，全部首根倒数收敛。

最后由 (11) 直接有
$$
              \sup_{n,f}\frac{\lambda_{n,X}(f)}{\lambda_{n,Y}(f)}
                         \le\frac2{\delta_0}\sup_f\frac{F_X(f)}{F_Y(f)} .
                                                                    \tag{13}
$$
确实首根比较从全部非负光滑紧支窗传至有界非负紧支可测窗，只须磨光、用二点可积上盖及 Wick 取极限。整函数局部一致收敛与所有根实保证首根倒数的连续性，允许无根时倒数为零。故 $A_n$ 逐项传递同一常数。(1) 两侧均由[首根比较 (2)][first]得到，下盖只取 $n=1$。同法在原格以 (11) 配合 (3) 的三点能量完整版，可比较任意整数倍率推前前后的全部排名。由于重合点的二点核保持一，整数放大 $\ell$ 倍只给 $c\ell^{-\beta}$ 到 $C$ 的比值界，单点窗的比值恰为一。

## 未解决的步骤

常数损失在 (4)、挑选盒的阈值、切面代价与 Jensen 计数中都有出现。没有得到最优的全排名比较常数等于二点最优常数。这里没有用同一个区域上后续根法向量猜想，也没有假设每一枚根随增键单调。下一步可在有相同根数的稀疏阵列中扣掉局部计数，再比较含有号有效源的宏观计数。

[first]: ../../20261211-ising-c4-09/limit.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[basis]: ../../20261211-tangent-uniqueness/REFERENCE.md
[angle]: ../../20261211-ising-c4-09/angle.md
[gap]: ../../20261211-ising-c4-09/coefficient/phase.md
[hit]: ../../20261211-tangent-uniqueness/core/hit.md
[signed]: ../../20261211-ising-c4-09/signed.md
[ghost]: ../../20261211-ising-c4-09/ghost.md
[trace]: ../../20261211-tangent-uniqueness/fk/trace.md
