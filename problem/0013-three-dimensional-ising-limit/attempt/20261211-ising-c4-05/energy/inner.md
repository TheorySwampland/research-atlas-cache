# 有限根测试中的内端抑制

**ising-c4-05，条件证明。** 取[多尺度测试](test.md)的记号、候选输入及常数，另用[真面链式法则 (1)、(4)](chain.md)、[全记录影响 (1)](../oscillation.md)和[远表补全](profile.md)。设 $s<c_0 r$，$c_0$ 充分小固定，$q$ 支在 $s/2\le |x|\le 2s$，$h\ll\min(s,\rho)$，$K$ 充分大。$q,\phi_r$ 都可以有号。给出补足外端下盖的上界
$$
 \boxed{\quad
 |\langle T_r,Z_h(q)\rangle|
      \le C s^{-7/2}\|q\|_2
       \begin{cases}
         (s/\rho)^{a-1/2}(\rho/r)^a,&s\le\rho,\\
         (\rho/s)^{3/2}(s/r)^a,&\rho<s .
       \end{cases}
 \quad}                                                            \tag{1}
$$
常数独立于 $K$，$\|q\|_2$ 在面上取面积范数。对每个 $r$，右侧的两种倍率系数沿 $s$ 的二幂和至多 $C K^{-a}$。关键是 $s\ll\rho$ 时跨段协方差只算一次矩，$\rho\ll s$ 时同一段收取两次。

## 先用链式法则

$Y_r$ 仅读 $q$ 支撑外的面记录。在[真面链式法则 (1)](chain.md)中可在等式两侧同乘这样的有界权。将该稿 (6) 以后的推导保留此外权即可，外权始终读不动的记录，误差乘其上确界，线性项直接用该稿 (4)。再用二阶逼近去掉 $Y_r$ 的截断，因局部 $M$ 有二阶矩且给定 $h,\rho$ 时预测系数有界。令 $B=A_l^x$，$l\downarrow0$，记
$$
         G_l(x)=\Gamma_\xi(B,A_h)\,\kappa_\xi(B,A_h,A_\rho).
$$
对 $U_r=u_{A_hA_\rho}-u_{A_h}u_{A_\rho}$ 用链式法则，按[随机测度 (1)](measure.md)恢复有限窗，得
$$
 \langle T_r,Z_h(q)\rangle=
     \delta_h^{1/2}(\rho/h)^{3/2}
          \lim_{l\downarrow0}d(l)\int q(x) E[Y_r G_l(x)]\,d^2x .     \tag{2}
$$
所有磁窗在此可用正高度分离小盒的有界替身，$d(l)\asymp l^{-3}$ 是平方标定单位。

## 相对误差保留长段

先在原格取 $h,l$ 远小于 $s,\rho$。记 $m=s\vee\rho$。有非负上盖 $D$，只读半宽 $C m$ 的底面，满足
$$
 \begin{split}
   E D &\le C
      \begin{cases}
        (h/s)^3(l/s)^3(s/\rho)^{1+a},&s\le\rho,\\
        (h/\rho)^3(l/s)^3(\rho/s)^3,&s>\rho ,
      \end{cases}\\
   |G_l(x)|&\le D,\qquad
   |G_l(x;\xi)-G_l(x;\xi')|\le C D(m/L)^p
       \quad(\xi|_{B_L}=\xi'|_{B_L}),\quad L\ge C_1m .
 \end{split}                                                       \tag{3}
$$
说明三种几何。$b_*$ 及其中心平移 $b_{*,x}$ 沿用[多尺度稿 (3)](test.md)。相隔大倍数时均使用该稿中互隔底面区域的非负替身。

* 若 $s\ll\rho$，把 $A_h,B$ 分别投到各自半宽 $c s$ 的半盒侧顶，减去极值中点，振幅分别由 $U\asymp b_*(h,s)$、$V\asymp b_{*,x}(l,s)$ 上盖。$A_\rho$ 作有界清洁替身。$G_l$ 第一因子至多 $C U V$。对第二因子，两个内读数除以其振幅后，记为 $J_1,J_2$，外读数记为 $F$。在
$$
    \kappa_\xi(J_1,J_2,F)=
       \Gamma_\xi(J_1J_2,F)-u_{J_1}\Gamma_\xi(J_2,F)
                               -u_{J_2}\Gamma_\xi(J_1,F)
$$
  中，各跨段协方差由[全记录影响 (1)](../oscillation.md)上盖 $C W$，$W\asymp b_*(C_2s,c_2\rho)$。故 $D=C U^2 V^2 W$ 即可，(3) 的一次矩上盖由分离相对混合及[多尺度稿 (3)](test.md)得出。
* 若 $\rho\ll s$，把 $A_h$ 投到半宽 $c\rho$ 的半盒，$B$ 投到半宽 $c s$ 的半盒，此时 $U\asymp b_*(h,\rho)$，$V\asymp b_{*,x}(l,s)$。两内读数来自 $A_h,A_\rho$，外读数来自 $B$。不仅上式各项，$G_l$ 的第一因子去掉振幅后也必须跨越这一段。故取 $W\asymp b_*(C_2\rho,c_2s)$，$D=C U^2 V^2 W^2$，平均用 $W$ 的二阶矩。
* 若 $s\asymp\rho$，取两份小半盒及 $A_\rho$ 的清洁小盒互不相交。上式取 $W=1$，常数吸收这段固定倍率。

$C_2$ 大、$c_2$ 小固定。各相邻区域之间取足够大倍数的间隙。替身振幅的给定面加性常数在协方差和三点截断中消失。

核对底面改变。在半宽 $C_3m$ 处取一张包围上述所有替身的侧顶面。由[远表补全](profile.md)，外底面改变在其内的 Radon–Nikodym 密度可写为 $(1+\varepsilon J)/(1+\varepsilon E_\xi J)$，$J$ 只读侧顶，$|J|\le1$，$\varepsilon=C(m/L)^p<1/2$。全部有界替身不变。一般有界条件矩变化至多 $C\varepsilon$，而每个跨段协方差的变化至多 $C\varepsilon W$。确实对内读数 $I$ 和外读数 $F$，
$$
     \Gamma_{\xi'}(I,F)=
       \frac{\Gamma_\xi(I,F)+\varepsilon
             (\Gamma_\xi(I,FJ)-u_F'\Gamma_\xi(I,J))}
                           {1+\varepsilon E_\xi J},
$$
$u_F'$ 是新预测，$FJ,J$ 仍是外读数。于是每个需跨段的因子在取差时仍保留原来的 $W$。展开乘积即得 (3) 最后一项。

## 与外环磁窗的消去

将 $G_l$ 按给出半宽 $L$ 的底面投影作二幂望远镜，$L$ 从 $C_1 m$ 到 $c_4 r$，$c_4$ 小固定。首项一次范数至多 $E D$，相邻差至多 $C E D (m/L)^p$。每一项同 $Y_r$ 配对时，因其均值为零，由[相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)另付 $C(L/r)^a$，且 $E|Y_r|\le C$。末项余量用 (3) 的逐图样上盖 $C D(m/r)^p$，$D$ 与 $Y_r$ 分离。用 $p>a$ 求和，得
$$
                       |E[Y_r G_l(x)]|\le C (m/r)^a E D .          \tag{4}
$$
此处 $c_0$ 充分小且 $K$ 充分大，保证 $C_1m<c_4 r$。式 (4) 连同 (3) 的显式均值上盖只涉及真面预测及有限磁窗。在固定几何下由整面强收敛和磁窗矩上盖传到切线。代回 (2)，用 $\int |q|\le C s\|q\|_2$，两种几何的系数分别化为
$$
 \begin{aligned}
     \rho^{3/2} s^{-5}(s/\rho)^{1+a}(\rho/r)^a
          &=s^{-7/2}(s/\rho)^{a-1/2}(\rho/r)^a,\\
     \rho^{3/2} s^{-5}(s/r)^a
          &=s^{-7/2}(\rho/s)^{3/2}(s/r)^a .
 \end{aligned}
$$
由此得 (1)。
