# 统一到任意阈值的根数与首根序下的幂和

ising-max-09 子任务，Lacia。候选。对题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的实际磁切线，采用 01 的[全排名 (3)、(11)–(12)][count]（`514f31c5`）、[前缀 (1)–(2)][prefix]及[切壁 (1)–(3)][wall]（两者 `1c0d5cd5`）、[二窗前缀 (1)][block]（`8c96905c`）和所引上游。此稿独立于本端[近顶计数](number.md)，无需 01 的局部活跃方向输入。这里允许目标根任意远离第一根，用份数的固定倍损失换取任意小的相对剂量损失。

## 陈述

$Z$ 为实际磁切线的正倍数，$f$ 为非负非零有界紧支体窗。写 $\lambda_{j,Z}(f)$ 为正倒根，含重数按非增排列，$F_Z=\lambda_{1,Z}$。令
$$
 \begin{aligned}
  A_{j,Z}(f)&=\sup\left\{\min_{1\le i\le j} F_Z(h_i):
                                      h_i\ge0,\quad\sum_i h_i\le f\right\},\\
  N_Z(t)&=\#\{j:\lambda_{j,Z}(f)\ge t\},\qquad
  P_Z(t)=\#\{j:A_{j,Z}(f)\ge t\},\\
  S_{p,Z}(f)&=\sum_j \lambda_{j,Z}(f)^p .
 \end{aligned}
$$
$h_i$ 可为可测密度。此处的 $P_Z$ 允许分数份额，便于不损失阈值地换场。$F_Z(f)\le1$ 不作要求。对 $0<\epsilon\le1/4$、$t>0$，有统一模型常数
$$
   \boxed{\qquad
         N_Z(t)\le C\epsilon^{-2}P_Z((1-\epsilon)t),\qquad
         P_Z(t)\le C\epsilon^{-1}N_Z((1-\epsilon)t).
         \qquad}                                                   \tag{1}
$$
若两场在所有非负光滑紧支体窗上有 $F_X\le a F_Y$，$a>0$，则
$$
   \boxed{\begin{aligned}
       N_X(t)&\le C\epsilon^{-3}N_Y((1-\epsilon)^2t/a),\\
       S_{p,X}(f)&\le C p^2 a^p S_{p,Y}(f)
                                  \qquad(2\le p<\infty).
   \end{aligned}}                                                  \tag{2}
$$
常数与两场、$a$、$t$、$f$ 和 $p$ 无关。于是例如取 $a=\sup_f F_X(f)/F_Y(f)<\infty$，
$$
      \boxed{\qquad
        \lim_{p\to\infty}\ \sup_f
        \left(\frac{S_{p,X}(f)}{S_{p,Y}(f)}\right)^{1/p}
                             =a .
         \qquad}                                                   \tag{3}
$$
上确界可每处都限于非负非零光滑紧支体窗。原来 [01 全排名 (13)][count] 的直接幂和上盖会在 (3) 右侧多一个模型常数。这里先保留近乎相同剂量上的计数，借此消除该常数。对 $p=2k$，$S_{2k,Z}=(-1)^{k+1}k\,\mathrm{cum}_{2k}(Z(f))/(2k)!$，所以 (2) 也控制任意正窗上的全部偶累积量，沿用 Lee–Yang 乘积无高斯余项的输入。

## 按最小半径拆成弱窗

为证 (1) 第一式，只需 $t=1$。略去 $Z$。设 $F(f)\ge1$，置 $P=P(1-\epsilon)\ge1$，它有限，由[全排名 (11)][count]中的 $A_j\le2\lambda_j$。上界相同的有界密度版可先对 $f$ 作正磨光，固定有限份取弱星极限，参见[前缀稿][prefix]。下面不用 $P$ 的最优分配。

在剩余窗 $v$ 仍满足 $F(v)\ge1-\epsilon$ 时，找半径最小的 $Q_r(o)$ 使
$$
        F(v\mathbf1_{Q_r(o)})\ge1-\epsilon .
$$
连续性与正半径同[近顶计数 (2)](number.md#从小到大选取)。任何半径小于 $r$ 的局部窗都在 $1-\epsilon$ 以下。覆盖 $Q_{3r}(o)$ 并用[球质量上盖 (3)][count]得
$$
                     g(r)v(Q_{3r}(o))\le C,
$$
其中 $g$ 为该场的二点根。选 $R\in[2r,3r]$，从 $v$ 整份取掉 $Q_R(o)$ 内的部分，记为 $b$。将 $b$ 用一张随机平移网格切成边长 $r/2$ 的格盒限制。每个限制的 $F$ 小于 $1-\epsilon$。这样取掉的整份 $b$ 互不相交，每次至少有一份原阈值的见证，故最多 $P$ 步。最后剩余窗也在 $1-\epsilon$ 以下。

以 $v_i$ 表所得的全部小片和最后的剩余窗，取零窗时略去。按**取出步骤的逆序**合并，最先放最后剩余。对某步的每个小片，当时已加入的窗都在其格盒外或 $Q_R(o)$ 外。此前步骤取走的孔此时不计费。用 [01 切壁 (1)–(2)][wall]，对距离取到这两类切面的最小距离上盖磁化费用。对 $R$ 均匀平均、网格在一格内均匀平移，每个 $x\in Q_{3r}(o)$ 的期望单点费用至多 $C g(r)$，未取走时记零。这是距任一切面小于 $s\le r$ 的概率至多 $C s/r$，而滑动上幂 $\beta<1$。由本步球质量界，每步可以选到一张总费用至多 $C$ 的实际分割，得到
$$
        0\le\log E e^{s Z(f)}-\sum_i\log E e^{s Z(v_i)}
                                     \le C s P\qquad(0<s\le1).
                                                                    \tag{4}
$$
这是整个实际窗的实压差预算，未使用切开处的交叉二点总量。

## 去掉切壁计数的对数

记 $x_j=\lambda_j(f)$，$y_j$ 为各片倒根合并后的非增重排。每个 $y_j\le1-\epsilon$。由[全排名 (11)][count]中 $\lambda_j\le A_j/\delta_0$，有 $x_{P+1}\le1/\delta_0$。再用[前缀 (2)][prefix]的一次幂，
$$
            \sum_{x_j>L} x_j\le C P,\qquad L=2+2/\delta_0.         \tag{5}
$$
确实只须对前 $P+1$ 项应用该式。$L$ 固定而与 $\epsilon$ 无关。

取 $s=1/(2L)$，$\phi(x)=\log(1+s^2x^2)$。在 $0\le x\le L$ 有 $\phi''\ge c_L>0$。以 $L$ 点切线向右延伸为凸非减函数 $\psi$，由非负性和切线斜率有 $\psi(x)-\phi(x)\le C_L x$ 于 $x>L$。令 $z=x\wedge L$。当 $0\le y\le1$ 时，
$$
      \psi(x)-\psi(y)-\psi'(y)(x-y)\ge \tfrac12 c_L(z-y)^2 .
$$
由于 $\psi'(y_j)$ 非负非增，[二窗前缀 (1)][block]的任意有限片版本与 Abel 求和给 $\sum_j\psi'(y_j)(x_j-y_j)\ge0$。各表平方可和，故可送到无限项。按 (4)、(5) 和实压的逐根乘积，
$$
  \tfrac12 c_L\sum_j((x_j\wedge L)-y_j)^2
        \le\sum_j[\psi(x_j)-\psi(y_j)]
        \le\sum_j[\phi(x_j)-\phi(y_j)]+C_L P\le C P .
$$
每个 $x_j\ge1$ 至少贡献 $\epsilon^2$ 的平方差，证得 (1) 第一式。与 [01 切壁 (3)][wall] 相比，关键是 (5) 已用同一个 $P$ 付掉所有极高倒根。

## 分配反推计数与连续幂

对任意场，[二窗前缀 (1)][block]直接给
$$
             A_j\le \frac1j\sum_{i\le j}\lambda_i .               \tag{6}
$$
先给出任意 $j$ 份再取上确界即可。令 $m=P(1)$，$k=N(1-\epsilon)$。若 $k<m$，由 (6) 有 $\sum_{i\le k}\lambda_i\ge\epsilon m$，尤其 $k\ge1$。用[前缀 (2)][prefix]于 $k+1$，总和至多 $C(k+1)\lambda_{k+1}\le2Ck$。这证明 (1) 第二式。

在两场比较时，逐行正磨光使首根序传给任意给定的可测子窗，故 $A_{j,X}(f)\le a A_{j,Y}(f)$。两次使用 (1) 得 (2) 第一式。第二式只用 (1) 第一式。按 $pt^{p-1}dt$ 积分，取 $\epsilon=1/(2p)$，得
$$
    S_{p,X}\le C p^2 \sum_j A_{j,X}^p
           \le C p^2 a^p\sum_j
                            \left(\frac1j\sum_{i\le j}\lambda_{i,Y}\right)^p .
$$
最后一个和至多 $C S_{p,Y}$，常数对 $p\ge2$ 一致。直接证法是把前缀平均看成 $H$，矩阵元 $H_{ji}=\mathbf1_{i\le j}/j$。对权 $i^{-1/2}$，行和与列和分别上盖于该权的 $2$ 倍和 $3$ 倍，由两次 Cauchy 或 Schur 检验得 $\|H\|_{2\to2}^2\le6$。Jensen 给 $(H\lambda)^p\le (H(\lambda^{p/2}))^2$，故常数取六即可。于是 (2) 成立。固定任一窗时 $S_p^{1/p}\to F$，先逐窗求下极限，再取上确界，与 (2) 上盖合用得到 (3)。

## 边界

(1) 给出的两向比较均允许份数相差模型常数及 $\epsilon$ 的幂，与[近顶计数 (1)](number.md)的相对小误差不同。即使 $a=1$，(2) 也没有给出某个固定 $p$ 上的幂和序，更没有给出每个排名的倒根序或非零切线的同律。

[count]: ../../20261211-c4-01-dilation-order/rank/count.md
[prefix]: ../../20261211-c4-01-dilation-order/covariance/prefix.md
[wall]: ../../20261211-c4-01-dilation-order/covariance/wall.md
[block]: ../../20261211-c4-01-dilation-order/rank/block.md
