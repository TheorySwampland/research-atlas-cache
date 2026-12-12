# 一条轨道上检出伸缩固定点

本端 ising-c2-08，Lacia。采用[单切线刚性](rigidity.md)的三维临界 Ising 模型、记号和候选上游。另用 02 [增广截锥强预解连续性 (1)](../../20261211-ising-c4-02-entropy/infinite/cone.md)、[单磁范数 (1)](../../20261211-ising-c4-02-entropy/front/variance.md)、[小幂回归 (3)](../../20261211-ising-c4-02-entropy/infinite/weight.md)中分离迹为零与固定等价，以及实际磁切线集合 $\mathcal K$ 的紧性和距离流 $\sigma_s$ 的连续性。写 $\mathcal F$ 为其中的伸缩固定点集。磁场以轴距一的二点为一。

## 一次系数的应用

任取 $\alpha>1$。对 $X\in\mathcal K$ 及 $t>0$，写
$$
  \begin{gathered}
      n_X(2t)=\|v_t\|^2,\qquad
      D_X(t)=\frac{\|V_X(t,\alpha t)\|^2}{n_X(2t)},\qquad
      P_X(z)=\|(H+z)^{-2} B_z'\|^2 ,\\
      R_X(t,c)=\|e^{h/(4t)}v_{t-c}\|^2,\qquad
      U_X(c)=\lim_{t\to\infty}R_X(t,c)\quad (0<c<t) .
  \end{gathered}
$$
这里 $V_X$ 为[单倍率稿](spectrum.md#记号与结论)的全向量差，$B_z$ 及导数采用[一阶响应 (1)](response.md#首项的双积分)的质量负图。$U_X$ 的存在由单调性保证，物理读法见[整锥中线 (1)](midline.md)。以下积分中的 $I$ 为任意正长度的闭正紧区间。则
$$
       D_I(X)=\int_I D_X(u)\frac{du}u,\qquad
       P_I(X)=\int_I P_X(z)\frac{dz}z
                                                                    \tag{1}
$$
均为 $\mathcal K$ 上连续非负函数，各自的零集**恰是 $\mathcal F$**。

因此，给定一条切线 $X$，$\sigma_s X$ 在 $s\to+\infty$ 的极限点中至少有一枚固定点，当且仅当
$$
     \liminf_{t\to\infty}\int_I D_X(tu)\frac{du}u=0 .
                                                                    \tag{2}
$$
也可等价改用 $\liminf_{t\to\infty}P_I(\sigma_{(\log t)/2}X)=0$。两个条件分别可在 $t\downarrow0$ 使用，检出反向极限集中的固定点。将下极限改为极限则检出对应的全部极限点均固定。这些条件测试的是**一条轨道**，没有预设极限点自身满足尺度律。

对热核的无穷截口，任取 $\beta>1$，允许 $c=c(t)>0$ 且 $c/t\to0$。若有一列 $t_j\to\infty$ 使
$$
 \boxed{\quad
       R_X(t_j,c_j)-R_X(\beta t_j,c_j)=o\big(n_X(2t_j)\big),
                    \qquad c_j=c(t_j),
       \quad}                                                       \tag{3}
$$
则 $\sigma_{(\log t_j)/2}X$ 的**全部**极限点固定。特别，分子换成 $R_X(t_j,c_j)-U_X(c_j)$ 也足够。反向极限同样成立。对固定 $c$ 而言，后一个充分条件比较的是 $R_X(t,c)$ 向自身极限的收敛速度与该条切线的低质量热波平方范数。

若在整个 $\mathcal K$ 中求存在，则对预先指定的任意 $\beta>1$ 和常数 $c>0$，下面三件事等价。

* $\mathcal F\ne\varnothing$。
* 至少有一条 $X$ 和一列 $t_j\to\infty$ 满足 (3)。
* 至少有一条 $X$ 使 $(R_X(t,c)-U_X(c))/n_X(2t)\to0$ 于 $t\to\infty$。

不要求这三句中的见证在同一条预定轨道上。若 $\mathcal F=\varnothing$，则对任意给定 $\beta>1$ 有 $\epsilon_\beta>0$，使
$$
     R_X(t,c)-R_X(\beta t,c)\ \ge\ \epsilon_\beta n_X(2t)
       \quad(X\in\mathcal K,\ t>0,\ 0<c/t\le\epsilon_\beta).
                                                                    \tag{4}
$$
同一结论也适用于任何无固定点的非空紧不变子集。各结论均保留真实长度的二重对易子输入及单切线刚性中的网论输入。

## 连续性与零集

内部向量的强连续性可一律在张量上一枚固定的外部光滑紧窗后读取，支在 $b>0$、$k$ 有界，外部范数一。$v_t$ 和 $H v_t$ 的张量波都来自单磁场的同一 Schwartz 测试，随 $t$ 在紧段时也连续。具体可在动量坐标 $(a,b,k)$ 使用外窗乘 $F_t(2ab-k^2)$，其中 $F_t(x)=e^{-tx}$ 或 $x e^{-tx}$ 于 $x\ge0$，在 $x<-1$ 光滑截去。故是共同强连续截面。$\|(1+h)^j v_t\|$ 对任一固定整数 $j$ 在正紧段上一致有界，由[临界指数稿的余弦分片](critical.md#热波的域)。对 $h$ 用有界连续截断，由 02 强预解稿和这个尾界即得 $h v_t$ 的强连续性。质量的有界连续函数可对共同平移谱使用，特别得到 $V_X(t,\alpha t)$ 的强连续性。$n_X(2t)>0$ 且在紧段上一致有正下界。由一阶响应 (1) 的双积分及该稿的全轴幂界，第二种测试也连续。故两积分连续。

每一个积分为零都给 $\mathcal F$ 中的点，由被积函数连续和[单切线刚性](rigidity.md#结论)。反向在固定点，02 单磁范数 (1) 的固定情形给 $B_z=(d-1/2)\mathsf x$，其中 $d$ 为该切线的磁维数。因此 $P_I=0$，由[单倍率稿](spectrum.md#与预解响应的等价)有 $D_I=0$。在此固定情形，单倍率稿给出真实长度对单磁的约化。于是[临界指数稿末式](critical.md#零差的约束)的计算现在适用，写 $\delta=d-1/2$，即
$$
      R_X(t,c)=n_X(2c)(1-c/t)^{-\delta},\qquad
      \frac{R_X(t,c)-U_X(c)}{n_X(2t)}
         =(t/c)^\delta\big((1-c/t)^{-\delta}-1\big)
                      =O((c/t)^{1-\delta}).
                                                                    \tag{5}
$$

## 换元和定量差

令 $a>0,\ Y=\sigma_{\log a} X,\ q=a K_X(a)>0$。由磁二点的 Laplace 表示，$Y$ 的磁质量为 $X$ 的质量乘 $a$ 后将测度除以 $q$。在换单位的同一内部空间，$H_Y=a^2 H_X,\ h_Y=a^{-2}h_X$，后一式由截锥模包含按长单位换元。于是
$$
  \begin{aligned}
      n_Y(2u)&=q^{-1}n_X(2a^2u),&
      R_Y(u,c)&=q^{-1}R_X(a^2u,a^2c),\\
      V_Y(u,\alpha u)&=q^{-1/2}V_X(a^2u,\alpha a^2u),&
      D_Y(u)&=D_X(a^2u).
  \end{aligned}                                                       \tag{6}
$$
取 $a=\sqrt t$，由紧性和零集结论即得 (2) 及有关极限点的各等价。特别 $n_X(2t)\asymp\sqrt t\,K_X(\sqrt t)$，常数对全部 $X,t$ 一致，直接由 $n_Y(2)$ 给出。

现另选 $1<\alpha<\beta$ 及 $I\Subset(1,\beta/\alpha)$。令 $c'=c/t$。由截面单调和[临界指数 (5)](critical.md#精确平方和)，对于 $u\in I$，
$$
   R_Y(1,c')-R_Y(\beta,c')
       \ \ge\ 4\|V_Y(u,\alpha u)+\epsilon_Y(u,c')\|^2,
             \qquad \sup_{Y,u}\|\epsilon_Y(u,c')\|\le Cc'
$$
于 $0<c'\le1/2$。这里已去掉正的长度指数，余量只须把三个热波中的参数各平移 $-c'$，用上一节的图导数上盖。用 $\|x+y\|^2\ge\frac12\|x\|^2-\|y\|^2$，再对 $du/u$ 积分，按 (6) 换回即得
$$
    \frac{R_X(t,c)-R_X(\beta t,c)}{n_X(2t)}
                     \ \ge\ C_1 D_I(Y)- C_2(c/t)^2
                       \qquad(C_1>0).                              \tag{7}
$$
这就给出 (3) 的充分性和 (4) 的一致性，后三项等价中剩余的方向由 (5) 给出。

**范围**　(4) 允许 $R_X(t,c)$ 有有限极限，因为 $n_X(2t)$ 在大端沿几何列可和。单独知道极限存在、有限或严格正都未给出 (3) 的速率。这里也未假设接近固定点的热波大指数在 $c/t\downarrow0$ 仍连续。
