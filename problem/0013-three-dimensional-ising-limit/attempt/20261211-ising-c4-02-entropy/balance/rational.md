# 每枚切线上的两个有理极点

ising-c4-02，Lacia。条件稿。采用[有限窗色散](dispersion.md)、[单纤维接触](zero.md)、ising-c4-07 的[逐侧有理式](../../20261211-ising-c4-07-radial-comparison/global/contact.md)和[主端和式](../sum.md)。本页不要求单条切线伸缩协变。用 $D_X$ 表剪切质量测度 $\rho_{2,X}$，与[单纤维稿](fiber.md)带半径参数的尾函数 $D_X(R)$ 区分。对函数的积分写 $D_X[f]$。

## 单纤维有理式

有一份实的局部平方可积函数 $u_X(M)$，按真实质量测度 $D_X$ 计，使[零动量稿 (4)–(5)](zero.md)的接触项等于
$$
          C_X(r,M)=-\frac{r}{r+iM}-u_X(M)\frac{r}{r-iM}
                          \qquad(r\ne0).                           \tag{1}
$$
记 $dU_X=u_X\,dD_X$。则
$$
 \begin{split}
 \int_0^L(1+|u_X|^2)dD_X&\le C L,\qquad
    |U_X|([0,L])\le C L,\\
      U_{\sigma_{\log a} X}&=a(M\mapsto aM)_* U_X.                 \tag{2}
 \end{split}
$$
(1) 的第一项系数为一，因为 $J_{t,X}$、$J_{w,X}$ 从 $L^2(dD_X)$ 等距进入内部空间。

**证明。** 先取[有限窗色散稿](dispersion.md)中任意平滑非负权 $\omega$。该稿的跳跃减项先在每侧独立进行，在清相位分母前给出 ising-c4-07 [有理稿 (2)](../../20261211-ising-c4-07-radial-comparison/global/contact.md)的逐侧多项式。这一步只需每个正质量紧带的多项式次数有限，允许依赖所选权。把该稿的常数 $D$ 换成[有限窗 (3)](ward.md)的有界函数 $w_{2,I}(M)$。每个输出质量紧带上 $J_{t,I}^*J_{t,I}=J_{w,I}^*J_{w,I}=w_{2,I}$，两个标号正交。故该稿 (3)–(4) 的多项式消去和代入原样成立，接触式在 $dM$ 的紧带二次范数中仍有零点 $o(1)$ 和大 $r$ 的 $O(|r|^{1/2})$ 上盖。前者由[零动量稿](zero.md)中 $C$ 的定义先在固定非零参数上取连续极限，后者由该稿 (2)、(5)。得到
$$
      C_I(r,M)=-w_{2,I}(M)\frac r{r+iM}
                       -u_I(M)\frac r{r-iM}.
$$
这里只取出第二个局部平方可积系数，没有把它当作常数。

现取两个非零有理 $r,s$，用两次上式解出 $u_I$ 相等。各项对固定正质量紧支测试配对，按[有限窗色散稿最后一节](dispersion.md)，都是以 $\omega(t)dt$ 积分的真实单纤维配对。因此弱等式对 $dt$ 几乎处处同时成立。可数稠密测试、质量紧片穷尽和 $r,s$ 连续性给出同一满测集上的单纤维 (1)。用单纤维单位换元搬回原 $X$。具体地 $Y=\sigma_{\log a}X$ 时 $C_Y(r,aM)=C_X(r/a,M)$，由[零动量稿 (5)](zero.md)与质量压缩的换元直接核对，故 $u_Y(aM)=u_X(M)$。实性由楔实结构和横反射给 $\overline{C_X(r,M)}=C_X(-r,M)$。可测性可用 (1) 在 $r=1$ 的式子取正紧质量带的配对，按可测谱演算实现。

最后在带 $L\le M\le2L$ 取 $r=L$，由[零动量稿 (2)、(5)](zero.md)估计 $C_X(L,\cdot)$ 的范数。两部分分别至多 $C L^2 L^{-3/2}$ 与 $C L^{1/2}$。在该带上 $|r/(r-iM)|$ 有固定正下界。故 $\int_L^{2L}|u_X|^2 dD_X\le C L$，向下按二幂求和，再用 Cauchy，即得 (2)。

## 变质量的和式

以下在固定 $X$ 上省下标，沿用主端和式的 $N=\nu(1)Z,\ Y=\kappa Z_1$。记
$$
    F_{s,a}(M)=\Re\frac{a}{(a+iM)(s+iM)^2},\qquad F_{s,0}=0,
                      \qquad s\ne0 .
$$
令 $s=q+r$，则 $sqr\ne0$ 时
$$
 \boxed{\quad
      4s\Re\langle v'_s,\nu(r) Z_q\rangle
         =r^2\big\{D[F_{s,-q}-F_{s,r}]
                        +U[F_{s,q}-F_{s,-r}]\big\}.
 \quad}                                                            \tag{3}
$$
这里撇号只对实参数求导，各 $D,U$ 为测度。证明将[单纤维自旋二接触 (4)](zero.md)除以 $(s+iM)^2$，取实部后按 $dD$ 积分。[主端和式 (2)](../sum.md)的代数完全相同，常项用单纤维的 $Z$ 输出标量式相消，剩下的有理因子给 $-4s v'_s$，右侧用 (1)。说明常项取极限的方式。若 $T=\nu(r)Z_q$ 或 $T=\kappa Z_q$，先以实的偶窗变换 $H_0(\epsilon M)$ 作截断。$J_t H_0(\epsilon M)$ 在 $\Lambda>C\epsilon$ 的部分正好等于 $Z$，总范数至多 $C\epsilon^{-1/2}$。$T$ 乘到 $0<\Lambda\le C\epsilon$ 的部分至多 $C_{q,r}\epsilon^{3/2}$，且零谱为零。故常项按 $Z$ 读出，$\ell$ 标签同理用 $-2Z$。有衰减的系数由 (2) 和 Cauchy 传递。其他实性、偏振相位和比例展开都仅涉及单纤维反射。

## 两个局部实量

令
$$
    f_0(M)=\frac1{2(1+M^2)},\qquad
    f_1(M)=(M f_0(M))'=\frac{1-M^2}{2(1+M^2)^2},
                \qquad a(X)=D_X[f_0],\quad c(X)=U_X[f_0].
$$
点号表示对 $X\mapsto\sigma_tX$ 在 $t=0$ 求导。按 (2)，$\dot a=D_X[f_1]$，$\dot c=U_X[f_1]$。则
$$
 \boxed{\begin{aligned}
         \|\Lambda Z_1\|^2&=a+\dot c,\\
            2\Re\langle Z_1,N\rangle&=-\dot a-c,\\
            4\Re\langle v'_1,N\rangle&=-(1+\partial_t)(\dot a+c).
 \end{aligned}}                                                     \tag{4}
$$
第一式对一般切线给出真实的有限剪切主项及伸缩差的精确分解。

**证明。** 在 (3) 除以 $r^2$ 送 $r\to0$，固定 $q>0$。强极限按[零动量稿 (2)](zero.md)，得到
$$
       2q\Re\langle v'_q,\kappa Z_q\rangle
                        =D[F_{q,-q}]+U[F_{q,q}].
$$
其中
$$
      F_{q,-q}=\frac{q^2}{(q^2+M^2)^2},\qquad
      F_{q,q}=\frac{q^2(q^2-3M^2)}{(q^2+M^2)^3}.
$$
左端为 $-q\partial_q\|\Lambda Z_q\|^2$。事实上 $Z_q$ 的各正谱段导数为 $-v'_q$，在 $q$ 的正紧区间内，[零动量稿 (3)](zero.md)可逐参数微分。其 $\Pi_R$ 下的一阶导数在 $R\ge1$ 有带多项式的指数上盖，在 $R<1$ 用 $v'_q$ 的全空间范数。故 $\Lambda Z_q$ 可强微分。$q\to\infty$ 时 $\|\Lambda Z_q\|\to0$。于是
$$
       \|\Lambda Z_1\|^2
           =\int_1^\infty \big\{D[F_{q,-q}]+U[F_{q,q}]\big\}\frac{dq}q
           =D[f_0]+U[f_1].
$$
换序由 (2) 和 $|F_{q,q}|\le3F_{q,-q}$ 给出。

将 [零动量稿 (5)](zero.md) 的 $C(1)$ 除以 $1+M^2$ 取实部再按 $dD$ 积分。用 $f_d=(1+M^2)^{-2}=f_0+f_1$，同[主端和式 (1)](../sum.md)得
$$
       \tfrac12\Re\langle 2v_1-Z,Y\rangle
                     -\Re\langle2v_1-Z,N\rangle
                            =-(D+U)[f_d].
$$
标量接触给 $\langle Z,Y\rangle=2\langle Z,N\rangle$，且 $\langle Z_1,Y\rangle=\|\Lambda Z_1\|^2$。故 $2\Re\langle Z_1,N\rangle=\|\Lambda Z_1\|^2-(D+U)[f_d]=-D[f_1]-U[f_0]$。最后在 (3) 取 $r=1$、$q\to0$，得
$$
       4\Re\langle v'_1,N\rangle=-D[(M f_d)']-U[f_d].
$$
由上述轨道微分公式即得 (4) 末行。

## 固定点上的连续性

$D_X$ 在 $K$ 中模糊连续，按[应力谱连续性](../../20261211-ising-c4-08-even-spectrum/average.md)及其两端增长界。若 $X_i\to X_*\in F$，则
$$
                D_{X_*}=D_*\,dM,\qquad U_{X_i}\ \longrightarrow\ 0
                        \quad\text{模糊收敛}.                       \tag{5}
$$
后一条也包含 $U_{X_*}=0$。证明如下。由[单纤维式 (1)](zero.md)，任意固定 $R$ 有 $\|\Pi_R Z_{X_i}\|\to0$，因为 $\rho_{\ell,X_i}\to0$ 且两端可按该式的正弦比及质量增长界截断。因此 (2) 型统一幂上盖和分段支配收敛给 $\|N_{X_i}\|\to0$，也给 $\langle Z_{X_i},N_{X_i}\rangle\to0$。同样 $\Re\langle Z_{1,X_i},N_{X_i}\rangle\to0$。$D_{X_*}$ 的 Lebesgue 常数密度由固定点换元给出，故 $D_{X_i}[f_1]\to0$。由 (4) 第二行得 $U_{X_i}[f_0]\to0$。

对任意固定倍率作同一推导。由 (2) 保证各模糊极限可测且 $f_0$ 及其固定倍率测试的尾部一致小，因此任一模糊极限 $U_*$ 满足 $\int(s+M^2)^{-1}dU_*(M)=0$ 对所有 $s>0$。写成两次 Laplace 变换，唯一性即得 $U_*=0$。这里指数积分和先后交换可由 $|U_*|([0,L])\le C L$ 直接验证。由此 (5) 得证。此处不需要假定所有局域模算子随切线律强连续。
