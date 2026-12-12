# 固定各胞真边际的最小相对熵与空带变形

ising-04，Lacia。沿用[全空带稿](deformation.md)的题定三维模型、任一实际切线、稀疏直线胞列、共同站镜和全部候选输入。这里只读各胞分别对 $J$ 不变的资料。允许所有这些资料的联合律随空带改变，要求每胞单独的整份目标边际固定。下文把这种最小熵代价的低阶部分精确写成同一目标边际下各个子表的最小熵代价。和[实压强扣除](subtract.md)相比，不需要先指定磁源，也不需要在不同位置保持相同的源。

## 结论

记 $\mathcal I=\{1,\ldots,N\}$，$P_{r,A}$ 为几何 $r$ 下任意子表 $A\subseteq\mathcal I$ 的原联合律。每胞只保留本胞 $J$ 不变资料，未倾斜边际为 $\mu_i$。$D_e$ 是原空带长，$r_eD_e$ 为现长，均值读数按胞内刚性平移认同。$D_e\ge D$，$r_e D_e\ge D/2$，$l\ll D$，记
$$
      \vartheta=(l/D)^\beta,\qquad 1<\gamma<\gamma_0<\beta,
       \qquad K_{ij}=(1+|i-j|)^{-2\gamma}.
$$
选任意目标概率 $\alpha_i=h_i\mu_i$，满足 $S_i=\operatorname{Ent}(\alpha_i\mid\mu_i)<\infty$。不要求 $h_i$ 有界或严格正。用
$$
 \begin{aligned}
     I_r(A)&=\inf_{Q:\,Q_i=\alpha_i,\ i\in A}
                          \operatorname{Ent}(Q\mid P_{r,A}),\\
     B_r(A)&=\sum_{i\in A} S_i-I_r(A),\\
     U_r(A)&=\sum_{C\subseteq A}(-1)^{|A|-|C|} B_r(C).
 \end{aligned}
$$
空表各量取零。$B_r$ 在单胞上为零，$U_r(\{i,j\})=S_i+S_j-I_r(\{i,j\})$。$U_r(A)$ 一般允许有号。

设 $v_i=\mu_i|h_i-1|\le2$，$\bar v_i=\sum_j K_{ij}v_j$，$I_{ij}=[i-|i-j|,i+|i-j|]\cap\mathcal I$，置
$$
      \Omega_e=\sum_{\substack{i\ne j\\ e,e+1\in I_{ij}}}
                            K_{ij}(\bar v_i^2+\bar v_j^2).
$$
则 $\sup_e\Omega_e\le C$，且
$$
             \sum_e\Omega_e\le C\sum_i v_i^2\le C'\sum_i S_i .
                                                                    \tag{1}
$$
这是因为 $\sum_j |i-j|K_{ij}$ 一致有界，$K$ 在二次空间上一致有界。

存在固定 $C_0$，令 $\delta_p=(C_0\vartheta)^{p+1}$，取 $D/l$ 充分大。对所有实方向 $b=(b_e)$，用 $\partial_b$ 表 $r\mapsto r+s b$ 在零点的导数。对每个整数 $p\ge1$，
$$
 \boxed{\begin{aligned}
       \sum_{|A|>p}|U_r(A)|
                       &\le C\delta_p\sum_i v_i^2,\\
       \sum_{|A|>p}|\partial_b^q U_r(A)|
                       &\le C\delta_p\sum_e\Omega_e |b_e/r_e|^q,
                                    \qquad q=1,2 .
 \end{aligned}}                                                     \tag{2}
$$
两行对表长及罕见边际一致。写 $d_e=r_e-1$，由沿线段的二阶积分，
$$
 \sum_{|A|>p}|U_r(A)-U_{\mathbf1}(A)-\partial_d U_{\mathbf1}(A)|
                  \le C\delta_p\sum_e\Omega_e\,d_e^2/r_e .          \tag{3}
$$
确实 $\int_0^1(1-s)d^2/(1+s d)^2\,ds=d-\log(1+d)\le d^2/(1+d)$。故可在保留每份目标边际的条件下，先扣除所有 $p$ 胞以内**真实最小熵的容斥项**。例如
$$
 \begin{aligned}
  I_r(\mathcal I)-I_{\mathbf1}(\mathcal I)
       ={}& \sum_{i<j}\big[I_r(\{i,j\})-I_{\mathbf1}(\{i,j\})\big]
                  +\sum_e H_e d_e+\mathcal E,\\
  |H_e|&\le C\vartheta^3\Omega_e,\qquad
             |\mathcal E|\le C\vartheta^3
                                  \sum_e\Omega_e d_e^2/r_e .
 \end{aligned}                                                      \tag{4}
$$
这里 $H_e=-\sum_{|A|>2}\partial_{r_e} U_{\mathbf1}(A)$。若不扣双胞，则改用二次幂。每个极小值均取得，最优律有显式的逐胞乘积倾斜形式。以下证明。

## 带参数的有号系数估计

取小常数 $c>0$，置 $\rho=c/\vartheta>1$。记 $\mathcal A$ 为 $N$ 个变量 $t_i$ 的绝对收敛幂级数代数，
$$
      \left\|\sum_{\mathbf n} a_{\mathbf n} t^{\mathbf n}\right\|_{\mathcal A}
                      =\sum_{\mathbf n}|a_{\mathbf n}|\,\rho^{|\mathbf n|}.
$$
对随胞记录变化的级数 $u_i$，使用
$$
        \|u_i\|_*=\operatorname*{ess\,sup}_{x_i}
                         \|u_i(x_i)\|_{\mathcal A},
          \qquad \|F_i\|_{(1)}=\int\|F_i(x_i)\|_{\mathcal A}\,d\mu_i .
$$
上确界取在级数范数**外面**。这些是完备空间，前者是代数，后者允许逐系数积分。常量或无参数函数照此嵌入。

暂取 $F_i$ 为 $\mathcal A$ 值的本胞变量，$\mu_i F_i=1$ 恒成立，$V_i=\|F_i-1\|_{(1)}\le C_*$，$C_*$ 取足够大的固定数。写
$$
  R_r(t;F)
    =\log E_r\prod_i[1+t_i(F_i-1)]
    =\sum_{\mathbf n} t^{\mathbf n} c_{\mathbf n}(r;F).
$$
右侧先把外显的标号变量和 $F_i$ 内部的参数分开。$c_{\mathbf n}$ 自身属于 $\mathcal A$，标号集指外显标号，最后才把两份参数认同。分支由外显参数在零的形式展开定义。

下列估计是[全空带稿 (5)–(7)](deformation.md#两个标号的长度导数)的绝对和版本。取 $i\ne j$，$m=|i-j|$，含两者的区间 $I$ 长度至多 $2m+1$。选取外显标号集含 $i,j$ 且包含在 $I$ 中的任意一组 $k$ 次项。只对几何作偏导，先保持 $F$ 不动，令 $b_I=\max_{e,e+1\in I}|b_e/r_e|$。则
$$
   \sum_{\mathbf n\ {\rm 所取}}
        \rho^k\|\partial_b^q c_{\mathbf n}(r;F)\|_{\mathcal A}
     \le (C_1 c)^k K_{ij}V_i V_j b_I^q ,
                                \qquad q=0,1,2.                     \tag{5}
$$
$q=0$ 时最后一因子取一，且可去掉区间条件。

核对此步的三个细节。

* 在原格先对每个内部系数应用[外壁投影 (5)](corridor.md#先投影到固定宽度)，再乘内部权求和，故新变量的上确界绝对和至多 $C\vartheta V_i$。扩大过程用次乘性，对内外系数一并取绝对和即可。照[两标号作用量 (6)](corridor.md#跟踪两个标号的作用量)在 $\gamma_0$ 下求和，并把外显参数的允许半径取为 $c_*/\vartheta$，得实估计。切线传递可先对有限内部多项式，再按一次范数收敛。
* 对复长度先按当前长度 $r_eD_e$ 归一化方向，故出现 $b_I$。取 $b_I=1$，在复盘 $|s|\le1/4$ 内每个实部仍至少 $3D/8$。按[时间面插入](deformation.md#复长度下的粗上盖)逐内部系数取算子范数再求和，单胞因子至多 $C\vartheta V_i$，故同一粗上盖适用于 $\mathcal A$ 范数。
* 对长度导数，在取 Taylor 截断与多项式不等式前，给外显与内部系数各对取相位使零点导数同相。先用有限子和，结论对任何截断一致，可传回全和。故由实上盖恢复导数时只损失从 $\gamma_0$ 到 $\gamma$。相同证明也可对任一固定有限阶偏导作，所需的常数可依赖该阶。本文取 $c$ 充分小，只需用到三阶以保证两阶导数的连续性。

如[实压强扣除稿的插入](subtract.md#作用系数对局部变量的导数)，对方向 $T_i$ 满足 $\mu_i T_i=0$、$\|T_i\|_{(1)}\le1$，在 $F_i$ 处作一次或两次插入，用一个或两个独立单位圆参数。右侧将被插入胞的 $V_i$ 换成常数。若是两胞混合插入，$q=0$ 直接选这两个标号，不限区间。所有估计均可在 $\|F_i-1\|_{(1)}$ 稍大的固定球上证明。以下 $c$ 取得充分小，使从 $k=2$ 开始的 (5) 之和至多常数乘 $c^2$ 和所列权。各级数在这些球的内部可按插入逐项求导。

## 目标边际的方程

定义中心化的局部响应 $B_i^F$。为免与子表量 $B_r(A)$ 混淆，以下 $B_i^F$ 总有单一下标和上标。它由对普通本胞标量测试 $T$ 的式子确定，
$$
       \mu_i(B_i^F T)=D_{F_i} R_r(t;F)[T-\mu_i(T) F_i].
                                                                    \tag{6}
$$
其中 $D_{F_i}$ 表在归一化密度的仿射空间上求导，右边另有外显 $t_i$。即使 $T$ 为 $\mathcal A$ 值，该式也按模线性成立。具体说，先在 $\mu_i|T|\le1$ 上按 (5) 作一次插入，每个系数给出一次空间上的有界泛函。由对偶性得到一列有界函数。因任意有限组系数按任意复相位乘权求和，其对所有这类 $T$ 的上盖一致，取可数稠密相位就给出几乎处处的绝对和上盖，故 $\|B_i^F\|_*$ 有相同界。这说明 (6) 代表的选择与稀有事件无关。再由一次范数稠密性扩到 $\mathcal A$ 值 $T$。特别 $\mu_i(B_i^F F_i)=0$。

按距 $i$ 最远的另一标号 $j$ 分组，写 $b_{ij}=\max_{e,e+1\in I_{ij}}|b_e/r_e|$。从 (5) 得
$$
 \begin{aligned}
     \|\partial_b^q B_i^F\|_* &\le C c^2
             \sum_{j\ne i} K_{ij} V_j b_{ij}^q,\qquad q=0,1,\\
     \|D_{F_j}B_i^F[T_j]\|_*&\le C c^2 K_{ij}\|T_j\|_{(1)} .
 \end{aligned}                                                      \tag{7}
$$
第二行 $i\ne j$ 用无限区间的两次插入。$i=j$ 时右侧取 $K_{ii}=1$，同胞两次插入还要对 (6) 中的 $-\mu_i(T)F_i$ 求导，仍以第一行的零阶上盖控制。所有这些界都是在保持 $F$ 内部参数不动时取长度偏导。

对新的未知量 $u_i$，令
$$
     F_i(u_i)=h_i e^{u_i}/\alpha_i(e^{u_i}),\qquad
                 u_i=-\log(1+B_i^{F(u)}).                           \tag{8}
$$
在 $\max_i\|u_i\|_*\le c_2$ 的固定小球中，分母与一之差在 $\mathcal A$ 中至多 $e^{c_2}-1<1/2$。故
$$
       V_i\le v_i+C\|u_i\|_*,\qquad
       \|D_{u_i} F_i[z]\|_{(1)}\le C\|z\|_* .
$$
由 (7) 及 $\sup_i\sum_j K_{ij}<\infty$，右端是小球到自身的严格压缩，分量 Lipschitz 矩阵由 $C c^2 K_{ij}$ 上盖。取唯一不动点。各函数从实资料出发，系数均实。由 (7) 得更精确的
$$
                 \|u_i\|_*\le C c^2\bar v_i,\qquad
                             V_i\le C\bar v_i .                     \tag{9}
$$
这里用 $\sum_j K_{ij}K_{jk}\le C K_{ik}$，因为每个中间点到两端之一的距离至少为总距的一半。迭代分量上盖即得。

由 (8) 有 $e^{u_i}(1+B_i^{F(u)})=1$。乘 $h_i$ 后积分，用 $\mu_i(B_i^{F(u)}F_i(u_i))=0$，得到 $\alpha_i(e^{u_i})=1$，从而
$$
              F_i(u_i)(1+B_i^{F(u)})=h_i .                          \tag{10}
$$
这恒等式在整个参数代数内成立。

## 真子表与最小熵

置
$$
  M_r(t)=\sum_i[\log\alpha_i(e^{u_i})-\alpha_i u_i]+R_r(t;F(u)).
                                                                    \tag{11}
$$
将右端视为 $u$ 的函数，在 (8) 的解处对任意 $u$ 方向导数为零。确实 $D_{u_i}F_i[z]=F_i(z-\mu_i(F_i z))$，用 (6) 和 (10)，该方向导数为 $\mu_i(F_i(1+B_i^F)z)-\alpha_i z=0$。

任意 $A\subseteq\mathcal I$，取 $t_i=\mathbf1_{i\in A}$，这时 (8) 的解实值有界，$i\notin A$ 时 $u_i=0$。由系数展开及 (10)，概率
$$
                Q_A=e^{-R_r(t;F(u))}
                      \left(\prod_{i\in A} h_i e^{u_i}\right)P_{r,A}
$$
的各个边际恰为 $\alpha_i$。具体地，(6) 对 $T=F_i z$ 在该参数下给出 $E_{Q_A} z_i-\mu_i(F_i z_i)$，再由 (10) 即得。归一化常数真实且非零由绝对收敛的对数展开保证。对有零密度的目标，任一竞争概率只在各个 $h_i>0$ 的交上有质量。若其对原律相对熵有限，则也对 $Q_A$ 绝对连续，且 $Q_A$ 与竞争者对
$\sum_{i\in A}(\log h_i+u_i)-R_r$
有同一期望，有限性来自目标熵有限及 $u_i$ 有界。因此竞争者的原相对熵等于 $Q_A$ 的原相对熵加上对 $Q_A$ 的相对熵。极小值取得且唯一，公式给出
$$
                        M_r(\mathbf1_A)=B_r(A).
                                                                    \tag{12}
$$
这一步只在二值参数对真实概率作陈述。

## 对所有系数求和

由 (9)、$\|\log\alpha_i(e^{u_i})-\alpha_i u_i\|_{\mathcal A}\le C\|u_i\|_*^2$，及 (5) 按最左最右标号求和，得
$$
              \|M_r\|_{\mathcal A}\le C c^2\sum_i v_i^2 .
$$
在位置参数的固定小邻域内，(8) 压缩常数可一致取小于一，(5) 的估计在稍小分隔倍数下仍成立。可微性由对压缩方程求导得到，反算子由几何级数给出。记 $u_i'$ 为沿 $b$ 的导数。由 (7) 和 (9)，
$$
 \begin{aligned}
     \|u_i'\|_*&\le C c^2\sum_{j\ne i} K_{ij}\bar v_j b_{ij}
                 +C c^2\sum_j K_{ij}\|u_j'\|_* ,\\
        \sum_i\|u_i'\|_*^2&\le C c^4
                                    \sum_e\Omega_e |b_e/r_e|^2 .
 \end{aligned}                                                      \tag{13}
$$
第二行先用 $K$ 的二次空间行和界吸收末项，再用 $K_{ij}$ 为权的 Cauchy–Schwarz，把 $b_{ij}^2$ 改为对应区间内的平方和。

按 (11) 的驻点性质，$M_r'$ 恰为 $R_r$ 在 $F$ 固定时的长度偏导。第二导数等于 $R_r$ 的长度二阶偏导加一次混合项
$$
               \sum_i D_{F_i}(\partial_b R_r)[D_{u_i}F_i[u_i']].
$$
前两份纯长度导数按端标号分组，用 (5)、(9) 得
$$
        \|\partial_b^q R_r(t;F)\|_{\mathcal A}
                    \le C c^2\sum_e\Omega_e |b_e/r_e|^q,\qquad q=1,2.
$$
此处把 $2\bar v_i\bar v_j$ 以 $\bar v_i^2+\bar v_j^2$ 上盖。混合项由 (6) 的长度偏导及 (7) 至多
$$
          C c^2\sum_i\|u_i'\|_*
                      \sum_{j\ne i} K_{ij}\bar v_j b_{ij}
                           \le C' c^4\sum_e\Omega_e |b_e/r_e|^2
$$
于 $\mathcal A$ 范数。由此得到所需的两阶导数绝对和上盖。

最后将 $M_r(t)$ 写成**认同内外参数后**的幂级数。由 (12) 的二值求值与容斥，$U_r(A)$ 正是所有最终标号集等于 $A$ 的系数之和。标号集超过 $p$ 时总次数至少 $p+1$，故其绝对和由 $\mathcal A$ 范数乘 $\rho^{-(p+1)}$ 控制。长度导数同理。取 $C_0=1/c$ 得 (2)，进而有 (3) 和 (4)。

## 作用于实磁源时的范围

若目标取原几何真倾斜 $Q_{\mathbf1}^f$ 的各胞边际，$f$ 为胞内相加的 $J$ 不变实势，则 $I_{\mathbf1}(\mathcal I)$ 恰为旧真倾斜熵。对新几何任意胞内相加 $J$ 不变势 $g$，用 $Q_{\mathcal I}$ 试验即有
$$
       \Lambda_r(g)\ge\Lambda_{\mathbf1}(f)+E_{Q_{\mathbf1}^f}(g-f)
                             -[I_r(\mathcal I)-I_{\mathbf1}(\mathcal I)] .
$$
一般实 $g$ 可先整体 $J$ 平均。由 (1)–(2)，$\sum S_i$ 与旧倾斜熵相差相对 $O(\vartheta^2)$。式 (4) 于是给出真实单胞边际约束下先扣双胞的比较，且只需旧几何下的边际。不可把几种不同目标边际的 $I_r(A)$ 混用。这里不估计空带内部额外读数的代价，不给复根速度，也未推出 C。
