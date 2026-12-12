# 真实谱子空间的固定墙逼近

记 $\mathscr N_n(x;m)$ 为物理 $H_{n,m}$ 在 $[0,n^2x]$ 的累计计数，$\mathscr N_n^{D,R}(x;m)$ 为[算符范数墙](../linear/radius.md)中的同一计数。对任意 $m>0,\ D<\infty,\ \eta>0$，存在固定 $R<\infty$，使一切充分大的 $n$ 上，
$$
 \mathscr N_n(x;m)\le
       e^{\eta n^2}\mathscr N_n^{D,R}(x+\eta;m)
            \qquad (0\le x\le D).
\tag{1}
$$
这里上标 $D$ 指 Dirichlet，与能量窗口上界 $D$ 无关。本节把第八批保熵估计改成保计数估计。

## 记录的有效维数

取源秩 $p$，给定 $M=\mathscr N_p(y;m)>0$，$0\le y\le D+1$，取投影除以 $M$。附加纯中心振子基态，使用[低秩测量](../linear/clip.md)，$J$ 可取任意大且固定。联合态 $\Xi$ 满足 $\Xi\le I/M$，系统边缘为 $\omega$，记录边缘为 $\omega_M$。有 $S(\omega_M)\le\epsilon_J p^2$，$\epsilon_J\to0$，且
$$
 \langle H_{p,m}^{\rm amb}\rangle_\omega/p^2
       \le y+C_m/J+o_p(1),\qquad
 p^{-2}\langle\mathsf j_p\rangle_\omega\le C_m/\sqrt J+o_p(1).
$$
中心基态的能量已计入。记录边缘谱中保留本征值 $\ge e^{-\sqrt{\epsilon_J}p^2}$ 的空间，维数至多 $e^{\sqrt{\epsilon_J}p^2}$，丢弃质量至多 $\sqrt{\epsilon_J}$，由熵的定义即得。偏迹消掉非对角块，故有子密度
$$
 0\le\omega_0\le\omega,\quad
 \operatorname{Tr}(\omega-\omega_0)\le\sqrt{\epsilon_J},\quad
 \omega_0\le e^{\sqrt{\epsilon_J}p^2}I/M .
\tag{2}
$$
记录边缘与其色群对易，所用谱投影保持此性质。也可以将两边同时色平均。

## 支撑和维数

固定小 $\theta$，取 $q=\lfloor\theta p\rfloor$ 或同一比例范围内的整数，目标秩 $n=p+q$。先使 $J$ 足够大，让 $\omega$ 的一次荷满足[嵌入](../linear/result.md)的 $z\le\theta^4$。执行该嵌入，包含[全九位置的支撑选择](../linear/radius.md#全部位置的严格支撑)。这些选择与传播对 $\omega$ 的完整中心输入适用，所需半径取决于 $\theta,J,m,D$。目标先保留九个中心振子和所有表示标签。在实际归一化态 $\zeta$ 上，所有波函数支撑于固定的物理相对范数墙内并有余量，能量密度至多 $y+C_{m,D}\theta^{a}$，$a=1/8000$。此处总能量使用物理相对 Dirichlet 算符加自由中心振子，因为支撑已严格留在墙内。这些结论包括任意混合的表示标签。

固定施于 $\omega$ 的所有归一化常数，改以 (2) 的 $\omega_0$ 作输入，在表示交织处另只留 $j_\lambda\le\theta p^2$。这是正子密度操作，因表示已经分块。被去掉的权质量至多 $C\theta^3$。得到子密度 $\zeta_0\le\zeta$，满足
$$
 \operatorname{Tr}(\zeta-\zeta_0)\le C(\sqrt{\epsilon_J}+\theta^3),
 \qquad
 \|\zeta_0\| D_T\le M^{-1}
       \exp\!\left\{p^2\big[\sqrt{\epsilon_J}
               +C\theta\log(e/\theta)+o_p(1)\big]\right\}.
\tag{3}
$$
$D_T$ 为全部保留标签的维数，包括有限个辅助块。理由是添加纯向量、乘收缩、作等距及概率平均均不增加算符上界，归一化常数总乘积有界。去载体的放大倍数和末端标签维数由[分组式 (7)](../linear/projection.md#输出维数)按硬阈值估计。给定 $j$ 的标签数至多 $\binom{p+j-1}j^2$，对 $j\le\theta p^2$ 求和不改 (3) 的界。高斯样本可直接平均。

在相对 Dirichlet 算符加中心振子的不超过 $(y+C_{m,D}\theta^a+\theta^a)n^2$ 的谱上，$\zeta$ 的质量至少 $c_{m,D}\theta^a$，由非负性和平均能量得到。再增大 $J$ 后，$\zeta_0$ 的相应质量至少一半。该投影的维数至多 $C_{m,D}(1+n^2)^9$ 乘相对 Dirichlet 计数，因中心只有九个独立频率 $m$ 的振子。结合 (3) 给
$$
 \mathscr N_p(y;m)\le
   e^{C_{m,D}\theta^a n^2}
   \mathscr N_n^{D,R}(y+C'_{m,D}\theta^a;m).
\tag{4}
$$

对任意大目标 $n$ 取 $p=n-\lfloor\theta n\rfloor$。先用[第七批式 (1)](../relative/result.md)按比例参数 $8\theta$ 将源 $n$ 的计数移到 $p$，再用 (4) 回到 $n$。选择 $\theta$ 足够小得到 (1)。若某个中间计数为零，不等式无需对空窗构造态。这里没有由 von Neumann 熵下界直接推断累计维数。
