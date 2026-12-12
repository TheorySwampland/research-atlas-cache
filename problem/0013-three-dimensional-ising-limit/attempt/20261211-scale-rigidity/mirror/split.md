# 一套固定折线分支的磁荷重叠

以下采用 t13s 的[保序分解][partition]和[共同质量损失][tree]。那里已经能用非线性平滑分支把两层磁响应分开。10 端另有[折点递推][threshold]、[有限割线][secant]和[三路分支][branch]。此处的改动是把全部树层、全部父节点、全部切线的读数**预先固定**，只用一枚一次齐次的二元折线，直接按两个原格站的和启动。没有按场或父节点另选增益、形状、阈值或单位。若有尺度律，还能给出树的极限重叠的精确值。

使用[全尺度有号投影][signed]、[磁荷传递及恢复][charge]、[磁窗密度][density]和[两盒磁荷][addition]。以下为候选推导，保留上游稿件的核验边界。

## 原格试验

取两份独立的题定原格自旋 $\sigma,\tau$，固定整数 $k\ge2$。以 $T_i$ 表分别平移 $i,ki$。令
$$
                \alpha(W)=\ell_\sigma E_\tau W,\qquad
                \beta(W)=\ell_\tau E_\sigma W,
$$
其中原格磁荷 $\ell$ 取单站为一，允许任意有号局部函数。对递增读数两项均非负，由 FKG。以
$$
                       W_\varnothing=\sigma_0+\tau_0
$$
开始，故两项初值均为一。

预定非负光滑紧支体概率窗的可数稠密表 $\{f\}$，每个固定开球内的子表也稠密。另固定一枚同类概率窗 $g$。枚举三元组 $(f,g_L,t)$，其中 $g_L(z)=g(z-L e_1)$，$L$ 为使两支撑不交的任意正整数，$t>0$ 有理。约定第 $j$ 层使用枚举中的第 $1+\nu_2(j)$ 项，$\nu_2$ 是整除二的次数。任何有限前缀在有界层数内都会全部再出现。

对这一层的每个父节点 $W$，用**同一**宽度 $R_j$ 作两次平均，
$$
       x=\sum_i f_{R_j,i} T_i W,\qquad
       y=t\sum_i(g_L)_{R_j,i} T_i W,\qquad
       f_{R,i}=\int_{(i+[0,1)^3)/R} f(z)\,dz .
$$
两个子节点为
$$
 \begin{split}
   J(x,y)&=\tfrac12\big(|x+|y||-|x-|y||\big)
                    =\operatorname{sgn}(x)\min(|x|,|y|),\\
   W_\pm&=\frac{(x+y)/2\ \pm J(x,y)/4}{1+t}.                       \tag{1}
 \end{split}
$$
$J$ 逐坐标一 Lipschitz，整体翻号奇。两支均递增，总和是一次概率平均。对任一父节点，每个子磁荷在同种父磁荷的 $1/4$ 与 $3/4$ 之间，减去或补到相应线性读数后仍递增即可。每一层的两种磁荷表各自总质量一。

对深度 $n$ 置
$$
 \begin{split}
      O_{n,k} &=\sum_{|\omega|=n}
                        \min(\alpha(W_\omega),\beta(W_\omega)),\\
      o_{n,k} &=\liminf_{R_1\to\infty}\cdots
                \liminf_{R_n\to\infty} O_{n,k}.                    \tag{2}
 \end{split}
$$
先送最外层的 $R_n$，每步允许取实宽。$O_{n,k}$ 是一减两表的总变差距离。也可以改用平方根重叠 $\sum\sqrt{\alpha\beta}$，相应记 $j_{n,k}$。

**命题。**

* 若某一枚实际切线在倍率 $k$ 下伸缩后与原律不成比例，则有 $\rho<1$ 及 $C<\infty$ 使
$$
                           o_{n,k}\le j_{n,k}\le C\rho^n .         \tag{3}
$$
* 若 C 已成立，唯一切线的尺度维数为 $\Delta$，则 (2) 中所有逐次下极限都是极限，且
$$
                 \lim_n o_{n,k}=k^{-\Delta},\qquad
                 \lim_n j_{n,k}=k^{-\Delta/2}.                    \tag{4}
$$
* 采用 07 端[全有尺度律时的选择][drift]，Comparator C 等价于
$$
            \boxed{\quad
              \limsup_{n\to\infty}o_{n,k}^{1/n}=1
                                      \quad(k=2,3).\quad}          \tag{5}
$$
若不采用该输入，(5) 仍推出每枚实际切线有自己的尺度律。

因此只须给两棵固定树的共同质量一个无指数损失的下界。**这一点待证。** (3) 和 (4) 均不依赖 07 端的慢漂移证明。

## 一步连续磁荷

若原格宽度趋无穷取得实际切线 $X$，取独立的另一份 $X'$，令 $Y=X'(k\,\cdot)$，两者不再各自定标。记连续磁荷 $\mathcal L_X,\mathcal L_Y$ 取单位质量磁窗为一。下文写 $\mathcal L_X H$ 时先对另一层平均。

对固定的父节点读数 $W$，写 $a=\alpha(W), b=\beta(W)$。沿上述宽度列，两个子磁荷的极限正是把 (1) 用在
$$
       x=a X(f)+bY(f),\qquad y=t(a X(g_L)+b Y(g_L))               \tag{6}
$$
后，分别取 $\mathcal L_X$ 和 $\mathcal L_Y$。记该映射为 $(a,b)\mapsto(a_\pm,b_\pm)$。它在正象限连续且一次齐次。

理由见[原格版][mesh]和[磁荷极值稿 (3)][extreme]的固定父节点平滑。两层都用宽度 $R$ 的磁单位 $u_R$。每一槽的平均乘 $u_R$ 后在二次范数可换成 (6) 的原格版本，因 $W-a\sigma_0-b\tau_0$ 的两项磁荷均零。第二层用 $ki$ 单站，固定 $k$ 时也可先减去对应 $k^3$ 细格胞平均，这份差的磁荷为零，同样适用。用 (1) 的 Lipschitz 界和齐次性传两个槽，磁荷在固定比例支撑上对一次矩有统一上盖，连续柱读数可截断后用[磁荷传递 (3)][charge]。第二层的连续单位为 $Y$，因此 $\beta$ 没有额外的 $k$ 因子。子磁荷与父磁荷间的 $1/4,3/4$ 界对任意 $a,b\ge0$ 也成立，用线性父节点即可。

按 (2) 的极限顺序，指定一枚切线 $X$ 并在每次取极限时沿实现它的列，得到在同一对 $X,Y$ 上迭代 (6) 的确定性树。它的重叠给 (2) 上界。确实最后一层先用固定父节点收敛，接着只把其极限看成两磁荷的连续函数，依次向内做即可。若只有一个切线，这一步在每层都为真正极限。

## 一次齐次测试能检出任何非比例

把 $a+b$ 归一为一。记正支相对份额为 $p=a_+/a,\ q=b_+/b$，先取 $a,b>0$。对每份模板，$p,q$ 在 $a\in[0,1]$ 连续延拓。例如在 $a\to0$ 时先扣掉只读第二层的 (1)，再取除以 $a$ 的差商。$Y(f),Y(g_L)$ 有联合密度，折线不可微处零概率。差商绝对值由第一层两槽的绝对值之和乘固定常数控制，故可通过磁荷的一次矩界取极限。在这一端，$p$ 中 $J$ 的贡献按对 $x,y$ 两槽微分，分别乘 $1,t$，然后取普通期望。

断言对每个 $a,b$，若所有模板都有 $p=q$，则 $a,b>0$ 且 $aX,bY$ 同律。为证，先固定 $f,t$，令 $L\to\infty$。记
$$
            A=a X(f)+bY(f),\qquad B=a\widetilde X(g)+b\widetilde Y(g),
$$
后两枚是独立副本。两箱远移后其概率律独立，任一磁荷作用变成对两箱分别作用再相加。对分离乘积这正是[两盒磁荷 (2)][addition]，两层各用一次。对一般两箱函数也成立，因该式的误差乘两端绝对一次矩，先对两端有限分类的各矩形作和，再取稠密逼近。二次增长以内的尾部可用 Wick 去掉。$J(A,tB)$ 关于 $B$ 偶，故第二箱的磁荷作用为零。于 $a=0$ 的导数版，第二槽偏导的普通期望也由 $B$ 对称性消失。于是当 $0<a<1$ 时对所有 $t>0$ 有
$$
               (a^{-1}\mathcal L_X-b^{-1}\mathcal L_Y)
                     [\operatorname{sgn}(A)\min(|A|,t|B|)]=0.     \tag{7}
$$
原先只用有理 $t$，由连续性补全。

取 $0<u<1$，对 $t$ 以权 $t^{u-2}$ 积分。用
$$
         \int_0^\infty t^{u-2}\min(x,t y)\,dt
                        =\frac{x^u y^{1-u}}{u(1-u)}\quad(x,y\ge0).
$$
消去 $E|B|^{1-u}>0$。所得 $A$ 的带号幂 $\operatorname{sgn}(A)|A|^u$ 的磁荷等式在 $\Re u>0$ 解析，由一次矩控制及全部高阶矩。故一切奇正整数幂都成立。取指数母函数并除以正的共同均值，得到
$$
          a^{-1} L_X(a s f)=b^{-1}L_Y(b s f)\qquad (s>0),
$$
$L_X(h)=\mathcal L_X(e^{X(h)})/E e^{X(h)}$。这对稠密的非负概率窗都成立，按[磁荷恢复][charge]得到 $aX,bY$ 同律。

在 $a=0,b=1$ 时，(7) 第一项换成 $E{\bf1}_{\{|A|<t|B|\}}$，$A=Y(f)$。积分给
$$
               \mathcal L_Y(\operatorname{sgn}(A)|A|^u)
                                           =u E|A|^{u-1}.
$$
有界密度保证右侧在 $\Re u>0$ 解析。同样取母函数会有 $L_Y(s f)=s$，但固定支撑的磁荷对一次矩有界，故 $L_Y(s f)$ 一致有界，矛盾。另一个端点相同。

## 不用在树上选择模板

若 $X,Y$ 不成比例，按紧性存在枚举的一个有限前缀及 $\delta>0$ 使每个初始份额 $a\in[0,1]$ 都有该前缀内的一项满足 $|p-q|\ge\delta$。取每段 $N$ 层均经过此前缀的固定 $N$。段中可能出现任意高序号的模板，无需让这些模板具有统一连续模。若不能在每段获得统一的平方根重叠收缩，就取趋于无损失的段列。每一层、每一节点的相对份额 $p,q\in[1/4,3/4]$ 都必须趋于相等，由
$$
     \sqrt{pq}+\sqrt{(1-p)(1-q)}\le1
$$
以及各节点相对初始平方根质量至少 $4^{-N}$。所以沿任意一支，更新后的 $a/(a+b)$ 与段首的差一致趋零。抽取段首份额极限，每个固定前缀模板在段内至少一次出现。其 $p,q$ 的连续性给出全部此前缀测试在该极限相等，矛盾。故每段有统一严格损失，得到 (3)。

## 有尺度律时的精确极限

设 $Y$ 同律于 $cX$，$c=k^{-\Delta}\in(0,1)$。若 $a\ge cb$，则每个分支均有 $a_\pm\ge c b_\pm$。这是 10 端[有限割线 (3)][secant]的同律比较，改用和场约定。具体在同一原格的两副本上给定逐站乘积 $q_i=\sigma_i\tau_i$。则 $\sigma$ 是零场非负键场，$\sigma_o-\tau_o=(1-q_o)\sigma_o$ 递增，$a\sigma_i+cb\tau_i=(a+cbq_i)\sigma_i$ 也递增。由 FKG 配对非负。加窗和递增函数后传到切线，送远端，再按 $\mathcal L_{cX}=c^{-1}\mathcal L_X$ 换单位即得。

以父质量 $a+b$ 归一子质量选择路径。$r_n=a/(a+b)$ 是初值 $1/2$、下界 $r_*=c/(1+c)$ 的有界鞅，几乎处处收敛。极限只能为 $1$ 或 $r_*$。否则极限处按 (7) 有某一固定模板使 $p\ne q$，此模板出现无穷次，在此份额邻域无论走哪一支都有固定的正跳幅，矛盾。故极限取 $r_*$ 的概率为 $(1+c)/2$。两种重叠分别为
$$
       2 E\min(r_n,1-r_n),\qquad
       2 E\sqrt{r_n(1-r_n)} .
$$
送极限给出 (4)。

若 (5) 成立，(3) 说明全部切线在二、三倍下分别与原律成正比。归一化后两倍率都为不动点，由连续性和两对数的无理比补全一切倍率，再由连续乘法性得到尺度律。按[07 端候选证明][drift]即有 C。反向已由 (4) 给出。

[partition]: ../../20261211-tangent-uniqueness/rigidity/partition.md
[tree]: ../../20261211-tangent-uniqueness/transport/tree.md
[threshold]: ../../20261211-ising-c4-10-replica-coupling/conic/threshold.md
[branch]: ../../20261211-ising-c4-10-replica-coupling/boundary/branch.md
[secant]: ../../20261211-ising-c4-10-replica-coupling/energy/secant.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[density]: ../../20261211-tangent-uniqueness/field/density.md
[addition]: ../response/addition.md
[drift]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[mesh]: ../../20261211-tangent-uniqueness/transport/mesh.md
[extreme]: ../../20261211-tangent-uniqueness/defect/extremum.md
