# 两个标签的半径均值只须渐近定号

沿用[宽度比二的半径段](band.md)的全部记号及前提，另用[首次退出](exit.md)。所有标签都在同一实际原格上读取，$j$ 只控制两份几何的相对位置。令
$$
        D_j^A(X)=\int \frac{s}{H}\,d\mu_{X,j}^A(s)
                          -\int \frac{s}{H}\,d\mu_{X,j}^B(s).
$$
$A$ 是任意非空同尺寸有限正立方并，坐标有理且互离。$B$ 是一枚固定参考立方。记 $\mathcal K$ 为全部实际方差一切线，$T_t=D_{e^t}$。一个足够条件为
$$
  \boxed{\quad
     \forall A\ \exists \epsilon_A\in\{-1,1\},\
     \forall X\in\mathcal K,\qquad
                   \liminf_{j\to\infty}\epsilon_A D_j^A(X)\ge0 .
       \quad}
 \tag{1}
$$
它也必要。无需 $X$ 上的统一误差，也不要求实际出现的任意一个 $j$ 有精确符号。还可只沿任意一列 $j$ 使用，只要相邻项之比趋一。

## 任意两端的极限式

对两枚实际方差一切线 $X,Y$，定义
$$
 \begin{aligned}
         N_A(X,Y)&=\int_0^\infty t e^{-t}P_X^A(t)M_Y(t)\,\rho_Y(dt),
                      & Q_A(X,Y)&=\frac{N_A(X,Y)}{N_B(X,Y)},\\
         \vartheta_A^{X,Y}(dt)&=
             \frac{t e^{-t} P_X^A(t) M_Y(t)}{N_A(X,Y)}\,\rho_Y(dt),
                      & D_A(X,Y)&=\int t\,d(\vartheta_A^{X,Y}
                                                    -\vartheta_B^{X,Y}).
 \end{aligned}
$$
$N_A$ 连续且有正下盖。事实上对 $t\le1$，
$$
       P_X^A(t)\lesssim_A t^a,\qquad M_Y(t)\lesssim t^{-b},\qquad
       \rho_Y([t,2t])\lesssim t^{-b}.
$$
在该段的总上盖为 $C_A t^{1+a-2b}$，幂严格正。大半径用同样的滑动幂及指数尾。这套上盖可乘任意固定正次幂。正紧区间内用磁荷和外域正响应对切线与倍率的联合连续性，以及相应 Stieltjes 测度的弱收敛。于是 $N_A,D_A,Q_A$ 均连续，严格正性按前页 (4) 后 $\rho_Y$ 满支撑用于 $N_A$。

令 $Y_j=D_HX$，其中 $H=j^3$。对[半径段 (5)](band.md#同一径向标度下的比)作换元 $s=Ht$，再用该稿 (2)，得到
$$
 \begin{aligned}
       Z_{X,j}^A
          &=2H A_X(H)^2 N_A(X,Y_j)[1+O_A(j^{-\eta})],\\
       D_j^A(X)&=D_A(X,Y_j)+O_A(j^{-\eta}).
 \end{aligned}
 \tag{2}
$$
误差对所有实际切线一致，连同第一矩一起估计。特别地，因 $\log H_{j+1}-\log H_j\to0$，(1) 等价于
$$
           \epsilon_A D_A(X,Y)\ge0
            \qquad (X\in\mathcal K,\quad Y\in\omega(X)).
 \tag{3}
$$
$\omega(X)$ 是 $X$ 沿正向伸缩的聚点集。若 $T_{t_k}X\to Y$，选最接近 $t_k$ 的 $\log H_{j_k}$，差趋零，连续流在紧集上的一致连续性即给 $D_{H_{j_k}}X\to Y$。逆向直接用紧性。

## 同时伸缩

对 $X,Y$ 同时施以 $T_u$，把两个积分都换回原长度单位。只留下指数权的变化，
$$
   Q_A(T_uX,T_uY)=
      \frac{\int t e^{-e^{-u}t} P_X^A(t)M_Y(t)\,\rho_Y(dt)}
           {\int t e^{-e^{-u}t} P_X^B(t)M_Y(t)\,\rho_Y(dt)} .
$$
因此
$$
       \left.\frac d{du}\right|_0\log Q_A(T_uX,T_uY)=D_A(X,Y).
 \tag{4}
$$
若全部 $Q_A$ 在某一条完整的双份轨道上不变，由 Laplace 唯一性知 $P_X^A(t)/P_X^B(t)$ 是常数，先对 $\rho_Y$ 几乎处处，再由[外层满支撑](band.md#基准外层不会跳过开区间)及连续性扩及全部 $t>0$。照前页末节望远镜得 $X$ 是伸缩固定点。此结论不要求先知 $Y$ 固定。

反过来，若 $X$ 固定，则对任意 $Y$，
$$
         Q_A(X,Y)=\mathcal C_X(A)/\mathcal C_X(B).
 \tag{5}
$$
因为有此时的尺度律，$P_X^A(t)/P_X^B(t)$ 恒等于右端。特别地，选择辅助切线 $Y$ 的自由不会影响固定点上的读数。

## 从一侧符号到完整量词

假设 (3)。给任一 $X$，任选 $Y\in\omega(X)$。关系 $T_uY\in\omega(T_uX)$ 对全部实 $u$ 成立。由 (4)，每个 $\epsilon_A Q_A$ 在该双份轨道上有界非减。因此在正、负任一端点集上分别为常数。每个成对端点的整条轨道仍在该端点集，故其第一分量是固定点。双份轨道端点向第一分量的投影就是相应的 $\alpha(X),\omega(X)$。这两个端点集均只含固定点。

若 $X$ 非固定，至少一份 $Q_A$ 在双份轨道上不恒定。于是它的两个端值严格有别。用 (5)，将
$$
          \epsilon_A\,\frac{\mathcal C_Z(A)}
                      {\mathcal C_Z(A)+\mathcal C_Z(B)}
$$
在固定点 $Z$ 上按有理图样枚举，以正且可和的系数相加，得连续量 $d_0$。它对每个非固定 $X$ 都满足[首次退出 (1)](exit.md)，故推出题面的全部 C。若 C 成立则唯一切线固定，(4)–(5) 给出 (3) 的取等式。

同一推导也说明 (3) 中对所有 $Y\in\omega(X)$ 的要求可换为：每个 $X$ 能选一枚 $Y\in\mathcal K$，使 (3) 在整条双份轨道上都成立，$\epsilon_A$ 仍只依赖图样。特别可尝试 $Y=X$。目前未证这些符号。由 (2) 不能把任何有限 $j$ 的小负数直接判为反例。
