# 成比例时靠近临界比值的衰减系数

采用[联合下盖](ratio.md)、[首差](escape.md)、[逐槽投影](../skeleton/projection.md)和[一维主值](../skeleton/principal.md)的候选输入。下文先给出衰减率的**上盖**，即同翻量的下盖。与固定三次失配时不同，参与计算的权比区间宽度会随增幅缩小。

## 两枚张量

固定测量立方及[首差 (1)](escape.md)的 $m\ge2$ 和 $\rho>0$。记 $d_X,d_Y$ 为两份常权测量窗方差，定义
$$
     T_X=-D^3Q_X(0)=\rho^2 T_Y,\qquad
     U=D^{2m+1}(Q_X-Q_{\rho Y})(0),\qquad D=d_X+\rho^2 d_Y .
$$
均按拉回单位立方、原场单位计，张量不除阶乘。取
$$
  \boxed{\quad
     \kappa=\frac{4\|T_X\|_2^2}{18D^2},\qquad
     \zeta=\frac{\|U\|_2^2}{(2m+1)(2m+1)!\,D^{2m}},\qquad
     \Lambda_*=\frac{\sqrt{\kappa\zeta}}{2\pi}.
  \quad}                                                            \tag{1}
$$
二者范数均为正，三次用[三近一远](../../quadratic/overlap.md)。这两种贡献来自不同阶的正交混沌，不能把高阶不一致当成三次系数的有号偏移。

在[联合下盖 (2)](ratio.md)相同表和增幅安排下，令 $t=j\delta^{m+1}\to\infty$，$j\delta^{m+2}\le c_1$。$c_1>0$ 取充分小。每个终深可选择实际半径，使
$$
   \boxed{\quad
       \limsup_{\delta\downarrow0}
           \frac{-\log\mathcal J_*(E)}{j\delta^{m+1}}
                                       \le \Lambda_* .
   \quad}                                                          \tag{2}
$$
最后一次常权复制后的真实体窗 $J_f(E')/(M'b_{R'})$ 也有同一上盖，因两种量的比在固定的两个正常数之间。所有半径可同时满足[首差上盖 (2)](escape.md)。

## 真正参与的一维方差

取费用权 $a,b\ge0$，$a+b>0$，写
$$
    u=\lambda a,\qquad v=\rho b,\qquad
       x=\frac{u-v}{u+v},\qquad \eta=\delta^{m-1},\qquad
          A(x)=\kappa x^2+\zeta\eta^2/4 .
$$
沿用[比值稿 (3)](ratio.md)的两份密度 $P_X,P_Y$，其中只改前 $2m$ 阶并保留未改的高阶项。经过 $O(\delta^{-1}\log(1/\delta))$ 步后，对于 $|x|\le2\sqrt\eta$，有
$$
        \frac14 E(P_X-P_Y)^2
                       =(1+o(1))\delta^2 A(x),                     \tag{3}
$$
误差对后续步骤及该区间一致。说明计算如下。

一开始的两标正定矩阵给出 $H_i\asymp\delta I$。在这个区间，按[矩阵展开 (5)](../skeleton/gram.md)取逆，
$$
         H_{i+1}^{-1}=\frac1{1+\delta}
              \big(H_i^{-1}+\operatorname{diag}(d_X,d_Y)+O(\delta)\big).
$$
经过给定步数后 $H_i/\delta=\operatorname{diag}(1/d_X,1/d_Y)+o(1)$。在每张指定有限终表上可将实际网格误差取到满足同样比较。按[投影 (3)](../skeleton/projection.md)写 $r=(b_{kR}/b_R)a/b$，取实际单位误差 $o(\eta)$，则
$$
          r=\rho\,\frac{1+x}{1-x}+o(\eta).
$$
该稿投影列的平方范数是 $(1+o(1))\delta/D$，在这里不再用 $\rho$ 表示这个范数。三次张量差为
$$
       -T_X+r^2 T_Y=4xT_X+O(x^2)+o(\eta)
$$
于二阶范数，所有有限格张量和小区投影误差也先取到 $o(\eta)$。所以第二阶混沌的平方贡献为
$$
       \frac{\delta^2}{18D^2}
                 \big[16x^2\|T_X\|_2^2+o(x^2+\eta^2)\big].
$$
对 $2\le h<m$，投影第 $2h$ 阶项的二范数至多 $C\delta^h(|x|+\eta)$，用 (1) 之前的低阶匹配。第 $2m$ 阶项在根比值处的差张量恰为 $U$，因为乘配分的所有低阶差都为零，故该项的平方贡献是 $(\zeta+o(1))\delta^{2m}$。剩余项二范数 $O(\delta^{m+1})$。混沌正交与 Cauchy 给出 (3)。

## 在收缩区间选曲率

置 $r_0=\sqrt\eta$，取
$$
       B_\eta=\left(\int_0^{r_0}\frac{dy}{A(y)}\right)^{-1}
           =\frac{\eta\sqrt{\kappa\zeta}}{\pi}(1+o(1)).
$$
定义偶凹函数 $F_\eta$，在 $|x|\ge r_0$ 时为 $1-|x|$，在 $|x|<r_0$ 取
$$
            -F_\eta''(x)= B_\eta/A(x),\qquad F_\eta'(0)=0,
$$
并连续拼接。按 $B_\eta$ 的选取，一阶导数也连续，且
$$
   (1-r_0)(1-|x|)\le F_\eta(x)\le1-|x|.
$$
令 $V(a,b)=(u+v)F_\eta(x)$。则在 (3) 成立的步骤上，
$$
       E V(aP_X,bP_Y)
              \ge [1-(\Lambda_*+o(1))\delta^{m+1}]V(a,b).          \tag{4}
$$

为证此式，用[比值稿 (4)](ratio.md)中的 $W,x'$，满足
$$
    EW=1,\qquad E W x'=x,\qquad
                  W(x'-x)=\tfrac12(1-x^2)(P_X-P_Y).
$$
先看 $|x|\le2r_0$。由固定高阶幂界 $\|P_i-1\|_p\le C_p\delta$ 和 $\|P_X-P_Y\|_p\le C_p\delta(|x|+\eta)$，可在
$$
    |W-1|\le\sqrt\delta,\qquad
              |P_X-P_Y|\le\sqrt\delta (|x|+\eta)
$$
上计算。补集的 $W$ 加权概率可按预选 $p$ 取到 $o(\delta^{m+1})$。在此事件上，从 $x$ 到 $x'$ 的线段上 $A(y)/A(x)=1+O(\sqrt\delta)$。用曲率上盖即可，穿过拼接点也不影响。故
$$
 \begin{aligned}
  F_\eta(x)-E W F_\eta(x')
    &\le (1+o(1))\frac{B_\eta}{2 A(x)}
                      \frac14 E(P_X-P_Y)^2+o(\delta^{m+1})\\
    &\le (\Lambda_*+o(1))\,\delta^{m+1}.
 \end{aligned}
$$
这里一次项用完整期望消去，补集的凹函数和切线均一致有界。该区间 $F_\eta(x)=1+o(1)$。当 $|x|>2r_0$ 时，只有跳过线性段才有损失，按[比值稿 (4)](ratio.md)的同一估计相对损失为 $o(\delta^{m+1})$。证明了 (4)。

## 初始层和误差

前 $O(\delta^{-1}\log(1/\delta))$ 步对比值稿的磨平函数使用该稿 (4)，累计相对损失为 $o(1)$，故在这一段后仍对 $\min(a,b)$ 有固定正倍数下盖。由此开始用 $V$ 作比较。$V$ 在费用比远离根时仍为两权较小者的固定倍数，截去任一过大的费用权即可把[加性误差变为系数损失](profile.md#对小费用权的误差也按较小者收取)。用比值稿的指数裁负误差，迭代 (4) 得
$$
             \mathcal J_*(E)\ge
                  c\exp[-(\Lambda_*+o(1))j\delta^{m+1}]
                         - C(j+1)e^{-c'/\delta}.
$$
在前述范围取 $c_1$ 充分小，第二项可吸收。送 $t\to\infty$ 得 (2)。该结论只限定可达到的速率一侧，反向的[反射游走](escape.md)暂只给正下界，没有在本页主张精确常数。
