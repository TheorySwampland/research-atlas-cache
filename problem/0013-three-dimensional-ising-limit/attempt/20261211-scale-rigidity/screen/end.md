# 只比较极远和极近的两次增加

沿用[相隔两档 (1)–(3)](far.md)的记号和候选输入。另用[单标量判据的取等部分](../traceprobe/scalar.md#对所有包含支撑的区域取等)和 10 端[首次退出 (1) 证明末段](../../20261211-ising-c4-10-replica-coupling/hinge/exit.md#负端只能为起点)。后者含 07 端图表、记忆、局部长度等候选前提，未独立通审。

## 判据

固定一枚环带概率密度 $\psi$。下列两项同时成立即给[完整 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。选同一个 $\epsilon\in\{1,-1\}$。对每一枚实际切线 $X$，

* 近端要求任意模板 $T$、任意有界开方片有限并 $D$ 和支在 $\overline D$ 外的光滑面概率密度 $f$ 都有
$$
                 \liminf_{h\downarrow0}\epsilon N_h(X,T,D,f)\ge0 .
                                                                    \tag{1}
$$
* 远端只对支在 $D$ 内的光滑面概率密度 $f$ 要求
$$
      \limsup_{S\to\infty}\frac1S
              \int_{s_0}^S \epsilon F_{\exp s}(X,D,f,\psi)\,ds\ge0 .
                                                                    \tag{2}
$$
这里 $s_0$ 充分大即可。还可以把 (2) 限制到负端趋于一枚使 $\epsilon\Delta$ 最大的固定点的非固定轨道上。有 C 时两式都取等。本页没有证明所需符号。

## 避开记录集做测试

先证明一个与极端倍率无关的事实。任一实数 $u$，若对每一枚 $D$ 都有
$$
               \epsilon l_D\ge u q_D \qquad
                         \text{几乎处处于 }\mathbb R^2\setminus\overline D ,
                                                                    \tag{3}
$$
则 (3) 在整面几乎处处成立。甚至只须对总面积任意小、由互相分离的等大方片组成的 $D$ 检查外部。

给定 $D$，取网距 $a$，保留闭包落在 $D$ 内的网格。以其中心为心各放半宽 $h=a^{1+\tau}$ 的开方片，$\tau>0$ 固定且 $(1+\tau)\beta<1$，其中 $\beta<3/4$ 为磁滑动上幂。记其并为 $E_a$，则
$$
          |\overline E_a|\to0,\qquad
          a_{E_a}=P_{E_a}a_D\longrightarrow a_D\quad\text{于 }L^2 .
                                                                    \tag{4}
$$
确实，取非负光滑概率窗 $\chi$ 紧支在单位方片内。对任意光滑窗 $w$ 紧支于 $D$，网格中心 $x_j$ 上的
$$
            \sum_j a^2 w(x_j)\xi(\chi_{h,x_j})
$$
在二次范数中趋于 $\xi(w)$。算平方矩，同一格至多共付 $C a^2 g(h)^2=o(1)$。不同格中心间距至多 $d$ 的项以 $C |x_i-x_j|^{-2\beta}$ 作包络，共付 $C d^{2-2\beta}$，另一些按普通 Riemann 和；和 $\xi(w)$ 的交叉项用局部可积的 $K$ 与 $w$ 的卷积连续。于是对有界 Lipschitz 柱可作同样逼近，再用稠密性得到任一 $D$ 记录的二次逼近。投影最优性给 (4)，无需嵌套。

对任一固定紧集 $B$，$\|l_{E_a}\|_{L^2(B)}$ 一致有界。按[位置矩 (1)–(2)](moment.md)，支在 $B$ 上的测试只需算 $x\in B,y\in\overline D$ 的档。每档按[单环 (2)](../../20261211-ising-kac-fold/generator/annulus.md)第一行付 $C r g(r)\|f\|_2\|a_D\|_2$，向零可和。$q_{E_a}$ 直接在零一之间。对非负光滑窗按 (3) 积分，补回 $\overline E_a$ 的代价由 Cauchy 为 $o(1)$，再按 (4) 的配对极限即证整面版本。同一论证对反向不等式也成立。

## 负端取等

设 (1) 成立。定义
$$
        u_X=\sup_T\limsup_{h\downarrow0}\epsilon b_X^T(h).
$$
每一固定模板的读数有界。由[近片计算 (1)](far.md#以近片为基准)，先用任一固定模板的上极限作 (3) 的 $u$，再用整面结论，得
$$
             \epsilon L_X(D,f)\ \ge\
              \left(\limsup_{h\downarrow0}\epsilon b_X^T(h)\right)
                       \int f q_D
$$
对任一非负光滑紧支 $f$ 成立。取 $f$ 为 $D$ 内一枚固定概率窗，右侧乘数一，故 $u_X$ 有限。取上确界得到
$$
      \epsilon l_D\ge u_X q_D \ \text{于整面},\qquad
      \epsilon b_X^T(s)\ge u_X\ (s>0),\qquad
      \lim_{s\downarrow0}\epsilon b_X^T(s)=u_X
                                  \quad\text{对每一固定 } T .      \tag{5}
$$
最后一项只用了前一项和上极限的定义，模板选择不需一致。

记 $\sigma_t$ 为读半径 $e^t$ 并恢复单位的流。任一负端聚点 $Y$，由[相隔两档稿末](far.md)的连续性，在 $Y$ 上全部模板内读数都为 $\epsilon u_X$。故按[单标量取等](../traceprobe/scalar.md#对所有包含支撑的区域取等)有尺度律，磁维数 $\Delta_Y=\epsilon u_X$。特别地，固定点集 $\mathcal F$ 非空，任一流不变概率都集中在 $\mathcal F$。后一句可以只用每条负半轨到 $\mathcal F$ 的距离趋零，积分用有界收敛和不变性。

## 正端平均

令 $M=\max_{Y\in\mathcal F}\epsilon\Delta_Y$，连续性由任选模板得到。每个 $\sigma_s X$ 的正向时间平均概率的弱聚点都不变，故由上节及 $d_1^\psi(Y)=\Delta_Y$ 于固定点，有
$$
       \limsup_{S\to\infty}\frac1S
                \int_0^S\epsilon d_{\exp s}^\psi(X)\,ds\le M .
$$
[远片计算 (2)](far.md#以固定片为基准)和假设 (2) 给 $\epsilon L_X(D,f)\le M$ 对所有模板内概率窗成立。因此不可能有非固定的 $X$ 满足 $u_X=M$，否则 (5) 使其全部模板取等，仍由单标量稿给固定性。

取 $\epsilon\Delta$ 最大的一枚固定点 $P$。所有切线的负端聚点都固定，且没有非固定切线的负端聚点集等于 $\{P\}$。这是 [10 首次退出](../../20261211-ising-c4-10-replica-coupling/hinge/exit.md#负端只能为起点)末段所需的两项，故 C 成立。若仅对趋向 $P$ 的负半轨要求 (2)，同样得结论。反过来，C 给唯一固定切线，$V=\Delta \xi$ 使两片增量在被测窗原已覆盖的情形恒零。

## 量词差别

(1) 只需在支撑相隔正距的两组间使用，不要求有界倍率上的嵌套次序。由 (4) 可将其中的 $D$ 限在稀疏的等大小方片并，且远端条件只用了一个固定的 $\psi$。两项都没有把单腿当作递增的随机变量。
