# 分离横窗的独立位移与同向对易

Lacia，t16v，2026-12-12。采用 08 [剖面与对偶 (1)–(2)](../../../../20261211-ising-c4-08-even-spectrum/ward/profile.md)、t16x [平直楔及模群](../../../../20261211-ising-kac-fold/modular/wedge.md)与增广楔由内局域元生成的候选前提。本页逐条切线，不需要记录列或谱增长条件。这里的空间有真空。$b$ 表纵动量，$\mu$ 为内部位置概率，$G=bY$，$Y=i\partial_k$。记 $H_g=b\mu(g(Y+\cdot))$，$V_g=e^{iH_g}$，$\mathcal M_\pm$ 为左右平直楔代数。

**查重。** (1) 见 07 [固定子代数](../../../../20261211-ising-c4-07-radial-comparison/chart/factor.md)。有序横窗的 (2) 已有 t16w [倾斜两楔](../../../../20261211-conformal-locality/midpoint/tilt.md)及 07 [同向对易](../../../../20261211-ising-c4-07-radial-comparison/chart/ray.md)更一般的证明。这里保留用另一种几何得到的 (5)–(8)，给出真实法向平移和剖面酉组合的普通强极限。

## 位置支撑

对横轴上的闭集 $I$，记 $P_I$ 为普通谱投影，要求总位置测度 $\rho(dy)=b\mu(dy-Y)$ 在 $I$ 外为零。包括真空。置
$$
     \mathcal N_I=\{C\in\mathcal M_+: C\Omega=P_I C\Omega\}.
$$
则
$$
 \begin{split}
     \mathcal N_I
       &=\mathcal M_+\cap
                  \{V_g:g\text{ 连续},\ g|_I=0,\,
                                  |g(y)|\le C_g(1+y^2)\}' ,\\
     \overline{\mathcal N_I\Omega}&=P_I\mathcal H.                  \tag{1}
 \end{split}
$$
并有如下对易结论。$I$ 为紧区间，$J_0$ 闭，二者严格分离且 $I$ 可向一个横向无穷端直线移开而不遇到 $J_0$，例如 $J_0$ 为 $I$ 右方的闭半线。则
$$
      \boxed{\qquad
                 [\mathcal N_I,\mathcal N_{J_0}]=0 .
             \qquad}                                               \tag{2}
$$
左右楔交换后同理。特别可取任意两枚正距不交的紧横区间。此处的横向代数用**全部**位置测度的支撑定义，不能直接换成一枚抽样落入 $I$，也没有先假定这些代数生成整楔。

先说明 (1)。若 $C\Omega$ 满足支撑条件，则非负 $g$ 在 $I$ 上为零时，$V_g C V_{-g}\in\mathcal M_+$ 与 $C$ 真空腿相同。真空分离性给算子相等。一般实 $g$ 取连续正负部。反向只须取 $g=\min(1,\operatorname{dist}(\cdot,I))$ 的实倍数。对同一 $g$，以 $t\in[0,T]$ 平均 $V_{tg} C V_{-tg}$，其中 $C$ 为任一右楔元。弱算子聚点仍在右楔，真空腿由谱平均为 $P_I C\Omega$，故聚点在 $\mathcal N_I$。由右楔循环性得第二行。特别 $\mathcal N_I$ 是 von Neumann 代数。若 $h\ge0$ 在 $I$ 上为零，$C\in\mathcal N_I$ 还满足
$$
                      C\in\mathcal M(W_h),                         \tag{3}
$$
由共轭公式直接成立。

按 08 的实推进齐次性，$\mathcal N_I$ 在实推进下不变。对 $C$ 作实推进 Gaussian 卷积后，它还有同一真空腿的左楔代表 $C^{\mathrm L}$，由[双代表的构造](difference.md#双代表及点波)得到。$C^{\mathrm L}$ 的真空腿同样在 $P_I$，故 (1) 的左楔版本也适用。推进卷积在宽度趋零时强星收敛到原元。以下只在 $C,D$ 均已有左楔代表的情况下证明 (2)，不控制撤磨光时左代表的范数。

## 小法向平移所保留的剖面

记 $\tau_p$ 为物理平移共轭，$U(p)$ 为其酉。若 $\delta>0$，
$$
       \tau_{-\delta e_u}\mathcal M(W_g)\subset\mathcal M(W_h)
      \quad\hbox{只要}\quad
            h(y)\le \inf_z\left\{g(z)+\frac{(y-z)^2}{2\delta}\right\}.
                                                                    \tag{4}
$$
事实上 $(u,v,x)$ 处 $u<0$ 的光面上界函数为
$v+(x-z)^2/(-2u)$。将 $u$ 改为 $u-\delta$ 后的新函数是原函数与 $(y-z)^2/(2\delta)$ 作下确界卷积，直接配方即可。对楔内部点可先把 $v$ 稍减以保留严格余量。区域包含给 (4)。

固定 $D\in\mathcal N_{J_0}$。若 $h_x\ge0$ 为一族光滑剖面，共同上盖 $K$，共同紧支撑到 $J_0$ 距离至少 $3d_0>0$，则对 $\lambda>0$，
$$
     D,\ D_\delta:=\tau_{-\delta e_u}D
        \in\mathcal M(W_{\lambda h_x})
                     \qquad(2\delta\lambda K\le d_0^2).
                                                                    \tag{5}
$$
第一项由 (3)。取光滑 $g$ 在全部支撑的 $d_0$ 邻域为 $\lambda K$，在 $J_0$ 为零，处处非负。$D\in\mathcal M(W_g)$。对 $y$ 在支撑中，(4) 的下确界里，$|y-z|<d_0$ 时有第一项 $\lambda K$，其余靠第二项。支撑外只要求非负，于是得 (5)。

## 独立移动一段支撑

令 $C\in\mathcal N_I,\ D\in\mathcal N_{J_0}$。以下证明当 $x$ 足够小时，
$$
        \boxed{\quad
          \|[C,D]\Omega\|=\|[\tau_{x e_y} C,D]\Omega\| .
                  \quad}                                           \tag{6}
$$
取 $\lambda>0,\ \eta=\pm1,\ x=\eta\lambda\delta$。先固定 $x\ne0$，再送 $\lambda\to\infty$。写 $C_x=\tau_{x e_y}C$，由横移协变性它在 $\mathcal N_{I+x}$。取非负光滑紧支 $h$，在 $I$ 邻域等于 $c+\eta y$，$c$ 取到足够大，支撑与 $J_0$ 有严格余量。又取 $h_x$ 在 $I+x$ 邻域等于 $c-|x|/2+\eta y$，支撑和上盖符合 (5) 的共同条件。可对充分小的 $|x|$ 取同一外截断。再将 $|x|$ 取到满足 (5)。记
$$
       C_\lambda=V_{\lambda h} C V_{-\lambda h},\qquad
       C'_\lambda=V_{\lambda h_x} C_x V_{-\lambda h_x}.
$$
二者在右楔。因各自的剖面可由 (1) 换成在相应支撑上相同的仿射函数，故
$$
 \begin{aligned}
      C_\lambda\Omega
         &=e^{i\lambda c b} L_{\eta\lambda} C\Omega,\\
      C'_\lambda\Omega
         &=e^{i\lambda(c-|x|/2)b}L_{\eta\lambda} C_x\Omega,
                          \qquad L_p=e^{ip bY}.
 \end{aligned}
$$
在 $L_p$ 把坐标送到 $(u,v+py+p^2u/2,y+pu)$ 的约定下，
$$
       U(-\delta e_u)L_{\eta\lambda}
         = L_{\eta\lambda}
            U(-\delta e_u+x e_y-\lambda |x| e_v/2).
$$
所以
$$
      \|(\tau_{-\delta e_u} C_\lambda-C'_\lambda)\Omega\|
                      =\|(U(-\delta e_u)-1)C\Omega\|\to0 .          \tag{7}
$$
上式只在真空腿，尚不能对一般移动中的输入取极限。

先看 $C_\lambda D\Omega$。平移后把 $D_\delta\Omega$ 换为 $D\Omega$，误差至多 $\|C\|\|(U(-\delta e_u)-1)D\Omega\|$。$\tau_{-\delta e_u} C_\lambda$ 和 $C'_\lambda$ 均在右楔，故在差作用到 $D\Omega$ 时，可将 $D^{\mathrm L}$ 放到左方。由 (7) 得
$$
        \|U(-\delta e_u) C_\lambda D\Omega
                                      - C'_\lambda D\Omega\|\to0.
$$
再看 $D C_\lambda\Omega$。先用 (7) 在平移后内槽换成 $C'_\lambda\Omega$。它有代表
$$
           V_{\lambda h_x}(\tau_{x e_y} C^{\mathrm L})V_{-\lambda h_x}
                                  \in\mathcal M(W_{\lambda h_x})' ,
$$
范数不依赖 $\lambda$。因此 (5) 给
$$
     \|(D_\delta-D)C'_\lambda\Omega\|
       \le\|C^{\mathrm L}\|\|(U(-\delta e_u)-1)D\Omega\|\to0.
$$
这证明反序的同一结论。两个原序和反序分别相减，然后用 $D$ 与 $V_{\lambda h},V_{\lambda h_x}$ 均对易，即得 (6)。整个步骤不需要 $D$ 在 $u$ 方向算子范数连续，也不预设一阶内部生成元的自伴性。

## 位移的强极限

上一步还给出不必将 $I$ 移至无穷的结论。令
$$
       Q_{\lambda,x}
            = V_{-\lambda h_x} U(-|x|e_u/\lambda) V_{\lambda h}.
$$
对于任一有正间隔的 $I,J_0$，包括 $I$ 两端都有 $J_0$ 的情形，对足够小的实 $x$ 有
$$
       \boxed{\quad
           Q_{\lambda,x} C D\Omega\to C_x D\Omega,\qquad
           Q_{\lambda,x} D C\Omega\to D C_x\Omega
             \quad(\lambda\to\infty).
          \quad}                                                  \tag{8}
$$
这是 (7) 后两条误差式分别用 $V_{-\lambda h_x}$ 左乘。先对有双代表的元取极限，再用真空腿的强星逼近和 $Q_{\lambda,x}$ 的酉性传到一般有界元。无须两种乘积相等。特别二者及其与任意多份相同支撑条件乘积的内积都保持。取 07 [等距乘积](../../../../20261211-ising-c4-07-radial-comparison/chart/factor.md)时，第一种次序即将第一份张量波独自作横移，第二份不动。确实 $D\Omega$ 可由对楔同一支撑的有界元真空腿逼近，之后由等距性延至所有张量向量。第二种次序对应反转区间次序后的等距乘积。

## 去往无穷端

横移 $x$ 对交换子真空腿的范数连续。沿 $I$ 不碰 $J_0$ 的开横移区间逐点用 (6)，范数在其上局部常数，因而恒定。以下说明该区间通向无穷时常数为零。

由楔生成与 Kaplansky 稠密性，可用右楔内有界的局域元 $A,B$ 分别将 $C,D$ 的真空腿逼近至任意精度，且算子范数有共同上盖。则用 $A_x=\tau_{x e_y} A$，有
$$
 \begin{aligned}
   \|(C_xD-A_x B)\Omega\|
        &\le \|D^{\mathrm L}\|\|(C-A)\Omega\|
                    +\|A\|\|(D-B)\Omega\|,\\
   \|(DC_x-B A_x)\Omega\|
        &\le \|C^{\mathrm L}\|\|(D-B)\Omega\|
                    +\|B\|\|(C-A)\Omega\|.
 \end{aligned}
$$
这用了横向物理平移双向保持两楔。对固定 $A,B$，$|x|$ 足够大时二者严格类空，$[A_x,B]=0$。故 (6) 的常数为零。最后由真空对右楔分离得算子对易，再撤推进卷积。这证得 (2)。

本页尚未证明 $\mathcal N_I$ 对有界 $I$ 一定有非纯量元，也未证明各小横区间的代数生成整楔。不能从 (2) 直接认定横向张量积结构。
