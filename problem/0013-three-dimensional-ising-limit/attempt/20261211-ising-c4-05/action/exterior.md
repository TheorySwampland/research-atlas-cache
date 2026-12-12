# 推进向量在单侧整片上的真空逼近

**ising-05，条件证明。** 固定任一实际磁切线。用 t16x [楔对偶、模群和零时半面 (1)](../../20261211-ising-kac-fold/modular/wedge.md)及[实时间网](../../20261211-ising-kac-fold/modular/energy.md)。仅定量次数另用 07 [局域低能 (1)](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)，改成小量时还用其末节的无零质量结论。关于标记位置的末节再用本端[收缩纵条](narrow.md)、[变化权的图上盖](vary.md)、[局部链式 (4)](../energy/chain.md)。采用[大推进](../boost/limit.md)坐标，$\tau=\sqrt2\epsilon$，$\Omega=1$。

## 单侧全变差

任取 $r=r_\epsilon>0$ 使 $r/\tau\to\infty$。令 $P_{\pm,r}$ 为给出整个零时半面 $\{\pm x>r\}$ 记录后的条件期望。对任意固定 $\phi,\psi\in L^2(\pi)$，
$$
   \boxed{\quad
    \left\|P_{\pm,r}\!\left[\overline{B_\epsilon^*\phi}\,
                           B_\epsilon^*\psi\right]
                         -\langle\phi,\psi\rangle\right\|_{L^1(\pi)}
                                       \longrightarrow0 .
   \quad}                                                            \tag{1}
$$
取 $\phi=\psi$ 为单位向量时，所得单侧记录分布按全变差趋于原真空分布，允许观测依赖 $\epsilon$。每侧各自成立，未对两侧联合断言。

## 远楔的一致估计

$M$ 为右楔代数，$U_s=e^{isb}$，$b$ 沿 $v$ 的正光动量，$M_s=U_s M U_s^*$，$s\ge0$。令 $B(\alpha)=e^{i\alpha K_x}$ 是使 $v\mapsto e^\alpha v$ 的推进，$\Delta=e^{-2\pi K_x}$ 为右楔模算子。于是
$$
    B(\alpha)b B(\alpha)^*=e^\alpha b,\qquad
            [K_x,\varphi(b)]=-i b\varphi'(b).
$$
下文取有界光滑谱截断，等式由强微分直接得到。去真空后 $b$ 无零谱投影，由谱锥、转动、可分性和聚类，见[强极限稿 (8) 前](../boost/strong.md)。

对 $C\in M'$、$J\in M$，记 $Y=(1-P_\Omega)C^*J\Omega$。对每个 $T\in M_s$，$\|T\|\le1$，有
$$
  \begin{aligned}
   |\langle C\Omega,(T-\langle\Omega,T\Omega\rangle)J\Omega\rangle|
      &=|\langle T^*\Omega,Y\rangle|\\
      &\le\sqrt2\,\|(1+\Delta)^{-1/2}U_{-s}Y\| .
  \end{aligned}                                                       \tag{2}
$$
首行因 $C$ 与 $T$ 对易，末行因 $U_{-s}T^*\Omega$ 为 $M$ 中一枚收缩作用于真空，Tomita 给其半次模算子像的范数至多一。此处没有通过固定 $T$ 的弱混合直接推出对整个单位球的一致估计。

下面证明 (2) 右边对每个 $Y\perp\Omega$ 趋零。先取 $Y_d\in\operatorname{Dom}K_x$，$b$ 支撑在 $[d,4d]$，$d>0$，$s d\ge1$。令 $P=\mathbf1_{\{K_x\ge -sd/2\}}$。由 $[K_x,U_{-s}]=-s b U_{-s}$ 在该带上成立，
$$
    P U_{-s}Y_d
        =\int_0^\infty P e^{-tK_x}U_{-s}K_x e^{-ts b}Y_d\,dt .
$$
具体对 $P e^{-tK_x}U_{-s}e^{-ts b}Y_d$ 取负导数即可。第一因子范数至多 $e^{tsd/2}$，而
$$
       \|K_x e^{-ts b}Y_d\|\le e^{-tsd}
                      (\|K_xY_d\|+4tsd\|Y_d\|).
$$
终点项消失，积分给 $C(sd)^{-1}(\|Y_d\|+\|K_xY_d\|)$。在 $1-P$ 上 $(1+\Delta)^{-1/2}$ 的范数至多 $e^{-\pi s d/2}$，所以
$$
       \|(1+\Delta)^{-1/2}U_{-s}Y_d\|
            \le C(sd)^{-1}(\|Y_d\|+\|K_xY_d\|).
                                                                    \tag{3}
$$
先取光动量的光滑紧带截断，再在推进群上取小的紧支卷积，所得向量在真空外稠密。故 (2) 右端趋零。$C\Omega,J\Omega$ 各自稠密，与 $\|T\|\le1$ 合用得任意固定两槽的一致极限。特别尾交 $\bigcap_{s>0}M_s=\mathbb C1$。

零时 $x>r$ 的任意乘法读数经 $B_\epsilon$ 共轭属于 $M_{r/\tau}$，因为所给半面对应楔的边缘搬至 $u=-\epsilon r/\sqrt2,\ v=r/\tau$。左侧由模共轭交换左右楔及 $s\mapsto -s$，推进与模共轭对易。因此用 (2) 及有界读数的对偶即证 (1)。

## 固定局域光滑向量的次数

对 (2) 中的 $C,J$ 取紧局域有界算子的紧支光滑 Poincaré 卷积，支撑仍留在各自楔内。则
$$
 \boxed{\quad
   \sup_{T\in M_s,\ \|T\|\le1}
   |\langle C\Omega,(T-\langle\Omega,T\Omega\rangle)J\Omega\rangle|
                      \le C_{C,J}s^{-1/4}\qquad(s\ge1).
 \quad}                                                             \tag{4}
$$
若再用 07 的无零质量投影结论，右端可换为 $o_{C,J}(s^{-1/4})$。同一批向量可用于左楔，但 (2) 的 $C,J$ 两槽应相应交换或取共轭。

令 $V=Y,K_xY$，并以 $N$ 表空间旋转生成元。$V,NV$ 均为固定紧局域算子所生的向量的有限线性组合，且去掉真空。确实各群导数可移给光滑卷积核，有限个紧支局域算子的乘积位于一枚足够大的菱形内。分别取自伴和反自伴部分、再中心化，由 07 局域低能上盖及谱截断，对每个 $1/2<\eta<\alpha$，
$$
      \|\mathbf1_{\{A\le l\}}V\|
              +\|\mathbf1_{\{A\le l\}}N V\|\le C_{C,J,\eta}l^\eta
                       \qquad(0<l\le1).
$$
$A$ 是物理正能量，$\alpha>1/2$ 是滑动下指数。由此得
$$
            \|\mathbf1_{\{b\le d\}}V\|\le C_{C,J} d^{1/4},
                                     \qquad 0<d\le1 .                \tag{5}
$$
证明时只需估 $A\in[l,2l]$、$l\ge d$。取 $P_{l,d}$ 为该能带和 $b\le d$ 的共同投影。在旋转参数 $\theta$ 上对 $P_{l,d}e^{i\theta N}V$ 用一维 Sobolev 点值上盖。在固定联合谱 $(A,\mathbf p)$ 上，$|\mathbf p|\le A$，使 $(A+\mathbf p\cdot e_\theta)/\sqrt2\le d$ 的角度占比至多 $C\sqrt{d/l}$。故
$$
    \|P_{l,d}V\|^2\le C\sqrt{d/l}\,
         \big(\|\mathbf1_{\{l\le A\le2l\}}V\|^2+
                  \|\mathbf1_{\{l\le A\le2l\}}NV\|^2\big).
$$
按二幂能带求和，零点用前述低能幂，无穷远只需二次可积。若无零质量谱，固定非真空谱点在 $d$ 充分小时角度占比即为零。对除以 $\sqrt d$ 后的同一可积上盖用支配收敛，给 (5) 的小量版。

以光滑二幂谱分割 $\chi_d(b)$ 置 $Y_d=\chi_d(b)Y$。由对易式和 (5)，$\|Y_d\|+\|K_xY_d\|\le C d^{1/4}$ 对 $d\le1$ 成立。对 $d\le s^{-1}$ 合并用 (5)，对 $s^{-1}\le d\le1$ 用 (3) 后二幂求和，$d\ge1$ 直接用 (3) 及共同范数上盖。主和为 $C\sum (sd)^{-1}d^{1/4}\le C's^{-1/4}$，得 (4)。小量版先限制在小 $d$ 再求和即可。

## 标记位置及单侧记录

再取 $r\downarrow0$，此节要求 $\tau/r^2\to0$。$J_\epsilon=I B_\epsilon^*$，$\mu=\pi M$。对任意固定 $\phi,\psi\in L^2(\pi)$、有界连续位置权 $f$，有
$$
 \boxed{\quad
  \sup_{|F|\le1}
   \left|
      \int F(\xi)\, f(x,y)
           \overline{(J_\epsilon\phi)(\xi,x,y)}
                    (J_\epsilon\psi)(\xi,x,y)\,d\mu
          -E_\pi F\,\langle\phi,G_{f(0,\cdot)}\psi\rangle
   \right|\longrightarrow0 .
 \quad}                                                             \tag{6}
$$
$F$ 取遍只读 $x>r$ 的面函数，亦可改成只读 $x<-r$。此处是给定位置测试、对远面记录的一致收敛。

先取 $\phi=\sqrt b\,\phi_0,\ \psi=\sqrt b\,\psi_0$，其中 $\phi_0,\psi_0\in\operatorname{Dom}A$。可将两份真面向量换为 $\sqrt\tau D B_\epsilon^*\phi_0,\sqrt\tau D B_\epsilon^*\psi_0$，二次误差趋零。再由[收缩纵条 (1)–(2)](narrow.md)及横向紧性，将 $f$ 换为 $f_\epsilon=\chi(x/r)g(y)$，$\chi$ 在原点附近为一，支在 $(-1/2,1/2)$，$g$ 先取紧支光滑测试。一般有界连续权可在固定横向紧区用这样一列 $g$ 一致逼近 $f(0,y)$，最后令紧区扩大。

由[局部链式 (4)](../energy/chain.md)及[图上盖 (2)](graph.md)，上式中积分对于替换后的变量恰为
$$
     \left\langle B_\epsilon^*\phi_0,\
                F\,\tau L_{f_\epsilon} B_\epsilon^*\psi_0\right\rangle .
$$
对固定 $\epsilon$ 先用正高度局部有界预测，再以 $A$ 图核逼近两槽，$F$ 与权支撑留有正距。链式稿的面外权证明只需这一正距。按[变化权 (2)](vary.md)，将 $\tau L_{f_\epsilon} B_\epsilon^*\psi_0$ 换为 $B_\epsilon^*G_g b\psi_0$，误差不随 $F$ 变化。由 (1) 得主项，因 $G_g$ 与 $b$ 强对易，
$\langle\phi_0,G_g b\psi_0\rangle=\langle\phi,G_g\psi\rangle$。
这类输入在真空外稠密，两标记向量和 $G$ 在真空上均为零，故得 (6)。

## 两个分离位置的记录微分

再用 07 [分离权的带记录二阶式 (3)](../../20261211-ising-c4-07-radial-comparison/shell/mark.md)、03 [真空稿 (6)–(7)](../../20261211-ising-c4-03-even-channel/plane/vacuum.md)和[二阶测度 (5)–(7)](packet.md)。取 $\psi\in\operatorname{Dom}\sqrt A$，令 $v=J_\epsilon\psi$。写 $Y=(x,y),Z=(x',y')$。对有界连续位置权 $\Phi(Y,Z)$，若其在对角线上为零，则在 $\tau/r^2\to0$ 时有
$$
 \boxed{\begin{aligned}
 \sup_{|F|\le1}\ \bigg|
    &\tau E_\pi\iint F(\xi)\Phi(Y,Z)|D_Z v_Y|^2\,M(dY)M(dZ)\\
    &- E_\pi F\left\langle\sqrt b\psi,\left[
       \iint\Phi((0,y),(0,y'))\lambda(dy)\lambda(dy')
                   \right]\sqrt b\psi\right\rangle
            \bigg|\longrightarrow0 .
 \end{aligned}}                                                       \tag{7}
$$
$F$ 的范围仍为 (6) 的任一侧。$\lambda$ 为带回横向中心的交换位置概率。证明不需 $F$ 有面梯度。

先说明一般的分离恒等式。令 $v\in\mathscr V\cap\overline{\operatorname{Ran}D}$，$f,q$ 为支撑分离的光滑实位置权，均有紧支，$F$ 为只读距两个支撑正距以外的有界面变量。则
$$
 \begin{aligned}
 E_\pi[F\,\overline{D^*(fv)}\, D^*(qv)]
   =E_\pi\iint &F f(Y)q(Z)
      \big[|c(Y,Z)|^2-2k(Y,Z)\bar v_Y v_Z\big]\,M(dY)M(dZ),\\
     c(Y,Z)&=D_Zv_Y+c_H(Y,Z)v_Y .
 \end{aligned}                                                       \tag{8}
$$
注意这里 $f$ 在第一槽、$q$ 在第二槽，交叉乘积是 $\bar v_Y v_Z$。二阶测度稿中无权式亦按两槽顺序理解。若只取实部，可将该乘积改成实部。

证明 (8) 先取 $v=D u_G$，$G$ 为正高度局部有界读数，且 $F$ 局部。把 $a=P_l F$ 代入 07 带记录稿 (3)，对复向量按两份实读数线性展开。$a$ 上确界一致，$a\to F$ 于二次空间，故不带 $D a$ 的项可直接通过极限。取 $\theta\ge0$ 光滑紧支，在 $f,q$ 支撑附近等于一，仍离 $F$ 的位置正距。由 03 真空稿 (6)–(7) 的证明，
$$
       L_\theta P_l F\to0\quad(L^2),\qquad
       E_\pi\int\theta|D_ZP_l F|^2 M(dZ)\to0 .
$$
同时在这两个紧片上 $D_ZP_lF$ 有共同确定上盖，由[分离影响 (3)](../information/pair.md)的有界远读数比较，因为 $F$ 搬至高度 $l$ 后仍留水平余量。所以上述局部小量可乘任意固定的局部质量幂，先截断再用高矩。07 公式中带 $D a$ 的两项遂由 Cauchy 趋零，给 (8)。一般外读数按等上盖局部逼近，等式两侧剩余项均绝对可积。最后 $D u_G$ 在闭梯度部分的标记型图稠密，由交织先截物理谱再用 $A$ 的预测图核。按[图上盖 (7)](graph.md)、分离处 $|c_H|^2\le C k$ 和 $f,q$ 保持型域，(8) 两侧对 $v$ 都在该图中连续。

回到 (7)。先取 $f(Y)=\chi(x/r)g(y)$、$q(Z)=\chi(x'/r)h(y')$，其中 $g,h$ 光滑紧支且支撑分离，$\chi$ 在原点附近为一、支在 $(-1/2,1/2)$。固定 $\epsilon$ 时满足 (8) 所需余量。其右侧乘 $\tau$ 后，由二阶测度稿 (5) 的单端版，带 $k$ 的项趋零，$c$ 改成 $D_Zv_Y$ 的差亦趋零，一致于 $|F|\le1$。左侧用[变化权 (3)](vary.md)及 $D^*=I^*\sqrt K$ 得
$$
     \sqrt\tau\, D^*(fv)=B_\epsilon^* G_g \sqrt b\psi+o_{L^2}(1),
$$
另一个权同样。故 (1) 给 (7) 对相应的横向乘积测试成立。撤掉 $\chi$ 由[收缩二阶分布 (4)](vary.md)。其余用两位置的紧性、连续权在紧集的一致近似及对角线附近 $\Phi$ 的一致小量，横向分离小矩形上的有限分离和足够。因为 $|F|\le1$，所有这些误差都可按无权正测度上界处理。没有以这一分离论证声称对角上的记录微分质量也满足 (7)。
