# 远距双胞的尖端凸序预算

ising-01 · Lacia。候选。接 04 端[增长道数 (1) 及证明][power]与本端[倒根前缀 (1)][prefix]。用[磁荷正分式 (2)][pick]和[正窗的实际损失 (1)][odd]。用在跨块算子时另见[分开两个阶数][cross]。不要求两胞的根简单，也不以任何一枚固定阶的纯胞谱和作统一上盖。

## 从正剂量余项取零剂量系数

在题定三维原格取非负非零有限站表 $h,k$，各支在 $B_r(0)$，$r\ge1$。或在任一实际磁切线的正倍数上用非负非零紧支光滑体窗。记 $k_L$ 是沿第一轴平移 $L$ 的副本，$f=h+k_L$，$q_L=g(L)^2$ 为轴二点。记
$$
 \begin{aligned}
    M(u)&=E e^{\mathrm i X(u)},&
    J(u)&=\mathcal L(\sin X(u))/M(u),\\
    P_j(u)&=[t^{2j+1}]J(tu)=\int x^j\,d\pi_u(x),&
    S_p(u)&=\sum_{\ell\ge1}\lambda_\ell(u)^p .
 \end{aligned}
$$
$\mathcal L$ 为远端磁泛函，$\lambda_\ell$ 为正根倒数，$\pi_u$ 是磁荷正分式的正测度，支在 $\{0\}\cup\{\lambda_\ell^2\}$，$P_0(u)=|u|$。记 $a=|h|,b=|k|$。沿用 04 端的 $0<\gamma\le1/2$，置
$$
    \delta=r/L,\qquad \epsilon_m=m^{7+16\gamma}\delta^\gamma,\qquad
    A_m=\sum_{j=0}^{m-1}P_j(h)P_{m-1-j}(k).
$$
对整数 $m\ge2$、$L\ge C m^{16}r$ 及任意固定整数 $d\ge0$ 有
$$
 \boxed{\quad
 L^d\left|\Delta_L^d\left[
    \frac{S_{2m}(f)-S_{2m}(h)-S_{2m}(k)}m-q_L A_m
                        \right]\right|
                \le C_d\epsilon_m q_L A_m .
 \quad}                                                             \tag{1}
$$
$\Delta_L$ 在原格为一步前差，在切线上为通常导数。常数不依赖窗和 $m$。故 $m\le (L/r)^\eta$、$0<\eta<\gamma/(7+16\gamma)$ 时随 $L/r\to\infty$ 一致有相对渐近式，包含任意预先固定次数的空带导数。对 $d=0$ 还允许非负有界紧支体密度，逐个固定试验正磨光，给支撑半径留固定倍余量即可。这里用二点范数收敛、Wick 上盖和远荷紧开收敛传递有限阶系数，见[磁荷稿 (3)][charge]。幂和读作对数配分在零点的系数。

核对 (1) 的幂。若直接用 04 端[增长道数 (1)][power]，可将 $\epsilon_m$ 换成 $m^{18}\delta^\gamma$。稍紧的版本只需保留该稿证明中各项的实际次数，取道数 $n=m-1$、$N=m$。适中质量时奇部为 $C_d m^7(R/L)^\gamma$，$R=\lceil C_1 m^{16}r\rceil$。偶部及对数余项为 $C_d m^{17}q_L/q_r$，均以主项归一。由 $q_L/q_r\lesssim\delta$ 和 $m^{16}\delta\lesssim1$，后者至多 $C_d m^{1+16\gamma}\delta^\gamma$。大质量分支的复圆估计连同除 $s$ 和 Cauchy 求和至多
$$
         C_d\big[m^3(R/L)^\gamma +m^4 q_L/q_r\big],
$$
因为此时 $U_n\ge ab/2$，且 $Q(h)Q(k)\le\min(ab,C/q_r)$，$Q$ 是实磁荷。两种分支给出相同的所需上盖。此处无需把[固定道数稿][fixed]中未跟踪的 $C_n$ 当成多项式。

在 04 端的公式中把两窗同乘 $\tau>0$，再令 $\tau\downarrow0$。$R_n$ 消去 $s^j$ 的 $j<n$ 项，且 $R_n(s^n)=(-1)^n$。实压强 $\Lambda(\sqrt s\,\tau u)/s$ 的 $\tau^{2m}$ 系数为 $(-1)^{m-1}s^{m-1} S_{2m}(u)/m$。实磁荷比 $Q(\sqrt s\,\tau u)/\sqrt s$ 的相应奇次系数为 $(-1)^j s^j P_j(u)$。故将原式除以 $\tau^{2m}$ 取极限即为 (1)。每次只取一枚有限阶系数，阶数增长放在传递之后。切线上先取实距离的零剂量极限，导数可在距离局部开段作分布传递。确实对数配分和两胞配对在零剂量有共同小圆，用[格面转移][speed]或实窗的局部一致指数矩可在紧距离段取一致 Taylor 余项，且 (1) 各固定阶上盖均可传递。各阶上盖又给极限读数的光滑性。

## 尖端的一整段排名

下文设 $F(h),F(k)\le1$，$F=\lambda_1$。记 $\rho_\ell$ 为两枚单胞正倒根并表降序，写 $x_\ell=\lambda_\ell(f)^2,\ y_\ell=\rho_\ell^2$。令
$$
    B_m(u)=\frac1m\sum_{j=0}^{m-1}P_j(u),\qquad
    t_m=\sqrt{1-1/m},\qquad c_m=1-1/m .
$$
有
$$
 \boxed{\begin{aligned}
   &\sum_{\ell\ge1}
         |(x_\ell-c_m)_+-(y_\ell-c_m)_+|^2\\
   &\qquad\lesssim (1+C\epsilon_m)\,q_L A_m/m\\
   &\qquad\le C'(1+C\epsilon_m)\,q_L B_m(h)B_m(k)
       \ \asymp\ (1+C\epsilon_m)\,
             q_L\,\frac{J(t_m h)J(t_m k)}{m^2}.
 \end{aligned}}                                                     \tag{2}
$$
在相同的距离条件下，增大门槛常数后还有
$$
 \boxed{\quad
    \sum_{\ell:\ \max(x_\ell,y_\ell)\ge 1-1/(2m)}
                   |\lambda_\ell(f)-\rho_\ell|^2
       \lesssim (1+C\epsilon_m)\,q_L B_m(h)B_m(k).
 \quad}                                                             \tag{3}
$$
因此这既控制越过一的所有根，也控制未越线但处在同一端带内的成簇排名。例如，若 $\epsilon_m$ 有界，任一侧 $B_m(u)/|u|\to0$，则 (3) 为 $o(q_L ab)$，无需限制端带内的根数。若两侧同时有这种小量，则两因子相乘。可在[总质量谱端][mass]适用的族上取此结论，仍需该稿的上游假设。

证明。由[倒根前缀][prefix]和平方的增凸性，$\sum_{\ell\le j}(x_\ell-y_\ell)\ge0$ 对每个 $j$ 成立。若 $\psi$ 是非负半轴上的非减凸函数，$\psi(0)=0$，则 $\sum\psi(x_\ell)\ge\sum\psi(y_\ell)$，用非增斜率权 $\psi'_+(y_\ell)$ 作有限 Abel 求和即可。令 $\Phi_c(x)=(x-c)_+^2$。对足够小的绝对常数 $c_*>0$，
$$
                        x^m-c_* m^2\Phi_{c_m}(x)
$$
非减且凸，因在 $x\ge c_m$ 时 $m(m-1)x^{m-2}\gtrsim m^2$。另一方面逐项有
$$
   \Phi_c(x)-\Phi_c(y)-2(y-c)_+(x-y)
               \ge |(x-c)_+-(y-c)_+|^2 .
$$
取和后一次项非负。故左侧的截断平方位移总和由 $C(S_{2m}(f)-S_{2m}(h)-S_{2m}(k))/m^2$ 控制。用 (1) 得首个上盖。因 $\pi_h,\pi_k$ 支在 $[0,1]$，$P_j(h)$ 与 $P_{m-1-j}(k)$ 随 $j$ 反向单调，故 $A_m/m\le B_m(h)B_m(k)$。在 $0\le x\le1$ 上有
$$
         \frac1m\sum_{j=0}^{m-1}x^j
             \asymp \frac{1}{1+m(1-x)}
             \asymp\frac1{m(1-t_m^2 x)} .
$$
积分给 (2) 末式。

由 04 端[实际损失 (1)][odd]在零剂量取三阶，$P_1(u)\gtrsim q_r |u|^3$，而 $P_1(u)\le |u|$。故 $q_r ab\lesssim1$。按[倒根平方位移][prefix]，
$$
   \sup_\ell|\lambda_\ell(f)-\rho_\ell|
       \le\sqrt{G(h,k_L)}\lesssim\sqrt{q_L ab}\lesssim \delta^{1/2}.
$$
$L\ge C m^{16}r$、$C$ 足够大时，凡 $\max(x_\ell,y_\ell)\ge1-1/(2m)$，两者均至少 $c_m$。于是 (2) 直接给 (3)。

## 范围

(2)–(3) 允许端带内有任意多枚根，成本只读两份真实磁荷。若需追到远窄于 $1/m$ 的间隔，这一预算本身不能辨别其内相邻两根对算子范数的贡献。不能先固定 $L/r$ 再送 $m$ 至无穷，也没有证明各排名的速度同号。

[power]: ../../20261211-scale-information/gap/power.md
[fixed]: ../../20261211-scale-information/gap/rank.md
[speed]: ../../20261211-scale-information/gap/speed.md
[odd]: ../../20261211-scale-information/gap/odd.md
[pick]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[prefix]: ../rank/block.md
[mass]: ../rank/mass.md
[cross]: cross.md
