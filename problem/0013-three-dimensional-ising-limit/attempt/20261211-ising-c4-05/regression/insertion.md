# 两枚真实法向能量之间的磁场

**第三批，候选条件定理。** 用[原能量型强极限 (1)](strong.md)、[双线段 (1)–(5)](segment.md)、[重叠横窗 (1)–(3)](center.md)与[两槽共轭 (1)](curve.md)。实时间磁场及所有输入域沿用各稿。固定实际切线。仍用 $A=(a+b)/\sqrt2$，纵向与横向相位为 $au+bv-ky$，$n=(b-a)/\sqrt2$，$\tau=\sqrt2\epsilon$。令
$$
     T_F=\tau B_\epsilon L_F B_\epsilon^*,\qquad
      H_F=bG_{F(0,\cdot)},\qquad d_\epsilon=b-\epsilon^2 a .
$$
下文 $\phi,\psi$ 各满足强极限稿所列的双楔输入条件，$\phi_\epsilon=B_\epsilon^*\phi$，$\psi_\epsilon$ 同理。面权 $F,G$ 为 Schwartz 测试加常数，允许复值。

## 真面上的两个位置

令 $I,J$ 为相隔正距的有界横区间，$f\in L^2(I)$，$h\in L^2(J)$。在普通时间零、两纵坐标 $x_1,x_2$ 的两磁场按 $f,h$ 积分，记为 $B[x_1,x_2]$。这是[双线段稿](segment.md)的两槽型。则任意实 $v_1,v_2$ 下，
$$
 \boxed{\begin{aligned}
    &\lim_{\epsilon\downarrow0}
        \tau^2\langle L_G\phi_\epsilon,
                 B[\tau v_1,\tau v_2]L_F\psi_\epsilon\rangle\\
       &\qquad\qquad
          =\langle H_G\phi,V_l B[0,0]V_l^* H_F\psi\rangle .
 \end{aligned}}                                                     \tag{1}
$$
$l$ 是任一有界光滑实剖面，在两横窗上分别等于 $v_1,v_2$，各阶导数有界。极限在 $v_1,v_2$ 紧集上一致。可将两磁场换成单场，只需一枚纵坐标。$v_1=v_2=v$ 且取中心化型时，允许两横窗重叠。

确实真实等时点 $(0,\tau v_i,y)$ 在推进后为
$(u,v,y)=(-\epsilon^2 v_i,v_i,y)$。两条线在推进后始终属于严格类空相隔的共同紧参数集。由标量协变，左边就是 $T_G\phi,T_F\psi$ 之间的这两条线。先在紧带验证，再用能量图及固定 $\epsilon$ 的图等价性。按双线段稿的型范数连续性，换成 $(0,v_i,y)$ 只付 $O(\epsilon^{2\gamma})$，其中 $\gamma>0$，可固定选 $\max(\beta/2,2\beta-1)<s<1/2$。原能量型强极限将两槽换成 $H_G\phi,H_F\psi$。用两槽共轭稿识别所需的右端。重叠情形只需同一枚线的共同平移，因 $\mathcal E_s$ 上已有[中心化连续型](center.md)，平移在稍高图上至该图有算子范数连续性，且真空减项不变。

特别在 $v_i=0$，原式可在真正的零时面上读出。对互隔横窗，每个固定 $\epsilon$ 可先给两枚纵窗分别加紧支光滑近似单位，再取宽度至零，按[一面逼近](curve.md#从一面逼近原轴)即得。内层配对按 $L^2(\pi)$ 的普通乘法积分理解，因为每枚固定光滑面磁乘法将 $\mathcal E_1$ 送入普通空间，且 $L_F\psi_\epsilon,L_G\phi_\epsilon$ 在 $\mathcal E_1$。两磁因子可各放到一槽。未给出可把任意同时缩窄的纵窗与外层极限互换的上盖。

## 单磁点与切向导数

任意非负整数 $j,m$ 满足
$$
 \boxed{\qquad
      k^j d_\epsilon^m T_F\psi
          \longrightarrow k^j b^m H_F\psi
                         \qquad\text{于 }\mathcal E_{1/2} .
 \qquad}                                                            \tag{2}
$$
由平移协变
$$
       [d_\epsilon,T_F]=i\tau T_{\partial_x F},\qquad
       [k,T_F]=-i T_{\partial_y F}.
$$
每个固定 $\epsilon$，按平移共轭作用在光滑输入上求强导数即可，位置导数仍是 Schwartz 权。范数连续性用[能量图 (2)](../action/graph.md)及[二次图 (3)](defect.md)。$d_\epsilon$ 与 $k$ 强交换。全部导数展开为同类 $T$ 作用于固定的 $a,b,k$ 多项式输入，系数为非负次的 $\epsilon$ 多项式。此处仍满足强极限稿的波条件。对两楔磁波只是将两边测试同时微分。对有界算子的推进 Gaussian，将平移导数移至原紧局域的光滑群卷积，系数为实推进参数的有限个指数。乘 Gaussian 后每项仍为同宽度、平移了中心的 Gaussian，可把这一固定推进吸收入原紧局域算子，且保持楔。原能量型极限逐项适用，余下正是 $H_F$ 对横向平移的相同导数及 $[b,H_F]=0$。亦可由共同平移的分布导数识别极限，证得 (2)。

对 $P=(u,v,y)$，有
$$
 \boxed{\begin{aligned}
       &(\partial_v-\epsilon^2\partial_u)^m\partial_y^j
                  \langle T_G\phi,\varphi(P)T_F\psi\rangle\\
       &\qquad\qquad\longrightarrow
               \partial_v^m\partial_y^j
                  \langle H_G\phi,\varphi(P)H_F\psi\rangle .
 \end{aligned}}                                                     \tag{3}
$$
$\varphi$ 为真实时间磁场，函数按下述连续代表。收敛对任意平移的固定长度横区间有同一上盖，且在全部 $P$ 上一致。

证明先对 $y$ 用固定长度区间中的任意 $L^2$ 窗。磁线型由[能带界 (2)–(3)](pair.md)在两槽 $\mathcal E_s$ 上连续，选 $\max(\beta/4,\delta)<s<1/2$，常数不依赖线的位置。利用共同平移协变，左侧每个微分可按分布移到两端。纵向取 $d_\epsilon$，横向取 $-k$，真空平移相位决定系数 $i$，首槽按反线性处理。由 (2) 逐项收敛，误差一致于位置和窗的二次单位球。故在横区间的 $L^2$ 上收敛，取再高一阶横向导数也收敛。由一维 Sobolev 即得一致的点收敛。两槽的 $\mathcal E_{1/2}$ 上盖还给任意共同平移 $q$ 作用时的差至多 $C|q|^{1/2-s}$，因为锥谱上各动量都由 $A$ 控制。横向再用一次相同论证，得点函数在三方向连续。该代表在高阶图上等于通常的紧带点核延拓，可先对两槽作联合谱截断再用所给上盖。此处的长方向仅对 $\partial_v-\epsilon^2\partial_u$ 有任意次控制，未对原法向 $\partial_u$ 声称同阶界。

## 一次速度的下一阶

由同一原能量型极限，前稿[一次速度 (3)](null.md)中的余项还可保留第一系数，
$$
 \boxed{\begin{aligned}
   &\lim_{\epsilon\downarrow0}
        \tau\langle L_G\phi_\epsilon,
          ([A,L_F]-iL_{\partial_x F})\psi_\epsilon\rangle\\
   &\qquad=
      \langle\sqrt a\,H_G\phi,\sqrt a\,H_F\psi\rangle
                       -\langle H_G\phi,H_F a\psi\rangle .
 \end{aligned}}                                                     \tag{4}
$$
确实将左侧搬回固定槽后恰为 $\langle T_G\phi,[a,T_F]\psi\rangle$。第一项用两枚 $\sqrt a$ 的强收敛，第二项用普通强收敛。这里在取极限前减掉的是同一次推进下的平移动量项。

**边界。** (1) 是同一次推进下的两槽极限，并未使 $B[0,0]$ 成为 Hilbert 空间上的有界算子。若 $F(0,\cdot)$ 在两横窗上都为零，由[双磁共轭 (1)](curve.md)可将相应剖面酉在右侧两槽间移过磁场。若想将两枚 $H$ 放在同一槽，仍须核对图域。
