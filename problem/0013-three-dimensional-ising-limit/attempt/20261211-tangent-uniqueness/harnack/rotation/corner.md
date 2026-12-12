# 插入一枚局域元的双尖角反射

固定题定三维最近邻临界自由态的任一实际磁切线。沿用[小角斜面 (1)](oblique.md)、t16w [四分之一圈 (3)–(6)](../../../20261211-conformal-locality/midpoint/quarter.md)、06 [任意小角 (1)](../../../20261211-c4-06-exterior-response/jetcheck/bridge.md)及其候选前提。下文给同时读两份真面记录时的一种插入估计。只在一段实快度上要求插入元与两侧精确对易。证明直接在这段上反射，不需要快度 Gaussian 卷积，也不在非对易的两条实尾上估计高能图。

## 适用条件

正楔 $W_+=\{x>|t|\}$，负楔 $W_-=-W_+$。用 $T(p)$、$\tau_p$ 表平移酉及其共轭，$B(s)=e^{isK}$、$\alpha_s$ 表使 $v=(t+x)/\sqrt2$ 乘 $e^s$ 的推进及其共轭。$D$ 为物理能量，$E=1+D$，$\mathcal D_\infty=\bigcap_l\operatorname{Dom} E^l$。内积第二槽线性。给定 $d,T_0>0$，取零面记录
$$
    P\subset\{x>d,\ y^2<T_0x\},\qquad L\subset\{x<-d\},\qquad
           H=1+\sqrt{T_0/d},\qquad d_0=\min(d,1).
$$
第一片允许沿 $y$ 平移，亦可改用[有限变宽区域](oblique.md#有限变宽区域)及相应的 $H_*$。左右可交换。取源中心 $p=(p_t,p_x,0)$，$|p_t|+|p_x|\le d/4$。对每个 $p$ 在**相对该点的坐标**中给两份型 $P_p^\pm$，可依赖调制参数。要求如下。

1. 两份型 Hermitian，在某固定阶能量图上连续，粗上盖可任意大。它们满足 $P_p^+\Omega=P_p^-\Omega=w_p$，允许 $w_p$ 只在负图。$Z=\int T(p)w_p\,d^2p$ 为 Hilbert 向量。积分按负图，假定所有固定参数下的粗图上盖对源可积。
2. $P_p^\pm$ 与 $W_\pm$ 内紧局域、平移光滑的有界元在 $\mathcal D_\infty$ 上按型精确交换。只用同一实参数时的交换。
3. $g$ 为固定有界自伴局域元，$g_p=\tau_{-p}g$ 保持 $\mathcal D_\infty$ 并在该空间连续。某个 $0<\sigma\le1$ 及充分小的平移余量使得，**每个** $|s|\le\sigma$ 时，$g_p$ 与
   $$
                   \alpha_s\tau_{-p}(U),\qquad \alpha_s\tau_{-p}(V)
   $$
   均对易。其中 $U,V$ 是分别只读 $P,L$ 的有界面乘法，允许在原位先作任意足够小的共同支撑半径内的平移磨光。只需对紧支读数及其磨光核实。一个充分条件是 $g_p$ 的局域区落在 $|x|+|t|<d e^{-\sigma}/2$ 中，因两外片先平移 $-p$ 后的纵向余量至少 $3d/4$，实推进只缩小至原来的 $e^{-\sigma}$ 倍。也可利用横向分离。
4. 有固定 $m$ 和给定的 $M_p$ 使
   $$
         Q_p=P_p^+g_p-g_pP_p^-,\qquad
         \|E^{-m}Q_p E^{-m}\|\le M_p,\qquad
                       M=\int M_p\,d^2p<\infty .                    \tag{1}
   $$
   这里 $g_pP_p^-$ 按左槽的 $g_p^*$ 作型解释。**两型之差小本身不足以验证 (1)**，还需一份与 $g_p$ 的交换子上盖。

则对任意有限组分别只读两片的有界实乘法 $U_i,V_i$，$F=\sum_i U_i V_i$，
$$
 \boxed{\begin{aligned}
   \left|\sum_i\big(\langle Z,U_i g V_i\Omega\rangle
                     -\langle V_i g U_i\Omega,Z\rangle\big)\right|
          &\le C_m M d_0^{-2m} \exp(C_m H/\sigma^2)\|F\Omega\|,\\
   \|\mathbb E[\operatorname{Im}(g Z)\mid X_{P\cup L}]\|_2
          &\le C_m M d_0^{-2m} \exp(C_m H/\sigma^2).
 \end{aligned}}                                                       \tag{2}
$$
$\operatorname{Im}$ 按真实面函数的逐点虚部。第一行可复线性延拓到一般 $F$，左端第二项的测试要相应取伴随。若 (1) 中 $M\le q^{-\nu+o(1)}$，$d_0^{-1}=q^{o(1)}$，$H/\sigma^2=o(\log q)$，两式保留 $q^{-\nu+o(1)}$。没有任何张量项数因子。

## 保持自伴的磨光

先取每份乘法为有界紧支实读数，取支撑半径 $\epsilon<d/32$ 的实非负光滑概率平移核，所得记为 $U_i^\epsilon,V_i^\epsilon$。保持自伴，且每个固定 $\epsilon$ 时所有平移导数在算子范数中有界。核再按第 3 条缩小。各自的支撑紧含在相应开楔内，有限个紧支撑可纳入同楔的一枚较大内菱形。取
$$
 \begin{aligned}
    \xi_{i,p}^\epsilon&=T(-p)U_i^\epsilon\Omega,\qquad
    \eta_{i,p}^\epsilon=T(-p)V_i^\epsilon\Omega,\\
    f_p(z)&=\sum_i
       \left\langle B(\bar z)\xi_{i,p}^\epsilon,\,
                              Q_p B(z)\eta_{i,p}^\epsilon\right\rangle ,
                        \qquad -\pi<\operatorname{Im}z\le0 .
 \end{aligned}
$$
在开带全纯，连续到实边。固定 $p,\epsilon$、有限族时，紧矩形至实边有有限粗界。由 06 小角稿 (1) 前后的楔计算，平移微分的各阶真空向量也在相应半圈域，配 $E^m$ 图即可。这份粗界允许任意依赖 $\epsilon$ 和项数。

## 实快度处的精确虚性

对 $|s|\le\sigma$，记
$$
      U_{i,s}=\alpha_s\tau_{-p}U_i^\epsilon,\qquad
      V_{i,s}=\alpha_s\tau_{-p}V_i^\epsilon .
$$
两份元分别还在 $W_+,W_-$ 内且各自平移光滑。将 $P_p^+$ 与 $U_{i,s}$ 交换，$P_p^-$ 与 $V_{i,s}$ 交换，利用两份 Hermitian 型的**同一份**真空腿得
$$
       f_p(s)=\sum_i
         \big(\langle w_p,U_{i,s}g_p V_{i,s}\Omega\rangle
                 -\langle V_{i,s}g_p U_{i,s}\Omega,w_p\rangle\big).
                                                                    \tag{3}
$$
三个元两两对易且自伴，两个测试向量相同，故 $\operatorname{Re} f_p(s)=0$。这里负图对偶合法，因为各元都保持光滑域。并未将 $P_p^\pm$ 共轭后当成原型，也不需它们有推进特征标。等价的几何检查是将 $g$ 绕 $p$ 作反向实推进后，与原来两份磨光乘法同时对易。用 $-\overline{f_p(\bar z)}$ 反射，得到跨过整段内部的全纯函数。

## 斜面估计只对未磨光读数计费

置 $z=s-i\theta$，$|s|\le1$、$0<\theta\le\pi/2$，$\lambda=\sin\theta$。在**未**磨光的右侧读数 $U$ 上，令
$$
              A_\theta U=e^{-\theta K} T_x(-d/2) U\Omega .
$$
在上段的磨光中，对支撑内实平移 $a$ 将 $T(a-p)U\Omega$ 写为 $T(a-p+(0,d/2,0))T_x(-d/2)U\Omega$。第一份位移在正楔内，余量至少 $c d$。按 t16w 四分之一圈稿 (5) 及 06 的任意角计算，其复推进后的虚平移在能量谱上给 $e^{-c d\lambda D}$ 阻尼，实部只给酉。$|s|\le1$ 的实推进只改固定倍。左侧作相反位移和虚角，用左楔收缩。**先**在固定 $a$ 用这份阻尼，再按概率核积分，得到
$$
 \begin{aligned}
    \|E^m B(\bar z)T(-p)U^\epsilon\Omega\|
        &\le C_m (d_0\lambda)^{-m}\|A_\theta U\|,\\
    \|E^m B(z)T(-p)V^\epsilon\Omega\|
        &\le C_m (d_0\lambda)^{-m}\|V\Omega\| .
 \end{aligned}                                                        \tag{4}
$$
横向平移无额外代价。单个平移项无需先验正能量图，复推进后的位移式可先配紧能带向量，由实边延拓，再以阻尼恢复正图。

于是由 (1)、(4)，在固定 $p,\epsilon,z$，单个配对按**原始** $U,V$ 是满足[小角斜面 (1)](oblique.md)的双线性型。因此
$$
            |f_p(s-i\theta)|
            \le C_m M_p d_0^{-2m}\lambda^{-2m}
                 \exp(C H/\lambda^2)\,\|F\Omega\| .                 \tag{5}
$$
特别右端是原面真实联合二次范数，未对磨光算子之积取独立张量范数。反射后在上侧也有同一界。$\theta$ 处的指数损失不适合沿竖边直接积分。

## 双尖角的端点

设 $a=\sigma/2$，取菱形
$$
     |\operatorname{Re} z|+2|\operatorname{Im}z|<a,\qquad
           h(z)=\operatorname{Re}\big((a-z)^{-2}+(a+z)^{-2}\big).
$$
$h$ 正调和，因为这两项的分母在平方前辐角的绝对值均不超过 $\arctan(1/2)$。在四条斜边上 $h\ge c|\operatorname{Im}z|^{-2}$，在中心 $h(0)=2/a^2$。约去 $C_m M_p d_0^{-2m}\|F\Omega\|$ 后取模的对数。若被约去的量为零直接由 (5) 得零。其余情形，(5) 给斜边上界 $C'_m H h(z)$，也吸收 $\lambda^{-2m}$ 的对数。

为处理两端，先固定 $p,\epsilon$、有限测试族和全部几何及调制参数。按实轴内段的反射，全纯函数在整个闭菱形附近有界，故其对数模有一个有限上盖，允许依赖刚才的每一项。在 $\pm a$ 去掉半径 $\rho$ 的小圆盘，剩余域的小圆弧上 $h\ge c/\rho^2$。对该固定函数取 $\rho$ 足够小，原来的 $C'_m H h$ 同时支配这两条小圆弧。次调和最大值原理后令 $\rho\downarrow0$，得到
$$
            |f_p(0)|\le C_m M_p d_0^{-2m}
                             \exp(C'_m H/\sigma^2)\|F\Omega\| .       \tag{6}
$$
粗图代价止于选择小圆半径，没有进入 (6)。此法也解释了只知中央实快度段对易时为何不必处理两个非对易实尾。

## 先积分再去磨光

对 (3) 在 $s=0$ 积分。$g_p=\tau_{-p}g$，故左边的积分恰为 (2) 第一行中以 $U_i^\epsilon,V_i^\epsilon$ 代替原乘法的差，先按负图配对，再用 $Z$ 是 Hilbert 向量。由 (6) 取得与 $\epsilon$ 无关的上盖，有限项逐个强收敛即可撤磨光。原位 $g$ 与两侧乘法对易，故对实 $F$ 此差为 $-2i$ 乘 $\operatorname{Im}(g Z)$ 与 $F\Omega$ 的真实二次配对。联合记录的有限字母函数可按两侧字母的有限积求和；紧支分划穷尽，得 (2)。

**输入范围**　对易于两个外楔的条件只用各自开楔内的平移光滑元，见 t16w [倾楔 (2)](../../../20261211-conformal-locality/light/tilted.md)。核实 (1) 时可用
$Q_p=[P_p^+,g_p]+g_p(P_p^+-P_p^-)$。第一项需相对源的类空几何和足够的能量图，例如 t16w [类空交换 (2)](../../../20261211-conformal-locality/light/spacelike.md)涵盖的固定磁窗，指数酉的图延拓见[有界传递 (2)](../../../20261211-conformal-locality/light/scan.md#指数酉)。第二项还要用 $g_p$ 的图界及[两岸差 (1)](../../../20261211-ising-kac-fold/mirror/gap.md)。对角向或横向扩展的源、随参数增长的插入族，应分别核对相应图常数。没有把一般锐时乘法 $g$ 视为保持所有能量图，也没有由每一个固定 $g$ 的 (2) 直接给一整组中央读数的联合二次上盖。

**对称场的读法**　若 $g$ 是仅在 $\mathcal D_\infty$ 上对称、连续地把该域送入自身的场，$Z\in\mathcal D_\infty$，并有相同的图差及磨光外元的域上对易，则 (2) 第二行不变。式 (3) 中三个元只在该域的真空槽作换序。对 $s=0$ 先积分，趁外元仍磨光时用对易与对称把 $g$ 移到 $Z$ 上，得到 $\langle g Z,\sum U_i^\epsilon V_i^\epsilon\Omega\rangle$ 减其共轭，然后才取强极限。这样不对一般 $V_i\Omega$ 使用无界场。若只知 $Z$ 为普通向量，则可另要求 $g$ 在该域的对称闭包包含 $Z$，用闭包的对称性作同一步计算。
