# 在无穷远处只取一次导数的同翻费用

三维单位最近邻、精确临界、零场无限自由态，固定整数 $k\ge1$。使用[历史稿的原格磁荷](history.md)、[行和亏损与同翻下盖](fisher.md)、[临界表起点](../bridge/critical.md)和[二站传回](../bridge/sparse.md)的候选输入。下文不涉及有限倾斜时的最优值，只在给定有限表上使用一个有界线性规划。它允许只用每个状态的总方差来作[整数标签分解](walk.md)。

## 定义

给一张原格表 $E$，$M=|E|$，真站 $x_i=\sigma_i,\ y_i=\tau_{ki}$。两层仍为独立的零场原图。令 $\Lambda$ 为在两层分别取远端磁荷再相加的线性泛函，每次先对另一层平均。对单层真站用 $\ell(\sigma_i)=1$ 的单位。特别有 $\Lambda(x_i)=\Lambda(y_i)=1$。表状态为 $u=(x,y)$，取非负数 $\pi(u,v)$，仅在 $u<v$ 的逐站有序不同状态上取值。要求
$$
       \sum_{u<v}\pi(u,v)\big[F(v)-F(u)\big]=\Lambda(F)
                          \quad(\text{所有实表函数 }F).             \tag{1}
$$
定义
$$
 \mathcal J_*(E)=\frac2M\max_\pi\sum_{u<v}\pi(u,v)
                  \#\{i:x_i(v)>x_i(u),\ y_i(v)>y_i(u)\}.
$$
可行性将在下文证明。由 (1)，每一层每一站的总翻号权为 $1/2$，故 $\sum\pi\le M$，上确界取得且 $\mathcal J_*\in[0,1]$。本页的表不要求在同一平面，$\pi$ 也不是两个独立抽样记录的乘积。

若有一组只读 $x_i+y_i$ 的函数 $F_l$，有限或可数，均对输入逐坐标递增，且
$$
             \sum_l F_l(z)=M^{-1}\sum_i z_i,\qquad
                      z_i=x_i+y_i ,
$$
和在所有状态绝对收敛，令 $a_l,b_l$ 为两层各自给该函数的磁荷。则
$$
                \mathcal J_*(E)\le\sum_l\min(a_l,b_l).              \tag{2}
$$
事实上 $a_l,b_l\ge0$，各自和一。把 $F_l$ 的输入改为 $D=x-y$ 时，$\Lambda(F_l(D))=a_l-b_l$，因为第二层全翻号使其磁荷反号。对任意两枚差表，取逐坐标较大及较小向量即得
$$
           \sum_l|F_l(D')-F_l(D)|
                                \le M^{-1}\sum_i |D'_i-D_i| .
$$
将 (1) 施于各 $F_l(D)$，对绝对值求和，左侧上盖是两层总位移和除 $M$ 再减同时翻号权的四倍除 $M$，即 $2-2\mathcal J_*$。用 $\sum_l|a_l-b_l|=2-2\sum_l\min(a_l,b_l)$ 即得 (2)。不需估计任何给定另一层时的条件方差。

## 沿观测流的微分下盖

设两表零场真实二点行和各至多为 $C L$，$L\ge1$。记 $\mathcal I_X(t),\mathcal I_Y(t)$ 为[行和稿 (2)](fisher.md)两层在零倾斜下的平移信息。取充分小的固定 $c_*>0$。则有
$$
 \boxed{\quad
       \mathcal J_*(E)\ge c\exp\left[
                -\tfrac12\int_{c_*/L}^1
                          (\mathcal I_X(t)+\mathcal I_Y(t))\frac{dt}t
                              \right] .
 \quad}                                                            \tag{3}
$$
常数可依赖行和上界中的 $C$。若不关心量级，任一固定有限表取足够大的 $L$ 即可，此处亦给出可行性。

在两层各选一枚远站 $o$，在本层以 $H=\sigma_o/G(0,o)$ 记远端读数，另一层按自己的远站同样定义。每层按 $bH$ 施场。先固定表和足够远的两站，**先在 $b=0$ 求导，后把两站送远**。在零场真实观测和[确定性观测流 (6)](../bridge/sparse.md)中，令 $V_i(t)$ 为流在 $b=0$ 的导数，这里不再除以 $g_R$。写 $c_{t,i}$ 为条件于真实报告后的站 $i$ 与 $H$ 的协方差。各站满足
$$
      1/2\le c_{0,i}\le2,\qquad 0\le c_{t,i}\le2,\qquad
           |T_{ijH}|\le C g_{1\vee |i-j|}.
$$
第一式用任一固定平移下远端二点的比趋一，第二式用任意实场的截断二点比较，第三式是[三点界 (3)](../bridge/uniform.md)前的最近对估计对配对 $i,j$ 和余点 $o$ 的使用。每层的距离始终用该层格步。取 $o$ 在整表直径以外充分远即可令所有比较常数与表无关。故 $\sum_j |T_{ijH}|^2\le C L$，且条件协方差的漂移绝对值至多 $C L$。按[对数起点 (2)–(4)](../bridge/critical.md)证明里的积分与负部下尾，有
$$
 \frac1M\sum_i E\log V_i(1)
          \ge -C-\tfrac12\int_{c_*/L}^1\mathcal I_X(t)\frac{dt}t ,
                      \qquad E V_i(1)=c_{0,i}.
$$
第二层用 $\mathcal I_Y$。同一证明只涉及求导位置 $b=0$ 的单时刻边际，故不要求在随远站变化的非零场下统一估计。

按[二值转换及真实站传回 (3)](../bridge/sparse.md)从同一份初始噪声在每层分别生成 $b=-\epsilon,+\epsilon$ 的叶表。每个 $b$ 的单层完整先验是加实场的铁磁模型，故有序性有效。两层初始噪声仍独立。按临界表稿，叶的正率导数非负，期望有常数上盖，取对数后只再付固定常数。两者在均匀位置的较小者记为 $U$。由 $\log\min=\log U_1+\log U_2-\log\max$ 和 Jensen，
$$
        E U\ge c\exp\left[
                 -\tfrac12\int_{c_*/L}^1
                              (\mathcal I_X+\mathcal I_Y)\frac{dt}t
                            \right].
$$
对每个固定远站，正负两端的叶率差值除以 $2\epsilon$ 逐样本趋于正率导数。用两站表、非负性和 Fatou，再用真实站传回，实际两端耦合中单位标平均同翻数除以 $2\epsilon$ 的下极限至少为 $c E U$。远站不是任何读标，所用热浴的本地参数有固定上盖。

将这份耦合投到两张真站表，去掉对角并除以 $2\epsilon$。总权由各站平均增量之和上盖，$\epsilon\downarrow0$ 时有 $O(M)$ 上盖，在固定有限表上可取子列极限。(1) 右侧此时是两层分别与各自 $H$ 的零场协方差之和。再把两远站送远，仍有统一总权上盖，故可再取极限得到 (1)，同时保留 (3)。无须先为远端磁荷规定一份有限强度的倾斜概率。

## 每个终深重选同一增幅

在[行和稿 (1)](fisher.md)中另取三角阵。终深 $j$ 的所有 $q_i$ 都取 $1+\delta$，$\delta=\delta(j)\downarrow0$，且 $j\delta^2\to\infty$。则可以选取真实规则表，使
$$
        \mathcal J_*(E_j)
               \ge c\exp\left[-\left(
                \frac{\kappa_X}{4d_X^2}+\frac{\kappa_Y}{4d_Y^2}+o(1)
                                    \right)j\delta^2\right].        \tag{4}
$$
确实，$L_i=((1+\delta)^{i+1}-1)/\delta$，故
$$
        \frac{\delta}{1+\delta}\le \alpha_i
                      \le\frac{\delta}{1+\delta}+\frac1{i+1}.
$$
后一式用 $(1+\delta)^{i+1}\ge1+(i+1)\delta$。于是 $\sum_{i\le j}\alpha_i^2\sim j\delta^2$。行和稿 (8) 及其小强度选取可对所有充分大 $j$ 一致，先把 $1/(i+1)$ 和 $\delta$ 同时压小再处理有限首段。沿任意 $j\to\infty,i\le j,i\to\infty$，该稿 (9)–(10) 收敛仍成立。用上式的平方和即可得到同一首项。按 (3) 得 (4)。所有这些选择只在每个固定终深先做逐步大半径极限。

这里的 (3)–(4) 仅是微分费用的估计，不能直接套用[有限倾斜历史上盖](history.md)来比较。下文[整数标签稿](walk.md)将直接使用 (2)。
