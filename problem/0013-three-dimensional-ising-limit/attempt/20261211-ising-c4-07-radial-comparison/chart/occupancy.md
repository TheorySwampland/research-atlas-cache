# 沿零平移分离时原子数也相加

使用[同时相加](addition.md)与[原子数条件期望](count.md)的单纤维前提。令 $q$ 为一份纯原子容许子测度，$L(E)=b q(E)$，$N_I$ 是 $I$ 内 $L$ 的原子个数，在真空取零。假定 $L$ 在每个固定单点无原子。对加回横向质心后的实际 $p$ 及其全部子测度均成立，因 $Y$ 为具有 Lebesgue 谱的外部坐标，也可由平移协变性与可分性得到。以下 $I$ 为任一固定 Borel 集。

## 结论

写 $\mathcal I$ 为[相加稿 (2)–(3)](addition.md#乘积态的极限表示)的等距嵌入，值在有界向量族按范数趋零取商的空间。对 $0\le\eta<1$ 有
$$
   \boxed{\quad
      \eta^{N_I}\mathcal I
          =\mathcal I(\eta^{N_I}\otimes\eta^{N_I}).
   \quad}                                                          \tag{1}
$$
同样，对每个 $n\in\mathbb N_0$，
$$
       \mathbf1_{\{N_I=n\}}\mathcal I
         =\mathcal I\!
             \left(\sum_{k=0}^n
                \mathbf1_{\{N_I=k\}}\otimes\mathbf1_{\{N_I=n-k\}}\right).
                                                                    \tag{2}
$$
这里的右侧是对两个独立谱点的原子数直接相加。一般的测度弱收敛本身不保证原子数连续，故需要排除在极限中同一位置上的额外合并或分裂。记 $V_{\mathrm f}=\mathbf1_{\{N_I<\infty\}}$。当两端都属于无限计数部分时，(1)–(2) 只给任何固定有限数目的谱段趋零，未断言整个有限计数投影给零。

## 空格投影

设 $D\subset I$，$P_D=\mathbf1_{\{L(D)=0\}}$。先有
$$
                            P_D\mathcal I=\mathcal I(P_D\otimes P_D).
                                                                    \tag{3}
$$
确实 $P_D$ 在 $\mathcal N$ 与 $\mathcal N'$ 两侧均实施真空保持条件期望 $E_D,E'_D$，像中算子都与 $L(D)$ 的群对易，见[端点稿](factor.md#两个固定代数)或[计数稿 (2)](count.md)。所以对 $P_D\mathcal H\otimes P_D\mathcal H$ 由固定代数中的稠密代表直接验证。对垂直补，先取代数张量，按[相加稿 (3)](addition.md#乘积态的极限表示)其 $L(D)$ 律弱趋相加后的谱律。对零点取闭集上极限，得补空间上投影像范数趋零。严格地，可先对代数张量减去 $P_D\otimes P_D$ 部分，仍是代数张量，再按稠密性取极限。故 (3) 成立。

在 $E_D$ 的像中还与每个 $L(F),\ F\subset D$ 的群对易，因为 $L(F)$ 在 $P_D\mathcal H$ 上为零，对正时间在 $\mathcal N$ 用分离性即可。另一端用负时间。因此两端的条件期望像也与计数 $N_D$ 及其谱投影对易。

## 格内分裂

先在 $V_{\mathrm f}\mathcal H$ 取稠密的 $A\Omega,B\Omega$，$A\in\mathcal N$，$B\in\mathcal N'$，两者的 $N_I$ 期望都有限。可用[计数稿 (1)](count.md)的 $\eta^{N_I}$ 分别作用于原有稠密族，送 $\eta\uparrow1$。写
$$
    \psi_s=A\tau_{-s}(B)\Omega,\quad
    A_D=A-E_D(A),\qquad B_D=B-E'_D(B),\qquad
    R_D=\mathbf1_{\{N_D\ge2\}} .
$$
对任意 $s>0$，有
$$
 \begin{split}
     \|R_D\psi_s\|^2\le3\big(&\|A_D\tau_{-s}(B_D)\Omega\|^2
            +\|B\|^2\|R_D A\Omega\|^2
            +\|A\|^2\|R_D B\Omega\|^2\big).                         \tag{4}
 \end{split}
$$
事实上原乘积等于
$$
     A_D\tau_{-s}(B_D)+A\tau_{-s}(E'_D B)
          +(E_D A)\tau_{-s}(B)-(E_D A)\tau_{-s}(E'_D B).
$$
最后一项作用真空后投影为零。第二项先把 $\tau_{-s}(E'_D B)$ 移到左侧，它仍在 $\mathcal N'$ 且与 $R_D$ 对易。第三项的左因子已与 $R_D$ 对易。用条件期望的收缩性即得 (4)。

取递增有限分割 $\mathcal P_m$，分开实轴各点，下文各格均先与 $I$ 相交。令 $C_m$ 为非空格数。根据 (3)，$C_m$ 的任意函数都交织到相加后的非空格数，即先取两端所占格的并再计数。另一方面，由 (4) 和[相加稿 (2)](addition.md#乘积态的极限表示)，
$$
                \lim_{m\to\infty}\limsup_{s\to\infty}
                   \|\mathbf1_{\{C_m\ne N_I\}}\psi_s\|^2=0.         \tag{5}
$$
具体地，左侧在取极限前至多 $\sum_D\|R_D\psi_s\|^2$。对 (4) 的末两项，$\sum_D R_D\le N_I$ 且在计数有限的每个谱点最终为零，故期望趋零。首项先取 $s$ 极限，再对格求和，得到
$$
        \sum_D
         \langle A\Omega,\mathbf1_{\{N_D>0\}}A\Omega\rangle
         \langle B\Omega,\mathbf1_{\{N_D>0\}}B\Omega\rangle .
$$
这在两份独立分布下数两端都占用的格。对任意固定点，落在该点的概率是零。因此由 Fubini，两个独立的有限原子集合几乎处处互不相交，最终无共用格。仍用已知有限计数期望支配，得 (5)。

由 (5) 可用 $C_m$ 代替 $N_I$ 的任一有界函数，先取 $s$ 极限再送 $m$ 到无穷。张量侧的 $C_m$ 同样最终等于两端计数之和。故由 (3) 得到 (1)–(2) 在 $V_{\mathrm f}\mathcal H\otimes V_{\mathrm f}\mathcal H$ 的断言，且可读任意有界的计数函数。

## 无限计数

对 $\eta<1$ 及 $n$ 固定，$\eta^{N_I}\le\eta^{C_m}$，$\mathbf1_{\{N_I=n\}}\le\mathbf1_{\{C_m\le n\}}$。相加后的格数在任一端计数无限时趋于无穷，故在上述张量子空间的正交补，(3) 给 (1) 及 (2)。此处不能直接令 $\eta\uparrow1$ 穿过商空间。

改用 $V_{\mathrm f}$ 的条件期望。在 $\mathcal N$ 一端记为 $E$，另一端为 $E'$。若 $A$ 在 $E$ 的像中，则 $A$ 与 $V_{\mathrm f}$ 交换，因 $V_{\mathrm f} A C\Omega=E(AC)\Omega=A E(C)\Omega$，再用循环性即可。对另一端相同。故在只有一端属于 $V_{\mathrm f}\mathcal H$ 的两份互相正交的混合空间，$V_{\mathrm f}$ 确实给零。

更一般地，若可用某枚可数表中的 Borel 子集将两端的计数分成一端有限、一端无穷，则同样给零。具体在该子集使用上述混合部分的结论，再用 $V_{\mathrm f}$ 不超过该子集的有限计数投影。取可数表的并时，先把张量空间按共同谱投影分成不交部分，最后在 Hilbert 范数中恢复即可。以上论证对于两端在每个开格中都有无限原子的情形没有给出全体有限计数的消失。
