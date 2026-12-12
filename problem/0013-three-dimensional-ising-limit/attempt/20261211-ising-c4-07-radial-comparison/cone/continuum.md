# 连续平面上的渐宽缓冲

把[渐宽臂稿](taper.md)的对偶论证移到实际切线 $X$ 的连续平面上。用 $\mathcal M$ 表迹乘法和重采样投影生成的网，平面开片的外部取闭包的补集，记作 $U^{\rm out}$。取 $0<\theta<1$，写
$$
       w_\theta(s)=s\exp[-(\log s)^{1-\theta}]\quad(s\ge e^2).
$$
要求远层 $L\le |x|<2L$ 中，$U$ 可由有界多条总长 $O(L)$ 曲线的 $C w_\theta(L)$ 邻带覆盖，允许有限多臂。开片边缘在每个有界框中为有限条线段或光滑弧。若 $U'$ 严格较大，$\overline U\subset U'$，且远层有
$$
           \operatorname{dist}(x,(U')^c)\ge c w_{\theta_1}(|x|)
                       \quad(x\in U),\qquad \theta_1>\theta ,
$$
则
$$
                     \mathcal M(U^{\rm out})'\subset\mathcal M(U').
                                                                    \tag{1}
$$
本页为候选推导，使用[格片条件比较](../../20261211-tangent-uniqueness/fk/subplane.md)、[分裂表示](../../20261211-ising-kac-fold/modular/split.md)和[平面可加性](slice.md)。

## 给定整份缓冲的等价

取更内的中间片 $U_0$ 满足 $\overline U\subset U_0\subset\overline{U_0}\subset U'$，以及同一远层间隔的下界，$\theta_1$ 可略减。用分层网格作带安全余量的覆盖可选局部有限直角片。写 $u,e,v$ 为 $U,\ U_0\setminus\overline U,\ \mathbb R^2\setminus\overline{U_0}$ 的记录。由面积零的边界线可略，三组生成整个迹。$e$ 也可以直接取 $U'\setminus\overline U$，但以下用 $U_0$ 留下正余量。则
$$
                 \pi(du,de,dv)
                    \sim\pi(de)\pi(du\mid e)\pi(dv\mid e).
                                                                    \tag{2}
$$

证明时将 $U$ 按 $L=2^j$ 分层，每层切为 $O(L/w_\theta(L))$ 个直径 $O(w_\theta(L))$ 的片。$u$ 各片给定 $e$ 和已经出现的 $u$ 片时，是否再给 $v$ 所致的对数条件比由
$$
                     C(w_\theta(L)/w_{\theta_1}(L))^a
$$
上盖，$a>1/2$ 为体磁幂。此比较对任意可数直角片的条件记录成立，先给有限片，再用条件期望鞅收敛和标准 Borel 的可数生成族。光滑弧内的片用内矩形穷尽，边缘迹不另占坐标。固定有界头部在两端之间有正距，故可取有界对数比。对固定有限个 $u$ 片，这就先给出联合条件律相对边际积的严格双向界，因而两种边际历史下都可使用条件比。向后逐片展开，两份相对熵都由
$$
         C_0+C\sum_{L=2^j}\frac{L}{w_\theta(L)}
                        \left(\frac{w_\theta(L)}
                                   {w_{\theta_1}(L)}\right)^{2a}
                    <\infty
$$
控制。取记录穷尽得 (2)。

## 两个交换子的对易

以 (2) 的平方根变换到
$$
             \int^\oplus L^2(\pi(du\mid e))\otimes
                             L^2(\pi(dv\mid e))\,\pi(de).
$$
$T\in\mathcal M(U^{\rm out})'$ 与 $e,v$ 全部乘法对易，故是作用在首因子上的 $T_{e,v}$。每个紧含在 $v$ 中的小矩形更新，参考片也在 $v$ 内，在此表示中只作用在第二因子，且对其有限更新片的条件空间为到严格正向量的秩一投影。按[分裂表示 (3)](../../20261211-ising-kac-fold/modular/split.md#扩大两个代数) 之后的条件密度计算，参考条件律换到 (2) 后，第一因子完全消去。该计算是正密度的逐纤维恒等式，不需整份 (2) 的全局一致上界，投影本身有界。故 $T_{e,v}$ 的有界矩阵元可忽略任一这样的矩形记录。

在固定大框内用[补缝稿](slice.md#平面可加性)的退缩网格同时删除各小片。剩余仅为局部有限边缘的窄带、网格细带和大框外部。对给定 $e$ 后的任一紧支且离面正距的体窗目标，按 t13s [条件带估计 (3)](../../20261211-tangent-uniqueness/fk/subplane.md#两个条件比较)，它们所增加的信息依次趋零。先选定大框，再控制带宽，最后放大框。由矩阵元本身为整场的函数，可忽略全部 $v$。即 $T=T_e\otimes1$。同法若 $S\in\mathcal M(U')'$，因与 $u,e$ 乘法及 $u$ 中各小更新对易，则 $S=1\otimes S_e$。两者逐纤维对易，得到 (1)。

## 一般参数和从上连续

若一族 $U_\theta$ 递增，任意两参数满足 (1) 的间隔条件，则除可数个 $\theta$ 外，
$$
                        \mathcal M(U_\theta^{\rm out})'
                              =\mathcal M(U_\theta).                \tag{3}
$$
用[原格稿的单位球单调论证](taper.md#一般参数的对偶)取代数右极限即可。各有界段也须严格扩开，例如在一条固定射线上取所有轴向小方块的并，方块半边长为到端点距离 $s$ 的函数。令此函数在大段为 $w_\theta(s)$ 的固定倍，在有界段为有严格正参数增量的正函数，并同时让端帽变长。可按 $2^j$ 段取阶梯宽度，有限框中边缘均为有限直线段。固定对称截断的参数子区间内，令远端方块尺度小于 $s/10$，跨段时相邻倍径可比，间隔条件成立。

对同一切线、固定的 $B=U_\theta$ 满足 (3)，若 $G_j$ 逃离每个有界集，则
$$
               \bigcap_n\mathcal M\left(
                     B\cup\bigcup_{j\ge n}G_j\right)=\mathcal M(B)
                                                                    \tag{4}
$$
在采取开集且每个 $B^{\rm out}$ 的内核最终与右端外加片的闭包正距时成立。由局部性，任意左侧元与 $\mathcal M(B^{\rm out})$ 对易。给定与这些区域对易的另一片 $X_0$，若 $X_0$ 同 $B\cup\bigcup_jG_j$ 的互信息有限，则按[渐宽臂 (6)](taper.md#一种条件互信息的消失) 同一论证，有
$$
             d\big(\mathcal M(X_0):\mathcal M(G_n)
                         \mid \mathcal M(B_n)\big)\to0
$$
其中 $B_n\subset B$ 穷尽各内核，$G_n$ 与 $B_n$ 不交。这里取 $X_0$ 由递增有限矩阵因子或递增 I 型因子生成时可直接用该稿的证明。对开片的一般情形，在每个有限内核及其略大的有界直角片之间插入 I 型因子，见[单片的矩阵逼近](slice.md#单片的矩阵逼近)，再逐项作有限矩阵逼近。相差的互信息用 t13v [增差单调性 (3)](../../20261211-ising-kac-fold/modular/factor.md#包含的互信息差) 在同一有限因子和所含全代数间的证明统一控制。这一步没有在不同切线之间取极限。
