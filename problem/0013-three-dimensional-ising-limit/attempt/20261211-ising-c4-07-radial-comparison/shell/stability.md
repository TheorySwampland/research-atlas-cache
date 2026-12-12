# 熵导数的统一稳定性及迹检验

本页采用 t16x [精确位置换位 (1)–(2)](../../20261211-ising-kac-fold/mirror/jump.md)、t17f [嵌套筛选及联合入域 (1)](../../20261211-ising-c4-05/evolution/domain.md)或 t16x [联合入域 (1)–(9)](../../20261211-ising-kac-fold/mirror/domain.md)，接本目录[传递 (1)](transfer.md)、[两项耗散 (1)](entropy.md)。另用 t15g [局部正负矩](../../20261211-ising-c4-03-even-channel/mass.md)和[商微分 (1)、(6)](../../20261211-ising-c4-03-even-channel/regular.md)。以上沿用各工作稿候选输入，没有以尺度律为前提。相较于[不需入域的等号](strict.md)，这里利用了两项耗散的完整公式。

## 一枚固定位置的检验

按轴距一规范，取实际切线 $X$，固定正高度非负非零光滑磁窗 $H$，参考梯度 $D u_H=1$，对应随机能量测度 $M=M^H$。令 $F$ 是支撑在一个固定正高度紧集内的任意实读数，$\|F\|_\infty\le1$。以 $u_F$ 为真实面预测，$b=b_F=D u_F$。置
$$
 \begin{aligned}
   \mathcal I_H(F)
     &= E\iint |D_z b(y)|^2 M(dy)M(dz)
          + E\iint k(y,z)|b(y)-b(z)|^2 M(dy)M(dz)\\
     &=\|A u_F\|_2^2-E\int b(y)^2 D_y A u_H\,M(dy).
 \end{aligned}                                                       \tag{1}
$$
前式恰是移动切面时在上下参考均为 $H$ 处的二次熵导数，取 $\Phi(x)=x^2/2$，不除以参考总量。后一式由[标记算子](transfer.md)给出。常数可对全部切线及给定范围的 $F$ 一致。

**结论。** 有 $C<\infty,\theta>0$，使某个 $|a|\le C$ 满足
$$
 \boxed{\quad
       \|u_F-E F-a u_H\|_2^2+\|b-a\|_{L^2(\pi_X M)}^2
                       \le C\,\mathcal I_H(F)^\theta .
        \quad}                                                     \tag{2}
$$
$F$ 为全翻号偶时可取 $a=0$。选用其它固定上下正窗、对固定正区间上二阶导数有正下界的凸函数，耗散式的两项均有相应固定倍比较。$F$ 的固定上确界若大于一，常数相应改变。

## 两个核界

以下用到
$$
       k(y,z)\ge c_H>0\quad(y\ne z),\qquad
       \|D P_s v\|_\infty\le C (L/\epsilon)^D                   \tag{3}
$$
第二式取 $0<\epsilon<1<L$，$\epsilon\le s\le L$，$v$ 只读原点半宽 $L$ 的面片，$|v|\le1$。此处指数 $D$ 仅表一固定正数。给出核算。采用[两点核 (4)](../../20261211-ising-c4-05/energy/kernel.md)、[两端比较](../../20261211-ising-c4-05/second.md)、[有号振幅](../../20261211-ising-c4-05/oscillation.md)以及[尾部稿](tail.md)的固定倍半盒分段。以下各个小探针的宽先固定，比较在原格逐记录作，再通过到切线取比值。紧集上第一式已由两点核及固定倍下盖给出。

若 $R=1+|z|\ge S=1+|y|$、$R$ 大且 $r=|y-z|\ll R$，则两个小探针的协方差下盖是各自到 $c r$ 的振幅积乘常数。它们与 $H$ 的两份协方差各自至多是相应的单端振幅乘常数。当 $r$ 与 $R$ 同阶，令 $U_y,U_z$ 是分别到 $S,R$ 的小固定倍处的近端振幅。记 $B$ 为原点附近从 $S$ 到 $R$ 的段，允许缩放端点固定倍，半径比有界时取一。两探针的协方差至少 $c U_y U_z B$，因为 $y$ 的探针到 $R$ 的近端振幅还可分出这一段。它们与 $H$ 的各协方差分别至多 $C U_y,C U_z B$。$S$ 有界时 $y$ 段上端选在 $H$ 高度下方即可。得第一式的全局版本。

第二式在 $|y|\le C_0 L$ 时，以 $y$ 的足够小探针到半宽 $c\epsilon$ 处的振幅 $U$ 作分子上盖。该探针和 $H$ 的协方差至少 $c U(\epsilon/L)^D L^{-D}$，由两段相乘和清洁轴点的多项式下盖。一般 $H$ 只取其一小片正窗下盖。若 $|y|>C_0 L$，取 $C_0$ 足够大，分子由近端到 $c|y|$ 的振幅乘原点从 $L$ 到 $|y|$ 的段上盖，分母下盖中原点端从固定尺度到 $|y|$，故至多再付 $C L^D$。将 $D$ 增大即得 (3)。有界面读数可在薄体层取同上界逼近，再以固定正高度 $s$ 的型范数连续性传递。

## 空间均值及其记录微分

只须处理 $0<e=\mathcal I_H(F)\le1$，等号情形已有[严格性](strict.md)，$e\ge1$ 用统一上盖。取 $0\le\chi\le1$ 为固定非零光滑紧支面权。置
$$
             m=\int\chi\,dM,\qquad
             q=\frac{\int\chi b\,dM}{m},\qquad a=E q .
$$
按全局比较，$b,q$ 一致有界。偶 $F$ 的 $b$ 为全翻号奇，$M$ 翻号不变，故 $a=0$。根据 (3) 和 Jensen，
$$
 E\int |b(y)-q|^2M(dy)\le C e^{1/2}.                              \tag{4}
$$
确实 $m\ge\sqrt e$ 上用第一式和 $1/m$ 上盖，补集上用 $M(P)$ 的二次矩与 $m$ 的负矩。$M(P)$ 的任意固定矩见[尾部稿](tail.md)。

$q\in\operatorname{Dom}D$，由 t15g 商微分，
$$
      D_z q=\frac1m\int\chi(y)
           [D_z b(y)+2c_H(y,z)(b(y)-q)]\,M(dy).
$$
用 (1) 的记录平方上盖和 (4) 可得
$$
                      E\int |D_z q| M(dz)\le C e^{1/4}.            \tag{5}
$$
第一项 Cauchy 需 $E[M(P)/m]<\infty$。第二项令
$B(y)=\int|c_H(y,z)|\,M(dz)$，则只需
$E[m^{-2}\int\chi(y)B(y)^2 M(dy)]<\infty$。紧片上按[正则稿 (3)–(5)](../../20261211-ising-c4-03-even-channel/regular.md)对小档求和得 $B$ 在 $\pi_X M$ 下的任意固定阶矩，远端按同稿 (4) 和总质量矩即可，再用 $m$ 的负矩。这只取微分的一次范数，没有将记录梯度在单张面的能量误当成确定上盖。

## 排除随机常数

令 $J=F-a H$，$Z=u_H A u_J$。$A u_J$ 有一份正高度紧支、一致有界的代表，由 t13t [刚体平移 (2)](../../20261211-conformal-locality/local/translation.md)的应变过渡层。给定固定的支撑和高度余量，可用包住全部读数的一组固定过渡小盒，全部留在平面上方。$H$ 的磁窗先作分离壳替换。$Z$ 有统一上确界和面型范数上盖，由[真面链式](../../20261211-ising-c4-05/energy/chain.md)。另有一份仅读原点半宽 $r\gg1$ 面片的有界 $Z_r$，使
$$
              \|Z-Z_r\|_2\le C r^{-p}.
$$
对两预测分别使用 t13t [只给面片的误差 (3)](../../20261211-conformal-locality/choice/comparison/remote.md)的固定半盒证明即可。

取 $L\gg1$，$r=\sqrt L,\epsilon=L^{-1}$。则
$$
 \begin{split}
 |E[(q-a) Z]|
    &\le C(r^{-p}+\sqrt\epsilon)
       + |E[(q-a)P_L Z_r]|
       +\int_\epsilon^L |E\langle D q,D P_s Z_r\rangle_M|\,ds\\
    &\le C\left(L^{-\epsilon_0}
                    +L^{2D+1}e^{1/4}\right)                       \tag{6}
 \end{split}
$$
某个 $\epsilon_0>0$。第一行先将 $Z$ 换成 $P_\epsilon Z_r$，误差用 $Z$ 的型范数和二次压缩。$P_L Z_r$ 的中心化二次范数平方是两枚距离 $2L$ 的局部读数的协方差，按 t13s [相对混合](../../20261211-tangent-uniqueness/fk/mixing.md)有 $O((r/L)^\alpha)$ 上盖。中间段用 (3)、(5)。取 $L$ 为 $e$ 的充分小负幂得 $|E[(q-a) Z]|\le C e^{\theta_0}$，某个 $\theta_0>0$。

最后
$$
 \begin{aligned}
          E\int(b-a)^2 dM
            &=E\int(b-q)b_J\,dM+E\int(q-a)b_J\,dM\\
            &=E\int(b-q)b_J\,dM+
                  E[(q-a) Z]- E\int u_H (D_z q)b_J(z)M(dz).
 \end{aligned}
$$
第二式把 $(q-a)u_H$ 对 $A u_J$ 分部。这里 $b_J=b-a$。由 (4)–(6) 得 (2) 的梯度部分。对 $u_J$ 本身，$\|u_J-P_L u_J\|_2^2\le L\|D u_J\|_2^2$，$\|P_L u_J-EJ\|_2^2\le C L^{-\alpha}$ 由固定紧支代表和同一相对混合。再选一个小负幂 $L$ 即得 (2)。

## 应用于应力迹

取 $F$ 为 $(0,1)$ 处 $\Theta$ 的一份有界壳代表，取翻号偶部，均值为零。则 $\|u_F\|_2^2=b_X(2)$，$b_X(s)=\langle\Theta(0)\Theta(s e_3)\rangle$。由 (1)–(2) 得
$$
           c\, b_X(2)^{1/\theta}\le\mathcal I_H(F)
                                    \le C b_X(1).                  \tag{7}
$$
右边用 $D A u_H$ 有界、$A^j u_F$ 在高度 $1/2$ 以前的平移谱上盖，$j=1/2,1$。采用 t13t [尺度判据 (2)](../../20261211-conformal-locality/choice/comparison/generator.md)，$\mathcal I_H(F)=0$ 当且仅当这枚切线有尺度律。这个检验与任意其它正端点的普通熵增不同，在一枚尺度律切线上恰为零。沿[轨道测度](../orbit/average.md)，(7) 给出一份可积、在非尺度部分严格正的耗散读数。仍缺把它写成一份随**对数尺度**变化且轨道平均为零的端点差。
