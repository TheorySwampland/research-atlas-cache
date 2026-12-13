# 投去四体后在割线内侧得到严格余量

采用[转换估计 (1)](reach-transition.md)和[有界双腿 (1)–(2)](local-polar.md)，沿用[真空割线 (1)–(5)](vacuum-cut.md)的 Fourier 约定。$A$ 是固定有界实时间零面乘法，支在固定半径内，磁奇，范数至多一，故 $A^\theta=A$。两腿均用 $A$。只取
$$
                   \|\Psi\|\le1,\qquad \Pi_4^+\Psi=0 .
$$
质量单位 $m=1$。取
$$
  E=2\sqrt2,\quad P_*=(2E,0),\quad \ell=3,\qquad
                 d=\sqrt{3^2+\ell^2}-E=\sqrt2 .
$$
选 $\mu_0=3-\delta$，$\delta>0$ 足够小，$D(r)=(r-1)D_0(r)$，$D_0(1)=1$，消去 $(1,\mu_0]$ 内所有奇原子。令 $B_A^\pm$ 为对应的两腿截肢函数。先按总能动量 $P$、纵向动量 $l$ 配紧支测试 $b(P,l)$，按横向物理位置 $Y$ 配支在 $[j-1,j+1]$ 的光滑测试 $\varphi(Y)$，$j\in\mathbb Z$，$L=|j|$。所得半面函数记 $F^\pm_j(\nu)$，$\nu$ 是相对时间的频率。所有上盖均乘这两类测试的某固定有限阶 $C^k$ 半范之积，$k$ 可依赖 $\delta$，与 $\Psi,j$ 无关。下文省去该因子。

## 要改进的内点

选[转换估计](reach-transition.md)的 $\kappa$，再取充分小的 $s$，令
$$
               \nu_s=d+s^2/\sqrt2 .
$$
存在 $\alpha>0$ 及中心在 $\nu_*=-\nu_s-i\alpha$ 的小闭圆盘 $V$、常数 $a>0$，使
$$
   \boxed{\quad
            |F_j^-(\nu)|
                 \le C_\delta (1+L)^{b_\delta}
                  \exp\{-L(\operatorname{Re}\sqrt{d^2-\nu^2}+a)\}
                 \quad(\nu\in V).
            \quad}
 \tag{1}
$$
根取在零为正的分支，经下半面到达。$b(P,l)$ 的支撑取在 $(P_*,3)$ 的一枚固定小邻域。此域、$V,a$ 及 $\delta$ 的上限都可在最终选择 $\delta$ **之前**确定。这里只需下半面一个小圆盘的改进。

## 先截出一段实时间

设 $\nu=\nu_R-i\alpha'$，$\alpha'>0$，$\nu_R$ 充分接近 $-\nu_s$。按[有界算子的因果支撑](local-polar.md)，在此横位置盒中正半时交换子只在 $t\ge L-C_A$ 有贡献。乘 $D(q_1^2)D(q_2^2)$ 不扩大支撑。$L$ 取大以下都不碰时间零接触项。取实截断 $\theta_L(t)$，在
$$
                 3L/4\le t\le(1+\kappa/4)L/s
$$
为一，支在 $L/2\le t\le (1+\kappa/2)L/s$。令 $n=\lfloor c_0 L\rfloor$，用[有限阶卷积窗](exponential-window.md#定量多项式逼近)在 $t/L$ 变量构造，可令
$$
               \|\theta_L^{(h)}\|_\infty\le(C_s n/L)^h
                          \qquad(0\le h\le n).
$$
$C_s$ 可依赖 $\kappa$。$1-\theta_L$ 的贡献至多
$$
                    C_{\delta,\alpha'}(1+L)^{b_\delta}
                             e^{-\alpha'(1+\kappa/4)L/s}.
 \tag{2}
$$
用有界算子配对和时间、空间测试的固定阶导数即可，常数在 $\alpha'$ 的正紧区间上一致。

带 $\theta_L$ 的贡献可直接按**未取时间指示**的边缘差来算，因在正时间上二者相等。先保留多项式乘子。用 $\nu'$ 表实相对谱频率，时间测试为
$$
            K_L(\nu')=\int e^{i(\nu'-\nu)t}\theta_L(t)\,dt .
$$
给定 $\Delta>0$，取 $c_0$ 充分小，在 $|\nu'-\nu_R|\ge\Delta$ 有
$$
             \sup(1+|\nu'|)^h |\partial_{\nu'}^k K_L(\nu')|
                         \le C_{h,k} (1+L)^{k+1} e^{-c_1 L}
 \tag{3}
$$
对任意固定 $h,k$ 成立，正指数 $c_1$ 不读它们。确实先乘 $(it)^k$ 再分部积分 $n$ 次，所得因子有上盖
$C_{s,k} L^{k+1}(C_s n/(L|\nu'-\nu|))^n$，因在支撑内复相位模至多一。固定阶导数打到 $t^k$ 上的组合数由相应的 $n$ 次幂支付。选 $c_0$ 后可用一半次数付出任意固定幂。全实轴的固定阶导数只有多项式代价。

## 在未截时的分布中隔离中间谱

在 $b$ 的支撑、$|\nu'+\nu_s|\le 3\Delta$ 上，$q_1=P/2+(\nu',l,k_y)$ 的时间分量约为 $\sqrt2$、第一空间分量约为三，严格类空，实 $k_y$ 任意。换序的 $W$ 在此为零。正序项的 $q_2=P/2-(\nu',l,k_y)$ 满足
$$
        |q_2^0-(3\sqrt2+s^2/\sqrt2)|,\quad
                        |q_{2,x}+3|<\kappa s^2/16 ,
$$
只须 $\Delta$ 和 $b$ 的支撑足够小。多项式已在全实频率**精确消去**质量不超过 $\mu_0$ 的右腿，按[无壳法向导数](vacuum-cut.md#真空谱允许先消去有限多个壳)。取 $\delta<\kappa s^2/16$，余下支撑中 $q_2$ 位于
$$
             D_s=\mathcal B(s,\kappa/2)
$$
的严格内区，有与 $\delta$ 无关的余量。特别实 $k_y$ 有界。因此在带 $\theta_L$ 的配对中，可以把截肢后的边缘差换为
$$
                 iD(q_1^2)D(q_2^2)
                          F_L(D_s)(q_2)\widehat W(P;q)
 \tag{4}
$$
至 $C_\delta(1+L)^{b_\delta}e^{-c_2 L}$ 的误差，$c_2>0$ 可独立于 $\delta$。这里的 $F_L$ 是[实高斯平台 (1)](exponential-window.md)，参数是**横向盒距**。

具体地，先以固定实截断隔出 $|\nu'+\nu_s|<3\Delta$，在两倍 $\Delta$ 内为一。外项用 (3)，取 $|\nu_R+\nu_s|<\Delta/2$。$\widehat W$ 等分布由有界配对有固定温和半范，乘有限消壳多项式及高斯平台只多付固定次幂和有限多导数。横向测试 Fourier 变换的有限个 Schwartz 半范也只付 $1+L$ 的固定次幂。内项先用上述支撑，再给 $q_2$ 乘一份固定截断，支在 $D_s$ 内、在需要的闭集附近为一。此处 $1-F_L(D_s)$ 的每个固定阶实导数均按同一正指数和若干多项式控制，由积分高斯尾。故 (4) 成立。若先截时间再对右腿作消壳，不能直接说被截过的态仍只在壳上。

## 把其余乘子移回测试

(4) 中的高斯平台只在最右边 $A\Omega$ 上取值。此时将两枚 $D$ 移给测试，得到固定有限多项，每项都是时间窗、相位及 $\varphi$ 的若干导数，乘以 $b$ 及 $P,l$ 多项式的纵向反演和以下配对。写 $z=(X,Y)$，对任一新的 $P$ 测试 $b_1$，按总平移得到
$$
 \left\langle\Psi,\
     b_1(\mathbf Z)\,e^{itH/2+iz\cdot\mathbf P/2}
              A_z e^{-itH} F_L(D_s)A\Omega\right\rangle .
 \tag{5}
$$
确实中心放在零时两枚算子给
$U(t/2,z/2) A U(-t,-z)F_L(D_s)A\Omega$，再把空间平移提到左侧即得。作纵向反演后 $b_1$ 在 $X$ 上有可积的共同上盖，支在总能动量小域。取该域在 $B(P_*,s^2)$ 内。因 $\Pi_4^+$ 与真实平移对易，(5) 由[转换估计 (1)](reach-transition.md)控制。其时间参数取 $t$，高斯比例为 $L/t\in[s/(1+\kappa/2),2]$。在测试支撑上
$$
                  |Y|\ge L-1\ge(1-\kappa)s t
$$
对大 $L$ 一致。因此带 $\theta_L$ 的全部项有
$C_\delta(1+L)^{b_\delta}e^{-c_3 L}$ 上盖，$c_3>0$ 不读 $\delta$。所有误差可一并将 $c_3$ 减小。幂次数随消壳次数而变不妨碍这个次序。

最后，
$$
     \lim_{\alpha\downarrow0}
        \frac{\operatorname{Re}\sqrt{d^2-(-\nu_s-i\alpha)^2}}{\alpha}
                =\frac{\nu_s}{\sqrt{\nu_s^2-d^2}}
                =\frac{1+O(s^2)}s .
$$
在选择 $s$ 时取该量小于 $(1+\kappa/8)/s$。再取 $\alpha$ 足够小，使根的实部严格小于 $c_3$ 也严格小于 (2) 的指数率。由连续性在一枚闭圆盘上都可保留同一正余量，得到 (1)。没有在这里让 $\alpha$ 随位置盒趋零。
