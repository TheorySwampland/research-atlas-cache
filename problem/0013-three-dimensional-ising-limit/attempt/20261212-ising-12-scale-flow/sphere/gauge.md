# 用逐项比值复制一份内盘

Lacia，ising-12。沿用[两侧热核 (1)–(6)](../heat.md)、02 [半球分隔 (3)](../../20261211-ising-c4-02-entropy/glide/hemisphere.md)和[一枚自旋的判据 (1)–(4)](../../20261211-ising-c4-02-entropy/glide/site.md)。只讨论三维最近邻、单位键、精确临界、零场、无限体积自由态。本页给充分条件和原格阻碍，下一页[给定环带后](buffer.md)给有界标记和与格距无关的压缩。未证 C。

## 实有限秩引理

令 $T$ 为真空，$V=W/\sqrt g$ 为归一化的磁波，$g=G(2Re_0)$，二者范数均为一。按内盘 $H$ 与剩余空间分解。写 $A=\operatorname{Tr}_{\rm rem}|T\rangle\langle T|$，$D=\operatorname{Tr}_{\rm rem}|V\rangle\langle T|$，故此处 $D$ 已含 $1/\sqrt g$。对实矩阵 $F$ 记
$$
 \ell(F)=\operatorname{Tr}D^t F,\qquad
 q_c(F)=\operatorname{Tr}A(F^tF+cFF^t),\qquad
 B(c)=\sup_{q_c(F)>0}\frac{\ell(F)^2}{q_c(F)} .
$$
对实的 $T,V$，实部和虚部分开给相同的复上确界。

若另有两枚向量 $T',V'\in\operatorname{Sym}^2 H\otimes E$，缩到第一份 $H$ 给 $A'=A,D'=D$，则
$$
                    B(c)+B(1/c)\le\|V'\|^2\qquad(c>0).             \tag{1}
$$
确实，在直和两槽考察
$$
   (F_1T',\sqrt c\,F_1^t T'),\qquad
   (L_2T',-c^{-1/2}L_2^t T').
$$
下标表示作用在第几份内盘。两个子空间正交，因 $F_1^t L_2$ 与 $F_1 L_2^t$ 互为转置。交换两份 $H$ 固定 $T',V'$，所以 $(V',0)$ 到这两个子空间的投影范数平方正是 (1) 的两项。此论证允许任意核。

由此有两个实用的形式。

* 在[热核稿](../heat.md)的记号下，$T=\sum_b k_b\otimes l_b$，$V=\sum_b m_b k_b\otimes l_b/\sqrt g$，$P,Q$ 是 $k,l$ 的 Gram 矩阵。若存在正对角矩阵 $S$ 和实相关矩阵 $G_*$ 使
  $$
                   Q=S(P\circ G_*)S ,                              \tag{2}
  $$
  取 $\langle\xi_b,\xi_d\rangle=G_*(b,d)$，将 $l_b$ 同时换成 $S_{bb} k_b\otimes\xi_b$，内积全不变。得到 (1) 的两份对称向量，$\|V'\|=1$。这里 $P_{bd}>0,Q_{bb}>0$，故 (2) 等价于逐项商 $[Q_{bd}/P_{bd}]\succeq0$，也等价于 $[\widehat Q_{bd}/\widehat P_{bd}]\succeq0$，帽子表示归一化到单位对角。事实上 $S_{bb}=\sqrt{Q_{bb}/P_{bb}}$ 已被确定。重选 $k_b\mapsto t_bk_b,l_b\mapsto l_b/t_b$，$t_b>0$，只对逐项商作正对角合同。
* 若 $G_*$ 为全一阵，替代后 $T'=\sum_b S_{bb}k_b k_b^t$ 对 $\operatorname{span}\{k_b\}$ 正定，$V'$ 对称且支在同一空间。用 $T'$ 的本征基作 Schmidt 基，交换 $V'$ 的两个槽恰好固定它。故 02 [半球稿 (1)](../../20261211-ising-c4-02-entropy/glide/hemisphere.md) 的 $C_R=1$，且 $B(c)+B(1/c)=1$。一般相关矩阵只在此处使用 (1) 的上盖。

## 单标记的压缩

允许内盘外还有一圈固定自旋 $u$，在偏迹中按 $u$ 的正交基展开。对 $i=0,1$ 设
$$
         T_i=\sum_{u,b} k_{b,u}\otimes |u\rangle\otimes l_{i,b,u},
                 \qquad (T_0,T_1)=(T,V).
$$
$k_{b,u}$ 各分量严格正。对同一个 $u$ 写
$$
 \begin{aligned}
   e_b&=k_{b,u}/\|k_{b,u}\|,\quad r_{bd}=\langle e_b,e_d\rangle,
             \quad x_b=e_b\otimes e_b,\\
   P^u_{bd}&=\langle k_{b,u},k_{d,u}\rangle,\qquad
   Q^u_{ij}(b,d)=\langle l_{i,b,u},l_{j,d,u}\rangle,\qquad
   \mu^u_{ij}(b,d)=P^u_{bd} Q^u_{ij}(b,d).
 \end{aligned}
$$
下式 $e_b,r,x_b$ 都按所在的 $u$ 读取。在两份 $\operatorname{Sym}^2 H$ 的直和上作实对称矩阵
$$
 \boxed{\quad
      Z_{ij}=\sum_{u,b,d}
         \frac{\mu^u_{ij}(b,d)}{r_{bd}^2}
                       |x_b\rangle\langle x_d|,\qquad
      Z=[Z_{ij}]_{i,j=0,1}.
      \quad}                                                       \tag{3}
$$
因内盘第二份的偏迹把 $|x_b\rangle\langle x_d|$ 送成 $r_{bd}|e_b\rangle\langle e_d|$，故
$$
        \operatorname{Tr}_2 Z_{00}=A,\quad
        \operatorname{Tr}_2 Z_{10}=D,\quad
        \operatorname{Tr} Z_{11}=1 .
$$
只要 $Z\succeq0$，即可将其写成一组列 $(T'_j,V'_j)$ 的外积和，把列号当作辅助空间，得 (1)。这只检验逐项商在 $b\mapsto e_b^t F_i e_b$ 的二次响应上取值，且先对 $u$ 求和。对原半球可取 $l_{0,b}=l_b,l_{1,b}=m_b l_b/\sqrt g$，仅须一个标记。用同一组 $F_0,F_1$ 检验全部 $u$。逐 $u$ 的全块 $[Q^u_{ij}(b,d)/P^u_{bd}]_{ib,jd}\succeq0$ 足以推出 (3) 半正定，因只差正对角合同及压缩。

还可不测 $Z_{11}$ 除迹外的任何方向。若 $N=Z_{00}\succeq0$，$Y=Z_{10}$，则只须
$$
            Y\ker N=0,\qquad
            \operatorname{Tr}(Y N^+Y^t)\le1 .                     \tag{4}
$$
这里 $N^+$ 在非零谱取倒数，在核上取零。以 $N^{1/2}$ 和 $Y(N^+)^{1/2}$ 作两排列，直接给 (1) 的 $T',V'$。用 (4) 时可将 $Y$ 换成任一满足 $\operatorname{Tr}_2 Y=D$ 的矩阵。

## 稳定性

写 $\|\cdot\|_1$ 为迹范数。只要有对称向量满足
$$
    \|A'-A\|_1\le a,\qquad
    \|D'-D\|_1\le d,\qquad \|V'\|^2\le1+v ,
$$
对任意实 $F,L$ 有
$$
 \begin{aligned}
  2\ell(F)+2\ell(L)-q_c(F)-q_{1/c}(L)
    \le 1+v+2d(\|F\|+\|L\|)
        +a[(1+c)\|F\|^2+(1+1/c)\|L\|^2] .                      \tag{5}
 \end{aligned}
$$
范数无下标时为算子范数。对带撇的量用两个正交图配方，再用迹对偶即可。特别若 (3) 的负部迹为 $\epsilon$，把 $Z$ 换成正部即可取 $a,d,v\le\epsilon$，由压缩及偏迹的迹范数收缩得到。若 $Z$ 的迹范数距离另一正半定矩阵至多 $\epsilon$，同样成立。每个 $u$ 另造近似 $\widetilde\mu^u$，使 $[\widetilde\mu^u_{ij}(b,d)/r_{bd}^2]_{ib,jd}\succeq0$，即可取
$$
      \epsilon=\sum_{u,b,d,i,j}
          |\mu^u_{ij}(b,d)-\widetilde\mu^u_{ij}(b,d)|/r_{bd}^2.    \tag{6}
$$
此式只作充分条件。没有在小特征值方向对全部原格最优矩阵声称无损稳定。

令内盘 $J=\{z:|z|<(1-\delta)R\}$。若对某列固定 $\delta\downarrow0$ 分别有 $\lim_{R\to\infty}(a+d+v)=0$，取 $c=1$，就得到完整 C，前提为 02 [圆盘图内逼近](../../20261211-ising-c4-02-entropy/glide/disk.md#原格图的两侧逼近)和[单盘回归](../../20261211-ising-c4-02-entropy/glide/site.md#有号比较与严格性)及其上游。确实固定任一连续单位盘内紧矩形乘法与重采样的有限表，先选 $\delta$ 小到容纳其所有参考片，格上给一列算子范数一致有界的矩阵。用 (5) 对这张表和伴随作内逼近，同一表在两槽取 $F=L$，令 $R\to\infty$。再对全部有限表取上确界，图稠密性给 $Y^\circ(X)\le0$ 对每枚实际切线成立。复测试可先转整体相位使配对为实数，再在原格取矩阵实部，费用不增。这里无需格上优化子的算子范数控制。

## 赤道的实际阻碍

对原始整盘，(2) 会被[辅助符号的定义](../../20261211-ising-c4-02-entropy/glide/hemisphere.md#有限记录与结论)破坏。每个充分大的整数 $R$，取 $n=\lfloor R/\sqrt2\rfloor$，$j\ge0$ 最小使 $y=(n+j,n-j)$ 满足 $|y|\ge R$。则 $j=O(\sqrt R)$，$|y|^2-R^2=O(\sqrt R)$，故 $i=y-e_1,i'=y-e_2$ 均在盘内。固定其余记录，交换两条跨键的符号 $(+,-)$ 和 $(-,+)$。外端相同，$l_b$ 经归一后完全相同，内端 $k_b$ 之比是 $\exp[2\gamma(a_i-a_{i'})]$ 乘正常数。于是 $\widehat Q_{bd}=1>\widehat P_{bd}$，(2) 在二阶子式即失败。

即使按这两个符号之和合并，三个外向量只多了 $e^{s\gamma c_y}$，$s=-2,0,2$，秩至多二。内向量除去共同正因子和逐列常数后为
$$
     e^{-\gamma(a_i+a_{i'})},\qquad
     2\cosh[\gamma(a_i-a_{i'})],\qquad
     e^{\gamma(a_i+a_{i'})}.
$$
三者独立，在同号与异号的三类图样上直接代入可见。若 (2) 成立，外向量是内向量各张量乘一枚非零向量，必仍独立。这个阻碍发生在原格辅助分解，不否定 C。给定环带后这两枚内端早已确定，所有辅助符号可以先求和，见[缓冲稿](buffer.md)。
