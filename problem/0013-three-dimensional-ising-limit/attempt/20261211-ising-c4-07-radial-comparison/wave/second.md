# 自旋的二次矩取极限

用 [06 的完整能量近似 (1)–(5)](../../20261211-c4-06-exterior-response/light/energy.md)、[高频等距](../../20261211-c4-06-exterior-response/light/isometry.md)、[联合谱 (1)](../../20261211-c4-06-exterior-response/scalar/spin.md)、[本端带符号稿 (5)–(6)](signed.md) 及其上游候选前提。保持伸缩不变概率，$J=MS$ 的号使 $\mathscr R'(v)=iA_v\mathscr R(v)$，其中 $A_v=2J/(v^2+M^2)$。本页给一次角乘子的向量逼近，因而可把联合谱的二次矩也传过去。

## 结论

设 $g\in C_c^\infty(\mathbb R^\times)$ 为实，$g(x)=\int\varphi(q)e^{iqx}dq$。照 06 写
$$
 \begin{gathered}
     B_g(x)=-\int\varphi(q) q^2 e^{-iqx} Z_q\,dq,\qquad
     L_v H=\int e^{ivx}\mu(dx)H(x),\qquad X H(x)=xH(x),\\
     D_v=(1+M^2/v^2)^{1/2},\qquad P_v(g)=v^2G(g)Z_v,\quad
                         G(g)=\int g(x)\mu(dx).
 \end{gathered}
$$
$B_g$ 在膨胀空间 $\mathcal P$ 中读取。$X B_g\in\mathcal P$，因 $\|X Z_q\|_{\mathcal P}=\|\Lambda Z_q\|=O(|q|^{-1/2})$。则
$$
 \boxed{\begin{aligned}
    \|D_v(\mathscr R(v) A_v P_v(g)- L_v(X B_g))\|
                  &\longrightarrow0,\\
   \lim_{v\to+\infty}\|D_v A_v P_v(g)\|^2
          &=\int x^2\langle B_g(x),\mu(dx)B_g(x)\rangle .
 \end{aligned}}                                                      \tag{1}
$$
特别是 $M/v$ 可能趋向无穷的部分也包括在内。第一行允许复测试。与[联合谱](../../20261211-c4-06-exterior-response/scalar/spin.md) 合用，在该稿的实对角上可取任一连续测试 $F(t,x)$，$t\in[0,\infty]$，且 $|F(t,x)|\le C(1+x^2)$。确实在有界截断以外的二次矩由总量与截断的收敛控制。

## 固定幅度的移频

写 $S(q,r)=r^2\nu(q)Z_r$，$\nu(q)=1-G(e^{iqx})$。先约定 $q\ne0$ 固定，$v\to+\infty$。对任意固定实 $d,t$，
$$
 \boxed{\quad
   \left\|D_v\left(
       \mathscr R(v+d+t)\mathscr R(v+d)\nu(v)Z_q'
                        -\nu(v+t)Z_q'\right)\right\|\to0 .
      \quad}                                                        \tag{2}
$$
撇号只微分输入调和波。先不带撇号证明。由[完整向量式 (1)](../global/vector.md)，
$$
    \nu(v)Z_q=q^{-2}\mathscr R(v+q) S(q,v)+ v^2\mathcal E(v,q).
$$
由 06 完整能量近似稿 (2)–(3)，$S(q,v)$ 的 $D_v$ 范数为 $O_q(\sqrt v)$，$v$ 平移 $t$ 时的差为 $O_{q,t}(v^{-1/2})$。在真实自旋两行，校正 $v^2\mathcal E(v,q)$ 除以剪切常数后的值是
$$
           \frac{v^2(v+q)z}{(v+q+z)^2(v-z)(q+z)},\qquad z=\pm iM .
$$
其模至多 $C_q(1+M/v)^{-3}$，参数导数有同一上盖再乘 $C_q/v$。故其 $D_v$ 范数为 $O_q(\sqrt v)$、差为 $O_{q,t}(v^{-1/2})$，且两次换轴的乘积在这两行距恒等至多 $C_t/v$。这证明无撇号版 (2) 取 $d=q$。

把 $d=q$ 改成任意固定 $d$ 时，按换轴的相位导数积分，两乘积在联合谱上的差至多 $C_{q,d,t} |A_v|/v$，无需先取小相位。这里
$$
      \|D_v A_v S(q,v)\|\le C |q|^{3/2}
                         \quad(0<|q|\le v/2),                     \tag{3}
$$
由[带符号稿 (5)](signed.md#参数导数的消去) 伸缩得到，见 [06 一阶稿 (5)](../../20261211-c4-06-exterior-response/light/first.md#从联合谱取矩)。$\mathscr R$ 与 $A_v$ 反对易。故无撇号版 (2) 成立。

最后只对 $q$ 取导，$d,t$ 已经独立固定。对任一不穿零的正或负紧段，$\|D_v\nu(v) Z_q^{(k)}\|\le C$，$k=1,2$，大 $v$ 下成立。具体在调和近似上求导 $k$ 次，源之外另有
$$
             -2k q Z_q^{(k-1)}-k(k-1)Z_q^{(k-2)} .
$$
对 $\nu(v)$ 分实虚，按[正则稿 (4)](regular.md#绕开真实应力余项求导) 的型估计，导数方差至多 $C v^2$，对应的普通 $Z_q^{(k)}=-v_q^{(k)}$ 二次范数有界。源外的交叉项只需 $\|\nu(v)Z_q\|=O(\sqrt v)$ 以及带导数的普通范数有界。为核对求导的合法性，也可先在小复盘用 [02 的单复参数能量估计](../../20261211-ising-c4-02-entropy/loss/curvature.md#单个复参数的能量界) 得全纯图向量，再将上述截断按同一估计与闭图传至导数。截断源支在 $\Lambda\lesssim\delta$ 且范数不超过 $O_{q,k}(\delta^{-5/2})$，每次先固定 $v$，两乘子的短长度四次零点仍然足够。这就给出所需的二次导数一致上盖。用固定步长差商，再送步长至零，得 (2)。这里没有直接微分含 $q$ 的旋转。

## 保留一次自旋的固定总动量替换

有
$$
     \big\|D_v A_v\big(S(q,v-q)-S(q,v)\big)\big\|\longrightarrow0
                                \quad(q\ne0\text{ 固定}).             \tag{4}
$$
在 $|S|\le2$ 的部分，$|A_v|\le2/v$，用完整能量近似稿的原差估计足够。在其正交补，略去投影符号。对两个槽均非零时固定 $r$ 求导，完整换轴给
$$
     i A_{r+q} S(q,r)=
        (\partial_q-2/q) S(q,r)
                      -q^2\mathscr R(r+q)\nu(r)Z'_q .              \tag{5}
$$
当 $r=v,v-q$ 时，两份左侧的 $A_{r+q}$ 都可换为 $A_v$，代价在 $D_v$ 图中为 $O_q(1/v)$，由 (3) 及权的相对变化。对右侧第一项，用 06 能量近似稿 (2)–(3) 处理 $\nu(q)$ 及 $\partial_q\nu(q)$。后一剖面扣去原点线性项后模至多 $C|q|x^2$，其位置导数扣原点值后至多 $C |q x|$。这正是该证明对振幅和导数方差所用的界，差商的同一支配见[正则稿 (4)](regular.md#绕开真实应力余项求导)。故第一项作差在 $D_v$ 图中为 $O_q(v^{-1/2})$。第二项两份作差用 (2) 取 $d=q,t=-q$，再左乘 $\mathscr R(v)$ 即为 $o(1)$。证明了 (4)。

## 在固定总动量上求导

置
$$
     T_v=\int\varphi(q) S(q,v-q)dq,\qquad
     H_v=\mathscr R(v)T_v-L_v B_g .
$$
由 (4) 与 (3)，
$$
                  \|D_v A_v(T_v+P_v(g))\|\to0 .                    \tag{6}
$$
说明尾端处理。在 $|q|\le v/3$ 的部分，$v,v-q$ 在相同倍率段上，(3) 的两份上盖均为 $C|q|^{3/2}$。在 $|q|>v/3$ 直接用[带符号稿 (5)–(6)](signed.md) 的伸缩式，记 $a=|r|>0$。则
$$
       \|D_a A_a S(q,r)\|
                 \le C a^{3/2}\max((|q|/a)^{3/2},(|q|/a)^2).
$$
换至 $D_v A_v$ 的因子上盖为 $(a/v)\max(1,a/v)$。因此 $r=v-q$ 穿零时仍有局部一致的多项式上盖，$v\ge1$ 时能用 $\varphi$ 的迅降去掉尾端。积分按同一闭图解释。

另有
$$
       \|D_v\partial_v T_v\|=O_g(v^{-1/2}),\qquad
       \|D_v\partial_v H_v\|=o(1).                                  \tag{7}
$$
第一式由能量差估计，固定 $q$ 对 $r$ 求导后上盖为
$C |q|^2(|r|^{-1/2}+|r|^{1/2}/v)$，在 $r=0$ 可积。导数先在 $r\ne0$ 上取，$S(q,0)=0$，跨零分布导数无边界项。卷入 $\varphi$ 后局部连续，短段用可积上盖，另一段用图连续。第二式中 $H_v$ 正是 06 完整能量近似稿 (5) 所用的有理误差。第一行的积分由 $q$ 的三个固定矩向量乘 $v^{2-j}/(v+z)^2$ 给出，$j=0,1,2$，其导数在图中为 $O_g(v^{-1})$。第二行去掉多项式后含
$$
         \int\varphi(q)q^2 z^3/(v-q-z)\,dq .
$$
关于 $v$ 的导数可分部移至 $\varphi(q)q^2$，仍然所有矩消失，所以该稿的 $O_g(v^{-2})$ 上盖仍适用。外系数求导也只多付 $2/v$。

$L_v B_g$ 在通常 Hilbert 空间的导数为 $iL_v(X B_g)$。按有限质量和有限自旋带求导定义 $H_v$ 的等式，用 $\mathscr R'(v)=iA_v\mathscr R(v)$，再以 (6)–(7) 解除谱段，得到
$$
        D_v L_v(X B_g)
              = D_v \mathscr R(v) A_v P_v(g)+o(1).
$$
这给 (1) 第一行，包括其左端确实在质量型域中的断言。

## 恢复平方范数

对 $X B_g$ 可用 [06 等距稿的高频能量平均](../../20261211-c4-06-exterior-response/light/isometry.md#作用于奇异的-b_g)。核对奇异项。按 $q$ 分部，
$$
     X B_g(x)= i\int e^{-iqx}
          \left((q^2\varphi)'(q) Z_q+q^2\varphi(q) Z'_q\right)dq .
$$
其中 $Z$ 的系数紧支离零。把 $v_q$ 和 $v_q'$ 的 $J_w$ 列中不在 $\operatorname{Dom}M$ 的部分分别取为 $-q J_w[M/(1+M^2)]$ 和 $-J_w[M/(1+M^2)]$，其总系数也是紧支离零。其余项在质量图中可按 Fourier 参数的任意固定正阶多项式权绝对积分。具体 $q$ 近零时 $v'_q$ 的普通范数为 $O(|q|^{-1/2})$，减去上述 $J_w$ 项后其质量范数为 $O(1+|q|^{1/2})$，由显式分式在 $M\le |q|$ 和余段分别估计即可。故该稿的三种上盖和近似均适用。

于是 $\|D_v L_v(X B_g)\|^2$ 在光滑双侧倍率平均下趋于 $\|X B_g\|_{\mathcal P}^2$。实 $g$ 给实结构下的实 $X B_g$，可取正侧倍率平均。要去平均，由
$$
      \mathcal U_{1/v}^*\,D_v A_v P_v(g)
                   =v^{3/2}D_1 A_1 G(g(\cdot/v))Z_1
$$
可见在 $av$ 的范数正是在 $v$ 处取 $a^{3/2}g(\cdot/a)$ 的范数。由 (3) 与尾段的多项式上盖，这些范数对 $v\ge1$ 一致受有限阶剖面半范数控制。故在 $a$ 靠近一时与原读数一致接近；将倍率平均支撑缩到一，得逐点极限。如采用负参数，横反射和楔反酉给相同对角读数。
