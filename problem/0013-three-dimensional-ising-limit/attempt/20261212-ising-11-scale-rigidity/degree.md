# 弱相关长条的高阶方差与低阶检验

Lacia，ising-11。动机为 [08 分块检验 (3)–(6)](../20261211-ising-c4-08-even-spectrum/screen/sparse.md)。该稿先对整张表与独立积的密度比作比较。这里另给一种只计最大行和的估计。数学部分为一般概率命题。用在题定三维临界自由态上时，需要逐步核实片迹条件律的交叉比及能量前提。

## 结果

有限表有 $n$ 枚记录 $X_i$，联合律 $\pi$，边际 $\nu_i$，每格允许为标准 Borel 空间。假定对边际积有双向有界的正密度，界可随 $n$ 任意增长。给定其它各站的全部资料，任意两站 $i\ne j$ 的对数交叉比的绝对值至多 $a_{ij}=a_{ji}$。即以 $p$ 表联合密度，略其余变量，几乎处处
$$
 \left|\log \frac{p(x,y)p(x',y')}{p(x',y)p(x,y')}\right|
        \le a_{ij}, \qquad a_{ii}=0,\qquad \delta=\max_i\sum_j a_{ij}.
$$
可以预先给定公共资料 $C$，要求上述上盖对各条件律相同。以下用实或复二次空间均可，$\Pi_S$ 表给出下标集 $S$ 的条件期望，$D_i=1-\Pi_{\{i\}^c}$，$\mathcal H=\sum_iD_i$。$\mathcal P_k$ 是所有至多依赖 $k$ 枚记录的函数的线性和，$P_k$ 是到它的正交投影。给定 $C$ 时每项还可任读 $C$。$0\le k<n$。

存在数值常数 $c,C_0>0$，若 $(k+1)^3\delta\le c$，则
$$
 \boxed{\quad
       \|(1-P_k)F\|_\pi^2\le
        \frac{2}{k+1}\sum_i\|D_i F\|_\pi^2
                      + C_0(k+1)^3\delta\|F\|_\pi^2 .
       \quad}                                                       \tag{1}
$$
若 $F\perp\mathcal P_k$，可在缩小 $c$ 后去掉末项，将 $2$ 换成 $3$。另有
$$
 \boxed{\quad
       \|P_k F\|_\pi\le (2n+2)^{k+1}e^{k\delta/2}
                      \max_{|S|\le k}\|\Pi_S F\|_\pi .
       \quad}                                                       \tag{2}
$$
(2) 甚至无须 $\delta$ 小。两式都不要求 $n\delta$ 有界。对有上确界限制的检验，末节 (11) 另给投影在有界函数上的增长估计。

## 积掉坐标

设 $\delta$ 足够小。对任意一部分坐标积分，保留坐标的交叉比有共同上盖表
$$
               A'=A+4 A^2+4^2 A^3+\cdots,\qquad A=(a_{ij}).
                                                                    \tag{3}
$$
只读非对角元。事实上在一枚待积坐标 $j$ 上将四个联合密度记为 $p_{00},p_{10},p_{01},p_{11}$，两保留坐标是 $i,l$。逐点 $p_{11}$ 与 $p_{00}fg$ 之比由 $e^{\pm a_{il}}$ 夹住，$f=p_{10}/p_{00}$，$g=p_{01}/p_{00}$。以 $p_{00}$ 归一作概率，$\log f,\log g$ 的振荡至多 $a_{ij},a_{jl}$，故
$$
 |\log E(fg)-\log E f-\log E g|\le4a_{ij}a_{jl}.
$$
例如在 $f^s g^t$ 倾斜下积分对数配分的混合二阶导，其绝对值至多两振荡之积。逐次消元时更新 $a_{il}\mapsto a_{il}+4a_{ij}a_{jl}$。各项可按有向路径展开，新项的路径在 $j$ 处拼合，$j$ 在该路径的内部只出现一次且是最后消去的内部点。各次展开不重计同一路径，故有 (3)。在消元前还可以把各站先限制到任意正质量事件。特别 $\max_i\sum_{l\ne i}a'_{il}\le2\delta$。

任一完整条件律下 $i$ 站分布与 $\nu_i$ 的密度比在 $[e^{-\delta},e^\delta]$。这是逐个改变其余坐标后对相对比值积分，再对图样平均。条件资料减少时仍成立。又 $\pi_S\otimes\pi_{S^c}$ 对 $\pi$ 的密度在 $e^{\pm |S|\delta}$ 内，因为两整组的交叉比按每对坐标变更求和，至多 $|S|\delta$。后两句不要求 $\delta$ 小。

## 把条件坐标变换到固定边际

先令每格有限。按 $1,\ldots,n$ 的顺序边际，记第 $j$ 枚坐标给定此前坐标的分布为 $\lambda$。给相对任意基准概率 $\nu$ 的密度 $p_\lambda$，置 $h_\lambda=\sqrt{p_\lambda}$，将 $f$ 送到
$$
   V_{\lambda,\nu} f
       =\mathcal R_{h_\lambda}(h_\lambda f),\qquad
   \mathcal R_h=I+K_h+\frac{K_h^2}{1+\langle1,h\rangle},
                    \qquad K_h=|1\rangle\langle h|-|h\rangle\langle1|.
$$
这是从 $L^2(\lambda)$ 到 $L^2(\nu)$ 的酉，$\mathcal R_h h=1$，在 $1,h$ 正交补上为恒等。因而 $V_{\lambda,\nu}1=1$。若两份 $\lambda,\lambda'$ 的对数密度相差至多 $\epsilon\le1$，则对同一个函数有
$$
 \|(V_{\lambda,\nu}-V_{\lambda',\nu})f\|_{L^2(\nu)}
       \le C\epsilon\inf_c\|f-c\|_{L^2(\lambda')}.
                                                                    \tag{4}
$$
由平方根密度和上面秩二式直接得出，对 Hilbert 值函数同样成立。这里 $c$ 可为该 Hilbert 空间中的任意常向量。

从 $j=n$ 到一依次用 $V_{\lambda,\nu_j}$，此前坐标看成参数，以后的坐标看成固定 Hilbert 因子。写 $F^{(n)}=F$，每步给 $F^{(j-1)}$，最终有酉 $U F=F^{(0)}$。未变换的前 $j$ 坐标服从真实边际 $\pi_{[j]}$，余下服从各自 $\nu_i$ 的乘积。令 $b_i^{(j)}$ 是在该步 $F^{(j)}$ 的第 $i$ 枚记录热浴损失范数，$i\le j$。有
$$
       |b_i^{(j-1)}-b_i^{(j)}|
                   \le C a'_{ij}\big(b_i^{(j)}+b_j^{(j)}\big),
                              \qquad i<j.                            \tag{5}
$$
固定其它前段坐标后，第 $i,j$ 两枚的剩余律相对两边际积在 $e^{\pm a'_{ij}}$ 内。先把第 $j$ 枚变换中的 $\lambda$ 换成这份二站律的 $j$ 边际 $\lambda'$。取不读 $i$ 的最佳逼近误差时，该变换不依赖 $i$，所得正是原函数在这份乘积律下的最佳误差。与原律下的 $b_i$ 相差至多 $C a'_{ij} b_i$。由 (4)，换回 $\lambda$ 只多付 $C a'_{ij}b_j$，因为给定 $i$ 的 $j$ 条件律与 $\lambda'$ 在同一上下界内。对全部参数取平方和即得 (5)。

设 $b_i=b_i^{(n)}$，$t_i=\max_{j\ge i} b_i^{(j)}$。有
$$
 |b_i^{(i)}-b_i|\le C\sum_{j>i} a'_{ij}(t_i+t_j),\qquad
            t_i\le b_i+C\sum_{j>i}a'_{ij}(t_i+t_j).
$$
行和列和都至多 $2\delta$，故 $\|t\|_{\ell^2}\le2\|b\|_{\ell^2}$，且 $\|(b_i^{(i)}-b_i)_i\|_{\ell^2}\le C\delta\|b\|_{\ell^2}$。$b_i^{(i)}$ 恰是 $U F$ 在独立积上的第 $i$ 枚热浴损失范数，因为后续变换与该独立坐标上的投影交换。用 $\mathcal N$ 表独立积的热浴和，得到
$$
 \boxed{\quad
   (1-C\delta)\langle F,\mathcal H F\rangle
     \le\langle U F,\mathcal N U F\rangle
     \le(1+C\delta)\langle F,\mathcal H F\rangle .
       \quad}                                                       \tag{6}
$$
这一酉不保留依赖坐标的个数。还须分别定位 $\mathcal P_j$。

## 原坐标低阶函数的能量上盖

以下同时对原表及其全部边际作归纳。每一份条件交叉比均由 (3) 控制，单站相对于原边际仍在 $e^{\pm\delta}$ 内。若 $F\in\mathcal P_l$，则
$$
           \langle F,\mathcal H F\rangle\le l e^{C l\delta}\|F\|^2.
                                                                    \tag{7}
$$
在边际上 $\mathcal H$ 换成对应边际的热浴和。为证上盖，置 $\partial_i=1-E_{\nu_i}$，只对第 $i$ 个变量按**无条件**边际取均值。把 $\partial_i F$ 看成其余变量上的 $L^2(\nu_i)$ 值函数，至多依赖 $l-1$ 枚坐标的线性和。以 $e_i=\|D_i F\|^2$ 记原能量项。令 $e_j^{(-i)}$ 表积掉第 $i$ 枚的边际律中的第 $j$ 项，允许 Hilbert 值。
$$
 \begin{aligned}
       \|\partial_i F\|^2_{\pi_{-i}\otimes\nu_i}&\le e^\delta e_i,\\
       \Re\langle D_i F,D_j F\rangle
          &\le e^{C\delta}\,e_j^{(-i)}(\partial_i F)
                            + C a'_{ij}(e_i+e_j),\qquad i\ne j .
 \end{aligned}                                                       \tag{8}
$$

首行取最佳常数即可。次行在给定其它坐标后的二站律上证明。记其两边际为 $\lambda_i,\lambda_j$。先把函数减去二站常数，剩余平方范数至多 $C(e_i+e_j)$ 的相应条件值，可由两边际积下的两项方差控制再用密度比较。把左端两个热浴投影及内积换成该独立积时，误差至多 $C a'_{ij}$ 乘此平方范数。具体地，条件均值与相应边际均值的差是对函数乘密度减一积分，算子误差至多 $C a'_{ij}$。积下所得恰是到单站函数之和的距离平方。再换 $\lambda_i$ 为 $\nu_i$，用两律比较上盖该距离平方，只多付 $e^{C\delta}$，新距离是 $\partial_i F$ 在 $\nu_i\otimes\lambda_j$ 下只去掉第 $j$ 枚均值的范数。对条件积分即得 (8)。

令 $A_l$ 为 (7) 的能量比共同上盖。常数给 $A_0=0$。将 $\|\mathcal H F\|^2$ 展开后用 (8)，每个 $i$ 固定时对 $j$ 的和用 $l-1$ 的归纳假设。得到
$$
     \|\mathcal H F\|^2
          \le (1+C\delta+e^{C\delta} A_{l-1})
                                      \langle F,\mathcal H F\rangle .
$$
再用 Cauchy，取 $A_l=1+C\delta+e^{C\delta}A_{l-1}$ 即给 (7)。

## 嵌套子空间的斜率

在独立积上 $\mathcal N$ 的第 $j$ 特征空间是恰有 $j$ 枚非常数因子的直和。记特征投影为 $Q_j$，相应取 $Q_{\le j},Q_{>j}$。由 (6)–(7)，在 $U\mathcal P_j$ 上 $\mathcal N$ 的期望商至多 $j+\epsilon_j$，其中 $\epsilon_j=C j^2\delta$，$j\le k$。令 $c$ 足够小使 $\epsilon_j\le1/2$。

$Q_{\le j}$ 在 $U\mathcal P_j$ 上为单射，因正交补上 $\mathcal N\ge j+1$。两个空间有相同有限维数，这来自所有字母组合都有正概率和独立积上的直和分解。因此 $U\mathcal P_j$ 是一枚算子 $T_j:Q_{\le j}\to Q_{>j}$ 的图。特别
$$
            \|T_j Q_j\|^2\le \epsilon_j/(1-\epsilon_j).
$$
由 $U\mathcal P_{j-1}\subset U\mathcal P_j$ 有
$$
            T_j Q_{<j}=(Q_{>j}-T_jQ_j)T_{j-1}.
$$
右边括号的范数平方至多 $1+\|T_jQ_j\|^2$，这是两正交输入块的行算子。故
$$
     1+\|T_j\|^2\le(1+\|T_j Q_j\|^2)(1+\|T_{j-1}\|^2),\qquad
               \|T_k\|^2\le \exp(C k^3\delta)-1 .                   \tag{9}
$$
独立积下以 $Q_{\le k} U F+T_k Q_{\le k}U F$ 作逼近，图偏移由 (9) 控制，高端平方至多 $\langle U F,\mathcal N U F\rangle/(k+1)$。按 $(a+b)^2\le(3/2)a^2+3b^2$ 和 (6) 得 (1)。若单用第 $j$ 级的能量而不用整个嵌套关系，这里可能浪费随 $j$ 增长的因子。

## 一般记录与低阶展开

对每站先取任意有限分划。为控制两个分划记录在给定其余分划原子后的交叉比，可在每个其余站限到指定原子后用 (3) 积掉，最后将两站上的交叉不等式按各自四个原子积分。所得表的对应上盖由 $A'$ 控制。在有限表上重作以上推理，允许把数值常数通调一次。再取各站的递增生成分划，对有限联合表的条件期望用二次鞅收敛。有限表的低阶空间包含在原低阶空间内，有限表总热浴对每枚确定向量的条件近似趋于原值，故 (1) 成立。对给定资料的版本逐纤维使用即可，或在积分中用同一批分划与可测的有限表投影。只要 $n$ 有限，由 $\pi$ 和独立积范数等价，$\mathcal P_k$ 闭。

为证 (2)，任取 $G\in\mathcal P_k$。以独立图样 $x'$ 为锚，对函数 $G$ 作逐坐标取差展开，
$$
       G(x)=\sum_{|S|\le k}\ \sum_{T\subset S}(-1)^{|S|-|T|}
                        \int G(x_T,x'_{T^c})\,d\pi(x').
                                                                    \tag{10}
$$
对每份依赖至多 $k$ 枚坐标的函数，超出该集合的高阶差恒零，故等式精确。每项在 $\pi$ 下的二次范数至多 $e^{k\delta/2}\|G\|_\pi$，由 (3) 后的联合律比较及 Jensen。这一展开可用在 $G=P_k F$，与 $F$ 配对后给 (2)。有公共资料时取 $x'$ 服从相同资料的条件律，次数表与系数不依赖该资料，逐项的二次范数在整个联合律中同样有界。

本页证明按有限表的算子范数、矩阵行和与逐纤维条件律计算。局域网与具体 Ising 资料需另落实假设，特别不能把条件最大相关系数的小量直接当作对数交叉比。没有证明仅有低阶检验时对能量不受控的向量也成立。

## 有限高度检验

对 (1) 所用的 $P_k$ 还能控制高度。若 $F^0$ 有界，$G=P_kF^0$，则
$$
  \boxed{\quad
    \|G\|_\infty\le(2n+2)^{k+1}\, 4^{k+1} k!\,
                              e^{C(k+1)^2\delta}\|F^0\|_\infty .
        \quad}                                                      \tag{11}
$$
在 (10) 中每一项也各有 (11) 去掉 $(2n+2)^{k+1}$ 后的上盖。此项不需 $(k+1)^3\delta$ 的小量。仅将 (1) 的酉近似换成上确界近似没有这样的推论。

设 $\|F^0\|_\infty=1$。对 $0\le l\le k$ 记
$$
       B_l=\max_{|S|=l}\mathop{\mathrm{ess\,sup}}_{x_S}
             \|G(x_S,\cdot)\|_{L^2(\pi(\cdot\mid x_S))}.
$$
$B_0\le1$。在给定 $x_S$ 的剩余空间中，$G(x_S,\cdot)$ 到 $\mathcal P_{k-l}$ 的正交投影与 $F^0(x_S,\cdot)$ 的相同，范数至多一。因为任意剩余至多 $k-l$ 站函数乘上 $S$ 上任意有界函数属于原来的 $\mathcal P_k$。可用可数稠密测试确定几乎处处的条件投影。

另取锚 $y_S$。在剩余变量 $z$ 上有
$$
     \sum_{T\subset S}(-1)^{l-|T|}
                      G(x_T,y_{S\setminus T},z)\in\mathcal P_{k-l}.
$$
事实上逐个依赖集合展开，缺少 $S$ 任一坐标的项都相消。应取 $x_S,y_S$ 几乎处处的版本，按联合律与边际积等价即可。因此 $G(x_S,\cdot)$ 的正交余部由所有 $T\subsetneq S$ 的切片控制。对每项先按 $\pi(dz\mid x_S)$ 取平方范数，再对 $y_{S\setminus T}$ 按给定 $x_T$ 的条件边际积分。由 (3) 后的比较，$z$ 和 $S\setminus T$ 给定 $T$ 后的实际联合律只与该积分律相差 $e^{\pm l\delta}$，也可直接比较两份 $z$ 的条件律。用 Minkowski 可得
$$
         B_l\le 1+ e^{l\delta}\sum_{j=0}^{l-1}\binom lj B_j
               \le 4^{l+1} l!\,e^{l(l+1)\delta}.
$$
末步归纳用 $\sum_{i\ge1}4^{-i}/i!<1/2$。在 (10) 中，对 $x_T$ 固定取剩余的无条件边际期望，按 (3) 后再付 $e^{l\delta}$，给出 (11)。

特别按 [08 分块检验 (1)–(2)](../20261211-ising-c4-08-even-spectrum/screen/sparse.md) 的高度约定，设 $k\log(2n+2)=o(N)$、$k^3\delta=o(1)$、$k\to\infty$。若 $F=\Pi_E z$ 的能量和为 $o(k)$ 且 $\|F\|_2=O(1)$，则给定固定精度 $\epsilon>0$ 可先取 $F^0$ 使 $\|F-F^0\|_2\le\epsilon$，$\|F^0\|_\infty\le e^{A_\epsilon N}$。由 (1) 得
$$
                   \|F-P_kF^0\|_2\le\epsilon+o(1).
$$
(10) 的每项可按共同常数归一到二次范数一的球内，并有上确界 $e^{(A_\epsilon+1)N}$。若对任意这样的至多 $k$ 枚坐标及公共资料的读数有 $O(e^{-\nu_\epsilon N})$ 检验，$\nu_\epsilon>0$，则总配对仍趋零。此后才恢复 $F$ 并送 $\epsilon\downarrow0$。因此无需截断误差也带有负幂，且无需把整张条件律相对独立积的常数放到任何一项前面。
