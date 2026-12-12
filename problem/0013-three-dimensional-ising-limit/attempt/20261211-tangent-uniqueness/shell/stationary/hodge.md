# 二次位置首态的转动余项在联合型中消失

沿用[混合分割 (1)–(5)](pair.md)全部候选输入及记号，另用[位置乘法 (3)][axis]、[首态换元 (5)][transport]、[梯度换元 (1)、(3)][rank]、[标记正交分解 (1)][projection]和[单磁窗 (1)](probe.md)。工作在任一实际磁切线上，不假设首态是正高度磁点，也不要求首态平移平均已被识别为某个场。以下为待交叉复核的条件证明。

## 结论

令 $S$ 是中心在原点、边长一的方片，$f$ 为支于 $S$、$|f|\le1$ 的任意实面权。记
$$
  U_f=\frac{\int f(x)v_{r,x}\,d^2x}{a_r(1)},\qquad
  R_f(y)=\frac{\int f(x)(y-x)D_yv_{r,x}\,d^2x}{a_r(1)}.
$$
$a_r(s)=\langle v_r,h_s\rangle$ 为文前约定的尺度 $s$ 归一正磁窗重叠。写 $d=|y-z|$，$\langle\!\langle G\rangle\!\rangle=E\iint G M_y M_z$。则对任意 $0<\sigma<2-2\beta$，
$$
  \boxed{\begin{aligned}
      H(r)&:=\sup_{X,f}\mathfrak h(R_f)\le C_\sigma r^\sigma ,\\
      \mathfrak h(R_f)
          &=\sum_{i=1}^2\|J_i U_f-A U_{x_i f}\|_2^2
                       +\tfrac12\langle\!\langle d^2|c_f|^2\rangle\!\rangle .
  \end{aligned}}                                                     \tag{1}
$$
$X$ 遍及实际切线，$0<r\le1$。$\beta<3/4$ 为磁滑动幂上端。第二行两项各趋零，分别为梯度投影和反对称分量的联合型值。

第二行由[混合分割 (1)](pair.md)、[推进 (2)][boost]及正交分解，$J_i$ 是自伴的 Lorentz 推进。$\delta R_f$ 的分量为 $\int f(x)\tau_x J_i v_r\,d^2x/a_r(1)$。同样结论适用于固定紧支有界面权，常数依赖上确界及支撑上界，按有限个单位片切分即可。对固定非负非零 $f$，由[短时间 (7)](short.md)也可按平移平均的二次范数归一。这里仍未证明 $J_i v_r=r\partial_i v_r$ 对某个固定正半径成立。

## 在远处截取二次权

记 $s_y=|y|$，$m=\min(s_y,s_z)$。固定 $0<\epsilon<1$，以下允许记 $C_* r^{1-\epsilon}$ 表示有限组几何参数固定后的一致误差，$C_*$ 可依赖这组参数和 $\epsilon$。不带星号的 $C$ 与片数、截断和尺度无关，除非另有注明。$H(r)$ 对固定 $r$ 有限，且在离零的紧段一致有界，由[混合分割的记号段](pair.md)。

令 $D_0$ 足够大固定。给定 $L\ge D_0$，考虑任意有限维向量值位置函数 $\Psi=(\psi_j)$，各分量满足[混合分割 (2)](pair.md)的乘子条件，并且
$$
      \Psi(y)=0\ \text{若 }s_y<L/2,\qquad
      |\Psi(y)|\le C_0/s_y,\qquad
      T(y,z)=s_y^2s_z^2|\Psi(y)-\Psi(z)|^2 .
$$
$C_0$ 取统一固定上盖。误差常数 $C_*$ 允许依赖 $\Psi$ 及 $L$，主项常数只允许依赖 $C_0$ 和模型。则
$$
 \boxed{\quad
    \sum_j\|\delta(\psi_j W_f)\|_2^2
       +\langle\!\langle\mathbf1_{m\ge L/4} T |c_f|^2\rangle\!\rangle
                         \le C L^{-2} H(r)+C_* r^{1-\epsilon}.\quad} \tag{2}
$$

证明要保留 $C_{f,y}C_{f,z}$ 的符号。将[混合分割 (2)](pair.md)对各 $j$ 求和。写
$$
    C_{f,y}=s_y^2 c_f-2\sum_{i=1}^2 y_i c_{x_i f}+c_{q f},
                  \qquad q(x)=r^2+|x|^2 .
$$
记 $G=|c_f|^2+\sum_i |c_{x_i f}|^2+|c_{q f}|^2$，其中 $\|q f\|_\infty\le2$。在 $m\ge L/4$ 上，分别除以 $s_y^2,s_z^2$，再对乘积作二次不等式，得
$$
       |\Psi(y)-\Psi(z)|^2 C_{f,y}C_{f,z}
                          \ge \tfrac12 T |c_f|^2-C L^{-2} T G .
$$
若 $m<L/4$ 且差不为零，设 $s_y\ge L/2$，则 $d\ge s_y/2$，$s_z<s_y/2$。把乘积的主项 $s_y^2 s_z^2 c_f^2$ 留出支付两个交项。具体当 $s_z\ge1$ 时，除根号主项外的两误差受 $C s_y\sqrt G,C s_z\sqrt G$ 控制，二次不等式给 $C_{f,y} C_{f,z}\ge -C s_y^2 G$。当 $s_z<1$，直接取绝对值仍有该下盖。于是
$$
       |\Psi(y)-\Psi(z)|^2 C_{f,y}C_{f,z}
                    \ge -C G\ge-C' L^{-2}d^2 G.
$$
该部分积分由[混合分割 (1)](pair.md)支付。第一部分的 $\mathbf1_{m\ge L/4} T G$ 用同一组 $\Psi$ 对全部 $f$ 的加权平方上确界支付。该上确界有限，因 $T\le C_*d^2$，故可取 $D_0$ 足够大将它吸收到左边。先得加权平方上盖，代回原式再得散度上盖，证 (2)。

## 远处的散度

取任意固定有限光滑位置平方分割 $\sum_j\chi_j^2=1$，每个分量在大圆外恒定。对满足 $\operatorname{supp}\chi_j\subset\{s_y\ge L/2\}$ 的任意一组选中项 $j\in I$，
$$
           \sum_{j\in I}\|\delta(\chi_j R_f)\|_2^2
                               \le C L^{-2}H(r)+C_*r^{1-\epsilon}.
                                                                    \tag{3}
$$
这里和后面有限分割的常数只出现在 $C_*$ 中。本式中取 $\Psi=(\chi_j(y)y_i/s_y^2)_{j\in I,\,i=1,2}$，在原点附近取零。每一分量在大圆外为 Kelvin 反演坐标的常数倍，满足 (2)。只须控制
$$
     R_f-\frac{y}{s_y^2}W_f
         =\left(2\frac{y y^{T}}{s_y^2}-\mathrm{Id}\right)
                    (b_{x_i f})_{i=1,2}-\frac{y}{s_y^2}b_{qf}
                  \qquad (s_y\ge L/2).
$$

为此令
$$
         B_I=\sup_{X,\,|g|\le1}\sum_{j\in I}\mathfrak h(\chi_j b_g)
$$
仍限于支在 $S$ 的 $g$。固定 $r$ 时上确界有限，因为 $b_g=D U_g$，且 $\|A v_x\|\le C/r$。由[混合分割 (5)](pair.md)同一互测，
$$
      \sum_{j\in I}\|\chi_j b_g\|^2
        \le C r/L^2,\qquad
      \sum_{j\in I}\|\chi_j R_g\|^2\le C r .
$$
第一式在所用位置以 $\rho_x\gtrsim L^2$ 取下盖，先以 $|g|$ 支配。又
$$
       \chi_j b_g
        =\frac{y}{s_y^2}\cdot\chi_j R_g+
                       \sum_i\frac{y_i}{s_y^2}\chi_j b_{x_i g}.
$$
把 $y_i/s_y^2$ 平滑延至全平面，上确界 $O(L^{-1})$，斜率 $O(L^{-2})$。对每项用[位置乘法 (3)][axis]，
$$
 B_I\le C L^{-2}(H(r)+B_I)+C_* r^{1-\epsilon},
$$
其中 $\sum_{j\in I}\mathfrak h(\chi_j R_g)\le H(r)+C_*r^{1-\epsilon}$ 用[混合分割 (3)](pair.md)。吸收 $B_I$。同样将 $yy^T/s_y^2$ 延至全平面，上确界 $O(1)$、斜率 $O(L^{-1})$。于是上面的差乘 $\chi_j$ 后，联合型之和至多 $C L^{-2}H(r)+C_*r^{1-\epsilon}$。因 $\|\delta V\|^2\le\mathfrak h(V)$，结合 (2) 得 (3)。

## 两点中较近的一端

记 $\Pi(y,z)=\sum_j|\chi_j(y)-\chi_j(z)|^2$。对 $L\ge D_0$ 有
$$
 \boxed{\qquad
    \left\langle\!\!\left\langle
        \mathbf1_{\{L\le m<2L\}}\big(d^2+m^2\Pi\big)c_f^2
                  \right\rangle\!\!\right\rangle
                           \le C L^{-2}H(r)+C_* r^{1-\epsilon}.
       \qquad}                                                       \tag{4}
$$
若在 $s_y\ge L$ 处整组 $\chi$ 是同一常向量，则亦可把此式的指标换成 $m\ge L$。

证明。选光滑径向 $0\le\zeta\le1$，在 $L\le s_y\le 2L$ 为一，支于 $L/2\le s_y\le4L$。取 (2) 的向量函数
$$
           \Psi(y)=\left(\frac{\zeta(y)y}{s_y^2},
                         \frac{\zeta(y)}L,\,
                         \left(\frac{\zeta(y)\chi_j(y)}L\right)_j\right).
$$
其模至多 $C/s_y$，因为 $\sum\chi_j^2=1$。在 $L\le s_y=m<2L$，令 $t=\zeta(z)$。不计末组分量时，
$$
         T\ge |z-t y|^2+\frac{s_y^2s_z^2}{L^2}(1-t)^2\ge d^2/2 .
$$
第一项由反演坐标算出。末组贡献为 $s_y^2s_z^2 L^{-2}[(1-t)^2+t\Pi]$，故 $t\ge1/2$ 时直接控制 $m^2\Pi$，$t<1/2$ 时用 $\Pi\le4$。交换位置即得 (4)。对于最外档，取在 $s_y\ge L$ 恒一的 $\zeta$，在 $s_y<L/2$ 为零，只用 $\Psi=\zeta y/s_y^2$。$m\ge L$ 则 $T=d^2$、$\Pi=0$，仍由 (2) 即得。

实际要用的反对称量为
$$
        \mathrm d(\chi_j R_f)
           =(\chi_j(y)y-\chi_j(z)z)c_f
                            -(\chi_j(y)-\chi_j(z))(c_{x_i f})_{i=1,2}.
$$
所以
$$
             \sum_j|\mathrm d(\chi_j R_f)|^2
        \le C\big(d^2+m^2\Pi\big)c_f^2+C\Pi\sum_i c_{x_i f}^2 .      \tag{5}
$$
把位置差先写在较远端的系数上，余下的位置因子就只需较近半径。故在 (4) 的任一档，(5) 的积分同样有该上盖。若 $\Pi\le C\min(1,d^2)$，则在 $m<D_0$ 上该积分至多 $C H(r)$，只须[混合分割 (1)](pair.md)。

## 单位片的细分

固定充分大的二幂 $N$，$l=N^{-1}$。所有以下操作先在这个固定网格上进行。将 $S$ 分为 $N^2$ 枚边长 $l$ 的方片，中心 $o_i$，$f_i$ 为相应限制，写 $R_i=R_{f_i}$，$R_f=\sum_i R_i$。在位置变量上另取有限光滑平方分割 $\chi_j$。除一枚外每枚支在直径 $C l$ 的小片，例外的一枚支在 $|y|\ge 3$，在 $|y|\ge 4$ 恒一，全部分量满足
$$
             \sum_j|\chi_j(y)-\chi_j(z)|^2\le C\min(1,d^2/l^2).
$$
例如在网格上用固定形状平滑非负上盖除以平方和根号，外圈再与一个径向角度函数的余弦相乘，另加该角的正弦作最外分量。径向角度在半径三以前为零，半径四以外为 $\pi/2$。网格重叠度一致有界。

对每个 $i$ 改用 $l$ 为长度单位、$o_i$ 为中心，$f_i$ 拉回成为支于 $S$ 的函数，仍以上确界一为界。$r\le l$ 时，[首态换元 (5)][transport]及[单磁窗 (1)](probe.md)给缩放后的平移平均在原场里还乘
$$
                  b_l=l^2\frac{a_r(l)}{a_r(1)}\le C l^{2-\beta}.
$$
(3)、(4)、(5) 中涉及的散度平方和反对称平方，在原场里都只多乘 $b_l^2$，新半径为 $r/l$。核对量纲如下。在两场取对应的正磁参考，由[梯度换元 (1)、(3)][rank]，相对梯度不变，$M$ 拉回后为新测度乘 $l^{-1}$。$c$ 是三点截断除以两份参考协方差，故也不变，先在正高度预测上换元，再用 $A$ 图逼近在离对角的每个紧集传递。$R$ 的位置差带 $l$，故散度由配对抵去 $l^{-1}$，反对称平方由双标记质量抵去 $l^2$。若原先参考窗不同，$b$ 除以正梯度比，$M$ 乘该比的平方，$c$ 除以两端的比值乘积，所有这些量不变。用 [混合分割 (1)](pair.md) 和[正交分解 (1)][projection]即可按这两份平方计算所需型值。每枚缩放的 $\chi$ 仍是允许的固定分割，且满足 $\Pi\le C\min(1,d^2)$，常数与 $i,N$ 一致。

### 散度的求和

固定一枚位置分量 $\chi_j$。除最外分量外，按其小片中心至各 $o_i$ 的距离除以 $l$ 分组。小于某个足够大的固定 $L_0\ge D_0$ 为一组，其余按 $[L,2L)$ 的二幂档分组。最外分量把所有 $i$ 放在一组，取 $L=N$。因此对于给定的 $j$，一共至多 $C(1+\log N)$ 组。首组至多 $C$ 个 $i$，每个其余组至多 $C L^2$ 个 $i$。对最外组亦成立。对任一 $i$，在其长度单位中，属于档 $L$ 的 $\chi_j$ 支撑都在半径 $L/2$ 之外，因 $L_0$ 可大于固定小片直径的两倍。

对每个 $j$ 先在组间作 Cauchy，再在组内作 Cauchy。换求和次序，对固定 $i,L$ 把该档的全部 $j$ 一起用 (3)，每档付
$$
          C L^2 b_l^2\big(C L^{-2}H(r/l)+C_N (r/l)^{1-\epsilon}\big).
$$
首组用[混合分割 (3)](pair.md)和 $H(r/l)$ 即可。这里与下文 $C_N$ 可随固定 $N$、$\epsilon$ 增大，但不依赖切线、$f$ 或 $r$。几何只有有限种。把组数和 $N^2$ 个中心计入，得
$$
      \sum_j\|\delta(\chi_j R_f)\|_2^2
          \le C (1+\log N)^2 N^2 l^{4-2\beta} H(r/l)
                                          +C_N r^{1-\epsilon}.       \tag{6}
$$

### 反对称部分的求和

这里固定的是两个标记位置 $y,z$。对每个 $i$ 令
$$
             m_i=\min(|y-o_i|,|z-o_i|)/l .
$$
按 $m_i<L_0$、$L\le m_i<2L$、$m_i\ge L_{\max}$ 分组。$L_{\max}$ 取 $16N$，$L_0$ 取固定二幂。每一组的个数上盖与散度情形相同，因为计数区域至多是两个圆盘的并。最外组的 $C L_{\max}^2$ 上盖显然成立。把所有 $j$ 当作向量坐标，在固定 $y,z$ 作同样两次 Cauchy，再积分。对每个 $i,L$ 用其长度单位里的 (4)、(5)，最外档两点都离开原半径四的圆，故用 (4) 的最外版本。首档用 (5) 后的局部上盖。因而
$$
    \sum_j\langle\!\langle|\mathrm d(\chi_j R_f)|^2\rangle\!\rangle
          \le C (1+\log N)^2 N^2 l^{4-2\beta}H(r/l)
                                          +C_N r^{1-\epsilon}.       \tag{7}
$$
本步在双标记积分内部按位置计数，不把 $c_{f_i}$ 当作非负。若一开始就按全部 $N^2$ 个中心对每一对位置作 Cauchy，不能得到 (7)。

## 递推

将 (6)、(7) 相加，用闭型的正交分解和[混合分割 (3)](pair.md)，取全部 $X,f$ 的上确界得
$$
    H(r)\le C(1+\log N)^2 N^{-2(1-\beta)} H(Nr)
                            + C_N r^{1-\epsilon}\qquad(0<r\le1/N). \tag{8}
$$
给定 $0<\sigma<2-2\beta$，取 $\epsilon>0$ 使 $1-\epsilon>\sigma$，再取 $N$ 足够大使首系数乘 $N^\sigma$ 至多二分之一。除以 $r^\sigma$ 迭代，$[1/N,1]$ 上的一致有界性给 (1)。这里 $2-2\beta>1/2$，所得正幂不需要首态的精确磁归一。

[axis]: ../../harnack/rotation/axis.md
[transport]: ../../harnack/rotation/transport.md
[rank]: ../../../20261211-ising-c4-05/energy/rank.md
[projection]: ../../harnack/rotation/projection.md
[boost]: ../ground/boost.md
