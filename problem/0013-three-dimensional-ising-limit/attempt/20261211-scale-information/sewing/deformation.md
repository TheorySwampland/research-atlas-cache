# 稀疏直线胞列的所有空带同时变速

ising-04，Lacia。采用[长串稿 (1)–(6)](corridor.md)的模型、切线输入、标号作用量证明与共同站镜。这里给出[可变层距 (1)](../band/speed.md)的一项局部版本。对整条稀疏直线胞列，速度代价可以只放在实际的胞间空带上，且总量相对于整串倾斜熵有严格小因子。保留变形后同一实势的精确压强时，一阶响应的校正再多一个小因子。此处需要各个胞刚性移动，不能用来估计胞内变形。结果不涉及复根的速度。

## 几何与结论

固定题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任一实际切线，第三坐标为时间。有限多个半宽至多 $l$ 的胞中心按时间排列在同一条直线上。各胞用中心前后各 $l$ 的时间区间包住。相邻区间之间的空带初长 $D_e\ge D\gg l$，下标 $e$ 表示第 $e$ 胞与第 $e+1$ 胞之间。任意同时改为 $r_e D_e$，先要求 $r_e\ge1/2$，记 $d_e=r_e-1$。不改变胞内相对位置。设 $J$ 为同时翻号与经过该直线的第一坐标镜像的复合。用
$$
           \beta=2a_*+\eta>1,\quad
        1<\gamma<\gamma_0<\beta,\qquad
                      \vartheta=(l/D)^\beta
$$
及[长串稿的指数选取](corridor.md#结论)。常数不依赖胞数、各空带长短与实势，可依赖这些指数。

以 $\mu_i$ 记第 $i$ 个胞的未倾斜局部律。局部资料取由该胞内紧支连续柱读数生成的可测信息，可含相应的锐迹。把不同位置的胞记录按平移认同，$\Lambda_r(f)$ 表示新几何下实读数 $f=\sum_i f_i$ 的对数指数矩。$Q_r^f$ 为对应真倾斜概率，$\mathbf1$ 为原几何。要求每项 $f_i$ 是本胞内 $J$ 不变的实势。可取实磁窗读数，此时窗对第一坐标镜奇。比较势 $g=\sum_i g_i$ 只需各项在本胞内，可以没有镜像奇偶。先取有界势，也允许每项一切实指数矩有限。写
$$
 \begin{aligned}
   F_i&=\frac{e^{f_i}}{\mu_i(e^{f_i})},\qquad
    v_i=\mu_i|F_i-1|,\qquad S_i=\mu_i(F_i\log F_i),\\
   S&=E_{Q_{\mathbf1}^f}f-\Lambda_{\mathbf1}(f),\qquad
   H_e=-\partial_{r_e}\Lambda_r(f)\big|_{\mathbf1}.
 \end{aligned}
$$
均值、方差使用认同后的局部记录。下列两组固定权只用原几何的单胞资料，
$$
 \begin{aligned}
   w_e&=\sum_{i\le e<j}\frac{v_i v_j}{(j-i)^{2\gamma}},\\
   W_e&=\sum_{\substack{i\ne j\\ i-|i-j|\le e<i+|i-j|}}
                         \frac{v_j^2}{|i-j|^{2\gamma}} .
 \end{aligned}
$$
其中 $W_e$ 对有序对计数。$w_e\le W_e$，$\sup_e W_e\le C$，因为每个间距 $m$ 最多有 $4m$ 对贡献且 $v_j\le2$。以下将证明
$$
       \sum_e W_e\le C\sum_i v_i^2\le C'\sum_i S_i\le C''S .        \tag{1}
$$
有同时成立的压强与变分估计
$$
 \boxed{\begin{aligned}
    |H_e|&\le C\vartheta^2 w_e,\\
 \left|\Lambda_r(f)-\Lambda_{\mathbf1}(f)+\sum_eH_e d_e\right|
                   &\le C\vartheta^2\sum_e w_e\,d_e^2/r_e,\\
   \Lambda_r(g)&\ge \Lambda_r(f)+E_{Q_{\mathbf1}^f}(g-f)
                -C\vartheta^4\sum_e W_e\min(1,d_e^2).
 \end{aligned}}                                                    \tag{2}
$$
因此有只依原表与 $f$ 的 $A_e,B_e\ge0$，对所有准许的 $g,r$ 成立
$$
 \boxed{\begin{aligned}
  \Lambda_r(g)&\ge \Lambda_{\mathbf1}(f)+E_{Q_{\mathbf1}^f}(g-f)
                   -\sum_e[(r_e-1)A_e+(r_e^{-1}-1)B_e],\\
        A_e-B_e&=H_e,\qquad
        A_e+B_e\le C(\vartheta^2w_e+\vartheta^4W_e),\\
             \sum_e(A_e+B_e)&\le C'\vartheta^2 S .
 \end{aligned}}                                                    \tag{3}
$$
确实 $\min(1,d^2)\le 2d^2/(1+d)$ 对 $d\ge-1/2$ 成立。取 $B_e=|H_e|+C(\vartheta^2w_e+\vartheta^4W_e)$，$A_e=B_e+H_e$，利用 $r+r^{-1}-2=(r-1)^2/r$。若空带内速度不均匀，把两份质量均匀放在该带，逆速度平均由总长度比的倒数下盖。在胞上速度须为一，空带外侧无读数的两条射线上不需要放任何质量。

对任意实数列 $b_e$ 与胞内相加实读数 $G$，还有
$$
 \left|\left.\partial_s\right|_0 E_{Q_{\mathbf1+sb}^f}G\right|^2
    \le C\vartheta^4\operatorname{Var}_{Q_{\mathbf1}^f}(G)
                                             \sum_e W_e b_e^2 .    \tag{4}
$$
在 (2) 末行取 $g=f+s t G$，比较二次系数后优化实数 $t$ 即得。所用导数的存在也见下文。

## 两个标号的长度导数

归一化压强的展开为
$$
 \log E_r\prod_i[1+\lambda_i(F_i-1)]
          =\sum_{\mathbf n} c_{\mathbf n}(r)\lambda^{\mathbf n}.
$$
单胞一次归一使所有只含一枚标号的系数消失。多重指数 $\mathbf n$ 的标号集记为 $I(\mathbf n)$，次数 $k=|\mathbf n|$。系数只依赖标号凸包内的空带。下文也可将任何 $F_i$ 换成非负、有均值一的本胞 $J$ 不变记录，例如事件指标除以概率。此时按替换后的 $F_i$ 计算 $v_i$。

固定两枚标号 $i,j$，$m=|i-j|\ge1$。给定包含两者的下标区间 $I$，长度至多 $2m+1$。取任意一组满足 $\{i,j\}\subset I(\mathbf n)\subset I$ 的 $k$ 次项。沿 $r+s b$ 变形，$B=\max_{e,e+1\in I}|b_e|$。存在常数 $C_0$ 使对 $q=0,1,2$ 都有
$$
 \sum_{\mathbf n\ {\rm 所取}}
   \left|\partial_s^q c_{\mathbf n}(r+s b)\big|_0\right|
       \le (C_0\vartheta)^k v_i v_j m^{-2\gamma} B^q .              \tag{5}
$$
$q=0$ 时末因子取一。下证中只需让 $C_0\vartheta\le1/2$，故总次数至少 $p\ge2$ 的部分可用 $2(C_0\vartheta)^p$。

### 实长度下的系数

按[长串稿的最后求和](corridor.md#空间衰减与长串)，实长度、$r_e\ge 3/8$ 时，所有含两枚标号的系数绝对和可估。具体在初次固定宽度投影后，中心化变量 $U_i$ 满足 $\|U_i\|_\infty\le C\vartheta v_i$。在该稿证明中把每个 $U_i$ 换为 $(c_*/\vartheta)U_i$，取固定 $c_*>0$ 充分小，使局部初始作用量仍低于收敛阈值。投影不改变各子表的期望，故相应形式幂级数的第 $k$ 次项乘了 $(c_*/\vartheta)^k$。用该稿的 $\beta'=\gamma_0$ 得
$$
              \sum_{\mathbf n\ {\rm 所取}} |c_{\mathbf n}(r)|
               \le (C_1\vartheta)^k v_i v_j m^{-2\gamma_0}.         \tag{6}
$$
不需要未投影的 $1+(c_*/\vartheta)(F_i-1)$ 为正。切线中先对有界连续柱函数在格上证明并取极限。固定次数与有限表下每个系数为有限个子表期望的多项式，再按[长串稿 (2)](corridor.md#结论)或逐次条件投影的一次范数界传到一般局部记录。

### 复长度下的粗上盖

只需 $B=1$。固定 $k$，每个系数在 $|s|\le 1/4$ 的邻域内全纯，且有
$$
    \sum_{\mathbf n\ {\rm 所取}}\sup_{|s|\le1/4}|c_{\mathbf n}(r+s b)|
             \le (C_2 k m)^k\vartheta^k v_i v_j .                   \tag{7}
$$
这里只对单个系数用复长度，整串复压强无须选择对数分支。

为证 (7)，用[时间面 Markov 与正半群](../../20261211-tangent-uniqueness/fk/single.md)。在每个胞中心前后 $D/16$ 各取一张时间面，中间插入 $F_i-1$。这段双线性形式在两面 $L^2$ 间的算子范数至多 $C\vartheta v_i$。确实，在原格将 $F_i-1$ 投到同心半宽 $D/32$ 的盒外部，[长串稿 (5)](corridor.md#先投影到固定宽度)给出相同上确界，其余两面读数用 Cauchy–Schwarz。取极限后先得对连续有界面读数的估计，再由稠密性确定该算子。两个插入段之间的自由时间转移在 $|s|\le1/4$ 仍有正实部长，故是全纯压缩。跳过若干胞也成立。每个子表的中心化乘积矩因而有上盖 $\prod_{i\ {\rm 在子表}} C\vartheta v_i$。

写形式对数 $\log(1+Z)=\sum_{a\ge1}(-1)^{a-1}Z^a/a$，$Z$ 的每项是一份非空子表的中心化矩。总次数 $k$ 的有序分解由 $k$ 个标号位和相邻位之间的分段给出，每段内取升序即可。区间标号数至多 $2m+1$，总数不超过 $(2m+1)^k 2^k$。两枚指定标号各保留一次 $v_i,v_j$，其它按二上盖，得 (7)。

### 由实上盖恢复导数

取各项符号使相应第 $q$ 阶导数在零点同号，合为一个全纯函数。其在 $[-1/8,1/8]$ 上的上盖为 (6)，在 $|s|\le1/4$ 的上盖为 (7)。取
$$
                        N=\lceil C_3 k\log(2 k m)\rceil
$$
的原点 Taylor 截断，$C_3$ 足够大。由 Cauchy 的几何余项，截断后在实区间上的误差至多 (6)，在零点前两阶导数完全相同。用区间上的多项式 Markov 不等式，导数至多 (6) 乘 $C N^{2q}$。用 $\gamma_0>\gamma$ 吸收 $\log^4(2m)$，只依赖 $k$ 的多项式和对数可吸收入常数的 $k$ 次幂，得到 (5)。

## 压强与边际的变化

令所有 $\lambda_i=1$。对压强本身按最左与最右标号 $i,j$ 分组，用 $I=[i,j]$。单带导数只有 $i\le e<j$ 才出现，用 (5) 求和得 (2) 首行。对每组记 $M=\max_{i\le e<j}|d_e|$。$M\le1/2$ 用 (5) 沿线段作二阶 Taylor，$M>1/2$ 用两端的零阶和原点一阶上盖。因此该组余项至多
$$
    C\vartheta^2 v_i v_j (j-i)^{-2\gamma}
              \max_{i\le e<j} d_e^2/r_e .
$$
这是因为 $M>1/2$ 时 $1+M\le C M^2/(1+M)$。把最大值改成和即得 (2) 第二行。上述证明在收尾几何中只用各空带实长度不小于 $D/2$。因此 (2) 与 (3) 也允许部分 $r_e<1/2$，只要仍有 $r_eD_e\ge D/2$。此时对收尾零阶项直接用最小间距，不对很小的 $r_e$ 取长度导数。

暂时把每个胞的 $J$ 不变资料限制到有限分割，略去单胞零概率原子，令势在这些记录上取值。记 $\pi_{r,i}$ 为 $Q_r^f$ 在第 $i$ 胞的边际，$\widehat\mu_i=F_i\mu_i$。计算
$$
       \frac{\pi_{r,i}(x)}{\widehat\mu_i(x)}
       =\frac{E_r[\mathbf1_{\{x_i=x\}}\prod_{j\ne i}F_j]}
                    {\mu_i(x)\,E_r\prod_j F_j} .
$$
取对数时只有含标号 $i$ 的项有贡献。对每一项取离 $i$ 下标最远的另一标号 $j$，并列时固定规则。于是支撑在 $I_{ij}=[i-|i-j|,i+|i-j|]$ 中，截到原表。分子与分母各用 (5)，两种情况下都用 $v_i\le2$。得
$$
 \begin{aligned}
    \left\|\log(\pi_{r,i}/\widehat\mu_i)\right\|_\infty
                                         &\le C\vartheta^2,\\
    L_i:=\left\|\log(\pi_{r,i}/\pi_{\mathbf1,i})\right\|_\infty
       &\le C\vartheta^2\sum_{j\ne i}
        \frac{v_j}{|i-j|^{2\gamma}}
          \min\left(1,\max_{e,e+1\in I_{ij}}|d_e|\right),\\
                 \sum_i L_i^2
       &\le C\vartheta^4\sum_e W_e\min(1,d_e^2).
 \end{aligned}                                                      \tag{8}
$$
第二行在小变化时用一阶导数，大变化时用零阶。末行以 $|i-j|^{-2\gamma}$ 为权作 Cauchy–Schwarz，再用最大值平方不超过平方和。这解释了 $W_e$ 为何向两边加宽。

## 任意胞内倾斜下的方差比较

对实势 $f$ 作任意大小的改变，只要仍分成各胞 $J$ 不变实势之和。以下常数对所有这些改变一致。简写 $Q=Q_r^f$，$\pi_i=\pi_{r,i}$。对任意胞内相加的实函数 $h=\sum_i h_i$，在这份有限记录上有
$$
  \begin{aligned}
      \operatorname{Var}_{Q}(h)
              &=(1+O(\vartheta^2))\sum_i\operatorname{Var}_{\pi_i}(h_i)\\
              &=(1+O(\vartheta^2))\sum_i\operatorname{Var}_{\widehat\mu_i}(h_i).
  \end{aligned}                                                      \tag{9}
$$
给定 $i\ne j$，令 $\pi_{ij}$ 是这两胞在 $Q$ 下的联合律。则
$$
 \left\| \pi_{ij}/(\pi_i\pi_j)-1\right\|_\infty
                         \le C\vartheta^2 |i-j|^{-2\gamma}.          \tag{10}
$$
事实上置 $Z(U,V)=E_r[U_iV_j\prod_{k\ne i,j}F_k]$，$A,B$ 为两胞各自一枚原子指标除以本胞未倾斜原子概率。在该原子对上，(10) 中的密度之比恰为
$$
                \frac{Z(A,B)Z(F_i,F_j)}{Z(A,F_j)Z(F_i,B)} .
$$
四份归一期望均为正，由绝对收敛对数展开可知。取对数后仅同时含 $i,j$ 的项留下，其上盖由[长串稿 (1) 的全标号绝对和](corridor.md#空间衰减与长串)给出。故 (10) 成立。其它胞可指定记录，只须把其 $F_k$ 也换成归一化指标。

令 $a_i^2=\operatorname{Var}_{\pi_i}(h_i)$。将 $h_i,h_j$ 各减其在 $\pi_i,\pi_j$ 下的均值后代入 (10)，得
$$
       |\operatorname{Cov}_Q(h_i,h_j)|
                     \le C\vartheta^2 |i-j|^{-2\gamma} a_i a_j .
$$
对全部 $i\ne j$ 求和，使用 $2a_i a_j\le a_i^2+a_j^2$，得 (9) 首行。第二行用 (8) 首行和方差是减任意常数后二次矩的下确界。

取 $r=\mathbf1$，把 $f$ 改为 $t f$，用 $h=f$。对 (9) 积分，以 $S=\int_0^1 t\,\operatorname{Var}_{Q_{\mathbf1}^{t f}}f\,dt$ 及各胞同式得
$$
                     S=(1+O(\vartheta^2))\sum_i S_i .
$$
再用 $v_i^2\le2 S_i$ 和每个有序对最多计 $2|i-j|$ 次即可得 (1)。

## 校正一阶响应

先取 $g$ 也是逐胞 $J$ 不变，$h_i=g_i-f_i$。沿 $f+t h$ 使用 (9) 与 (8) 首行。中间倾斜的单胞律与 $\pi_{r,i}$ 按 $e^{t h_i}$ 再倾斜的律有统一上下密度比。故有一致的 $0<c<1$ 使
$$
 \begin{aligned}
  \Lambda_r(g)-\Lambda_r(f)-E_{Q_r^f}h
   &=\int_0^1(1-t)\operatorname{Var}_{Q_r^{f+t h}}h\,dt\\
   &\ge c\sum_i
             [\log\pi_{r,i}(e^{h_i})-\pi_{r,i}(h_i)] .
 \end{aligned}
$$
取 $\vartheta$ 充分小。因 (8) 中 $\sup_i L_i\le C\vartheta^2$，可定义概率
$$
           \widetilde\pi_i=\pi_{r,i}
                       + c^{-1}(\pi_{\mathbf1,i}-\pi_{r,i}) .
$$
其相对于 $\pi_{r,i}$ 的密度与一之差至多 $C L_i$，故相对熵至多 $C' L_i^2$。逐胞用此概率试验右边的对数指数矩，得到
$$
   \Lambda_r(g)\ge\Lambda_r(f)+E_{Q_{\mathbf1}^f}h
                                           -C\sum_i L_i^2 .
$$
结合 (8) 即为 (2) 末行。有限表上这些不等式均不依赖分割的大小。按截断和有限值逼近传到有一切实指数矩的胞内读数，固定有限胞数时可用 Hölder。长度导数可由 (5) 的绝对收敛或复时间面插入公式逐项传递。后者对 $G e^f$ 也适用，只需在一份插入中把 $e^{f_i}$ 换成 $G_i e^{f_i}$，所用有号函数可分正负部。对无逐胞 $J$ 对称的 $g$，整体联合律同时施加 $J$ 不变，且 $Q_{\mathbf1}^f$ 也不变。将 $g$ 换成 $(g+g\circ J)/2$ 保持旧期望且只会降低新压强，即得一般情形。导数 (4) 的期望同样可先把 $G$ 对称化。

## 首个互胞项

第二次项恰为 $\sum_{i<j}\operatorname{Cov}_r(F_i,F_j)$。把
$$
    \Lambda_r(f)-\sum_i\log\mu_i(e^{f_i})
             -\sum_{i<j}\operatorname{Cov}_r(F_i,F_j)
$$
当作实函数，(2) 前两行的导数与余项上盖均可把 $\vartheta^2$ 换成 $\vartheta^3$，因为 (5) 只需从三次起求和。若改减 $\sum_{i<j}\log E_r F_iF_j$，则扣掉所有只含两枚标号的项，同样成立。更一般地，按标号集合用子表容斥扣掉至多 $p$ 枚标号的全部作用，固定 $p\ge2$ 时余项费用为 $C_p\vartheta^{p+1} w_e$。这些是固定实势的压强估计。相减后的函数未证凸，不能把 (2) 末行直接用于它。

镜奇条件先把单胞外投影从首磁荷改进到 $\vartheta$，再经两个标号得到 $\vartheta^2$。两胞实相互作用未必为零，(3) 第一行在任一空带的双侧导数强制 $A_e-B_e=H_e$。若欲继续降低总费用，须有实际读数的额外相消或先精确保留相互作用。以上不比较两份不同切线，也没有得到全部格距的 Comparator C。
