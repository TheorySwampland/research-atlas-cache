# 两端读数保持原列的真长度截断

沿用[两端 (1)–(4)](ends.md)的能量紧空间，另用 02 [内部型 (1)–(3)][internal]、08 [二次剖面 (1)–(2)][parabola]及其候选输入。仍在 $0<b<\infty$ 上，先在 $b_0\le b\le B$ 作图估计，$b_0>0$。原列的外变量为 $b,k$，$Y=i\partial_k$，$2ab=k^2+M^2$。在每一项写
$$
    G=H_y=bY,\qquad
    Q_2=H_{y^2}=b(Y^2+\kappa),\qquad
    \kappa=\Lambda^2=\mu(x^2).
$$
下文把二次剖面记作 $Q_2$，以区别于[两端稿](ends.md)的有限横坐标总量 $Q\le b$。方括号表示原列算子传到超积；下文先保证所用算子保持能量紧性。

## 结论

对于两端稿的完整读数 $\widetilde\rho(F)$，$F$ 为有界 Borel 窗，包括 $\xi=\pm\infty$，及任意 $\phi\in C_0(\mathbb R)$，
$$
  \boxed{\quad
     [\,\widetilde\rho(F),[\phi(G)]\,]
     =[\,\widetilde\rho(F),[\phi(Q_2)]\,]
     =[\,\widetilde\rho(F),[\phi(\kappa)]\,]=0 .
   \quad}                                                          \tag{1}
$$
外层方括号是交换子。故纵切口的分离事件保留原列真长度的连续截断，亦保留其紧谱极限空间上的所有极限谱投影。没有把超积中的横向二阶矩认作真长度，前者可以只给出后者的下盖。

## 远处的剖面

[内部表示 (2)](../disk/order.md#原长度的约化)已处理有限纵窗与 $Q_2$ 的交换。现取 $F(\xi,y)=h(\xi)f(y)$ 为两端稿 (3) 的测试，$f$ 光滑紧支。选实紧支光滑 $0\le\eta\le1$，在 $f$ 的支撑邻域为一。对线性及二次剖面分别取
$$
 \begin{array}{lll}
    d(y)=y(1-\eta(y)),&
            d_R(y)=d(y)\gamma(y/R),& G-H_{y\eta}=H_d,\\[2mm]
    d(y)=y^2(1-\eta(y))^2,&
            d_R(y)=d(y)/(1+d(y)/R^2),&
          Q_2-H_{y^2(2\eta-\eta^2)}=H_d .
 \end{array}
$$
$\gamma$ 如两端稿。两行分别满足 $|d_R'|\le C$ 和 $|d_R'|^2\le C d_R$，故按上述内部表示稿的链式估计，对实光滑紧支 $\phi$ 有
$$
       \|\sqrt a\, \phi(H_{d_R}) w\|
            \le C_{\phi,B}\big(\|\sqrt a\,w\|+\|w\|\big).
                                                                    \tag{2}
$$
由每一项原网的真实位置概率与二阶矩，$\phi(H_{d_R})\to\phi(H_d)$ 强，且保图上盖不增。

有限 $R,L$ 时，由[零面共轭 (3)](slow.md#零面应力的完整共轭)的 Fourier 积分，$\phi(H_{d_R})$ 与每枚 $A_{N,L}(h,f)$ 在半阶图槽精确对易。用两端稿 (3)，在 $a$ 的二幂带 $[A,2A]$ 上，乘子所在槽与 $A_{N,L}(h,f)$ 配对只付 $C A^{3/7-1/2}$，可一致去掉高端。先在有限能带上送 $R\to\infty$，再对原网的半线极限送 $L\to\infty$，最后取 $N$ 的能量紧超积。三个极限都只用同一尾与带间弱收敛。得 $[\,\widetilde\rho(hf),[\phi(H_d)]\,]=0$。按内部表示稿的联合演算加回被删去的紧横荷，该荷的对易性见[两端 (4)](ends.md#与全部有限横荷对易)。最后按单调类恢复一般测度读数，得 (1) 前两项。

## 外质心不紧时

先证 $[\phi(\kappa)]$ 本身保持能量紧性。对实光滑紧支 $\phi$，由[长度截断 (3)](confined.md#长度截断)用于 $r\mapsto\phi(r^2)$ 得
$\|M\phi(\kappa)v\|\le C_\phi(\|Mv\|+\|v\|)$。$k$ 与此乘子强对易，$b$ 有正下界，故有共同 $\sqrt a$ 图上盖。用一致逼近即可改为 $C_0$。这些原列乘子均与 $G,Q_2$ 的演算交换。

在 $b$ 正紧带，令 $P_Y$ 为 $Y$ 谱尾紧的投影，即 $[\gamma(Y/R)]$ 的递增强极限。除以 $b$ 只要连续联合演算，故 $P_Y$ 与测度读数对易，下文也可先把 $b$ 两端作光滑截断。在 $P_Y$ 上有
$$
                         \kappa=Q_2/b-Y^2 .
$$
准确地说，先乘 $\gamma(Y/R)$，则
$\phi(Q_2/b-Y^2)\gamma(Y/R)$ 是 $Q_2,Y,b$ 的连续演算，且在 $Q_2,Y$ 趋于无穷时消失。故由 (1) 前两项得到 $\widetilde\rho(F)$ 与 $[\phi(\kappa)]P_Y$ 对易。

还需处理 $(1-P_Y)[\phi(\kappa)]$。先取 $\phi$ 支在 $[-L^2,L^2]$，$f$ 支在 $[-D,D]$。每一项原网中，在 $|Y|>R>D$ 及 $\kappa\le L^2$ 上，
$$
        \big|\mu(f(Y+x))\big|
              \le\|f\|_\infty\frac{L^2}{(R-D)^2}.
$$
由此 $H_f$ 消去 $(1-P_Y)[\phi(\kappa)]$ 的值域，故有限横总量 $Q$ 也消去它。由 (1) 首行所用的正测度总量，$\widetilde\rho(F)$ 及伴随均消去同一空间。再用相同上盖于 $\overline\phi$ 即得这部分的对易。最后去掉 $\phi$ 的紧截断，证 (1)。

**范围。** (1) 只将真正的 $\kappa$ 有界演算保留到极限。若原列锐投影切在极限原子上，不能径直用同端点的超积锐投影替代连续演算极限。$Y$ 谱逃逸时的论证用到了原列的二阶矩，未要求 $Q_2$ 谱在整个能量紧空间都紧。

[internal]: ../../20261211-ising-c4-02-entropy/review/internal.md
[parabola]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
