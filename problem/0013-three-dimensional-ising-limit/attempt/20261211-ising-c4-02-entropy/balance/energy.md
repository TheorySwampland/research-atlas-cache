# 剪切能量的逐纤维扣除

ising-c4-02，Lacia。沿用[单纤维有理式](rational.md)的记号，另取[调和能量 (1)–(3)](../harmonic.md)及其[二重对易子输入](../metric.md)。上游均按候选。此稿给出在 $\sigma$ 有限测度下的能量和式，避免把两个不可积的纯剪切能量分开求平均。仍未排除正的余弦尾。

## 结论

在单枚切线内写
$$
 \begin{gathered}
      \Lambda=\sqrt\kappa,\quad Z_1=Z-v_1,\quad
      N=\nu(1)Z,\quad Y=\kappa Z_1,\quad
      B_X=\Re\langle Z,N\rangle,\quad L_X=\|\Lambda Z_1\|^2,\\
      E(\xi)=\|(1+M^2)^{1/2}\xi\|^2,\qquad
      W=(1+M^2)^{-1}(v_1-2v'_1),\qquad Y^\sharp=Y+2W,\\
      f_d(M)=(1+M^2)^{-2},\qquad P_*(X)=U_X[f_d].
 \end{gathered}
$$
这里 $M$ 是内部质量算子，$U_X=u_X D_X$，$D_X=\rho_{2,X}$。$P_*$ 的点号导数沿 $X\mapsto\sigma_tX$ 取。则有
$$
 \boxed{\quad
  \left(L_X-\tfrac14 E(Y)\right)+\tfrac14 E(Y^\sharp)
                            =2B_X-\dot P_*(X),
             \qquad E(N)\le2B_X,\quad E(Y)\le4L_X .\quad}            \tag{1}
$$
因此对[平衡测度](return.md)或任一满足[混合稿 (1) 前提](mixed.md)的伸缩不变测度 $m$，
$$
 \boxed{\quad
       \int_S\left(L_X-\tfrac14 E(Y)\right)dm
                         +\tfrac14\int_S E(Y^\sharp)\,dm
                   =2B,\qquad B=\int_S B_X\,dm<\infty .
 \quad}                                                            \tag{2}
$$
两个被积函数均非负。特别 $E(Y^\sharp)$ 可积。还得到
$$
        \int_S\int_0^\infty |u_X(M)|^2 (1+M^2)^{-2}\,dD_X(M)\,dm(X)
                                      \le 8B .                      \tag{3}
$$
若用[增广网二阶矩识别](../review/orbit.md)与[截锥判据](cone.md)，则 $S\ne\varnothing$、$m\ne0$ 时 $B>0$，见[混合稿 (5)](mixed.md)。这不是对 $E(Y)$ 本身的全局可积性断言。

## 单纤维调和估计

[调和稿](../harmonic.md)所用的内部型来自增广网的有界剖面和法向模平移。[有限轨道窗](ward.md)已经在单枚切线上给出相同的几何与剖面，所引二重对易子推导在纤维上按原式使用。这里列明调和稿需要伸缩平均的地方。

* 取 $h_\epsilon=H_0(\epsilon M)$ 的局部近似。$\rho_{j,X}([0,L])\le C L$ 给 $Z_{r,\epsilon}$ 的 $O(\epsilon^{-1/2})$ 范数及 $(M^2+r^2)Z_{r,\epsilon}$ 的 $O_r(\epsilon^{-5/2})$ 范数。其小长度支撑由[零动量稿 (1)–(3)](zero.md)所用的每个单纤维核比较给出。$\Pi_R Z$ 的一致 $O(R^{-1/2})$ 尾足够，调和稿中用到的两截断差及 $(0,R]$ 上的范数估计无需等式。
* [调和稿 (4)](../harmonic.md)中 $G(g)$ 的二阶上盖、$\Gamma_g$ 的一阶能量上盖和相应型极限均用同一个 $\mu_X$。取趋向平方函数的有界实剖面，得到 $E(Y)\le4L_X$。对 $1-\cos x$ 与 $\sin x$ 相加，得到 $E(N)\le2 B_X$；反射正交逐纤维成立。没有在这一步把 $B_X$ 取为常数。

## 有理接触的代数

记 $\Pi$ 为 $J_{t,X},J_{w,X}$ 两个正交像的和投影，它与 $M$ 强对易。置
$$
      V_0=(1+M^2)^{-1}v_1,\qquad V_u=u_X(M) W .
$$
最后一个乘子只在两个无迹标签上使用，按[有理稿 (2)](rational.md)均有有限能量。对本文出现的向量，横向反射及楔实结构保证 $J_t^*,J_w^*$ 的两个读数为实，故 $\Pi$ 上的能量恰等于正或负偏振读数的加权平方积分。直接计算
$$
 [V_0]_-=\frac1{(1+iM)(1-iM)^2},\qquad
 [W]_-=\frac1{(1-iM)^3}.
$$
[零动量 (5)](zero.md)和[有理式 (1)](rational.md)给
$$
      [N-V_0-V_u]_-
          =\frac12\,\frac{(1+iM)^2}{(1-iM)^2}[Y]_+ .
$$
又 $[V_0]_-=\frac{(1+iM)^2}{(1-iM)^2}[W]_+$，所以
$$
        \tfrac14 E(\Pi Y)=E(\Pi N-V_0-V_u),\qquad
        \tfrac14 E(\Pi Y^\sharp)=E(\Pi N-V_u).                     \tag{4}
$$
$Y$ 和 $Y^\sharp$ 在 $\Pi^\perp$ 的分量相同。相减得
$$
 \begin{aligned}
  L_X-\tfrac14 E(Y)+\tfrac14 E(Y^\sharp)
        &=L_X-D_X[f_d]+2\Re\langle v_1,N\rangle-2U_X[f_e],\\
                  f_e(M)&=(1-M^2)(1+M^2)^{-3}.
 \end{aligned}
$$
确实 $E(V_0)=D_X[f_d]$，$\Re\langle V_0,(1+M^2)V_u\rangle=U_X[f_e]$，配对也可按能量型理解。

[有理稿 (4)](rational.md)给
$$
   L_X=D_X[f_0]+U_X[f_1],\qquad
  2\Re\langle v_1,N\rangle=2B_X+D_X[f_1]+U_X[f_0].
$$
故全部 $D_X$ 项逐点消去，剩 $2B_X+U_X[f_d-2 f_e]$。而 $f_d-2f_e=-(M f_d)'$，按质量换元这就是 $2 B_X-\dot P_*(X)$。证明 (1)。

## 积分和正性

由[混合稿 (2)、(4)](mixed.md)，$B_X\ge0$ 可积。由[有理稿 (2)、(5)](rational.md)，$P_*$ 有界，在 $F$ 取零且在每个固定点连续。由 (1) 有 $(\dot P_*)_+\le2B_X$。对[平衡稿 (7)](return.md)用负号即可知 $\dot P_*$ 可积且积分零。

这里其实任一不变 $m$ 只要 $\int B_X dm<\infty$ 就够。取光滑非降 $\chi_\delta$，使 $\chi_\delta=0$ 在 $[-\delta,\delta]$ 内，$0\le\chi_\delta'\le1$，在 $|x|\ge2\delta$ 时导数为一。由于 $P_*$ 在 $F$ 连续取零，$\chi_\delta(P_*)$ 及轨道导数都支在 $S$ 的一个紧集内。导数由质量增长界统一有界，故不变性和有界时间内支撑的紧性给
$$
                   \int\chi_\delta'(P_*)\dot P_*\,dm=0 .
$$
在 $P_*=0$ 的集合上 $\dot P_*=0$ 几乎处处，因沿每轨道的可微函数在零值集上导数几乎处处为零，再用不变性与 Tonelli。于是对正部用支配收敛，对负部先用 Fatou 得可积再用支配收敛，结论相同。由 (1) 得 (2)。

由 (4)，$E(V_u)\le 2E(\Pi N)+\frac12 E(\Pi Y^\sharp)$。第一项的积分至多 $4B$，第二项至多 $4B$。代入 $E(V_u)=\int |u_X|^2 f_d\,dD_X$ 即得 (3)。

## 真正有限的剪切嵌入

按 (2) 的换元和 $m$ 不变性，
$$
                 \int_S |u_X(M)|^2\,dD_X(M)\,dm(X)=D_u\,dM
$$
为常数倍 Lebesgue 测度。确实左边由 (3) 局部有限，在乘法放大下按长度一次换元，改成对数坐标除以质量即平移不变。$0\le D_u\le32B/\pi$。所以 $f\mapsto (J_{t,X}(u_X f))_X$ 和 $f\mapsto (J_{w,X}(u_X f))_X$ 从 $L^2(dM)$ 到内部直积分均为范数常数 $\sqrt{D_u}$ 的嵌入或零，并与通常的质量伸缩交织。单纤维的 $u_X$ 不必为常数，本文没有把它当作保持截锥支撑的局域乘子。

若 $X$ 本身有尺度律，$B_X=0$ 且 $U_X=0$。由 (1) 的非负两项分别为零，故 $Y=-2W$ 和 $E(Y)=4L_X$。在一般 $X$ 上，$Y^\sharp$ 正好扣除了这一项。
