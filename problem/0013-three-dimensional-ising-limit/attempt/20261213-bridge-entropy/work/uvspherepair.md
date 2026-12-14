# 任意磁偶初级标量表的二次收缩整函数

## 1　配分极限

用[逐层稿第 1 节](uvsphereblock.md)的 $Q$、有限表、$O_a^\epsilon$ 和全部候选前提，$1<k_a\le h<2$，选 $3/2<h<2$ 为共同上界，$1<e<3/2$ 为偶传递下指数，可缩小至 $e<h$。只在固定有界区域或三球上计算。取复系数时方差按双线性解释。以下为纸面候选。
$$
      Z(f)=\lim_{\epsilon\downarrow0}
           E_Q\exp(A_\epsilon(f)-E_Q A_\epsilon(f)^2/2)              \tag{1}
$$
存在，是 $L^\infty$ 表的整函数，有界球上极限一致。除第一阶为零、第二阶为零外，各正阶系数由下面的分离点配对核给出。实表时 $Z(f)>0$ 由[实轴上盖和下盖 (3)](uvsphereblock.md)得。允许将表在体积趋零的集合上改为零，或作有界且依测度收敛的改动。

具体记 $U_i=O_{a_i}^\epsilon(x_i)$。令
$$
   J_n^\epsilon(x_1,\ldots,x_n)=
      \sum_{\mathcal P}\ \prod_{ij\in\mathcal P}(-E_Q U_iU_j)\,
                         E_Q\prod_{l\notin\cup\mathcal P}U_l,        \tag{2}
$$
遍历所有部分配对，标签种类省写。存在 $\delta,\zeta>0$ 使
$$
   \boxed{\qquad
       \frac{\|J_n^\epsilon\|_{1+\delta}}{n!}
                            \le C^n n^{-\zeta n},\qquad n\ge1 .
       \qquad}                                                     \tag{3}
$$
对互异位置和足够小 $\epsilon$，$J_n^\epsilon$ 由投影相容不再变，记最终核为 $J_n$。故 (1) 的系数即 $n!$ 除后的 $J_n$ 与表配对再按标签种类求和。允许每套表在分开的区域采用不同截断，只要转到同一有限几何时截断半径一致可比，取球心偏移小于固定倍的内区版本亦可。下文证明 (3)。主要区别于 t1 [热对收缩 (2)][pair] 的地方是双点余项的远传指数 $e$ 可能严格低于插入维数 $h$，单用第三近距离的原估计会多付一个非可积因子。

## 2　局部单双点

固定全局长度单位，距离超过一均截在一。记 $\rho_{ij}=|x_i-x_j|\wedge1$，$r_i$ 为含自己在内第三近的距离，亦截在一，不足三枚取一。只计互异点。将 $\rho_{ij}<\eta\max(r_i,r_j)$ 的两点编成同组，$\eta$ 为充分小的固定数。两半径由 Lipschitz 性可比，近对不竞争，外点距各端至少为该端 $r_i$。其它单独成组。

单点投到半径 $c r_i$ 的外部有 $C r_i^{-h}$ 上盖。对近对，令 $d=\rho_{ij}$，$r=\max(r_i,r_j)$。将 $U_iU_j-E_Q U_iU_j$ 投到半径 $r/10$ 的外部，有
$$
                    C d^{-2h}(d/r)^e .                            \tag{4}
$$
确实两点截断都在 $c d$ 内时，先用互离小球给 $C d^{-2h}$，再用[逐层稿 (1)](uvsphereblock.md) 的偶传递。若 $d\lesssim\epsilon\ll r$，先在 $C\epsilon$ 用 $C\epsilon^{-2h}$，再传出去得到 $C\epsilon^{e-2h}r^{-e}$，不超过 (4)。$r\le C\epsilon$ 时不投影，直接用代表有界。若双点只余一项，则按单点估计。同样 $|E_Q U_i U_j|\le C \rho_{ij}^{-2h}$。

选择投影时，大于 $C\epsilon$ 的 $r_i$ 才投影；单点球取 $\eta r_i/10$，双点球取 $r/10$。$C$ 取相对 $\eta$ 足够大，保证所有已投影的球彼此分离，也不碰未投影的代表支撑。不同未投影者可相交，仅用模上盖。由球面分隔，已投影各组可以同时替换为各自的条件预测。若需为任意可比截断选取 $C$，只用最大截断而未投影的有界性用最小截断。

在 (2) 中先固定所有跨组配对。每条跨组边 $ij$ 都有 $\rho_{ij}\ge c r_i,c r_j$，分配一份 $\rho_{ij}^{-h}$ 给边，一份 $r_i^{-h}$ 给所选的根。剩余双点整组按 (4) 计作一棵双点树，一端为根。其余各点单独作根。于是
$$
 |J_n^\epsilon|\le C^n \sum_{\mathcal F}
        \prod_{ij\in\mathcal F}\rho_{ij}^{-h}
        \prod_{i\in{\rm root}}r_i^{-h}
        \prod_{ij\in I_\mathcal F}
                    (r_i/\rho_{ij})^{h-e}.                         \tag{5}
$$
森林每棵树只有一或两点，$I_\mathcal F$ 是树边中属于原近对的那些，$i$ 在附因子中为根。由近对判定，指定森林已确定哪些边跨组，不必再付额外配对阶乘。这里 (4) 正是 $d^{-h}r^{-h}(r/d)^{h-e}$ 的估计。

## 3　孤立双点与三点相遇不能在同一层重复计费

固定一棵森林，先对每棵双点树把根排在子之前，树间顺序任选。令 $D_i$ 为到全部先前位置的最近距离，截在一，无先前位置时为一。令 $L=n^{-1/3}$，$v(s)=\max(1,L/s)$。记
$$
               m=\# {\rm root},\qquad d_*=\max(3h/2,2h-e)<3 .
$$
(5) 每一项满足
$$
   \boxed{\qquad
      \prod_{ij}\rho_{ij}^{-h}\prod_{\rm root}r_i^{-h}
          \prod_{ij\in I_\mathcal F}(r_i/\rho_{ij})^{h-e}
        \le C^n n^{hm/3}
             \prod_{ij}\rho_{ij}^{-h}\prod_{\rm root}v(D_i)^h
                                  \prod_i v(D_i)^{d_*-h} .
    \qquad}                                                        \tag{6}
$$
证明时先把每个根的 $r_i^{-h}$ 换成 $L^{-h}v(r_i)^h$。近对附因子中大于 $L$ 的部分总计至多 $C^n$。因为近对各根的 $c r_i$ 球互离，故 $\sum_{I_\mathcal F}r_i^3\le C$，而 $\log_+(r_i/L)\le C n r_i^3$。

对 $0<t<L$ 计数。$r_i\le t$ 的根，若 $D_i\le3t$，由 $\prod_{\rm root}v(D_i/3)^h$ 支付。若 $D_i>3t$，它有两个相距它至多 $t$ 的后标，这两后标都满足 $D_j\le t$。不同的这种根彼此相距超过 $3t$，故后标不重复。给两个后标各付 $h/2$ 即够。还有 $ij\in I_\mathcal F$ 在 $\rho_{ij}\le t<r_i/5$ 的附因子，子标 $j$ 有 $D_j\le t$，须再付 $h-e$。这个子标不可能同时是前述后标，因为后标邻近的那个三点组会使它自身第三近距离至多 $2t$，与 $r_j\ge r_i-\rho_{ij}>4t$ 矛盾。在 $r_i/5\le t<r_i$ 的附因子只需固定倍数。故额外支出每标每层至多 $\max(h/2,h-e)$。对 $dt/t$ 积分，$v(D_i/3)\le3v(D_i)$，得 (6)。

反序积分。对根 $v(D_i)^{d_*}$ 可积且积分有统一上盖，因为 $\{D_i<Lt\}$ 的体积至多 $Ct^3$，$0<t<1$。对带父边的子标，$\int_{D_i<Lt}\rho_{\rm parent,i}^{-h}dx_i\le C t^{3-h}$，由球内径向幂的重排或在半径 $t$ 内外拆分直接得到。$d_*-h<3-h$ 故同样有界。将所有指数同时乘 $1+\delta$，只需 $(1+\delta)d_*<3$，仍成立。带 $m$ 棵树的森林至多 $C^n n!/m!$，由先排序再分组并除树的排列数。于是
$$
      \frac{\|J_n^\epsilon\|_{1+\delta}}{n!}
           \le C^n\sum_{m\ge n/2}\frac{n^{hm/3}}{m!}
           \le (C')^n n^{-(1-h/3)n/2}.
$$
这给 (3)。各阶逐点极限加一致可积给 (1)，也给固定任意次 Fréchet 导数的紧幅度一致收敛。对 $L^\infty$ 系数只说有界球上一致，不需要相应球在强拓扑紧。

## 4　微分保留的核

若实 $f$ 已定，$\log Z(f)$ 的一次、二次导数都由 $L^{1+\delta}$ 核积分给出。确实把 (3) 的一或两枚位置保留，其余积分，仍可绝对求和。除以严格正的分母，并在二次导数时扣去一次导数之积即可。记二阶核为 $H_f(x,a;y,b)$，则对分离位置，
$$
             C_f(x,a;y,b)=H_f(x,a;y,b)
                                +\delta_{ab}|x-y|^{-2k_a}          \tag{7}
$$
是实际截断倾斜后的协方差在分离测试上的极限。三球上用弦长。$H_f$ 是可积核，最后一项未在碰撞处指派任意接触常数。[三球 Ward 稿](uvsphereward.md)只在最后一项乘二阶零后才积分。

[pair]: ../../20261212-ising-cft-independent/pair.md


