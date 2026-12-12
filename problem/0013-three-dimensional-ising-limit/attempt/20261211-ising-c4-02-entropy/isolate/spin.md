# 零横动量的一次导数与自旋奇偶

ising-02（t17d），Lacia。沿用[无相位稿 (1)–(4)](phase.md)的三维最近邻单位耦合临界零场无限体积自由态、实际磁切线 $X$、归一及候选输入。再用 t16w [换标架后的反射](../../20261211-conformal-locality/shellflux/shift.md#换回正向适配标架)（`f71d2cad`）。全程只对同一枚 $X$ 作谱运算。

## 结论

令
$$
 \begin{gathered}
    J=MS,\quad B_R=\frac{2J}{M^2+R^2},\qquad
    T_R=\frac{Z_R+Z_{-R}}2,\qquad U_R^t=\frac{R^2}{2}\Lambda^2 T_R,\qquad
    R\ge2,\\
    r=z-y,\qquad c=(y+z)/2,\qquad \eta\in C_c^\infty(I\times J_0),
 \end{gathered}
$$
其中 $S$ 的号按[完整换轴](../balance/vector.md)取，$J_0$ 表远端的有界开区间，$\operatorname{dist}(I,J_0)>0$ 且 $I<J_0$。两个内部负阶向量为
$$
 \begin{aligned}
       b_\eta^c(k)&=\int e^{-ik(Y-c)}
                        \eta(y,z)\zeta_{y,z}(Y)\,dy\,dz\,dY,\\
       u_\eta&=b_\eta^c(0),\qquad d_\eta=i\partial_k b_\eta^c(0).
 \end{aligned}
$$
以 $P_{\rm o}$ 表 $S$ 的奇整数投影，$P_{\rm e}=1-P_{\rm o}$。则
$$
 \boxed{\begin{aligned}
     C_X(\eta)&=-\lim_{R\to\infty}
                   \langle B_R d_{\eta/r},\,U_R^t\rangle\\
         &=\lim_{R\to\infty}\left\langle
             \frac{2 S^2}{R^2+M^2}u_{\eta/r}
                       -B_R P_{\rm o}d_{\eta/r},\, U_R^t\right\rangle .
 \end{aligned}}                                                      \tag{1}
$$
这里 $C_X(\eta)=-\int\bar\eta\,r\int_0^1 P_X(r,w)dw\,dy\,dz$。每个 $R$ 的两项均能配对，没有断言两支在极限中分别收敛。第二行首项的乘子非负，但左右槽不是同一向量。没有消去奇自旋，也没有建立 (1) 的符号。

## 转动导数

暂时仍令 $\zeta_\eta(k)$ 的相位用 $Y$ 不扣 $c$。用[无相位稿](phase.md)的 $c_0(k)$，即 $(Y-y)$ 乘原核的 Fourier 变换。则
$$
        B_R\zeta_\eta(k)
            =\frac{M^2+k^2}{R^2+M^2}
                     \big(\mathscr R(k)c_0(k)-c_0(k)\big).          \tag{2}
$$
确实 $\mathscr R(k)\zeta_\eta(k)=\zeta_\eta(k)$，$\mathscr R'(k)\mathscr R(k)=2iJ/(M^2+k^2)$。求导后乘 $i$ 给 (2)，$y$ 项因本身换轴不变而消掉。先只在有限自旋与正质量紧带内求导，右边按[端点稿 (3)–(4)](../front/mode.md)有
$$
      \|D_R^{-1} B_R\zeta_\eta(k)\|
           \le C(1+k^2/R^2)(R+|k|)^\theta,\qquad
                D_R=(1+M^2/R^2)^{1/2}.
$$
同一推导可用 $k=0$，因在上述紧谱内相位对 $k$ 光滑，短质量端不必单独控制。由右边去掉联合谱截断，得到对偶图上的等式，常数与截断无关。

对任意实光滑紧支 $f$，可据此先对 $k$ 用 $\widehat f(k)$ 作绝对积分，得到
$$
       \left\|D_R^{-1} B_R\int f(Y)\zeta_\eta(Y)\,dY\right\|
                           \le C_f R^\theta .                      \tag{3}
$$
写成内积时 $\widehat f(k)$ 放在第二槽。若 $f$ 是多项式，只须在整个 $[y,z]$ 取同值的固定光滑紧截断即可。因而 $B_R d_{\eta/r}$ 在 (1) 的配对确有意义。

## 极限只读两端

证明对任意上述 $f$，
$$
 \boxed{\quad
   \left\langle B_R\int f(Y)\zeta_\eta(Y)dY,\ U_R^t\right\rangle
       = C_X((f(y)-f(z))\eta)+O(R^{\theta-1/2}).
   \quad}                                                           \tag{4}
$$
先令 $f$ 支撑离 $J_0$ 正距。在无相位稿的 $A_R(0)$ 中取这枚 $f$。在原来 $f(y)=1$ 的情形，[该稿 (1)](phase.md)已经给出了它的极限。若 $f(y)$ 可变，取 $\chi=1$ 于 $\bar I$ 邻域，支离 $J_0$ 正距。将 $f(Y)$ 和 $\chi(Y)f(y)$ 的差用于无相位稿 (4) 的逐带证明。差在 $Y=y$ 为零，故在[单腿稿 (9)](leg.md)宽 $1/R$ 的窗中，差和 $R^{-1}$ 倍的 $Y$ 导数都为 $O(1/R)$。该处图的首槽上盖多一份 $R^{-1}$。$A>R$ 时同样用固定的 $1+A$ 幂支付。于是差配对至多 $C R^{\beta-1}$，小于 (4) 的误差阶。由此 $A_R(0)=C_X(f(y)\eta)+O(R^{\theta-1/2})$ 对各这样的 $f$ 成立。若 $I_*$ 需要扩大，可在支离 $J_0$ 的有界开集上用同一 $\chi$ 分隔。

为只留下 $T_R$，另用 $U_R^-=(R^2/2)\Lambda^2 Z_{-R}$。无相位稿的证明在高频起点取 $-R$、相位 $-\nu$，图界由实结构不变，近端的 $-\ell(1-w)$ 也不变。因此以 $U_R^-$ 代 $U_R$ 的结果相同。取两者平均，输出恰为 $U_R^t$。

现在用 (2)。$A_R(0)$ 中 $B_R$ 以外的项是
$$
        \int \widehat f(k)\left\langle c_0(k),
                     \frac{M^2+k^2}{M^2+R^2} U_R^t\right\rangle
                                                 \frac{dk}{2\pi} .
$$
其上盖为 $C_s R^{s-3/2}$，$\theta<s<1/2$。具体地，$k^2$ 只须换成 $-f''$，$M^2$ 项用 $1-D_R^{-2}$。以 $V_R=U_R^t$ 或 $D_R^{-2} U_R^t$，均有
$$
                   \|D_R\Lambda^2 V_R\|\le C R^{-3/2} .
$$
第一种由单腿稿 (10) 的正长度分片。对第二种用无相位稿 (3)，乘子 $D_R^{-2}$ 的余弦核按 $R|t|$ 指数衰减，由同一有限传播论证，$\Lambda\asymp l/R$ 的 $D_R$ 图上盖为 $C_N\sqrt R\, l^{-N}$，$l\ge1$。在支撑 $\Lambda\le C l/R$ 的片上乘 $\Lambda^2$ 多付 $C(l/R)^2$，梯度费用不超过同阶。$f,f''$ 支离 $J_0$ 有正距，按半圆公式将 $c_0$ 中的 $Y-y$ 换成 $\Lambda^2/(z-Y)$，在 $\mathcal H_*^s$ 配对中即得所称上盖。由 (2) 剩下的恰是 (4) 的左端。

若 $f$ 支离 $I$ 正距，横反射和交换两磁点把 $(y,z)$ 变成 $(-z,-y)$。双磁波协变，$T_R$ 及 $\Lambda^2$ 在横反射下不动，而 $J$ 变号。因此得 $-C_X(f(z)\eta)$。任意 $f$ 可在两类支撑的开覆盖下分解，给出 (4)。

## 偶自旋的消元

以 $f(Y)=-Y$ 在磁窗凸包的同一邻域取值，$\eta$ 换为 $\eta/r$，再以 $f(Y)=1$ 和测试 $c\,\eta/r$ 相加。(4) 左端得到 $-B_R d_{\eta/r}$ 进第一槽，右端为 $C_X(\eta)$。这是 (1) 首行。

横向反射 $\mathfrak r$ 满足
$$
          \mathfrak r u_\eta=u_\eta,\qquad
                  \mathfrak r d_\eta=-d_\eta .
$$
确实在中心坐标，两点为 $-r/2,r/2$，反射后交换，磁点次序由严格类空局域性允许交换。$Y$ 的中心相位改号，故在零动量值与一阶导数符号相反。对 $b_\eta^c$ 用换轴不变性并在零动量求导，
$$
       \mathscr R(0)u_\eta=u_\eta,\qquad
       \mathscr R(0)d_\eta=d_\eta+\frac{2J}{M^2}u_\eta .
$$
先在有限自旋与正质量紧带上解释。$\mathscr R(0)=(-1)^S\mathfrak r$，故 $P_{\rm e} u_\eta=u_\eta$，$P_{\rm e}d_\eta=-J u_\eta/M^2$。乘上 $-B_R$ 后代入第一行，由 (3) 去截断，给 (1) 第二行。这里没有让单个 $M^{-2}$ 在未截带的图上独自作用。

**尚待输入。** (4) 有符号地留在两个端点。不能只用两磁点交换对称性删掉 $d_\eta$ 的全部奇自旋，因为该向量还读了原点处的一次动量导数。也不能以 $S^2\ge0$ 判定异槽内积的符号。

## 也能消掉奇自旋的一次导数

实际上对第一槽还可只用零横动量的值。记
$$
      u_{n,\eta}=\int (Y-c)^n\zeta_{y,z}(Y)\eta(y,z)\,dY\,dy\,dz,
           \qquad u_{0,\eta}=u_\eta,\quad u_{1,\eta}=d_\eta .
$$
半圆式给出 $\kappa u_{n,\eta}=u_{n,r^2\eta/4}-u_{n+2,\eta}$，其中 $\kappa=\Lambda^2$。在负阶图中的意义是先把 $\kappa$ 乘一枚覆盖 $0\le\Lambda\le\sup r$ 的光滑紧截断。该截断后各式在 $k=0$ 仍成立，可先在 $Y$ 乘固定紧窗一，再对 $Y$ 积分，余下 $\kappa$ 的截断乘子保持内部正负阶图。于是有
$$
 \boxed{\qquad
     C_X(\eta)=\lim_{R\to\infty}
          \left\langle
             2\frac{S^2}{R^2+M^2}u_{\eta/r}
              -\frac{M^2}{R^2+M^2}\,P_{\rm o}\kappa u_{\eta/r},
                         U_R^t\right\rangle .
       \qquad}                                                       \tag{5}
$$
注意 $P_{\rm o}$ 只消灭 $u_{\eta/r}$，不一定消灭 $\kappa u_{\eta/r}$。

确实，对有限自旋与正质量紧带，横反射与换轴给
$$
 b_\eta^c(k)=(-1)^S\exp(2i S\arctan(k/M)) b_\eta^c(-k)
$$
于 $k$ 的零邻域。在奇自旋上比较 $k^2$ 项，由 $P_{\rm o}u_\eta=0$ 得
$$
       P_{\rm o} u_{2,\eta}
              =-2 (J/M^2)P_{\rm o}d_\eta .
$$
前述半圆式给 $P_{\rm o}\kappa u_\eta=2(J/M^2)P_{\rm o}d_\eta$。乘 $M^2/(R^2+M^2)$，按 (3) 去截断，代入 (1) 即得 (5)。这里 $P_{\rm o}\kappa u_\eta$ 也可直接通过 $-P_{\rm o}u_{2,\eta}$ 定义，不需要 $M^{-2}$ 的零端图界。
