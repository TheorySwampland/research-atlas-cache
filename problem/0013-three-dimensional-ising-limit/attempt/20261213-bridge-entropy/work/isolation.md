# 由负向中面偏置证明传递谱底收敛

## 结论

沿用前次 [普通指数](../../20261213-single-source-dynamics/work/ordinary.md)、[整个传递空间](../../20261213-single-source-dynamics/work/spectragap.md)、[共同谱底](../../20261213-single-source-dynamics/work/threshold.md) 和 [质量正则性](../../20261213-single-source-dynamics/work/gapvelocity.md) 的候选输入，另用 t1 的局部图样比较与分歧根接触，下文逐项标出。取临界磁场沿任一实际切线的原列，格上
$$
 J=\beta_c+t\lambda_R/(3R^3),\qquad h=su_R/R^3 .
$$
记 $\Delta_R$ 为格上整个反射正空间去掉真空后的谱底，$m_X$ 为相应切线变温加场后连续磁反射正空间的同一量，均按物理时间计。则
$$
 \boxed{\quad \Delta_R(t,s)\longrightarrow m_X(t,s)
            \quad\text{局部一致于 }t>0,\ s>0 .\quad}              \tag{1}
$$
没有假设孤立粒子。特别在此开象限，格上无限时间与场极限的先后次序可以交换。不同临界磁切线之间仍无直接比较。

以下固定 $I\Subset(0,\infty)$ 与 $S>0$，取 $t\in I$，$0\le s\le S$，零场取正相。常数可依 $I,S$。写 $u=u_R\asymp1/g_R$，$C$ 是格上未缩放的截断磁二点，
$$
 c_k=u^2 C(0,ke_1),\qquad f_k=-\log c_k,\qquad r=k/R.
$$
对充分大 $R$ 和整数 $k\ge 16R$，有
$$
 \boxed{\begin{aligned}
 \int_0^S |f_k/r-\Delta_R|\,ds
      &\le K\log(2+r)/r ,\\
 \sup_{s_0\le s\le S}|f_k/r-\Delta_R|
      &\le K_{s_0}\big(\log(2+r)/r\big)^{1/3}
                  && (s_0>0).
 \end{aligned}}                                                    \tag{2}
$$
第一式积分到零，不能单凭它取得零场那一点。关键在于两端与中面各自的协方差都可能远小于两端直接协方差的平方根。把这种失配写成中面相对熵，以局部翻转和 GHS 收费，得到一个整段磁源积分可控制的量。

## 1　中面的单侧上界

由[共同谱底第 1 节](../../20261213-single-source-dynamics/work/threshold.md)，$c_k$ 递减、对数凸且
$$
 u^2 C(0,(k,z))\le c_k,\quad
 -\lim_{k\to\infty}(R/k)\log c_k=\Delta_R,\quad
 K^{-1}e^{-Kk/R}\le c_k\le K e^{-c k/R}\quad(k\ge R).
                                                                    \tag{3}
$$
下界用[整个传递空间第 4 节](../../20261213-single-source-dynamics/work/spectragap.md)的小物理距离磁下界及更小固定距离的上界，按轴值对数凸性延长。特别 $k\ge4R$ 时，向前移 $\lfloor R\rfloor$ 层，$c_{k-\lfloor R\rfloor}\le K c_k$。由普通指数，
$$
 L_k=R^{-2}u^2\sum_{z\in\mathbb Z^2} C(0,(k,z))
             \le K(1+k/R)^2c_k\qquad(k\ge 3R).                     \tag{4}
$$
事实上 $|z|_\infty\le K'k$ 用轴值，其余用横轴的普通指数，取 $K'$ 大。把归一化横向和换成以固定小倍 $R$ 为间距的网格上的直接和，也有同阶上界。

取轴上 $x=0,y=ne_1$，$n\ge 32R$，记 $N=n/R$。先在包含两端的有限立方盒 $\Lambda_W$，全正边界，最后 $W\to\infty$。有限盒用 $E$，$m_z=E\sigma_z$，$C^W$ 表此时协方差，
$$
 X=u(\sigma_x-m_x),\quad Y=u(\sigma_y-m_y),\quad c_n^W=E(XY)>0.
$$
令 $\pi_i$ 表第 $i$ 层的全部自旋，也用作其边际律，$n/4\le i\le3n/4$，$j=n-i$，$d=\lfloor R\rfloor$。写
$$
 A=E[X\mid\pi_i],\quad B=E[Y\mid\pi_i],\qquad
 A'=E[X\mid\pi_{i-d}],\quad B'=E[Y\mid\pi_{i+d}].
$$
这些函数都递增，且有只依无限体积量的确定上界
$$
 A,A'\le b_i/2,\qquad B,B'\le b_j/2,\qquad
             b_k=K_0(1+k/R)^2 c_k.                                 \tag{5}
$$

确实最大条件均值在整层全正时达到。有限正盒额外全正钉扎的增益不超过无限正相的同一增益，由 GHS 把盒外全正看成先加非负场，再由更大正盒耗尽。整层切成边长固定小倍 $R$ 的片，GHS 还允许加总每片各自的增益。对单片，以其中心 $z$ 计，增益至多 $K C(x,z)/g_R$，由 [t1 端块 (2)](../../20261212-ising-cft-independent/terminal.md) 交换两端，具体用法同[正支光滑 (4)](../../20261213-single-source-dynamics/work/smoothcold.md)。乘回 $u$，用 (4) 的网格版与移层界即得 (5)，可取 $b_k\ge L_k$。只用全正壁，负壁的最坏增益可以很大。

## 2　用两端共同偏置中面

给定中面后左右条件独立，故 $E(AB)=c_n^W$，$A=E[A'\mid\pi_i]$，$B=E[B'\mid\pi_i]$。令
$$
 F=\frac{(b_i-A)(b_j-B)}{Z},\qquad Z=b_i b_j+c_n^W,\qquad
 d\mu=F\,d\pi_i .
$$
偏置方向特意取负，两因子分别至少 $b_i/2,b_j/2$，两端的协方差以**正号**进入归一化。熵记 $H_i=E_\mu\log F$。Jensen 与 Cauchy 给
$$
 H_i\ \ge\ -2\log E_{\pi_i}\sqrt F\
       \ge\ \log(1+c_n^W/(b_i b_j)).                                \tag{6}
$$
第一步在 $\mu$ 下对 $F^{-1/2}$ 使用 Jensen，第二步只用两因子的平均分别为 $b_i,b_j$。

另一面，$F$ 等于
$$
                (b_i-A')(b_j-B')/Z                                \tag{7}
$$
在 $\pi_i$ 上的条件期望。因此 $\mu$ 是给外两层 $\pi_{i-d},\pi_{i+d}$ 加递减密度 (7) 后，中间原规格所产生的中面律。FKG 给出外两层与原律的有序耦合。下证
$$
 H_i\le K\frac{u}{R^2}\sum_{z\in\pi_i}(m_z-E_\mu\sigma_z)
            +K\sum_{z\in\mathcal R_W}(m_z-E_\mu\sigma_z),            \tag{8}
$$
其中 $\mathcal R_W$ 为中面距横向盒壁 $O(R)$ 的一圈。每项均非负。

先估 $\log F$。平铺中面为边长 $a=\lfloor\theta R\rfloor$ 的方片，$\theta$ 固定充分小，令 [t1 有场分歧根 (3)](../../20261212-ising-cft-independent/rare.md) 所需缓冲 $La<d/2$。缺完整缓冲或不整齐的边片全部收入 $\mathcal R_W$。对内片 $Q$，固定其余中面所有自旋，改变 $Q$ 上任意图样时
$$
                 \operatorname{osc}_Q(\log F)\le K .               \tag{9}
$$
这里用 [t1 局部去接线末节](../../20261212-ising-cft-independent/local.md) 的任意图样赔率。变动片与两外层相隔 $d$，两外层的任意联合图样在两种条件下概率比上下有界。其余中面固定值是共同实场极限，在[赔率比较 (5)](../../20261211-tangent-uniqueness/harnack/transfer.md)中撤去共同场，用完整缓冲全格作上盖，正如[正支光滑 (6) 的证明](../../20261213-single-source-dynamics/work/smoothcold.md)。这一步并未在贴着钉扎的图上直接套有场单根。对非负函数 (7) 积分即得 (9)。边圈逐站处理，固定其他中面站，改变一站的赔率由有限能量有一致界，故单站振荡也至多 $K$。

由 Jensen，$H_i\le E_\mu\log F-E_{\pi_i}\log F$。在前述外两层的有序耦合中，逐站把低边界翻到高边界，比较每一步的条件中面期望。说明一步的估计。当前两种规格只有一个外分歧根 $w$，其余外层均共同固定。取高、低两份独立样本，用分歧实键展开。可以耦合这两种规格使得仅根所在的分歧实簇 $C_w$ 不同，且高减低在该簇等于二。确实保留第一份，另把原样本对中根簇上的两份值交换，取交换后的第一份作低样本。分歧站上两份共同场抵消，同意站与分歧站的边项亦抵消，分歧站间是耦合 $2J$ 的 Ising，开实键后各无根分歧簇颜色独立公平。交换根簇正把有序的两种外条件次序对调，故边际正确。特别若单步均值差为 $\delta_z$，则 $2P(z\in C_w)=\delta_z$。

内片的完整缓冲中无中面钉扎，此时应用 [t1 有场分歧根 (3)](../../20261212-ising-cft-independent/rare.md)，对每个 $z\in Q$ 都有
$$
 P(C_w\cap Q\ne\varnothing)\le K g_a^{-1}\delta_z .
$$
在 $Q$ 平均，再用 $g_a\asymp u^{-1}$，得到 $K u R^{-2}\sum_{z\in Q}\delta_z$。由于 (9) 对任意其他片取值均成立，逐片改写中面，两种耦合样本的 $\log F$ 之差的绝对值至多 $K$ 乘碰到的内片数加边圈不同站数。取期望，逐步加总，单站均值差望远镜相消，再平均外两层耦合即得 (8)。

## 3　由 GHS 的磁导数支付相对熵

写 $U^W_3(x,y,z)$ 为未缩放的三自旋联合累积量。中面分隔和 (7) 给精确式
$$
 Z(m_z-E_\mu\sigma_z)=b_i u C^W(y,z)+b_j u C^W(x,z)
                            -u^2 U^W_3(x,y,z).                     \tag{10}
$$
由 GHS，$U^W_3\le0$。又由 $\operatorname{Cov}(\sigma_x\sigma_y,\sigma_z)\ge0$，
$$
 0\le-U^W_3\le m_x C^W(y,z)+m_y C^W(x,z).
$$
有限正盒 $C^W\le C$ 仍由 GHS。故对固定 $R,n$，令 $W\to\infty$，(8) 的边圈项为 $o_W(1)$，在所论参数上一致，用 (3) 的横向尾和 $Z\ge b_i b_j$。主和中前两项由 (4)–(5) 与同一个分母下界支付常数，第三项改用 $Z\ge c_n^W$。对所有中面等权平均，GHS 允许将非负的 $-U^W_3$ 加总至全盒。而
$$
        -\partial_s c_n^W=\frac{u^3}{R^3}\sum_{z\in\Lambda_W}
                                      (-U^W_3(x,y,z)).
$$
于是
$$
 \operatorname{avg}_{n/4\le i\le3n/4}
        \log(1+c_n^W/(b_i b_{n-i}))
     \le K+\frac{K}{N}(-\partial_s\log c_n^W)+o_W(1).              \tag{11}
$$
这里 $b_i$ 虽然也随参数改变，从未对偏置律求导。先对 $s\in[0,S]$ 积分，再送 $W\to\infty$。左侧用 Fatou，右侧两端的对数差由 (3) 控制在 $K(1+N)$。用 $\log(1+x)\ge\log x$，恢复 $b_i$ 的多项式因子，得到
$$
 \int_0^S\operatorname{avg}_{n/4\le i\le3n/4}
       (f_i+f_{n-i}-f_n)\,ds\le K\log(2+N).                         \tag{12}
$$

## 4　望远镜、磁源单调性与两极限

令 $n=2k$。括号内表达式关于 $i$ 对称凹，在 $i=\lceil R\rceil$ 处至少 $-K$，由 (3) 及其移层界。故在中间一半上，由连接此点与中心的弦及其镜像，它至少是中心值的三分之一减 $K$。于是
$$
 \int_0^S (2 f_k-f_{2k})\,ds\le K\log(2+r).
$$
又 $f_k$ 凹且渐近斜率为 $\Delta_R/R$，故 $f_k-r\Delta_R\ge-K$，$2 f_k-f_{2k}\ge-K$，后者再用一次从 $\lceil R\rceil$ 到 $k$ 的弦斜率上盖从 $k$ 到 $2k$ 的弦斜率并用 (3)。于是可在积分内取绝对值，只改常数。沿 $k,2k,4k,\ldots$ 将相邻两项 $f_k/r-f_{2k}/(2r)$ 累加，用 (3) 的极限，得 (2) 第一式。

正场上扩大 $S$ 一个单位。$f_k$ 随 $s$ 非减，$\Delta_R$ 在 $[s_0,S+1]$ 上有[一致二分之一 Hölder 界](../../20261213-single-source-dynamics/work/gapvelocity.md)。在 $[s,s+\delta]$ 上平均，得到
$$
 -K/r\le f_k(s)/r-\Delta_R(s)
          \le K_{s_0}\sqrt\delta+ K\log(2+r)/(r\delta).
$$
取 $\delta=(\log(2+r)/r)^{2/3}$，得 (2) 第二式。

固定大物理时间 $r$，$k/R\to r$ 时格上 $c_k$ 沿原列收敛到正的连续场轴值，由[正支](../../20261213-single-source-dynamics/work/ordered.md)与 [t1 分离点极限](../../20261212-ising-cft-independent/point.md)。再令 $r\to\infty$ 用[共同谱底 (1)](../../20261213-single-source-dynamics/work/threshold.md)及 (2)，即得各参数点 $\Delta_R\to m_X$。由一致 Hölder 界在紧矩形上升级为 (1)。同样的有限距离误差界也传给连续磁二点。证明只控制指数率，尚未得到零横动量谱底原子的正下界。


## 5　共存线可以只用磁窗的中间三点总和

以下明确一个足够的零场输入。仍取 $t\in I$，$s=0+$，无限格正相。任取固定 $D<\infty$，$p,q$ 为支在 $|x|_\infty\le DR$ 和 $|y-ne_1|_\infty\le DR$ 上的概率权，可以依 $R,n,t$ 而变。令
$$
 \begin{split}
 a_n&=u^2\sum_{x,y}p_x q_y C(x,y),\\
 T_n&=\frac{u^3}{R^3}\sum_{x,y}p_x q_y
          \sum_{n/4\le z_1\le3n/4}(-U_3(x,y,z)).
 \end{split}                                                       \tag{13}
$$
$U_3$ 用无限正相未缩放自旋。只要每个充分大 $R,N=n/R$ 能选到这样的端点使
$$
                         T_n\le K N^{2-\eta}a_n,\qquad 0<\eta<1,    \tag{14}
$$
便有
$$
 |f_k/r-\Delta_R(t,0)|\le K' r^{-\eta},\qquad
                    \Delta_R(t,0)\longrightarrow m_X(t,0).         \tag{15}
$$
若 (14) 在紧温段上一致，则误差也一致，收敛在固定距离磁二点沿原列一致收敛的温段上一致。特别 $N^{3/2}$ 足以给 $r^{-1/2}$。若控制全格第三点的总和，GHS 直接给同样的中段估计。用固定磁窗时，按正支磁导数公式，全格和即 $-\partial_s a_n|_{0+}$，求导固定两窗。对固定格也可先在有限正盒积分 $s$ 再耗尽，三点由 (10) 后的 GKS 上盖和 $s=0+$ 二点尾支配，右端连续至零。此处的均值与协方差均取相应正支，未混入负相。

证明只改端点。令 $X=u\sum p_x(\sigma_x-m_x)$，$Y=u\sum q_y(\sigma_y-m_y)$。(5) 仍成立，常数依 $D$，因为每端时间至多偏离 $DR$，在 (3) 中用对应的有界移层。$a_n\asymp_D c_n$ 也成立，上盖用轴值，下盖用[共同谱底第 1 节](../../20261213-single-source-dynamics/work/threshold.md)的一范数轴值下盖和有界移层。熵下界中把 $c_n^W$ 换成有限正盒的 $a_n^W$。(10) 对端点按 $p_xq_y$ 平均，前两项仍付常数。这次在固定 $R,n,t,s=0$ 令 $W\to\infty$，第三项用紧随 (10) 的上盖及横向可和性。得到
$$
 \operatorname{avg}_{n/4\le i\le3n/4}
       \log(1+a_n/(b_i b_{n-i}))\le K+K T_n/(N a_n).
$$
与第 4 节同理，$n=2k$ 时
$$
           -K\le 2 f_k-f_{2k}\le K\log(2+r)+K r^{1-\eta}.
$$
除以 $2r$ 再二进望远镜得 (15)。若只在 $k/R$ 取二幂时有 (14)，先在该序列做望远镜即可得收敛，其他距离可用 $f_k-k\Delta_R/R$ 非减内插。若各 $t$ 仅有依 $t$ 的 (14)，固定 $t$ 的 (15) 仍成立。

