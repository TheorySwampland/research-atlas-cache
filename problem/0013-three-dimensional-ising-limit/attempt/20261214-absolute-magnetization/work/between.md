# 同向曲率接头从表长到固定角度的余量

这里接[周期两弧的接头式](periodic.md)和[外圆角尾](outer.md)。采用那两页的候选前件，包含[中弧极值 (4)–(6) 及第 3 节](../../20261214-fixed-point-subtraction/work/extreme.md)的局部替换。本页只用宏观直臂恢复和表长取等，不预设整份 $NL$ 有界。结论控制的是**同号**曲率。最后说明为什么接到异号时还要用方向明确的另一份比较。

## 输入和目标

用 $h=N^{1-u},\ N=e^t$ 及 $u$ 上的 $w$ 平均。物理半径 $s$，格半径 $Ns$。在一条有固定极限 $Q$ 的列上，要求宏观伸长量、直臂分片和有曲率切口按[有限伸长的恢复](../../20261214-fixed-point-subtraction/work/vary.md)传递，另有[中角 (6)](interior.md)的两项取等。记
$$
             b_N(s)=b(Ns),\quad b_N'(s)=\pi N[L(Ns)-i_{\rm lat}(2Ns)] .
$$
则由[条带率](../../20261214-fixed-point-subtraction/work/striprate.md)和取等假设，在每个正紧段有
$$
                   \|b_N'-F\|_1=o(1) .                             \tag{1}
$$
这里 $F$ 是[周期接头 (1)](periodic.md)的一份帽侧读数。仍有 $\|b_N'\|_1+\|F\|_1=o(t)$，不可在此步删去它们之间的相减。以下把 $x$ 作为较大的半径，$y$ 为较小的半径。先对 $x,y$ 在 $0<y<x$ 中的紧段取平滑平均。

若 $K$ 是同一份两弧参考体，$\sigma$ 从接点量入本弧，$H_K$ 是弧上的有根条件熵增，则两种 $s=x,y$ 均满足
$$
 \boxed{\quad
   \lim_{\eta\downarrow0}\limsup_N
    \int dx\,dy\left\langle (Ns)^2
        \int_{\lambda h/(Ns)}^\eta
                  \sin\sigma\,|H_K-H_s|\,d\sigma\right\rangle_w=0 .
                 \quad}                                           \tag{2}
$$
半径积分限制到任意上述紧段。固定 $\lambda>0$。若下限高于上限按零读。各角度都从同一接点量起。弦长下限或固定倍数的改变都不影响结果。除[周期页 (7) 后](periodic.md)所列替换外，本页使用其同一版本在**两邻弧均比表长长**时，以 $h$ 为截止的近端替换，允许实际弧长超过 $c h$ 而不要求恰与 $h$ 可比。两邻仍在所需的同侧支撑以内。对 $p$ 在任意固定内部紧段，所需替换是按 $x,y,p$ 的平均，下面也说明靠近 $p=0$ 只需其中一个方向。

## 小弧的可用总额

取偶数 $n$，$\omega=\pi/n$，这次先**固定** $n$，先送 $N$ 再送 $n$。取[周期体 (5)](periodic.md)中 $z=0,\ 0<p\le p_0\le1/4$，记 $K_p$，$\alpha=p\omega,\ \beta=(1-p)\omega$。小半径弧的全角为 $2\beta\ge3\omega/2$。本节证明小半径一侧 (2) 的上限可换为 $\omega$，在这类周期体上一致。为免与 $\alpha$ 混淆，扫动用的半角记为 $\gamma$。取
$$
        \gamma=\pi/(2m),\qquad
        0.58\omega<\gamma<0.62\omega,\qquad \epsilon=\tan\gamma .
$$
$n$ 足够大必有这样的 $m$。令 $b_0>0$ 为小常数，不超过所用物理半径下界的 $1/100$。沿用[外圆页](outer.md)的盘 $D_v$，圆心 $(v,\rho-v/\epsilon)$、半径 $s=\rho-v/\epsilon$，$0\le v\le b_0\epsilon$，$\rho$ 在覆盖所求 $s$ 的正紧段内。$D=D_0$，新翼 $A$，先在左边接固定长度 $a_0$ 的直臂 $L$。激活角 $0<\phi<2\gamma$，速度为
$$
         V(\phi)=\sin\phi-\cot\gamma(1-\cos\phi),
             \qquad \int_0^{2\gamma} V=2(\tan\gamma-\gamma).
$$
关于 $\gamma$ 对称，在 $0<\phi<\omega$ 上至少为 $c_1\sin\phi$，$c_1>0$ 与 $n$ 无关。使实际周期体在第二侧的接点处和 $D_v$ 底部对齐，小圆从接点向右。

**远部的位置。** 仍以 $J=D L$ 为初始条件。可将[外圆 (5)](outer.md)的 $P$ 改为
$$
   P=J^c\cap\big(\{|z|>(1+2c)a_0\}
                    \ \cup\ \{X>1.38\,\rho\omega,\ Y>0\}\big),
                 \qquad z=X+iY .                                  \tag{3}
$$
在此公式中 $c>0$ 是充分小的固定几何常数。$A$ 内有 $0<X<2\rho\epsilon+2b_0\epsilon<1.29\rho\omega$，$0<Y<C X^2$。在 $0<X\le1.38\rho\omega$ 且 $X>v$ 时，从接点起在盘上所需的角至多 $\arcsin(1.38\rho\omega/s)<1.5\omega$，仍在实际的 $y$ 弧上。故在小框内周期体位于 $D_v$ 的内侧。$-a_0<X\le v$ 的位置由扫动的直线覆盖。$X<-a_0$ 时，周期体在接点的半径 $x$ 整盘内，左端的二次间隔如[外圆 (5)](outer.md)成立，故整个周期体被历史及 $P$ 覆盖。

固定 $n$ 时 $A$ 与 $P$ 正距。在右侧 $1.29\rho\omega<X<1.38\rho\omega$ 处，分隔圈可横过 $D$ 的真弧；左侧仍过 $J$ 的左帽。$A$ 的另一接点也在上述垂直线之前，故圈可包住整个 $A$ 而不触 $P$。其它边缘有横截或相切并好后的图边。由[恢复](../../20261214-fixed-point-subtraction/work/restore.md)，$d_N(A:P\mid J)$ 和 $d_N(A:L\mid D)$ 之和在固定 $n$ 传到 $d_Q(A:LP\mid D)$。半径参数可用有限步上盖作平均。对后者仍有 $o(\epsilon)$，虽 (3) 第二块距接点只有 $O(\omega)$。在[外圆页的保角公式](outer.md#固定场中的小凸起)中，把 $2c\epsilon$ 那个印到另一端的横位置改为 $1.33\rho\omega$。$P$ 的新增近片在盘外、$Y\ge0$，故仍有 $-\operatorname{Im}w\le C(\operatorname{Re}w)^2$。当 $|w|$ 小时其 $\operatorname{Re}w\ge1.36\rho\omega$。而 $A$ 内 $\operatorname{Re}w\le1.30\rho\omega$。于是两侧距变换后第二个端点都有固定角余量。具体在 $u=2\operatorname{Re}w/(1.33\rho\omega)$ 中，新远片有 $u>2+c'$，因而 $u^2\le C_{c'}(u-2)^2$。同一横向伸长估计给 $O(\epsilon)$ 直臂，仍由 $d_Q(1;C\epsilon,C\epsilon)=o(\epsilon)$ 支付。

**整份参考损失。** 在扫动中给新根先行加入 $L,P$。令 $\mathcal L_N$ 为全部激活根相对于当时盘的损失。按[外圆 (6)](outer.md)右边的链式，它恰等于凸起自身的损失加以上两份条件量。凸起复制 $2m$ 份恰铺一圈。从半径 $\rho-b_0$ 的盘沿线段和走到复制体，所有中间体在物理 Hausdorff 距离上与相应的圆盘相差 $O(\epsilon^2)$。由[近盘斜率 (4)](tangent.md)及强次可加性，单个凸起的余熵变化有下盖
$$
             \frac{\gamma}{\pi}[b_N(\rho-b_0)-b_N(\rho)]
                                 -o(\epsilon).
$$
此处下盖用了 $1/(2m)=\gamma/\pi$ 的**精确值**。因 $b_N$ 未必有界，不能在固定 $\epsilon$ 时用相对误差代替。全程扫入的参考值扣周长后的变化恰为
$$
              \frac{\tan\gamma-\gamma}{\pi}
                                   [b_N(\rho)-b_N(\rho-b_0)] .
$$
因此按 $\rho$ 取非负紧参数平均，
$$
         \mathcal L_N\le
           \frac{\epsilon}{\pi}\int_{\rho-b_0}^{\rho} b_N'(s)\,ds
                                +o(\epsilon).                      \tag{4}
$$
下文 (4)–(5) 的小量都是先对 $N$ 取上极限再送 $n$，已包含这份平均。


**两个接点已用完这份总额。** 固定 $u$，保留 $v\ge h/N$ 的时刻。在 $0\le\phi\le2\gamma$ 两端，扫动历史各含一只以当时的盘为前帽、直长 $h/N$ 的圆头条。的确两个公共切线段都长 $v$，将当前小盘沿切线向后移到较早的接点上仍在对应较大盘内。相应早盘的半径增加量等于这份同切线圆心的法向距离。由强次可加性，弦距各端小于 $\lambda h$ 的两段损失至少为两份相应的 $\delta_{Ns,Ns}(\,\cdot\,;h)$。每一份权都为
$$
  V(\phi)=\sin\phi\,[1+O(h/(N\epsilon))]
$$
（在另一端用反射角）。$v<h/N$ 的时段，在 $\rho$ 平均后按 (6) 的总预算只丢掉 $C(h/N)o(t)$，固定 $n$ 时可略。送 $N$ 趋于无穷时两段分离。由 $dv=-\epsilon\,ds$，两段已经花去至少
$$
              \frac{\epsilon}{\pi}
                          \int_{\rho-b_0}^\rho F(s)\,ds-o(\epsilon).
                                                                    \tag{5}
$$
(4) 减 (5) 用 (1)，得所剩总额 $o(\epsilon)$。因实际 $K_p$ 包含当时盘且被所用的增广历史覆盖，给定 $K_p$ 的亏量不超过该历史的亏量。首次入站时只比较当前实际形状，$x,p$ 可任选合乎上述几何的值。对 $v$ 和 $\rho$ 积分后，固定 $v$ 将 $\rho$ 换为 $s$，再除掉 $b_0\epsilon$。由 $V\ge c_1\sin\phi$，即得小半径侧从表长至 $\omega$ 的 (2)。对一个固定宏观参考体同样适用，甚至不需要先换成周期体，因其小弧长度最终超过 $3\omega/2$ 且条件仍在接点的较大盘内。

## 以一段长弧作速度测试

记 $E=\mathcal B(NK_p)$。这次 $n$ 固定，令
$$
       a_\omega=\frac{\tan\alpha}\omega,\qquad
       b_\omega=\frac{\tan\beta}\omega,\qquad
       \mathcal X=\partial_x+\frac{a_\omega}{y-x}\partial_p,\qquad
       \mathcal Y=\partial_y+\frac{b_\omega}{y-x}\partial_p .
$$
取[周期接头权 (7)](periodic.md)的 $W_\alpha,W_\beta$。在真实半弧上记 $A_n,D_n$ 为[周期稿](periodic.md)的 $A,D$，但分别沿**整段**半弧从零积到 $\alpha,\beta$，将 $\sin\phi$ 替为 $W_\alpha,W_\beta$。这里 $A_n,D_n$ 都非正，且不依赖 $u$。按那里 (9) 的同一速度计算，保留真实角系数和面积率以外的整盘根项，
$$
 \begin{split}
     \mathcal X E&= a_\omega A_n+(p-a_\omega)b_N'(x),\\
     \mathcal Y E&=-b_\omega D_n+(1-p-b_\omega)b_N'(y).
 \end{split}                                                       \tag{6}
$$
例如一段半角 $\alpha$ 上的外法向速度为 $1-\cos\theta/\cos\alpha$，对 $[-\alpha,\alpha]$ 的积分是 $2(\alpha-\tan\alpha)$，$n$ 个这样的弧占整圈相应比例 $p-a_\omega$。在这两式中即使 $n$ 很大也不能先扔掉 $O(\omega^2)b_N'$。

令
$$
        E_* = E-pb_N(x)-(1-p)b_N(y),\qquad
                  S_N(x,y)=\frac{b_N(x)-b_N(y)}{x-y}.
$$
由[周期消元 (10)–(13)](periodic.md)和 (1)，在离开对角的紧段上有
$$
               D\simeq S_N-b_N'(y),\qquad
               A\simeq b_N'(x)-S_N .                              \tag{7}
$$
$\simeq$ 按固定光滑半径测试。第二式用 $A+D\simeq-\partial_x(\Delta D)$ 和第一式。故 (6) 比较的两个读数分别只剩 $A_n-A$ 及 $D_n-D$。以下用 $\lim_{n}\limsup_N$ 表先取大格尺度上极限，后送偶数 $n$ 到无穷。

### 从小弧推到整张图

按上一节以及近接点的局部替换前件，对 $x,y$ 的紧段有
$$
          \lim_n\limsup_N
                 \int_0^{p_0} dp\int dx\,dy\, |D_n-D|=0.           \tag{8}
$$
这里按无符号的局部替换版本使用。更弱地，只要在后一步的平滑测试下有带号版本即可。为说明小 $p$ 的量词，固定 $n$。当 $N p\omega$ 至少是表长的固定倍数时可直接使用局部替换，或把截断改成固定小倍 $ph$，按 $p$ 积分使窗口平移误差由 $(1+|\log p|)/t$ 支付。对 $N p\omega$ 更短的部分，也可先在 $\alpha\ge c h/N$ 处以同一接点的周期体单调上盖。具体把接点的法向固定，将 $x$ 弧向左延长、小弧缩短，曲率半径测度随之增加，含有原来的凸体，故在仍属小弧的角区给更大的根亏量。可以取 $p=p_0$，有 $2(1-p_0)\omega>\omega$。表长内的成本在这种比较下由该固定体的读数上盖。若只具备加权平均局部化，可在 $p_0$ 旁边一段稍大的内部区间平均。也可用如下粗计，固定 $n$ 时整段 $D_n$ 对 $x,y$ 平均一致为 $o(t)$，由 (6) 或同一单调比较加固定 $p_0$ 附近的平均及 (6) 的第一式和第二式得到。$Np\omega<Ch$ 的 $p$ 长度至多 $C_n N^{-0.44}$，因此可略。权 $W_\beta$ 在表长内相对 $\sin\phi$ 的损失由 $O(h/(N\omega))$ 及整份参考预算支付。表长外只需上一节的非负上盖。

沿 $\mathcal Y$ 走，保持 $x$ 及 $(x-y)\sin\beta$ 不变。$p$ 从给定值走到零时，$y$ 走到
$$
                   y_{\rm end}=x-(x-y)\sin\beta/\sin\omega.
$$
终点是整枚 $y_{\rm end}$ 盘，故 $E_*=0$。在整个参数段 $0\le p\le p_0$，$x-y$ 保持可比。以 $p$ 为积分参数，速度因子 $(y-x)/b_\omega$ 一致有界，半径的变换和逆变换均有共同光滑界。将 $\mathcal YE_*=-b_\omega[D_n-S_N+b_N'(y)]$ 沿此路积分。对 (8) 部分直接用绝对值。对 (7) 部分把原始光滑半径测试按路径换元，再在 $p$ 积分，所得仍为固定 $n$ 下的光滑测试。故
$$
                E_*\simeq0
          \qquad\text{在 }\lim_n\limsup_N\text{ 的测试意义}.         \tag{9}
$$
若只用带号局部替换，(8) 的端点可直接使用上述换元后的光滑测试直到 $p=0$。在任何内部紧区间可同时带 $p$ 测试。

### 大弧

在 $0<p_1<p<p_2<p_0$ 上对 $\mathcal X$ 分部。由 (9) 及 (6) 第一式，
$$
                      A_n-A\simeq0                                \tag{10}
$$
按同一步序。这里换元后的光滑测试可有 $n$ 依赖，全部所用范数对 $n$ 一致。证明 (9) 时若对这种测试使用 (7)，总是先固定 $n$ 再送 $N$。$a_\omega$ 在该区间有共同正下盖。取 $A_n$ 的表长以内一段，局部替换已给 $A$，故剩余全是同号。$W_\alpha(\phi)$ 在 $0<\phi<\alpha$ 上至少为 $c\sin\phi$，因
$$
       W_\alpha(\phi)/\sin\phi=1-\cot\alpha\tan(\phi/2)
                       \ge 1/(1+\cos\alpha).
$$
于是大半径一侧也从表长积到角长 $p_1\omega$ 消失。

最后说明怎样回到固定宏观参考体。对所需 $x,y$ 紧段，令周期体中的小半径取 $y'=y/2$，$0<p_1<p_2$ 充分小，使 $p_2 x+(1-p_2)y'\le 3y/4$。把接点与法向对齐，大弧在同一侧。则周期体含在参考体内。证明可在两个方向上从接点起用外法向角作坐标。单位尺度两支撑函数之差在零处取值及一阶导数均为零，在任一方向 $0\le d\le\pi$ 上等于
$$
             \int_0^d \sin(d-u)
                     [\rho_{\rm per}(u)-\rho_{\rm ref}(u)]\,du .
$$
向小弧的方向，先走长 $2(1-p)\omega$ 的 $y'$ 弧，再走 $2p\omega$ 的 $x$ 弧，随后重复。向大弧的方向，首段 $2p\omega$ 的 $x$ 弧全在参考体的 $x$ 弧内，随后同样先小后大。参考半径处处至少为 $y$。因此括号的从零起积分处处非正。$d\le\pi/2$ 时按此原函数分部得所需符号。对 $\pi/2\le d\le\pi$，周期半径换成其平均值的误差一致 $O(\omega)$，主项至多 $-(y/4)(1-\cos d)$，仍为负。故两体确有包含。参考体在大弧上的 $H_K-H_x$ 被周期体的同一差上盖，因两者都含在相切的大盘内。用 $y'=y/2$ 更换积分变量并在 $p$ 内段平均，得到 (2) 的第二个方向。

**范围。** 上面只在同一侧的正半径之间作比较。若一边是补面的圆弧，$D_x$ 的全局上盖以及沿公共法向的曲率半径次序都可能失效，不能在最后的支撑函数积分中代入负半径。
