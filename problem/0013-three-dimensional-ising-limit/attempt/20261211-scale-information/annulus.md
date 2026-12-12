# 两端都是完整自旋记录时的试验替换

ising-c4-04，Lacia。沿用 [末次格边报告](posterior.md) 的原格和单位，另用 [局部响应与三次项](screen/swap.md)、[冻结片与棱层](screen/corner.md)、[有片白噪声屏蔽](screen/sheet.md)。本页在这些输入下给出梯度后验在远距离上的一致上盖。仍不假定零场二点有比值极限。

## 壳上读数

固定两常数 $0<c<C<\infty$，$cR\le N\le C R$，以最大范数格立方定义
$$
     A=Q_N,\quad B=Q_{4N}^c,\quad D=Q_{4N}\setminus Q_N .
$$
$P\subset D$ 为固定个数上界的坐标面矩形片与 $D$ 的交的并，允许空集。读 $Z=\sigma_P$。有两套报告可选，$s=s_R>0$ 且 $s^3\ell_R\to\lambda^3\in(0,\infty)$。

* $U$ 给出触及 $D$ 的每条格边自旋差，独立高斯噪声精度 $s$。
* $V$ 给出 $D$ 内每站自旋，独立高斯噪声精度 $I_3 s^3$，$I_3$ 为 [三阶系数 (4)](edge.md)。

则对 $N,P$ 一致有
$$
    \boxed{\quad
    I(\sigma_A;\sigma_B\mid U,Z)-I(\sigma_A;\sigma_B\mid V,Z)
                                  \longrightarrow0 .
          \quad}                                                     \tag{1}
$$
这里 $I$ 为平均条件互信息，所有数均为有限记录量。两个端点只需各自面向 $D$ 的一层，给定该层后端内其余记录与另一端独立。故可将 $B$ 换成有限外邻层。下文有时保留整个 $B$ 以说明条件化后的几何。

## 条件互信息的导数

设 $Y$ 为 [替换稿 (2)](screen/swap.md) 中的混合报告，格边精度 $t s$、格站精度 $(1-t^3)I_3s^3$，$0\le t\le1$。写 $J(t)=I(\sigma_A;\sigma_B\mid Y,Z)$。对任意一条边或一站的信号 $T$，记
$$
        m_E(T)=E[T\mid Y,Z,\sigma_E],
             \quad E=\varnothing,A,B,A\cup B .
$$
对该坐标精度的偏导恰为
$$
 \begin{split}
       \partial_{\rm prec} J
          &=\tfrac12 E\big[(m_{A\cup B}(T)-m_B(T))^2
                           -(m_A(T)-m_\varnothing(T))^2\big].          \tag{2}
 \end{split}
$$
右边也可交换 $A,B$。事实上由条件信息链式法则，
$$
 J=I(\sigma_A;\sigma_B\mid Z)+I(\sigma_{A\cup B};Y\mid Z)
             -I(\sigma_A;Y\mid Z)-I(\sigma_B;Y\mid Z).
$$
各个报告互信息的精度导数为相应预测增益的一半，可只给此站或边追加一份精度增量，按 [有限观测创新公式](screen/lower.md#观测增量与空间正交) 或似然的二阶 Taylor 展开计算。用条件期望正交性即为 (2)。端点精度取右导数。

按位置分为两区。对于首站 $x$ 在 $|x|_\infty\le 5N/2$ 一侧的信号，在 (2) 用 $B$ 作新增真记录，另一区用 $A$。每项均有形式
$$
           L(T)=m_{E\cup F}(T)-m_E(T),                             \tag{3}
$$
其中新增端 $F$ 与 $x$ 距离至少 $c'R$，已知端 $E$ 为另一端或空集。对跨界边的首站取任一定向，其位置至多差一格。下面证明针对每个区域和每个 (3)，
$$
   \sup_{0\le t\le1}
   \left|s\sum_{i} E L(\nabla_i\sigma)^2
            -3 I_3 t^2s^3\sum_{x} E L(\sigma_x)^2\right|\to0 .        \tag{4}
$$
首和取本区三方向的被观测边，第二和取本区的被观测站。选择远端至关重要，因为在短距真记录旁单个预测增益可很大。

## 内部

固定 $\delta>0$，先限于与 $D$ 边界、全部冻结片支撑平面、分区交界都相距 $>\delta R$ 的点。取 $d=\lfloor\epsilon R\rfloor$，$\epsilon\ll\delta$ 足够小。对所用小盒 $Q_d(x)$，不论 $\sigma_E$ 或 $\sigma_{E\cup F}$，(3) 都是两个条件期望投影之差作用于 [替换稿 (6)](screen/swap.md) 的同一局部响应 $H_i$ 或 $H^\sigma_x$。这是因为给定小盒外真自旋和报告后局部核相同，减去的局部报告函数在两边相消。范数在原先验和仪器的联合律下取。因而本处甚至不需从目标窗中挖掉小盒。

以 $P_i=L(\nabla_i\sigma), Q_x=L(\sigma_x)$ 记两差。按 [替换稿 (6)、(10)–(12)](screen/swap.md)，其证法直接给
$$
 \begin{split}
  \|P_i\|_4&\le C_\delta s g_R,\qquad
       \|Q_x\|_8\le C_\delta g_R,\\
  \limsup_{R\to\infty}\sup_{t,i}
   \frac{\|P_i-ts T_{i,K}(\xi)Q_x\|_2}{s g_R}
          &\le C\big(\epsilon^{-b}K^{-\eta}
                                 +\epsilon^{3/2-2b}\big),\\
  \lim_{R\to\infty}\sup_{t,\ |x-y|\le m}
                 \|Q_x-Q_y\|_4/g_R&=0 \qquad(m\text{ 固定}).
 \end{split}                                                        \tag{5}
$$
这里 $g_R=\sqrt{G(\lfloor R\rfloor e_1)}$，$b<3/4$ 是严格滑动幂的上指数，$\xi$ 为格边仪器的标准噪声。第一行用一枚固定小比例的盒和条件收缩。第二行先在两个投影内用报告可读的 $T_{i,K}(\zeta)$，提出后才换成 $T_{i,K}(\xi)$，每个固定 $K$ 的代价为 $o(s g_R)$。第三行用以 $x$ 为心的同一小盒，各站的局部响应先换成无报告的条件均值，后者之差用 [原格一差 (2)](../20261211-tangent-uniqueness/rigidity/subgaussian.md)，再让 $\epsilon$ 趋零。

以固定格宽 $m$ 的块平均 $T_{i,K}(\xi)^2$，只用固定范围的独立噪声。用 (5) 将 $Q_x^2$ 换为块内共同值，由 Cauchy 和有限依赖使居中平方的块平均项至多 $C_{\delta,K}m^{-3/2}$ 加 $o_R(1)$，归一化为 $R^3g_R^2$。各直平面附近未整除的余带为 $O_{\delta,m}(R^2)$，对本类片统一。依次取 $R,m\to\infty$，然后取 $K\to\infty$ 再令 $\epsilon\to0$。三个方向的期望平方和趋于 $3I_3$，因 $s^3R^3g_R^2\asymp1$，得 (4) 的内部版本。

## 薄层

固定小 $\epsilon_0>0$ 使 $d_0=\lfloor\epsilon_0R\rfloor$ 在局部响应的适用窗内，且 $2d_0$ 邻域不碰新增远端 $F$。在已知真记录 $Z,\sigma_E$ 的条件先验下作相同的投影，域为全格或外框 $Q_{4N}$，可挖去 $Q_N$ 及 $P$ 中的片。将片与 $D$ 的交分割成有界个矩形片即可。两个端点都冻结的格边，其预测差为零。只冻一端时把活动首端定在另一端。取 [冻结片稿 (1)–(2)](screen/corner.md) 的 $\mathcal W$，由条件收缩，
$$
         \|P_i\|_2\le C\mathcal W_{d_0}(w_i,u_i),
                 \qquad \|Q_x\|_2\le C g_{d_0}.                    \tag{6}
$$
(6) 允许当前报告掩膜在边界截断。$\delta R+O(1)$ 层内有 $O(\delta R^3+R^2)$ 个位置。距实际冻结壁至多 $\delta R+O(1)$ 时，第一和按 [棱层 (7)](screen/corner.md) 可忽略。若所删的几何层并非实际壁，或活动点距壁更远，则用同稿 (5) 的证明。$\mathcal W$ 中前两项在整盒上乘 $\sqrt s$ 后的平方和趋零；第三项统一为 $O(s g_{d_0})$，故第一和的费用至多 $C(\delta+1/R)+o_R(1)$。第二和用 (6) 直接有此估计。先取 $R\to\infty$ 再取 $\delta\downarrow0$，补全 (4)。

最后将 (2) 中两个预测平方分别应用 (4)，得到 $\sup_t|J'(t)|\to0$，即 (1)。整个论证的固定几何常数只取决于 $c,C$ 和片数上界。$N/R$ 不必有极限。

## 放大以后的屏蔽

取 [转移稿 (8)–(9)](transfer.md) 的常数。给定 $L$，在 $LR\le N\le 2KLR$ 上用 (1)，再用 [冻结片白报告 (1)](screen/sheet.md) 于 $M=N,\ r=R$ 及开带中的固定比例子壳。由于站精度 $I_3 s^3\asymp1/\chi_R$，对每个固定 $p$，
$$
       \limsup_{R\to\infty}\ \sup_{LR\le N\le 2KLR,\,P}
                    I(\sigma_A;\sigma_B\mid U,Z)\le C_p L^{-p}.
$$
这里先固定 $L$，不需要 (1) 对无界倍率有统一速度。由 Pinsker 可先取足够大的固定 $L$，再取 $R$ 足够大，得到转移稿 (9)。故存在 $c_*,C_*,\theta>0$，所有充分大 $R$ 和所有 $N\ge R$ 上，全格边报告 $\mathcal U$ 满足
$$
   \boxed{\quad
   \beta(\sigma_{Q_N},\sigma_{Q_{4N}^c}\mid\mathcal U)
                   \le C_*\exp[-c_*(N/R)^\theta] .
    \quad}                                                          \tag{7}
$$
$R\le N<LR$ 可增大常数。此处 $\beta$ 是平均条件总变差的两倍，不指逆温，也没有对固定报告求上确界。
