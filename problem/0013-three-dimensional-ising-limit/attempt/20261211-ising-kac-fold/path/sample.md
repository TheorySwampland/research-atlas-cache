# 互离位置的光向取样

沿用[有序乘积 (1)–(5)](product.md)、[互离通量 (1)–(8)](tensor.md)、[任意阶上盖 (1)–(9)](power.md)和本端[两位置 (1)–(5)][boost]的候选前提。固定一条实际磁切线，取 $\psi$ 在物理能量 $A$ 的固定有界谱段，$u=B_\epsilon^*\psi$，$\tau=\sqrt2\epsilon$。$E_\epsilon=\tau B_\epsilon A B_\epsilon^*=b+\epsilon^2a$，$b$ 与光向位置剖面 $\lambda$ 在同一交换谱。以 $x$ 表推进方向、$y$ 表横坐标，真面位置写成 $Y=(x,y)$。$\lambda_0$ 是把 $\lambda$ 放到直线 $x=0$ 的概率。写 $G_h=\int h\,d\lambda_0$，$H_h=bG_h$。

令 $\mathcal O_m$ 为 $m$ 份真面位置两两不重合的开集。$m$ 阶记录导数在该处给出正测度
$$
       d\nu_{m,\epsilon}^\psi
            = \tau^m E_\pi\!\left[|C_Su|^2\,dM_S\right],
                       \qquad |S|=m .
$$
核由[互离通量 (6)](tensor.md)的弱导数和[任意阶上盖 (1)](power.md)定义。$\nu_{m,\epsilon}$ 在每个紧集有一致的质量上盖。$m=1$ 时是梯度平方，$m=2$ 是条件三点核的模平方，$m=3,4$ 分别对应条件四点、五点累积量的模平方。

## 结论

对 $1\le m\le4$，$F\in C_c(\mathcal O_m)$，
$$
 \boxed{\qquad
        \lim_{\epsilon\to0}\int F\,d\nu_{m,\epsilon}^\psi
          =\left\langle b^{m/2}\psi,
              \left(\int F\,d\lambda_0^{\otimes m}\right)b^{m/2}\psi
            \right\rangle .
 \qquad}                                                           \tag{1}
$$
$\lambda_0^{\otimes m}$ 在同一份光向剖面上取乘积。$\psi$ 在右式中须按谱配对，不能把各个 $G$ 先分别取期望再相乘。该式不补对角质量。若 $m>4$，任取 $B\ge1$ 使 $\psi$ 支在 $b\le B$，则 $\nu_{m,\epsilon}^\psi$ 的每一局部弱聚点 $\nu_m^\psi$ 满足
$$
 \boxed{\quad
       \int_{\mathcal O_m} F(Y_1,\ldots,Y_4)\,d\nu_m^\psi
            \le B^{m-4}\left\langle b^2\psi,
               \left(\int F\,d\lambda_0^{\otimes4}\right)b^2\psi
                                        \right\rangle ,
                 \qquad F\in C_c(\mathcal O_4),\quad F\ge0 .
 \quad}                                                            \tag{2}
$$
特别每阶极限总质量有限，且只取 $x_i=0$ 的位置。式 (2) 也适用于任选四个不同下标。

## 两个新位置

先处理 $m=j+2$，$j=1,2$。取 $S$ 有 $j$ 个标签，实光滑紧支 $h_i,f,g$ 的支撑两两有正距。令
$$
                     u_f=\tau L_f u,\qquad u_g=\tau L_g u .
$$
由[互离通量 (5)](tensor.md)和[任意阶上盖 (1)–(5)](power.md)，
$$
 \boxed{\quad
       \int h_S f(Y_{j+1})g(Y_{j+2})\,d\nu_{j+2,\epsilon}^\psi
          =\tau^j\langle C_S u_f,C_S u_g\rangle_{S,h}
                                   +O(\tau^{1-\rho-\delta}) .
 \quad}                                                            \tag{3}
$$
这里 $0<\delta<1-\rho$ 可任取，常数依赖片、窗及固定输入谱段。事实上 (3) 对每个固定 $j$ 均成立。取 $N=C/\tau$ 覆盖 $u$ 的谱段。该通量式中 $T_{f,S}$ 与 $C_S L_f$ 相差 $2R_{f,S}$，两者范数至多 $C N^{1+j/2}$，差至多 $C_\delta N^{j/2+\rho+\delta}$。右侧 $k$ 项在分离紧片上可把 $k$ 按常数上盖，对两份 $C_{Sx},C_{Sy}$ 用 Cauchy，最多多一份质量。按[任意阶上盖 (3)](power.md)取 $W=M_*$，该项花 $C_\delta N^{j+1+\rho+\delta}$。乘 $\tau^{j+2}$ 得 (3)。有号权可用正负分解，或用更大光滑非负权控制。

把 $u_f=B_\epsilon^*\phi_{\epsilon,f}$ 带入，$\phi_{\epsilon,f}=\tau B_\epsilon L_f B_\epsilon^*\psi$。由[有序乘积 (1)](product.md)，
$$
          \phi_{\epsilon,f}\longrightarrow H_f\psi,\qquad
              E_\epsilon\phi_{\epsilon,f}\longrightarrow b H_f\psi .
$$
$j=1$ 直接应用[有序乘积 (4)](product.md)，右端的极限为 $\langle b^{3/2}\psi,G_f G_g G_{h_1} b^{3/2}\psi\rangle$。$j=2$ 时，对固定 $A$ 能带输入，本端[两位置 (2)–(3)][boost]已得互离片上 $C_{12}$ 的极限。它也可应用于上述变输入。确实对任意 $w\in\operatorname{Dom}A$ 在两个互离紧片的积 $Q$ 上有
$$
                   \|C_{12} w\|_Q\le C_Q\|(1+A)w\|_2 .
$$
除 $D_2 D_1 w$ 的联合型上盖以外，只需估计 $c_H D_1 w$。$c_H$ 有确定上盖，[任意阶上盖 (3)](power.md)配 $W=M_*$ 得其对输入 $E_T w$ 的代价至多 $C T^{(1+\rho+\delta)/2}\|E_T w\|_2$，按二幂求和即可。于是
$$
         \tau\|C_{12}(B_\epsilon^*\chi)\|_Q
                     \le C_Q\|(1+E_\epsilon)\chi\|_2 .
$$
将 $H_f\psi$ 截到 $A\le R$，与 $\phi_{\epsilon,f}$ 在该图中作差，先 $\epsilon\to0$ 再 $R\to\infty$ 的误差趋零，同[有序乘积 (5)](product.md)的证明。对 $g$ 一样处理。因此 $j=2$ 的极限为 $\langle b^2\psi,G_f G_g G_{h_1} G_{h_2} b^2\psi\rangle$。

这给出三次和四次的 (1)。第一次由[本端大推进 (1)][boost]，第二次由该稿 (2)–(3)。紧支连续测试由互离的乘积窗逼近，在每个紧支上先取有限个互离矩形覆盖，再用乘积函数的一致逼近及[任意阶上盖 (1)](power.md)。

## 逐级边际

取固定 $j\ge1$，$S$ 的 $j$ 个片有正间隙，$h_i$ 是支于各片的光滑平方，值在 $[0,1]$。$0\le g\le1$ 支在与全部片互离的紧集。在[互离通量 (4)](tensor.md)中取 $f_0$ 在 $g$ 支撑为一。同[任意阶上盖 (8)–(9)](power.md)，各局部项的实部在去掉非负平方后至少是 $-C_\delta N^{j+\rho+\delta}$，其中 $\delta$ 取 $0<\delta<1-\rho$，必要时在该稿用更小的损失。远项用通量式 (3)，故
$$
     \int h_S g(Y_{j+1})\,d\nu_{j+1,\epsilon}^\psi
        \le \tau^j\Re\langle C_S u,C_S(B_\epsilon^* E_\epsilon\psi)
                                                  \rangle_{S,h}
                             + O(\tau^{1-\rho-\delta}).             \tag{4}
$$
以 $b\psi$ 替换 $E_\epsilon\psi$ 只花 $O(\epsilon^2)$，因为 $a\psi$ 在固定紧能带内。右侧主项由 Cauchy 上盖为
$$
          \left(\int h_S\,d\nu_{j,\epsilon}^\psi\right)^{1/2}
          \left(\int h_S\,d\nu_{j,\epsilon}^{b\psi}\right)^{1/2}.
$$

给定任一序列，可对所需各阶及有限组 $b^i\psi$ 同时取局部弱子列，得到 $\nu_j^\phi$。于是对非负 $F\in C_c(\mathcal O_j)$，
$$
 \boxed{\quad
      \int_{\mathcal O_{j+1}} F(Y_1,\ldots,Y_j)d\nu_{j+1}^\phi
      \le\left(\int F\,d\nu_j^\phi\right)^{1/2}
            \left(\int F\,d\nu_j^{b\phi}\right)^{1/2}.
 \quad}                                                            \tag{5}
$$
说明如何逼近新增位置。左侧先乘连续的紧截断，要求最后一位置留在大圆盘内且离前 $j$ 个位置至少 $d>0$。对 $F$ 取细网格的非负乘积光滑平方单位分割，用各片上的上确界作系数。片宽远小于 $d$ 及原有间隙，每组片都可另取光滑 $g$，在截断容许的最后一位置上等于一，在各片附近为零。逐项应用 (4) 再对这些项作 Cauchy，右侧为两份相同网格上盖的积分几何平均。送片宽到零，上盖一致趋于 $F$。最后按大圆盘和 $d$ 穷尽，用单调收敛即可。

从 (1) 的四次开始归纳应用 (5)，在 $b\le B$ 上可用 $b^2\le B^2$ 估计含 $b\phi$ 的四次配对。对在新增位置上无紧支的测试先内截断再单调穷尽，得 (2)。各阶测度的置换对称性给最后的支撑断言。任意阶的上盖没有同时证明任意阶的等号，也没有断言每阶在对角外达到全部质量。

[boost]: ../mirror/boost.md
