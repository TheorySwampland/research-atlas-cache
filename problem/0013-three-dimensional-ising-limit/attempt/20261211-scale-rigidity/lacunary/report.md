# 物理梯度的正锥等于递增面函数

用[改变密度 (1)–(6)](tilt.md)、[带权传递 (3)–(6)](hodge.md)及其候选前提。另用 traceprobe 的[真面递增锥 (1)][cone]、t13s [白报告强收敛 (2)–(3)][trace]、[锐面 (1)][sharp]、[片迹与条件赔率 (1)–(3)][sub] 和 05 的[相对梯度 (1)][rank]、[两点核 (1)][kernel]。取任一实际磁切线。

令 $\mathcal I$ 为整面 $L^2(\pi)$ 中下列实柱函数的闭包。对任意有限组非负紧支光滑面窗 $f_i$，取
$$
             \Psi(\xi(f_1),\ldots,\xi(f_n)),\qquad
                 \Psi\in C^\infty_b,\quad \partial_i\Psi\ge0 .
$$
它是含常数的闭凸锥。$\mathcal I_E$ 指所有窗都限制在有界开方片 $E$ 时的闭锥。

## 结论

写 $P_s=e^{-sH}$ 为真实法向传递，$D$ 为固定正磁参考下的物理梯度。则
$$
 \boxed{\begin{aligned}
   w\in\operatorname{Dom}H^{1/2}\quad&\Longrightarrow\quad
        (w\in\mathcal I\ \Longleftrightarrow\ D w\ge0),\\
   w\in L^2(\pi)\quad&\Longrightarrow\quad
        (w\in\mathcal I\ \Longleftrightarrow\
                   D P_s w\ge0\text{ 对一列 }s\downarrow0).
 \end{aligned}}                                                      \tag{1}
$$
第二行满足时每个 $s>0$ 都成立。梯度不等式取 $\pi(d\xi)M(dy)$ 几乎处处。差异在于 $D$ 只见一份随机二次标记，并非沿着给定光滑面磁窗的平移微分。由此对有界正权、非负退化权和最大域的球面二次权，法向传递都保持 $\mathcal I$，详见末节。

先证明一个方向。对定义 $\mathcal I$ 的生成柱，$P_s w$ 为正高度有界读数的预测。给定底面后，其原读数与任意贴面正磁窗的协方差非负，见[白报告稿末节][trace]，面窗可用薄体层逼近。由[相对梯度 (1)][rank] 得 $D P_s w\ge0$。$D P_s$ 是有界算子，故对 $\mathcal I$ 全部成立。若 $w$ 已在物理型域中，送 $s\downarrow0$ 得 $D w\ge0$。反方向需要同时控制任意带背景的有序报告，以下给证明。

## 两张面上的后验

固定有界开方片 $E$，在高度 $s>0$ 给一个实白报告
$$
                 Y=\sqrt t\,\xi_s|_E+W,\qquad t>0 ,
$$
$W$ 为独立空间白噪声。取非负光滑紧支 $a\in L^2(E)$，用 $Y+a$ 表确定移位。条件于零面记录 $\xi$ 及此报告，对支于 $0<x_3<s/3$ 的任意两枚非负磁窗的场读数 $A,B$，有
$$
 \begin{aligned}
          \operatorname{Cov}(A,B\mid\xi,Y)&\ge0,\\
           m_A(\xi,Y+a)&\ge m_A(\xi,Y),\qquad
                     m_A(\xi,Y)=E[A\mid\xi,Y].
 \end{aligned}                                                       \tag{2}
$$
第二行只改变预测的报告自变量。

为说明联合条件的传递，先把零面改成有限方片 $D$ 上另一份独立的白报告，强度为固定 $T>0$。在原格上两份报告只加实磁场，给定两者后仍有 FKG，并且对第二高度的报告作正块移位只增加实场。于是给两报告后的两式均成立。由[白报告 (2)–(3)][trace]，两份报告下的三个后验均值和未移位的一阶后验可同时强传到切线。这里用的是固定有限片，片间有正距。允许两种固定强度的理由是该证明可在统一时间区间内取两种常系数，观测梯度和小段 Hessian 的上盖只乘这两个系数的固定幂。局部去场和分块投影在各片内部作，靠近所取点的小清洁盒可比层间距离更小。有限块的高斯移位证明及最后的指数逼近不变。$A,B$ 先作递增有界截断，乘积一并传递，再用磁窗的共同高矩界撤截断。

传移位时可先取任何有界连续的有限报告柱逼近未移位后验。这种逼近由所引证明的 (9) 给出。移位在原始白噪声上作，移位律相对于未移位联合律的密度在每个固定有限阶有共同上盖，因它是白噪声指数的条件均值。于是移位后的逼近误差在一次范数仍一致小，有限柱则直接传递。在切线上把零面 $D$ 报告取成 $T\xi|_D+W_0(T)$ 的 Brownian 历史，终点仍为充分资料；令 $T\to\infty$ 恢复真实片迹，再以 $D$ 穷尽平面。鞅收敛及同一移位绝对连续性传递两式，得 (2)。

## 正高度的有界密度

在高度 $s/2$ 放一个大坐标立方的底面，使高度 $s$ 的闭片 $\overline E$ 整个落在其内部，距各面有正距。以 $S$ 表该立方的全部表面磁迹。由[片迹稿内的分离赔率比较][sub]取空条件，表面资料 $S$ 和片迹 $\xi_s|_E$ 的联合律对边际乘积有确定的严格正下盖及有限上盖。表面是有限张面，可在微观表上直接用两组资料的赔率界，再由薄层传递或各片迹的共同收敛传到极限。加入报告噪声后仍有同一双向比较。于是对几乎所有报告值 $\eta$，有
$$
      F_\eta(S)=\frac{d\mathcal L(S\mid Y=\eta)}
                       {d\mathcal L(S)},\qquad
             C^{-1}\le F_\eta\le C,\qquad E F_\eta=1 .
$$
这里 $C$ 可依赖 $s,E$。由[锐面分隔 (1)][sharp]，给定 $S$，立方内部与外部独立，故 $F_\eta$ 是报告后**全部外部场**相对原律的密度。特别是零面的密度为
$$
            h_\eta=u_{F_\eta}=E[F_\eta\mid\xi].
$$
在报告移位后仍适用。$\xi$ 与 $Y$ 的联合律与其边际乘积等价，故 (2) 可对几乎所有固定 $\eta$ 再对 $\pi$ 几乎所有 $\xi$ 使用。固定的非负移位和可数个窗可取共同版本。

记 $A=A_l^y$、$B=A_j^z$ 为 05 的两枚归一贴面磁窗，$w_l(y)=\Gamma_\xi(A_l^y,F_*)$ 为固定参考响应。给定 $\xi,Y=\eta$ 的期望就是给定 $\xi$ 后以 $F_\eta/h_\eta$ 倾斜。对不同位置 $y,z$，置 $h=h_\eta$。直接展开条件中心化积得
$$
 \begin{aligned}
   &\lim_{l,j\downarrow0}
       \frac{\operatorname{Cov}(A_l^y,A_j^z\mid\xi,Y=\eta)}
            {w_l(y)w_j(z)}
       = k(y,z)+\frac{c_h(y,z)}h
                           -\frac{D_y h\,D_z h}{h^2}
       = k(y,z)+c_{\log h}(y,z)\ \ge0,\\
   &\lim_{l\downarrow0}
       \frac{m_{A_l^y}(\xi,\eta+a)-m_{A_l^y}(\xi,\eta)}
              {w_l(y)}
        =D_y\log h_{\eta+a}-D_y\log h_\eta\ \ge0 .
 \end{aligned}                                                       \tag{3}
$$
分子中的新增项分别是条件三点截断除以 $h$ 再减两份条件协方差的积除以 $h^2$，以及两个密度对同一枚磁窗的条件协方差各除各自预测后相减。故只需[相对梯度 (1)][rank]及[两点核 (1)][kernel]。可先在有理位置、可数宽度上使用 (2)，再由两核在离对角紧集上的连续版本得 (3)，足以传到随机标记测度。$M$ 无原子，不用对角值。

第一行使 $h$ 满足[改变密度 (1)](tilt.md)，因为 $2k+c_{\log h}$ 还多一份非负的 $k$。第二行给
$$
                      D(h_{\eta+a}/h_\eta)\ge0 .
$$
此商为正高度有界预测的光滑函数，属于物理型域。现在若 $w$ 是实型域向量且 $D w\ge0$，由[改变密度 (2)](tilt.md)在 $h\pi$ 下对 $w$ 和此商用正关联，并用两密度的归一化，即
$$
                  E[w h_{\eta+a}]\ge E[w h_\eta] .                 \tag{4}
$$
整个步骤只对每个固定 $s>0$ 使用有界密度。$s=0$ 时无需假设报告和真面有任何这样的密度。

## 收回同一张面

零面到高度 $s$ 是可逆传递。故 (4) 的被移位函数为
$$
                   \eta\longmapsto
            E[(P_s w)(\xi_s)\mid Y=\eta].
$$
先设 $w$ 有界。把 $\xi_s$ 的律固定为 $\pi$，此时 $Y$ 的律不随 $s$ 变。送 $s\downarrow0$，$P_s w\to w$ 二次强收敛，移位由同一绝对连续性传递。因此对同面报告有
$$
          m(Y+a)\ge m(Y),\qquad
                 m(Y)=E[w(\xi)\mid Y],\quad
                            Y=\sqrt t\,\xi|_E+W .
$$
这正是[真面递增锥 (3)][cone]所用的保序条件。按该稿的有限柱平滑，用 $N(0,I+tK_E)$ 下缩小系数的块平均和补足噪声逼近，再对独立 $W$ 平均，得到 $E[m(Y)\mid\xi]\in\mathcal I_E$。沿整数 $t\to\infty$，Brownian 历史恢复 $P_E w=E[w\mid\xi_E]\in\mathcal I_E$。以 $E$ 穷尽整面得 $w\in\mathcal I$。若 $w$ 无界先用光滑非减截断，链式法则保持梯度非负，再按二次范数撤去。证明 (1) 首行。第二行只需对 $P_s w$ 使用首行，再送 $s\downarrow0$。

## 变速传递

由 (1) 和[带权传递 (4)](hodge.md)，对严格正的常数加紧支光滑权 $p$，
$$
                  e^{-sT_p}\mathcal I\subset\mathcal I .
                                                                    \tag{5}
$$
只须先用 $P_\epsilon$ 正则化输入，再送 $\epsilon\downarrow0$。若给定满足[改变密度 (1)](tilt.md)的正预测密度，使用该稿 (2) 同样得到 $e^{-sT_{p,h}}\mathcal I\subset\mathcal I$，因两种二次范数等价。

无密度改动时，$p$ 仅非负且仍是常数加紧支光滑函数，(5) 也对型 $\int p |Du|^2d\mu$ 在物理型域上的闭包成立。事实上 $D$ 视作到 $L^2(p\mu)$ 的算子可闭，其伴随测试可取 $\mathscr C$，因为 $\delta(p v)$ 对 $v\in\mathscr C$ 有定义。$T_{p+\epsilon}$ 的预解式极小值在 $\epsilon\downarrow0$ 时趋于闭包的极小值，先在原型域任取一名比较向量即得，严格二次项再给极小元强收敛。故传递强收敛。对于球面二次权则可取递增的有界正权，按[带权传递末节](hodge.md#二次权与完整空间)的极限得到最大型域的 (5)。这里不要求二次权的最小、最大型域相同。

特别地，对[单腿符号判据](../traceprobe/order.md)中的 $V(f)$，一条充分路线是在每条切线上对每个非负 $f$ 得到 $D P_s V(f)\ge0$ 于任意趋零的一列 $s$。本页并未从单环的正配对推出该梯度符号。

[cone]: ../traceprobe/cone.md
[trace]: ../../20261211-tangent-uniqueness/fk/trace.md
[sharp]: ../../20261211-tangent-uniqueness/fk/sharp.md
[sub]: ../../20261211-tangent-uniqueness/fk/subplane.md
[rank]: ../../20261211-ising-c4-05/energy/rank.md
[kernel]: ../../20261211-ising-c4-05/energy/kernel.md
