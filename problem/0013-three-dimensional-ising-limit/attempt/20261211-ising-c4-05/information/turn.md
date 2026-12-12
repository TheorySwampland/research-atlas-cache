# 在平行位置分开转动两张真面

**ising-05，条件证明。** 采用[平板稿 (1)–(4)](strip.md)、[板厚导数 (2)–(4)](gap.md)、[链式法则 (1)](../energy/chain.md)、[仿射法向通量 (8) 后](../../20261211-conformal-locality/choice/comparison/flux.md)、[两处壁臂 (3)](../../20261211-ising-c4-03-even-channel/plane/diagonal.md)、[屏蔽 (1)](../../20261211-ising-c4-03-even-channel/trace/slab.md)。对刚体运动用[不交过渡层](../../20261211-conformal-locality/local/translation.md)和[分离应力](../../20261211-conformal-locality/stress/separated.md)，具体取法见本端[倾斜 (3)](../action/tilt.md)。仅在一条实际切线内求导。这里不需要对两张相交的无穷真面作变分。

## 记号

记 $P,Q$ 为 $0,t$ 两张水平面的记录，$P_L,Q_L$ 为水平中心在原点、边长 $L$ 的方片。$F,G$ 位于中间开板内的固定紧区，均有界。也可用互隔的磁窗，各自先取分离壳上的有界代表，保留条件预测、二点和三点。令
$$
  W(P,Q;F,G)=E[\operatorname{Cov}(F,G\mid P,Q)^2].
$$
对 $a=1,2$ 固定轴向，取速度
$$
             v_3(y,h)=b+\omega y_a,\qquad v_a(y,h)=-\omega h .
$$
用 $R_\theta$ 表其刚体流，$v(y)=b+\omega y_a$。下标 $P,Q,I$ 的微分只移动所标的一组，$I$ 表同时移动 $F,G$。具体地定义
$$
 \begin{aligned}
  \partial_P W &=\lim_{L\to\infty}\partial_\theta|_0
                W(R_\theta P,Q_L;F,G),\\
  \partial_Q W &=\lim_{L\to\infty}\partial_\theta|_0
                W(P_L,R_\theta Q;F,G),\\
  \partial_I W &=\partial_\theta|_0 W(P,Q;R_\theta F,R_\theta G).
 \end{aligned}
$$
对这两笔边界导数，在 $Q$ 侧刚体速度还含整个面的固定切向分量 $-\omega t$。因该张面完整，切向平移对它的全部资料没有影响。

写 $\Gamma,\kappa$ 为条件于 $P,Q$ 的二、三阶累积量，置
$$
 \mathcal N(H;F,G)=2\Gamma(F,G)\Gamma(H,F)\Gamma(H,G)
                                     -\kappa(H,F,G)^2 .
$$
则三个导数存在，并有
$$
 \boxed{\begin{aligned}
    \partial_P W&=-2\lim_{l\downarrow0}d(l)
         \int v(y)\, E[\mathcal N(A_l^y;F,G)]\,d^2y,\\
    \partial_Q W&= 2\lim_{l\downarrow0}d(l)
         \int v(y)\, E[\mathcal N(B_l^y;F,G)]\,d^2y,\\
    \partial_P W+\partial_Q W+\partial_I W&=0.
 \end{aligned}}                                                     \tag{1}
$$
若 $\omega=0$，前两式也就是在两面均完整、另一张不动时的普通导数。对磁窗使用[三点稿](third.md)的归一。$t$ 及位置都限制在保持各缓冲的紧集时，后文的收敛对位置积分或分布微分都适用。

## 固定一张整面

把 $Q_L$ 先分为有限类别 $Y$。用逆刚体运动把 $P$ 拉回原位，故每一类 $c$ 对应的四个量
$$
   p=E[\mathbf1_c\mid P],\qquad u=E[\mathbf1_c F\mid P],\qquad
   w=E[\mathbf1_c G\mid P],\qquad h=E[\mathbf1_c FG\mid P]
$$
各自的导数为 $L_v$ 作用于该量。$L_v=-\mathcal R_3(v)$，负号因上侧读数作逆运动。这里先对有刚体导数的磁柱使用仿射通量，继以分离的过渡层及通量二次上盖传给实际读数。固定 $L$ 时，删去概率为零的类别，$p$ 有正下界。置 $m=u/p,n=w/p,\gamma=h/p-mn$。所需微分的量为 $\sum_c E\Psi$，其中 $\Psi=p\gamma^2$。对四个分量任取直线方向，以点表沿线求导，有
$$
     \ddot\gamma=-2(\dot p/p)\dot\gamma-2\dot m\dot n,\qquad
                 \ddot\Psi=2p(\dot\gamma^2-2\gamma\dot m\dot n).
                                                                    \tag{2}
$$
由链式法则，$\sum E\langle\nabla\Psi,L_v(p,u,w,h)\rangle$ 是 Hessian 对能量测度的缩并。先在 $v$ 乘光滑截断时用[平方标定](../energy/square.md)。在点 $y$ 以 $H=A_l^y$ 同四份原读数在给定 $P$ 后的协方差作方向，再乘 $d(l)$ 取极限。此时
$$
 (\dot m,\dot n,\dot\gamma)
 =\big(\Gamma^c(H,F),\Gamma^c(H,G),\kappa^c(H,F,G)\big)
$$
上标 $c$ 表给定 $P,Y=c$。代入 (2)，得到 (1) 首行的有限分类版本。

仿射权的截断可去。通量一侧由仿射通量稿 (4)–(5) 之后的远环可和估计。平方项一侧，设 $|y|$ 远大于 $L$ 及两份内读数的支撑半径。先把 $A_l^y$ 投至其附近半宽固定小量的半盒壁，振幅 $U_l$ 有 $E U_l^2\le C l^3$。给定 $P$ 后，该壁与 $(F,G,Y)$ 的联合资料相对密度比误差为 $O_L(|y|^{-2p_*})$，$p_*>1$ 为严格自由壁臂指数。确实按 03 [两处壁臂 (3)](../../20261211-ising-c4-03-even-channel/plane/diagonal.md)的证明，在两组间插入距离档的侧顶面，壁到它和它到另一组各有一笔严格壁臂。再限制 $Y=c$ 并重新归一，误差至多固定倍。因而 $\Gamma^c(H,F),\Gamma^c(H,G),\kappa^c(H,F,G)$ 各至多 $C_L U_l |y|^{-2p_*}$，把 $F,G,FG$ 分别使用即可。平方后乘 $d(l)$ 取期望得到 $C_L|y|^{-4p_*}$，可乘一次位置。固定 $L$ 时与分类无关。

## 完整顶片再到整面

先令有限分类穷尽顶片。对每个固定紧支截断，右端的 $l\downarrow0$ 与新增资料极限可交换。用[板厚变化 (3)](gap.md)的方法，对 $F,G,FG$ 的条件协方差除以同一个 $w_l(y)$。所得有界系数有公共位置模，误差一致于分类。三阶式只额外使用 $F,G$ 的条件均值和协方差，它们与 $y$ 无关。把位置分成有限小片，每片以固定位置代替系数，用 $d(l)w_l^2 d^2y$ 的二次强收敛及局部质量二次矩，再在固定 $l$ 使用条件鞅。这样也能从完整顶片传至整张顶面。

对完整的顶片，远尾的常数及起始半径均可与 $L$ 无关。原格先固定顶片的全部自旋，剩下的图为半空间的删图加共同实场。故现在只需对 $F,G$ 所在固定紧区与 $y$ 附近小壁使用上述两笔严格臂。传递按[屏蔽稿末节](../../20261211-ising-c4-03-even-channel/trace/slab.md#从格到场)及固定宽度的磁窗分离替换。由此得到 (1) 首行的极限。微分与分类的交换由下段给出。第二行把上下反射，正向高度速度换号。$Q$ 高度处的水平常速通过另作切向平移消去，即得所述符号。

## 为什么可以相加

只对有界紧区内的一组 $T=(F,G,FG)$ 进行投影。先固定足够大的 $L$。关于只转动其中一张面的一维参数 $\theta$，$|\theta|<c/(1+L)$，考虑两种资料，
$$
        \mathcal A=(R_\theta P_L,Q_L),\qquad
        \mathcal B=(R_\theta P,Q_L).
$$
它们保持嵌套。交换上下同理。对于任一组资料 $\mathcal E$，令 $m_{\mathcal E}=E[T\mid\mathcal E]$。对固定光滑函数 $\Phi$，在 $T$ 的有界值域凸包的邻域内使用它，则
$$
           |\partial_\theta^k E\Phi(m_{\mathcal E})|
                      \le C_k(1+L)^{C_k},\qquad k=0,1,2,3.          \tag{3}
$$
先把各片或整面作任意有限分类，按刚体坐标保持标签。将运动改写成只移动 $Q_L$ 和内读数组，另一张面不动。对每一联合事件 $e$，概率的各阶导数以及 $E[\mathbf1_e T]$ 的各阶导数，绝对值均由 $C_k(1+L)^{C_k}\Pr(e)$ 上盖。确实取包住活动组且离开固定面的不交过渡层，使用[倾斜稿 (3)](../action/tilt.md)的 Ward 插入。内读数留固定正距，所需体积与刚体速度至多为 $L$ 的多项式，分离壳代表有同阶上盖。各阶的插入与联合指示直接相乘，故保留概率因子。取商、求和得 (3)，不使用依类别数的逆概率。任意有限阶均可作这一证明。按条件鞅逐点取分类极限，较高阶一致上盖给内紧区上的逐阶收敛。对移动内读数组的偏导或多参数混合偏导，用分开的过渡层即可。

取
$$
    \Phi(m)=(m_3-m_1m_2)^2,\quad
    J_{\mathcal E}=E\Phi(m_{\mathcal E}),\quad
    U=E|m_{\mathcal B}|^2-E|m_{\mathcal A}|^2.
$$
由条件 Jensen 及有界 Hessian，
$$
     U\ge0,\qquad
     |J_{\mathcal B}-J_{\mathcal A}|
       \le C E|m_{\mathcal B}-m_{\mathcal A}|^2=C U .              \tag{4}
$$
这里线性项对较小资料条件化后正好为零。水平位置由平板屏蔽 $U(0)\le C e^{-c'L}$。对 $CU\pm(J_{\mathcal B}-J_{\mathcal A})$，由 (4) 两侧非负，(3) 给出二阶多项式上盖，故在 $\theta=0$ 的导数均为 $O(e^{-c''L})$。具体取两侧差商步长 $e^{-c'L/3}$ 即可。于是 (1) 首两行也可分别使用两张有限方片的导数取极限。这一步只在水平位置用了格上屏蔽，无须斜交面条件律的格上逼近。

两张有限方片与内读数组一起刚体运动时 $W$ 恒定，所以三个偏导之和为零。内读数一项的导数可直接传到完整两面。比如对 $F,G$ 使用光滑磁窗的刚体导数，有限片预测按鞅收敛，乘积按磁窗各阶矩收敛。对一般分离有界读数，单独移动内组所需的过渡层大小固定，(3) 的常数可与 $L$ 无关，故亦可取极限。于是 (1) 末行成立。纯高度平移时，完整平行面的条件预测可由方片一致逼近，前述积分表达式在厚度紧段有一致可积上盖，沿高度积分即得普通导数的分布版本。再由平行位置的指数屏蔽和 (3) 对 $L,2L$ 两组嵌套资料重复 (4) 的差商论证，在每个厚度紧段导数一致逼近，故确为普通导数。
