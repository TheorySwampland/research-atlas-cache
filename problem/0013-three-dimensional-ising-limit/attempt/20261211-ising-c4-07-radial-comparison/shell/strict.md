# 平移熵在每个内点的严格性

采用[平移熵极限 (1)–(4)](limit.md)、同端的[微观乘子和局部质量 (1)–(5)](../review-heat/mass.md)、t15g [小片质量 (1)](../../20261211-ising-c4-03-even-channel/mass.md)、[面梯度正则 (1)–(6)](../../20261211-ising-c4-03-even-channel/regular.md)及所列候选输入。无须[相对梯度进入位置和记录联合闭型](transfer.md)。t15j [普通热浴的凸序 (1)](../../20261211-ising-c4-05/evolution/heat-entropy.md)已经独立得到与前页相同的单调性。本页说明等号及一枚空间跳跃下界。查重后 t16x [精确空间跳项 (1)–(3)](../../20261211-ising-kac-fold/mirror/jump.md)还给出了无额外系数的完整空间项。用该稿 (1) 可直接跳至本页 (5)，只需再看最后一节的匹配及 (6)–(7)。本页 (2)–(4) 为保留原符号的独立弱下界。

## 结论

沿用前页的 $I(t),H_t,V_t,W_t,R_t$，令 $u_J$ 表固定端点 $J$ 的真实面预测。若在相对梯度值域所在紧区间上 $\Phi''\ge m>0$，则对任意 $0<t<T$，
$$
   \boxed{\qquad
       I'(t)=0\quad\Longleftrightarrow\quad
       u_F=a u_U+b\quad\text{于 }L^2(\pi_X)
               \text{，某些确定实数 }a,b .
         \qquad}                                                   \tag{1}
$$
故除去这一情形，每个内点都有严格正的导数。$I(t)$ 的连续可微性由正高度余量和[普通链式微分](entropy.md#微分)的首步，那里只需 $D P_t u_J$ 的面能量二次微分、真实面相对梯度的统一上界和分母下界，不用任何位置与记录联合型域。由前页的凸序对 $\Phi(x)-m x^2/2$ 使用，只须证明二次函数 $\Phi(x)=x^2/2$ 的结论。

## 格上必须支付的位置换位

暂用前页格上的记号，$0<t<t'<T$，$r_t=v_t/h_t$，$\lambda_R=\gamma_*R/2$。定义
$$
 \begin{split}
  B_R(t)=\frac{\lambda_R^2}{2}
       \sum_i E_\pi\Big[
           a_i w_{t,i}\big(
               J(h_t r_t^2)_i-2r_{t,i}J(h_t r_t)_i
                                  +r_{t,i}^2 J(h_t)_i\big)\Big].
 \end{split}
$$
这里 $J$ 是[统一热浴的正换位算子](spin.md)。括号是一份非负加权差平方。则
$$
                    I_R(t')-I_R(t)\ \ge\ \int_t^{t'}B_R(v)\,dv .
                                                                    \tag{2}
$$
为证，用[前页 (2)](limit.md)及 $r_t=S v_{t'}/S h_{t'}$，二次函数的括号为
$$
       \tfrac12\big\{S(h_{t'}r_{t'}^2)-2r_t S(h_{t'}r_{t'})
                                    +r_t^2 S h_{t'}\big\} .
$$
将 $S=e^{-(t'-t)\lambda_R\mathcal H}$ 以 $A_\circ+I$ 为基项、$J$ 为插入作有序积分展开。上式对任何正传递代入 $S$ 都非负，因可先把 $r_t$ 处换成任意有理常数再按点取极限。保留恰一次 $J$ 的项，除以 $t'-t$，令 $t'\downarrow t$。该项的算子强极限为 $\lambda_R J$，因为格距已固定。$h_{t'}r_{t'}^2$ 在二次空间连续，仍用透视函数的一阶界。故得到下右导数至少 $B_R(t)$。也可直接将差商在任一内区间积分后用 Fatou，因 $I_R$ 连续非减，积分左侧收敛到两个端点的差，得 (2)。

## 两块分离位置的下界

取两枚 $0\le\phi,\psi\le1$ 光滑紧支面权，支撑互隔正距。以固定正磁窗 $H$ 为基准，令 $\ell_i=x_i^H$，$m_i^R=R\ell_i^2$，并将 $\phi(i/R),\psi(j/R)$ 简写为 $\phi_i,\psi_j$。在这两份支撑内有
$$
 B_R(t)\ge c\,E_\pi\sum_{i,j}\phi_i\psi_j m_i^R m_j^R
        \frac{w_{t,i}}{\ell_i}\frac{h_{t,j}}{\ell_j}
                              (r_{t,i}-r_{t,j})^2 .                 \tag{3}
$$
具体在 $J_{ij}$ 中只保留把标记站 $i$ 填回当前符号的项。这一项的系数至少为 $c\ell_i\ell_j$。按[四格表计算](spin.md#平面条件概率)，两项系数各与两站表的对数交叉比同阶，因有限能且两站表有严格正关联。两站水平距离与 $R$ 可比，对数交叉比由两侧半空间的混合场导数积分给出。有限端场的变动只付固定倍，故有 t15j [两根重开 (2)](../../20261211-ising-c4-05/evolution/rough.md)的 $\alpha_i^\eta(R)\alpha_j^\eta(R)$ 下盖。$\ell_i,\ell_j$ 各由相应振幅乘常数上盖，$a_i$ 有正下界。这就给出 (3)。

置
$$
        B(t)=E\iint \phi(y)\psi(z)[R_t(y)-R_t(z)]^2 M(dy)M(dz).
$$
$B(t)$ 连续。因 $R_t$ 有界且在 $\pi_X M$ 下二次连续，先把 $M$ 在两支撑的总质量截成有界，再以质量二阶矩去截断。以下存在不依赖 $t$ 的 $c_1>0$ 和 $e(\alpha)\to0$，使每个固定 $0<t<T$ 都有
$$
       \liminf_R B_R(t)
                  \ \ge\ c_1\alpha^2 [B(t)-e(\alpha)]
                      \qquad(0<\alpha\ll1).                       \tag{4}
$$

核对此式。令 $\widetilde r_i=x_i^{F_{T-t}}/x_i^{U_{T-t}}$ 为该时刻物理平移的原格比值。对两份支撑的任一固定紧邻域，将某站称为例外，如果
$$
       h_{t,i}/\ell_i<\alpha,\qquad
       w_{t,i}/\ell_i<\alpha,\qquad
       |r_{t,i}-\widetilde r_i|>\alpha
$$
三者中至少一个成立。先在[统一梯度近似 (6)](ordinary.md)中取一非负连续微观乘子 $A$ 逼近 $\omega=\Pi1$。三条梯度同时作替换，乘上 $\sqrt R$ 后平方误差的上极限至多 $C\|A-\omega\|_{\mathscr G_\infty}^2$。各物理正端点与 $\ell_i$ 的比有统一正上下界。故在 $A(\theta_i\eta)>C_0\alpha$ 的站成为例外，三个替换误差至少一项超过 $c_0\alpha^2\ell_i$。其 $m_i^R$ 质量期望的上极限至多 $C\alpha^{-4}\|A-\omega\|^2$。另一些站的质量按[微观乘子 (1)](../review-heat/mass.md)，以一枚连续上盖测试限制 $A\le2C_0\alpha$，上极限至多 $C\rho_{2,0}(A\le2C_0\alpha)$。先固定 $\alpha$ 再让逼近精度趋零，得
$$
   \limsup_R E_\pi\sum_{\rm 例外}m_i^R
                    \le C\rho_{2,0}(\omega\le 3C_0\alpha)\to0 .
$$
所用常数只依赖固定各测试及整个时间段，$\omega>0$ 由[普通热浴稿](ordinary.md)。质量读数的全部固定矩一致有界，故例外质量与总质量的乘积均值也在该顺序趋零，可用一次与三次矩插值再 Cauchy。

在 (3) 只保留两端均非例外的站，两份商乘积至少 $\alpha^2$，差平方可将 $r$ 换成 $\widetilde r$，误差至多 $C\alpha$。去掉例外掩膜时已知费用趋零。按[局部标定 (1)–(2)](../review-heat/mass.md)及固定精度网格逼近，剩下的期望趋于 $(2/u_2)^2 B(t)$。两份质量同在一张面上，使用同一耦合的联合收敛。一般有界 $F$ 可按[前页首节](limit.md)的同界逼近处理。更具体地，先在固定两端时刻比较连续柱逼近，除去例外时只需控制
$E R\sum_i\ell_i^2|\widetilde r_i-\widetilde r_i^{(n)}|^2$。它由 $C R\mathcal E(f-f^{(n)})$ 上盖，$f$ 为该时刻的物理预测。按 t15j [层比较 (1)](../../20261211-ising-c4-05/layer.md)首行及固定正高度的平移谱，该量至多为原读数二次误差乘常数。乘另一份质量后先截断该质量再用统一高矩，故同样成立。这证明 (4)。

由 (2)、(4) 和 Fatou，有
$$
        I(t')-I(t)\ge c_1\alpha^2
                    \int_t^{t'}[B(v)-e(\alpha)]\,dv .
$$
若一处 $I'(t)=0$，则 $B(t)=0$，否则先取 $\alpha$ 充分小，用 $B$ 连续性得到矛盾。对可数分离测试及[满支撑](../../20261211-ising-c4-05/energy/rank.md)应用，利用比值的空间连续性，得
$$
               V_t(y)=q(\xi)\,H_t(y)
                  \quad\text{几乎每张面上的所有 }y .             \tag{5}
$$

## 在该时刻配对两端

固定导数为零的 $t$。先将考察区间缩到 $[c,d]\subset(0,T)$，$c<t<d$ 且 $t-c<T-t$。当作新一段时，上端取 $F_{T-d},U_{T-d}$，下端取 $W_c$。再选择另一下端 $U_{T-2t+c}$，使新下端在时刻 $t$ 恰与上端正窗同高同形。这样修改后导数仍为零。确实新下端起点的格梯度由原下端的固定倍上盖，格热传递保持这个比较。每个时间子段的熵差在[前页 (2)](limit.md)中对下端为非负线性读数，所以新差也由原差同一固定倍上盖。送到切线再取导数即可。

本节改取 $J=U_{T-t}$ 为固定参考窗，记 $G=F_{T-t}$，$M^J$ 为其能量测度，$D^J$ 为其相对梯度。于是 $D^J u_J=1$，$D^J u_G=q$。记 $A$ 为真实面的非负平移生成元。$q$ 是有界变量，并属于 $\operatorname{Dom}D^J$。确实对任一光滑非负非零紧支权 $\chi$，
$$
   q=\frac{\int\chi\,dM^{G,J}}{\int\chi\,dM^{J,J}},
$$
用 t15g [正则 (1)、(6)](../../20261211-ising-c4-03-even-channel/regular.md)。以 $c^J$ 表同一参考下的三点核，则
$$
    (D_z^J q)\int\chi\,dM^J
       =\int\chi(y)[c_G^J(y,z)-q c_J^J(y,z)]\,M^J(dy) .           \tag{6}
$$
这是局部商微分，分母全部负矩由[小片质量 (1)](../../20261211-ising-c4-03-even-channel/mass.md)给出。可数稠密的 $\chi$ 同时成立，(6) 的核对位置局部绝对可积，故
$$
        D_z^J q=c_G^J(y,z)-q c_J^J(y,z)
           \quad\text{于 } \pi_X(d\xi) M^J(dy) M^J(dz)
                          \text{ 几乎处处}.
$$
核的对称性说明 $D_z^J q$ 在给定面时不依赖 $z$。

记
$$
              C_q(\xi)=\int D_z^J q\,M^J(dz).
$$
由[正则稿](../../20261211-ising-c4-03-even-channel/regular.md)的高矩及总质量矩，$C_q$ 二次可积。取 $D^J$ 的伴随，用普通乘积法则，
$$
        A u_G=q A u_J-C_q,\qquad
                (D^J)^*(q^2)=q^2 A u_J-2q C_q .
$$
这些式子可先对有界预测作测试，由该类预测是型核而给出所写二次向量等式。

现在只需在时刻 $t$ 微分配对后的二次熵。正窗的两条梯度相等、时间导数相反。普通链式法则和上式给
$$
 \begin{aligned}
    0=I_{\rm 配对}'(t)
       &= E\int q\,[D^J A u_G-q D^J A u_J]\,dM^J\\
       &= E[(A u_G)^2]-E[(q^2 A u_J-2q C_q)A u_J]
        = E C_q^2 .
 \end{aligned}                                                      \tag{7}
$$
故 $C_q=0$。因 $D_z^J q$ 是空间常数且 $M^J$ 几乎必然有正总质量，得 $D^J q=0$。由 $(D^J)^*D^J=A$，$q$ 在 $A$ 的核内。该核只有常数，按 t13s [远距混合](../../20261211-tangent-uniqueness/fk/mixing.md)及面柱二次逼近即可。因此 $q=a$ 为确定实数。$u_G-a u_J$ 同样为常数，平移半群单射且保持常数，即得 (1)。反向直接由比值恒定成立。

本页只给空间换位损失的一侧不等式及导数为零的完整刻画，并未证明[联合闭型](form.md)中的精确微分平方恒等式。在每一条已有尺度律的切线上也会有严格的平移熵增量，故由此直接按对数尺度求和仍缺一项参考费用。
