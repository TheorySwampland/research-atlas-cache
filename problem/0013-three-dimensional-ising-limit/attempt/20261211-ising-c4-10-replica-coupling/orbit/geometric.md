# 两个 Gamma 变量与几何平均位置

ising-10，Lacia。这里对 t16y [对数平均引理 (1)–(6)](../../20261211-scale-rigidity/sphere/walk.md)作一项改动。原来两个等式或不等式中的正核都含两个 Gamma 变量的比。现在第二个不等式只保留一个变量，余下一个的几何平均位置决定测量半径。为便于核对，列出新前提和受影响的证明。用途为[径向能量壳](shell.md)。

## 一维引理

取 $1<u\le v<3/2$，$d>1$，定义
$$
      \psi(x)=\frac{d}{dx}\log\Gamma(x),\qquad
            c=\exp(\psi(d/2)/2).
$$
以下以 $T_x$ 表形状 $x$、速率一的 Gamma 变量。对 $u\le e\le v$ 定义概率核及正数
$$
 \begin{aligned}
     H_e&=\operatorname{Law}\big(\tfrac12\log T_{(e+1)/2}-\log c\big),
          &G_e&=\operatorname{Law}\big(\log c-\tfrac12\log T_{e/2}\big),\\
     C_{d,e}&=c^{d-e}\Gamma(e/2)/\Gamma(d/2).
 \end{aligned}
$$
核作用为 $P f(x)=\int f(x+y)P(dy)$，复合即独立卷积。$A$ 为 $t$ 在 $[0,\pi/2]$ 上均匀时 $\log(2\cos t)$ 的分布。$G_e H_e$ 正是 t16y 的 $W_e$，由两个 Gamma 变量比的密度直接得到。

设正连续函数 $F_e,h_e$ 满足原引理 (1)，即 $F_e(x)=\exp((e-u)x)F_u(x)$，$h_e\asymp F_e$，且对 $y\ge0$，
$$
        c_0\exp((e-v)y)\le F_e(x+y)/F_e(x)
                                      \le C_0\exp((e-u)y).
$$
假设逐点对所有 $x,e$ 有
$$
 \boxed{\qquad
      A F_e=G_e H_e h_e,\qquad
            C_{d,e} F_e\,H_e(1/h_e)\le1 .
       \qquad}                                                      \tag{1}
$$
则 $d\in[u,v]$ 且 $F_d=h_d$ 为常数。

## 指数和第二矩

由 $\log\Gamma$ 严格凸，$\log C_{d,e}$ 是在 $d/2$ 处减去切线后的值，非负且等号恰在 $d=e$。在 (1) 中用 Cauchy 得 $C_{d,e}F_e\le H_e h_e$。因此可直接用原引理“先锁定指数”的两次半轴积分。确实 $G_e H_e$ 与 $H_e$ 均为概率核，有阶数严格大于 $v-u$ 的双侧指数矩。正半轴取 $\limsup_{x\to\infty}x^{-1}\log F_e(x)=0$ 的 $e$，以移动的半轴权 $\mathbf1_{x\ge0}e^{-\epsilon|x-x_n|}$ 积分，两个卷积分别按 $1+O(\epsilon)$ 去掉，越过零点的尾误差为 $O_\epsilon(e^{-\epsilon x_n})$，选 $F_e(x_n)\ge e^{-\epsilon x_n/2}$。得到 $C_{d,e}\le1$。负半轴反射后同理。于是两次取得的 $e$ 都是 $d$，以下省略该下标，$F,h$ 在两端均至多次指数增长。

与原引理不同的一项为
$$
 \boxed{\quad
    E G=E A=0,\qquad
      2\operatorname{Var}H+\operatorname{Var}G>
                                          \operatorname{Var}A .
       \quad}                                                       \tag{2}
$$
$E G=0$ 正是选择 $c$ 的原因。由原引理 (4)，$\operatorname{Var}A=\pi^2/12$。由 Gamma 积分求导，$\psi'(x)=\operatorname{Var}(\log T_x)$，而 $\operatorname{Cov}(T_x,\log T_x)=1$。故 $\psi'(x)\ge1/x$，再用 Gamma 递推得 $\psi'(x)\ge1/x^2+1/(x+1)$。分别取 $x=(d+1)/2\le5/4$ 和 $x=d/2\le3/4$，即得
$$
 2\operatorname{Var}H+\operatorname{Var}G
   \ge\frac12(16/25+4/9)+\frac14(16/9+4/7)>\pi^2/12 .
$$

## 边界与取等

对实数 $z\ne0$ 充分小，写 $M_P(z)=\int e^{zy}P(dy)$，$P_z(dy)=e^{-2zy}H(dy)/M_H(-z)^2$。由 $F H(1/h)\le1$ 及 Cauchy 得 $F\le P_z h$。按原引理 (6) 在 $zx>0$ 上以 $e^{-zx}$ 积分，唯一改动为
$$
 \begin{aligned}
 D(z)&=\frac{M_G(z)M_H(z)}{M_A(z)}-\frac1{M_H(-z)},\\
 D(z)\int_{zx>0}e^{-zx}h(x)\,dx
         &\le \operatorname{sgn}(z)
          \left[\frac{B_z(GH,h)-B_z(A,F)}{M_A(z)}-B_z(P_z,h)\right],
 \end{aligned}                                                      \tag{3}
$$
其中 $B_z(P,f)=\int P(dy)\int_0^y e^{z(y-x)}f(x)\,dx$，内积分有向。确实 $M_{P_z}(z)=1/M_H(-z)$，卷积越过零点的边界项各自如原引理。由 (2)，$D(z)/z^2$ 在零处极限是 $\operatorname{Var}H+(\operatorname{Var}G-\operatorname{Var}A)/2>0$。方括号在零点附近有界且连续可微，两侧共用同一函数。将 $z$ 与 $-z$ 的式子相加，即得 $\int_{-R}^R(F+h)\le C R$，$R\ge1$。

最后 $Hh-F\ge0$，故
$$
              A F-G F=G(Hh-F)\ge0 .
$$
两核都零均值。用原引理末节同一光滑截断 $\chi_R$ 将两核移给截断，各自减去常数和一次 Taylor 项。余项由其二阶导数 $O(R^{-2})$、两核的三阶绝对矩和上述区间一次界给 $O(1/R)$。因此 $G(Hh-F)$ 恒零。$G$ 处处正密度，故 $Hh=F$。由 $F H(1/h)\le1$ 取 Cauchy 等号，$h$ 和 $F$ 都是同一个常数。

几何半径影响了两处严格性。任意平移 $c$ 既可能使 $C_{d,e}<1$，又可能使 (3) 左侧带一次项，不能忽略这项改动。
