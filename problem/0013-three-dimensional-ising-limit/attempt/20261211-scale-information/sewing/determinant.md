# 一张预置原格表的二阶行列式

ising-04，Lacia。此页使用[确定镜像对](paired.md)的镜奇上盖与[稀疏实源](dilute.md)的最近距离求和。为使两个尺度**同时**趋于无穷，下面回到原格重做一处比较。另用[格磁荷及其传递 (2)–(3)](../../20261211-tangent-uniqueness/transport/charge.md)、[有号次高斯](../../20261211-tangent-uniqueness/rigidity/subgaussian.md)、[真体谱](../intertwine/momentum.md)、[07 端排除慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)和[量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)。保留同题上游候选状态。这里给出一条等价判据，尚未证明所需的行列式极限。

## 模型与结论

$E$ 总是三维最近邻、单位耦合、精确临界、零场、无限体积自由态。$c_R$ 是某枚固定严格正高斯体窗在格半径 $R$ 上的磁密度标准差，$X_R$ 是用 $c_R$ 归一的原格磁场。下文在原格上指定三枚实线性读数 $T_R,Y_R,W_R$，各自只读有限站。取
$$
        E_R^* F=\frac{E[e^{T_R} F]}{E e^{T_R}},\qquad
        K_R^*=\operatorname{Cov}_{E_R^*}(Y_R,W_R)_{\rm matrix}.
$$
这里 $K_R^*$ 为两行两列的协方差矩阵，包含两个方差。所有输入均由整数 $R$、固定的光滑窗表及原模型的两个标准差 $c_R,c_{R^2}$ 决定。则
$$
   \boxed{\qquad
      \text{完整 Comparator C}
                \quad\Longleftrightarrow\quad
             \lim_{R\to\infty}\det K_R^*=0 .
         \qquad}                                                    \tag{1}
$$
左边含[原题全部量词](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。右边只有**一个整数极限、一张确定的指数权和两枚线性泛函**。可用 $\det K_R^*/(\operatorname{Tr} K_R^*)^2$ 代替，因迹有统一正下界及有限上界。证明中也可让每个小胞的镜像差单独换号，允许依赖 $R$ 任意预先指定。

## 固定一次窗表

取任一非负光滑紧支体概率窗 $\varphi$。枚举所有非零有限有理线性组合 $u$，组合的基本项为 $l^3\varphi(l(\cdot-z))$，$l$ 为正整数，$z\in\mathbb Q^3$。将这样的 $u$ 与正整数 $m$ 的所有对任选一种次序列出，记第 $j$ 枚为 $(u_j,m_j)$。取 $r_j\ge 2$ 为使 $u_j$ 的支撑落入 $[-r_j,r_j]^3$ 的最小可用整数。定义
$$
       f_j=\frac{u_j}{m_j(1+r_j^{10}\|u_j\|_{C^1})},
                 \qquad V f_j=-3 f_j-x\cdot\nabla f_j .
$$
$C^1$ 范数取零阶及各一阶偏导上确界之和。按此弱化只为保证窗表无穷时所有用到的常数一致。每一方向都出现一列非零幅度趋零的窗。用于证明的稠密性在下文核对。

设 $B=(0,1)^3$，按第一个坐标切成条带
$$
            B_j=\{x\in B:2^{-j}<x_1\le2^{-j+1}\}\qquad(j\ge1).
$$
每个条带都有正体积。在 $R\ge2$ 时，取
$$
     A=\frac{c_R}{c_{R^2}},\quad
     D=\lceil\log(2+R)\rceil,\quad
     n=\max(1,\lfloor(A^2 D)^{1/3}\rfloor),\quad N=n^3,\quad t=A/N .
$$
把 $B$ 等分为 $N$ 个小立方，标号 $i=(i_1,i_2,i_3)\in\{0,\ldots,n-1\}^3$，中心 $p_i=(i+\frac12\mathbf1)/n$，站心 $y_i=\lfloor R^2 p_i\rfloor$。若 $p_i\in B_j$，取
$$
        f^{(i)}=
        \begin{cases}
           f_j,&r_j\le\sqrt D,\\
           0,&r_j>\sqrt D .
        \end{cases}
$$
每个 $R$ 只需一段有限的预置表。按第三坐标作下列确定交替，$l_n=\max(1,\lfloor\sqrt n\rfloor)$。若 $i_3$ 偶，记类型为一并取 $s_i=1$。若 $i_3$ 奇，记类型为二并取
$$
              s_i=\frac{(\lfloor i_3/2\rfloor\bmod l_n)+1/2}{l_n}.
$$

## 三个原格读数

$\theta$ 为第一坐标反射，$\tau_z v=v(\cdot-z)$。记
$$
 \begin{aligned}
    Q_i(v)&=\frac1{c_R R^3}\sum_x
                     v((x-y_i)/R)\,\sigma_x,\\
    G(v)&=\tau_{D e_1}v-\theta\tau_{D e_1}v,\qquad
    U(v)=\tau_{D e_1}v+\theta\tau_{D e_1}v .
 \end{aligned}
$$
$Q_i$ 对相对原点的站镜严格对称，两个子中心在格上各离 $y_i$ 恰好 $RD$。固定 $\xi_i=1$ 即可，或任选确定符号 $\xi_i=\pm1$。设
$$
 \begin{aligned}
       T_R&=\sum_i \xi_i s_i Q_i(G(f^{(i)})),\\
       Y_R&=t\sum_{i_3\ {\rm even}} Q_i(U(V f^{(i)})),\\
       W_R&=t\left(\sum_{i_3\ {\rm odd}}-\sum_{i_3\ {\rm even}}\right)
                              Q_i(U(f^{(i)})).
 \end{aligned}                                                      \tag{2}
$$
最后一行指奇标项以正号、偶标项以负号相加。指数背景用局部镜像差，两枚线性探针用局部镜像和。

## 任意联合极限

沿任何给出 $X_R\Rightarrow Z,\ X_{R^2}\Rightarrow X$ 的整数列，分别以 $Z,X$ 表高斯体窗方差一的实际切线。没有假设二者相同。用[实窗稿](molecule.md)的 $L_Z(f),d_Z(f),b_Z(f)$，在 $B$ 上定义有界窗
$$
   \beta_Z\big|_{B_j}=b_Z(f_j),\qquad
   \rho_Z\big|_{B_j}=L_Z(f_j)-d_Z(f_j),
      \qquad \beta_Z=\rho_Z=0\quad\text{于 } B^c .
$$
在 $E_R^*$ 下有律及所有混合矩收敛
$$
       \boxed{\qquad
           (Y_R,W_R)\ \Longrightarrow\
                    (X(\beta_Z),X(\rho_Z)).
            \qquad}                                                \tag{3}
$$
两枚宏观窗在真实方差中由光滑逼近定义。两处信息不同，$Z$ 只选线性系数，$X$ 决定其联合律。下面逐项核对不交换极限的证明。

### 单胞的真实磁荷

记 $\mathcal L_R=c_R\ell_{\rm lat}$，其中格远端磁荷 $\ell_{\rm lat}(\sigma_x)=1$。对 $Q_i(v)$ 它给 $R^{-3}\sum_x v(x/R)$，平移不改变系数。给 $E e^{Q_i(u)}$ 记号 $M_R(u)$，定义
$$
         L_R(u)=\mathcal L_R(e^{Q_i(u)})/M_R(u).
$$
在固定紧支的一切固定有限组窗上，实参数紧集内 $L_R$ 与其各固定阶导数沿 $X_R\Rightarrow Z$ 传给 $L_Z$，由[远端近似 (2)–(3)](../../20261211-tangent-uniqueness/transport/charge.md)及指数矩截断。格站采样与格胞平均的差对固定光滑窗在真实方差内趋零，支撑固定，故远端系数也可同换。

对用到的全部窗及 $V f_j$，格上总绝对质量 $R^{-3}\sum|v(x/R)|$、上确界和 $E Q_i(|v|)^2$ 一致有界。前两项由 $r_j^{10}$ 的选择，后一项在每个点周围距离不超过 $R$ 用二点行和，其外用格二点 $\lesssim c_R^2$。任意两半平移及和差保持这些界。远磁荷和任一固定阶实导数在有界实系数组上也一致有界，**无需为增长的支撑直径付费**。事实上对一个远点与若干磁窗用绝对权 Wick，先除以远二点后送远。与远点配对的窗只花总绝对质量，其余每对只花上述二点界。对实指数级数绝对求和，插入任何固定数目的同类窗仍可行。实轴 $M_R\ge1$，故也可用于商。

固定 $\lambda,\mu\in\mathbb R$。令
$$
      a_i=\xi_i s_i G(f^{(i)}),\qquad
      v_i=
       \begin{cases}
          \lambda Vf^{(i)}-\mu f^{(i)},&i_3\ {\rm even},\\
          \mu f^{(i)},&i_3\ {\rm odd}.
       \end{cases}
$$
单胞中 $L_R(a_i)=0$，$D\log M_R(a_i)[U(v_i)]=0$，由站镜、翻号与远磁单位的镜像对称。定义
$$
                     \alpha_i=DL_R(a_i)[U(v_i)] .
$$
它与 $\xi_i$ 无关，且一致有界。对每个固定 $j$，当 $p_i\in B_j$ 时有
$$
              \alpha_i=2 DL_Z(s_i f_j)[v_i]+o(1) .                \tag{4}
$$
误差在该条带的全部 $i$ 上一致。确实，对两半先用[实窗稿 (3)](molecule.md#远隔有限组的相加)的原格证明。给定 $j$，两半分离 $2DR$，跨边即使积分绝对窗也至多 $C_j D^{-2a}$，远腿仍按格远端先送远。对振幅方向微分只增加一枚固定窗，故相加误差随 $D\to\infty$ 消失，不需对 $R$ 先取极限。剩下的单半窗取上述 $L_Z$ 极限。两个符号的导数相同。对 $j$ 的无限尾只使用统一有界性。

### 直接在同一张原格上求和

取 $\varphi_R$ 为一枚固定非负光滑紧支概率窗除以其格质量，使 $R^{-3}\sum_x\varphi_R(x/R)=1$，只需充分大 $R$。定义单胞归一乘子
$$
    P_i=\frac{\exp Q_i(a_i+t U(v_i))}{M_R(a_i+t U(v_i))},\qquad
    P_i^0=\frac{\exp Q_i(a_i)}{M_R(a_i)},\qquad
    P'_i=\frac{\exp Q_i(t\alpha_i\varphi_R)}
                        {M_R(t\alpha_i\varphi_R)} .
$$
给定以 $y_i$ 为心、半径为 $\rho R^2$ 的固定小比例的缓冲盒外部，$1/n\le\rho\le1$。令
$$
       \tau=D/(R\rho),\qquad d_\rho=g_{\rho R^2}/g_{D R},
               \qquad g_l^2=E\sigma_0\sigma_{\lfloor l\rfloor e_1}.
$$
忽略半径固定倍数只改变上盖常数。由 $c_l\asymp g_l$ 及滑动幂，
$$
       c\tau^b\le d_\rho\le C D^b\rho^{-b}/A,\qquad
                                 \tau\le D n/R .
$$
$P_i^0$ 的翻号奇部又是站镜奇。故按[镜像对 (4)–(5)](paired.md#只对纯背景用镜奇幂)的格上证明，取同一 $\eta>0$ 且 $\eta\le1-b$，
$$
 \begin{aligned}
    |E[P_i-P'_i\mid\text{外部}]|
       &\le C\left[\tau^\eta d_\rho^2+
                 t\tau^\eta d_\rho+t^2\rho^{-b}/A\right],\\
    |E[P'_i-1\mid\text{外部}]|
       &\le C(t\rho^{-b}/A+t\tau^\eta d_\rho).
 \end{aligned}                                                      \tag{5}
$$
这里 $P_i-P_i^0$ 和 $P'_i-1$ 的一次范数为 $O(t)$。二者在 $\mathcal L_R$ 单位的磁首项都是 $t\alpha_i+O(t^2)$，误差由前一小节的统一远端导数上盖得到。故首项之差乘外部的磁预测只付 $C t^2 g_{\rho R^2}/c_R$。实际单胞支撑半宽 $R(D+\sqrt D)$ 可用 $2 RD$。这一比较用的是格上真实的 $\alpha_i$，没有把未知收敛速度乘以增长的点数。

由 $A\lesssim R^b,\ N\asymp A^2 D$，有 $D n/R\lesssim D^{4/3}R^{2b/3-1}$。把 (5) 第一行乘 $N\rho^{2b}$，至多
$$
            C\big[(D n/R)^\eta (D^{1+2b}+D^b)+t\big]=o(1).
$$
第二行同乘后有界。应用[按出现子集选择缓冲及求和 (4)–(5)](../../20261211-tangent-uniqueness/higher/sparse-gluing.md)，用 $p=2b<3/2$。格心的取整不改变各距离的定倍比较。得到
$$
             E\prod_i P_i = E\prod_i P'_i+o(1),
                      \qquad E\prod_i P_i^0=1+o(1).                \tag{6}
$$
第一式只比较两个乘积的均值。第二式取 $\lambda=\mu=0$。又因每个单胞配分的一阶项为零，
$$
   \sum_i\big(\log M_R(a_i+tU(v_i))-\log M_R(a_i)\big)
                   =O(Nt^2)=O(1/D),
          \qquad\sum_i\log M_R(t\alpha_i\varphi_R)=O(1/D).
$$
故
$$
       E_R^* e^{\lambda Y_R+\mu W_R}
             =(1+o(1))E\exp\left(t\sum_i\alpha_iQ_i(\varphi_R)\right)+o(1).
                                                                    \tag{7}
$$

### 宏观实窗

确定的离散有号测度
$$
        \nu_R=\frac1N\sum_i\alpha_i
                    \sum_{x\in\mathbb Z^3}
              R^{-3}\varphi_R((x-y_i)/R)\,\delta_{x/R^2}
$$
的总变差一致有界，支在同一紧集。它弱收敛到 $(\lambda\beta_Z+\mu\rho_Z)\,d^3 x$。先看任意前 $J$ 条带。每枚小窗的宽度 $O(1/R)$ 可忽略。按第三坐标每段 $2l_n$ 个位置将空间连续测试固定在段首，误差趋零。按 (4)，类型一在总平均中给
$\lambda b_Z(f_j)-\mu d_Z(f_j)$，类型二给
$\mu\int_0^1 DL_Z(s f_j)[f_j]\,ds=\mu L_Z(f_j)$。两处均使用各占一半和镜像对的系数二。余段长度占比至多 $2l_n/n$。最后条带尾只占 $O(2^{-J}+1/n)$，用统一上盖即可。此处也证得两个极限窗有界。

(7) 中指数正是原格的 $\sum_x c_{R^2}^{-1}\sigma_x\nu_R(\{x/R^2\})$。为传递到 $X$，同胞的二阶绝对配对总贡献 $O(A^2/N)=O(1/D)$，异胞中宏观距离小于 $\delta$ 者用 $C r^{-2b}$ 逐档求和，至多 $C(\delta+1/n)^{3-2b}$。同一界对一枚有界光滑宏观窗与 $\nu_R$ 的近距混配也成立，可直接作二点行和。正距离上原格二点密度沿 $X_{R^2}\Rightarrow X$ 一致传到 $K_X$，由[格上连续模 (4)](clock.md)及弱极限唯一性。故对任一固定光滑宏观窗 $v$，指数与 $X_{R^2}(v)$ 之差的二次范数趋于 $\|X(\lambda\beta_Z+\mu\rho_Z-v)\|_2$。光滑窗在此可作任意精度的逼近，因有界支撑上的二点行和有限。对指数的绝对窗还有一致二点费用，Wick 给一致指数矩。由此 (7) 趋于 $E_X e^{X(\lambda\beta_Z+\mu\rho_Z)}$。实参数任意，故得 (3) 的律及全部混合矩。

## 行列式的判别力

真体谱在非零动量严格正，故紧支有界窗的协方差 Gram 行列式为零，当且仅当两窗在通常函数空间线性相关。这里也可先对光滑窗用[谱下盖](../intertwine/momentum.md)，再对各固定紧频带取极限。$\rho_Z$ 不可能为零。否则在每一条枚举方向 $u$ 上，$L_Z(tu)-t\partial_t L_Z(tu)$ 在一列非零 $t\to0$ 上为零。实解析延拓会令 $L_Z(tu)$ 在实轴上线性。选质量非零的方向，这与远磁泛函对同一紧域的实指数磁荷一致有界矛盾。

因此 (3) 的极限行列式为零，恰好是存在 $\Delta$ 使
$$
                  b_Z(f_j)=\Delta(L_Z(f_j)-d_Z(f_j))
                                      \qquad\text{对每个 } j .     \tag{8}
$$
对每条枚举方向实解析延拓到所有实倍数。任一光滑紧支实窗可在同一有界支撑内按 $C^1$ 逼近为这些方向，先用 $\varphi$ 的整数尺度作近似恒等卷积，再用有理平移和有理权重的 Riemann 和。$L_Z$、其一阶远磁插入及 $V f$ 的配对对这种逼近连续，由 Wick 和局部远磁范数上盖。故 (8) 延至全部实窗。按[远磁荷与尺度律](molecule.md#四个函数的秩)，它等价于 $Z$ 自己有尺度律。

任一整数列均可先后抽取给出 $Z,X$ 的联合子列。每个这样的极限中 $\rho_Z\ne0$，故迹不可能趋零，亦不能趋于无穷。若 C 成立，各条 $Z$ 有同一尺度律，每个极限行列式为零。若 (1) 右边成立，任意实际切线可由整数半径列实现，再抽 $R^2$ 的极限不会改变它。因此每一条实际切线都具有尺度律。**到此才调用** 07 端消漂链及量词归约，得到全部正实格距的律、所有混合矩、非零性和所有确定正单位下的非零弱切线比例。没有对离散单位要求纯幂。
