# 两端整核的两种短证明

目标是[微观整核 (1)](../../20261211-tangent-uniqueness/box/kernel.md)。沿磁窗弱收敛列，将两侧开区域 $A,B$ 的格点边际分别与极限场耦合，两份耦合独立。记格点自旋全记录为 $\xi,\eta$，真实联合律相对独立边际乘积的密度为 $W_R$，极限两侧场的密度为 $W$。假定分离两端有统一固定上盖 $C$，大一点的两个区域仍正距。极限上盖由两侧分别取有限窗测试和弱收敛得到。

## 对任意切线用整面平移

把内域 $A$ 缩小正比例 $\delta$ 得 $A^-$，把外域 $B$ 向外部缩入同一比例得 $B^-$。在 $A\setminus A^-$ 中取报告 $Y$，在 $B\setminus B^-$ 中取 $Z$。由[有限观测](../../20261211-tangent-uniqueness/box/markov.md)和[有限分箱](rigidity-letter.md#壳的选择)，它们可取固定有限个磁窗、独立高斯噪声和有限分箱，使

$$
        d(\xi^-,\eta\mid Y)+d(\xi,\eta^-\mid Z)\le\delta
$$

在充分大格宽成立。$d$ 是[薄层稿](rigidity-collar.md)的一次偏差。$\xi^-,\eta^-$ 分别是两缩入区域的全记录。由条件平均、三角不等式和 $Y$ 只由 $\xi$ 生成，

$$
 \begin{aligned}
 d(\xi,\eta\mid Y)
 &\le d(\xi^-,\eta\mid Y)+d(\xi,\eta\mid Y,\xi^-)\\
 &\le d(\xi^-,\eta\mid Y)+2d(\xi,\eta\mid\xi^-).
 \end{aligned}
$$

第二行可在 $P(\eta\mid \xi,Y,\xi^-)=P(\eta\mid\xi)$ 和 $P(\eta\mid Y,\xi^-)$ 中间插入 $P(\eta\mid\xi^-)$，并用条件平均。对另一侧同理。由[整面平移 (5)](rigidity-collar.md)得

$$
                       d(\xi,\eta\mid Y)+d(\xi,\eta\mid Z)
                                          \le C'\sqrt\delta .       \tag{1}
$$

在独立边际上也各加同样的私人报告。令 $\Pi_Y$ 只把第一侧条件到 $Y$，$\Pi_Z$ 只把第二侧条件到 $Z$。按条件质量直接算有

$$
    \|W_R-\Pi_Y W_R\|_1=d(\xi,\eta\mid Y),\qquad
    \|W_R-\Pi_Z W_R\|_1=d(\xi,\eta\mid Z).
$$

故 $\|W_R-\Pi_Y\Pi_Z W_R\|_1\le C'\sqrt\delta$。两份密度都在 $[0,C]$，因此其二次距离至多 $C''\delta^{1/4}$。有限表 $\Pi_Y\Pi_Z W_R$ 只由 $Y,Z$ 的联合与边际质量给出。各质量收敛且极限边际为正，取相同私有数则报告收敛于概率，故有限表在所取耦合中二次收敛。

另一方面 $W_R$ 与任一极限场的有界连续磁窗积测试的配对都收敛到 $W$ 的配对。先把测试换成相应格点测试，误差用有界密度及耦合收敛。再用联合场的弱收敛。亦可加入共同的独立私有数。由稠密性，有限表的极限距 $W$ 也至多 $C''\delta^{1/4}$。令 $\delta\to0$ 即得 $W_R\to W$ 于 $L^2$，再由共同上盖得到每个有限 $L^p$。这一版本只需有限记录一次偏差，不用相对熵或其连续性。

## 只在有尺度律的场旁

若极限场 $X$ 已有尺度律，连[薄层稿](rigidity-collar.md)也可不用。取对称内外开域 $A(a),B(b)$，由两个相互分离的相似球面或立方面给出，$a<b$。记极限相对密度的平方范数为 $H_X(a,b)$。它随 $a,b$ 连续。确实先取同时稍大的两个开域，固定它们的密度 $W_+$，用两个独立的完整 $X$ 副本作概率空间。小域的密度就是把 $W_+$ 分别投到小域场资料。对任一开域 $D$，其条件投影满足

$$
               P_{\lambda D}=U_\lambda P_D U_\lambda^{-1}.
$$

$U_\lambda$ 由尺度律给出，强连续性先在有界连续光滑磁窗函数上验证，再用等距性和稠密性。因此两个条件投影在固定 $W_+$ 上强连续，得到所需结论。这个论证不需先认定边界上全部资料由线性迹生成。

现在在 $A(a+\delta)\setminus A(a)$ 和 $B(b-\delta)\setminus B(b)$ 内各取两侧屏蔽精度之和小于 $\epsilon$ 的有限报告 $Y',Z'$。假定对这些形状有开壳有限观测。由[有限报告 (3)](rigidity-letter.md)有 $\|W_R-\widetilde W_R\|_1\le\epsilon$，其中 $\widetilde W_R$ 是报告联合密度 $K_R(Y',Z')$ 在两侧分别按给定本端记录的条件核作平均的结果。因此 $\|\widetilde W_R\|_2^2\le\|K_R\|_2^2$，两者也有共同上盖。得

$$
    \limsup_R\|W_R\|_2^2\le
        \lim_R\|K_R\|_2^2+2 C\epsilon
                   \le H_X(a+\delta,b-\delta)+2 C\epsilon .
$$

这里报告的两个额外壳只作**数值上盖**，不要求最初两份独立耦合中已经包含这些壳。让 $\epsilon,\delta\to0$，得上极限至多 $\|W\|_2^2$。内窗测试给 $\langle W_R,W\rangle\to\|W\|_2^2$，由平方展开即得二次强收敛。
