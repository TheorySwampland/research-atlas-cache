# 任意精度的白报告与两份磁响应的逐位置比较

用[原格梯度与重权 (1)–(3)](channel.md)、[分时粗化 (1)](coarse.md)、[正高度来源 (2)、(5)](flow.md)、[真面递增锥 (1)](cone.md)与各自的候选前提。固定实际磁切线 $X$，$K=g^2$，令 $D$ 为一枚固定面方片，$\rho\ge0$ 为其上有界可测精度，$t=\|\rho\|_\infty$。式中将 $\rho$ 在片外延零。令
$$
     Y=\sqrt\rho\,\xi+W,\qquad
     B_\rho=E[\,E[a_D\mid Y]\mid X\,],
$$
$W$ 为独立标准平面白噪声。对面积平方可积的确定窗 $f$，信号读作 $\xi(\sqrt\rho f)$，由面内二点行和定义。常精度时 $B_\rho$ 是[临界网格稿](../screen/grid.md)的 $a_{t,D}$。本页不要求先证明精确小片与白报告的等价。

## 结论

$B_\rho$ 和 $\xi(\rho)-B_\rho$ 均在[递增闭锥](cone.md)。取
$$
 k_0(r)=-K'(r)/r,\qquad
 \delta_X(r)=-rK'(r)/(2K(r)),\qquad d=|x-y| .
$$
以下距离为欧氏距离。以 $\mu_{B_\rho}$、$\nu_{B_\rho}$ 表[正高度来源](flow.md)、[面上位置矩](../screen/moment.md)。则有密度比较
$$
 \boxed{\begin{aligned}
 e^{-C_Dt}\rho(y) s k_0(\sqrt{d^2+s^2})
      &\le \mu_{B_\rho}(x,s,y)\le \rho(y) s k_0(\sqrt{d^2+s^2}),\\
 e^{-C_Dt}\rho(y) k_0(d)
      &\le \nu_{B_\rho}(x,y)\le \rho(y) k_0(d).
 \end{aligned}}                                                     \tag{1}
$$
第一行 $s>0$，第二行 $x\ne y$。常数不依赖切线和精度。因而几乎处处，
$$
 \boxed{\begin{aligned}
 e^{-C_Dt}\int\rho(y)K(d)\,dy
       &\le E[\xi(x)B_\rho]\le\int\rho(y)K(d)\,dy,\\
 e^{-C_Dt}\int\rho(y)\delta_X(d)K(d)\,dy
       &\le E[V(x)B_\rho]\le\int\rho(y)\delta_X(d)K(d)\,dy .
 \end{aligned}}                                                     \tag{2}
$$
即小精度时有逐位置的相对 $O_D(t)$ 误差。任意有限正精度在相应支撑上给严格正的密度，但未得扣去同一磁窗伸缩率后的符号。若 $D$ 半宽为 $R$，可将 $C_Dt$ 写成 $C R^2 K(R)t$，因为改长度单位时白噪声按面积平方根换元，磁场再除以 $g(R)$。

## 远端和普通递增性

缩放后固定一枚边长一的 $D$。用离 $D$ 距离 $L+O(1)$ 的远面磁概率窗除以 $K(L)$ 作目标 $F_L$，窗权光滑非负且为同一固定窗的平移。按[远端磁荷 (2)](charge.md)，$E[F_L\mid\xi_D]$ 在上确界中趋于 $a_D$。原格上用同一窗、同一切线的 $K(L)$ 和格磁单位，记作 $F_{L,n}$。在一切对 $D$ 的预测中，可先用距远窗固定正距的盒壁预测替换目标，给出固定 $L$ 时一致有界的替身。计算符号或协方差时仍取原始磁窗。置
$$
     k_n(i)=E[F_{L,n} X_i],\qquad
     k_-=\inf_{i\in D_n} k_n(i),\quad k_+=\sup_{i\in D_n} k_n(i).
$$
先送 $n\to\infty$ 后送 $L\to\infty$，二者都趋于一，由[清洁盒内点正则性 (6)][noise]与二点极限，或原格远端磁荷对固定支撑的比较及二点相对正则性。

取 $t>0$，置 $c=\sqrt{\rho/t}$，$c_n$ 取其格胞平均，$\rho_{n,i}=t c_{n,i}^2$。给出[分时粗化稿](coarse.md)的 $k$ 段完整报告 $Y_j=\sqrt\tau\,c_n U+N_j$，总精度 $t$，$U_i=X_i/n$。$M$ 表目标 $F_{L,n}$ 的后验。定义
$$
                C_i=\operatorname{Cov}(F_{L,n},X_i\mid Y).
$$
由[原格梯度 (1)](channel.md)及非负窗平均，
$$
      0\le C_i\le k_n(i),\qquad
       \partial_{Y_{j,i}}M=\frac{\sqrt\tau}n c_{n,i} C_i .           \tag{3}
$$
将 $M$ 在给定真实信号时对私有噪声平均，作为格站磁变量的函数，其对 $X_i$ 的导数在 $[0,\rho_{n,i}k_n(i)/n^2]$。这里对任意实报告输入求导，故两种自旋之间的整个区间均适用。此函数和将它从 $k_+\sum_i \rho_{n,i}X_i/n^2$ 中扣掉所得的函数都逐站递增。按[白报告 (3)][noise]及[有界位置权](coarse.md#有界位置权)，完整报告的后验和固定磁柱的配对传到切线。先过格极限再送远，利用[递增闭锥 (1)](cone.md)的弱形式，证普通递增性。$t=0$ 的结论直接成立。

## 重权测试中的梯度

以下先固定 $L$，取[分时粗化 (1)](coarse.md)中的 $\epsilon$ 及相应分块 $P_j$。允许 $\epsilon\to0$ 时各网格宽度同时趋零。粗报告后验记为 $M_P$。用 $\mathcal Z$ 记所有粗报告。信号位置的导数密度为
$$
     T_i=n c_{n,i}\sum_{j=1}^k\sqrt\tau\,
                                 (\nabla_j M_P)_i .
$$
这里 $\nabla_j M_P$ 按原格的标准正交坐标写成分块常数。由 (3) 及[分时粗化 (1)](coarse.md)，
$$
 \begin{aligned}
     T_i&=c_{n,i}\sum_j\tau
                     (P_j(c_n E[C\mid\mathcal Z]))_i +e_i,\\
     \limsup_{n\to\infty}\frac1{n^2}\sum_i E|e_i|^2&\le t\epsilon^2 .
 \end{aligned}                                                       \tag{4}
$$
在求导前后都没有把给定粗报告的后验当成逐站实场。

取非负、非零的正高度磁窗 $F=X(\phi)$，并用[正高度稿 (5)](flow.md)的 $A_b^y$。在每个固定 $b>0$ 及位置 $y$，以
$$
           W_b(y)=\Gamma_\xi(A_b^y,F),\qquad
                 k_b(y)=\frac{g(b)}b E W_b(y)
$$
表示原格版本，$\xi$ 为真实底面。令 $E^{b,y}$ 是按 $W_b(y)/E W_b(y)$ 重权的期望，重权时噪声仍独立。$W_b(y)$ 是[原格梯度稿](channel.md)所用权的非负组合。该稿 (1)–(3) 在乘各站 $0\le c_{n,i}\le1$ 后仍成立，因协方差漂移的每项只乘 $c_{n,i}^2$，新息方向只乘 $c_{n,i}$。故
$$
   e^{-C_Dt} k_n(i)\le E^{b,y} E[C_i\mid\mathcal Z]\le k_n(i),
                \qquad |E^{b,y} e_i|\le e^{C_Dt}\|e_i\|_2 .        \tag{5}
$$
后一式用重权的**报告**边际密度二次矩，常数不随 $b,y$ 变化。

将 (4)–(5) 乘以 $w(y)k_b(y)$，$w\ge0$ 光滑紧支，按 $y$ 的格胞积分，$T_i$ 在 $i$ 的格胞上使用。主项夹在以下两项之间，
$$
    \begin{gathered}
       k_- e^{-C_Dt}\int w k_b \rho_P^{(n)}
                 \quad\text{与}\quad k_+\int w k_b \rho_P^{(n)},\\
             \rho_P^{(n)}=c_n\sum_j\tau P_j c_n .
    \end{gathered}
$$
误差至多 $e^{C_Dt}\|w k_b\|_2(\sum_i E|e_i|^2/n^2)^{1/2}$。这一式只在 $D$ 上积分，边缘格胞取整可在固定分块及 $b$ 下略去。

## 传递

固定 $b,L$ 和所有粗网格。以相同记号表切线版本。令
$$
      H_P(\xi)=E_W M_P((\sqrt\tau c\,\xi+N_j)_{j=1}^k),
$$
其中 $M_P$ 只保留给定粗坐标，$E_W$ 积掉全部私有噪声。这是有限个确定面窗的光滑柱，其一阶导数密度是 (4) 中 $T_i$ 先对私有噪声积分再传极限的版本。确切地，每个粗块使用归一指标向量；格上 $\sqrt\tau c_{n,i}/(n\sqrt{\#\mathrm{块}})$ 是该坐标对 $X_i$ 的导数，乘 $n^2$ 后趋向面窗 $\sqrt\tau c(y)/\sqrt{|\mathrm{块}|}$。故上一节的被夹项在格极限后给
$$
          \frac{g(b)}b\int w(y)
             E\big[ W_b(y)\,\nabla_y H_P(\xi)\big]\,dy .            \tag{6}
$$
$\nabla_y$ 表面窗的一般柱函数导数密度。

说明此处的收敛和一次分部积分。固定维数的报告预测和其一阶导数是有限维高斯似然积分的商及商的导数。在紧集上由联合收敛和统一高矩局部一致收敛。固定这些分块时，导数有关于报告坐标的统一多项式上盖。事实上由 Jensen，观测似然的分母去掉高斯常系数后至少 $e^{-C(1+|v|^2)}$，$v$ 为观测坐标。先验中每个信号坐标有统一次高斯尾，用上述分母下盖并与一取小，得给定 $v$ 后的信号任意固定矩至多 $C_p(1+|v|)^p$。目标可用固定远端的有界替身。故可按普通报告的高矩去截断。给定完整面的协方差在固定 $b$ 下用[整面强收敛][sharp]及磁窗的 Wick 高矩。移动窗在紧集上可固定有限网格逼近，因固定 $b$ 时其体窗平移在二次及任一有限次范数连续，格上同样有一致模。确定输入 $c_n$ 的面积二次收敛足以传递各固定块和乘积中的系数。这样得到 (6)，以及 $k_b$ 的极限。

送 $b\downarrow0$，(6) 趋于 $E[H_P L_w u_F]$，由[正高度稿 (5)](flow.md)。该式对本页的有号柱仍成立，原证明在分部积分时并未要求导数正。允许有界可测面窗，因面窗可取等上界光滑逼近，按面积二次收敛用 Wick 传递各柱坐标。导数中的确定窗按 [03 曲线 (1)–(2)][curve]的面积版使用，误差由二点可积上盖及有界逼近付出。光滑柱导数的多项式增长先截断再由高矩恢复。同时 $k_b$ 在固定紧集一致趋于
$$
                  k(y)=\int\phi(x,s)\,s\,k_0(\sqrt{|x-y|^2+s^2})\,dx\,ds ,
$$
这是镜像二点差的极限。因而 (6) 的两侧保留上一节的主项，将 $\rho_P^{(n)}$ 换成 $c\sum_j\tau P_j c$，误差上盖变为 $e^{C_Dt}\sqrt t\,\epsilon\|w k\|_2$。

现在令 $\epsilon\downarrow0$ 并让每段分块的最粗宽度也趋零，则 $c\sum_j\tau P_j c\to\rho$ 于面积一次范数。$H_P$ 在二次空间趋于用全部白报告预测 $F_L$ 再积去噪声的读数，因二幂投影可同时包含任意固定级，后验最优性及鞅极限即可。最后送 $L\to\infty$，$H_P$ 的该极限趋于 $B_\rho$。这给
$$
        e^{-C_Dt}\int w\rho k\le E[B_\rho L_w u_F]\le\int w\rho k .
$$
对体窗和面窗作正测度延拓，即 (1) 第一行。按[分离通量 (1)](aperture.md)在第一位置取近面磁窗 $2g(h)A_h^x/h$ 及分离测试，得 (1) 第二行。再按[正高度来源 (2)](flow.md)的高度积分和[位置矩 (2)](../screen/moment.md)即得 (2)。

[noise]: ../../20261211-tangent-uniqueness/fk/trace.md
[sharp]: ../../20261211-tangent-uniqueness/fk/sharp.md
[curve]: ../../20261211-ising-c4-03-even-channel/curve.md
