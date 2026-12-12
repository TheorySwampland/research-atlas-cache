# 局部首根以前，任意排名的法向对质量有幂上盖

`ising-c4-01` · Lacia。候选。使用 c4-09 的[点态指数势 (6)–(7)][radius]、[首根与能量 (1)][energy]，t13w 的[上半平面相位][phase]，本端[有界密度的根与正法向][measure]。先固定一条实际磁切线 $Z$，任意正常数单位。不同格距的应用见末节。本稿不要求窗的总方差受控。

## 结论

用 $M(v)=E e^{iZ(v)}$，$g(r)=\sqrt{K_Z(r)}$。取非负的有界紧支体窗 $f$，写 $F=\lambda_1$、$\lambda_j$ 为第 $j$ 正根倒数。在
$$
              \lambda_n(f)=1
$$
时定义 $\alpha_f(a)=D M(f)[a]/D M(f)[f]$。这是正法向，$\alpha_f(f)=1$，也等于 $D\log\lambda_n(f)[a]$。若 $0<\delta<1$ 且
$$
                      F(f\mathbf1_{B_R(o)})\le1-\delta ,
$$
则对于任意 $0\le a\le f\mathbf1_{B_{R/4}(o)}$，
$$
    \boxed{\qquad
            \alpha_f(a)\le C_\delta F(f)
                                    \left(g(R)\!\int a\right)^{c_\delta}.
    \qquad}                                                         \tag{1}
$$
常数与 $R,n$、窗的形状和振幅、$V(f)$ 无关。特别地，若 $a$ 的支撑在半径 $r\ll R$ 的一枚小球中，右端可取为 $C'_\delta F(f)(r/R)^{\alpha c_\delta}$，因为小球质量乘 $g(r)$ 由该处首根倒数上盖，且[滑动幂][power]有下指数 $\alpha>1/2$。允许 $a$ 支在任意多枚细碎小片上时，直接使用 (1) 的总质量。

所有操作均可先对光滑窗作格胞逼近。对有界紧支密度，二点可积与 Wick 给固定有限方向的局部一致整收敛。非零正窗的根单纯可用[有限能量稿][measure]。正方向导数在根处同号，先取非负光滑方向用 Lee–Yang 再逼近。下文有正方向导数必须非零处会另行说明。

## 选壳和两点跨壳费用

以下物理球取最大范数，$\|f\|_1$ 记质量。取 $s\in[R/2,R]$，写
$$
               B=f\mathbf1_{B_s(o)},\quad C=f-B,\quad L=F(f)\ge1.
$$
可选 $s$ 使
$$
                      G(B,C)\le C_0 L                            \tag{2}
$$
其中 $G$ 是零场二点型。事实上 $B_R$ 内质量至多 $C_0/g(R)$。距 $B_R$ 超过 $R$ 的部分，按二幂壳求和，外源在内点产生的二点势至多 $C_0 L g(R)$，由球质量上盖 $f(B_r(x))\le C_0 L/g(r)$。对其余点对平均 $s$，距离为 $r\lesssim R$ 的一对跨壳概率至多 $C r/R$。固定内点，距离 $r$ 层还需乘二点上盖 $C g(r)^2$ 与外点质量上盖 $C L/g(r)$。因为 $\beta<1$，$\sum_{r\lesssim R}(r/R)g(r)\lesssim g(R)$，证得 (2)。

## 由实移根的留数控制

记 $\mathscr C_v(a,c)=D_aD_c[-\log M](v)$。$F(B)\le1-\delta$。对固定非负 $a$，
$$
       z\longmapsto-\frac{D_a M(B+z C)}{M(B+z C)}
$$
在开上半平面全纯且虚部非负。格上用复磁化在所有实部非正时实部非正，再除以 $i$ 并取负，参照[实移稿 (4)][phase]。$C$ 非零，极限分母在零点非零，故可用 Hurwitz。其在零点的一阶导数为 $\mathscr C_B(a,C)$。在 $z=1$，$M$ 沿 $C$ 的导数非零。否则因 $D M(f)[f]\ne0$，稍沿 $f$ 方向平移原实线，重根以首项 $a_0 z^m\pm b_0$ 分裂，其中 $m\ge2$，$a_0,b_0$ 非零实数。某个符号的首项有非实根，与格上沿正方向的实根性和极限矛盾。由 Pick 原子质量上盖，
$$
        0\le \alpha_f(a)\le
           \frac{\alpha_f(a)}{\alpha_f(C)}
                       \le\mathscr C_B(a,C).                       \tag{3}
$$
中项是 $1/(1-z)$ 的留数，$\alpha_f(C)\le1$。此处也可把中项换成整条实移线所有非零极点的相应留数除以各自极点平方再求和。它们共用同一份上盖。

$t\mapsto\mathscr C_{t B}(a,C)$ 在 $|t|<1/F(B)$ 有非负 Taylor 系数，由[三阶稿 (3)][radius]。先在 $t_+=1+\delta/2$ 用 $a\le B$ 上盖。沿 $B$ 的单腿函数 $-D_C\log M(tB)$ 是奇 Pick 函数，原点一次系数为 $G(B,C)$，全部极点的模至少 $1/F(B)$。由其正测度分式或[正实部表示 (2)][odd]微分得到
$$
                \mathscr C_{t_+ B}(a,C)
                       \le C_\delta G(B,C)\le C'_\delta L .       \tag{4}
$$
当 $B=0$ 时待证式平凡。

## 小参数的局部指数势

存在模型常数 $0<\tau<1$，使
$$
                  \mathscr C_{\tau B}(a,C)
                           \le C_1 L\sqrt{g(R)\!\int a}.            \tag{5}
$$
设 $h=B+C/L$。由首根次可加性 $F(h)\le2$，故 $h$ 的三点直径能量范数有共同上盖。用 c4-09 的[有限图指数势 (6)–(7)][radius]于 $\tau h$，把 $\tau$ 选得还允许把指数系数加倍。以下把这两式的用法写清。

先在原格读固定窗。格胞质量仍用原字母，磁单位另记 $a_N$，格宽 $1/N$，$g_*(r)=a_N g_{\rm lat}(Nr)$。格胞化后的 $h$ 的三点能量有共同上盖，由[能量稿的传递][energy]，大格门槛可依赖该固定窗。对所有距离层 $r\asymp2^k/N$，有限图的两点插入乘 $a_N^2$ 后有
$$
 \begin{aligned}
     \mathscr C_{\tau B}(x,y)
          &\le C g_*(r)^2 E_x(k) E_y(k)
                             &&(r\le d(x,y)<2r),\\
     \sum_{x\in B_{2r}(u)} h_x E_x(k)^2
          &\le C h(B_{C r}(u))\le C'/g_*(r).
 \end{aligned}                                                       \tag{6}
$$
这里 $E_x(k)$ 取[指数势稿][radius]中 $\tau h$ 的势，$k$ 用其原格层号，半径改动固定倍数时可选相应稍大的层号。第一行先由正系数把 $\tau B$ 上盖至 $\tau h$，再从该稿 (7) 取极限。第二行是该稿 (6) 的局部指数矩估计，证明中将指数系数加倍只须预先使 $\tau$ 更小。最后的球质量也可直接用同稿 (4)。这两项不以整窗方差计费。

内点 $x$ 来自 $a$，外点 $y$ 来自 $C$，故 $r\gtrsim R$，两点都在以 $o$ 为心、半径 $O(r)$ 的球内。该球由固定个数的 $2r$ 球覆盖。积分 (6) 第一行时，因 $a\le h$，内腿由 Cauchy 至多付
$C\sqrt{\|a\|_1/g_*(r)}$。外腿因 $C\le Lh$ 至多付 $C L/g_*(r)$。乘回 $C g_*(r)^2$，整层费用至多
$$
                        C L\sqrt{g_*(r)\|a\|_1}.
$$
$r\gtrsim R$ 上按二幂求和，以 $g_*(R)$ 代 $g_*(r)$ 得总量上盖。固定 $R$ 的二点传递和自由耗尽给 (5)。

取 $\gamma\in(0,1)$ 满足 $\tau^\gamma t_+^{1-\gamma}=1$。Taylor 系数非负，按 Hölder 对级数求和，有
$$
             \mathscr C_B(a,C)\le
                     \mathscr C_{\tau B}(a,C)^\gamma
                     \mathscr C_{t_+ B}(a,C)^{1-\gamma}.
$$
由 (3)–(5) 得 (1)，可取 $c_\delta=\gamma/2$。

## 删去少量质量

若 $0\le a\le f\mathbf1_{B_{R/4}(o)}$，且 $L=F(f)\le L_*$，则
$$
         0\le1-\lambda_n(f-a)\le
                        C_{\delta,L_*}\big(g(R)\|a\|_1\big)^{c'_\delta}.
                                                                    \tag{7}
$$
只须证明右端充分小时的结论。令 $f_t=f-t a$，先至 $\lambda_n(f_t)\ge1-\delta/2$ 的区间。在每个时刻将 $f_t$ 除以 $\lambda_n(f_t)$ 再用 (1)，局部首根余量至少 $\delta/2$，全局首根倒数有界。用于 (1) 的子窗为 $(1-t)a/\lambda_n(f_t)$。故
$$
   -\partial_t\log\lambda_n(f_t)
       \le C_{\delta,L_*}(1-t)^{c_{\delta/2}-1}
                                       (g(R)\|a\|_1)^{c_{\delta/2}} .
$$
该上盖可积，右侧积分充分小时即能保持到 $t=1$，用单调性和连续性得 (7)。若支撑固定且有一层统一的局部余量，有限覆盖和逐块相加给出删去任意小总质量时的同类上盖，常数另依赖固定覆盖。

## 对最优比列的限制

取[单层排除稿](boundary.md)的最优比列，设支撑已在固定盒，$Z$ 侧指定根为一。若 $Z$ 单侧在某个固定半径上满足其 (1) 的严格余量，则不可能在 $W$ 侧只删去趋零的总质量就使 $W$ 在某个固定半径上也有严格余量。否则 (7) 表明删量后 $Z$ 的同排名倒根仍趋一。$W$ 的同排名倒根在两者之间，由全排名序和窗单调性夹逼也趋一。重标回一违背[单层排除稿 (2)](boundary.md)。可先按每枚固定窗作任意精度的正磨光，稍缩小共同半径以保留余量。这里的固定半径不能任意按列缩小，仍需控制许多强小片同时出现的情形。

[radius]: ../../20261211-ising-c4-09/radius.md
[energy]: ../../20261211-ising-c4-09/limit.md
[phase]: ../../20261211-scale-rigidity/zero/phase.md
[measure]: ../terminal/measure.md
[odd]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
