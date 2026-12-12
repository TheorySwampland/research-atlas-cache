# 薄磁源逐阶扣除与零点计数

沿用[层次配对 (1)–(6)](hierarchy.md)的记号、假设和上游候选。$s$ 是趋无穷的正实宽度，$\ell=1/s$，$\xi_s(x)=u_s\sigma_{\lfloor sx\rfloor}$，$g_s$ 为距 $r$ 的归一二点平方根，$\frac12<\alpha<\gamma<\frac34$ 为滑动磁幂。另用 t13t [实轴完全单调](../../20261211-conformal-locality/choice/magnetic/delete.md)与 09 端[首根能量比较 (1)](../../20261211-ising-c4-09/limit.md)。本稿为候选推导。

对读说明　$d>4\gamma/3$ 时的扣方差整收敛和直线方差发散已有 t13s [线源 (1)–(3)](../../20261211-tangent-uniqueness/fk/defect.md)及本端[整函数 (1)–(3)](../line/entire.md)，分片光滑直线和曲线上的无四次余因子见[直线压强 (6)](../line/pressure.md)和[弧上主部 (1)](../line/heat.md)。本稿允许任意 $d>\gamma$，特别是四阶也发散的薄支撑。01 端[根积分 (4)](../../20261211-c4-01-dilation-order/walk/addition.md)已有下述超模性，(3)–(4) 记录在薄磁源的用法；该端[二分能量](../../20261211-c4-01-dilation-order/terminal/power.md)与[去低阶分解](../../20261211-c4-01-dilation-order/terminal/canonical.md)还处理一般有限幂和能量下的正则化。这里逐阶门槛直接给分离核积分，再用超模性得到格距一致计数和正则薄支撑的全排名量级。这里只构造确定性整函数，不给薄支撑上的随机磁场迹。

## 结论

取共同紧支的正测度 $\nu_s\to\nu$ 弱收敛，满足
$$
       \nu_s(B(x,r))\le A r^d\quad(\ell\le r\le1),\qquad
               \gamma<d<2\alpha .
$$
仅求上界或收敛时，更高维的上盖可以降低 $d$。取
$$
      p_+=d/(d-\gamma),\qquad n=2m>p_+,\qquad
      Y_s=\int \xi_s\,d\nu_s,
$$
沿实际磁场切线 $X$ 的子列。$r_{s,j}$ 为 $Ee^{itY_s}$ 的正根，计重数。令
$$
 Z_s(z)=Ee^{zY_s}
     \exp\left(-\sum_{k=1}^{m-1}\frac{z^{2k}}{(2k)!}\kappa_{2k}(Y_s)\right).
$$
则 $Z_s\to Z_X(\cdot;\nu)$ 整函数局部一致，原点对数从 $n$ 阶起各系数为分离累积量核积分除以相应阶乘。其零点只在虚轴，正高度记 $r_j$。有
$$
 \boxed{\begin{aligned}
 Z_X(z;\nu)
    &=\prod_j\left(1+\frac{z^2}{r_j^2}\right)
          \exp\left(\sum_{k=1}^{m-1}\frac{(-1)^k}{k}
                                          \frac{z^{2k}}{r_j^{2k}}\right),\\
 N_s(h):=\#\{r_{s,j}\le h\}&\le C h^{p_+}\qquad(h\ge1).
 \end{aligned}}                                                       \tag{1}
$$
无额外 $n$ 次因子。固定序号的根按重数收敛，不存在的序号取无穷。若 $\nu\ne0$ 则首根存在。整函数收敛对有限多测度的复线性组合仍成立，计根只对正测度使用。

对 $g_X(r)=\sqrt{E[X(0)X(re_1)]}$ 记 $h(r)=1/(r^d g_X(r))$。若 $\nu\ne0$ 且另有 $\nu(B(x,r))\ge c r^d$ 对 $x\in\operatorname{supp}\nu$ 及 $0<r\le1$ 成立，则
$$
 \boxed{\begin{aligned}
 N_X(h(r)):=\#\{j:r_j\le h(r)\}&\asymp r^{-d}\qquad(r\downarrow0),\\
 \sum_j r_j^{-q}<\infty&\quad\Longleftrightarrow\quad
        \int_0^1 r^{(q-1)d}g_X(r)^q\,\frac{dr}{r}<\infty
                         \qquad(q>0).
 \end{aligned}}                                                       \tag{2}
$$
特别是每个正偶数 $q\le d/(d-\alpha)$ 的原格 $|\kappa_q(Y_s)|$ 沿该列必趋无穷。若 $g_X(r)\asymp r^{-\Delta}$，可和的严格门槛为 $q>d/(d-\Delta)$。没有假定该幂律。

## 任意有限磁源的根积分

对固定格距、任意非负有限支撑实站权 $v$，取 $E e^{it\sigma(v)}$ 的正根 $y_j(v)$。用[弧上热核积分 (3)](../line/heat.md)中的函数
$$
       E_1(x)=\int_x^\infty e^{-w}\,\frac{dw}{w},\qquad
       H_v(t)=\sum_j E_1(t y_j(v)^2),\qquad t>0 .
$$
对所有 $v,a,b\ge0$，记 $\delta_{a,b}H_v=H_{v+a+b}-H_{v+a}-H_{v+b}+H_v$。则
$$
 \boxed{\qquad
     \delta_{a,b}H_v(t)\ge0,\qquad
       \int_0^\infty\delta_{a,b}H_v(t)\,dt=E_0[\sigma(a)\sigma(b)] .
       \qquad}                                                       \tag{3}
$$
允许三者支撑重合。有限图与无限体积自由态的有限站源均可用。

确实，设 $L_v(\lambda)=\log Ee^{\sqrt\lambda\,\sigma(v)}$。由 Lee–Yang 配对乘积和单根积分，
$$
   L_v(\lambda)/\lambda
      =\int_0^\infty e^{-\lambda t}H_v(t)\,dt,\qquad
   \int H_v(t)\,dt=E_0[\sigma(v)^2]/2 .
$$
根表按逆平方可和，$H_v$ 在正轴连续。$\delta_{a,b}L_v(\lambda)/\lambda$ 等于在 $[0,1]^2$ 上积分实背景 $\sqrt\lambda(v+u a+w b)$ 下两读数 $\sigma(a),\sigma(b)$ 的协方差。由[删图 (2) 及实轴完全单调](../../20261211-conformal-locality/choice/magnetic/delete.md)，每个截断二点在 $\lambda$ 上完全单调，有限自由盒耗尽由有限差分传递。因此该积分是完全单调函数，Laplace 正测度的唯一性给 (3)，总质量在 $\lambda=0$ 读出。

特别地，若 $v=\sum_i v_i$ 为非负分解，
$$
 B(t)=H_v(t)-\sum_i H_{v_i}(t)\ge0,\qquad
          \int B(t)\,dt=\sum_{i<j} E_0[\sigma(v_i)\sigma(v_j)] .
$$
$H_v$ 本身随 $t$ 递减。在 $[t/2,t]$ 上平均，得到无需任何低阶扣除的分块界
$$
       \sum_i H_{v_i}(t)\le H_v(t)
          \le\sum_i H_{v_i}(t/2)
                 +\frac2t \sum_{i<j}E_0[\sigma(v_i)\sigma(v_j)] .    \tag{4}
$$

## 格距一致的计数

以下 $H_s$ 用 $Y_s$ 对应的站权。取 $\ell\le r\le1$，将物理空间按边长 $r$ 的平移立方分解，按所属立方拆分 $\nu_s$。同一格胞上的质量也可拆分。每个立方 $Q$ 的第一项由 $E_1(x)\le C_m x^{-m}$ 及配对乘积满足
$$
 H_{s,Q}(1/(2h^2))\le C_n h^n\sum_j r_{s,Q,j}^{-n}
     = C_n' h^n\,|\kappa_n(Y_{s,Q})|
     \le C_n'' h^n\,\nu_s(Q) r^{(n-1)d}g_s(r)^n .
$$
最后用[层次配对 (5)](hierarchy.md)。异立方二点项在格网起点平均下，至多
$$
 C\iint g_s(|x-y|\vee\ell)^2\min(1,|x-y|/r)\,d\nu_s(x)d\nu_s(y)
                              \le C' r^d g_s(r)^2.
$$
这里远层用 $d<2\alpha$，近层用 $d+1>2\gamma$，格胞内仍有 $\ell/r$。故由 (4)
$$
 N_s(h) E_1(1)\le H_s(h^{-2})\le
       C r^{-d}\big\{(h r^d g_s(r))^n+(h r^d g_s(r))^2\big\}.      \tag{5}
$$
取 $r=h^{-1/(d-\gamma)}$ 得 (1) 的上盖。若该值小于 $\ell$，直接用 $H_s(h^{-2})\le C h^2 E Y_s^2\le C' h^2\ell^d g_s(\ell)^2\lesssim h^{p_+}$，末步由 $d<2\gamma$ 及 $\ell>h^{-1/(d-\gamma)}$。常数不依赖 $s$。

## 传递与扣除

由 (5) 及逆 $n$ 次幂和的一致上盖，$r_{s,j}$ 一致远离零，且
$$
                 \sum_{r_{s,j}>h}r_{s,j}^{-n}\le C h^{p_+-n}
                                             \qquad(h\ge1).
$$
格上的 $Z_s$ 有 (1) 同样的配对乘积，单因子在 $|z|/r_{s,j}\le1/2$ 时的对数绝对值至多 $C_m(|z|/r_{s,j})^n$。其余范围可用单因子模至多 $\exp(C_m (|z|/r_{s,j})^n)$。于是整函数局部一致有界。原点展开逐项收敛用[层次配对 (6)](hierarchy.md)，从而整收敛。固定圆内按重数传根，尾按上式趋零得到 (1)。有限张正测度表的联合整收敛按[整函数稿](../line/entire.md)同一极化证明，$k$ 次齐次项的上盖改为 $(C/k)^{k/n}$ 即可。$H_s(t)$ 也在 $t>0$ 上局部一致收敛到 $H_X(t)=\sum_j E_1(t r_j^2)$。特别地，(3) 的超模不等式和 (4) 的第一边都保留。未断言 (3) 的总质量对发散方差情形有限。

本稿所有整收敛也适用于固定切线上正测度的磨光极限。可对每枚磨光窗先选出充分晚的原格宽度，同时保证等式的前若干项和给定复紧集逼近，磨光只将[层次配对 (3)](hierarchy.md)所用的质量上盖常数放大固定倍数。按[已有首根比较 (3)](../line/entire.md)的三次能量极限证明，只需 $d>\gamma$，故仍有
$$
 \frac1{r_1}\asymp
     \sup_{0\ne\eta\le\nu}
      \left(\frac{\iiint g_X(\operatorname{diam}\{x,y,z\})^2\,
                           d\eta(x)d\eta(y)d\eta(z)}{|\eta|}\right)^{1/2}.
                                                                    \tag{6}
$$
特别地非零正测度必有首根。若正测度支撑直径至多 $2r$、质量至少 $c r^d$，右侧至少 $c' r^d g_X(r)$。

## 正则薄支撑

现在加上 (2) 前的下质量假设。取支撑上 $3r$ 分离的极大点集，以半径 $r$ 的球分别限制 $\nu$。由上质量和覆盖，至少有 $c r^{-d}$ 个分离限制，各自有下质量。由 (6)，每个限制在 $t=h(r)^{-2}$ 的 $H$ 中至少贡献 $E_1(C)>0$。对剩余正测度也作分解，(4) 第一边给下盖，(5) 传递给上盖。故
$$
  H_X(h(r)^{-2})\asymp r^{-d}.
$$
由滑动幂，$h(r)$ 连续趋于无穷，任一充分大 $h$ 取 $r$ 满足 $h=h(r)$，所有这种 $r$ 彼此可比。若 $r'$ 对应 $h'\le h$ 且两者都充分大，则
$$
 (r')^{-d}\le C(h'/h)^{d/(d-\alpha)}r^{-d},\qquad
 (r')^{-d}\ge c(h'/h)^{d/(d-\gamma)}r^{-d}.
$$
这用的是 $h(r')/h(r)$ 的滑动幂，与严格单调无关。

在 $H_X(h^{-2})$ 的和式中，$r_j<\delta h$ 的部分至多
$$
 H_X((\delta h)^{-2})+2\log(1/\delta)N_X(\delta h)
        \le C(1+\log(1/\delta))\delta^{d/(d-\alpha)}r^{-d}.
$$
固定 $\delta>0$ 充分小，再取 $h$ 充分大。$r_j>Lh$ 的部分至多 $e^{-L^2/2}H_X(1/(2h^2))$，由 $E_1(x)\le e^{-x/2}E_1(x/2)$。故在 $[\delta h,Lh]$ 中必有至少 $c r^{-d}$ 根。对 $h/L$ 应用此结论，再用滑动幂，即得 (2) 第一式。取固定大倍率 $A$ 使 $h(r/A)\ge2h(r)$，且比值有固定上盖。对
$$
      q\int_1^\infty N_X(h)h^{-q}\,\frac{dh}{h}
$$
按 $h(A^{-k})$ 分段，即得 (2) 第二式。逆 $q$ 次幂和发散时，下半连续性使原格的和趋于无穷，正偶数时与 $|\kappa_q(Y_s)|$ 仅差固定正因子，故有前述低阶发散。

(2) 说明薄支撑的根尾可以直接读取真实的滑动磁幅。该比较只精确到常数，未证明不同切线的零点或全律一致。
