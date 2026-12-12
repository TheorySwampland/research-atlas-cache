# 从实时间局域性到真面梯度的四次远尾

**ising-05 第四批，Lacia，2026-12-12 UTC，条件证明。** 用[平方标定 (1)、(8)](square.md)、[无穷远挖孔 (9)](../evolution/infinity.md)、[全记录相对影响 (1)](../oscillation.md)、[平面二阶矩 (1)–(2)](../second.md)、t16x [实时间面乘法 (1)–(5)](../../20261211-ising-kac-fold/modular/energy.md)及下引候选输入。以下是真实切线的条件读数。全篇 $A$ 为正时间能量，$\Omega=1$，$P_z=e^{-zA}$，$\nabla$ 是[角分解 (3) 前](../boost/spin.md#真面角分解)的能量等距映射，$\|\nabla u\|=\|A^{1/2}u\|$，位置变量为 $y\in\mathbb R^2$。记 $1_R$ 为环带 $R<|y|<2R$ 的示性函数。

## 结论

有固定整数 $D$ 和连续 Schwartz 半范数 $p$，可对所有实际切线统一，使下列结论成立。

* 设 $F$ 是真面上单位方片内的任一有界乘法算子，$T(z)=10+|z|+(\Re z)^{-1}$。则
$$
   \boxed{\qquad
         R^2\|1_R\nabla P_z F\Omega\|
                    \le C T(z)^D\|F\|_\infty ,
            \qquad R\ge1,\quad \Re z>0 .
   \qquad}                                                         \tag{1}
$$

* 对任意实时间磁波 $\zeta_\varphi=\phi(\varphi)\Omega$，$\varphi\in\mathcal S(\mathbb R^{1+2})$，有
$$
   \boxed{\qquad
         \int_{|y|>R}\|(\nabla\zeta_\varphi)(y)\|^2\,d^2y
                   \le R^{-4}p(\varphi)^2,\qquad R\ge1.
   \qquad}                                                         \tag{2}
$$

[单磁粗界 (3)](packet.md)只使用了二次矩。这里先用两种时间次序在类空区的粘合，再利用小磁窗的平方标定速率。只把标定中的正实高度改成复高度，不能直接用条件概率上盖。

## 外部面记录和两端振幅

沿用平方标定稿的平滑正磁窗 $A_h^y$，半宽和高度均与 $h$ 可比，磁权为 $1/g(h)$。令 $u_h^y=E[A_h^y\mid\xi]$，同一字母也记对应乘法。令 $\mathcal O$ 为去掉半宽 $S$ 的原点方片后剩余的面记录。若
$$
       |y|\in[R,2R],\qquad 0<h\le1\le S,\qquad S<cR,
$$
其中 $c$ 固定充分小，则对任意与 $\mathcal O$ 乘法对易的有界算子 $B$，
$$
     \boxed{\qquad
        \|[B,u_h^y]\Omega\|\le
                           C\|B\|\, h^{3/2}S^{3/2}R^{-3}.
     \qquad}                                                       \tag{3}
$$

先在原格给出所需的条件振幅。以原点为心取半宽 $2S$ 的侧顶壁。给出该壁后 $A_h^y$ 的条件预测只读方片以外的原有底面及该壁。故任意改变方片内图样对 $u_h^y$ 的影响至多为壁图样改变造成的预测振幅 $D_{\rm out}$，后者只读外部底面。用固定充分小的 $\lambda>0$，使以 $y$ 为心半宽 $\lambda R$ 的小半盒和中心半盒分离。将 $A_h^y$ 投到小半盒的侧顶壁，减最小值，所余振幅 $U$ 只读小半盒内底面。此振幅按[二阶矩 (1)](../second.md)和正窗三角不等式有 $E U^2\lesssim(h/R)^3$。

在一份任意固定的完整底面上，应用[全记录相对影响 (1)](../oscillation.md)于上述投影，以 $2S$ 为内半径、$\lambda'R$ 为外半径，$\lambda'$ 固定充分小，$S/R$ 还可缩小。小半盒底面固定后，投影是侧顶壁记录的函数，减最小值后上确界至多 $U$。因而
$$
   D_{\rm out}\le C U\, b_\xi(2S,\lambda'R)
              \le C U\, a_{z_{2S}}(\lambda'R)/g(2S).
$$
第二式用[贴壁 (1)](../wall.md)，$a$ 为轴点侧顶振幅，$z_{2S}$ 在中心上方高度 $2S$。末项的第二个因子只读近中心底面，其平方期望至多 $C(S/R)^3$。两处底面相对距离固定充分大，可按[相对表 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)分开，故
$$
            \|D_{\rm out}\|_2\le C h^{3/2}S^{3/2} R^{-3}.
$$
这里 $D_{\rm out}$ 对每份填法都相同，用到 $b_\xi$ 的上盖可以依赖填法。右边不直接作为连续场的外部乘子。

具体令 $u=u_h^y$，$r=u-E[u\mid\mathcal O]$。格上由 $|r|\le D_{\rm out}$ 得，对所有非负有界底面测试 $l$，
$$
       E[l|r|]\le C h^{3/2}S^{3/2}R^{-3}
                                      \|E[l\mid\mathcal O]\|_2 .
$$
由[整面和挖孔面强收敛 (2)](../../20261211-tangent-uniqueness/fk/subplane.md)在固定几何传到真实切线。先取有限窗连续柱，再按二次逼近及正截断推广到一般非负测试。代 $l=|W|\cdot|B\Omega|$，$W\in L^2$，则
$$
         E[|B\Omega|^2\mid\mathcal O]\le\|B\|^2,\qquad
         \|E[l\mid\mathcal O]\|_2\le\|B\|\|W\|_2
$$
由 $B$ 与所有外部事件投影对易和条件 Cauchy。故 $r B\Omega$ 有 (3) 的上盖，$Br\Omega$ 也有同样的上盖。由于被减掉的乘法与 $B$ 对易，证得 (3)。$u$ 本身有界，可在 $A_h^y$ 外放固定倍率的清洁壳，或用相对表对离面距离与直径可比的内点组直接估计。

## 复高度的有界磁窗

以下取 $\|F\|_\infty\le1$。写 $A_h^y$ 为正时间 $a$ 上的面磁片 $G_a$ 按一份概率权 $d\omega_h(a)$ 的平均，$a\asymp h$。每片磁权为 $1/g(h)$，空间半宽 $O(h)$，可固定使用乘积形状的参考窗。先将 $G_a$ 截断至 $|G_a|\le h^{-1}$，记为 $H_a$。由 Wick、磁二点上盖和内片对零面的相对密度比较，
$$
        \left\|E[|G_a-H_a|\mid \xi]\right\|_\infty
                                    \le C e^{-c/h^2}.              \tag{4}
$$
这里 $G_a,H_a$ 在高度 $a$ 观测。未条件化的片有共同 Gaussian 尾，因为归一片的二点积分一致有界。相对表可直接用[片迹稿的分离比较](../../20261211-tangent-uniqueness/fk/subplane.md#两个条件比较)。下文算子式中 $H_a$ 表移至零时的同一乘法。

在右半圆盘 $\Re z>0$、$|z|<c_0R$，$c_0$ 固定充分小，定义
$$
       C_h(z;y)=
          \int\begin{cases}
              P_z F P_{a-z} H_a\Omega,&0\le\Re z\le a,\\
              P_a H_a P_{z-a} F\Omega,&a\le\Re z
             \end{cases}d\omega_h(a)
               -\widehat u_h^y P_z F\Omega,\quad
       \widehat u_h^y=\int P_a H_a\Omega\,d\omega_h(a).
$$
最后使用 $\widehat u_h^y$ 的乘法。对每个 $a$，在 $z=a+i\tau$ 两式分别为
$P_a F(-\tau)H_a\Omega$ 和 $P_a H_a F(-\tau)\Omega$，其中 $F(-\tau)=P_{i\tau}F P_{-i\tau}$。两支撑严格类空，由[实时间局域性 (5) 后](../../20261211-ising-kac-fold/modular/energy.md)相等。两边连续，故由 Morera 粘合全纯。对 $a$ 积分仍是全纯，范数至多 $2h^{-1}$。在直径上
$$
                C_h(i\tau;y)=[F(-\tau),\widehat u_h^y]\Omega .
$$
取 $S=3+2|\tau|$，令 $c_0$ 更小，$R$ 充分大。此算子 $F(-\tau)$ 与相应外部面乘法对易。由 (3)–(4)，对 $0<h\le R^{-1}$ 且 $d(h)$ 是平方标定稿的系数，
$$
       \left\|\frac{R^3 d(h)^{1/2}}{(1+i\tau)^2}
                                  C_h(i\tau;y)\right\|\le C .
$$
在圆弧上同一表达式以 $z$ 代 $i\tau$ 后上盖为 $C R^3 h^{-5/2}$。圆弧的调和测度在 $|z|\le c_0R/2$ 时至多 $C|z|/R$，可用 $\Re(4\arctan(z/(c_0R))/\pi)$。由两常数定理，
$$
   R^3d(h)^{1/2}\|C_h(z;y)\|
         \le C(1+|z|)^2
                      \exp\big(C(|z|/R)\log(R/h)\big)
                         \qquad(|z|\le c_0R/2).
                                                                    \tag{5}
$$

## 两个高度变量分别延拓

给定目标 $z_0$，写 $T=T(z_0)$。取固定充分大的 $B$，用同一个区域
$$
       \mathcal D=\{z:\Re z>1/(2T),\quad |z-1/(2T)|<BT\}.
$$
在 $\mathcal D$ 内沿 $[1,2]$ 切开。从 $z_0,\bar z_0$ 看去，线段的调和测度都有下盖 $c T^{-3}$，落在线段时取一。说明这个次数。将左直径平移至虚轴，相应点写成 $w$，实线段为 $I=[1-1/(2T),2-1/(2T)]$。半平面的 Green 势
$$
               G(w)=\int_I\log |(w+v)/(w-v)|\,dv
$$
在全半平面有共同上盖，线段上的对数奇点可积。且 $G(w)\ge c\Re w/(1+|w|^2)$，在 $|w|=BT$ 上有 $G(w)\le C\Re w/(BT)^2$，用 $|w+v|^2=|w-v|^2+4v\Re w$ 即得。减去后一线性函数并除以共同上盖，由最大原理给所需下界。

对两个独立复变量定义
$$
 \begin{aligned}
      E_R(z,w)&=R^4\langle 1_R\nabla P_{\bar z}F\Omega,
                                     1_R\nabla P_w F\Omega\rangle,\\
      U_{R,h}(z,w)&=R^4d(h)\int_{R<|y|<2R}
                \langle C_h(\bar z;y),C_h(w;y)\rangle\,d^2y .
 \end{aligned}
$$
第一槽共轭，两函数都对 $(z,w)$ 全纯。在 $[1,2]^2$ 上，两个正实高度的 $C_h$ 就是给定真面后的条件协方差，因半群作时间有序预测。由 (4) 换回原磁窗的误差指数小，应用[平方标定 (1)](square.md)得
$$
               |E_R-U_{R,h}|\le C R^6 h^\eta .                    \tag{6}
$$
常数和幂对这里的单位支撑、实高度紧段及单位上确界统一。确实平方标定稿中的半环分离取共同正间隔，法向能量的局部连续模取固定高度的分离壳上盖。复 $F$ 用实虚部极化。

现在设
$$
           M=C_* T^6,\qquad h=R^{-M},\qquad R\ge C_{**}T^{10},
$$
先定 $C_*$ 足够大，再定 $C_{**}$。在 $\mathcal D$ 上，(5) 的指数至多 $C(1+M)T\log R/R$，一致有界。故在 $\mathcal D^2$，
$$
           |U_{R,h}|\le C T^4,\qquad |E_R|\le C R^4 T .
$$
后式只用能量总量及 $\|A^{1/2}P_z\|\le C(\Re z)^{-1/2}$。以 $C R^6$ 作差的公共上盖，先固定第二变量为实线段上的点，对第一变量用 (6) 和两常数。再固定第一变量为 $\bar z_0$，对第二变量同样做一次。两次调和测度相乘，得到
$$
          |E_R(\bar z_0,z_0)-U_{R,h}(\bar z_0,z_0)|
                   \le C R^6 h^{c\eta T^{-6}}\le C.
$$
其中 $c$ 可小于前面的常数平方。因 $E_R(\bar z_0,z_0)$ 正是所求的平方，得到大 $R$ 段的 (1)。剩余 $R\le C_{**}T^{10}$ 用总量上盖即可。这里 $h$ 是针对 $R,z_0$ 选择的一枚极小而固定的窗。未将 (5) 在保持 $R$ 不变时直接送 $h\downarrow0$。

## 零面磁乘法

若 $f$ 为实光滑面窗，支在一个以原点为心的充分小固定方片，$\|f\|_\infty\le1$，则 (1) 也可将 $F\Omega$ 换为 $\xi(f)$，允许增大 $D$。取 $K=1,2,4,\ldots$，令 $F_K=\xi(f)\mathbf1_{\{K\le|\xi(f)|<2K\}}$，小于一的部分用 (1)。对 $1\le t\le2$，
$$
             R^2\|1_R\nabla P_t F_K\Omega\|
                                \le C e^{-c K^2}.
$$
将高度 $t$ 的读数先投至包住小片的固定清洁壳，整个壳与零面保持正距。内外相对表及 Wick 尾给投影的上确界至多 $Ce^{-cK^2}$。由[锐面分隔 (1)](../../20261211-tangent-uniqueness/fk/sharp.md)保持零面预测，再用[平方标定 (8)](square.md)对远位置的六次上盖，或直接对该壳代表用 (1) 的实高证明。固定有界的 $R$ 也可用总量及 Wick 尾。

对向量 $R^2 1_R\nabla P_z F_K\Omega$ 在上节的 $\mathcal D$ 上用 (1) 的粗界 $C K T^D$ 和实段上的上盖，直接应用一次两常数，得目标处上盖
$$
                 C K T^D \exp(-cK^2 T^{-3}).
$$
相加后只需再付 $C T^{3/2}$，与 $P_{z_0}$ 的能量图连续性一起给所需结论。复 $f$ 分实虚部。平移后以面窗中心计算同一结论。将整个平面以固定小片光滑分割，对中心距原点小于 $R/2$ 的片用有限个可比环带，对其余片用能量总量及 $R^2\le C(1+|x_{\rm center}|)^2$。因此存在一个固定的空间 Schwartz 半范数 $p_0$，使
$$
        R^2\|1_R\nabla P_z\xi(f)\|
                        \le C T(z)^D p_0(f).
                                                                    \tag{7}
$$

## 实时间边界

对实时间 Schwartz 窗 $\varphi$，设 $0<u\le1$，
$$
      H_R(u)=R^2 1_R\nabla\int P_{u-it}\xi(\varphi(t,\cdot))\,dt .
$$
这是 $R^2 1_R\nabla P_u\zeta_\varphi$。对任意固定 $n\ge0$，$\partial_u^n$ 均可在时间积分中转为作用于 $\varphi$ 的 $n$ 个 $t$ 导数乘单位相位，因为 $\partial_u P_{u-it}=i\partial_t P_{u-it}$。由 (7)，
$$
        \|H_R^{(n)}(u)\|\le C_n u^{-D} p_n(\varphi)
$$
其中 $D$ 与 $n$ 无关。取 $n>D$，从 $u=1$ 用到 $n-1$ 阶的 Taylor 展开，余项有 $\int_u^1(v-u)^{n-1}v^{-D}dv$ 的统一上盖。于是 $H_R(u)$ 在 $u\downarrow0$ 时有独立于 $R$ 的半范数界。实时间磁波在所有固定能量幂域中，由[实时间磁场 (3)](../../20261211-ising-kac-fold/modular/energy.md)或单磁谱直接得到。故边界值在能量范数中就是原实时间波。把环带平方在二幂半径求和，得到 (2)。

本页的 $D$ 不作优化。估计对每一枚固定 Schwartz 测试统一于远端尺度，尚不能将它对任意趋无穷的 Lorentz 推进视为一致。
