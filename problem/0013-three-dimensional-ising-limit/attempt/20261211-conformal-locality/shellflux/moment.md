# 静止转动与一枚位置读数

固定一枚实际切线。采用[一般剖面的推进 (1)](widen.md)、[同频应力波 (1)–(7)](packet.md)、[虚推进传播 (1)–(8)](imaginary.md)、[高端的局部化 (3)–(5)](../light/remove.md)、07 的[两个横窗各自仿射的法向导数 (1)–(4)](../../20261211-ising-c4-07-radial-comparison/wave/affine.md)和 t16x 的[各自仿射式 (1)–(8)](../../20261211-ising-kac-fold/mirror/tilt.md)为候选输入。本文把两份法向导数和一次反向零旋转合并。最终式只保留一枚位置读数。

## 记号与结论

$Y=i\partial_k$，$J$ 为[虚推进稿 (3)](imaginary.md#转动是真实局域微分)的静止转动，$L=M^2+k^2$，$Z_k=J_t[M^2/L]+J_w[kM/L]$。$\zeta_\eta$ 表两磁点的光面截面。取有正距的横窗 $I_1<I_2$、实光滑测试 $\eta$ 紧支其中的乘积。记两端点为 $y_1,y_2$。$g$ 光滑实紧支，在两横窗的邻域各自仿射。置
$$
 \begin{split}
     d_g&=\frac{g(y_2)-g(y_1)}{y_2-y_1},\qquad c_i=g'(y_i),\\
     Q_g\eta&=\sum_{i=1}^2
                 \left(\zeta_{y_i(c_i-d_g)\partial_i\eta}
                              -Y\zeta_{(c_i-d_g)\partial_i\eta}\right),\\
     R_g&=G_g-g(Y).
 \end{split}
$$
这里 $\partial_i$ 只作用于 $\eta$。内积对第二槽线性。取 $\varphi\in C_c^\infty(\mathbb R)$，支撑与两个横窗有正距，$\widehat\varphi(k)=\int e^{-ikY}\varphi(Y)\,dY$。令
$$
      \psi_e=\widehat\varphi(k)H(e^2 L) Z_k,\qquad e>0
$$
其中 $H$ 如[同频稿 (1)](packet.md)，在零点全阶平坦于一。记 $\psi=\widehat\varphi(k) Z_k$，单独的 $\psi$ 不要求属于二次空间。则
$$
 \begin{gathered}
          R_g\psi=\lim_{e\downarrow0}R_g\psi_e,\qquad
          R_g J\psi=\lim_{e\downarrow0}R_gJ\psi_e
                         \quad\text{于 }\mathcal H_*,\\
          \langle\psi,Q_g\eta\rangle
                   =\lim_{e\downarrow0}\langle\psi_e,Q_g\eta\rangle
 \end{gathered}                                                       \tag{1}
$$
均有定义。对 $q(b)=q_d(\log b-x_0)$ 取[同频稿](packet.md)的归一 Gaussian。存在有限 $j_*$ 和 $\gamma>0$，若 $\int Y^j\varphi(Y)\,dY=0$ 对 $0\le j\le j_*$ 成立，则
$$
 \boxed{\begin{split}
     \int_0^\infty q(b)\Big(
          \langle R_g\psi,e^{-\epsilon L/(2b)}J\zeta_\eta\rangle
           -\langle R_g J\psi,e^{-\epsilon L/(2b)}\zeta_\eta\rangle
                         \Big)\frac{db}b
           =\langle\psi,Q_g\eta\rangle+O(\epsilon^\gamma).
 \end{split}}                                                         \tag{2}
$$
在任一 $e>0$ 截断下，括号为 $\langle[J,G_g]\psi_e,e^{-\epsilon L/(2b)}\zeta_\eta\rangle$，因为 $J$ 与 $g(Y)$ 对易。故这给出了撤掉同频波上下两端截断后的弱交换子意义。这里没有对一般 $\psi$ 定义 $JG_g\psi$ 的算子域。

## 两份法向导数

先用
$$
               v=\psi_e(1-H(L/\tau)),\qquad 0<e,\tau\le1.
$$
记 $E_b=e^{-\epsilon L/(2b)}$，$[\,\cdot\,]$ 为按 $q(b)db/b$ 取平均。07 [仿射稿 (1)、(4)](../../20261211-ising-c4-07-radial-comparison/wave/affine.md#应力同频读数)给
$$
     \left[\left\langle\tfrac12[L,G_g]v,E_b\zeta_\eta\right\rangle\right]
                =\left\langle v,\sum_i c_i\zeta_{\partial_i\eta}\right\rangle
                        +O((e\tau)^{-m}\epsilon^{\gamma_0}).
                                                                    \tag{3}
$$
这里以及下文 $m$ 可取为足够大的固定指数。该式也适于 $l(y)=yg(y)-2\int_{-\infty}^y g(x)\,dx$，因为 $l'(y_i)=y_i c_i-g(y_i)$ 在各横窗上为常数，且 $l'$ 紧支。只须使用该稿的单纤维版本，亦可用 t16x [法向平均 (1)](../../20261211-ising-kac-fold/mirror/tilt.md)按[反向旋转 (5) 后](turn.md#从法向卷积到热截断)的 Gevrey 分割转成热截断。

式 (3) 还适用于 $Yv$ 取代 $v$。具体在应力波构造的 $q(b)v$ 上，先除以 $b$ 再作用 $G=bY$ 即可。除以 $b$ 只改变对数 Gaussian 的中心和常数，且[应力波 (7)](packet.md#读出剪切波)之前的半平面构造允许任何固定的 $b^{-1}$ 次幂。对 $G$，把无穷小群微分移入推进卷积。穿过推进 $U(t)$ 只多出 $e^{-t}$，因为 $U(t)G U(-t)=e^t G$。$e^{-t}q_{c_0}(t)$ 仍为平移的 Gaussian 乘常数，或将固定的推进平移先作用于原应力窗。应力上的 $G$ 是一次坐标微分及固定张量旋转，故所得 Schwartz 窗仍支在闭楔，有限半范数只多固定的 $(e\tau)^{-1}$ 幂。这个论证只用无穷小微分，未声明有限的该零旋转保持楔。

## 从局部推进中分出转动

由 $[L,Y]=-2i k$，按[一般剖面 (1)](widen.md)及[反向旋转 (9)](turn.md#内部表达)，应使用如下次序，
$$
       D_g^0=[J,G_g]+\tfrac12[L,G_g]Y
                      -\tfrac12[L,G_l]+i k G_g .                    \tag{4}
$$
末项的 $k$ 在 $G_g$ 左边。各项按热波弱配对。对第一项以外的三项，前两项用 (3)。对最后一项，横向共同平移给
$$
                    k\zeta_\eta=-i\zeta_{(\partial_1+\partial_2)\eta}.
$$
$k$ 与热截断对易，所以
$$
        \langle i kG_g v,E_b\zeta_\eta\rangle
                =-\langle v,G_g E_b\zeta_{(\partial_1+\partial_2)\eta}\rangle.
$$
把右边 $E_b$ 换成一的误差在平均后为 $O((e\tau)^{-m}\epsilon^{(1-s)/2})$，用 $\mathcal H_*^{1}$ 和 $\mathcal H_*^{-s}$ 即可，$2\beta-1<s<1/2$。代入[剖面插值 (2)](profile.md)，$G_g$ 在这份双磁波上读为 $A_g=g(y_i)+(Y-y_i)d_g$，约定端点系数乘在已经微分的测试上。于是
$$
 \begin{aligned}
      [\langle[J,G_g]v,E_b\zeta_\eta\rangle]
            &=\langle v,Q_g\eta\rangle
                          +O((e\tau)^{-m}\epsilon^{\gamma_1}),\\
       -Y c_i +l'(y_i)+A_g&=(y_i-Y)(c_i-d_g).
 \end{aligned}                                                       \tag{5}
$$
这里 $\gamma_1>0$。若 $g$ 在两端附近是同一个仿射函数，右边的 $Q_g$ 为零，与 $J$ 同 $Y$ 对易相符。

## 高频时的长度支撑

写 $\Xi_e=\psi_e-\psi_{e/2}$，$0<e\le1$。以下常数对将 $1/2$ 换为 $[1/2,1]$ 内任意数一致。则有
$$
 \begin{array}{lll}
    \|\Xi_e\|\le C e^{-1/2},&
    \|J\Xi_e\|\le C e^{-3/2},&
    \|\Xi_e\|_{\mathcal H_*^1}\le C e^{-3/2},\\
    \|\Lambda^2\Xi_e\|\le C e^{3/2},&
    \|\Lambda^2 J\Xi_e\|\le C e^{1/2}.&
 \end{array}                                                        \tag{6}
$$
两份波 $\Xi_e,J\Xi_e$ 在 $\Lambda>\lambda_0$ 或 $\operatorname{dist}(Y,\operatorname{supp}\varphi)>d_0$ 都有 $O_n(e^n)$ 的普通范数尾，$\lambda_0,d_0>0$ 固定。

核对 (6)。依照[局部化 (3)–(4)](../light/remove.md#局部化)，置 $F(u,m)=(H(u^2+m^2)-H((u^2+m^2)/4))/(u^2+m^2)$。这是偶的 Schwartz 函数，$\Xi_e$ 两行分别为 $m^2 F,um F$ 乘 $\widehat\varphi(k)$，$u=ek,\ m=eM$。按[真实偏振方向](../../20261211-ising-c4-07-radial-comparison/wave/product.md)，$J J_t=-2i M J_w,\ J J_w=2i M J_t$。故 $J\Xi_e$ 两行为 $2i e^{-1} um^2 F,-2i e^{-1}m^3 F$ 乘同一横窗。整体旋转方向反号也不影响上盖。两次都是 $t$ 行关于 $m$ 偶且有 $m^2$ 因子，$w$ 行为奇。于是横向和正长度尾仍可按同一局部化计算。更精确地，在 $m$ 的一维 Fourier 原像中按 $|x|\le1$ 及 $|x|\asymp2^j$ 分段。$t$ 行先取出 $m^2$，每段变换回来再乘 $m^2$，保持适用的三半阶支撑。由 07 [单纤维谱支撑](../../20261211-ising-c4-07-radial-comparison/orbit/fiber.md)，第 $j$ 段支在 $\Lambda\le C e\,2^j$，两波的二次范数分别至多 $C_N2^{-jN}e^{-1/2}, C_N2^{-jN}e^{-3/2}$。这里只用真实质量累积上盖，横动量的平方积分有 $\widehat\varphi$ 支付。乘 $\Lambda^2$ 后逐段求和即得 (6)。

因为 $|R_g|\le C_g\Lambda^2$，(6) 得
$$
             \|R_g\Xi_e\|\le C e^{3/2},\qquad
             \|R_g J\Xi_e\|\le C e^{1/2}.                            \tag{7}
$$
两份新波也保留相同的任意幂尾，因 $R_g$ 有界且同 $Y,\Lambda$ 对易。这就证明了 (1) 的两份普通极限。

在 $Y$ 和 $\Lambda$ 上取光滑实乘子 $P$，支在 $\operatorname{supp}\varphi$ 的稍大邻域与小正长度带的乘积，在其稍小的同类区域等于一，包含 $\Lambda=0$。两邻域都可取成与两横窗间隔正。由[半圆支撑](../midpoint/arc.md)及[离带热传播](../light/remove.md#双磁波的离带热传播)，可使 $P Q_g\eta=0$。这里 $Y\zeta$ 也可先用[端点读数 (1)](profile.md)取有限个有界乘子。$P$ 在 $\mathcal H_*^{\pm1}$ 上有界。由 (6) 后的普通尾及 $\mathcal H_*^1$ 多项式上盖插值，
$$
                 |\langle\Xi_e,Q_g\eta\rangle|
                                  \le C_n e^n  .
$$
这证明 (1) 的余项。以上各差在任意一个二幂段都适用，因而得到的是完整极限。

## 热波与高端同时去除

由[虚推进 (2)](imaginary.md)，在上述 $P$ 支撑中
$$
            \|P e^{-tL}J\zeta_\eta\|+\|P e^{-tL}\zeta_\eta\|
                                     \le C_n t^n,\qquad 0<t\le1.
$$
在整空间有 $C t^{-(2+s)/2}$ 的上盖，$t\ge1$ 时只用常数即可。将 (7) 及任意幂尾分别用于两区，得
$$
  \begin{split}
     &|\langle R_g\Xi_e,e^{-tL}J\zeta_\eta\rangle|
          +|\langle R_g J\Xi_e,e^{-tL}\zeta_\eta\rangle|\\
     &\hspace{20mm}
          \le C_n\left(e^n(1+t^{-2})+ e^{1/2}t^n\right).
  \end{split}                                                        \tag{8}
$$
用 $t=\epsilon/(2b)$，按 $q(b)db/b$ 积分，两个方向任意幂矩均有限。从 $e$ 沿二幂求和到零，(8) 给完全相同的上盖，其中 $t$ 换成 $\epsilon$。故 (5) 中撤去高端截断只须保证 $e$ 是 $\epsilon$ 的某个固定正幂。特别，不能在这里把 $\langle G_g L\psi_e,E_b\zeta\rangle$ 当成自动有极限的量；在 (4)–(5) 先使用法向导数将这些项整体消去。

## 低端与消矩

在 (5) 中将 $v$ 换回 $\psi_e$。若 $\widehat\varphi(k)$ 在 $k=0$ 消至 $j_*$ 阶，则
$$
       \|\psi_e H(L/\tau)\|+\|J\psi_e H(L/\tau)\|
                    \le C_{j_*}\tau^{(j_*+2)/2},
                  \qquad 0<e,\tau\le1 ,
$$
其中 $J$ 对 $L$ 强交换。用 $|\widehat\varphi(k)|\le C |k|^{j_*+1}$，$dk\,d\rho_j(M)$ 的联合带上盖和 $H$ 的迅降即可，带固定阶正质量图也有同一上盖。故按 (5) 第一项展开估计，下端误差至多 $C\epsilon^{-2}\tau^{(j_*+2)/2}$；右槽 $Q_g\eta$ 的误差无 $\epsilon$ 损失。先定 $\kappa>0$ 使 $2m\kappa<\gamma_1/2$，取 $e=\tau=\epsilon^\kappa$，再取 $n,j_*$ 足够大。代入 (5)、(8) 得 (2)。
