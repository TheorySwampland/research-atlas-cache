# 单胶子各次变分的换根公式

以下由 [截断公式](sieve.md) 直接计算 [双标度稿 (8)](scaling.md) 的右边。在所列 OPE 条件下，不必输入单圈 BFKL 的冲击因子或用 $\pi^3$ 系数反推三次变分。所有等式逐 $q^L=g^{2L}$ 使用，读 $k$ 次变分时只取长度 $2L-k$。$k\le3$ 时真空之外只用本稿的一颗同号胶子束缚态，任意荷和任意相对阶。$k\ge4$ 时本稿仍给出完整的单颗贡献。

## 源与第一次换根

采用 [正荷胶子源](string.md)、[一般同号态的乘子](barnes.md) 及 [双标度坐标](scaling.md)。本节 $X,Y$ 是双标度坐标，$\ell=\log Y$，$L=L_*$ 在不致与圈数混淆时使用。置
$$
 \xi(p)=\frac{p+\sqrt{p^2+4q}}2\sim p,\quad
 r_0(p)=\log\frac{\xi(p)}p,\quad
 V_j(p)=\frac1j(g/\xi(p))^j,\quad
 J_p=1+\frac q{\xi(p)^2},\quad J_{p,-t}=1-\frac q{\xi(p)\xi(t)}.
$$
还用
$$
 \Theta_j(p)=\sum_{l\ge1}\left(V_j(p+l)-\delta_{j1}g/l\right),\qquad
 B(p)=\sum_{l\ge1}r_0(p+l),\qquad
 \epsilon_j=(-1)^j,\quad Q_j=-\epsilon_j j .
$$
$B,\Theta_j$ 仅在本节代表谱乘子。记 $H,R$ 为 [截断稿 (1)](sieve.md) 的余割与相对 Gamma 比。去掉正权常数后的单粒子裸积分为
$$
 -q\int \frac{X^s Y^t H(s) H(t)}{s t}\, R(s,t)\,M(s,t),
$$
其中相对因子为
$$
\begin{aligned}
 M={}&\frac{\exp[-B(s)-B(t)-2r_0(s)-2r_0(t)]}
               {\sqrt{J_sJ_t}\,J_{s,-t}}\\
 &\times\exp\left[2\sum_j Q_j(\tilde\kappa_j^2-\kappa_j^2)
          +4g(\log T)\kappa_1-4ig(\log S)\tilde\kappa_1\right],\\
 \kappa_j={}&-\tfrac12(\Theta_j(s-e)+\Theta_j(t-e)),\\
 \tilde\kappa_j={}&-\tfrac{i\epsilon_j}2(\Theta_j(s-1+e)-\Theta_j(t-1+e)),
 \qquad e=\mathbf1_{2\mid j}.
\end{aligned}\tag{1}
$$
这只使用 [有效串稿 (3) 前的无附着源及 (4)](string.md) 的 $m>0,Z=s$ 情形。$J_{s,-t}$ 不是正号的 $1+q/(\xi(s)\xi(t))$。权界保证传播中可去掉非单位的 BES 逆核项。

令 $u$ 为独立的局部主部变量。在 (1) 中对 $s$ 侧按 [截断稿 (2)、(6)](sieve.md) 作替换
$$
 c(s)\to u^{-1},\qquad
 \Theta_j(s)\to V_j(u)-V_j(s),\qquad
 B(s)\to r_0(u)-r_0(s).
\tag{2}
$$
理由是谱系数 $h_j(s)$ 在反射后只留下 $s^{-j}-u^{-j}$，$h_j(-s)$ 在零点的 Taylor 系数全为正权常数。$s^{-1}$ 等裸有理量原样保留。令
$$
 U_j=V_j(s),\quad V_j=V_j(t),\quad
 K_j=\Theta_j(t),\quad C=g(K_1+V_1),\quad d=q/\xi(t),\quad
 r=\xi(s).
$$
下文无自变量的 $V_j$ 总取 $t$。代入 (2) 后得到
$$
\begin{aligned}
 M={}&M_0(s,t)\,
 \frac{u}{\xi(u)}\frac{d\xi(u)}{du}
 \frac{1+q/(\xi(u)r)}{1-d/\xi(u)}
 \exp\left(\frac{2q(\log S-\log T)}{\xi(u)}\right),\\
 M_0={}&\frac{e^{-r_0(s)-B(t)-2r_0(t)}}{\sqrt{J_sJ_t}\,J_{s,-t}}\\
 &\times\exp\left[
  -\frac12\sum_j Q_j\left((U_j+\epsilon_j K_j)^2+(K_j+V_j)^2\right)
  +2g\log T\,(U_1-K_1)-2g\log S\,(K_1+V_1)\right].
\end{aligned}\tag{3}
$$
具体地，二次指数在每个 $j$ 为
$$
 -\tfrac{Q_j}2\left((V_j(u)-U_j-\epsilon_j K_j)^2
              +(V_j(u)+\epsilon_j(K_j+V_j))^2\right).
$$
故两平方的交叉只留 $Q_j V_j(u)(U_j-\epsilon_j V_j)$。模求和给出 (3) 的比值，自平方则为 $-\log(1+q/\xi(u)^2)$。传播项用 $\log T,\log S$ 各自的值，尚未使用 (7) 型全纯代换。

在截断公式的 $s$ 留数内，对任意 $c(s)^a$ 乘子，式 (6) 在取 $k$ 次变分后相当于把 $H(s)$ 除去，改取
$$
 \frac1s\left[(u+g V_1(u)-C)^k M\right]_{u^{>0}}\Big|_{u=s}
$$
再乘 $(-1)^k$。事实上乘子以外的 $u$ 来自 $X^s$ 的局部对数平移，$gV_1(u)-C$ 来自 $\log S$ 的平移。若其中一个单项为 $u^j c(s)^a$，正幂选择恰在 $j>a$ 时给 $s^{j-a-1}$，和 (6) 的 Taylor 系数一致。

用
$$
 \frac1s[f(u)]_{u^{>0}}|_{u=s}
 = [u^{-1}]\frac{f(u)}{u(u-s)}
$$
计算，右边的 $1/(u-s)$ 按 $s/u$ 展开。令 $\zeta=\xi(u)$，则 $u+gV_1(u)=\zeta$，又
$$
 u-s=(\zeta-r)(1+q/(\zeta r)).
$$
因而 (3) 的雅可比、分子和 $u$ 全部消去。在已平移并回到 $X\to0$ 的结果上作 [全纯代换 (7)](scaling.md)，$2(\log S-\log T)=-\ell$。整个 $k$ 次变分为
$$
 (-1)^{k+1}q\int\frac{H(t)Y^t}{t}
 \operatorname{Res}_{s=0}\frac{X^s}{s}R(s,t)M_0(s,t)\,P_k\ ,
\qquad
 P_k=[z^{k-1}]\frac{(1-Cz)^k e^{-q\ell z}}{(1-rz)(1-dz)} .
\tag{4}
$$
这里 $z=1/\zeta$ 只用作形式标记，积分照常含 $dt/(2\pi i)$。在 $k=1$，$P_1=1$。先固定 $q$ 次数和 $k$，所有 $s$ 的极点阶有界，所以取留数只需有限 Taylor 项。形式换元可由 $\zeta=u+O(q/u)$ 逐项验证。

## 自旋与第二次换根

在 $0<Y<1$ 将 $t$ 右闭。固定阶先把 $s$ 留数圆取得足够小，$t$ 的每个正整数用半径较大的圆圈起。$t>0$ 的所有源本身正则，$H(t)R(s,t)=\Gamma(t)\Gamma(1-s-t)/\Gamma(1-s)$ 的极点在 $t=m-s,\ m\ge1$。在半整数线上，反射公式给出 $Y^{\Re t}$ 乘多项式与竖向指数衰减的界。故可先取这些留数。右闭的负号已包含在下面的总系数中，因
$$
 \operatorname{Res}_{t=m-s}H(t)R(s,t)
   =(-1)^m\prod_{i=1}^{m-1}(1-s/i).
$$
置 $t=m-s$，并记
$$
 a_j=\sum_{i=1}^{m-1}V_j(i-s),\qquad b=g a_1,\qquad
 Z_j=a_j+(V_j-\epsilon_j U_j)/2 .
$$
按同样的常数权规则，$K_j=-a_j-V_j,\ C=-b,\ B(t)=-\sum_{i=1}^m r_0(i-s)$。配方后，(4) 为 $(-1)^k q\sum_{m\ge1}(-Y)^m$ 乘以下微分的 $s=0$ 留数，
$$
\begin{aligned}
 &\frac{ds}{r\,\xi(t)}(J_s J_t)^{-3/4}
       J_{s,-t}^{-1/2}
       \prod_{i=1}^{m-1}\frac{\xi(i-s)}{i}\ \exp(-\sum_j Q_j Z_j^2)\\
 &\quad{}\times
 \exp\left[(r+d+2b)L_*+
   \left(-\frac s2+\frac{q/r+d}2\right)\ell\right]
 [z^{k-1}]\frac{(1+bz)^k e^{-q\ell z}}{(1-rz)(1-dz)} .
\end{aligned}\tag{5}
$$
例如两平方合成 $2Z_j^2+(V_j-\epsilon_j U_j)^2/2$，后一个平方补出代数因子的四分之一次幂和相对因子的平方根。传播含 $X^sY^{-s}$，不能少计 $-s\ell$。

此式可在留数下换成一个更对称的形式。定义两根 $\rho=r$ 或 $\rho=-q/r$，满足 $s=\rho-q/\rho$，另记
$$
 J_\rho^*=1+q/\rho^2,\qquad
 A_j(\rho)=a_j+\frac12\left(V_j+\epsilon_j(g/\rho)^j/j\right),\qquad
 E(\rho)=2b+d-q/\rho.
$$
引入微分
$$
\begin{aligned}
 \Omega_k(\rho)={}&
 \frac{ds}{\rho\,\xi(t)}
 (J_\rho^* J_t)^{-3/4}\sqrt{1-q/(\rho\,\xi(t))}
 \exp\left(-\sum_j Q_j A_j(\rho)^2\right)\\
 &{}\times \exp\left[E(\rho)L_*+
        \left(-s+\tfrac12(d-q/\rho)\right)\ell\right]
 [z^{k-1}]\frac{(1+bz)^k e^{-q\ell z}}
              {(1+(q/\rho)z)(1-dz)}.
\end{aligned}\tag{6}
$$
**先把 $\rho$ 自身的平方项与显式幂合并**，使 $(J_\rho^*)^{-3/4}$ 变为 $(J_\rho^*)^{-1}$，再作任何换根。于是 (5) 在 $\rho=r$ 的参数下正好是 $-\Omega_k(-q/r)$。核对非平凡的部分，记 $\widetilde U_j=(-r/g)^j/j$。两种平方差的 $a_j$ 交叉给
$$
 \exp\left(\sum_j j a_j(\widetilde U_j+U_j)\right)
  =\prod_{i=1}^{m-1}
   \frac1{(1+r/\xi(i-s))(1-q/(r\xi(i-s)))}
  =\prod_{i=1}^{m-1}\frac{\xi(i-s)}i .
$$
两种 $V_j$ 交叉给 $[(1+r/\xi(t))J_{s,-t}]^{-1/2}$，与 (6) 的根式相乘正好给 (5) 的 $J_{s,-t}^{-1/2}$。自身平方合并后用 $(-q/r)(1+r^2/q)=-rJ_s$ 得到前述负号。所有这些只是形式对数的恒等式。

为验证留数方向，以 $ds=J_\rho^* d\rho$ 消掉最后的逆因子。除了 $d\rho/\rho$，余下只在 $s,\rho,q/\rho$ 的非负幂上展开，另有 $g$ 的非负幂。事实上 $\widetilde U_j$ 的负 $g$ 幂自由平方已去掉，在每个交叉项中有另一个至少 $g^j$ 的量相乘。$m\ge1$ 使 $i-s,t$ 在 $s=0$ 附近均为单位。故置 $s=\rho-q/\rho$ 以后，变换 $\rho\mapsto-q/\rho$ 使常数项不变而 $d\rho/\rho$ 变号。固定 $q$ 阶对常数项只有有限个单项式有贡献。把 $r=\xi(s)$ 当作形式近恒等换元，得到
$$
\boxed{\displaystyle
 \operatorname{hol}\mathcal P\Lambda^k\mathcal W_{6,\mathrm{one}}
 =(-1)^k q\sum_{m\ge1}(-Y)^m\operatorname{Res}_{s=0}\Omega_k(r) .
}
\tag{7}
$$
这一推导保留了相对 Gamma 比。仅把合并前的 $\rho$ 直接换为另一根，带负耦合幂的自平方和会使操作无定义。

## 有序和直接变成词

从这里起将横向全纯 HPL 的两个字母记作 $X_0=[Y],Z=-[1+Y]$，记 $\mathsf L,\mathsf R$ 为在反序词左、右连接 $X_0$ 的算子。以下给出与 [第一幂稿 (10)](second.md) 相同的词变换，但从 (7) 直接推导。

先把裸部分写成 $ds/(st)$ 乘 $e^{-s\ell}$，余下谱乘子逐项展开。设 $i_1<\cdots<i_p=m$ 遍历正整数，$l_j\ge1,\ h\ge0$。考虑
$$
 \sum_{i_1<\cdots<i_p}(-Y)^{i_p}
  \operatorname{Res}_{s=0}
  \frac{e^{-s\ell}\,ds}
       {s^{1+h}\prod_{j=1}^p(i_j-s)^{l_j}}.
$$
其反序词恰为
$$
 X_0^{l_p-1} Z\cdots X_0^{l_1-1} Z\,(-X_0)^h .
\tag{8}
$$
因为 $Y\partial_Y$ 降低最后分母的次数，在最后一次时求和产生 $-Y/(1+Y)$，正是 $dZ/d\ell$。无指标时留数为 $(-\ell)^h/h!$，其余积分在零点都消失。因而额外 $1/t$ 变为 $\mathsf L$，额外 $1/s$ 变为 $-\mathsf R$。

引入独立时间 $\theta_a$，$\Theta(X_0)=\sum_{a\ge0}\theta_a X_0^{a+1}$。对裸核乘
$$
 \exp\left[
 \sum_{p\ge1}\theta_{p-1}\left(
  \sum_{i=1}^m(i-s)^{-p}-\tfrac12 t^{-p}
                 +\tfrac12(-1)^p s^{-p}\right)\right].
$$
按 (8) 给每个内部指标选一个非空块，最外指标必须保留。故反序结果为
$$
 \tfrac12(Q-X_0)= e^{\Theta/2}
      \left(1-Z\frac{e^\Theta-1}{X_0}\right)^{-1} Z e^{\Theta/2}.
\tag{9}
$$
同一指标上的多次插入已由指数处理。在 $\rho=r$ 令
$$
 z(x)=\frac{\sqrt{1+4qx^2}-1}{2gx},\quad
 z_l=z(\mathsf L),\quad z_r=z(\mathsf R),\qquad
 \Delta_j=\sum_{a\ge0}[x^{a+1}]z(x)^j\,\partial_{\theta_a}.
$$
由 $g/\xi(p)=z(1/p)$，$j A_j(r)$ 在 (9) 上就是 $\Delta_j$。尤其
$$
 -q/r\mapsto g z_r,\qquad d\mapsto g z_l,\qquad
 E(r)=2g A_1(r)\mapsto 2g\Delta_1.
$$
$E(r)$ 的外层指数等价于轨迹 $\Theta(x)=2g L_* z(x)$。$st/(r\xi(t))$ 与 (6) 中根式及 $J$ 幂合成
$$
 \mathcal F=\frac{(1-z_l^2)(1-z_r^2)\sqrt{1+z_lz_r}}
 {[(1+z_l^2)(1+z_r^2)]^{3/4}},
\qquad
 \mathcal H=\exp\left(-\sum_{j\ge1}\frac{(-1)^{j-1}}j\Delta_j^2\right)
$$
为代数与二次型两个乘子。$\ell$ 一律最后才作实函数乘法，反序后即 shuffle。这样 (7) 完全化为两字母词与普通对数。特别地，$k=1$ 时只差一个未加的零模 $X_0$ 和总号，就回到第一幂稿的词。这也给出该稿无正权常数标记变换的另一证明。

## 前三次的实线结果

在实线 $W=W'=A$，置 $X_a=\log A,\ L_*=\log v$。以下定义含零模的线性算子，$M$ 为 $z_l,z_r$ 和实线外部对数的多项式或逐阶级数。
$$
 \mathcal I[M]=\frac q2\sum_{j\ge0}
 \frac{(g X_a)^j}{j!}\,
 \mathcal C\left((z_l+z_r)^j M\,\mathcal F\mathcal H Q\right)
 \big|_{\Theta(x)=2g L_* z(x)} .
\tag{10}
$$
外部对数在 $\mathcal C$ 之后乘，不作为连接字母。用 $\mathcal I^\circ$ 表示把 $Q$ 换成 $Q-X_0$ 的同式。记
$$
 Y_0=\mathcal I[1],\qquad S=\mathcal I^\circ[1]=Y_0-q X_a.
$$
最后一个等号来自 [第一幂稿的单字母商](second.md)，也可直接算。零模只剩 $X_0(1-z^2)^2/(1+z^2)$ 和相位。在乘相位后以单字母级数取 $X_0^N$，系数为 $[x^{N-1}](1-z^2)^{2-N}/(1+z^2)$。用 $gx=z/(1-z^2)$ 换元，变为 $g^{N-1}[z^{N-1}]1$。故只保留原来的 $X_0$，完成后给 $q X_a$。一般 $\mathcal I-\mathcal I^\circ$ 也只给 $X_a$ 和外部对数的普通多项式。

将 $\ell$ 实线完成为 $2X_a$，(6) 的标记为
$$
 1,\qquad E-q\ell,\qquad
 \frac34(E-q\ell)^2+
 \frac14(-q/r-d)^2+\frac12q\ell(-q/r+d)-\frac14q^2\ell^2
$$
依次对应前三阶。这里 $E=2b+d-q/r$。故记 $D_j$ 为按 (7) 反序并完成后的 $\mathcal W_6$ 第 $j$ 次收缩，有
$$
\begin{aligned}
 D_1&=-S,\\
 D_2&=(\partial_{L_*}-2q X_a)S,\\
 D_3&=-\tfrac34 S_{L_*L_*}+3q X_a S_{L_*}-2q^2 X_a^2 S
 -\mathcal I^\circ\left[\tfrac q4(z_l-z_r)^2+
                        q X_a g(z_l+z_r)\right].
\end{aligned}\tag{11}
$$
$L_*$ 偏导按轨迹方向作用。因为 $z_l,z_r$ 的连接不含时间，它与插入次序相容。

最后计入一圈指数。记 $d_{yyy}^{\rm A}$ 为题面 $\widetilde A_6$ 最大符号最左三次读 $\lambda_y$ 后，取普通边界、反序并除以未收缩边界级数所得。记
$$
 D_L=\partial_{L_*}-2q L_*,\qquad
 W=q(z_l-z_r)^2+4q X_a g(z_l+z_r)-4q^2 X_a^2-4q.
\tag{12}
$$
以下 $\equiv$ 只模掉 $L_*,X_a$ 的普通多项式。由 [双标度稿 (8)](scaling.md)，置 $b_*=q(L_*-X_a)$，有
$$
\begin{aligned}
 d_{yyy}^{\rm A}&=D_3+3b_* D_2+3(b_*^2-q)D_1+b_*^3-3qb_*,\\
 d_{yyy}^{\rm A}
  &\equiv-\frac34 D_L^2Y_0+\frac q2 Y_0-\frac14\mathcal I[W].
\end{aligned}\tag{13}
$$
第二行是把 (11) 代入，使用 $D_L^2=\partial_{L_*}^2-4q L_*\partial_{L_*}+4q^2 L_*^2-2q$。这里 $W$ 恰是 [三点小片乘子](laurent.md) 的同名量在最高系数上的词实现，见 [第三层比较](match.md)。第一行保留了普通对数。第二行足以比较，因为 [第三层唯一性](third.md) 已经控制两端点。
