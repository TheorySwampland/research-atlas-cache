# 按剩余磁响应分配揭示速度

ising-c4-04，Lacia。使用题设临界自由无限格在任意有限站集的真实边际。这一页也适用于任一严格正的有限自旋表，只要固定任意部分后的所有二点协方差非负。有限表的等式与不等式直接证明。

查重见 [按固定概率揭示](../20261211-ising-kac-fold/reveal.md)、[按创新驱动作正鞅](../20261211-ising-kac-fold/martingale.md)、[双层连续配平](../20261211-ising-c4-10-replica-coupling/clock/terminal.md)。这里每次只读一份先验内的一个未读真自旋，速率取给定目标下该站影响体积的倒数。没有更动原模型。

## 最大相关方向是预先指定的正磁窗

令 $\sigma=(\sigma_i)_{i\in D}$，$D$ 有限，指定 $f_i>0$，$S=\sum_i f_i\sigma_i$，$V=\operatorname{Var} S$。令 $\mathcal F_t$ 为截至 $t$ 已揭示的站点、时刻和自旋。$E_t,C_t$ 表后验期望与协方差，后者也表自旋协方差矩阵。略去 $t$ 下标，写
$$
       v_i=C_{ii},\qquad a_i=C(\sigma_i,S)=\sum_j C_{ij} f_j,\qquad
       \chi=C(S,S)=\sum_i f_i a_i .
$$
已揭示站的行、列为零，后文的商只在未揭示站取。在当前状态，每一未揭示站以速率
$$
                       \lambda_i=f_i v_i/a_i\in(0,1]               \tag{1}
$$
揭示它的真实自旋。等候时间和选择只用已给信息及独立随机数，故后验始终为给定已读图样的真先验。揭尽后为吸收态。

对任意实函数 $F,G$，有
$$
  \begin{split}
       E\, C_t(F,S)&=e^{-t} C_0(F,S),\\
       e^s E C_s(F,F)&\le e^t E C_t(F,F)
                  \qquad (0\le s\le t).
  \end{split}                                                       \tag{2}
$$
故从原样本到完整时刻 $t$ 记录的最大相关系数恰为 $\sqrt{1-e^{-t}}$，$S$ 给出等号。经由记录独立重抽原样本的 Markov 算子 $K_t$ 满足
$$
        K_t(S-E S)=(1-e^{-t})(S-E S),\qquad
              0\preceq K_t|_{\mathbf1^\perp}\preceq(1-e^{-t})I .    \tag{3}
$$
只要初始自旋协方差的正边图连通，$t>0$ 时最高非平凡特征空间为该一维空间。

证明用单个二值变量的回归。固定记录后再读 $j$，均值增量是 $C(F,\sigma_j)(\sigma_j-E_t\sigma_j)/v_j$。条件协方差的无穷小漂移因此为
$$
       \mathcal G C(F,G)=
          -\sum_j (f_j/a_j) C(F,\sigma_j) C(G,\sigma_j).           \tag{4}
$$
$\mathcal G$ 是记录链生成元。令 $G=S$ 得第一行，且 $e^t C_t(F,S)$ 是鞅。对任意未读站权 $u$，
$$
 \sum_i \frac{a_i}{f_i}u_i^2-u^T C u
             =\tfrac12\sum_{i,j} C_{ij} f_i f_j
                           (u_i/f_i-u_j/f_j)^2\ge0.                 \tag{5}
$$
以 $F$ 先投影到当前自旋的中心化线性张成，设其系数为 $u$。则 (4) 右端取负后至多为 $u^T C u$，由 $C\preceq \operatorname{diag}(a_i/f_i)$ 作合同变换即知。再用正交投影得第二行。初始图连通时，(5) 中只有比例于 $f$ 的权取等。若在初态有严格不等，则对任意正时间都有正概率未发生跳，故积分后仍严格。最后 $E[F K_t G]=E[(E_tF)(E_tG)]$ 给 (3)。

## 一枚随揭示移动的标记

设当前未读集为 $U$。在 $\chi>0$ 时定义
$$
       \pi_i=f_i a_i/\chi,\qquad
       P_{ij}=C_{ij} f_j/a_i\quad(i,j\in U).
$$
$P$ 为可逆 Markov 矩阵，$\pi_iP_{ij}=f_i f_j C_{ij}/\chi$。由 (2)，在任一固定终止时刻用
$$
                            e^t\chi_t/V                             \tag{6}
$$
对记录路径改权，所得律相容，记为 $\mathbb Q$。下面给该律加上标记 $I_t\in U$。在记录与标记的共同过滤 $\mathcal H_t$ 中，规则如下。

* 初始标记按 $\pi(0)$ 抽取。当前标记为 $i$，原记录从状态 $\xi$ 到揭示 $j$ 及其值的状态 $\xi'$ 的每条速率 $l(\xi,\xi')$ 乘 $a_i(\xi')/a_i(\xi)$。因此 $i$ 本身绝不被揭示。
* 另让标记以总速率一依 $P_{ij}$ 改为 $j$，对自环可无动作。该步骤不改变记录。

这是有限状态过程，并满足
$$
         \mathbb Q(I_t=i\mid\mathcal F_t)=\pi_i(t).                 \tag{7}
$$
确实，不计标记移动时，记录总出率降低恰好一，由 (4) 的 $\mathcal G a_i=-a_i$。更细地，读站 $j$ 的出率由 $\lambda_j$ 变为 $\lambda_j-P_{ij}$，来自单站协方差更新。因此在两次揭示之间等候不会改变给定记录的标记分布，$P$ 的移动也保 $\pi$。跳到 $\xi'$ 的记录速率对 $\pi$ 平均正是 $l(\xi,\xi')\chi(\xi')/\chi(\xi)$，该跳后标记分布由 Bayes 公式为 $\pi(\xi')$。这验证 (6)–(7)。

在有至少两枚未读站时，总揭示速率 $\sum_{i\in U}\lambda_i-1>0$。理由是
$\lambda_j-P_{ij}\ge0$，且若 $i\ne j$，给定 $j$ 后 $i$ 的自旋条件方差仍严格正，故对应的下降后速率严格正。有限状态推出最终到达只余一站，记为 $I_\infty$。标记随后恒定。

## 终站分布及局部梯度

对任一 $F$，置
$$
            H_t(F)=\frac{C_t(F,\sigma_{I_t})}{a_{I_t}(t)}.
$$
有精确等式
$$
 \boxed{\qquad H_t(F)=
       E_{\mathbb Q}\!\left[
           \left.\frac{\nabla_{I_\infty} F}{f_{I_\infty}}\right|\mathcal H_t
                    \right],
          \quad
      \mathbb Q(I_\infty=j\mid\mathcal H_t)=P_{I_t j}(t) .\qquad}   \tag{8}
$$
$\nabla_i F$ 是固定其它站值后，在 $\sigma_i=+1$ 和 $-1$ 的函数值之差的一半。第一式的核对如下。令 $c_i=C(F,\sigma_i)$、$h_i=c_i/a_i$，标记不动时 $h_i$ 的记录漂移是
$$
        \frac{\mathcal G c_i-h_i\mathcal G a_i}{a_i}
                  =h_i-\sum_j P_{ij}h_j.
$$
标记移动恰给反向漂移。终态的 $h_i$ 等于离散梯度除以 $f_i$，有界鞅即给第一式。对 $F=f_j\sigma_j$ 使用得第二式。特别标记初末两点的分布是
$$
           \mathbb Q(I_0=i,I_\infty=j)
                         =f_i f_j C_{ij}(0)/V.                      \tag{9}
$$
任一时刻的标记边际均为 $\pi(0)$，由 (6)–(7) 和 $e^t a_i(t)$ 的鞅性。

在 (8) 中对初始标记平均给
$$
       C_0(F,S)=V E_{\mathbb Q}\frac{\nabla_{I_\infty}F}{f_{I_\infty}}.
                                                                    \tag{10}
$$
另外，由 (2) 的第二行有
$$
           \operatorname{Var} F
              \le V E_{\mathbb Q}
                         \left(\frac{\nabla_{I_\infty}F}{f_{I_\infty}}\right)^2 .
                                                                    \tag{11}
$$
确切地，$e^t E C_t(F,F)/V=E_{\mathbb Q}[C_t(F,F)/\chi_t]$。后者在有限状态上有界，终态只余一站，取极限得 (11)。故不但第一导数恒等，而且以同一末站环境的梯度平方给 Poincaré 上界，任意 $S$ 都是自身时钟下的等号方向。

## 阶段能量

令 $R_t(F)=\sum_i f_i C_t(F,\sigma_i)^2/a_i(t)$。由 (6)–(8)，
$$
 \begin{aligned}
  \frac{e^t}{V}E R_t(F)&=E_{\mathbb Q}H_t(F)^2,\\
  \frac{e^t}{V}E C_t(F,F)&=\frac{\operatorname{Var}F}{V}
                             +\int_0^t\frac{e^s}V E[C_s(F,F)-R_s(F)]\,ds .
 \end{aligned}                                                       \tag{12}
$$
第一行的导数非负，标记移动的那部分为 $E_{\mathbb Q}\sum_j P_{I_t j}(h_{I_t}-h_j)^2$，其它揭示跳给出另一非负项。所有时间的两类费用总和恰为 (11) 右端除 $V$ 后减去初值 $E_{\mathbb Q}H_0(F)^2$。这里的正性都在同一先验上使用。

令 $x_i$ 为任意欧氏坐标，$d(t)=E_{\mathbb Q}|x_{I_\infty}-x_{I_t}|^2$，$m_t=E_{\mathbb Q}[x_{I_\infty}\mid\mathcal H_t]$。还有
$$
                 d'(t)=-d(t)+2 E_{\mathbb Q}|m_t-x_{I_t}|^2 .     \tag{13}
$$
确实 $d(t)=e^t E\sum f_i f_j C_{ij}|x_i-x_j|^2/V$。对 (4) 中间站条件化，端点为两次独立的 $P$ 取样，均方距离等于一步的两倍条件方差，故得 (13)。由于 $P$ 在 $\ell^2(\pi)$ 中非负定且为收缩，$(I-P)^2\preceq I-P$，所以 $d$ 非增。特别 $d(t)\ge e^{-t}d(0)$。不能直接把此时钟的长度当成逐站均一白噪声下的典型长度。
## 在指数时间分出两条路径

取与整个标记试验独立的速率一指数时间 $T$。在 $\mathcal H_T$ 后用相同规则继续走两次，两条未来条件独立。以 $D(F)=\nabla_{I_\infty} F/f_{I_\infty}$ 记一条未来的终站梯度，$D'(G)$ 记另一条。则
$$
 \boxed{\quad
   C_0(F,G)=V E_{\mathbb Q}[D(F)D'(G)],\qquad
   V E_{\mathbb Q} D(F)^2-\operatorname{Var} F
        =\tfrac V2 E_{\mathbb Q}(D(F)-D'(F))^2 .
 \quad}                                                              \tag{14}
$$
证明只要从零到无穷积分 (4)，终端记录在原律下给出完整自旋。用 (6)–(8) 得
$$
       \frac{C_0(F,G)}V
           =\int_0^\infty e^{-s}E_{\mathbb Q}[H_s(F)H_s(G)]\,ds .
$$
条件独立即得 (14)。更一般地，左边换成 $E C_t(F,G)/V$ 时积分下限换为 $t$。于是 (11) 余量除以 $V$ 正好是 $E_{\mathbb Q}H_s(F)^2$ 的增量测度对 $1-e^{-s}$ 的积分。

**位置核不变。** 取 $F=f_i\sigma_i,\ G=f_j\sigma_j$ 得
$$
            \mathbb Q(I_\infty=i,I'_\infty=j)
                         = f_i f_j C_{ij}(0)/V .                    \tag{15}
$$
这与 (9) 的初、末两点律相同。在任意当前记录固定后重新开始，初点按该记录下的 $\pi$ 抽取，(14)–(15) 用对应的当前协方差和 $\chi$ 仍成立。

还可把指数时间视为半群参数。对 $s>0$ 在完整标记路径的二次空间上定义
$$
          \mathcal P_s=\int_0^\infty s e^{-s t}
                              E_{\mathbb Q}[\,\cdot\mid\mathcal H_t]\,dt.
$$
条件投影的乘积对应两个时刻的较小者，独立指数时钟的较小者把速率相加，故 $\mathcal P_s\mathcal P_r=\mathcal P_{s+r}$。它是保常数、自伴的 Markov 收缩，$s\downarrow0$ 时由鞅收敛强趋恒等。在路径空间上有
$$
   C_0(F,G)=V\,\langle\mathcal P_{1/2}D(F),
                               \mathcal P_{1/2}D(G)\rangle .
$$
只保留末站环境后是压缩，未声称仍有半群性质。
