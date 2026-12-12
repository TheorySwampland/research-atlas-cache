# 一次转动检测压力中的非零自旋

ising-10，Lacia。与 02 讨论后写成单磁预解波的一条公式。采用 02 [任意横窗 (1)](../../20261211-ising-c4-02-entropy/pencil/profile.md)（版本 04ba763c）、[磁压力 (1)–(3)](../../20261211-ising-c4-02-entropy/front/variance.md)、[平顶近似 (3)–(4)](../../20261211-ising-c4-02-entropy/circle/kink.md)，07 [内部双对易子 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/internal.md)、[乘法 (1)、(5)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)，t16w [奇扇区接口 (4) 后](../../20261211-conformal-locality/midpoint/direction.md)、[移槽 (1)、(3)](../../20261211-conformal-locality/marginal/rotation.md)和相应候选上游。特别保留共同测试图核在每枚实际切线的奇扇区版本。形式相近的偶扇区调和波见 08 [圆周微分 (1)](../../20261211-ising-c4-08-even-spectrum/rotation/radius.md)。此页及[临界尾](cubic.md)不要求无穷远源的历史上界或调和初值。

## 已知磁方向与可见的偏离

在题定模型任一实际切线 $X$，沿用[交叉型 (3) 前](radial.md)的记号。固定 $z>0$，$H=M^2,\ L=H+z,\ u=\kappa=\mu(x^2)=\Lambda^2,\ U=I[(m^2+z)^{-1}]$。写 $\mathcal J=MS$，$S$ 为有号静止自旋，$P_0=\mathbf1_{S=0}$，$P_{\ne0}=1-P_0$。这里无零质量部分且 $\mathcal J U=0$，不预设 $\mathcal J uU=0$。用 $G_g=\mu(g)$ 表居中位置读数。对实光滑紧支 $g$，定义
$$
 \begin{aligned}
  B_g&=\mu(x^2 g'-2x g)+u\,\mu(g'),\\
  Y_g&=L^{-1/2}\mathcal J G_g U .
 \end{aligned}
$$
$\mu$ 为概率的乘法表示，$\mu(x)=0$。$Y_g$ 是普通向量，且 $P_0Y_g=0$。对半轴上实光滑 $f$，其导数紧支，或 $f(t)=t$，有
$$
 \boxed{\qquad
       \langle U,f'(u) B_g U\rangle
           =2\Re\langle L^{1/2} f(u) U,Y_g\rangle .
       \qquad}                                                      \tag{1}
$$
其中 $x$ 是内部有号位置，$u$ 是长度平方。尤其 $f(t)=t$，因 $T=L^{1/2}uU/4$，$W=T+(2HL^{-1}-\delta)\xi$，$\xi=L^{-1/2}U$，有
$$
 \boxed{\begin{aligned}
        \langle U,B_g U\rangle
            &=8\Re\langle T,Y_g\rangle=8\Re\langle W,Y_g\rangle,\\
  \sup_{g:\,Y_g\ne0}\frac{|\langle U,B_g U\rangle|^2}{64\|Y_g\|^2}
            &\le\|P_{\ne0} T\|^2=\|P_{\ne0} W\|^2
                                       \le N\min(A,E).
 \end{aligned}}                                                     \tag{2}
$$
上确界空时取零。这给同一项在压力和迹余项中的价。特别 $N\partial A=\langle T,W\rangle$ 取实部后有
$$
 \boxed{\quad
      N\partial A
       =\|P_{\ne0}T\|^2+\Re\langle P_0 T,P_0 W\rangle .
       \quad}                                                       \tag{3}
$$
前一项由 (2) 从下方观测。由 02 [原格回归](../../20261211-ising-c4-02-entropy/front/balance.md)，若 C 失败，$z=1$ 时在其不变 Radon 测度下，两项分别除以 $N$ 后可积，积分互为相反数。理由是前一项至多 $NE$，$N$ 有共同正上下盖，$\partial A$ 可积且积分零是[交叉型 (5) 后](radial.md)的结论。未知零自旋项的反向下盖。只测出非零自旋不能推出原题矛盾。

## 如何在极限以前移槽

令 $D=(1+H)^{1/2}$，$\mathcal V=\operatorname{Dom}D$，$\mathcal D=\mathcal V\cap\operatorname{Dom}(D^{-1}\mathcal J)$。由 02 任意横窗 (1) 的完整证明，$G_g U\in\mathcal D$。**勘误**　接受 08 指出、02 已确认的质量权问题。原高通捷径中 $|j|D^{-2}$ 乘 $D$ 只给 $|j|D^{-1}$，故只直接给 $D^{-2}\mathcal J$。撤回该捷径，不引用 t16w 移槽稿 (2)。本页用的紧支光滑 $g$ 属于 02 完整证明的 Schwartz 类，单频余弦仅在 (6) 已识别概率之后积分。常数剖面同样允许。对任何固定光滑有界 $p$ 在无穷远为常数，$R=G_p$。由 07 乘法及 t16w 移槽稿 (3)，
$$
   \langle U,[f(R),[\mathcal J,G_g]]U\rangle
      =\left\langle U,f'(R)
        \big[\mu(xp'g'-(pg)')+G_{p'}G_g+G_{g'}R\big]U\right\rangle .
                                                                    \tag{4}
$$
先在谱盒上作光滑函数演算。两枚原始乘子作用在 $U$ 上均在 $\mathcal D$，所引乘法式正是先固定一端的共同测试、移回自旋后再作 $\mathcal V,\mathcal V^*$ 配对；因而无须假定任意乘子保持整份 $\mathcal D$。左边恰为 $2\Re\langle L^{1/2}f(R)U,Y_g\rangle$，因 $\mathcal J U=0$。

取实光滑紧支 $p_n(x)=x^2\chi(x/n)$，其中 $\chi$ 在零附近为一，$0\le\chi\le1$。则 $0\le R_n\le u,\ |p_n'|\le C|x|$。由共同谱上的二阶矩及质心零，$G_{p_n'}\to0$ 逐谱点成立。因此右端方括号趋于 $B_g$，模由 $C_g(1+u)$ 控制。$R_n U\to uU$ 于 $\mathcal V$，确实 02 磁压力稿 (2) 对 $p_n-p_l$ 给出
$$
       \|L^{1/2}(R_n-R_l)U\|^2
          \le \langle U,\mu((p_n'-p_l')^2)U\rangle\to0.
$$
同样 $f(R_n)U\to f(u)U$ 于 $\mathcal V$。减去固定常数 $f(0)$ 后，同一证明只须将上行的导数差换成 $f'(R_n)p_n'-f'(R_l)p_l'$，由质量双对易子链式及零长度点源的消项成立，支配函数仍为 $C_f|x|^2$。点源消项可把 $f(R_n)-f(0)$ 写作 $R_n$ 乘一份固定的光滑乘子，$R_n\Phi=0$。这就得到 (1)。特别在去掉 $n$ 前已将自旋放到 $G_g U$ 槽，未给 $D^{-1}\mathcal J R_n U$ 任何共同上盖。

## 条件角分布

若对这一枚 $U$ 和所有导数紧支的上述 $f$ 有
$$
                        P_0 f(u) U=f(u)U ,
                                                                    \tag{5}
$$
则在 $U$ 的有限谱测度下，对几乎每个 $u>0$，
$$
 \boxed{\qquad
     \mathbb E_{U}[\mu(dx)\mid u]
                 =\frac{2u^{3/2}}{\pi(x^2+u)^2}\,dx .
        \qquad}                                                     \tag{6}
$$
这里测的是先取一枚位置的条件平均，未给出整份随机概率的条件律。按 (1)，$f'$ 可为任意正半轴紧支光滑窗。对 $g$ 先取可数稠密表，再按局部 $C^1$ 连续性得到条件测度 $\sigma_u$ 上
$$
          \int[(x^2+u)g'(x)-2xg(x)]d\sigma_u(x)=0 .
$$
于是 $(x^2+u)^2\sigma_u$ 的分布导数为零，概率归一给 (6)。零长度由 t16w [排除](../../20261211-conformal-locality/midpoint/exclude.md)。特别在单磁空间约化真长度的附加情形下，对预解列的实线性组合亦可作同一计算，极化和稠密性给
$$
          I^*\mu(\cos(qx))I
          =I^*[(1+|q|\Lambda)e^{-|q|\Lambda}] I .
                                                                    \tag{7}
$$
此处余弦积分可对 $(x^2+u)^{-1}$ 的 Fourier 积分按 $u$ 微分得到。磁预解列的稠密性由 Stieltjes 变换唯一性，或在固定正参数用差商取全部高阶幂后以 $1/(1+m^2)$ 作多项式逼近。实极化先在楔反酉固定的实空间做，余弦及长度乘子保持该结构。

若只给 $P_0 uU=uU$，尚不能从这一页推出 (5)。把 $f'$ 直接换成任意窗会漏掉右边随窗变化的配对。下一页说明只用这一枚线性窗已能给出[临界三次尾及余量](cubic.md)。
