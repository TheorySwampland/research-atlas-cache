# 以每胞真实方差量复磁源的解析域

## 1　无界磁读数的困难

考虑[有号稿](hotsigned.md)的严格升温无限格零场 $\mu$，用其 (1) 次高斯输入。采用[复磁场稿第 2 节](hottube.md)的**实**图样比，包括有共同冻结时的版本。全篇按这两组候选前提。取边长为相关长度充分大固定倍的整格胞，胞指标在 $\mathbb Z^3$，下文距离按胞计，使用最大范数。每个指标 $i$ 放一个支在其固定 $d_0$ 邻域的复随机变量 $U_i$，允许支撑交叠。其定义不随别的源的加入而改变。只对有限指标集 $A$ 加权，置
$$
     Z_A=E_\mu\prod_{i\in A}(1+U_i),\qquad
     \mu_A(F)=Z_A^{-1}E_\mu F\prod_{i\in A}(1+U_i).
$$
有固定 $q<\infty,\epsilon>0$，只要每个 $\|U_i\|_{L^q(\mu)}\le\epsilon$ 即有

$$
 \begin{gathered}
    Z_A\ne0,\quad
    \left|\log\frac{Z_A}{Z_{A\setminus i}}\right|\le C\epsilon
       \quad(i\in A),\qquad
    |\mu_A(F)|\le 2^{|S|}\|F\|_\infty
              \quad(F\text{ 只读胞集 }S),\\
 \left|\Delta\log\frac{Z_A}{Z_{A\setminus i}}\right|
                      \le C e^{-c\operatorname{dist}(i,B)},\qquad
 |\Delta\mu_A(F)|\le C2^{|S|}\|F\|_\infty e^{-c\operatorname{dist}(S,B)} .
                                                                    \tag{1}
 \end{gathered}
$$
$\Delta$ 比较两份都在球内、只在指标集 $B$ 上有区别的权，缺项补零。对数是近一支。特别令 $1+U_i=\exp H_i$，$H_i$ 是复线性自旋读数。只需
$$
                    \sup_i \|H_i\|_{L^2(\mu)}\le \delta              \tag{2}
$$
即可，因有号次高斯及 $|e^z-1|\le |z|e^{|z|}$ 给 $\|U_i\|_q\le C_q\delta$。这里没有全空间能量限制。与逐点模计量相比，(2) 允许高频源的幅度随频率增大。若直接冻结邻胞，有号振荡在被冻结的部分可能丢失。证明的要点是先展开碰到要更新区的权，留出一整圈没有源的缓冲。

## 2　局部积分和连通簇

取固定 $d>d_0$，使支撑到以 $i$ 为心的 $d$ 邻域外有至少两层胞。对任意外表，零场在支撑上的条件密度相对于 $\mu$ 的边际至多 $C_d$。实图样比的证明在估计总变差前先控制对数交叉比，支撑和壁各分成固定数的片，逐对片望远镜即可。任意两份外表所给实边际之比有界，再对参照外表平均。本步不从总变差小推密度比。

令 $D(P)$ 为 $P$ 中各指标的 $d$ 邻域之并，$K_P$ 表给定其外部后的零场条件积分。对任意有界 $F$ 有
$$
   \left\|K_P\left(F\prod_{i\in P}U_i\right)\right\|_\infty
               \le \|F\|_\infty(C\epsilon)^{|P|}.                  \tag{3}
$$
按坐标模固定大整数分成 $q$ 种颜色，使同色 $d$ 邻域之间至少隔一胞。对颜色用 Hölder，在同色内再给定各自邻域之外，条件独立，逐个应用密度上界控制 $q$ 次矩。积分后所得函数只依赖 $F$ 尚在外面的支撑以及 $D(P)$ 外最近一层。这里 $q$ 只取决于 $d$。

在指标上按距离 $\le 2d+2$ 连边，记闭邻域为 $N(P)$。给 $L\subset A$，将 $A$ 中的乘积按选取 $U$ 或 $1$ 展开，再只记录所选点中接触 $L$ 的全部连通分量，其并记 $P$。结果为
$$
   \prod_{i\in A}(1+U_i)=
    \sum_P\left(\prod_{i\in P} U_i\right)
        \prod_{j\in A\setminus J(P)}(1+U_j),\qquad
            J(P)=A\cap(L\cup N(P)).                                 \tag{4}
$$
这里 $P$ 每个分量都和 $L$ 相交，包含空项。剩下的权全在 $D(P)$ 外。$|L|$ 有界时非空 $P$ 按大小 $k$ 的个数至多 $C^k$。可给 $L$ 添一个公共根并走生成树的二倍路，每步有固定数的选择。$|J(P)|$ 和新增的壁胞数均为 $O(1+k)$。

## 3　同时估计分母与边际

写 $R_{A,i}=Z_{A\setminus i}/Z_A$。按 $|A|$ 归纳，欲证 $|R_{A,i}|\le2$、$|R_{A,i}^{-1}-1|\le C\epsilon$ 以及 (1) 第一行。空集按概率律成立。取 $L=\{i\}$，(4) 的空项给 $Z_{A\setminus i}$，故
$$
 R_{A,i}^{-1}=1+\sum_{P\ni i\ {\rm 连通}}
 \frac{Z_{A\setminus J(P)}}{Z_{A\setminus i}}\,
    \mu_{A\setminus J(P)}
       \left(K_P\prod_{j\in P}U_j\right).                            \tag{5}
$$
分式按固定次序逐一删除，都是更小集的 $R$ 之积。归纳上界、(3) 和计数给级数绝对和 $\le\sum_{k\ge1}(C_1\epsilon)^k$，可取小于 $1/4$。这样先得到非零性及本层全部分母界。

对非空 $S$ 任取其中一胞 $a$，令 $D$ 为它和紧邻胞，$K$ 为零场下给定 $D$ 外与 $S\setminus\{a\}$ 的条件积分。由复磁场稿 (3)、(7) 的实场部分，
$$
          KF=G+H,\quad
    \|G\|_\infty\le\|F\|_\infty,\qquad
    \|H\|_\infty\le\eta\|F\|_\infty .
$$
$G$ 只读 $S\setminus\{a\}$，$H$ 可再读 $D$ 外一层的至多 $b$ 胞。先选足够大的胞，保证 $\gamma=1/2+2^{b-1}\eta<1$。取 $L$ 为 $A$ 中支撑**允许区**碰 $D$ 的全部指标，用固定邻域定义，和 $U_i$ 取值无关。对 $F-KF$ 用 (4)，空项严格为零，得

$$
 \mu_A(F)=\mu_A(G)+\mu_A(H)
   +\sum_{P\ne\varnothing}\frac{Z_{A\setminus J(P)}}{Z_A}
    \mu_{A\setminus J(P)}
       \left(K_P\left((F-KF)\prod_{j\in P}U_j\right)\right).        \tag{6}
$$

分式此次含至多一个本层 $R$，已得界。外读数支撑至多 $|S|+C(1+k)$，故最后一和除以 $2^{|S|}\|F\|_\infty$ 后至多 $\sum_{k\ge1}(C_2\epsilon)^k$。前两项除后之和至多 $\gamma$ 乘本层全部归一边际的上确界。此上确界有限，因 $A$ 有限且分母非零。空支撑至多一，取 $\epsilon$ 使末和小于 $1-\gamma$ 即闭合。

## 4　空间局域性

为说明 (1) 第二行的指数一致性，对两份权在所有子集 $A'$、所有 $i\in A'$ 上的 $|\Delta R_{A',i}|$ 乘 $e^{c\operatorname{dist}(i,B)}$，对边际差除 $2^{|S|}\|F\|_\infty$ 后乘 $e^{c\operatorname{dist}(S,B)}$，取共同上确界 $D_*$。只对非空 $B$ 考虑。先截距离于任意 $M$，故 $D_*$ 有限。两份 (5)、(6) 使用同一展开表和删点次序。

大小 $k\ge1$ 的 $P$ 及新增的所有点到 $i$ 或 $a$ 至多 $C(1+k)$。对分母乘积差逐个望远镜，每个差至多付 $D_*$ 及距离权的损失 $e^{cC(1+k)}$。对更小集边际之差也如此。若被积函数本身变化，则 $P$ 碰 $B$，此时原距离也至多 $C(1+k)$，用两次 (3) 即可。由 (5) 从倒数差到比值差只再付四倍。全体非空项在两式中均至多贡献
$$
          (1+D_*)\sum_{k\ge1}(C_3 e^{C_4 c}\epsilon)^k.
$$
(6) 的前两项只贡献 $\gamma e^{C_5 c}D_*$，常数读数差为零。先取 $c$ 小，再取 $\epsilon$ 小，得 $D_*\le C$，撤去截断。近一对数是 Lipschitz 的，得 (1)。

## 5　每单位体积的解析压力

把有限集按字典序依次加入，令 $A_{<i}$ 为已加入的前驱。对数分解成
$$
       \log Z_A=\sum_{i\in A}
              \log(Z_{A_{<i}\cup\{i\}}/Z_{A_{<i}}).
                                                                    \tag{7}
$$
每项在 (2) 的复球解析、有界。先只留距离 $i$ 至多 $l$ 的前驱，再对 $l=0,1,\ldots$ 作相邻差，第 $l$ 项的球上模至多 $C e^{-cl}$。这也定义无限字典前驱的极限，边界层除以体积消失。对多腿平面波的应用见[有效作用稿](eftvertex.md)。本页仅用一个确定的零场热背景，未把高频源任意放在微观实场上。
