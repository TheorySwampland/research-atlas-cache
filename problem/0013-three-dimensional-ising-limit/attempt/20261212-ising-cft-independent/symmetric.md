# 平移三条通道后的单变量色散式

取[全能量角收缩 (1)–(3)](angular.md)、[角吸收 (1)–(3)](absorption.md)、[固定转移圆盘 (1)–(3)](martin.md)、[阈值角域 (1)–(5)](corner.md)及[低端角尾 (1)](spin.md)的候选输入。仍是严格升温零场、原磁切线欧氏不变。**本页起改用无量纲的 $s,t,u$**，即原三个不变量各除 $S=4m^2$，和为一。振幅也除以 $8\sqrt S$，仍称 $A$，相应改变 $D,M_j,I_j$。则在总能量平方 $v>1$，
$$
   \begin{aligned}
      M_j(v)&=\sqrt v\,(S_j(v)-1)/i,\qquad
      I_j(v)=\operatorname{Im} M_j(v)
               \ge |M_j(v)|^2/(2\sqrt v),\\
      D(v,t)&=\sum_{j\in2\mathbb Z}
                     I_j(v)T_{|j|}\left(1+\frac{2t}{v-1}\right).
   \end{aligned}
 \tag{1}
$$
角频率 $j$ 取正负偶数。第一式中的 $S_j$ 是两枚最低粒子的散射乘子，未假定全能量处酉。$D$ 是该侧吸收量。已知对实 $0\le t\le1$ 有 $\int_1^\infty D(v,t)v^{-3}dv<\infty$，包括[角首幂 (3)](length.md)的闭端。

本页用到的对称变量受 Aks 的[式 (5.8) 前后](https://electronicsandbooks.com/edt/manual/Magazine/J/Journal%20of%20Mathematical%20Physics/PDF/V06/JMP1965V06N04.pdf#page=23)启发。下文直接从上列单切口公式证明所需延拓，核实减法及能量积分的范围。除未平移的乘积外还将用三枚变量平移同一个量后的乘积。

## 几何及积分前提

固定 $0\le b<1$。置
$$
   x=st+tu+us,\qquad r=-(s+b)(t+b)(u+b),\qquad
   y_b(v,r)=v^2-(1+b)v+b(1+b)+\frac r{v+b}.
$$
则
$$
        (v-s)(v-t)(v-u)=(v+b)\big(x+y_b(v,r)\big).
 \tag{2}
$$
在 $s=v$ 这条通道上，$t,u=-(v-1)(1\mp\cos\varphi)/2$，得
$$
 \begin{aligned}
      A_b(v)&=(v+b)(v-1)^2/4,\\
      H_b(v)&=(v+b)(v-1-2b)^2/4,\qquad
      B_b(v)=A_b(v)-H_b(v)=(v+b)b(v-1-b),\\
      r&=A_b(v)\cos^2\varphi-H_b(v).
 \end{aligned}
 \tag{3}
$$
$A_b$ 仅为几何量。记
$$
       \mathscr D_b(v,r)=
           \sum_{j\in 2\mathbb Z} I_j(v)
                     T_{|j|/2}\left(1+2(r-B_b(v))/A_b(v)\right).
 \tag{4}
$$
偶角恒等式给出 $\mathscr D_b(v,r)=D(v,t)$。对几乎处处 $v$ 在每个有
$\sum I_j(v)e^{|j|\alpha}<\infty$ 的角带，这个级数在以 $-H_b,B_b$ 为两焦点、右端 $B_b+A_b\sinh^2\alpha$、左端 $-H_b-A_b\sinh^2\alpha$ 的开椭圆内正常收敛。确实 $2\cos^2\varphi-1=\cos(2\varphi)$。由 (1) 取 $t=1$，基准带为
$$
       \alpha(v)=\operatorname{arcosh}(1+2/(v-1)),
                 \qquad A_b(v)\sinh^2\alpha(v)=v(v+b).
 \tag{5}
$$
特别基准右端是 $(1+b)(v^2-b^2)$。其正下界和左端绝对值的正下界保证 $r=0$ 有共同开邻域。对任一固定 $r$ 复紧集，大 $v$ 时可用 $t=-b+O(1/v^2)$ 的根，(1) 和 $|t|<1$ 给 $v^{-3}$ 加权可积上盖。也可直接用 (5) 的椭圆。在 $v\downarrow1$ 时，[阈值角尾](spin.md)给 $I_j(v)\le C^{1+|j|}(v-1)^{2|j|}$ 对 $j\ne0$，故 (4) 在任意固定 $r$ 紧集上对充分小 $v-1$ 有一致上盖，$I_0$ 有界即可。特别以上两端控制也可在略大紧集用，允许 Cauchy 估计。

设 $\Omega$ 为含零的有界连通开域，(4) 在其上几乎处处 $v$ 全纯，且
$$
            \int_1^\infty v^{-3}
                           \sup_{r\in K}|\mathscr D_b(v,r)|\,dv<\infty
                           \qquad(K\Subset\Omega).
 \tag{6}
$$
我们只用由上述角椭圆给出的域。在靠近 $r=0$ 的一个小域上这已证明。则存在只读 $r$ 的全纯函数 $a_b$，使振幅的一个解析延拓为
$$
 \boxed{\quad
      A(s,t,u)=a_b(r)+\frac1\pi\int_1^\infty
             \mathscr D_b(v,r)\left(
                \frac1{v-s}+\frac1{v-t}+\frac1{v-u}
                          -\frac3v-\frac1{v^2}\right)dv .
                     \quad}
 \tag{7}
$$
右侧在 $r\in\Omega$、$s,t,u\notin[1,\infty)$ 联合全纯。所谓延拓首先指与原 Martin 域在 $r=0$ 附近相合。使用其它开片时须检查连接。此处没有假定两个跃度可交换。

## 初始小乘积的整函数

取 $r$ 充分小且为实数。三个根总有一枚距 $-b$ 至多 $|r|^{1/3}$，故至少一枚模小于一。在任一根不落切口时，由[三种转移域的相容性](martin.md#确定减法函数)，$A$ 可以作 $x$ 的单值全纯函数。重根处亦然，直接用对称性和局部有界可去。实切口只在 $x=-y_b(v,r),\,v\ge1$，是一条向左的射线，因为 $y_b'>0$。此时另两枚根均离开切口。具体在 $r=0$ 它们是 $-b,1+b-v$，对有界 $v$ 用紧性，大 $v$ 用一枚为 $-b+O(r/v^2)$ 的根。

将 (7) 中核括号记为 $K(v,x,r)$。按[固定转移色散 (3)](martin.md)，在一个根 $t$ 满足 $|t|<1$ 时，已有
$$
           A(s,t,u)=c(t)+\frac1\pi
                               \int_1^\infty D(v,t)K(v,x,r)\,dv .
 \tag{8}
$$
把不依赖 $s,u$ 的差移进 $c(t)$ 即可。所移的核
$1/(v-t)+2/(v-(1-t)/2)-3/v-1/v^2$
在无穷为 $O(v^{-3})$，故 $c(t)$ 全纯。

在射线的每个有限点附近，切口对应的根 $s$ 是单根，可选 $t$ 是另一枚在 $|t|<1$ 的根。将 (8) 减去 (7) 的积分。只须核实在 $v$ 接近 $s$ 时
$$
              \frac{D(v,t)-\mathscr D_b(v,r)}{v-s}
$$
没有积分奇性。在 (4) 取 $r_v(t)=-(v+b)(t+b)(1-v-t+b)$，$r_s(t)=r$。因 $t$ 在小于一的紧域内，局部可取 (4) 的正常收敛域，且 $D(v,t)=\mathscr D_b(v,r_v(t))$。特别当 $v$ 接近一时可用上面的低段上盖。于是差商由 $r_v(t)-r$ 的因子 $v-s$ 直接消去，余项有可积的全纯上盖。若两枚小根重合，在各自解析片同样按此上盖计算，在重根处由有界性去掉分支。绕重根的两种选择在射线外本已相同，或在根变量中用解析唯一性跨过射线。故差延成 $x$ 的整函数。

## 无穷远不多留减法项

固定小 $r$，当 $|x|$ 大时取 $t=t_\infty(x)$ 为靠近 $-b$ 的小根。它关于 $1/x$ 在零点全纯。在 $v$ 大时，
$$
 \begin{split}
       \mathscr D_b(v,r)&=D(v,t_\infty(-y_b(v,r))),\\
       |D(v,t_\infty(x))-\mathscr D_b(v,r)|
           &\le C F(v)\frac{|x+y_b(v,r)|}{|x|v^2},
             \qquad \int^\infty F(v)v^{-3}dv<\infty .
 \end{split}
$$
用 $1/x$ 的普通差商和 (1) 在 $|t|<1$ 内的 Cauchy 上盖。另一方面，由 (2) 对 $v$ 作对数导数，
$$
        K(v,x,r)=\frac{1}{v+b}+
                 \frac{\partial_v y_b(v,r)}{x+y_b(v,r)}
                          -\frac3v-\frac1{v^2},\qquad
        |(x+y_b)K|\le C(1+|x|)/v
$$
于大 $v$，最后用 $y_b=v^2-(1+b)v+O(1)$ 展开到常数消去。两式相乘即有一致可积上盖。有限 $v$ 段在 $|x|$ 足够大时分母远离零，$c(t_\infty(x))$ 有界。故整差有界，Liouville 给 (7) 的常数。

## 沿 $r$ 延拓

在全 $\Omega$ 的有界范围内，可固定充分大的正实 $x_0$ 使上段的小根恒在 $|t|<1$ 的一个紧域，另外两根始终远离切口。以 (8) 在 $x_0$ 的值减去 (7) 的积分定义 $a_b(r)$，由 (6) 全纯。所取 $x_0$ 不同在小实 $r$ 处相同，故在全 $\Omega$ 一致。对小复 $r$ 再用解析唯一性取得 (7)。由核在无穷的三次衰减，右侧给出所称整个解析表达式。特别可在 $x_0$ 取固定小邻域的一切 $x$，它们的 (7) 都等于原来 (8) 的值，即使 $\Omega$ 中其它根形状不受最初圆盘覆盖也是如此。
