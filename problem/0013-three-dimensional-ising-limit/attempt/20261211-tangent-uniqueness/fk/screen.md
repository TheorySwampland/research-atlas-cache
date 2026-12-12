# 法向可数的带噪平面迹确定整个表面 germ

令 $X$ 是三维最近邻临界零场自由态的任一磁切线。先用 $g_R=G(0,Re_1)^{1/2}$ 定标，即以 $\sigma_i/g_R$ 作格胞密度。题面方差规范与此规范只相差有界正因子，沿子列取其极限即可。使用[全尺度输入](../higher/bootstrap.md)、[严格上幂](../rigidity/upper.md)、[有号分区的平面接触](sector.md)、[平面观测传递](trace.md)、[薄层信息](../box/collar.md)和[整核传递](../box/kernel.md)。特别地，固定
$$
     c(s/R)^b\le g_R/g_s\le C(s/R)^\alpha,\qquad
                \tfrac12<\alpha\le b<\tfrac34,\qquad
                          p=2-2\alpha<1 .                           \tag{1}
$$

取物理半径 $d>0$ 的同心立方 $Q_d$，令 $\mathcal A$ 和 $\mathcal B$ 分别为 $X$ 在内部和外部开集的完备资料。写
$$
     \mathcal G=\bigcap_{h>0}\mathcal F_X
                 \{x:\big||x|_\infty-d\big|<h\}.
$$
这是表面的 germ，即所有开邻域资料的交。以下所有资料都按零测集完备化。

**定理。** 取严格下降正数 $u_j\downarrow0$，令 $a_j=u_{j-1}-u_j$，假设
$$
                          \sum_{j\ge2}a_j^p=\infty .                 \tag{2}
$$
在每张 $\partial Q_{d+u_j}$ 取[线性迹](trace.md) $X_j$，再取独立的单位面积白噪声 $W_j$，各面之间也独立。对任意常数 $c_0>0$，设
$$
 Z_j=X_j+t_j^{-1/2} W_j,\qquad
         t_j\ge c_0\max(a_j^{-p},a_{j+1}^{-p})                     \tag{3}
$$
从充分大 $j$ 起成立，$t_j=\infty$ 表示无噪声。则
$$
 \boxed{\quad
        \bigcap_{k\ge1}\sigma(Z_j:j\ge k)
            =\bigcap_{k\ge1}\sigma(X_j:j\ge k)
            =\mathcal G=\mathcal A\cap\mathcal B,\qquad
                     \mathcal A\perp\!\!\!\perp\mathcal B
                                           \mid\mathcal G .
        \quad}                                                       \tag{4}
$$
从内侧取 $d-u_j$ 同样成立，略去非正半径即可。报告可只保留每张面的所有二幂方片读数。对两类定标，(3) 的常数允许相应改变。

例如取 $1<\gamma<1/p$，$u_j=\sum_{k>j} k^{-\gamma}$，则 $a_j=j^{-\gamma}$，每张立方表面法向的集合只有一个极限点。也可取 $a_j=1/(j(\log j)^2)$，从 $j\ge2$ 起，此选择不需要知道 (1) 中严格幂隙的大小。由此单侧任意窄处的指定可数平面族就足以读取完整边界资料。结论没有把 $\mathcal G$ 认作单张 $\partial Q_d$ 的线性迹。

## 有限张面的估计

先固定实数 $d_-<d<d_+$，$d_->0$。使用全部处在 $(d_-,d_+)$ 内的观测面中的一个有限连续段 $k,\ldots,m$。取 $k$ 足够大使各面与两个端集均有共同正距。在原格上，端集是半径 $\lfloor R d_-\rfloor$ 的内盒、半径 $\lfloor R d_+\rfloor$ 的盒外。在足够大自由图中分别把它们收缩为 $S,T$，在这份零场先验下生成报告，记为 $P$。每个格站的报告如[平面稿 (1)](trace.md)，各面用各自的 $t_j$。对 $t_j=\infty$ 可先换成满足 (3) 的有限值，最后独立加噪以获取这些有限报告。更直接处理精确迹的方式见下节。

先给出第 $k$ 张报告，然后按半径递减逐面给出。给完第 $j$ 张的历史记为 $\mathcal H_j$。写
$$
 c_j=\operatorname{Cov}_P(S,T\mid\mathcal H_{j-1}),\qquad
 \Delta_j=E_P[S\mid\mathcal H_j]-E_P[S\mid\mathcal H_{j-1}],\qquad
 M_j=\frac1{R^2 g_R}\sum_{i\in \partial Q_{d+u_j}^{\rm lat}}\sigma_i .
$$
上标表示按 $R$ 放大取整的格面。设 $r_j=\lfloor R a_j\rfloor$。先固定有限面族再送 $R\to\infty$，各 $r_j$ 都足够大。

由[后验稿 (3)–(5)](../box/posterior.md)，四种端点符号的先验和后验概率均有统一正下界，全部中央观测面所在薄壳的自旋联合律对原全格律有统一双向密度界。常数只依固定的几何缓冲，不随面数变化。这是因为两端施加的四种条件离整个中央壳有固定正距，乘上任意共同报告核后同一比较仍成立。给出 $\mathcal H_{j-1}$ 后，其他站只多出共同实场。逐站给出下一面的独立报告时，两个端点的后验均值都随下一标量报告非减，用全协方差公式可见 $E_P c_j$ 随 $j$ 非增。

固定 $\mathcal H_{j-1}$，按 $S=\pm1$ 分别抽出两份独立样本，用接 $S$ 的分歧实簇 $C$ 作单调耦合。第 $j$ 面还没给出，周围半宽 $r_j/3$ 的整段没有实场。将它按边长 $\asymp r_j/L$ 分块，$L$ 足够大而固定。由[薄面接触估计](contact.md)的 (2)，触及的块数 $N_j$ 满足
$$
 E_P[N_j\mid\mathcal H_{j-1}]
    \le C\frac{R^2g_R}{r_j^2g_{r_j}}
                   \operatorname{Cov}_P(S,M_j\mid\mathcal H_{j-1}).
$$
给定这张完整格面，$T$ 的条件均值不再依赖 $S$。改变任一块上的自旋图样，在其余块已固定时，对这个均值的影响至多为 $C g_R/g_{r_j}$，用[任意实场的端点赔率](../box/posterior.md)即可。按块望远镜，于是
$$
       0\le c_j\le C a_j^{-2}\frac{q_R}{q_{r_j}}
                        \operatorname{Cov}_P(S,M_j\mid\mathcal H_{j-1}).
                                                                    \tag{5}
$$
这里 $q_s=g_s^2$。两份独立样本的 $S$ 符号只固定一枚 $D$ 簇的颜色，不改无号记录。外界任意同场只读取一致域的颜色，故可用[有号分区](sector.md)的平面版。不会因薄层厚度趋零而多付一个薄簇门槛。

令 $L_j=M_j+$ 独立观测噪声，取第 $j$ 面所有报告之和除以 $R\sqrt{t_j}$ 得到。噪声方差至多 $C/t_j$。按[相邻面增量 (3)](contact.md)的计算，并用中央壳密度界及 (3)，
$$
   E_P(L_j-L_{j-1})^2
      \le C\left(a_j^2\frac{q_{r_j}}{q_R}
                          +t_j^{-1}+t_{j-1}^{-1}\right)
      \le C' a_j^2\frac{q_{r_j}}{q_R}.                              \tag{6}
$$
最后用 $a_j^2 q_{r_j}/q_R\ge c a_j^p$。因为 $L_j$ 已在新历史中，且新噪声独立，
$$
   E_P\operatorname{Cov}_P(S,M_j\mid\mathcal H_{j-1})
        =E_P[\Delta_j(L_j-L_{j-1})] .
$$
把 (6) 和 Cauchy 代回 (5)，得
$$
    a_j^p(E_P c_j)^2\le C a_j^2(q_{r_j}/q_R)(E_P c_j)^2
                               \le C' E_P\Delta_j^2 .
$$
鞅正交性给 $\sum_{j=k+1}^m E_P\Delta_j^2\le1$，从而
$$
  E_P\operatorname{Cov}_P(S,T\mid\mathcal H_m)
        \le C\left(\sum_{j=k+1}^m a_j^p\right)^{-1/2}.             \tag{7}
$$

## 回到原格和连续带噪读数

给定全部报告，原格两端自旋联合表的最大对数相对误差至多为收缩试验中 $\operatorname{Cov}_P(S,T\mid\mathcal H_m)$ 的常数倍，见[后验稿 (5)](../box/posterior.md)。报告律双向可比可将 (7) 转回原先验。因此对原模型任意两个绝对值不大于一的端点函数 $F_R,G_R$，
$$
      E|\operatorname{Cov}(F_R,G_R\mid\mathcal H_m)|
             \le C\left(\sum_{j=k+1}^m a_j^p\right)^{-1/2}.        \tag{8}
$$
这是大自由图内的统一估计，随后可对固定 $R$ 耗尽。最近邻性也可把外端先取为单张外邻层再还原。

对于固定有限面族，应用[平面观测传递 (2)、(3)](trace.md)，其证明允许有限多片及不同正强度。具体在 Brownian 报告系数里乘各面的 $\sqrt{t_j}$，把总时间统一为一，投影在各面内分别作。梯度和 Hessian 的常数可依赖有限面族，足以先在 (8) 左边送 $R\to\infty$。允许面位置因取整平移一个格距，由同一平移差估计不影响线性迹。对远端有限组体窗的有界连续函数 $F,G$ 以及乘积各作一次，得到
$$
       E|\operatorname{Cov}(F,G\mid Z_k,\ldots,Z_m)|
             \le C\left(\sum_{j=k+1}^m a_j^p\right)^{-1/2}.        \tag{9}
$$
右侧常数仍只依最初几何和 $c_0$。若有 $t_j=\infty$，在极限式 (9) 中使这些有限强度趋于无穷。可把报告放入随强度递增的 Brownian 历史中，终点是充分资料，无限时历史包含相应精确迹，且只多独立噪声。如[锐迹下正关联](trace.md)中的论证，鞅收敛传递 (9)。

由 (2)，先令 $m\to\infty$，再令 $k\to\infty$，用正向及反向鞅收敛，得到两端体窗在带噪尾资料 $\mathcal T$ 下条件独立。允许把 $d_-,d_+$ 分别移向 $d$。固定光滑体窗只须最后取足够近的两个端集。用有界柱函数稠密性和单调类即得
$$
                      \mathcal A\perp\!\!\!\perp\mathcal B
                                         \mid\mathcal T .           \tag{10}
$$

## 识别边界资料

设 $\mathcal T_0$ 是不加噪声的尾资料。每个 $X_j$ 可从任意小的内外邻域中以均方极限读取，所以 $\mathcal T_0\subset\mathcal G$。带噪尾资料也满足 $\mathcal T\subset\mathcal T_0$。确实，给定全部磁场后，$\mathcal T$ 中一个事件属于独立噪声的尾资料，其条件概率为零或一，因而该事件在模零意义下是磁场事件。再对每个 $k$，对 $j\ge k$ 的噪声积分可见该事件也属于 $\sigma(X_j:j\ge k)$。

还须验证 $\mathcal G\subset\mathcal A\cap\mathcal B$。先示 $\mathcal G\subset\mathcal A$。记 $A$ 为开内盒，$A_h$ 为扩大 $h$ 的开内盒，$D$ 为离表面有正距的固定开外区。对任意 $D$ 内的绝对值不超过一的柱函数 $F$，有
$$
            \|E(F\mid\mathcal F_X(A_h))-E(F\mid\mathcal F_X(A))\|_2
                    \longrightarrow0 \qquad(h\downarrow0).          \tag{11}
$$
在原格，平方范数至多为两端之间以原内盒为条件、新增薄层与 $D$ 的条件互信息的两倍，由条件 Pinsker 给出。由[薄层信息 (1)](../box/collar.md)该上盖随 $h$ 消失。将平方范数写成两份条件均值平方范数的差，固定 $h$ 后每一份用[整核传递 (1)](../box/kernel.md)收敛，即得 (11)。外区可先取整张远外部，仅以其中的柱函数作测试。若从外向内做同一论证，两份条件核用其转置即可。

对 $U\in\mathcal G$，$\mathbf1_U$ 属于每个 $\mathcal F_X(A_h)$，故用 (11) 和塔式公式可得
$$
      E[\mathbf1_U F\mid\mathcal A]
                      =E[\mathbf1_U\mid\mathcal A]E[F\mid\mathcal A].
$$
$F$ 的范围可扩到 $\mathcal B$，因而 $U$ 条件于 $\mathcal A$ 后与整个 $\mathcal A\vee\mathcal B$ 独立。表面没有额外的体分布分量。具体地，把任一光滑体窗在表面附近厚度 $h$ 内截掉，误差方差由体核行和界至多为 $C_f h$，所以 $\mathcal A\vee\mathcal B$ 包含整场资料，特别包含 $U$。故 $U\in\mathcal A$。交换两侧得 $U\in\mathcal B$。

最后，若事件同时属于 $\mathcal A,\mathcal B$，则由 (10) 其条件于 $\mathcal T$ 的概率等于自身平方，故事件属于 $\mathcal T$。这些包含关系合并给出 (4)。
