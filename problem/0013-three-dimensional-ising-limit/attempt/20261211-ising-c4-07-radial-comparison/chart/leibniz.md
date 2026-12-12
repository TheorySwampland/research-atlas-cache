# 奇次荷的乘法与单点转移

沿用[奇次荷 (1)](odd.md)和[原子向内 (1)](../global/sparse.md)的候选输入。令 $Q=Q_n(f)$，$n$ 为正奇数，$f$ 为有界 Borel 实函数，$l_y=b p(\{y\})$。设 $\mathcal N$ 是零轴的一侧楔，$\mathcal N'$ 是对楔，$\Omega$ 为共同标准向量。内积右线性。下文的单点是指光线位置读数的原子，不要求等于空间点的场。

## 有界楔算子

若 $A\in\mathcal N,\ C\in\mathcal N'$ 且 $A\Omega,C\Omega\in\operatorname{Dom} Q$，则
$$
       \boxed{\quad AC\Omega\in\operatorname{Dom} Q,\qquad
            Q AC\Omega=A Q C\Omega+C Q A\Omega .\quad}              \tag{1}
$$
不要求 $A,C$ 平移光滑。先取 $C$ 关于 $b$ 光滑。对任意 $A\in\mathcal N$ 及 $\xi,\eta\in\operatorname{Dom}b^n$，
$$
 \begin{aligned}
     0={}&\langle Q\xi,AC\eta\rangle-\langle A^*\xi,Q C\eta\rangle\\
         &-\langle Q C^*\xi,A\eta\rangle+\langle C^* A^*\xi,Q\eta\rangle .
 \end{aligned}                                                      \tag{2}
$$
确实在 $A$ 还满足[奇次荷 (1)](odd.md#结论)的光滑条件时，这是该式的配对。一般 $A$ 先沿负 $u$ 和正 $v$ 的小平移作光滑卷积。卷积在本楔内，且其算子与伴随均强趋原算子。因 (2) 已把 $Q$ 全移离 $A$，即可取极限。

令 $\eta=\Omega$，把第三项的 $Q$ 移向 $A\Omega$。因 $\operatorname{Dom}b^n$ 是 $Q$ 的核，用 $b$ 带截断即知，遂有 (1)。对一般 $C$ 用负 $v$ 的小平移光滑卷积 $C_j$，强星收敛。$Q$ 与 $b$ 强对易，故 $Q C_j\Omega\to Q C\Omega$。由闭性得 (1)。同法互换两楔。

更一般地，令 $L_i=\sum h_i(y)l_y$，各 $h_i$ 为有界实 Borel 函数。对任意 $b$ 光滑 $A$，
$$
               [\operatorname{ad}_{L_1}\cdots
                        \operatorname{ad}_{L_n}A,C]=0
                  \quad\text{于 }\operatorname{Dom}b^n             \tag{3}
$$
对 $b$ 光滑 $C$ 成立，由[奇次荷 (7)](odd.md#嵌套对易子)的逐参数微分。各 $L_i$ 也可换成完整 $H_{h_i}$。若 $Q A\Omega=L_1\cdots L_n A\Omega$，则
$$
         [Q,A]=\operatorname{ad}_{L_1}\cdots
                                     \operatorname{ad}_{L_n}A .     \tag{4}
$$
先对 $b$ 光滑 $A$，两侧作为 $\operatorname{Dom} b^n\to\mathcal H$ 的有界算子在 $C\Omega$ 上相等。左侧用 (1)，右侧用 (3) 及各 $L_i$ 消去真空。这类 $C\Omega$ 在 $b^n$ 图中稠密，因负 $v$ 卷积的固定光滑核把 Hilbert 空间有界送入该图域，再让卷积趋于恒等。一般 $A$ 作正 $v$ 卷积，真空等式保持，故在两端均取 $\operatorname{Dom} b^n$ 的配对上仍有 (4)。此时将 $A$ 左边的全部乘子移到左端，不要求 $A$ 保域。

## 单个原子的转移

假设 $A\in\mathcal N$ 且 $A\Omega$ 支在 $N_I\le1$，$I$ 为任一 Borel 集。允许其余位置及非原子部分任意。对任意支在 $I$ 的有界实 Borel 函数 $h$，在上述配对意义下
$$
       \boxed{\quad [Q_3(h^3),A]=
                   (\operatorname{ad}_{L_h})^3 A,\qquad
                          L_h=\sum_y h(y)l_y .\quad}                \tag{5}
$$
因为 $Q_3(h^3)=L_h^3$ 在所给支撑上成立，故可用 (4)。若在 $I$ 内连非原子部分也为零，右端可换成完整剖面。更高奇数同样。特别 $A\Omega$ 纯由全轴上至多一枚原子组成时，取 $h=1$ 可得 $[Q_3(1),A]=(\operatorname{ad}_b)^3 A$。

精确说明 (5) 对矩阵元的限制。在输出和输入两份共同谱上，分别记
$$
            \mu_\pm=\sum_{y\in I} l_y^\pm\delta_y,\qquad
            \gamma_\pm=\sum_{y\in I}(l_y^\pm)^3\delta_y .
$$
在固定有限 $b$ 带间，只可能发生以下三种转移。

* $\mu_+=\mu_-$。
* $\mu_+=\mu_-+l\delta_z$，其中 $l>0$ 且 $\mu_-(\{z\})=0$。
* $\mu_-=\mu_++l\delta_z$，其中 $l>0$ 且 $\mu_+(\{z\})=0$。

这里的支撑结论是**谱矩形局部零式**。具体以 $I$ 内有理端点区间生成的可数代数上的测度值为坐标，同时记录 $\mu,\gamma$。对违反上述三种转移的每一对谱点，存在两个点的坐标邻域，使两份相应谱投影 $P_+,P_-$ 满足 $P_+ A P_-=0$。坏集可由这类开矩形可数覆盖。没有假设一般有界算子有由函数或测度表示的核。

为证，若对某个用该代数取有理系数的简单函数 $h$ 有
$$
                (\gamma_+-\gamma_-)(h^3)
                         \ne \big((\mu_+-\mu_-)(h)\big)^3,         \tag{6}
$$
则把各坐标邻域取得充分小。在 $P_+ A P_-$ 上 (5) 的左右乘算子总差是非零常数乘恒等加小范数误差，常数为 (6) 左减右。各项是有限次左右乘，算子范数误差由每个邻域上的乘子振幅和 $b$ 的上界控制，故矩形零式成立。若对全部 $h$ 均有相等，则设 $\nu=\mu_+-\mu_-$。极化给有号测度恒等式
$$
                 \nu^{\otimes3}
                        = (z\mapsto(z,z,z))_*(\gamma_+-\gamma_-).
$$
有理简单函数的取值已确定有限有号测度。于是 $\nu$ 至多支在一点，否则全变差的三次乘积在对角外有正质量。若该点上两份质量是 $x,y$，有 $x^3-y^3=(x-y)^3$，故 $xy(x-y)=0$。这就得到三种情形。特别禁止把已有的严格正质量直接换成另一个严格正质量。

多个两两不交的 $I_j$ 可同时使用。对指定 $N_I=1$ 时的有限计数部分，另有[局部奇偶 (1)](../commutator/parity.md)排除完全不变。这些结论以所需有界 $A$ 存在为前提，未从非空谱投影构造这种算子。

## 跨楔的磁场乘积

若同一输入在完整磁空间成立，再用[磁场能量界 (2)–(5)](../../20261211-ising-kac-fold/modular/energy.md)。取 $A=\phi(F), C=\phi(G)$，实光滑时空紧支，分别支在上述两开楔。令 $\mathcal D_\infty$ 为所有物理时间能量幂的共同域。对任意 $\xi,\eta\in\mathcal D_\infty$ 仍有 (2)，其中 $A^*=A,C^*=C$，所有项按所列次序有定义。特别
$$
 \boxed{\quad
    \langle Q\xi,AC\Omega\rangle
        =\langle A\xi,Q C\Omega\rangle+\langle C\xi,Q A\Omega\rangle .
       \quad}                                                       \tag{7}
$$
此处没有把 $Q C\Omega$ 当成 $A$ 的算子域向量。

先以 $A$ 自伴谱截断代入 (2)，保持 $C$ 为任意有界且沿 $b$ 光滑的对楔算子。首项可将 $A$ 的截断与 $C$ 交换，取极限只需 $A\eta,A\xi$ 有定义。其余各项亦成立。现在把有界的 $C$ 换为 $\phi(G)$ 的自伴谱截断在负 $v$ 上的小光滑卷积。固定卷积核，先送截断到无穷。首末项需要作用在 $A\eta,A\xi$ 上的范数极限，因这些向量在 $\mathcal D_\infty$ 内，磁场能量界给出支配。中间两项需要作用在 $\xi,\eta$ 上的 $b^n$ 图极限。对任一这样的向量 $w$ 和固定光滑核 $\psi$，卷积是
$$
                 \int\psi(t)e^{itb} C_{\rm cut} e^{-itb}w\,dt .
$$
将 $b^n$ 移入时，对外面的平移求导再分部积分，得到有限和，内侧向量只用 $b^j w$，$0\le j\le n$，均在 $\mathcal D_\infty$ 内。因此同一支配和闭性给图收敛。最后去掉卷积，磁场在 $\mathcal D_\infty$ 的各能量图中对测试连续，得到 (2) 及 (7)。

本节适用于严格支在相反开楔的时空涂抹。不能据此直接将 $\phi$ 收到零面点，因为 $Q$ 尚未有物理时间能量图上的上盖。另见[逐格边界 (1)–(2)](boundary.md)的两种极限。
