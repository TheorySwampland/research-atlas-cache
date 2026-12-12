# 不预设尺度律的轨道积分与两端修正

固定任意实际切线 $X$，轴向单位距离二点为一。写 $K_X(r)=E[X(0)X(re_1)]$，$g_X(r)=\sqrt{K_X(r)}$，$\mathcal C_X(r)=r^3 K_X(r)$。$H$ 是平移与正交不变、翻号偶、消去常数的相容外响应。取

$$
 \begin{aligned}
 X_{[r]}(x)&=X(rx)/g_X(r),&
 H_{[r]}(F)&=r^{-3}H(F(X_{[r]})),\\
 h_{X,H}(v)&=H(X(0)X(v)),&
 q_X&=\widehat K_X,\qquad
 j_X(v)=-\mathcal F^{-1}(1/q_X)(v)\quad(v\ne0).
 \end{aligned}
$$

单一实正自变量指径向值。沿用 t13s [双侧滑动](../../20261211-tangent-uniqueness/rigidity/upper.md)、[径向谱 (5)](../../20261211-tangent-uniqueness/rigidity/inverse.md)、[逆核符号与导数](../../20261211-tangent-uniqueness/rigidity/walk.md)，t13t [局部平移 (1)](../../20261211-conformal-locality/local/translation.md) 及本端[报告估计](../information/input.md)、[单腿稿](../information/residual.md)、[梯度比较 (1)](../audit/curvature.md) 的候选输入。特别有共同常数和 $3/2<p_-\le p_+<2$ 使

$$
  c(b/a)^{p_-}\le \mathcal C_X(b)/\mathcal C_X(a)
             \le C(b/a)^{p_+}\quad (0<a\le b),\qquad
  q_X(k)\asymp \mathcal C_X(1/|k|).
                                                               \tag{1}
$$

选 $0<\eta<\min(p_--1,3-p_+)$。对读 $B_w$ 的积分函数作上确界，设

$$
 m_H(w)=w^{-3}\sup_{E|F|\le1}|H(F)|,\qquad
 A_H(r)=\sup_{w>0} e^{-\eta|\log(w/r)|}m_H(w)<\infty .
$$

按平移不变性可取任意球心。$A_{H_{[r]}}(1)=A_H(r)$，且两点的 $A_H$ 至多相差 $e^{\eta|\log(r/r')|}$ 倍。t13w [周期逼近 (1)](../../20261211-scale-rigidity/mirror/cycle.md) 的外响应有一致有界的 $A_H$。[遍历对偶 (2)](../../20261211-scale-rigidity/mirror/dual.md) 的外响应在每个固定尺度也有有限 $A_H$，不保证全轨道有界。下文取 $\eta$ 固定，允许常数依赖它。

## 结论

照[副本](replica.md)与[对数系数](trace.md)定义

$$
 \mathcal T^{X,H}_t(s)=
     -\frac12\int \frac{s\widehat V_t(k)}{1+s\widehat B_t(k)}\,dk_*,
 \qquad B_t=E C_t,\quad V_t=H C_t ,
$$

$C_t$ 是真报告 $W+\sqrt t X$ 下的后验协方差，$dk_*=(2\pi)^{-3}dk$。对 $t,s>0$ 任选 $a_t,a_s$ 使 $t\mathcal C_X(a_t)=s\mathcal C_X(a_s)=1$，只需存在性。令

$$
 \begin{split}
 Y(r)&=(X_{[r]},H_{[r]}),\\
 \mathfrak a(X,H)&=2\pi j_X(1) h_{X,H}(1).
 \end{split}
$$

有两个只依赖单位尺度上整份场与外响应的线性读数 $U(X,H),L(X,H)$，线性指对 $H$ 而言，满足 $|U|+|L|\le C A_H(1)$。存在共同 $\delta>0$，使 $s/t$ 充分大时

$$
 \boxed{\begin{aligned}
 \mathcal T^{X,H}_t(s)
   &= \int_{a_s}^{a_t}\mathfrak a(Y(r))\,\frac{dr}{r}
      +U(Y(a_s))+L(Y(a_t))\\
   &\hspace{12mm}+O\big((s/t)^{-\delta} A_H(a_t)\big).
 \end{aligned}}                                                     \tag{2}
$$

这里 $j_X(1)$ 在所有切线上有共同的严格正下界和有限上界。故若 $A_H$ 有界，主项是沿**同一条真实尺度轨道**的带号积分，两端均只付常数。在 $a_s=r_0 e^{-n}$、$a_t=r_0$ 时，$s/t$ 的对数可比于 $n$。即使只知 $A_H$ 在两个端点有上界，误差结论仍适用。没有对任意小幂增长的整条轨道声称两端修正均为 $o(n)$。

若 $X$ 有维数 $\Delta$ 且 $H$ 恰三次，$p=3-2\Delta$，则 $j_X(1)=1/(I_p k_p)$，$a_t=t^{-1/p}$。此时 (2) 还原[对数系数 (1)](trace.md)，并把余项改成幂次小量。

## 预备估计

省去 $X,H$ 下标，取 $t=1$，写 $A=A_H(1)$、$b=\widehat B_1$、$V=V_1$、$D=D_1$。$D$ 表 $H$ 作用于真后验均值的位移乘积。上一稿的定义不需要齐次性，局部极限和
$V=h-D$ 仍成立，因[后验核 (3)–(4)](../information/kernel.md) 中的任意负幂足以支付半宽 $R$ 大盒的 $O(A R^{3+\eta})$ 费用。无穷远 $|V(v)|\le C_N A(1+|v|)^{-N}$。此处 $V(0)=-D(0)$，可以不为零。

对任意多重指标 $\alpha$，$r=|v|>0$ 有

$$
            |\partial^\alpha h(v)|
               \le C_\alpha A_H(r)\mathcal C(r) r^{-|\alpha|}.
                                                               \tag{3}
$$

先用 $r$ 换单位。在两个分开磁点的固定小球中以球壳条件均值作有界代表，用单臂界与开壳分隔，见[点对分离](../separate.md)。两磁点的联合配对可以使用各自的代表，因为给定相应壳后内部与其余记录条件独立。外代表放在固定大球外，振幅 $O(A_H(r))$。把第二枚磁点和它的小球一起平移，在两端之间留四倍缓冲，按[局部平移 (1)](../../20261211-conformal-locality/local/translation.md) 即得任意固定阶导数界。换回单位得到 (3)。由 (1) 和 $\eta<p_--1$，$h$ 可在零点连续取零，磁二点的光滑测试没有对角附加项，按[线性稿](../information/linear.md)的 Wick 截断即得。

取固定光滑紧支偶截断 $\chi$，零点附近恒一。则

$$
 \begin{aligned}
 |\widehat{\chi h}(k)|
   &\le C A\, |k|^{-3+\eta}\,\mathcal C(1/|k|)
                                           &&(|k|\ge1),\\
 \int (1+|k|)^d|\widehat V(k)-\widehat{\chi h}(k)|\,dk
   &\le C_d A                              &&(0\le d<2),\\
 |D(v)-D(0)|&\le C A|v|^2                  &&(|v|\le1).
 \end{aligned} \tag{4}
$$

第一行把物理坐标分成半径 $r\lesssim1$ 的二幂环带。由 (3) 每带的上盖为 $C_N A r^{3-\eta}\mathcal C(r)(1+r|k|)^{-N}$，两侧用 (1) 求和。后两行沿用[高频余项 (5)](trace.md) 的两侧 $H^1$ 乘积证明，有三处调整。

* 半径 $R\ge1$ 的费用换成 $O(A R^{3+\eta})$。局部化误差仍有任意负幂，故每个固定截断 $\phi(\cdot/R)$ 下的 $D$ 有 $[2]$ 范数至多 $C A (1+R)^m$。
* 在卷积 $J*h$ 中，$J=\chi K$ 有可积的一阶导数，用 (1) 与[径向谱稿](../../20261211-tangent-uniqueness/rigidity/inverse.md) 的 $r|K'(r)|\lesssim K(r)$。$\chi h$ 由 (4) 首行有有限 $[1]$ 范数。扩大 $h$ 的截断到半径 $O(R)$，新增的各环带由 (3) 有至多多项式的 $[1]$ 范数。故同样有局部 $[2]$ 界。$[d]$ 指积分 $\int(1+|k|)^d |\widehat f(k)|dk$。
* 零点处使用偶性及局部 $[2]$ 界，保留常数 $D(0)$。在无穷远沿用 $V$ 的任意幂衰减和频率分割，即得第二行。

普通平均核满足

$$
   b(k)\gtrsim\min(1,q(k)),\qquad 0\le b(k)\le q(k),\qquad
                   \|q-b\|_{1}\le C .                              \tag{5}
$$

按[普通平均核 (2)](trace.md)的证明，$B_1\ge K-C$ 在零点附近，$B_1\ge0$ 且有任意幂远尾，均用统一常数。故所有切线均有 $b(k)\gtrsim1$ 于 $|k|\le\rho$，某个共同 $\rho>0$。其余高频取 $r=\rho/|k|$、$u=1/\mathcal C_X(r)$，对 $|k|$ 充分大有 $u\ge1$。由增加观测精度的平均方差单调性及换单位，

$$
   b(k)\ge\widehat B^X_u(k)
      =\mathcal C_X(r)\widehat B^{X_{[r]}}_1(rk)
                    \gtrsim\mathcal C_X(1/|k|).
$$

剩余有界频带取同一充分小的 $r$ 即可。上界和积分同前。由 (3)–(5)，[副本稿](replica.md) 的有限维计算、$h$ 的有限盒迹和 $V$ 的迹类逼近都适用。全程按该稿的次序取极限。

## 两个逆核

记 $j_s$ 为 $\mathcal F^{-1}(s^2 q/(1+s q))$。在 $v\ne0$，$r=|v|$，

$$
 \begin{aligned}
               j(v)&\asymp r^{-3}/\mathcal C(r),\\
           0\le j_s(v)&\le C r^{-3}
               \min\{s^2\mathcal C(r),\ \mathcal C(r)^{-1}\},\\
         |j_s(v)-j(v)|&\le C s^{-1}r^{-3}\mathcal C(r)^{-2},
                       \qquad \int j_s(v)dv=s .
 \end{aligned} \tag{6}
$$

为核验，$q$ 是 $|k|^2$ 的 Stieltjes 函数，有
$|\partial^\alpha q(k)|\le C_\alpha |k|^{-|\alpha|}q(k)$，可对正谱积分逐项微分。由 t13s [游走稿的符号段](../../20261211-tangent-uniqueness/rigidity/walk.md)，$(q+s^{-1})^{-1}$ 及 $1/q$ 的逆变换在穿孔空间均严格负。$j_s$ 也可用 $-(q+s^{-1})^{-1}$ 作乘子，它与定义的差为常数。对 $j$ 的统一正下界，可用同稿的归一子列论证，先换到 $r=1$ 的切线单位，若无下盖，抽取切线紧集的聚点。下面的环带控制使 $j_X(1)$ 随切线二点收敛而连续，在极限仍严格正，矛盾。

具体地，对 $j_s$ 的两个乘子和 $j_s-j$ 的乘子
$s^{-1}/(q(q+s^{-1}))$，分别用振幅 $s^2 q,\,1/q,\,s^{-1}/q^2$。任意 $N$ 阶导数的上盖只多乘 $C_N |k|^{-N}$。在频率 $|k|\asymp R$ 一带分部积分，得 $C_N R^3(1+rR)^{-N}$ 乘该振幅于 $R$ 的值。由 (1)，在 $R=1/r$ 两侧可和，给 (6) 的点态界。$j_s$ 因而可积，且作为函数的 Fourier 变换确实是定义乘子。两者之差只能是多项式，而双方在高频都趋零。取零频得质量 $s$。按同一证明对 $j$ 有精确换算
$j_{X_{[r]}}(1)=r^3\mathcal C_X(r)j_X(r)$。

## 去掉高频主项后的两端极限

继续取 $t=1$，$s$ 充分大时有 $a_s<1$。先把 $\mathcal T_1(s)$ 的分母中 $b$ 换为 $q$。原值减去换后值为

$$
  L_0(X,H)+O(A s^{-\delta}),\qquad
  L_0(X,H)=-\frac12\int \widehat V(k)
                       \left(\frac1{b(k)}-\frac1{q(k)}\right)dk_* .
                                                               \tag{7}
$$

确实，差乘子与其极限的偏差至多
$C_\delta s^{-\delta}(1+|k|)^{p_+\delta}(1/b-1/q)$，取 $0<\delta<1$。选 $\delta$ 使 $p_+(1+\delta)<2$ 且 $p_+(1+\delta)+\eta<3$。对 (4) 第二行的余项直接用 $1/b$ 上盖。对首项的高频用 $(q-b)/(b q)$，所需积分由
$C A\int_{|k|\ge1}|k|^{-3+\eta+p_+(1+\delta)}(q-b)\,dk$
支付。低频由 $1/b$ 有界处理，故 (7) 成立。

换成 $q$ 后由 (6) 得

$$
    \frac12\int j_s(v)(V(v)-V(0))\,dv .
$$

这一步保留了所有符号，也允许 $V(0)\ne0$。定义

$$
 \begin{aligned}
   U(X,H)&=\frac12\int
          \left(j_1(v)-{\bf1}_{\{|v|>1\}}j(v)\right)h(v)\,dv,\\
   L(X,H)&=L_0(X,H)+\frac12\int j(v) F(v)\,dv,\\
   F(v)&=V(v)-V(0)-{\bf1}_{\{|v|<1\}}h(v).
 \end{aligned} \tag{8}
$$

$U$ 的积分在零处用 $j_1(v)\lesssim r^{-3}\mathcal C(r)$，在无穷远用 $|j_1-j|\lesssim r^{-3}\mathcal C(r)^{-2}$。由 $|h(v)|\lesssim A\mathcal C(r)\max(r^\eta,r^{-\eta})$，两端可积。$L$ 中 $|F(v)|\le C A\min(r^2,1)$，故 (6) 及 $p_+<2$ 保证积分可积。两项至多 $CA$。

在 $\frac12\int j_s(v) F(v)dv$ 中将 $j_s$ 换为 $j$，误差为 $O(A s^{-\delta})$。由 (6) 的后两行及第一行，差上盖可取 $C s^{-\delta}r^{-3}\mathcal C(r)^{-1-\delta}$，在零处仍由 $p_+(1+\delta)<2$ 支付。另有精确换算

$$
      \frac12\int(j_s-{\bf1}_{\{|v|>a_s\}}j)h\,dv
                      = U(Y(a_s)).
$$

事实上 $a_s^3\mathcal C(a_s)j_s(a_s v)=j^{X_{[a_s]}}_1(v)$，且 $h_{Y(a_s)}(v)=h(a_s v)/\mathcal C(a_s)$。把两部分合并，剩下的项是
$\frac12\int_{a_s<|v|<1} j(v)h(v)\,dv$。按球坐标正好给 (2) 的轨道积分。

最后换到 $a_t$ 的单位。两类后验协方差的换算分别为

$$
 \begin{aligned}
   \widehat B^X_t(k)
       &=\mathcal C_X(a_t)\widehat B^{X_{[a_t]}}_1(a_t k),\\
   \widehat V^{X,H}_t(k)
       &=a_t^3\mathcal C_X(a_t)\widehat V^{Y(a_t)}_1(a_t k).
 \end{aligned}
$$

从而 $\mathcal T^{X,H}_t(s)=\mathcal T^{Y(a_t)}_1(s/t)$。此单位的两个端点可取 $1,a_s/a_t$，误差常数由 $A_H(a_t)$ 支付，证毕。

## 使用界限

若 $a_s\downarrow0$ 而 $a_t$ 固定，且 $A_H(a_s)=o(|\log a_s|)$，(2) 表明 $\mathcal T_t(s)=o(|\log a_s|)$ 等价于相应轨道平均趋零。双向三次上盖使端点条件自动成立。$H$ 若只满足任意小幂损失，仍可从任一固定 $s,t$ 的 $\mathcal T$ 中扣去 (8) 的两端修正。未证明未修正的量在这种轨道上次对数增长，也未证明 $\mathfrak a$ 与应力迹的配对同号。
