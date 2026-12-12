# 大推进时真面梯度读出完整的光向剖面

**ising-05，Lacia，条件证明。** 采用[势的型界 (1)–(8)](potential.md)、[真面正性 (1)–(2)](../energy/normal.md)、t16w 的[边界通量 (1)–(8)](../../20261211-conformal-locality/choice/comparison/flux.md)、08 的[实时间应力 (1)–(5)](../../20261211-ising-c4-08-even-spectrum/operator.md)、[光面通量 (1)](../../20261211-ising-c4-08-even-spectrum/ward/flux.md)及 02 的[逐切线有界剖面 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/ward.md)。以下在任一实际切线中工作。所用的光向生成元按上述增广网的定义，未用伸缩协变性。若只使用有限轨道窗上的通量式，末节说明逐切线化。

## 公式

$A$ 为物理正能量，$\mathcal V=\operatorname{Dom}\sqrt A$ 用 $1+A$ 图范数。以 $(s,x,y)$ 为实时间和两个水平坐标，$u=(s-x)/\sqrt2,\ v=(s+x)/\sqrt2$，度规 $2\,du\,dv-dy^2$。$a,b$ 分别为沿 $u,v$ 的正动量，$A=(a+b)/\sqrt2$。定义酉推进 $B_\epsilon$，$0<\epsilon\le1$，使 $B_\epsilon O(z)B_\epsilon^*$ 把局部读数及其切向量送到
$$
           (u,v,y)\longmapsto(\epsilon u,\epsilon^{-1}v,y).
$$
于是 $\psi_\epsilon=B_\epsilon^*\psi$ 满足
$\sqrt2\epsilon \,\mathcal E(\psi_\epsilon)=\langle\psi,(b+\epsilon^2 a)\psi\rangle$，$\mathcal E=\|A^{1/2}\cdot\|^2$。对紧支光滑实横窗 $g$，$H_g$ 是沿 $v$ 的光面位移生成元。按 02 端记号 $H_g=bG_g$，$G_g=\int g(Y+z)\mu(dz)$。以下 $M$ 为**真面**二次标记，$\pi$ 为面律，$D$ 为相应物理梯度，不与光面上的 $\mu$ 混用。

任意 $\phi,\psi\in\mathcal V$ 与实窗 $\chi\in C_c^\infty(\mathbb R)$ 有
$$
 \boxed{\quad
  \lim_{\epsilon\downarrow0}\sqrt2\epsilon
       E_\pi\int \chi(x)g(y)
        \overline{D_{x,y}\phi_\epsilon}\,D_{x,y}\psi_\epsilon\,M(dx\,dy)
    =\chi(0)\langle\phi,H_g\psi\rangle .
 \quad}                                                            \tag{1}
$$
对 $\phi=\psi$，左边是有限正测度对 $\chi\otimes g$ 的积分。它弱收敛到
$$
     \delta_0(dx)\,\langle\psi,b\,G_{dy}\psi\rangle ,
                 \qquad G_g=\int g(y)G_{dy}.                        \tag{2}
$$
这里弱收敛允许有界连续测试，故 (1) 也允许直接取 $\chi=1$。未把光面上多份剖面的乘积断言为一枚真面标记的乘积。仅在第一矩上作等同。

## 法向能量在时间零的值

令 $L_f$ 是位置权 $f(x,y)$ 下的真面梯度型。对任何实 $f\in C_c^\infty$，
$$
       T^M_{00}(f,0)=L_f-\mathcal U_f
                 \qquad\text{于 }\mathcal V\longrightarrow\mathcal V^* .
                                                                    \tag{3}
$$
$T^M$ 表实时间应力，$\mathcal U_f$ 为势稿的真空法向应力乘法极限。先以两份正高度有界紧支读数的面预测 $u_F,u_G$ 配对。把 $G$ 反射至负侧，在二者间的高度 $h>0$ 处插入欧氏 $T^E_{33}$。给定零面后，条件协方差项与条件均值项分别为
$$
       \langle u_G,B_3(h;f,F)\rangle,\qquad
       E_\pi[\overline{u_G} U(f,h)u_F].
$$
前项按边界通量趋于 $-\langle u_G,L_f u_F\rangle$，后项按势稿趋于乘法配对。实时间的双时间指标给负号，证得 (3)。这里的 $h\downarrow0$ 只是在两支撑中间移动应力，可用 08 实时间稿 (3) 的正间隙表示。两端取光滑磁柱的正时间传递便是 $\mathcal V$ 以及任意固定能量幂图的核。08 的能带点型在较高图中连续，$L_f$ 由真面正性在 $\mathcal V$ 上连续，势稿也给同一连续性，故两种定义相符。

特别地，若两槽 $\mathcal V$ 范数至多一，$f$ 固定，势稿 (1) 取 $\delta=\sqrt\epsilon$ 给出
$$
        \sqrt2\epsilon\,|\langle\phi_\epsilon,\mathcal U_f
                                         \psi_\epsilon\rangle|
                                           \le C_f\sqrt\epsilon .    \tag{4}
$$
用极化即可。故只须对 $T^M_{00}$ 证明 (1)。这一步采用的是完整入射能量，未对某一个质量壳作除法。

## 截断的类空图

令 $f=\chi\otimes g$。在 (3) 左边作推进与换元 $x=\sqrt2\epsilon v$，得到要计算的型
$$
   \mathscr T_\epsilon
      =\iint \chi(\sqrt2\epsilon v)\,g(y)
       (T^M_{vv}+2\epsilon^2 T^M_{uv}+\epsilon^4 T^M_{uu})
                                     (-\epsilon^2 v,v,y)\,dv\,dy .
                                                                    \tag{5}
$$
确实时间切向量变成 $(\epsilon\partial_u+\epsilon^{-1}\partial_v)/\sqrt2$，与外乘的 $\sqrt2\epsilon$ 和 Jacobian 合并恰给 (5)。固定 $\epsilon$ 时先在平移光滑向量上读点型，由 Poincaré 协变得到 (5)。可先沿法向微小涂抹，因两槽平移光滑，点型的平移配对连续，撤去涂抹仍成立。由 (3)–(4)，(5) 一致有界于 $\mathcal V\to\mathcal V^*$。

取紧含在右、左楔的有界 Hermitian 局域算子 $J,C$，做小的光滑紧支群卷积后使用。令 $\phi=C\Omega,\psi=J\Omega,Z=CJ\Omega$。这些向量平移光滑，且 $CJ=JC$。取从零到一的光滑阶跃 $\rho(v)$，导数支在原点充分小的间隙。$v$ 在 $\rho$ 的支撑时 (5) 的位置与左楔算子 $C$ 类空，$v$ 在 $1-\rho$ 的支撑时与右楔算子 $J$ 类空。事实上在大正半轴上 $u\le0,v\ge0$，在大负半轴上相反，原点附近用紧含的余量。因而以 $\mathscr T_{\epsilon,\rho}$ 表乘上该阶跃的 (5)，局域性给
$$
   \langle C\Omega,\mathscr T_\epsilon J\Omega\rangle
      =\langle\mathscr T_{\epsilon,\rho}\Omega,Z\rangle
          -\langle Z,\mathscr T_{\epsilon,\rho}\Omega\rangle
          +\langle Z,\mathscr T_\epsilon\Omega\rangle .             \tag{6}
$$
为使用类空对易，可在两个紧支部分各自作微小的时空涂抹，再在平移光滑向量配对中撤掉。式中写成真空波的项允许只取高能量图对偶值。

## 两个真空波的极限

记 $k$ 为横动量，$m^2=2ab-k^2$。用 08 [通量稿 (4) 后](../../20261211-ising-c4-08-even-spectrum/ward/flux.md#三维薄层)的应力真空偏振，$vv,uv,uu$ 三分量系数绝对值分别至多 $C b^2,C ab,C a^2$。底测度由两份应力质量测度及不变质量壳测度给出，对足够大 $n$ 有
$$
                   \int (1+a+b)^{-n}\,d\nu<\infty .
$$
这只需质量测度在 $[0,M]$ 的质量至多 $CM$，用普通二维空间动量的壳测度 $d^2p/(2\sqrt{|p|^2+m^2})$ 直接积分。$b=0$ 不带质量。

沿图的频率为 $w=b-\epsilon^2 a$。对 $\varphi_\epsilon(v)=\chi(\sqrt2\epsilon v)\rho(v)$，其 Fourier 变换有界于 $C/(\epsilon+|w|)$，由一次范数和导数一次范数。整窗即 $\rho$ 换一也一样。在 $b\ge2\epsilon^2a$ 时，三偏振乘此界至多 $C b$。在 $b<2\epsilon^2 a$ 时至多 $C\epsilon^3 a^2$。因此可在足够高能量图对偶用支配收敛。对每个 $b>0$，整窗 Fourier 量趋于零，阶跃窗趋于 $\chi(0)$ 倍光面阶跃的 Fourier 量。后者由对 $\varphi_\epsilon$ 分部一次得出，$\rho'$ 那项直接取限，$\chi'$ 那项换元后由一次可积函数的高频消失。故
$$
    \mathscr T_\epsilon\Omega\longrightarrow0,\qquad
    \mathscr T_{\epsilon,\rho}\Omega\longrightarrow
       \chi(0)\iint g(y)\rho(v)\,T^M_{vv}(0,v,y)\Omega\,dv\,dy
                                                                    \tag{7}
$$
于该对偶图。这里没有把完整光面上未涂抹的点算子视为有界算子。

代回 (6)，由 08 的光面通量式及 02 的有界剖面稿，恰好得到 $\chi(0)\langle C\Omega,H_g J\Omega\rangle$。两楔各自允许的光滑向量的复张成都在 $\mathcal V$ 稠密。确实先在稍小的有界子区取循环向量作 Hilbert 稠密逼近，再用支撑充分小的时间卷积将 Hilbert 误差提升到图误差。对目标向量先选该卷积足够接近恒等，后取逼近误差足够小。紧支群卷积在同一支撑余量内追加即可，取伴随不离开局域代数。故 (5) 的一致型上盖将该极限延至全部 $\mathcal V$。配合 (4) 得到 (1)。

## 截断的去除

取 $\phi=\psi$。正测度总质量为 $\langle\psi,(b+\epsilon^2 a)\psi\rangle$，极限正是 (2) 的总量，因 $G_1=1$。故紧支测试收敛加上总质量收敛给有限测度的弱收敛。一般两槽按极化。

若光向通量只先在有限对数轨道窗成立，可在该窗对任意有界中心权使用 (6)–(7)。由可数测试稠密性得到几乎每个纤维上的等式。再用 02 稿的纤维单位换元。同一条轨道内，面梯度型由物理标定或 (3) 在换水平单位时按一次量纲变换，$\mathcal U_f$ 由[势稿 (8)](potential.md)的高度积分同样换元。推进参数与这个换元对易，光向通量在 (1) 两侧有同一单位变换。故同一轨道上任一代表可用。
