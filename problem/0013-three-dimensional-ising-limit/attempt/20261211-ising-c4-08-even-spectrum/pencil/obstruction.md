# 单侧有界展开不能逐级消掉真空差

本端 Lacia。本文是[单侧展开 (1)](../crest/stair.md)到[单格输入 (H)](power.md#所需单格输入)之间一项抽象推理的反例。保留两对共同真空向量、递增正交换荷、变形后分级对易和各有限级的真空分离性。例子没有物理平移谱、半侧包含或应力场，不反驳实际切线上的 (H)。

## 所检验的推理

设 $A\Omega=A'\Omega=x$，有
$$
   w=\sum_i B_i\Omega=\sum_i D_i\Omega,\qquad
             [A',B_i]=[A,D_i]=0 .
$$
设 $B_i,D_i\in\mathcal N_i$，$\mathcal N_i$ 随 $i$ 递增。$V_i=e^{iH_i}$，$H_i$ 递增、非负、强对易，$H_i\Omega=0$，且
$$
                     \widetilde A_i=V_i A V_i^*\in\mathcal N_i' .
$$
则有精确式
$$
   (A'-A)w
    =\sum_i(B_i-D_i)(1-V_i)x
                +\sum_i\widetilde A_i(B_i-D_i)\Omega .             \tag{1}
$$
即使两侧算子范数按给定的 $Q_i^p$ 权绝对可和，第二项也不能在这些条件下按
$$
             C\sum_i Q_i^{-p}
                \langle x,\min(1,H_i)x\rangle^{1/2}                \tag{2}
$$
统一支付。这里 $Q_i$ 可取[单侧展开](../crest/stair.md)中的阶乘列，或任意固定递增列满足 $Q_1\ge1$ 且相邻倍率至少二。下文 $p>0$ 固定。

## 四个二能级系统

取任一大整数 $J$，设 $\varepsilon=Q_J^{-p}<1/2$，$c=\sqrt{1-\varepsilon^2}$。在四个二能级因子上取
$$
  \Omega_{\rm pair}=c|00\rangle+\varepsilon |11\rangle,\qquad
       \Omega=\Omega_{\rm pair}\otimes\Omega_{\rm pair}.
$$
写 $Z=\operatorname{diag}(1,-1)$，下标标因子。取
$$
    A=Z_1,\quad A'=Z_2,\qquad
    B_1=(|0\rangle\langle1|)_1,\quad
    D_J=(\varepsilon/c)(|1\rangle\langle0|)_2 ,
$$
其余 $B_i,D_i$ 为零。则有上述两份真空等式，
$$
        w=\varepsilon |01\rangle\otimes\Omega_{\rm pair},
                    \qquad \|(A'-A)w\|=2\varepsilon .
$$
取 $U$ 为同时交换每对内两个因子的置换，$T$ 为交换两对的置换。它们是相互对易的自伴酉，都固定 $\Omega$。置
$$
 H_i=\begin{cases}
        \pi(1-U)/2,&i<J,\\
        \pi(1-U)/2+\pi(1-UT)/2,&i\ge J .
      \end{cases}
$$
于是 $V_i$ 在前、后段分别为 $U,T$，$\widetilde A_i$ 分别是 $Z_2,Z_3$。取 $\mathcal N_i$ 在前段为第一因子的全部矩阵，在后段为前两因子的全部矩阵。所需对易成立。若还要求各荷来自同一份交换正测度，可取 $b=2\pi(1-|\Omega\rangle\langle\Omega|)$。$U,T$ 对易且固定 $\Omega$，故 $H_J\le b$。将 $H_1,H_J-H_1,b-H_J$ 分配给三个空间点，总量是 $b$，其零空间只含真空。把第三点放在区间增长方向的另一侧，用单侧扩大的有界区间先读第一点，从第 $J$ 级起再读第二点即可。这里只实现上述逐级读数，没有实现楔代数与平移谱。

因为 $Ux=x$，前段的 (2) 全为零。后段有
$$
      \langle x,\min(1,H_i)x\rangle
        =\tfrac12\big(1-\langle x,T x\rangle\big)
        =\tfrac12\big(1-(c^2-\varepsilon^2)^2\big)
        =2 c^2\varepsilon^2.
$$
故 (2) 为 $O(\varepsilon^2)$。另一方面
$\sum_i Q_i^p(\|B_i\|+\|D_i\|)\le Q_1^p+1/c$。令 $J$ 增长，得所称失败。第一项即使直接按 $\|(1-V_i)x\|$ 计也只有 $O(\varepsilon^2)$。

## 有限级都保持分离性

若有限级内 $\Omega$ 分离，非零的 $B_1-D_J$ 不可能在第 $J$ 级精确消去真空。以下把第二因子的逻辑矩阵延至无限列，同时保持原估计。

添入可数个以 $|0\rangle$ 为参考的二能级因子，取不完全无限张量积，所有原算子在新增因子作单位。以 $F_J$ 表第二因子，从 $j=J$ 开始构造递增有限组 $F_j$，并在第二及新增因子上取局域酉 $L_j$，其支撑在 $F_{j+1}$。写 $S_{J-1}=1$、$S_j=L_j S_{j-1}$。要求
$$
       \|L_j-1\|\le 2^{-j}Q_{j+1}^{-p},\qquad
     S_j\Omega\ \text{在第一因子及 }F_j
                       \text{ 的约化密度矩阵严格正定}.             \tag{3}
$$
另使以后的小扰动都保留各旧步的正定性。

确实在第 $j$ 步，按第一因子的两个值写出 $S_{j-1}\Omega$ 在 $F_j$ 的两枚归一条件向量。两者正交，因只对第二及新增因子作用过同一酉，且第三、四因子仍为独立的整对。添入足够多的全新因子 $G_j$，使其维数至少为 $2d$，$d=\dim\mathcal H_{F_j}$。可取 $F_{j+1}=F_j\cup G_j$。某一有限维酉能把两枚条件向量乘新因子的参考态分别送到
$$
            d^{-1/2}\sum_{k=1}^d |k\rangle_{F_j}|i,k\rangle_{G_j},
                      \qquad i=0,1 .
$$
此时所求约化矩阵显然严格正定。沿从单位到该酉的一参数酉群，约化矩阵行列式为实解析函数，终点非零，故可在任意靠近单位处达到正定。取足够小参数实现 (3)。每步结束时为该步设一个使正定性保持的范数余量，后面各步另要求扰动至多为每一旧余量乘 $2^{-j-1}$，只有有限个额外上盖，故能同时实现。

由 (3)，$S_j$ 范数收敛到酉 $S$。把 $\Omega,x,w,A,A',U,T$ 分别以 $S$ 搬运或共轭。$A,B_1,Z_3$ 不变，原 $D_J$ 先记为 $D_0^{\rm old}$。定义
$$
        D^{[j]}=S_{j-1}D_0^{\rm old} S_{j-1}^*
                \quad(j\ge J),\qquad
        D_J=D^{[J]},\qquad D_j=D^{[j]}-D^{[j-1]}\quad(j>J).
$$
取 $j\ge J$ 时的 $\mathcal N_j$ 为第一因子及 $F_j$ 上的全部矩阵，前段不变。各步的分离性由约化矩阵正定得到。每一 $D_j$ 属于相应的代数，且
$\sum D_j=S D_0^{\rm old} S^*$，加权范数只多
$2(\varepsilon/c)\sum_{j\ge J}2^{-j}$。
前段的 $\widetilde A_i=S Z_2 S^*$ 与第一因子交换，后段仍是 $Z_3$。其余量由酉搬运全部不变。这就补上有限级的真空分离性。

这里每枚 $\widetilde A_i$ 都是酉，故同一位移下的两槽标量配对已有精确真空因子。具体地，若 $C_1,C_2$ 均与 $\widetilde A_i$ 对易，则 $\langle C_1V_i x,C_2V_i x\rangle=\langle C_1\Omega,C_2\Omega\rangle$。即使保留[交叉项稿](../crest/hinge.md)中同一平台的这一性质，仅以展开尾的真空范数和分级对易对 (1) 第二项作分部，所得量级仍可以差一个完整的 $\varepsilon$ 因子。若需 (H)，还须使用这些抽象条件之外的输入。
