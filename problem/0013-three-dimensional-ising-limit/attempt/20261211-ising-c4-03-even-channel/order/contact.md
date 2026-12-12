# 三次外响应在真面上的一项双线性余量

ising-c4-03，Lacia。版本 1，2026-12-11。固定实际磁切线，记号沿用[有效半径](tail.md)与[球冠表示](cap.md)。下文是条件证明，使用[面片稿 (3)–(8)](../plane/slit.md)的原格输入。结论把外球冠传递中含一枚条件协方差的项定到同一个正半定型 $\mathcal B$。没有证明其标量系数为零。

## 结论

若 $W$ 支在真面 $P$ 开正侧的半径 $R$ 至 $2R$ 的球壳，$\|W\|_\infty\le1$，有[有效半径稿](tail.md)的角消去，则用正侧有界局部读数 $F,G$，有

$$
 \boxed{\quad
 R^3 E[\Gamma_P(F,W)u_G^P]
          =c_R^P(W)\mathcal B(F,G)+O_{F,G}(R^{-\delta}),
 \qquad
 c_R^P(W)=R^3 E[\Gamma_P(A_1,W)u_{A_1}^P].
 \quad} \tag{1}
$$

$|c_R^P(W)|\le C$，$\delta>0$ 可统一选定。允许用正高度磁窗的有界壳替身，$A_1$ 用面片稿的参考窗，$\mathcal B(A_1,A_1)=1$。$F,G$ 可再乘任意固定局部的有界面权，常数仅按总支撑半径及上确界计。式 (1) 不需要假定 $W$ 自身来自相容外响应。

因而对[球冠稿](cap.md)的一列 $W_i$，取子列使 $c_{R_i}^P(W_i)\to c$。在每对固定测试上有

$$
 H(F\theta G)=
   \lim_i R_i^3 E[u_{W_i}^P u_F^P u_G^P]+c\mathcal B(F,G).
 \tag{2}
$$

右边第一项是必要保留的面预测乘积。**未主张 $c$ 只由 $H$ 决定**。

## 同一张面上的近端因子

取固定 $r\ge1$ 包住 $F,G,A_1$，$t$ 充分大，$t\le c_0 R$。记 $D_t$ 为半宽 $t$ 的面片，$V_t G=E[G\mid X_{D_t}]$。先证明

$$
 \left| E[\Gamma_P(F,W)(u_G^P-V_t G)]
      - \mathcal B(F,G)
        E[\Gamma_P(A_1,W)(u_{A_1}^P-V_t A_1)]\right|
                      \le C_{F,G}t^{-3-\gamma}
 \tag{3}
$$

对某个 $\gamma>0$。这一步对 $W$ 无角消去要求。

在原格先把所有物理长度乘同一充分大格宽，以下只写物理单位。按[面片稿](../plane/slit.md)，$S$ 为半宽 $t/16$ 的上半盒侧顶壁，$\nu_\xi$ 为其给定真面 $\xi$ 的边际，$f_F$ 为给定壁与面的 $F$ 预测。取该稿 $s=t/16$ 及远轴参考半径 $t/C$，用 $b$ 表近、远参考的给定面协方差，$P_2=E b^2\asymp_r t^{-3}$，$\pi_2=b^2\pi/P_2$。给定面与 $S$ 后，$W$ 的预测 $w_\xi$ 只读 $S$ 和远端面 $\beta$，因为所有 $t/16$ 内部底面都已被分隔。由面片稿 (3) 及 (6) 前的补表式，

$$
 \begin{aligned}
 \Gamma_\xi(F,W)
   &=\int w_\xi(f_F-u_F)\,d\nu_\xi
      =b[l_F(\alpha)N_W(\beta)+O_r(t^{-\eta})],\\
 u_G-V_tG&=b[l_G(\alpha)D_t^*(\beta)+O_r(t^{-\eta})].
 \end{aligned}
$$

所有括号内因子一致有界，近端 $\alpha$、远端 $\beta$ 隔着半径比为 $t$ 的严格正幂的空环。特别 $N_W$ 只取远侧有号测度与有界壁预测的配对，不需 $W$ 的支撑上界与 $t$ 可比。这里使用两式的 $l$ 是**同一**近端系数，符号已放入 $D_t^*$。由[重权相对混合](../mixing.md)，

$$
 E[\Gamma_\xi(F,W)(u_G-V_tG)]
     =P_2 E_{\pi_2}[l_F l_G]E_{\pi_2}[N_W D_t^*]
                            +O_r(t^{-3-\eta'}).
 \tag{4}
$$

对 $A_1,A_1$ 同式，且 $E_{\pi_2}l_{A_1}^2\asymp_r1$。按面片稿 (7)–(8)，两份近端因子之比与以 $t$ 量级正磁窗为远端的两枚条件协方差乘积之比相差 $O_r(t^{-\eta''})$。这个比值与面片稿的 $\mathcal B(F,G)$ 也只差严格幂。先以固定尺度的磁窗版本用[整面](../../20261211-tangent-uniqueness/fk/sharp.md)及[面片](../../20261211-tangent-uniqueness/fk/subplane.md)强收敛传到切线，再对远端倍率用面片稿的二幂尾和。可先传有界连续柱读数及面片读数，再作统一上界的二次逼近。这样证明 (3)，不要求单独选取 $l_F$ 的切线代表。

## 去掉近面片

[有效半径稿 (1)、(6)](tail.md) 的二幂求和给

$$
       R^3 |E[\Gamma_P(F,W)V_t G]|
                              \le C_{F,G}(t/R)^{d-3}
 \tag{5}
$$

对固定 $3<d<7/2$ 成立。令 $t=R^{1-\rho}$，$0<\rho<\gamma/(3+\gamma)$。把 (3) 乘 $R^3$ 后与两次 (5) 合用，误差至多

$$
 C_{F,G}\big(R^{-\rho(d-3)}+R^{-\gamma+\rho(3+\gamma)}\big),
$$

即得 (1)。系数的有界性由有效半径稿 (2)。再以 (1) 代入该稿 (7) 得 (2)。

## 面权的变化

设 $J$ 为有界局部的真面读数，$u_{JG}^P=J u_G^P$，$\Gamma_P(JF,W)=J\Gamma_P(F,W)$。于是 (2) 的有权版本为

$$
 H(J F\theta G)=\lim_i R_i^3 E[J u_{W_i}^P u_F^P u_G^P]
                                     +c\mathcal B(JF,G).
$$

两侧 $F$ 或 $G$ 等于常数一时 $\mathcal B$ 项消失。相同的 $c$ 适用于任意固定近端面权，不得由此对支撑与远半径同时增长的 $J$ 无代价取极限。版本与上游核验范围同[有效半径稿](tail.md)。
