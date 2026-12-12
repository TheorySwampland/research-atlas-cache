# 有限位移与谱序反转

**结论**　若四次局部单项式在 [#63](../../problem.md) 中失败，原四次系综的两个相关样本必须在**同一微扰量、同一谱块大小、指数多个互不相交的窄窗内**出现下述谱序反转。每个窗只需观察多项式倍微扰量以内的重叠。这个必要条件有纸面推导，尚未排除这些反转。任意固定偶阶也有带局部源的版本。下文另给原四次系综的无条件估计，排除平均能差小于块相对大小平方的结点主导四次失败。

## 记号

取 $N=8k+2$，$D=2^{N/2-1}$，$M=\binom N4$，$H=H(J)$ 为[题面](source.md)的正宇称块。对递增谱序 $[D]$ 作二分树，沿用 [bending.md](bending.md) 的差分 $[x]_I=\operatorname{avg}_{I_R}x-\operatorname{avg}_{I_L}x$。内部结点 $I$ 的左右半块各长 $r=r_I$，中切口为 $m_I=\max I_L$。这里用**未截断**的平均能差

$$
 w_I=[\lambda]_I,\qquad
 \sum_{I:\,r_I=r}w_I\le \lambda_D-\lambda_1\le 2\|H\|.
\tag{1}
$$

第二式用同层谱区间不交。$\|H\|\le\|J\|_2$，因此以趋一概率右边至多 $2N^2$。对任意 Hermitian 源 $A$ 和 $t>0$，记 $H'=H+tA$ 的递增本征值为 $\lambda'_j$，写

$$
 a_i=\langle\psi_i,A\psi_i\rangle,\qquad
 P_{ij}=|\langle\psi_i,\psi'_j\rangle|^2 .
$$

下面的有限维不等式允许并列本征值，任选正交归一基并固定排序即可。应用中原谱和有限网格上各谱几乎必然简单。固定源、固定 $t$ 时，把原高斯坐标取为一个单谱对角四次例子的充分大倍数即可见判别式不恒为零。

## 反转不等式

在给定两个矩阵后，独立均匀抽 $i\in I_L$、$k\in I_R$。再按第 $i,k$ 行的概率向量 $P_{i\cdot},P_{k\cdot}$ 独立抽 $j,l$。用 $\Pr_*,\mathbb E_*$ 表示这次离散抽取。记

$$
 \delta_1=\lambda'_j-\lambda_i,\qquad
 \delta_2=\lambda'_l-\lambda_k,\qquad
 B_I=\frac1r\sum_{i\in I}\langle\psi_i,A^2\psi_i\rangle.
$$

对任意 $R>0$ 定义

$$
 J_I(A,t;R)=\Pr_*\{j>l,\ \max(|\delta_1|,|\delta_2|)\le Rt\}.
\tag{2}
$$

则有

$$
 -[a]_I\le \frac{w_I}{t}
       +\sqrt{2B_I J_I(A,t;R)}+\frac{\sqrt2 B_I}{R}.
\tag{3}
$$

**证明**　按谱分解有
$\sum_j(\lambda'_j-\lambda_i)P_{ij}=t a_i$ 及
$\sum_j(\lambda'_j-\lambda_i)^2P_{ij}=t^2\langle\psi_i,A^2\psi_i\rangle$。
因此

$$
 -t[a]_I=w_I+\mathbb E_*(\lambda'_j-\lambda'_l),\qquad
 \mathbb E_*(\delta_1^2+\delta_2^2)=t^2 B_I.
$$

第一式只保留 $j>l$ 就得到上界。这时 $\lambda'_j-\lambda'_l\le|\delta_1|+|\delta_2|$。对 (2) 内外分别用 Cauchy–Schwarz，再用 $\Pr_*(\max|\delta_a|>Rt)\le B_I/R^2$，得到 (3)。取负源时 $a$ 改号，仍保留 $j>l$，并用负源的 $P$。

在 (2) 的事件上，$\lambda_k-\lambda_i\le2Rt$，且 $\lambda_i\le\lambda_{m_I}\le\lambda_k$，所以**四个能级全在同一窗**

$$
 W_I(t)=[\lambda_{m_I}-3Rt,\lambda_{m_I}+3Rt].
\tag{4}
$$

若只需上界，$j>l$ 蕴含 $j>m_I$ 或 $l\le m_I$。把原左半块到新右侧、原右半块到新左侧的 $P_{ij}$ 质量相加除以 $r$，即可控制 $J_I$，其中可只保留 (4) 内的能级。再放宽到整个中切口则有

$$
 J_I\le r^{-1}\|\Pi_{\le m_I}(H)-\Pi_{\le m_I}(H')\|_{\rm HS}^2
$$

因为等秩投影差的 Hilbert–Schmidt 范数平方正是两侧跨界质量之和。这里 $\Pi_{\le m}$ 按谱序截取。

## 树上所需的异常数

对固定偶数 $d$，令 $b_i$ 为所有 $d$ 次坐标 Clifford 期望组成的实向量。设 $K_d=\#\{I:\|[b]_I\|>N^{-2}\}$。若 $\log(1+K_d)=o_{\Pr}(N)$，则该阶所有固定坐标在全谱上的最大绝对期望依概率趋零。事实上，沿 [bending.md 的标记证明](bending.md)标记根和每个异常结点的两个子结点，每片叶与最后标记均值之距离至多 $(\log_2 D)/(2N^2)$。每个标记均值是一个态的期望，可条件于原样本作独立随机标架旋转，用[球面尾界](source.md)对次指数个标记取并集。故若该阶在中心带失败，则某些 $\beta,p>0$ 及无穷子列上有 $\Pr(K_d\ge e^{\beta N})\ge p$。

## 原四次系综的超小结点

令 $d=4$。此时 $\nabla w_I=[b]_I/\sqrt M$。对任意 $\tau>0$ 有

$$
 \mathbb E\left[\mathbf1_{w_I<\tau}\|\nabla w_I\|^2\right]
 \le C\tau D/r .
\tag{5}
$$

**证明**　记 $F_p=\sum_{i\le p}\lambda_i$，$F_0=0$。它凹且正齐次，沿几乎每条高斯坐标线光滑，二阶导可积，见 [bending.md 的单谱及可积性论证](bending.md)。于是

$$
 \mathbb E|\Delta F_p|=-\mathbb E F_p
 \le\mathbb E\operatorname{Tr}|H|\le D,
$$

末步用 $\mathbb E\operatorname{Tr}H^2=D$。写 $m=m_I$，有 $r w_I=F_{m+r}-2F_m+F_{m-r}$，故 $\mathbb E|\Delta w_I|\le4D/r$ 且 $\mathbb E w_I\le4D/r$。以 $\min(w_I,\tau)$ 作乘子分部积分，得到

$$
 \mathbb E\mathbf1_{w_I<\tau}\|\nabla w_I\|^2
 =\mathbb E\min(w_I,\tau)(w_I-\Delta w_I).
$$

可用光滑截断取极限；正值等位集因径向齐次性为零测集。这就给出 (5)。

取 $\tau_r=(r/D)^2$，每层有 $D/(2r)$ 个结点，故

$$
 \mathbb E\sum_{I:\,w_I<\tau_{r_I}}\|\nabla w_I\|^2
 \le C\log_2 D.
\tag{6}
$$

这些结点中对 $K_4$ 有贡献的个数期望至多 $CMN^4\log_2D$。即使其中某个切口的能隙极小，也不会单靠这一类结点造成指数多个异常。

## 四次源的双样本条件

取一个与 $J$ 独立的标准高斯向量 $g$，在所有结点上使用**同一个** $A=H(g)$。设

$$
 L=N^5,\qquad R=N^6,\qquad u_N=e^{-\sqrt N}.
$$

只保留 $\tau_r\le w_I\le u_N/(2L)$ 的结点。在这些结点上令 $t_I$ 为不小于 $Lw_I$ 的最小二的整数次幂，故 $Lw_I\le t_I<2Lw_I$。网格只有 $O(N)$ 个可能的值。对每个确定的网点 $t$，$H$ 与 $(H+tA)/\sqrt{1+t^2}$ 边际都是原四次系综，两者相关。反转事件所用能量仍按未除以 $\sqrt{1+t^2}$ 的 $H'$ 计算。

**必要条件**　若四次阶在中心带失败，则存在 $\beta',p'>0$ 及无穷子列。在该子列上，以至少 $p'$ 的联合概率，有同一层 $r$ 和同一网点 $t$，至少 $e^{\beta' N}$ 个保留结点同时满足

$$
 t_I=t,\qquad J_I(A,t;R)\ge N^{-8}/256,
 \qquad W_I(t)\ \text{两两不交}.
\tag{7}
$$

**证明**　由 (1)，$w_I>u_N/(2L)$ 的结点总数以趋一概率为次指数。由 (6) 和 Markov 不等式，超小结点中异常数也以趋一概率为次指数。故只需考虑保留结点中的异常。

给定原样本和一个异常结点，$[a]_I=\langle g,\nabla w_I\rangle$ 是标准差 $>N^{-2}/\sqrt M$ 的中心高斯量。于是 $-[a]_I\ge N^{-4}$ 的条件概率至少为 $\Pr(Z\ge1/2)$，$Z$ 为标准正态。又 $\mathbb E_g B_I=2$，故与 $B_I\le32$ 同时发生的概率有统一正下界 $c_0$。由 (3)，充分大 $N$ 时此事件蕴含 $J_I\ge N^{-8}/256$。对给定原样本的所有异常保留结点取计数，条件期望至少为总数的 $c_0$ 倍，且计数不超过总数。至少以 $c_0/2$ 的条件概率，有 $c_0/2$ 比例的结点同时通过。这里没有假设各结点测试独立。

层和网点合计 $O(N^2)$ 种，可保留指数多个相同 $r,t$ 的通过者。若一点被 $q\ge3$ 个 (4) 覆盖，把这些窗按中心排序。中间 $q-2$ 个结点的原谱区间在首末两个中心之间，彼此不交且长度均至少为 $w_I>t/(2L)$。于是 $q\le2+12RL$。等长窗从左至右贪心选取，每选一个至多删去这个数目的相交窗，因为所有被删窗都含该窗右端点。缩小指数即得 (7)。

## 固定偶阶的局部源条件

对任意固定偶阶 $d$，取一个确定坐标单项式 $A=\Gamma_S$，$|S|=d$。设 $\eta=N^{-d-3}$，$L=N^{d+4}$，$R=N^{d+6}$，仍排除 $w_I>u_N/(2L)$ 的结点。令 $t_I$ 为不小于 $\max(D^{-2},Lw_I)$ 的最小二的整数次幂。若该阶失败，则沿无穷子列，以有正下界的概率，指数多个结点在同一层和同一网点、同一个符号下满足

$$
 J_I(\pm A,t_I;R)\ge\eta^2/16.
\tag{8}
$$

证明时用 [bending.md 的四阶矩估计](bending.md)。给定原样本，每个异常结点在独立随机标架上的差分绝对值以至少 $1/(4\cdot3^d)$ 的概率大于 $\eta$，因为 $N^{-2}/\sqrt{2\binom Nd}>\eta$。同上用条件计数，再由旋转不变性移回固定坐标。对该差分选取使 (3) 左边为正的源符号，$B_I=2$，所以得到 (8)。最后按层、网点和符号分桶。对于由 $D^{-2}$ 决定的网点，此处不主张窗口可取两两不交。

因此只要对每个所需阶排除 (8)，结合[空带与局部展开](bending.md)就得到原题。四次阶可改为排除 (7)。两种判据均不含倒能隙，所需的窄窗内谱投影重排界仍待证。

## 同一平滑切口的占比反转

(7)、(8) 可再要求一个性质。上半块输入与下半块输入各自等权混合后，前者在新谱某个低能切口以下的质量必须显著**更高**。这个切口可平滑，并可对指数多个结点使用同一相对偏移，故只涉及真实的次序违背。

固定上述一个通过差分测试的结点，令 $m=m_I$，$\eta=N^{-4}$ 用于 (7)，(8) 则沿用其 $\eta$，符号已吸收到 $A$ 中。我们有 $-[a]_I\ge\eta$、$w_I/t\le L^{-1}$ 及 $B_I\le32$。令 $\Pi_L,\Pi_R$ 为原谱的左、右半块投影，新能量分布为

$$
 \mu_L(S)=r^{-1}\operatorname{Tr}(\Pi_L\mathbf1_S(H')),\qquad
 \mu_R(S)=r^{-1}\operatorname{Tr}(\Pi_R\mathbf1_S(H')),\qquad
 F(y)=\mu_R((-\infty,y])-\mu_L((-\infty,y]).
$$

在所有边际为 $\mu_L,\mu_R$ 的耦合 $(Y_L,Y_R)$ 中，
$\inf\mathbb E(Y_L-Y_R)_+=\int F(y)_+\,dy$。因为对每个切口，事件 $Y_R\le y<Y_L$ 的概率至少为 $F(y)_+$，用同一均匀变量代入两分位函数可同时取到等号。这里直接用有符号积分就够了，

$$
 \int F(y)\,dy=\mathbb E Y_L-\mathbb E Y_R=-t[a]_I-w_I .
$$

在 $y>\lambda_m+Rt$ 的区域，$F(y)\le\mu_L((y,\infty))$；在 $y<\lambda_m-Rt$ 的区域，$F(y)\le\mu_R((-\infty,y])$。左半输入本来不高于 $\lambda_m$，右半输入本来不低于 $\lambda_m$。由 $(x-Rt)_+\le x^2/(4Rt)$ 和两个单行二阶矩公式，两个区域对积分的贡献之和至多 $tB_I/(4R)$。于是充分大 $N$ 时

$$
 \int_{-R}^R F(\lambda_m+s t)\,ds
 \ge \eta-L^{-1}-B_I/(4R)\ge 3\eta/4.
\tag{9}
$$

取支撑于 $[-1,1]$ 的任一固定光滑概率密度 $\rho$，令 $\Theta(x)=\int_x^\infty\rho(y)\,dy$，$\delta=\eta/32$。定义

$$
 F_\delta(s)=\frac1r\operatorname{Tr}\left[(\Pi_R-\Pi_L)
 \Theta\left(\frac{H'-(\lambda_m+s t)I_D}{\delta t}\right)\right].
$$

它等于对 $F(\lambda_m+(s+\delta y)t)$ 作 $\rho(y)dy$ 平均。平滑使 (9) 左边变化至多 $2\delta$，因为 $|F|\le1$ 且积分区间平移至多 $\delta$。又 $F_\delta$ 是两个单调概率函数的差，全变差至多二。因此在 $[-R,R]$ 上取步长至多 $\eta/32$ 的等距网格，其左端点求和与积分之差至多 $\eta/16$。必有网点 $s$ 使

$$
 F_\delta(s)\ge \eta/(4R).
\tag{10}
$$

这同一网点还可只保留 (4) 内的原、新能量，并把 (10) 的右边改为 $\eta/(8R)$。事实上删去 $\Pi_L$ 项的部分只会增加左边。新能量若对 $\Pi_R$ 项有正贡献，必不高于 $\lambda_m+(R+\delta)t$。此项中任一能量落在 (4) 外，均要求位移至少 $Rt$，删去的总质量至多 $B_I/R^2$，而 $R\eta\to\infty$。这里仍以原块长 $r$ 归一化。

网格可取 $O(R/\eta)$ 个点，只有多项式多个选择。因此在 (7) 或 (8) 的必要结构中，可缩小指数，同时要求所有选中结点满足上述同一网点的两种占比下界。没有声称任一反转量在原系综中已得到所需上界。
