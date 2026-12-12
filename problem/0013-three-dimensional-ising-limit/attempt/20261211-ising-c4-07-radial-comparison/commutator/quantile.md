# 任意几枚原子位置作相位的联合质量与自旋

本端 ising-c4-07，Lacia。使用[振荡窗 (2)–(3)](carrier.md)、[光滑链式法则 (1)](power.md)及 [02 分位数的质量式](../../20261211-ising-c4-02-entropy/review/rank.md) 的基本候选前提。证明保留反向旋转的符号，取伸缩不变概率。$\mathcal K$ 为正纵向动量偶扇区的内部空间，$p=p_\omega$ 为条件位置律，$J=MS$ 的方向同振荡窗稿。这里的 $v$ 是调制频率。

## 结论

在交换谱的一个可测部分上，取有限个可测、不同的原子位置 $x_1,\ldots,x_n$，写 $w_i=p(\{x_i\})>0$。无需这些位置与其余支撑有间隙。取任意实常数 $a_i$，令
$$
   K=\sum_i a_i x_i,\qquad
   A=\sum_i a_i^2/w_i-\left(\sum_i a_i\right)^2,\qquad
   C=\sum_i a_i^2 x_i/w_i .
$$
$A\ge0$ 由 Cauchy。任意支在该谱部分的 $u\in\mathcal K$ 和 $f\in C_b([0,\infty)\times\mathbb R)$ 满足
$$
   \boxed{\quad
    \|f(M^2/v^2,2J/v^2)e^{ivK}u-e^{ivK}f(A,C)u\|
                              \longrightarrow 0
                         \qquad(v\to+\infty).
         \quad}                                                      \tag{1}
$$
例如仅取一枚原子且 $a_1=1$ 时，$v^2/(v^2+M^2)$、$2J/(v^2+M^2)$ 分别读出 $w_1,x_1$。多枚原子的交叉修正只在 $A$ 中出现。

## 紧窗内的分位数相位

先在外变量 $b,Y$ 表示工作，限制到任一固定正紧 $b$ 带和有界 $Y$ 带。取实 $0\le\chi\le1$ 光滑紧支，支在有界开区间 $I$ 内部，$t=Y+x$。取实光滑 $\eta$，并令 $P'=\eta$。用正光滑紧窗 $\zeta$ 使 $\int\zeta=1$，支在 $[-1,1]$，$\Phi(s)=\int_{-\infty}^s\zeta(r)dr$。设
$$
 \begin{aligned}
    f_y(t)&=\chi(t)\Phi((y-t)/\epsilon),&
      F_y&=p(f_y(Y+\,\cdot\,)),\\
    K_\epsilon&=-\int_I P(F_y)dy,&
      F_y^0&=\int_{Y+x\le y}\chi(Y+x)p(dx),\qquad
      K_0=-\int_I P(F_y^0)dy .
 \end{aligned}                                                       \tag{2}
$$
所有这些量是共同谱乘子，$y$ 是积分参数。下文允许有限个同类相位的实线性组合。先写一项。令
$$
 \begin{aligned}
   l_\epsilon(x)&=-\int_I\eta(F_y) f_y(Y+x)\,dy,\\
   d_\epsilon(x)&=-\int_I\eta(F_y) f_y'(Y+x)\,dy .
 \end{aligned}
$$
这里撇号只作用于 $t$。二者一致有界，后者用 $\int_I |f_y'(t)|dy\le C$。逐谱点及位置有
$$
 \begin{aligned}
   l_0(x)&=-\chi(t)\int_{y>t,\ y\in I}\eta(F_y^0)dy,\\
   d_0(x)&=-\chi'(t)\int_{y>t,\ y\in I}\eta(F_y^0)dy
             +\chi(t)\int_0^1\eta(F_{t-}^0+s\,\chi(t)p(\{x\}))ds
 \end{aligned}                                                       \tag{3}
$$
为相应的极限。确实将含 $\zeta$ 的项中 $y=t+\epsilon r$ 代入，$F_y$ 趋于 $F_{t-}^0+\Phi(r)\chi(t)p(\{x\})$，再换元 $s=\Phi(r)$。一切 $y$ 的积分均按 $I$ 取，$t$ 在区间外时两式为零。

对 (2) 用质量和自旋的二重对易子链式法则，对应于 $M^2/2$ 和 $J$ 的双对易子为
$$
   A_\epsilon=p(d_\epsilon^2)-p(d_\epsilon)^2,\qquad
   C_\epsilon=p(xd_\epsilon^2)-2\operatorname{Cov}_p(d_\epsilon,l_\epsilon).
                                                                         \tag{4}
$$
线性组合时先组合 $d,l$。两式对固定外带一致有界，因 $d_\epsilon,l_\epsilon$ 支在有界位置段。极限 $A_0,C_0$ 用 (3) 直接代入。固定 $\epsilon$ 时，(2) 中的积分可先用有限 Riemann 和，所有剖面半范数连续；相应的 $D^{-1}J$ 图收敛由[幂稿 (2) 后的闭图界](power.md#原测试的带权自旋)和该稿 (1) 的各项得到。质量型的对应式见[02 内部型](../../20261211-ising-c4-02-entropy/review/internal.md#有界剖面)。在外带上可直接取物理测试的直积分。具体地 $F_y$ 是 $b^{-1}H_{f_y}$，$D^{-1}J F_y u$ 在正紧 $b$ 带对同一盒支撑的剖面连续，$F_y$ 及其光滑函数在 $\mathcal V$ 和 $\mathcal V^*$ 上有界。于是先取 Riemann 和及光滑多项式逼近均给相同结果。此处和以下 $D=(1+M^2)^{1/2}$，$\mathcal V=\operatorname{Dom}D$。

对所有固定谱点及 $Y$，$(K_\epsilon-K_0)/\epsilon$ 有有限极限。事实上对 $P$ 用积分余项的一阶式，写
$$
  P(F_y)-P(F_y^0)=(F_y-F_y^0)\int_0^1
                               \eta(sF_y+(1-s)F_y^0)\,ds.
$$
将 $F_y-F_y^0$ 的位置积分移到外面，令 $y=t+\epsilon r$。除以 $\epsilon$ 后只剩 $\Phi(r)-\mathbf1_{r\ge0}$ 乘上式的平均与 $\chi(t)$，两份 $F$ 各自有逐点极限。$r$ 支在固定紧集，支配收敛即可。因此采用
$$
    K_\epsilon^*=2K_\epsilon-K_{2\epsilon},\qquad
                          K_\epsilon^*-K_0=o(\epsilon) .            \tag{5}
$$
此处星号表示外推，(3)–(4) 的极限不变。其作用是允许 $\epsilon=L/v$，先固定任意大的 $L$ 送 $v\to\infty$，相位误差仍逐点趋零。

## 只需一阶的余项

记 $D_v=(1+M^2/v^2)^{1/2}$，$\|w\|_{v,*}=\|D_v^{-1}w\|$，后者为 $\|D_v\,\cdot\,\|$ 的对偶范数。先取原始推进 Gaussian 测试 $u$，等式在 $b,Y$ 外带上读，范数亦限于该带。要证对 (2) 的单项有
$$
 \boxed{\begin{aligned}
    \limsup_{v\to\infty}\frac1v
        \|[J,K_{L/v}]u\|_{v,*}
           &\le C_u(L^{-1/2}+L^{-1}) \qquad (L\ge1),\\
    \lim_{v\to\infty}\frac1v
        \|[M^2,K_{L/v}]u\|_{v,*}&=0 .
 \end{aligned}}                                                      \tag{6}
$$
常数可依赖固定剖面和外带。以下取 $0<\epsilon=L/v\le1/2$。多项式链式法则给
$$
   [J,P(F_y)]u=\eta(F_y)[J,F_y]u-\tfrac12\eta'(F_y)B(f_y,f_y)u .
$$
$B$ 以 $f_y(Y+x)$ 为剖面变量，以 $x$ 为内部位置。最后一项积分后系数至多 $C/\epsilon$，由
$$
   \sup_t\int_I |f'_y(t)|^2dy\le C/\epsilon,\quad
   \sup_t\int_I |f''_y(t)|dy\le C/\epsilon .
$$
同样的上盖适用于 $\int_I\Gamma(f_y,f_y)dy$，$\Gamma$ 是质量平方一半的双对易子。各 $\eta(F_y)$ 在 $\|D_v\,\cdot\,\|$ 图和对偶图的乘子范数一致有界。确实其普通范数一致，质量速度的平方根至多 $C/\epsilon$，按[幂稿末节](power.md#迭代与光滑函数)的互补平方根估计，在此图只付 $C(1+(v\epsilon)^{-1})$。

**反向零旋转的余项。** 按[振荡窗稿 (2)–(3)](carrier.md#扣除法向速度)，
$$
  R_f=[N,H_f]-[a,H_{l_f}],\qquad
    l_f(t)=t f(t)-2\int_{-\infty}^t f(s)ds .
$$
此处 $l_f$ 与 (3) 的 $l_\epsilon$ 不同。由该稿 (2) 对 $f_y$ 及 $f_y'$，再用 $[k,R_f]=-iR_{f'}$ 去掉横动量，得
$$
   \|R_{f_y}u\|_{v,*}\le C_u(1+\epsilon^{-1/2}
     +\sqrt{v/\epsilon}+v^{-1}(\epsilon^{-1}
                +\epsilon^{-3/2}+\sqrt v\,\epsilon^{-3/2}))
                \le C'_u v L^{-1/2}.
$$
这里先在整个正紧 $b$ 带估计，再限 $Y$ 带，常数对 $y\in I$ 一致。因此在 $\eta(F_y)$ 下积分仍付至多 $C_u v L^{-1/2}$。

**法向项。** 令 $Q_y=p(l_{f_y}(Y+\,\cdot\,))-Y F_y$。振荡窗稿的 $J$ 展开除去 $b$ 后为
$$
  2J F_yu=(M^2+k^2)Q_yu+
       2R_{f_y}u+2H_{f_y}Nu-2H_{l_{f_y}}a u+2b^{-1}k B H_{f_y}u .
                                                                    \tag{7}
$$
$B$ 单独出现时指推进。右侧最后三项及 $2F_y Ju$ 在普通范数至多 $C_u(1+\epsilon^{-1})$。$k^2 Q_y u$ 在乘 $\eta(F_y)$ 后再积分，普通范数亦至多 $C_u(1+\epsilon^{-1})$。这是在 $k=-i\partial_Y$ 下先微分 $Q_yu$，再放入 $\eta(F_y)$；两次 $Y$ 导数按上述对 $|f''_y|$ 的积分上盖，原函数部分只需一次，$Y$ 在固定外带上有界。这里没有微分谱截断。

处理中间尚留的 $M^2 Q_yu$ 时作分解
$$
         Q_y=(y-Y)F_y+S_y,\qquad
 S_y=p\!\left((t-y)f_y(t)-2\int_{-\infty}^t f_y(s)ds\right),
                 \quad t=Y+x .
$$
$S_y$ 的剖面及其一阶导数一致有界，因 $(t-y)\epsilon^{-1}\zeta((y-t)/\epsilon)$ 一致有界。对几乎每个 $y$，$S_yu$ 在 $\mathcal V$ 强收敛。确实剖面和导数在 $t\ne y$ 逐点收敛，所需谱测度是 $p$ 对 $\|u(\omega,b,Y)\|^2$ 等权的积分，可用 Fubini 去掉对角点。对两份剖面之差 $S$ 应用
$$
  \|MSu\|^2=\Re\langle M^2u,S^2u\rangle+\langle u,\Gamma(S,S)u\rangle
$$
及支配收敛即可。于是 $v^{-1}\|M^2 S_yu\|_{v,*}\to0$，因 $M/(vD_v)$ 强趋零，$M S_yu$ 强收敛。乘上有统一对偶图界的 $\eta(F_y)$ 再积分仍趋零。

其余项由质量链式法则合并，
$$
 \eta(F_y) M^2F_yu
     =[M^2,P(F_y)]u+\eta'(F_y)\Gamma(f_y,f_y)u
                            +\eta(F_y)F_y M^2u .
$$
中末项按前述上盖积分只付 $O_u(1+\epsilon^{-1})$。第一项在乘 $(y-Y)$ 积分以后，改用
$$
                       V_\epsilon=\int_I (y-Y)P(F_y)dy .
$$
$V_\epsilon u$ 在 $\mathcal V$ 强收敛。普通范数由有界收敛，质量范数的差按上式的 $\Gamma$ 计算。具体梯度是 $\int_I (y-Y)\eta(F_y)f'_y(Y+x)dy$，按 (3) 同一换元逐点收敛且一致有界，故差的方差趋零。于是 $v^{-1}\|[M^2,V_\epsilon]u\|_{v,*}\to0$。完全相同的说明适用于 $K_\epsilon$ 本身，得到 (6) 第二行。将各项代入 (7) 即得第一行。

## 联合函数演算

对 $K=K_\epsilon^*$ 或这些相位的固定实线性组合，取 $A_K,C_K$ 为其 (4) 读数。由幂稿的链式法则，
$$
 \begin{aligned}
  \frac{2J}{v^2}e^{ivK}u
       &= e^{ivK}\left(\frac{2Ju}{v^2}
                          +\frac{2i}v[J,K]u+C_Ku\right),\\
  \frac{M^2}{v^2}e^{ivK}u
       &= e^{ivK}\left(\frac{M^2u}{v^2}
                          +\frac i v[M^2,K]u+A_Ku\right).
 \end{aligned}                                                       \tag{8}
$$
均按对偶图解释。$e^{ivK}$ 在 $D_v$ 图及对偶图上一致有界，由 (4) 的 $A_K$ 上盖及 [02 内部型 (2)](../../20261211-ising-c4-02-entropy/review/internal.md#有界剖面)。右端非主项在对偶图的范数上极限至多 $C_u(L^{-1/2}+L^{-1})$，由 (6)。主项中 $(A_K,C_K)e^{ivK}u$ 换作 $(A_0,C_0)e^{ivK_0}u$ 的普通范数误差趋零，见 (3)–(5)。下文 $K_0$ 表同一线性组合的极限。

为在左侧去掉相位误差，先对 (8) 第二式加回 $e^{ivK}u$，左乘 $r_v=D_v^{-2}$。该算子从对偶图到普通空间为压缩，得
$$
          r_v e^{ivK_0}(1+A_0)u-e^{ivK_0}u\longrightarrow0 .
$$
确实对任意固定 $L$ 先送 $v\to\infty$，再增大 $L$，所示差与 $L$ 无关。各算子有界，故由带内测试稠密，$r_v e^{ivK_0}w-e^{ivK_0}(1+A_0)^{-1}w\to0$ 对任意带内 $w$ 都成立。对第一式左乘 $(L_v-z)^{-1}r_v$，$L_v=2J/(v^2+M^2)$，$z=\pm i$，同法得
$$
   (L_v-z)^{-1}e^{ivK_0}
            \left(\frac{C_0}{1+A_0}-z\right)u-e^{ivK_0}u
                       \longrightarrow0 .
$$
故按[振荡窗稿末节](carrier.md#强极限)的函数演算，(1) 对 $K_0,A_0,C_0$ 在外带上成立。具体由两种预解式及 $r_v$ 的多项式先得到紧化坐标上的连续函数，再在 $(1+A_0)^{-1}>0$ 的下界和 $C_0$ 的有限上盖之外加连续截断，取补窗即可去掉截断。所有谱乘子均只涉及内部 $M,J$，与外带强交换。

## 选择原子

在有界 $Y$ 带中，若某个所选 $x_i$ 满足 $\chi(Y+x_i)=1$，并且 $\eta$ 非负、积分一、支撑严格在 $(F_{(Y+x_i)-}^0,F_{Y+x_i}^0)$ 内，取 $P(-\infty)=0$，则
$$
       K_0=Y+x_i-\sup I,\qquad l_0(x)=0,\qquad
                      d_0(x)=\mathbf1_{\{x=x_i\}}/w_i .
$$
确实 $F_y^0$ 在所选点前后避开该支撑，(3) 的平均只读它跳过的区间。可在相位中去掉 $Y-\sup I$，因它与内部算子强交换。对每个原子各取这样的窗，以 $a_i$ 作线性组合，(4) 的极限正是结论中的 $A,C$。

对任意有限个原子都能取整数大小的盒，$\chi$ 在较小的内盒恒一，所需 $\eta$ 可用支在有理子区间内的固定光滑概率表。故全情形由可数份可测部分覆盖。已得的带内结论允许任意支在相应部分的固定输入，无需对其作微分。将覆盖改作不交分割，先取有限片再以有界算子范数去尾。最后输入取固定外带单位向量与内部 $u$ 的张量，消去外变量，证 (1)。

**范围。** 结论只针对固定有限个位置的相位和固定输入。不对原子个数、权重下界或挤近的分位区间作统一估计。没有要求所有位置律都是离散的，也未将此式当成实际 Ising 的无条件结论。
