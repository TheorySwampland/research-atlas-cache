# 在第一层细胞内保留全部二次响应

ising-04，Lacia。用 [首项稿](limit.md) 的单位、$D,\epsilon_T,K_X,C_Y$ 和候选前提。另依赖 [锐面分隔][sharp]、[局部均值 (1)][interior] 和 [双层积分][integral]。本页证明
$$
       \liminf_{T\to\infty}
           \frac{\Pi_D-M-\tfrac12\int K_X(x)C_Y(Dx)\,dx}
                {\epsilon_T}\ \ge0 .                               \tag{1}
$$

## 先把真作用移到两个正恒源

在物理长方体 $B$ 中取第一层，第二层取 $DB$。分别按两个盒内的常源一作归一改权，以下记为 $P_X^+,P_Y^+$。设 $X_0=X-1,Y_0=Y-1$。逐有限盒有
$$
 \log E e^{\int_B X(x)Y(Dx)\,dx}
     =\Lambda_X(\mathbf1_B)+\Lambda_Y(\mathbf1_{DB})-|B|
               +\log E_{+,+}e^{\int_B X_0(x)Y_0(Dx)\,dx}.          \tag{2}
$$
先固定 $T,d$，在长方体三边趋无穷时，等号右端前三项之和除以体积趋 $M$。用 [正源极限 (1)][periodic]，两层在各自盒内的均值密度至多一，且与一的差按体积平均趋零。

取 $\ell\ge2$ 固定，$r=\ell/T$，以下 $T$ 足够大使 $r<1$。在 $B$ 内排入边长 $r$ 的平行小立方 $A$。可取格步 $(1+\xi)r$，$\xi>0$，各闭包互离。给定第二层和第一层在所有小立方之外的资料 $\mathcal F$，小立方内部独立，条件律各自只读盒面。记 $S_A=\int_A X_0Y_0(D\cdot)$，$\mathcal V_A=\operatorname{Var}_{+,+}(S_A\mid\mathcal F)$。则
$$
 \log E_{+,+}e^{\int_B X_0Y_0(D\cdot)}
             \ge \sum_A \left[\tfrac12 E\mathcal V_A
                   - C E|S_A-E[S_A\mid\mathcal F]|^3\right].        \tag{3}
$$
这里用外部 Jensen、条件乘积和有条件均值为零时的 $\log E e^W\ge E W^2/2-C E|W|^3$。后式可在 $E|W|^3$ 小时展开到二次，大时用 Jensen 与二次矩上盖。没有放入右侧的一次项是全体 $B$ 上两层均值偏差的乘积积分，非负。投影和乘积可先用有限分片，按[双层积分][integral]及下述矩上盖传递。

## 四阶误差

在正场下用两份独立同律的自旋取差。任意偶数个给定站的差乘积期望非负，且不超过零场差的对应值。确实在两份副本的差域上展开整数流，揭出所有带标分量，余下图的场配分与全图配分之比平方至多一，用 GKS。详见 [01 双层求和 (4)][fold]，将虚场换成实正场，权重不变。零场上界由 Wick 给全部配对，差的因子吸收入常数。对两层独立地做这一步，Jensen 先将中心化换为独立副本差。对于盒内两层各自扣掉自身均值的乘积积分 $S_A^c$，
$$
   E|S_A^c|^4\le C
          \left[\int_{A^2} K_X(x-y)K_Y(D(x-y))\,dx\,dy\right]^2 .
                                                                    \tag{4}
$$
同配对直接给右侧。异配对是两个压缩协方差算子交替的四次迹，以正算子的二次迹不超过迹平方即得。有限分片可先以非负简单窗求和，极限用二点局部平方可积。$S_A$ 中另含两份均值偏差。对固定 $T,\ell$，它们均有一致上盖，且在远离大盒壁时一致趋零，后者用固定大内盒的均值与常场夹逼，或按[正源极限 (1)][periodic]在体积平均下处理。故这些项对小盒四次矩的影响在大盒极限的平均中消失。条件中心化至多另付固定常数。

以 $x-y=z/T$ 换元，在 $|z|_\infty\le \ell$ 上按[首项稿 (3)](limit.md)下方的近轴支配，(4) 括号至多 $C_\ell r^3\epsilon_T$。因此 (3) 的三阶费用在大盒极限中每体积至多 $C_\ell r^{3/2}\epsilon_T^{3/2}=o_\ell(\epsilon_T)$。

## 取出条件方差

按全方差公式，$E\mathcal V_A$ 是给定第二层后的方差均值，扣去第一层条件平均与同一第二层配对所得的方差均值。首项在大盒平均中给
$$
                         \int_{A^2} C_X(x-y)C_Y(D(x-y))\,dx\,dy .   \tag{5}
$$
在固定小盒上的传递用 [正源极限 (1)][periodic] 及 $K_X K_Y(D\cdot)$ 在有界盒上可积。具体地，有限盒内均值增加、截断二点下降至常场值。给定远离大盒壁的小盒，固定扩大盒与全空间把其夹住，最外层固定扩大半径最后送无穷。全程 $0\le\Gamma_{X,B}\le K_X$，另一层同样，均值偏差有界。边缘一圈的体积比例趋零。

说明扣掉的项小。固定 $0<\delta<1/4$，把 $A$ 分成距边界至少 $\delta r$ 的核心及余下的边带。边带的条件预测方差至多是原边带读数的方差，仍用 (5) 但两标限在边带，故至多 $C\delta r^3\epsilon_T$，用[首项稿 (3)](limit.md)后的全空间积分上盖。核心内条件均值的绝对值至多 $C_\delta g_X(r)$，在每点内接边长与 $\delta r$ 可比的小立方，用[常源内区][interior]及[实际尺度换算][shell]再作条件平均即可。故核心的预测方差在大盒极限平均中至多
$$
       C_\delta g_X(r)^2 r^3\int_{|x|_\infty\le r}C_Y(Dx)\,dx
       \le C_\delta r^3 g_X(r)^2\, \frac{r}{T^2}
       \le C_\delta r^3\epsilon_T \ell^{1-2\alpha}.                 \tag{6}
$$
中间用正源截断二点在任意平行横平面上的一致积分上盖，由 (3) 的径向界与 $2\beta<2$。两块合计至多各上盖之和的两倍。

最后 (5) 除以 $r^3$ 是全空间积分乘窗 $\prod_i(1-|x_i|/r)_+$。按[首项稿的可积支配](limit.md#直接的积分估计)，除以 $\epsilon_T$ 后，先 $T\to\infty$ 再 $\ell\to\infty$ 可以撤去此窗，也可换回 $K_X$。小立方密度为 $(1+\xi)^{-3}/r^3$。固定 $\delta,\xi$ 送 $\ell$ 后，(6) 消失，再送 $\delta,\xi\downarrow0$。由 (2)–(5) 得 (1)。

[sharp]: ../../20261211-tangent-uniqueness/fk/sharp.md
[interior]: ../band/interior.md
[shell]: ../band/shell.md
[periodic]: ../band/periodic.md
[integral]: ../relative/continuity.md
[fold]: ../../20261211-c4-01-dilation-order/covariance/ghost.md
