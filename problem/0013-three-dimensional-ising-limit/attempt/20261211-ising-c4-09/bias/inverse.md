# 以当前磁响应的倒数作揭示速度

本端 ising-c4-09，Lacia。取任意有限个互异自旋 $\sigma_i=\pm1$ 的满支撑边际。先验可为任意有限铁磁 Ising 或其真实无限体积自由态的有限边际，允许额外的有限支撑实场。用到的条件是该边际加任意实场、再固定任意一些站时仍有正关联，以及[三阶式](../third.md)在同样的条件下以原宿主零场核作上盖。在有限表上可用硬钉极限得到后者。本页的常数可依赖表，标明统一者除外。

## 选择速率并处理确定的站

给定正权 $w_i$，取 $H=\sum_i w_i\sigma_i$。记后验条件协方差为 $C_t$，其自旋矩阵也写 $C_t$，置

$$
 d_i(t)=C_t(\sigma_i,H),\qquad
 V_i(t)=C_t(\sigma_i,\sigma_i),\qquad W=\sum_i w_i .
$$

在尚未确定的各站以独立布朗噪声给出观测

$$
 dY_i=q_i\sigma_i\,dt+\sqrt{q_i}\,dW_i,\qquad
                     q_i=w_i/d_i(t).                              \tag{1}
$$

已确定站的值保留在后验，速率置零。由正关联及给定单站的两值公式，

$$
                      w_i V_i\le d_i\le W V_i .                    \tag{2}
$$

在有限观测场下每项未定站方差严格正，后验为未定站实场 $Y$ 的指数倾斜。系数局部 Lipschitz，先停在场和精度的有界集即可使用[退出稿的后验推导](exit.md)。若有限时刻有站的积分精度趋无穷，$Y_i/\int q_i$ 趋于该站真实自旋，由布朗鞅强律。剩余精度有界的各站中，场以有限值收敛。固定全部已经确定的值，余站的后验正是初始条件边际加这些有限场。可在极限处继续观测，至多移去表中站数次。若所有积分精度保持有界，则所有场有有限极限，故在有限时间不能以其它方式爆破。分段构造只保留已定值和未定站报告，不将发散的场当作有限实数。

以下所有条件矩在这些拼接处连续。对任何有界 $U$，$dE_t U=\sum_i\sqrt{q_i} C_t(U,\sigma_i)\,dI_i$，$I_i$ 为创新布朗运动。确实局部公式可延到拼接点，$|C_t(U,\sigma_i)|\le\|U\|_\infty V_i$ 且 $q_iV_i\le1$，所以二次变差在有界时间可积。各站实际在有限时间确定。设 $m_i=E_t\sigma_i$，$\tau_i$ 为其首次取到 $\pm1$ 的时间。确定前

$$
 d[m_i]_t\ge q_i V_i^2\,dt\ge (w_i/W)V_i\,dt.
$$

二值熵 $s(m)=-\sum_\pm (1\pm m)\log((1\pm m)/2)/2$ 在内部有 $s''(m)=-1/(1-m^2)$。停在 $|m_i|\le1-\epsilon$ 的内区，取期望后送 $\epsilon\downarrow0$，得 $E\tau_i\le 2W\log 2/w_i$。

## 所有读数的同一衰减

对任意有界表读数 $U$，

$$
      \boxed{\qquad
          e^t C_t(U,H)\ \text{是鞅},\qquad
          E C_t(U,H)=e^{-t}C_0(U,H).
                 \qquad}                                         \tag{3}
$$

若有额外的未观测自旋，可先取给定全表后的条件期望。证明是负漂移恰为

$$
 \sum_j q_j C_t(U,\sigma_j)C_t(H,\sigma_j)
         =\sum_j w_j C_t(U,\sigma_j)=C_t(U,H) .
$$

已经确定的站在后两式中均给零。局部鞅在每个固定有限时间段有界。式 (3) 同时适用于全部 $U$，因此也给出同一停止规则下的平均协方差核，停时有界即可。不能把 $t$ 直接送到全表确定的无界停时，非零的鞅一般没有一致可积性。

任取非负系数磁窗 $F$，固定 $G=\operatorname{Cov}_{\rm zero}(F,H)>0$，$Z_t=C_t(F,H)/G$，则 $0\le Z_t\le1$ 且

$$
  dZ_t=-Z_t\,dt+dN_t,\qquad
      d[N]_t\le4 Z_t(1-Z_t)\,dt .                                 \tag{4}
$$

这是[退出稿 (2)](exit.md)在速率 (1) 下的应用。特别地，零场起步时

$$
     EZ_t=e^{-t},\qquad
     EZ_t^2\le(4e^{-t}+e^{-6t})/5 .
$$

末式由 $(E Z_t^2)'\le4 E Z_t-6 E Z_t^2$ 得到。单站磁窗只有一站受观测且与 $H$ 成比例时为等号。

## 矩阵单调性

记 $D_t=\operatorname{diag}(d_i/w_i)$，$D_t^+$ 是只在正值取倒数的对角阵。置

$$
         K(t)=e^t E C_t,\qquad
         P(t)=D_0^{-1/2}K(t)D_0^{-1/2}.
$$

所有量只在初始的有限表上，不作空间齐次假设。则

$$
 \boxed{\quad
 K(t)w=C_0w,\qquad 0\preceq P'(t)\preceq P(t)-P(t)^2,\qquad
                     \lim_{t\to\infty}P(t)=I.
       \quad}                                                      \tag{5}
$$

因此 $e^t(P(t)^{-1}-I)$ 半正定非减。此为实际磁化率的矩阵式，未对不同先验声称同一演化方程。

第一式由 (3) 得到。逐路径有

$$
        0\preceq C_t\preceq D_t,\qquad
 x^\mathsf T(D_t-C_t)x=
      \tfrac12\sum_{ij} (C_t)_{ij}w_iw_j
                    \left(\frac{x_i}{w_i}-\frac{x_j}{w_j}\right)^2 .
$$

因而 $C_t D_t^+ C_t\preceq C_t$。后验协方差的漂移给

$$
  K'(t)=e^t E(C_t-C_t D_t^+ C_t)\succeq0 .
$$

在确定站出现的时刻，$C_{ij}C_{jk}/d_j$ 由 $V_j/w_j$ 上盖，故上式连续。另一方面

$$
 e^t E(C_t D_t^+ C_t)\succeq K(t)D_0^{-1}K(t)
$$

由逐路径矩阵 $\bigl(\begin{smallmatrix}C_tD_t^+C_t&C_t\\ C_t&D_t\end{smallmatrix}\bigr)\succeq0$ 取期望后用 Schur 补，注意 $e^t E D_t=D_0$。这给出 (5) 的微分上界。初始满支撑使 $P(0)$ 可逆。直接求导给最后的非减性。还有逐时的精确方差恒等式

$$
 e^t E(C_t D_t^+ C_t)-K D_0^{-1}K
   =e^t E\left[(C_t-K D_0^{-1}D_t)
                   D_t^+(C_t-D_t D_0^{-1}K)\right].
                                                                    \tag{6}
$$

## 对角极限

固定有限表，存在 $\rho<1$，使任意后验任意两枚不同未定自旋的相关系数至多 $\rho$。事实上，固定其余所有站时，两自旋的条件优势比由初始表的正概率范围控制。对只给定其中一站 $i$ 的另站 $j$，以 $Y_j$ 为额外实场，其正概率赔率在 $[c e^{2Y_j},C e^{2Y_j}]$，因为完全条件下也在此区间。故 $\operatorname{Var}_t(\sigma_j\mid\sigma_i)$ 对任一 $i$ 的符号至少为 $c' V_j$。由全方差分解和二值回归即得。固定最近邻原格时，$c,C$ 可只用入射键强之和确定，任意初始固定实场并入 $Y_j$。

以下省略下标 $t$。由给定 $\sigma_i$ 后的正关联，

$$
 d_j-C_{ij}d_i/V_i
    = E_t\operatorname{Cov}_t(\sigma_j,H\mid\sigma_i)
    \ge w_j(V_j-C_{ij}^2/V_i)\ge c' w_j V_j
                       \ge c'(w_j/W)d_j .
$$

于是借 (2)，对活动的 $i$ 有

$$
 \begin{aligned}
  (C-CD^+C)_{ii}
       &=\sum_{j:\,d_j>0} w_j C_{ij}
                       (V_i/d_i-C_{ij}/d_j)\\
       &\ge \frac{c'\min_j w_j}{W^2}\sum_{j\ne i} w_j C_{ij}.
 \end{aligned}
$$

非活动时同样成立。故 $K_{ii}'(t)\ge c' w_i(\min_j w_j) W^{-2}((D_0)_{ii}-K_{ii}(t))$，用到 $Kw=D_0w$。因此对角线指数趋于 $D_0$，非对角非负且由同一行恒等式趋于零，证毕。输入的 $c'$ 可统一，所示指数却随站数增长退化。

## 末端半差

对任意表读数 $U$，令 $\partial_i U=(U(\sigma^{i,+})-U(\sigma^{i,-}))/2$。有

$$
 \boxed{\quad C_0(U,H)=
   \lim_{t\to\infty} e^t\sum_i w_i E[V_i(t)\partial_i U(\sigma)] .\quad}    \tag{7}
$$

给定报告、再给定 $\sigma_i$ 的两种符号，余表可作有序耦合。故两个条件律的总变差至多 $\sum_{j\ne i}C_{ij}/V_i$，由各站变号概率求和。分别把它们换回未给定 $\sigma_i$ 的其余自旋边际，可得

$$
   |C_t(U,\sigma_i)-V_i E_t\partial_i U|
                        \le 2\|U\|_\infty\sum_{j\ne i} C_{ij}.
$$

乘 $e^t w_i$ 后取期望相加，(3) 和 (5) 给 (7)。这给出一种确定的正梯度近似表示。其权只涉及原格在真实独立噪声下的后验方差。与 t13s [典型梯度的限制](../../20261211-tangent-uniqueness/fk/flow.md)及 t13v [逐幂反例](../../20261211-ising-kac-fold/extremal/gradient.md)相容，$e^t V_i$ 的均值可非零而在未加权概率下几乎必然最终为零。下一步要控制两种格距的**联合**读数。
