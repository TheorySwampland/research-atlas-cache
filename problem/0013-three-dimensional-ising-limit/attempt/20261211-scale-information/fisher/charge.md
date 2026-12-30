# 零动量的精度积分可以检出完整场律

## 对象

固定三维最近邻单位耦合、精确临界零场的无限体积自由态。$X$ 为任一真实方差一切线。用 [精度积分 (1)–(7)](precision.md) 的记号和输入，再用 t13s 的 [任意有号图样投影 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)、[远端磁化泛函 (1)–(3)](../../20261211-tangent-uniqueness/transport/charge.md)、[相对混合](../../20261211-tangent-uniqueness/fk/mixing.md) 和 t15k 的 [后验核局部化 (3)–(4)](../../20261211-c4-06-exterior-response/information/kernel.md)。沿用这些候选稿的前提。结论不预设任一条切线有尺度律。

写 $Y_t=W+\sqrt t X$，$C_t$ 为真实后验协方差，$B_t=E C_t$。记
$$
 \rho_t(x)=\int C_t(x,y)\,dy,\qquad
 b_t=E\rho_t(x),\qquad a_t=\frac{E\rho_t(x)^2}{b_t}.
$$
逐点量按几乎处处理解。期望与 $x$ 无关。对一枚柱函数
$$
       F=\Phi(X(f_1),\ldots,X(f_m))
$$
取实光滑紧支磁窗 $f_i$，$\Phi$ 二阶连续可微，一、二阶导数有界。可以有复值，各坐标分别应用下述实公式。定义
$$
 \begin{split}
    c_t^F(x)&=\operatorname{Cov}(F,X(x)\mid Y_t),\\
    \Gamma_t(F)&=\frac1{b_t}\, E\int c_t^F(x)\,dx,\\
    J_t(F)&=\frac{t}{b_t}\,E\int c_t^F(x)(\rho_t(x)-a_t)\,dx,\\
    \partial_{\mathbf1}F&=\sum_i \partial_i\Phi(X(f_1),\ldots,X(f_m))
                                                     \int f_i .
 \end{split}                                                         \tag{1}
$$
取 [远端磁荷](../../20261211-tangent-uniqueness/transport/charge.md) 的 $\mathcal L_X$，其单位为 $\mathcal L_X(X(f))=\int f$。

## 结论

有精确公式
$$
 \boxed{\quad
     \Gamma_u(F)-\Gamma_v(F)=\int_u^v J_t(F)\,\frac{dt}{t}
                                             \quad(0<u<v),
       \qquad
     \mathcal L_X(F)-E\partial_{\mathbf1}F
                          =\int_0^\infty J_t(F)\,\frac{dt}{t}.
 \quad}                                                              \tag{2}
$$
两端有一致幂余量。存在 $\zeta>0$，使
$$
 \begin{aligned}
 |\Gamma_t(F)-\mathcal L_X(F)|+|J_t(F)|
                       &\le C_F t^\zeta             &&(0<t\le1),\\
 |\Gamma_t(F)-E\partial_{\mathbf1}F|+|J_t(F)|
                       &\le C_F t^{-\zeta}           &&(1\le t).
 \end{aligned}                                                       \tag{3}
$$
常数不依赖所选切线。低精度端还有随机函数估计。固定任一紧支光滑概率窗 $\phi$，则
$$
 \left\|\int\big|c_t^F(x)-\mathcal L_X(F) C_t(\phi)(x)\big|dx
                                          \right\|_{L^2(\Pr)}
                         \le C_{F,\phi} b_t t^\zeta\qquad(t\le1).   \tag{4}
$$

只取 $F=\sin X(h)$，遍历非负光滑紧支实窗 $h$，(2) 的无权积分值已经唯一决定 $X$ 的全律。尤其无需同时知道特征泛函作为分母。最后一节给出证明。不同切线上积分相等仍待证。

## 量级和可积性

记 $g(r)=(\mu_r/r^3)^{1/2}$，$t\mu_r=1$，取任一满足该式的 $r=r_t$。有
$$
        c(s/r)^\beta\le g(r)/g(s)\le C(s/r)^\alpha
              \qquad(0<s\le r),\qquad 1/2<\alpha\le\beta<3/4.
                                                                    \tag{5}
$$
在各自盒上适用的相同估计来自 [滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)。$r\to\infty$ 对应 $t\downarrow0$。$r\to0$ 对应 $t\uparrow\infty$。另外 $b_t\asymp 1/t$。换尺度 (7) 把 $t\rho_t(x)$ 的分布变为单位精度的对应量，所有固定次矩一致有界。更详细地，对任意 $j<\infty$、$N<\infty$，
$$
    \left\|\int_{|x-y|>Lr} C_t(x,y)\,dy\right\|_j
                           \le C_{j,N}\, b_t(1+L)^{-N} .            \tag{6}
$$
这是 [位移矩 (4)](precision.md#核与尾部) 的同一证明。每一层先用确定性上盖 $K$ 的行和支付 $j-1$ 次，再用平均屏蔽支付最后一次。下文也可在被积量乘 $1+\rho_t(y)/b_t$ 后使用 (6)。在 $r=1$ 单位下，按层用 Minkowski、Hölder 和
$\|C_t(x,y)\|_j\le K(x-y)^{1-1/j}(E C_t(x,y))^{1/j}$
即可，层内再用 Hölder 分开 $K$ 与 $E C_t$。这也证明 $a_t\lesssim b_t$。

令 $H=\sum_i\|\partial_i\Phi\|_\infty |f_i|$。按有界导数，$X(H)\pm F$ 在原格逐站递增，故在任意逐站报告条件下
$$
               |c_t^F(x)|\le C_t(H)(x).                             \tag{7}
$$
先对非负窗积分，用 FKG 取格极限和报告盒极限，即知有该密度。若 $\Phi$ 为复值，可对稠密相位的实部用同一估计。给定其余真自旋时，格上仍成立。(6)–(7) 证明 (1) 绝对可积。给线性目标 $F=X(\phi)$ 时有
$$
                 \Gamma_t(F)=1,\qquad J_t(F)=0                     \tag{8}
$$
由平移不变及 $a_t$ 定义。

[有限增量 (5)](precision.md#精度导数) 的两目标可以取 $F$ 与 $X(g)$，被积项变为 $E\int c_t^F(x) C_t(g)(x)\,dx$。证明中对固定盒条件矩的步骤对 $F$ 仍然成立，由其任意阶矩和 (7)。空间尾亦由 (7) 化为线性目标。取 $g$ 为增大立方的指示，利用 (6)–(7) 积分和支配收敛，于是
$$
       \frac d{dt} \left(b_t \Gamma_t(F)\right)
                      =-E\int c_t^F(x)\rho_t(x)dx,
       \qquad b_t'=-E\rho_t(x)^2 .
$$
在正紧区间按积分成立，得到 (2) 的第一个等式。

## 低精度时的预测

以
$$
            F_0=F-EF-\mathcal L_X(F)X(\phi)
$$
作为目标，先证
$$
         \|E[F_0\mid Y_t]\|_2\le C_{F,\phi} g(r) r^{-\gamma}
                                  \quad (r=r_t\gg1),\qquad\gamma>0.
                                                                    \tag{9}
$$
取 $1\ll D\ll r$。可以先给出半径 $D$ 外的全部真实自旋，再给出内报告。第一步的条件均值以 $C g(D)D^{-\eta}$ 上盖，因为 $F_0$ 的磁荷为零，由 [有号图样 (2)](../../20261211-tangent-uniqueness/higher/signed.md)。具体地在格距 $1/R$ 上用本格期望中心化，取 $X_R(\phi)$ 的整胞积分，磁系数恰为原格磁单位乘 $\int\phi$。扣掉本格精确磁系数比。该比有一致界且趋于 $\mathcal L_X(F)$，由 [远端换算 (3)](../../20261211-tangent-uniqueness/transport/charge.md)，测试有至多线性增长并有任意固定阶矩。于是可逐格使用 (2)，以逐图样上界处理外端，常数不依格站数。此项只用无报告的真先验。

给出外部后，只增加内报告，条件均值的二次增益由高斯增量和 (7) 上盖于
$$
      C_F t\int_{|x|\le C D}(K*H_0)(x)^2 dx
                     \lesssim_{F,\phi} t D^3 g(D)^4 ,
$$
其中 $H_0=H+C_{F,\phi}\phi$。格上在给定真外部的图先撤去实场、再补回删去的键，故可以用整个无限格的零场二点作上盖。该项可直接在格上求和，近区用固定盒二点行和，远处用 (5) 且 $4\beta<3$ 作几何求和。只读任意固定物理盒的真实报告所得的预测二次范数不超过这个附加试验，因为外部真实自旋已经给出。沿格列用 [盒内收敛](../posterior.md#盒内逐站报告) 传到任意固定报告盒，再穷尽报告盒即可。故
$$
  \frac{\|E[F_0\mid Y_t]\|_2^2}{g(r)^2}
        \lesssim_{F,\phi}
             (r/D)^{2\beta}D^{-2\eta}
                         +(D/r)^{3-4\beta}.
$$
取 $D=r^{1-\epsilon}$，其中 $\epsilon$ 充分小，得 (9)。条件均值按精度单调，或者把 $t$ 换成 $2t$ 后用有界倍率比较，可得 (9) 也适用于 $Y_{2t}$ 的预测。

## 一份额外报告

第一个报告 $Y_t$ 给定后，再给一份 $\sqrt t X+W'$，$W'$ 独立。以两报告预测的 $F_0$ 条件均值记作 $P$，它的二次范数等于 (9) 中 $2t$ 的值。对任一半径 $Lr$ 内的二次单位测试 $u$ 有
$$
  t|\langle c_t^{F_0},u\rangle|^2
      =|\operatorname{Cov}(P,\sqrt t X(u)+W'(u)\mid Y_t)|^2
      \le E[|P|^2\mid Y_t]\,(1+t\|K_{B_{Lr}}\|_{\rm op}).
$$
先对可数稠密集取交，再取上确界，右端与 $u$ 无关。对 $L\ge2$，$1+t\|K_{B_{Lr}}\|_{\rm op}\lesssim L^2$，按 (5) 的行和。故
$$
  \left\|\int_{|x|\le Lr}|c_t^{F_0}(x)|\,dx\right\|_2
        \lesssim_{F,\phi}
         (Lr)^{3/2}\,t^{-1/2}\,L\, g(r) r^{-\gamma}
        \lesssim b_t L^{5/2}r^{-\gamma}.                            \tag{10}
$$
对左边的一次期望在被积量乘 $\rho_t(x)/b_t$ 时，仍有 (10) 右端上盖。为此对概率和 $x$ 的乘积测度用 Cauchy，第二因子的二次范数为 $O((Lr)^{3/2})$。球外用 (6)–(7) 得任意 $O_N(b_t L^{-N})$。取 $L=r^{\gamma/5}$，即证 (4)。结合 (8)，(10) 的加权版也证明 (3) 第一行。

## 高精度端

现取 $t\gg1$，于是 $r=r_t\ll1$。令 $D$ 为包含全部固定磁窗支撑及其一单位邻域的固定立方。在 (1) 中可将 $x$ 积分截在 $D$，归一后只损失任意 $O_N(r^N)$，由 (6)–(7)。置
$$
       \xi=(X(f_i))_i,\qquad \bar\xi=E[\xi\mid Y_t],
       \qquad G_i=\partial_i\Phi(\xi).
$$
用报告直接估计各项再用条件 Jensen，有
$$
                  \|\xi-\bar\xi\|_j\le C_{j,F} t^{-1/2}.
$$
一阶 Taylor 展开给
$$
      F=\Phi(\bar\xi)+\sum_i\partial_i\Phi(\bar\xi)
                          (\xi_i-\bar\xi_i)+U,\qquad
                            \|U\|_2\lesssim_F t^{-1}.
$$
在两个积分中分别取随机权 $w(x)=1$ 和 $w(x)=(\rho_t(x)-a_t)/b_t$。利用 $2|w(x)w(y)|\le w(x)^2+w(y)^2$，有
$$
 E\int_{D^2} |w(x)| C_t(x,y)|w(y)|\,dx\,dy
           \le E\int_D w(x)^2\rho_t(x)\,dx\lesssim_D b_t .
$$
因此余项的协方差积分除以 $b_t$ 后为 $O_F(t^{-1/2})$，由条件 Cauchy 和上述二次型界。这一步只需在给定 $Y_t$ 后将 $w$ 作为确定测试，可先在有限分片上作条件 Cauchy，再以二次范数逼近。完整条件协方差型在 $D$ 上由 $K_D$ 的范数支配。线性项将 $\partial_i\Phi(\bar\xi)$ 换成 $G_i$ 所费亦为 $O_F(t^{-1/2})$，由 (6) 的带权版本及 Cauchy。把积分重新扩至全空间，再用 Fubini 得
$$
 \begin{aligned}
 \Gamma_t(F)-E\partial_{\mathbf1}F
   &=\sum_i\int f_i(y)E[G_i U_t(y)]\,dy+O_F(t^{-1/2}+r^N),\\
 J_t(F)&=t b_t\sum_i\int f_i(y)E[G_i V_t^*(y)]\,dy
                                         +O_F(t^{-1/2}+r^N),\\
 U_t(y)&=\rho_t(y)/b_t-1,\\
 V_t^*(y)&=b_t^{-2}\int C_t(y,x)(\rho_t(x)-a_t)\,dx .
 \end{aligned}                                                       \tag{11}
$$
$U_t,V_t^*$ 均中心化，后者由平移不变与协方差对称。两者各固定阶矩均一致有界。

为估 (11) 的配对，先把 $U_t(y)$ 或 $V_t^*(y)$ 换为只读 $y$ 周围距离 $Lr$ 内报告的中心化函数，二次误差为任意 $O_j(L^{-j})$。说明这一点。换单位使 $t=1$，保留 (11) 中的确定性系数，$x$ 和 $\rho_t(x)$ 内的积分点均限于距离 $y$ 不超过 $L/8$ 的立方。尾部用 (6)。再将条件核分别换成只给出半宽 $L$ 的同心立方报告时的核。由 [相邻大盒比较 (4)](../../20261211-c4-06-exterior-response/information/kernel.md) 按倍宽求和，每项的任意固定次范数误差至多 $C_j L^{-j}(1+K)$。核乘积中的另一因子直接以 $K$ 上盖。两个空间积分只损失固定多项式幂。最后减去新函数的均值。该论证按 $y$ 积分或几乎处处进行均可。

取 $L=r^{-1/4}$、$d=r^{3/8}$。在 $G_i$ 的每枚窗中挖去距 $y$ 小于 $d$ 的部分，二次误差由 (5) 的二点行和及 Lipschitz 性至多 $C_F d^{3-\beta}$。此时两个读数相隔，局部报告端可先积分独立仪器。由 [相对混合](../../20261211-tangent-uniqueness/fk/mixing.md) 及 (5)，中心化配对至多 $C_F(Lr/d)^\alpha$。这个相对界在连续场上可由两端任意有界柱函数先于固定几何取格极限，再用单调类与截断得到。故 (11) 的两项均有正幂上盖。用 (5) 将 $r$ 的幂换为 $t$ 的幂，证得 (3) 第二行。令 (2) 第一式的两端分别趋零、无穷即得完整积分式。

## 不用已知的特征泛函

定义
$$
     D_X(h)=\int_0^\infty J_t(\sin X(h))\,\frac{dt}{t},
             \qquad m_X(h)=E\cos X(h).
$$
由 (2)，$D_X(h)=\mathcal L_X(\sin X(h))-(\int h)m_X(h)$。对任一固定非零非负窗 $h$，函数 $z\mapsto D_X(z h)$ 是不恒为零的整函数。整性由 $\mathcal L_X$ 在固定盒上的 $L^1$ 上界和零场指数矩。若恒为零，取纯虚 $z$，由翻号奇性将双曲正弦换成指数，得到
$$
     \mathcal L_X(e^{u X(h)})=u\Big(\int h\Big)E e^{u X(h)}
                                           \qquad(u>0),
$$
与同一个 $L^1$ 上界矛盾。

取平移窗 $\tau_y h$，则
$$
       D_X(h+\tau_y h)\longrightarrow
                2 D_X(h)\,m_X(h) \qquad(|y|\to\infty).               \tag{12}
$$
这只用 [多盒式 (2)](../../20261211-scale-rigidity/response/addition.md) 的磁荷部分，给出不需热输入的短证明。格上在两个有界支撑周围各取半宽 $\asymp |y|R/5$ 的分隔面。两个中心化局部读数条件到各自面后，其上确界均为 $O(g(|y|))$，由相对混合。两面联合上远磁泛函的范数为 $O(1/g(|y|))$，故两个中心化积的磁荷为 $O(g(|y|))$。均值的交叉项也趋零。最近邻分隔使条件化不改产品均值和远磁荷。对两个复指数应用此式，先固定距离取格极限再送距离趋无穷，取虚部即得 (12)。

于是若 $D_X,D_Z$ 在全部非负紧支光滑窗上相同，则对每个固定非负 $h$，由 (12) 在 $D_X(uh)\ne0$ 的 $u>0$ 处有 $m_X(uh)=m_Z(uh)$。连续性补齐离散零点。非负窗的有限正线性组合和解析延拓给全部有号紧支窗的特征泛函，Schwartz 连续性及柱律决定性给整场同律。结合 [归一单位的量词](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)，所有实际切线的 $D_X$ 相同等价于 Comparator C。

本页证明的是任一切线内部的精度积分和全律检出。即便零动量标量 $t b_t$ 已知在不同切线上相等，(1) 中条件协方差与行和的混合项仍可能不同。
