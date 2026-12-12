# 一棵树同时表示弥散正源的磁荷和三次项

采用[正实分组 (2)](diffuse.md)、01 端[切分 (1)–(4)][cut]、[条件消息 (2)–(8)][message]、[分组误差 (5)–(10)][group]和[复核稿][audit]的候选上游。下面取一枚实际磁切线 $Z$ 的任意正常数倍。完全相同的切分可同时用于固定有限枚二点双向可比的切线。这里不要求全排名序、尺度律或回返。与 01 端[虚轴流 (1)][flow]的平方根结论有关。本页只需正实磁荷。由此得到[真实三次变分值](value.md)和[谱平方](square.md)。

## 结论

设 $h$ 为非负非零有界紧支体窗，$g=\sqrt{K_Z}$，$m(v)=\int v$，$I=m(h)$，
$$
 b_*=\sup_{x,r}g(r)h(B_r(x)),\qquad
            A_Z(v)=-[t^3]Q_Z(tv).
$$
$h(B)$ 表盒内质量，半径用最大范数。若 $b_*\to0$ 且 $A_Z(h)\le M I$，$M$ 固定，则可选一列有限分区树 $\mathcal T$。每个非叶 $C$ 有依赖于 $Z,h,\mathcal T$ 的非负标量 $\lambda_{C,Z}$。叶为最细分区的盒。对 $0\le v\le h$ 定义
$$
 \begin{aligned}
        q_D(v)&=v(D) &&(D\text{ 为叶}),\\
        x_C&=\sum_{D\in{\rm ch}(C)}q_D(v),\qquad
        q_C(v)=\frac{x_C}{\sqrt{1+2\lambda_{C,Z} x_C^2}}
                        &&(C\text{ 为非叶}),\\
        Q_{\mathcal T,Z}(v)&=q_{\rm root}(v),\qquad
        A_{\mathcal T,Z}(v)=\sum_{C\ {\rm 非叶}}\lambda_{C,Z}v(C)^3 .
 \end{aligned}
$$
则
$$
 \boxed{\quad
    \sup_{0\le v\le h}
      \big(|Q_Z(v)-Q_{\mathcal T,Z}(v)|
             +|A_Z(v)-A_{\mathcal T,Z}(v)|\big)=o(I).
 \quad}                                                             \tag{1}
$$
$A_{\mathcal T,Z}$ 正是 $Q_{\mathcal T,Z}$ 的三次损失。叶盒和内部参数对**所有** $v$ 同时使用。给定任意有限 $B$，也可同时用于 $0\le v\le B h$，只需在开头把底窗放大 $B$。对逐渐增大的 $B$ 可按固定 $B$ 的结果对角选取。这些上盖不涉及 $h$ 的密度、支撑直径或方差。

## 一组的参数

取[实轴稿](diffuse.md#正实轴的分组逼近)对 $h$ 的随机二分盒树，截到深度 $n$，以独立均匀偏移按不超过 $l$ 代一组。仅保留组的顶层和底层，所得为 $\mathcal T$，故 ${\rm ch}(C)$ 指一组的底层。每个底盒 $D$ 取同一固定缩放光滑概率窗 $\rho_D$，支撑在盒心的内区，离壁至少为其最长边 $r_D$ 的固定倍。置 $m_D=h(D)$，$g_C=g(r_C)$，$b_C=g_C m_C$。非空组定义
$$
     P_C(y)=A_Z\left(\sum_{D\in{\rm ch}(C)} y_D\rho_D\right),
             \qquad
     \lambda_{C,Z}=\frac{P_C((m_D)_D)}{m_C^3}.                     \tag{2}
$$
质量零的盒可去掉。特别地，若同时有一对 $X,Y$ 且 $A_X\le c A_Y$ 在所有光滑正窗上成立，则每一组都有 $\lambda_{C,X}\le c\lambda_{C,Y}$。

对 $0\le y_D\le m_D$，由[三标核 (1)][cubic]和固定层宽，
$$
             0\le \partial_{y_D}P_C(y)\le C_l b_C^2,\qquad
             \lambda_{C,Z}m_C^2\le C_l b_C^2 .
$$
因 $\sum y_D\rho_D$ 的密度至多 $C_l m_C/r_C^3$，其三标势处处至多 $C_l g_C^2 m_C^2$。把 $y_D$ 改为 $m_D$ 乘共同的 $\bar r_C=\sum_D y_D/m_C$，有
$$
     \left|P_C(y)-\lambda_{C,Z}\left(\sum_D y_D\right)^3\right|
          \le C_l b_C^2\sum_D m_D\,|y_D/m_D-\bar r_C|.             \tag{3}
$$

## 用同一个组内平均

第一次取 $y_D=Q_Z(v\mathbf1_D)$，第二次取 $y_D=v(D)$。对应的 $y_C$ 按同一方式定义。两次都有 $0\le y_C\le\sum_D y_D\le m_C$，前者用 GHS 的次可加性。故
$$
  \sum_C\sum_{D\in{\rm ch}(C)}
               m_D(y_D/m_D-\bar r_C)^2
        =\sum_C\left(\sum_D y_D^2/m_D-m_C\bar r_C^2\right)
        \le\sum_C\left(\sum_D y_D^2/m_D-y_C^2/m_C\right)\le I .      \tag{4}
$$
$C$ 遍历非叶。按[切分稿 (4)][cut]的逐树上盖及三标比较，
$\sum_C b_C^2m_C\le C A_Z(h)$。因此 (3) 在整树上的总误差由 Cauchy 上盖为 $C_l b_*\sqrt{I A_Z(h)}$。这里需要子盒的平方差求和，只靠各项均有界会留下随树深度增长的费用。

## 磁荷

第一次取值时，用[实轴分组 (2)](diffuse.md)及其底层自项估计得
$$
   y_C=\sum_D y_D-P_C((y_D)_D)+e_C(v),\qquad
   \limsup_{n\to\infty} E \sup_{0\le v\le h}\sum_C |e_C(v)|
       \le (C/l+C_l b_*^2) A_Z(h).                                  \tag{5}
$$
这里期望也可取对以下显式上盖的期望。

说明一致性。切面从始至终依 $h$ 选择。对任意 $v\le h$，正实消息的子树绝对增量总和不超过 $2h(C)$，全部叶上界用 $h$ 的同一密度和同一 $\tau_n$。因而[条件消息 (4)–(7)][message]及其实场版本中每一处的 $H,R,K$ 仍取 $h$ 的量。特别在[分组稿 (6)–(9)][group]对每一个出现的奇差、偶差分别代入其几何上盖后，右边不含 $v$。末端使用[复核稿末段][audit]的 $C\delta H_C^2/g_C$。底层三次自项也由 $C g_D^2m_D^3$ 上盖。故同一树及偏移下这些上盖对每个 $v$ 成立。取格极限时逐个 $v$ 证明即可，最后只对上述可测的共同上盖平均。叶的总误差 $\sum_D|y_D-v(D)|$ 由 $O(\tau_n^2 I)$ 上盖。

用 (3)–(4) 和
$$
     \left|x-\lambda x^3-\frac{x}{\sqrt{1+2\lambda x^2}}\right|
                     \le C\lambda^2 x^5\qquad (x,\lambda\ge0)
$$
把每步改成 $q_C$ 的递推。最后一项误差之和至多 $C_l\sum_C b_C^4m_C\le C_l b_*^2 A_Z(h)$。每个递推对任一儿子的偏导数在 $[0,1]$，故根上费用不超过所有局部费用之和。先固定 $l$，让 $n$ 足够大，再用 $b_*\to0$，最后送 $l\to\infty$，即得磁荷部分。

## 三次项

第二次取值时，(3)–(4) 只需将 $\sum_C P_C((v(D))_D)$ 与 $A_Z(v)$ 比较。把其中各个 $\sum_D A_Z(v(D)\rho_D)$ 自项扣掉。按[分组稿 (10)][group]，这些自项的期望之和至多 $C A_Z(h)/l+o_n(1)$，一致于 $v\le h$。扣除后，每个有序三点组恰在它首次分入不同底盒的那一组出现一次。积分核由实际三点核 $p_Z(x,y,z)$ 换成各自所在底盒的独立代理概率下的均值。直至物理叶仍未分开的部分按真实直径能量随 $n$ 趋零，固定 $h$ 即可。

这里记三点真实直径为 $d>0$，二分树上的首次分开盒为 $E$，不必是组顶盒。代理点的直径总至少是 $c d$。确实至少有两枚不同底盒，最大底盒的代理点离其余底盒的距离至少为其边长的固定倍。若此边长小于 $d/4$，也可直接用真实点移动距离的上盖。于是两核均不超过 $C g(d)^2$。下述坏事件的概率可逐三点上盖。

* 给定 $K>1$，有 $r_E>Kd$ 的概率至多 $C/K$，由[切分稿 (4)][cut]证明中的首次分离上盖。
* 若从 $E$ 到本组底层不足 $s$ 代，除末端截断外，条件于二分树该事件的概率至多 $s/l$。末端取 $n\to\infty$ 后消失。
* 其余情况下，各代理点最多移动 $C(2/3)^{\lfloor s/3\rfloor} Kd$。按[三标核 (1) 及其说明][cubic]，以 $g(d)^2$ 归一后的核在直径介于固定正上下限时一致连续，允许两点重合而第三点分离。故固定 $K$ 后，$s$ 足够大可使相对上述单位的误差任意小。

将绝对误差以 $h^{\otimes3}$ 积分，同时支付所有 $v\le h$。先取 $K$ 大，再依次取 $s,l$ 大，接着取 $b_*$ 小和 $n$ 大，三次项也得到 (1) 的期望上盖。因 $A_Z(h)\le M I$，两部分除以 $I$ 后同趋零。固定有限枚场时将这些非负上盖相加，可选到同一有限树。至此证明 (1)。

[cut]: ../../20261211-c4-01-dilation-order/terminal/cut.md
[message]: ../../20261211-c4-01-dilation-order/terminal/message.md
[group]: ../../20261211-c4-01-dilation-order/terminal/diffuse.md
[audit]: ../../20261211-c4-01-dilation-order/audit/diffuse.md
[flow]: ../../20261211-c4-01-dilation-order/rank/flow.md
[cubic]: ../../20261211-c4-01-dilation-order/audit/cubic.md
