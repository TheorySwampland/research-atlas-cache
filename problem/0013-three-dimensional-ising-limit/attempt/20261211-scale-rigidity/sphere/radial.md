# 角频率的一阶余量和推进后的物理能量

采用[水平指数矩 (1)–(4)](tube.md)、t16v [角频率 (1)][angular]、[物理推进 (2)][boost]和 07 [水平乘子 (2)][profile]的候选输入。本页不用[同半径条件 (1)][tangent]或首谱恒定，另标出的上盖是待证条件。

## 低端的精确配方

在半径一，$B v=\lambda v$，$v$ 为递增单位非真空首态。记 $p=|\mathbf P|$，$\mathbf n=\mathbf P/p$，$F=\widehat{Dv}$，以及
$$
       N_j=\langle v,p^j v\rangle,\qquad I_j=\langle v,A p^j v\rangle ,
       \qquad H_n= \frac{2n^2 I_{2n-2}}{N_{2n}}\quad(n\ge1).
$$
$H_n$ 是[角频率稿][angular]的 $h_n$，即 $(\partial_1+i\partial_2)^n v$ 对 $B-\lambda$ 的 Rayleigh 商，**不是**整个角频率扇区的下界。$A\ge p$，$N_0=1$，$I_0\le\lambda$。有
$$
 \boxed{\begin{aligned}
  (H_n+\lambda-2n-1)N_{2n}
     &=\int p^{2n}\|\nabla F+\mathbf n F\|^2\,d\bar p
                          +(2n+1)(I_{2n-1}-N_{2n}),\\
          H_n&\ge\sqrt{4n^2+(\lambda-1)^2}-(\lambda-1).
 \end{aligned}}                                                      \tag{1}
$$
对任意 $c>0$，置 $G=p^n F$，由[指数矩稿 (4)](tube.md)和二维分部积分，
$$
 \begin{aligned}
    &\|\nabla G+(1-c/p)\mathbf n G\|^2
                     +(2c+1)(I_{2n-1}-N_{2n})\\
        &\hspace{18mm}=(n^2+c^2) I_{2n-2}-(2c+1-\lambda)N_{2n} .
 \end{aligned}                                                       \tag{2}
$$
确实 $\operatorname{div}((1-c/p)\mathbf n)=1/p$ 在原点外，原点的边界项因 $G/p\in L^2$ 消失，可先切去半径 $\epsilon$，切换环的误差用环上 $\int\|G/p\|^2$ 上盖。无穷端用指数矩。取 $c=n$ 得 (1) 首行。另取 $c=(\lambda-1+\sqrt{(\lambda-1)^2+4n^2})/2$，则 $n^2+c^2=c(2c+1-\lambda)$，使用 (2) 的非负性得次行。若调用非真空零质量排除，次行严格。

## 上端只付一个常数的后果

下文作附加假设
$$
                   H_n\le 2n+C_0\quad(n\ge1).                      \tag{3}
$$
各切线可各自使用一份常数。要在变化的切线或半径列上使用下述一致界，则需在这些单位上共用 $C_0$。由 (1) 得
$$
 \boxed{\qquad
           0\le I_{2n}-N_{2n+1}\le C N_{2n}\quad(n\ge0),
           \qquad N_{2n+2}/N_{2n}=n^2+O(n+1).
        \qquad}                                                      \tag{4}
$$
为证，先由 (1) 得 $D_{2n-1}:=I_{2n-1}-N_{2n}\le C N_{2n}/n$。一般 $D_j=I_j-N_{j+1}$ 为 $(A-p)$ 加权的正谱矩。又
$$
     \frac{2n^2}{H_n}\le \frac{I_{2n}}{N_{2n}}
                 \le \lambda+H_n/2 .
$$
下界用 $N_{2n}\le I_{2n-1}\le\sqrt{I_{2n} I_{2n-2}}$，上界用[指数矩稿 (4)](tube.md)。故中项为 $n+O(1)$，代入 $H_{n+1}$ 的定义及 (1)、(3) 即得 (4) 次式。再用 $D_{2n}^2\le D_{2n-1}D_{2n+1}$ 得首式，$n=0$ 直接用 $I_0$。

## 虚水平位移

取 $P=P_1$，$0\le t<1$，$\Phi_t=e^{tP}v$，$\langle L\rangle_t=\langle\Phi_t,L\Phi_t\rangle/\|\Phi_t\|^2$。有
$$
 \boxed{\qquad
       \langle A-P\rangle_t\le C,\qquad
       (1-t^2)\langle A\rangle_t\le\lambda .
     \qquad}                                                        \tag{5}
$$
第二式直接用[指数矩稿 (1)](tube.md)，$\phi=tP$ 先作双侧截断后去掉。对首式，$A-p$ 和 $p$ 都旋转不变，展开 $e^{2tP}$ 作角平均，各偶阶权非负且两份相同。按 (4) 逐项，得 $\langle A-p\rangle_t\le C$。若 $t\le1/2$，第二式已够。否则在每个 $p$ 上，角向的其余损失有
$$
       \frac{\int_{-\pi}^{\pi} p(1-\cos u)e^{2tp\cos u}\,du}
            {\int_{-\pi}^{\pi} e^{2tp\cos u}\,du}\le C .
$$
这是 $1-\cos u\asymp u^2$ 在该段上的直接高斯积分比较。故 $\langle p-P\rangle_t\le C$。没有用水平分布有给定显式核。

回到 t16v [倾斜首态 (2)–(3)][tilt]的半径 $r\to\infty$，$r^2-l^2=2$，$t=l/r$，$\epsilon=(r-l)/\sqrt2$。令 $X_\epsilon=e^{lP}v_r$，$z_\epsilon=U_\epsilon X_\epsilon/\|X_\epsilon\|$，此处 $P,A$ 是原物理单位。按该稿 $U_\epsilon^* A U_\epsilon=(rA-lP)/\sqrt2$，更换长度单位后 (5) 给
$$
     \langle z_\epsilon,A z_\epsilon\rangle
        =\frac1{\sqrt2}\langle A-tP\rangle_t\le C .
$$
这里的右槽已回到半径一，因 $rA,rP$ 变为该单位的 $A,P$。另外令 $C_\epsilon$ 为倾斜稿的二次位置型，实部本征方程给
$$
      c_\epsilon(z_\epsilon,z_\epsilon)
                 + 2\langle z_\epsilon,(b+\epsilon^2 a) z_\epsilon\rangle
                    =\lambda_r(1+\epsilon^2).
$$
按该稿 $a,b$ 是两份非负光向动量。故在 $\lambda_r\to d$ 的子列上，依[双楔图核][core]及[倾斜稿 (3)][tilt]，任意弱极限均满足
$$
          (Q_{\rm light}+2b+2iJ-d)z=0,\qquad
          (b\partial_k+k)z=0 .
$$
此处 $Q_{\rm light}$ 是该稿的光向极限型。确实第一式按共同型核检验，用刚得的两项上盖及图核弱传递，第二式只用首态径向性及横向转动的共轭。对不能先保证 $d\in(1,3/2)$ 的情形，没有直接套用其后的幂指数范围。此处保留**范数归一**，也未取得该稿 (2) 中的精确角向谱或磁点幅度。弱极限仍可能是零。

## 与全律的关系

若已有尺度律，[水平推进判据][select]给 $H_n=2n$，故 (3) 必要。在所有实际切线上若有同一个 $C_0$，则上述归一后的物理能量界不再需要 [10 的同半径假设][tangent]。还缺 (3) 自身以及排除倾斜后的弱零与幅度损失。仅有 (1) 不能作为上界使用。

[angular]: ../../20261211-tangent-uniqueness/shell/ground/angular.md
[boost]: ../../20261211-tangent-uniqueness/shell/ground/boost.md
[profile]: ../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md
[tilt]: ../../20261211-tangent-uniqueness/shell/ground/tilt.md
[core]: ../../20261211-tangent-uniqueness/shell/ground/core.md
[tangent]: ../../20261211-ising-c4-10-replica-coupling/orbit/tangent.md
[select]: ../../20261211-tangent-uniqueness/shell/ground/selection.md
