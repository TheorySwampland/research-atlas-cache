# 两种阈值的高阶余项与一簇极点的间隙

ising-c4-01 · Lacia。沿用[相位及方差稿](transfer.md)记号。$X,Y$ 指共同短距极限，$D>1$ 取[阵列传递](../rank/transfer.md)的宏观反向常数，允许无穷。只需在同一非负非零光滑紧支窗 $h$ 上使用计数序以及同计数时 $J_X\le J_Y$、$J_Y<0$ 时 $J_X\le E J_Y$ 对任意有限 $1<E\le D$ 成立。以下高阶余项的常数不依阶数和窗形。末节给出单方向方法的限制。

## 谱权与两种扰动

写 $I=\int h$，$\alpha_{n,Z}=\lambda_{n,Z}^2$，$p_{n,Z}>0$ 是 $J_Z(th)$ 在 $a_{n,Z}=1/\lambda_{n,Z}$ 的系数，以 $p_{n,Z}/(a_{n,Z}-t)$ 计。则
$$
 \begin{aligned}
    \mu_{n,Z}&=2p_{n,Z}\alpha_{n,Z}/I,\qquad
               \sum_n\mu_{n,Z}=1 ,\\
    S_Z(w)/I&=\frac{J_Z(\sqrt w h)}{I\sqrt w}
       =\sum_n\frac{\mu_{n,Z}}{1-\alpha_{n,Z} w}=1+R_Z(w),\\
    R_Z(w)&=\sum_{m\ge1} B_{m,Z}w^m,\qquad
       B_{m,Z}=\sum_n\mu_{n,Z}\alpha_{n,Z}^m
             =\frac{[t^{2m+1}]J_Z(th)}{I},\\
    L_{m,Z}&=\sum_n\alpha_{n,Z}^m
        = \frac{(-1)^{m+1}m}{(2m)!}\kappa_{2m}(Z(h)).
 \end{aligned}                                                       \tag{1}
$$
前两行用[磁极点表示](../../20261211-scale-rigidity/zero/orthogonal.md#非紧支窗及极点质量)，零线性余项来自紧支窗实磁荷的有界性。即使保留线性余项，也可在 $\alpha=0$ 添相应概率质量。最后一行用 Lee–Yang 乘积及亚二次增长。特别地 $L_{1,Z}=V_Z/2$。

对 $-\infty<\rho<1$，取新的偶整函数
$$
              M_Z(th)[1+\rho R_Z(t^2)] .
$$
若 $0<\rho<1$，则是[交错根 (1)](transfer.md#统一记号与交错根)中 $b=I(1-\rho)/\rho$ 的版本。若 $\rho=-a<0$，因 $S_Z$ 在第一根前从 $I$ 增到正无穷，对应的第一枚根在原第一根之前，后续各原始根间仍恰有一根。它在 $t>0$ 的非根计数是
$$
              k_Z(th)+\mathbf1_{\{S_Z(t^2)>I(1+1/a)\}} .
$$
两场原计数不等时，原计数差足够支付一份指标。相等时，由 $J_X\le J_Y$ 得新计数同序。对正 $\rho$ 使用同计数时的负值比较。因此，置
$$
         0<\tau<1,\qquad s=\frac{\tau}{E-(E-1)\tau},\qquad a>0,
$$
新根的逐排名倒数仍是以下两组 $X$ 不超过 $Y$，
$$
       (\rho_X,\rho_Y)=(s,\tau),\qquad
       (\rho_X,\rho_Y)=(-a,-a).                                      \tag{2}
$$

也可令 $A_Z=\operatorname{diag}(\alpha_{n,Z})$、$u_{n,Z}=\sqrt{\mu_{n,Z}\alpha_{n,Z}}$。新的平方倒根就是 $A_Z-\rho\,u_Zu_Z^*$ 的正特征值，由逐坐标解特征方程即得。$u_Zu_Z^*\le A_Z$ 来自 Cauchy–Schwarz，$\rho<1$ 时保持正性。没有假设两场之间存在同一基下的算子序。

## 全阶统一余项

记 $\eta=1-1/D$，无穷时取一。对所有整数 $m\ge1$，
$$
     \boxed{\qquad
       L_{m,Y}-L_{m,X}\ \ge\
                \frac{\eta^2}{64}\left(B_{m,Y}+B_{m,X}\right).
     \qquad}                                                        \tag{3}
$$
$m=1$ 的更强常数见[方差缺口 (7)](transfer.md#方差缺口与全阶矩)。此处的左边是带号偶累积量差经 (1) 定标，右边是对应的远端磁奇阶系数。

**证明。** 令
$$
        A_{m,Z}(\rho)=m[w^m]\log(1+\rho R_Z(w)).
$$
按[交错根稿 (3)–(4)](transfer.md#方差缺口与全阶矩)，新谱的 $m$ 次和为 $L_{m,Z}-A_{m,Z}(\rho)$。$\rho<0$ 时沿上半平面取值在下半平面的因子，换成虚部在 $(-\pi,0)$ 的分支即可，或直接用 (2) 后的秩一扰动。于是 (2) 两次相加给
$$
  2(L_{m,Y}-L_{m,X})\ge
     A_{m,Y}(\tau)+A_{m,Y}(-a)-A_{m,X}(s)-A_{m,X}(-a).                \tag{4}
$$
对任意 $j$ 个正整数相加为 $m$，相应 $B$ 的乘积至多 $B_m$，这是概率权 $\mu$ 下幂矩的 Hölder 不等式。故
$$
        0\le\frac mj[w^m]R_Z(w)^j
             \le\frac mj\binom{m-1}{j-1} B_{m,Z}
             =\binom mj B_{m,Z}.
$$
取 $s\le a\le\tau$。在 $X$ 的两项中，$j$ 奇时 $s^j-a^j\le0$，$j$ 偶时对数系数自带负号，所以除线性项外所有项在 (4) 中都非负。$Y$ 的两项只需估计二阶以上的绝对误差，因而
$$
  2(L_{m,Y}-L_{m,X})
     \ge m(\tau-a)B_{m,Y}+m(a-s)B_{m,X}
             -2[(1+\tau)^m-1-m\tau]B_{m,Y}.
$$
令 $\eta_E=1-1/E$，$\tau=\eta_E/(8m)$，$a=(\tau+s)/2$。则
$$
  \frac{m(\tau-s)}2
     =\frac{m\tau\eta_E(1-\tau)}{2(1-\eta_E\tau)}
     \ge 7\eta_E^2/128,\qquad
  2[(1+\tau)^m-1-m\tau]\le e^{1/8}\eta_E^2/64.
$$
余量足够给 (3)，最后令 $E\uparrow D$。

## 一段排名不能全都靠拢

以下给一种只看局部谱的量化，允许排名和窗形变化。固定 $1\le n\le N$，标尺 $\alpha>0$，$0<\gamma\le1$。假设
$$
        \alpha_{N+1,Y}\le (1-\gamma)\alpha,\qquad
        n=1\quad\text{或}\quad\alpha_{n-1,X}\ge(1+\gamma)\alpha .
$$
记 $m_Y=\sum_{j=n}^N\mu_{j,Y}$。则
$$
  \boxed{\quad
    \max\left\{\frac{\alpha_{n,Y}}{\alpha}-1,\
                 1-\frac{\alpha_{N,X}}{\alpha}\right\}
       \ \ge\ c\,\eta^2\gamma\,m_Y .
  \quad}                                                           \tag{5}
$$
特别地，取 $n=N$ 和 $\alpha=\alpha_{n,Y}$，得到真正逐排名的相对间隙。若 $n=1$，只需 $Y$ 侧下一枚平方倒根的相对间隙，以及该场第一枚磁极点的质量。一般 $n$ 的上一枚间隙在 $X$ 侧要求，不能直接换成 $Y$ 侧。

**证明。** 左边记为 $\delta\ge0$，则两场的该段平方倒根皆在 $\alpha(1\pm\delta)$ 之间。固定有限 $1<E\le D$，写 $e=1-1/E$。取 $h_0=e\gamma m_Y/200$。若 $\delta\ge h_0/2$ 已足够，否则取 $x_\pm=\alpha(1\pm h_0)$，$t_\pm=1/\sqrt{x_\pm}$。两侧正根计数分别同为 $n-1$ 和 $N$，因为 $\alpha_{j,X}\le\alpha_{j,Y}$。此时
$$
      \frac{J_Z(t_\pm h)}{I t_\pm}
           = \sum_j\mu_{j,Z}\frac{x_\pm}{x_\pm-\alpha_{j,Z}} .
$$
两端都除去 $x_\pm/\alpha$。该段以外的和绝对值至多 $2/\gamma$。记 $m_X=\sum_{j=n}^N\mu_{j,X}$。在 $+$ 端，段内各项为正，除去质量因子后介于 $1/(h_0+\delta)$ 与 $1/(h_0-\delta)$ 之间。由同计数时 $J_X\le J_Y$，
$$
         \frac{m_X}{h_0+\delta}\le
                     \frac{m_Y}{h_0-\delta}+\frac4\gamma.
$$
在 $-$ 端，段内各项皆负，绝对值范围同前。$Y$ 侧负项至少 $m_Y/(h_0+\delta)>2/\gamma$，故 $J_Y<0$，必须有 $J_X\le E J_Y$，从而
$$
       \frac{m_X}{h_0-\delta}+\frac2\gamma\ge
                   E\left(\frac{m_Y}{h_0+\delta}-\frac2\gamma\right).
$$
设 $z=\delta/h_0<1/2$。合并并用 $(1+z)/(1-z)\le1+4z$、$(1-z)/(1+z)\ge1-2z$，得
$$
     1-2z-\frac{4 h_0}{\gamma m_Y}
           \le\frac{m_X}{E m_Y}
           \le(1-e)\left(1+4z+\frac{6 h_0}{\gamma m_Y}\right).
$$
因此 $e\le6z+10h_0/(\gamma m_Y)$，给 $\delta\ge c e^2\gamma m_Y$。送 $E\uparrow D$ 即成。

## 单方向比较的限制

只保留各自的一维谱与同计数下的磁响应序时，缺口中的磁极点质量不能省略。以下构造是抽象的独立自旋例子，未声称满足完整的 Ising 切线、其它窗或空间阵列假设。

取有理 $\epsilon\downarrow0$，令
$$
  a_Y=1,\quad a_X=1-\epsilon,\qquad
  b_X=\sqrt2/7,\quad b_Y=3b_X,\qquad c=\epsilon^2 .
$$
设
$$
  M_Z(t)=\cos(a_Z t)\cos(b_Z t),\qquad
  J_Z(t)=c\,\frac{\tan(a_Z t)}{a_Z}
               +(1-c)\frac{\tan(b_Z t)}{b_Z},\qquad H_Z=M_Z J_Z .
$$
这些 $M$ 是两份独立公平自旋的特征函数，$H$ 可由正线性组合的自旋插入得到。每场两频率之比无理，故根都简单且与 $H$ 无共同根。$J$ 在上半平面取值于上半平面，$J'(0)=1$。两个频率在 $X$ 均不超过 $Y$，分别给计数序。若总计数相等，各自分量计数必相等，因而 $J_X(t)\le J_Y(t)$。确实同段上 $\tan(a t)/a$ 关于 $a$ 的导数分子为 $at-\sin(at)\cos(at)\ge0$。

在 $t>\pi/(2b_Y)$ 时，$b_Y=3b_X$ 使第二频率的计数至少多一，故同计数只可能出现在此前。此时若第一频率已经过根，必有 $t>\pi/(2a_X)$，而 $t<\pi/(2b_Y)<3\pi/2$。因此第一频率在 $Y$ 的负尾下界为 $-C c/\epsilon$，第二频率贡献至少 $(1-c)t$，故仍有 $J_Y>0$。未过根时当然也为正。由此同计数下的负值比较对任意有限 $D>1$ 都自动满足。甚至在反向用 $Y/9$ 与 $X$ 比较时，前者每个频率至多是后者的三分之一，计数相等只在后者首根之前，反向同样满足。

然而 $\lambda_{1,X}/\lambda_{1,Y}=1-\epsilon\to1$，$Y$ 的第一和第二根保持正比例间隙，第一极点的质量却只有 $8c/\pi^2\to0$。这说明仅从一维两向相位序、严格单根和正的极点质量，不能推出任意形状的统一相对间隙。要排除该现象，仍需用到跨窗或空间比较。
