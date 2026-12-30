# 一个确定背景下的原格协方差符号

ising-04，Lacia。用[确定镜像对 (1)–(6)](paired.md)及[一枚实窗 (1)–(3)](molecule.md)的同题候选输入。到完整 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)时，另用[07 端消漂](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)与[量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)。下面两项判据允许固定全部符号为正，无须给任何格列指定其切线或远磁荷。

## 判据

$c_R$ 为同一正高斯体窗在格半径 $R$ 的磁密度标准差。先固定任意一枚非负非零光滑紧支实窗 $q$ 在 $(-2,-1)^3$。选择[镜像对 (6)](paired.md)允许的任意一对 $\gamma,\epsilon$，固定不动。对任意光滑紧支实窗 $f$，约束 $\int f=0$，写 $Vf=-3 f-x\cdot\nabla f$。以下验算两个正整数半径 $R,kR$ 上的一张原格表，
$$
 \begin{aligned}
     A&=c_R/c_{kR},\quad
     n=\max\{1,\lfloor (A^2 k^\epsilon)^{1/3}\rfloor\},\qquad N=n^3,
                    \qquad D=\lceil k^\gamma\rceil,\\
     H&=(c_{kR}(kR)^3)^{-1}\sum_x q(x/(kR))\sigma_x,\\
     U_i(v)&=(c_R R^3)^{-1}\sum_x v((x-y_i)/R)\sigma_x .
 \end{aligned}
$$
将边长为 $kR$ 的正侧立方 $[0,kR]^3$ 等分为 $n^3$ 份，$y_i$ 是各个中心逐坐标向下取整。置
$$
 \begin{aligned}
     G_D &=\tau_{D e_1} f-\theta\tau_{D e_1} f,\qquad
     U_D(v)=\tau_{D e_1}v+\theta\tau_{D e_1}v ,\\
     T&=\sum_i U_i(G_D),\qquad
     Y(v)=\frac{A}{N}\sum_i U_i(U_D(v)).
 \end{aligned}
$$
$\theta$ 为第一轴的坐标反射，$\tau_z f=f(\cdot-z)$。$T$ 是镜像差，$Y$ 是镜像和。原题精确临界、单位耦合、零场、无限体积自由态的期望记为 $E$。计算
$$
         E_s F=\frac{E[e^{sT}F]}{E e^{sT}},\qquad
         J_s(v)=\operatorname{Cov}_s(H,Y(v)).
$$
所有分母均是有限表的实指数均值。写 $\mathfrak U=\limsup_{k\to\infty}\limsup_{R\to\infty}$。在所列候选前提下，
$$
 \boxed{\quad
     \text{C}\quad\Longleftrightarrow\quad
    \forall f,\qquad
       \mathfrak U\left[
            J_1(Vf)\left(J_1(f)-\int_0^1 J_s(f)\,ds\right)\right]\le0 .
       \quad}                                                       \tag{1}
$$
另有只用 $s=1$ 的判据，$J'_1(v)$ 直接等于在该处的三阶联合累积量 $\kappa_{3,1}(H,Y(v),T)$，
$$
 \boxed{\quad
     \text{C}\quad\Longleftrightarrow\quad
     \forall f,\qquad
          \mathfrak U\left[(J_1(Vf)+J'_1(Vf))\,J'_1(f)\right]\le0 .
       \quad}                                                       \tag{2}
$$
两式中的所有 $T$ 可换成 $\sum_i \xi_i U_i(G_D)$，任意一张预置的正负号表均可，允许按 $k,R$ 变化。$Y$ 不带这些符号。此处对每一枚固定 $f$ 取上极限，当前未证明右边的模型不等式。

## 原格到两种实斜率

若 $R_j\to\infty$ 给出任一高斯体窗方差一的实际体切线 $Z$，则固定 $k$，记 $h=1/k$，$kR_j$ 列给出[镜像对稿](paired.md)的 $X^{[h]}$。$A\to a_h$。先沿 $j$ 传极限，再送 $k\to\infty$，有
$$
 \begin{aligned}
     J_s(v)&=2\Gamma_X\,DL_Z(s f)[v]+o(1),\\
     J'_s(v)&=2\Gamma_X\,D^2L_Z(s f)[f,v]+o(1),\\
     \Gamma_X&=E_X[X(q)X(\mathbf1_B)],\qquad 0<c_q\le\Gamma_X\le C_q .
 \end{aligned}                                                      \tag{3}
$$
误差对 $0\le s\le 1$ 一致，$\Gamma_X$ 可以随 $k$ 变。第一式是[镜像对 (1)](paired.md)取一次矩，外读数 $F=1,X(q)$，未倾斜外根的期望为零。$\Gamma_X$ 的双边界由分离窗和滑动幂。原格传递用[随机符号稿的量词核对](quenched.md#原格量词)，各固定 $k$ 时的整数跳点取所有可能的相邻项，符号表也可取常值子列。固定 $k$ 时所有矩及所需实参数导数由普通绝对窗指数界在紧区间上一致传递。

说明第二式的微分。只须在镜像对稿中取 $w=0$。对各处归一因子 $T_i^0$ 的 $s$ 导数，全部导数均值为零，翻号奇部仍为站镜奇，故[镜像上盖 (4)](paired.md)不变。对 $T_i-T_i^0$ 作固定次数的 $s$ 导数，一次范数仍为 $O(t_h)$，因每层只增加有限个固定窗的线性读数，实指数矩一致。两半的相加式 (3) 也可在 $s$ 上任意固定次微分，按[实窗相加 (3)](molecule.md)直接插入这些线性窗即可，误差仍为 $O(D^{-2a})$。所以 [镜像对 (5)](paired.md) 的两种上盖对各处导数仍成立。对乘积差先按出现的子集展开，固定阶微分给至多是子集大小的固定次幂，不影响最近距离求和的收敛。这里每处先减一，避免从整组的 $N$ 枚因子直接求导。参照乘积及配分常数的误差也可取固定阶 $s$ 导数，仍用同一有号次高斯及二点控制。如此先得到 $s$ 导数对实参数 $Y_h(v)$ 的指数式误差。

为了同时取 $Y_h(v)$ 的一次矩，也可把上述各步按有界实数 $\lambda$ 用 $\lambda v$ 并再取一、二次 $\lambda$ 导数。每个非零导数落在某一处 $T_i$ 时至少带一枚 $t_h$，两种有号投影误差仍满足同一上盖。参考项对 $\lambda$ 只增加固定个方差有界的宏观磁窗。零处同时取导给出 (3) 的第二式。整个微分都在归一乘子或收敛绝对级数上进行。

## 振幅积分

若 C 成立，则切线唯一且以某 $\Delta>0$ 伸缩协变。令 $P(s)=L_Z(s f)$，$B(s)=s DL_Z(s f)[Vf]$。则
$$
            B(s)=\Delta (P(s)-sP'(s)),\qquad
                      B'(s)=-\Delta s P''(s).                     \tag{4}
$$
因此由 (3)，(1) 左侧所取上极限中的乘积等于 $-4\Gamma_X^2\Delta(P(1)-P'(1))^2+o(1)$，(2) 中相应为 $-4\Gamma_X^2\Delta P''(1)^2+o(1)$。这先在 $R\to\infty$ 的任一子列上使用，再送 $k$，故给出两式的正向。

若 C 失败，按所引消漂链取无尺度律的实际切线 $Z$。按[实窗稿最后的开映射证明](molecule.md#从张成到精确等式)取 $\Phi(f)=(0,0,1,1)$ 的单一固定实窗，只须把该处目标 $e_4$ 换成这个向量。于是 $P(1)=0,\ P'(1)=1,\ B(1)=1$。沿实现 $Z$ 的一列原整数半径用 (3)，(1) 中的乘积在两步极限中一致严格正。这就证 (1)。

## 同一实参数

对 (2) 的反向需再选一枚窗。记
$$
       A_*(f)=D^2L_Z(f)[f,f],\qquad
       B_*(f)=D L_Z(f)[V f]+D^2L_Z(f)[f,Vf].
$$
这正是 $P''(1),B'(1)$。在无尺度律的 $Z$ 上，
$$
                  f\longmapsto(\int f,\,A_*(f),\,B_*(f))          \tag{5}
$$
的值域张成整个三维空间。后二者在零点的一次项均为零，而 $A_*$ 非恒零，由 $L_Z$ 在实射线上有界但非恒定即知。若存在 $B_*=-\lambda A_*$，代入 $s f$ 便得 $s B'(s)=-\lambda s^2 P''(s)$。在零点起积分给出 (4) 的第一式，其中 $\Delta$ 换为 $\lambda$。远磁荷恢复会给 $Z$ 尺度律，矛盾。

(5) 为奇、平移不变且对远隔的固定组可加至 $o(1)$。前两项由定义与[实窗相加 (3)](molecule.md)，第三项只须在该稿的伸缩差分证明中把窗同时乘一个有界参数，在零阶相加及高阶上盖中多插一枚相应磁读数，可先作振幅导数再作伸缩差分。因此同一开映射证明可取一个固定 $f$ 使 (5) 等于 $(0,1,1)$。沿实现 $Z$ 的整数半径列，(3) 给出 (2) 中乘积的严格正下盖。两种反向都只用一个 $f$、一列 $R_j$，所以足以否定所写的全格上极限不等式。

小心 (2) 的符号不来自通常正场的 GHS。实际背景在每枚小胞内由镜像两半组成，且 $f$ 自身可变号。两枚三阶量各自的符号均不预设。
