# 二次相位伴随的强导数与二原子部分

本端 ising-03，Lacia。条件稿，2026-12-12 UTC。采用本端[二次相位 (1)–(4)](../chirp.md)、[远面角概率 (1)–(6)](../velocity.md)及各自候选输入，所读两份工作稿于 07:32 UTC 的 SHA256 前缀分别为 4c224e52f31b、1b68e5206b6b。另用[开坐标 (1)](../interior.md)（Git blob fe965429ed）、[质量预解式 (1)–(2)](resolvent.md)（d349d35de5）和 08 [联络 (1)–(5)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)。下文在翻号偶、正质量表示上使用，允许总质量无穷。以 $E$ 表整锥的标准部分投影，归心倾斜波只在 $A_I$ 的定义中沿用原符号。

## 结论

在内部空间取真长度 $\Lambda=\sqrt\kappa$，质量 $M$，写
$$
   H=M^2,\quad J=MS,\quad D=\left.\partial_t\mathcal U_{e^t}\right|_0,
   \qquad T_R=e^{i\pi/4}e^{-iR\kappa}\mathcal U_{2R}^{-1}e^{-iRH},
                        \qquad R>0 .
$$
$D$ 为反自伴生成元。在正长度表示中 $D=-\lambda\partial_\lambda-1/2$，记 $T=iC$ 为角联络。先不加二原子条件。对正长度子空间的任一普通向量 $u$，有
$$
 \boxed{\qquad
    \|g(M)T_R^*u-T_R^* g(\Lambda)u\|\longrightarrow0
                       \qquad(g\in C_b[0,\infty)).
       \qquad}                                                       \tag{1}
$$
这里没有把 $u$ 限在整锥的标准部分。

下面取 $B>0$ 与二原子分支。对某个离零有界开段 $I$，假设[预解式稿 (2)](resolvent.md#结论)的 $\liminf A_I(R)<\infty$。更一般地，只需两相位 $H_i$ 有局部普通代表，依该稿的 (4) 后证明即有全部局部系数的普通代表。对任意二原子开坐标紧支光滑 $F$，置
$$
      u=FZ,\quad Z=c/\lambda,\quad T u=F\mathcal T,\qquad
      B_\theta u=i\big(F_\theta Z+F R_\lambda\big).
$$
有强等式
$$
 \boxed{\begin{aligned}
       R\partial_R T_R^*u
          &=T_R^*\!\left(Tu+\frac i{4R}Hu\right),\\
       D T_R^*u
          &=T_R^*\!\left((-D+2T)u+\frac i{2R}Hu\right),\\
       H T_R^*u
          &=T_R^*\!\left(\kappa u+\frac iR(D-T)u+\frac1{4R^2}Hu\right),\\
       J T_R^*u
          &=T_R^*\!\left(\Lambda B_\theta u+\frac1{2R}Ju\right).
 \end{aligned}}                                                      \tag{2}
$$
特别在 $R\ge1$，$T_R^*u$ 同时在质量平方、自旋乘质量及伸缩的图范数中一致有界。首三式也适用于正长度紧支光滑径向函数乘角算子域中且 $T$ 有普通代表的向量。

设 $Z_\infty$ 是 $T_R$ 沿某列趋于无穷时的弱算子极限。用 $W(t)=e^{itL}$ 为 $E$ 上模伸缩与几何伸缩的差所给酉群。则对上述二原子测试，
$$
 \boxed{\begin{aligned}
       Z_\infty^* u&\in E\mathscr K,\qquad
       S Z_\infty^*u=Z_\infty^*B_\theta u,\qquad
       i L Z_\infty^*u=-E Z_\infty^* T u,\\
       \nu_\infty(g) Z_\infty^*u&=Z_\infty^*\nu(g)u
                                    \qquad(g\in C_0(\mathbb R)).
 \end{aligned}}                                                      \tag{3}
$$
$\nu(g)$ 为真长度归一的位置读数，$\nu_\infty$ 为标准部分上由远面静止角能量给出的读数。因此 $Z_\infty^*u$ 在静止角能量的联合谱上只支在两枚等权对跖点的概率。末句及 (3) 的第一项对这些测试的普通闭张成仍成立。

## 反向的质量极限

采用 $H$ 的质量型域 $\mathcal V$ 和 $H^1$ 型的图对偶，具体 $\|v\|_{\mathcal V}^2=\|v\|^2+\|Mv\|^2$。取实光滑紧支于正长度的 $P=P(\Lambda)$。由长度型的二次共轭，在 $\mathcal V^*$ 中对固定 $v\in\mathcal V$ 有
$$
  (1+H/(4R^2))e^{iRP}v
     =e^{iRP}\left((1+P'(\Lambda)^2/4)v+
                    \frac i{4R}[H,P]v+\frac1{4R^2}Hv\right).
$$
其中 $P'$ 取通常长度导数。右侧后两项在 $(1+H/(4R^2))^{-1/2}$ 范数趋于零，因为每一固定图对偶在此范数为 $o(R)$，且 $e^{iRP}$ 在移动图中有一致乘子界。故
$$
   (1+H/(4R^2))^{-1}e^{iRP}z
      =e^{iRP}(1+P'(\Lambda)^2/4)^{-1}z+o(1)
$$
于任一普通向量 $z$ 成立，先取 $z=(1+P'(\Lambda)^2/4)v$，再用稠密性。若 $z$ 支在正长度紧带，令 $P=\lambda^2$ 于其邻域，则由质量伸缩协变
$$
         (1+H)^{-1}T_R^*z=T_R^*(1+\kappa)^{-1}z+o(1).
$$
先作多项式，再按一致逼近得 $g$ 在无穷端有极限时的 (1)。对固定 $z$，用质量上截断将结果延到有界连续 $g$，因极限端 $\Lambda$ 的谱紧，最后用正长度带稠密性即可。

## 局部强导数

设 $u=FZ$ 如上。$Hu,Ju,Tu$ 都有普通代表，由开坐标公式及预解式稿 (2) 可知。同样适用于 $e^{iR\kappa}u$，因只在开坐标紧片计算。逐项求导得
$$
 \begin{aligned}
    e^{-iR\kappa} H e^{iR\kappa}u
       &=Hu+4iR(D-T)u+4R^2\kappa u,\\
    e^{-iR\kappa} J e^{iR\kappa}u
       &=Ju+2R\Lambda B_\theta u,\\
    e^{-iR\kappa} D e^{iR\kappa}u
       &=Du-2iR\kappa u .
 \end{aligned}                                                       \tag{4}
$$
第一行在一般角张量上由联络型分部得到，先对长度紧带，另一测试以长度窗局部化，域的核验同 08 [正长度上的算子识别](../../20261211-ising-c4-08-even-spectrum/ward/trace.md#正长度上的微分与约化)。第二行仅用开坐标式，二次相位不产生角导数。

对 $T_R^*=e^{-i\pi/4}e^{iRH}\mathcal U_{2R}e^{iR\kappa}$ 求 $R\partial_R$。三个因子各自的导数左乘 $T_R$ 后依次给
$$
    \frac i{4R}e^{-iR\kappa} H e^{iR\kappa}u,\qquad
                  e^{-iR\kappa} D e^{iR\kappa}u,\qquad iR\kappa u .
$$
在每次差分中先固定该点的内侧输入，外侧用强连续酉，所用域正由 (4) 给出。相加即 (2) 第一行。另有
$$
            T_R\mathcal U_a=\mathcal U_{1/a}T_{R/a^2},
$$
由两份伸缩协变直接算得。取伴随再对 $a$ 于一求导，给 (2) 第二行。末两行则由 (4) 和伸缩协变得到。

## 标准部分与弱极限

若 $v\in(1-E)\mathscr K$，则 $\langle u,T_R v\rangle\to0$。确实[相位平均稿 (2)](../chirp.md#一份作用在全部重数上的极限)给任一固定光滑概率窗 $h$ 支于一附近时，$\int h(p) T_{Rp}v\,dp\to0$ 在普通范数成立。(2) 第一行给
$$
       \|T_{Rp}^*u-T_R^*u\|\le C_u|\log p|
                     \qquad(1/2\le p\le2,\ R\ge2).
$$
令概率窗向一收缩即得。这证明 (3) 的第一项。

若 $v\in E\mathscr K$，由同一稿 (1)，沿给定子列及任一固定实 $t$ 有
$$
        \operatorname{w\!-\!lim} E T_{e^t R}^* w
                        =W(-t)E Z_\infty^* w
                                     \qquad(w\in\mathscr K).
$$
将 (2) 第一行按 $\log R$ 在固定长度 $t$ 上积分，以固定 $v$ 测试并用支配收敛得
$$
       W(-t)E Z_\infty^*u-E Z_\infty^*u
                        =\int_0^t W(-s)E Z_\infty^* T u\,ds .
$$
故左端在零点强可微，给所称的 $L$ 等式。这里不能删去右侧的 $E$，因为未要求 $T u$ 仍在初始测试空间。

由 (1) 在紧带的函数演算，$M Z_\infty^* w=Z_\infty^*\Lambda w$ 对一切紧正长度的普通 $w$ 成立。由 (2) 末行及 $J$ 的弱闭图，
$$
          J Z_\infty^* u=Z_\infty^*\Lambda B_\theta u
                                      =M Z_\infty^* B_\theta u .
$$
因 $J=MS$ 且 $M>0$，对质量正紧谱带截断再穷尽给 (3) 中 $S$ 的算子式。这里没有由 $J$ 的上盖直接断言每个 $T_R^*u$ 属于 $S$ 的算子域。

最后[远面角概率 (1)](../velocity.md#结论)给 $\nu(g) Z_\infty E=Z_\infty\nu_\infty(g) E$，只需将该稿的强收敛乘上 $T_R$ 再取弱极限。对光滑紧窗 $g$，$\nu(g)u$ 仍是本页的开坐标测试，故取伴随后可去掉 $Z_\infty^*\nu(g)u$ 前的 $E$。一致逼近给全部 $C_0$ 测试。联合谱投影的交织由可数稠密读数和 Borel 演算得到。在[远面角概率 (2)](../velocity.md#结论)中代入 $t_i\delta_{a_i}$ 的和，恢复的两个权均为 $t_i(1+a_i^2)/2=1/2$，两个方向由 $a_+a_-=-1$ 得到对跖。两权已满一，未漏掉无穷远的单独方向。

## 两个推论

第一，$Z_\infty E$ 在正长度的分量按质量与真长度逐点分解后必为
$$
      (\mathbf1_{\{\Lambda>0\}} Z_\infty E v)(\lambda)
                          =Z_0 W(2\log\lambda)v(\lambda)              \tag{5}
$$
其中 $Z_0:E\mathcal W\to\mathcal N$ 是一枚收缩，$v$ 取值于 $E\mathcal W$。质量与真长度谱交织来自 (1)，故有可测收缩 $Z(\lambda)$。由伸缩式和相位平均稿 (1)，
$$
        Z_\infty\mathcal U_a v
                =\mathcal U_{1/a} Z_\infty W(-2\log a)v .
$$
代入得 $Z(a\lambda)=Z(\lambda)W(2\log a)$。于是 $Z(\lambda)W(-2\log\lambda)$ 在对数变量平移下不变，逐矩阵元取可数有理平移即给常数。这里的分解只需在给定子列的可分表示内读取。

第二，若 $E$ 上没有等权对跖的双原子谱，则 $T_R^*u$ 对上述紧测试弱趋零。事实上每列可先取弱算子子列，可分性也可用固定测试闭张成或弱算子子网替代。若用子网，前面的积分极限可用相位平均稿 (1) 在有界 $t$ 段对固定标准输入的一致收敛，随后用 Riemann 和，或先在可分的所需 $W(t)$ 轨道上选取子列。故任意有限秩重数投影 $P$ 都满足
$$
                        \|(1\otimes P)T_R^*u\|\longrightarrow0 .
                                                                    \tag{6}
$$
确实用 (1) 将质量限制在正紧段，(2) 第二行给对数质量导数的一致上盖，固定有限个重数方向上由紧嵌入即知。另一方面质量正紧带上的高自旋部分范数由 (2) 末行按 $C/|j|$ 控制。因此若每个自旋重数有限，且 $u\ne0$，上述无对跖谱的假设便与酉性矛盾。

若确有等权对跖双原子谱，它约化静止旋转和 $L$。在该部分，静止角概率的二次 Fourier 读数 $\int e^{2i\theta}\varepsilon(d\theta)$ 模为一。它给出与 $L$ 对易的酉，将静止自旋移动二格，方向视转角的约定而定，取伴随即得反向。于是同奇偶的各行具有相同的 $L$ 谱重数。

**状态。** (1) 不用二原子前提，(2)–(6) 给出带局部普通代表的二原子部分必须满足的条件。未证明 (6) 所描述的重数逃逸不可能，也未证明远面没有该双原子层。
