# 零旋转角频带的指数小反侧尾

**ising-05，条件证明。** 采用 07 [角频窗 (2)–(4)](../../20261211-ising-c4-07-radial-comparison/massless/angle.md)、[窄角 (1)](../../20261211-ising-c4-07-radial-comparison/massless/ray.md)、08 [实时间应力 (1)](../../20261211-ising-c4-08-even-spectrum/operator.md)及本端[同楔稿 (3)](../boost/notch.md)的输入。此页改动三枚光滑 Fourier 幅，误差先在荷上估。没有同时要求一条 Fourier 变换及其原函数紧支。

同一对数门槛已有 t16w [一次对数 (1)–(2)](../../20261211-conformal-locality/horizon/threshold.md) 的有限阶卷积证明。本端另用高斯角窗直接估零旋转生成元。两条路线与更强的运动相位消去见[对照](comparison.md)。

## 坐标、符号和应力

固定 $d\cdot n=1$ 的两条未来零轴及单位横轴 $e$，记
$$
 X=u d+v n+y e,\quad
 d^2=n^2=0,\quad e^2=-1,\qquad
 n(\theta)=n+\theta e+\theta^2 d/2,\quad e(\theta)=e+\theta d .
$$
$R_\theta=e^{i\theta N}$ 为固定 $d$、将 $n,e$ 送至 $n(\theta),e(\theta)$ 的零旋转。$a,b,k$ 分别为沿 $d,n,-e$ 的动量，纵向推进使 $v$ 变大。写 $E=1+a+b$，$U_d(u)=e^{iua}$。令
$$
     A_0=\int h(u)\,U_d(u)H_{n,g}U_d(-u)\,du,\qquad
     A_\theta=R_\theta A_0 R_\theta^* .
$$
$h,g$ 均为 Schwartz，取 $h(u)=(2\pi)^{-1}\int e^{i\alpha u}\widehat h(\alpha)d\alpha$，$g$ 的反演相位为 $e^{iqy}$。两 Fourier 幅光滑紧支，$q$ 支在离零的单侧紧段。$A_\theta$ 在共同有界能带上有界，压入两能带时的全线公式见 07 的角频稿。本页对角平均后的应力窗及其能带配对使用该公式，允许 $h$ 取复值。

具体地，对任一光滑紧支 $\zeta(\theta)$，$\int\zeta(\theta) A_\theta\,d\theta$ 为应力 $T(F)$，其中
$$
     F(u,v,y)=\int \zeta(\theta)\,n(\theta)^{\otimes2}
               h(u-\theta y+\theta^2v/2)\,g(y-\theta v)\,d\theta .
                                                                    \tag{1}
$$
这是 07 稿 (2) 的同一换轴，$X$ 的活动坐标为 $(u-\theta y+\theta^2v/2,v,y-\theta v)$，Jacobian 为一。若先用空间转角的单位标架，$n(\theta)$ 是单位标架零轴的正倍数，额外横轴分量只沿同条光线，因而对全光线积分换元仍得 (1)。在 Fourier 侧相位为
$$
        \alpha u+(q-\alpha\theta)y+
                          (\alpha\theta^2/2-q\theta)v .
$$
转移是 $\pm(\alpha n(\theta)-q e(\theta))$，平方为 $-q^2$，由 $(\alpha,q,\theta)$ 到上述三系数的 Jacobian 模为 $|q|$。因此 (1) 是 Schwartz 窗，算子及其伴随均消去真空。所有等式先按共同有界能带夹取，能带穷尽后用于任一能量光滑输入。$\widehat h,\widehat g$ 固定紧支时，转移有共同物理能量上盖。

## 随 $R$ 改动的角平均

取 $\chi\in C_c^\infty(\mathbb R\setminus\{0\})$ 单侧，支撑符号记 $\sigma_N$，取
$$
     \kappa(t)=\int e^{-itw}\chi(w)\,\frac{dw}{2\pi},
       \qquad \varepsilon_v=-\sigma_N\,\operatorname{sgn}(q).
$$
在 $v$ 正半轴有贡献时，必须是 $\sigma_N$ 与 $q$ 异号。以下 $R\ge1$。以 $\omega_R$ 表一维方差 $1/R$ 的归一高斯密度。取光滑紧支的 $\eta_h,\eta_g$，在 $\widehat h,\widehat g$ 的支撑邻域分别恒一，$\eta_g$ 仍限于同号离零段。置
$$
   \widehat h_R=\eta_h(\omega_R*\widehat h),\qquad
   \widehat g_R=\eta_g(\omega_R*\widehat g),\qquad
   \zeta_R(\theta)= R\eta(\theta)\kappa(R\theta)e^{-R\theta^2/2},
$$
其中 $\eta$ 是固定在零附近为一、支在一段小角区间内的光滑截断。$F_R$ 用 (1) 和这三枚新窗。则对某些 $c_0,c_1>0$ 和每个固定 Schwartz 半范数 $p_m$，
$$
 \boxed{\begin{aligned}
       p_m(F_R)&\le C_m R^{C_m},\\
       \sup_{\varepsilon_v v\le c_0 R}
          (1+|X|)^m\sum_{|j|\le m}|\partial_X^j F_R(X)|
                      &\le C_m e^{-c_1 R},\\
       \sup_{|u|\ge U}
          (1+|X|)^m\sum_{|j|\le m}|\partial_X^j F_R(X)|
                      &\le C_{m,l} R^{C_m} U^{-l}
                            \quad(U\ge1,\ l\ge1).
 \end{aligned}}                                                       \tag{2}
$$
末行的 $R$ 指数不依赖 $l$。这些结论对 $\chi$ 在共同紧支及各阶导数一致有界的族中成立，前提是同一单侧余量固定。

## 指数尾的计算

第一行由 Fourier 紧支、$|q|$ 的下盖及角窗各阶导数的多项式费用。先证第二行无位置权的各阶导数。选小固定 $\gamma>0$，按下列两区分开。

* 若 $|y|\ge\gamma(R+|v|)$，$|\theta|\le\gamma/2$ 时 $|y-\theta v|\ge\gamma R$。在位置侧，$g_R(z)$ 和 $e^{-z^2/(2R)}g(z)$ 的上确界之差以及任意固定阶导数差都为 $O(e^{-c R})$，因为撤掉 $\eta_g$ 的 Fourier 误差有固定正距的高斯尾。故这一带有指数上盖。其余角由 $e^{-R\theta^2/2}$ 给同样结论。
* 若 $|y|\le\gamma(R+|v|)$，固定 $\alpha,q$，写 $t=R\theta$。先去掉 $\eta$，误差由同一高斯尾控制，连固定次多项式因子也如此。代入 $\kappa$ 的定义，余下的 $t$ 积分为
  $$
     \int_{\mathbb R} P(t/R)
          \exp\!\left[-\frac{1-i\alpha v/R}{2R} t^2
                           +i(z-w)t\right]dt,\qquad
            z=\frac{-qv-\alpha y}{R} .
  $$
  $P$ 为固定次数多项式，系数在所给频带有界，来自张量和位置导数。对 $\varepsilon_v v\le c_0 R$，先选 $c_0$ 再选 $\gamma$ 充分小，得
  $$
                   |z-w|\ge c(1+|v|/R)
                                           \quad (w\in\operatorname{supp}\chi).
  $$
  确实在反号半轴 $-qv$ 的符号与 $w$ 相反，在短的同号半轴则 $|qv|/R$ 小于 $|w|$ 的固定小倍。高斯积分的指数模为
  $$
          \exp\!\left[-\frac{R(z-w)^2}{2(1+\alpha^2 v^2/R^2)}\right]
                                      \le e^{-c' R}.
  $$
  多项式时不应另外支付 $|v|$ 的无界因子。令 $D=1-i\alpha v/R$，对高斯变换求导后，插入 $(t/R)^j$ 所多出的因子是各项 $(RD)^{-l}((z-w)/D)^{j-2l}$ 的固定线性组合，$0\le 2l\le j$。因此只须以指数的一半吸收 $\sqrt R |z-w|/|D|$ 的固定次幂。其余前因子至多为 $R$ 的多项式。积分 $\alpha,q,w$ 得所需上盖。

将无位置权的指数界与第一行两倍阶半范数作几何平均，得带权指数界，$c_1$ 可取与阶数无关的固定小值。

## 纵向坐标的任意阶尾

在 Fourier 侧以 $(\alpha,\beta,k')=(\alpha,\alpha\theta^2/2-q\theta,q-\alpha\theta)$ 作坐标。保持 $\beta,k'$ 不动，
$$
         \partial_\alpha\theta=-\theta^2/(2q),\qquad
         \partial_\alpha q=\theta+\alpha\partial_\alpha\theta .
$$
用 $\alpha$ 导数时每次打在 $\zeta_R$ 的高频因子上，额外的 $R$ 总被 $\theta^2$ 补偿。严格地，在变量 $(\alpha,q,t=R\theta)$ 中，该导数为
$$
    \partial_\alpha
      +\left(t/R-\alpha t^2/(2qR^2)\right)\partial_q
      - t^2/(2qR)\,\partial_t .
$$
$\kappa(t)e^{-t^2/(2R)}\eta(t/R)$ 具有一致的各阶 Schwartz 上盖。因而取任意固定 $l$ 次此导数，按 $d\theta=dt/R$ 积分，Fourier 一次范数仍一致有界。其余位置权用额外至多 $m$ 次 Fourier 导数，至多花 $C_{m,l}R^{C_m}$。固定阶位置导数先在 Fourier 乘固定次数多项式，论证相同。故得 (2) 末行。

## 归一窄角源的测试费用

设 $\psi$ 在源空间的所有物理能量图内，且其固定 $d$ 零旋转的一阶导数亦在所需的能量图内。写 $W_\delta$ 为[同楔稿](../boost/notch.md)的源到目标变换。则
$$
 \boxed{\quad
   \delta^{-1/2}
    \|T(F_R)W_\delta\psi-\chi(N/R)A_0W_\delta\psi\|
                            \le C_\psi/R .
 \quad}                                                             \tag{3}
$$
这里 $N$ 及 $A_0$ 在目标上。由[同楔稿 (3)](../boost/notch.md)的横向 Sobolev 证明，任意源向量 $\xi$ 有
$$
    \delta^{-1/2}\|A_\theta W_\delta\xi\|
       \le C\|h\|_1\|g\|_2
                (1+|\theta|)^C\|E^m\xi\| .
$$
右边的 $E$ 是源能量。$d$ 方向平移只改相位，保持 $b,k$；$R_{-\theta}W_\delta=W_\delta R_{-\delta\theta}$，后者的能量图代价至多为角参的固定次多项式。$\widehat h_R,\widehat g_R$ 与原窗在各固定 Schwartz 半范数下的差为 $O(R^{-1})$，由高斯的一阶矩为零和二阶矩 $1/R$。角核中两截断在带固定多项式权的一次范数下也只花 $O(R^{-1})$。按 (1) 先去掉这些改动。最后，
$$
 \chi(N/R)A_0W_\delta\psi
      =\int \kappa(t)\, A_{t/R} W_\delta R_{\delta t/R}\psi\,dt .
$$
与未改动的积分之差按同一上盖和源的一阶零旋转导数至多 $C_\psi\delta/R$。即得 (3)。注意高斯改动只在这一行支付 $O(R^{-1})$ 的**归一**代价，在应力图界上不许直接把它当作小于 $\sqrt\delta$ 的误差。
