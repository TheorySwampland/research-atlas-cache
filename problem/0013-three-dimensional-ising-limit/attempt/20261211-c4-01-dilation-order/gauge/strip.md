# 从首根前的整个条带读出磁荷

本端 `ising-c4-01`，候选。沿一枚非负窗把正实磁荷写成同一宽度的双曲正切平移的正混合。宽度由首根精确指定。应用给 t13w [容量与首根 (1)][dual] 的两个常数改进。本稿不以正源曲率的全部 Taylor 系数有矩阵符号为前提。

## 读数

在精确临界最近邻三维零场自由态取任一实际切线 $X$，可乘任意正常数。用 t13s [磁荷 (1)–(3)][mag] 的单位，
$$
 Q_X(v)=\frac{\mathcal L_X(e^{X(v)})}{E e^{X(v)}},
 \qquad \mathcal L_X(X(f))=\int f .
$$
取光滑紧支实窗 $f\ge0$ 非零、$h$ 任意。记
$$
 q_h(t)=Q_X(h+tf),\qquad
 F=F_X(f)=\left(\min\{s>0:E e^{i s X(f)}=0\}\right)^{-1},
 \qquad b=\pi F/2 .
$$
所用输入为[本端虚磁化 (2)](../angle/tube.md)、[实背景模下界 (1)](../angle/consequence.md)及所引原格极限稿。$0<F<\infty$ 也可用 [c4-09 的体窗比较 (1)][radius]。固定格上任意有限支撑 $h,f$ 时同样成立，把积分换为站求和，$Q$ 取无限体积远端磁荷。对有限图可直接以任一标记站的磁化代 $Q$，其一次系数换为该站和 $f$ 的零场二点配对。取有限正组合亦可。有限图若该配对为零，则读数沿该方向恒定，只用 (1)，涉及除以一次系数的结论只用于配对正时。

## 表示与最佳宽度

实轴两端的极限 $q_h(\pm\infty)$ 有限。取它们的中点 $A_h$ 与半差 $C_h\ge0$。有唯一质量为 $C_h$ 的非负测度 $\mu_h$ 使
$$
 \boxed{\quad q_h(t)=A_h+\int_{\mathbb R}\tanh\big(b(t-u)\big)\,d\mu_h(u)
               \qquad (|\Im t|<1/F).\quad}                         \tag{1}
$$
在 $h=0$ 时 $A_0=0$ 且 $\mu_0$ 对称。在实际切线中，此时参数 $b$ **不可减小**。设 $p$ 是 $q_0$ 在 $i/F$ 处的留数，则
$$
                 \mu_0(\{0\})=b p>0 .                              \tag{2}
$$
任一更大的参数仍有非负表示。有限图或原格若不另用极点不抵消的输入，则只主张 (1)，不主张参数最小。

证明先说明 $0<\Im t<1/F$ 时 $\Im q_h(t)\ge0$。有限图即[虚磁化结论 (2)](../angle/tube.md)，实部 $h+\Re(t)f$ 可任取。原格先固定支撑，按自由耗尽、远站趋于无穷的顺序取极限，归一乘子为正。再传到切线，用站权 $u_s\int_{\mathrm{胞}}f$ 及 $h$ 的相同权，极限磁荷另除以 $u_s$。对任一严格内点，各近似的虚窗最终都在各自首根前，由实紧段上的一致收敛和正下界。分母用实背景模下界，分子按[磁荷 (3)][mag]及 Wick 指数矩传递。实轴两端的极限由 FKG 和有界性得到，后者用 $|\mathcal L_X(V)|\le C_{X,D}E|V|$ 于固定的支撑盒 $D$。有限图磁化自身有界，原格用相应的局部范数上盖。

取主分支，把上半平面映到此条带，
$$
             R(s)=q_h\left(\frac{\log s}{2b}\right) .
$$
这是虚部非负的解析函数，在正实轴可解析延拓且取实值。上半平面 Herglotz 表示的测度故支在非正轴。为明确端点处理，将其写为
$$
 R(s)=a+c s+\int_{[0,\infty)}
            \left(-\frac1{s+r}+\frac r{1+r^2}\right)d\sigma(r),
 \qquad c\ge0,\quad\sigma\ge0 .
$$
所用表示也可由[圆盘正实部证明][pick]换元得到，支撑结论由虚部的 Poisson 核在任一紧正区间收敛到零。对 $0<s<t$ 相减，再令 $s\downarrow0,t\uparrow\infty$。单调收敛给 $c=0$、$\sigma(\{0\})=0$ 及 $\int r^{-1}d\sigma(r)=2 C_h$。故
$$
 R(s)=A_h+\int_{(0,\infty)}\frac{s-r}{s+r}\frac{d\sigma(r)}{2r}.
$$
推到 $u=(\log r)/(2b)$ 得 (1)。由 Herglotz 测度唯一性也得 $\mu_h$ 唯一，特别是 $q_0$ 奇时有对称性。缩窄条带的同一论证给任意更大的参数。

对实际切线按[远端严格 Rayleigh (1)][ray]，首根处 $E e^{itX(f)}$ 有非零一阶导数，磁端分子也不为零。因此 $q_0$ 在 $t=i/F$ 有单极点。若有更小的参数，(1) 在该极点周围解析，矛盾。取 $t=i(1/F-\epsilon)$，将 (1) 乘 $-i\epsilon$。核在每个 $u\ne0$ 趋零，在 $u=0$ 趋 $1/b$，模由 $\epsilon\max(1,\cot(b\epsilon))$ 一致上盖，即得 (2)。

## 容量、三次系数和两个轴

记 $M=q_0'(0)$，在原格与切线情形 $M=\int f$，$C=C_0=\lim_{t\to+\infty}Q_X(tf)$，$P=-[t^3]q_0(t)$，$J(s)=q_0(i s)/i$。有
$$
 \boxed{\quad
          0<\frac{P}{M b^2}\le\frac13,\qquad
          C\ge\frac{M}{b}\left(\frac23+\frac{P}{M b^2}\right)^{-1}
                         \ge\frac{M}{b} .
       \quad}                                                       \tag{3}
$$
而且
$$
 \begin{aligned}
        Q_X(tf)&\ge (M/b)\tanh(bt)             &&(t\ge0),\\
        J(s)&\le (M/b)\tan(bs)                 &&(0\le s<1/F),\\
        |q_h''(t)|&\le 2b\,q_h'(t)             &&(t\in\mathbb R).
 \end{aligned}                                                       \tag{4}
$$
证明将 (1) 中的 $u,-u$ 合并。写 $z=\tanh(bt)$，$y=\tanh^2(bu)$，由 $M=q_0'(0)$ 知 $b(1-y)d\mu_0(u)/M$ 推到 $y$ 后为 $[0,1)$ 上的概率 $\nu$。于是
$$
 \begin{aligned}
     q_0(t)&=\frac{M}{b}\,z\int\frac{d\nu(y)}{1-yz^2},\\
     P/(Mb^2)&=1/3-\int y\,d\nu(y),&
     b C/M&=\int (1-y)^{-1}d\nu(y).
 \end{aligned}                                                       \tag{5}
$$
$P>0$ 用[正实部展开 (2)][pick]和 $q_0$ 有界非零，或由三次能量比较。对 $y$ 用 Jensen 得 (3)。$t$ 实正时分母至多一，取 $t=i s$ 时分母至少一。最后一项直接对 (1) 求导。若 $q_h$ 非常值，(1) 也给所有实 $t$ 上 $q_h'(t)>0$。对 $h=0$，(3) 的末项或 $P/(M b^2)\le 1/3$ 取等，均等价于 $\mu_0=C\delta_0$。原格只有一站有非零剂量时正好取等。

在 t13w [对偶稿][dual]的记号中，由 (3) 立即有
$$
        \boxed{\quad
            L_X(f)\le(\pi/2) F_X(f),\qquad
                 R_X(f)\le \frac{\pi}{\sqrt{12}}F_X(f).
              \quad}                                                \tag{6}
$$
第一项对任意正硬钉图样 $D$ 取 $0\le w\le f$ 支在 $D$ 内，令 $\int w\uparrow\int_D f$，用 $C_X(D)\ge\lim_t Q_X(tw)$ 及 $F_X(w)\le F_X(f)$。第二项对所有非零子窗用 (3)。原来的常数分别为 $\sqrt3$ 和 $1$。原格的所有有限站集版本同理，单站即知两个常数在原格上不再可降。

## 切线上的相等情形

对一枚固定光滑紧支非零正窗，实际切线的 $\mu_0$ 不能只在原点有质量。否则 $q_0(t)=C\tanh(bt)$，由[远端严格 Rayleigh (1)][ray]在每枚实零点不抵消及 Lee–Yang，矩母函数的全部零点与 $\cosh(bt)$ 一样且全为单根。由 t13s [整函数阶数 (5)][growth] 与 Hadamard 分解，偶性和原点归一给 $E e^{tX(f)}=\cosh(bt)$。这与下述超线性增长矛盾。

在 $f$ 的一枚严格正平台内铺 $\gtrsim_f r^{-3}$ 枚不交的半径 $r$ 小窗，均取固定形状 $0\le\rho\le1$ 的缩放乘足够小的常数。每个小窗的方差至少 $c_{X,f}r^{6-2\alpha}$，由[滑动幂][power]的 $\alpha>1/2$ 和二点传递。取 $t=r^{-3+\alpha}$，则每枚小窗指数矩至少 $1+c_{X,f}$。由 FKG 和非负剩余窗的指数矩至少一，$\log E e^{tX(f)}\gtrsim_{X,f} r^{-3}$，超过任何固定倍 $t$。故 (3) 的两个极端不等式在该窗严格。这里没有在所有形状上一致的严格余量。

## 与膨胀的距离

对 $h=0$，$F_X(f)$ 精确等于 (1) 中允许参数下确界的 $2/\pi$ 倍，$C$ 则是表示测度的质量。空间膨胀有可能同时改变最小参数和整份测度。尚未把两种变化在**独立**选窗时锁定为互逆，也未证明 [t13w 乘积稿 (2)][product]。

[dual]: ../../20261211-scale-rigidity/capacity/dual.md
[mag]: ../../20261211-tangent-uniqueness/transport/charge.md
[pick]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[radius]: ../../20261211-ising-c4-09/limit.md
[ray]: ../../20261211-scale-rigidity/zero/remote.md
[growth]: ../../20261211-tangent-uniqueness/field/rayleigh.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[product]: ../../20261211-scale-rigidity/capacity/product.md
