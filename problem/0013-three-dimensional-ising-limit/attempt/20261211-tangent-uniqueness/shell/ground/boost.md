# 二次位置首态的转动等式

固定一条实际切线 $X$，不要求任何尺度律。用 07 端[二次时钟](../../../20261211-ising-c4-07-radial-comparison/review-heat/clock.md)、[首态 (1)](../../../20261211-ising-c4-07-radial-comparison/review-heat/ground.md)、[水平解析及 Robin 式 (1)–(5)](../../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md)和[单重性 (2)](../../../20261211-ising-c4-07-radial-comparison/ground/strong.md)。本端[同向单重性](../../harnack/rotation/ground.md)可代最后一项。下文另用[位置型域](../../harnack/rotation/radial.md)、[刚体通量 (8)](../../../20261211-conformal-locality/choice/comparison/flux.md)及 t16x [楔的半圈延拓](../../../20261211-ising-kac-fold/modular/wedge.md)。均为工作稿前提。

## 待证条件

在真面二次空间，$P_t=e^{-tA}$ 是物理传递，$\tau_x$ 平移读数支撑，$\partial_i$ 是相应实反对称生成元。写 $L_w=D^*wD$，$J_i$ 是自伴 Lorentz 推进生成元，以 $e^{-\theta J_i}$ 作向正时间转动，正轴上的点运动速度是 $(\dot t,\dot x_i)=(x_i,-t)$。令
$$
   B_{r,x}=r^{-1}L_{r^2+|y-x|^2},\quad
   B_r=B_{r,0},\quad
   B_r v_r=\lambda_r v_r,\quad \|v_r\|=1 .
$$
用全有限能型域，$\lambda_r$ 是首个非真空谱点。$v_r$ 以递增类定号，故是水平径向的翻号奇实向量。记 $v_{r,x}=\tau_x v_r$。$1<c\le\lambda_r\le C$，常数与尺度和实际切线无关。$r\mapsto v_r$ 强连续，可由首态强连续性作坐标换元，固定场的缩放耦合下光滑柱函数二次连续。也可用[统一下一谱隙](../../harnack/rotation/count.md)和 $B_r$ 的共同型域。要考察的条件是
$$
    \boxed{\quad J_i v_r=r\partial_i v_r,\qquad i=1,2. \quad}       \tag{1}
$$
在每条切线上只查 $r=1,i=1$ 就能给全部 (1)，因平面转动和共同坐标换元。它是单向量条件，等式研究的是首态关于高度 $r$ 的物理点有无转动变化。对该点的磁预测 $u_r^0=P_r\xi(0)$，相应等式由刚体协变无条件成立。两者相等至比例仍须证明。

## 算子及符号

有
$$
 \begin{aligned}
   \langle z,J_i v_r\rangle&=\int y_i\overline{D z}\,D v_r\,d\mu
                        &&(z\in\operatorname{Dom}\sqrt A),\\
   J_i P_t\tau_x v_r
       &=P_t\tau_x(J_i+x_i A+t\partial_i)v_r
                        &&(t\ge0).
 \end{aligned}                                                      \tag{2}
$$
第一式的右边有界。事实上 $v_r\in\operatorname{Dom}A$，而且令 $w=(r^2+|y|^2)^{1/2}$，[二次位置图估计 (1)](../../harnack/rotation/radial.md)给 $wD v_r\in\operatorname{Dom}\sqrt K$。乘 $y_i/w$ 仍在此域，故 $D^*(y_i Dv_r)$ 是二次向量。这里 $K$ 为标记生成元。水平各阶导数直接由水平解析性得到。

为认出推进，只需在正高度光滑测试的核上配对。具体可用严格按高度分层、各层相隔正距的光滑紧支体磁窗乘积的 OS 向量。层数任意。其线性张成稠密，因为原面磁多项式可由不同小正高度的磁窗乘积在二次中逼近，再作体磨光。小角度下保持严格次序，沿[欧氏转动的谱延拓](../../../20261211-ising-c4-07-radial-comparison/orbit/angle.md)或楔稿首节的管论证，转动给 $e^{-\theta J_i}$，两侧小角都准许，故每个测试是 $J_i$ 的解析向量。取转角导数仍是同一测试空间中的有限和。该空间是算子核，确实若 $z$ 与 $(J_i\pm\mathrm i)$ 的该空间像正交，则对每个测试 $a$，$\langle z,e^{isJ_i}a\rangle$ 的全部零点导数被定为某个实指数的导数。由解析性延到整条实轴，有界性迫使常数系数为零。刚体通量给核上 $J_i a=L_{y_i}a$，即第一式所需的对称配对。体窗乘积可在正距小壳上用有界预测表示，每个单窗用磁化上盖，取有限积即可。也可先用截断和分离核，再取固定次矩。

第二式为推进与平移的协变式。对正高度核直接将全部支撑先平移 $(t,x)$ 再求转角导数即可。也可对实推进取共轭 $P_t\tau_x$，其联合谱乘子用前向锥上的 Lorentz 变换改变参量，在 $t>0$ 有共同指数截断，$t=0$ 时用 $v_r\in\operatorname{Dom}A$。这也保证被移向量在 $J_i$ 的域内。

交换号差可用 $J_i\tau_x v_r=\tau_x(J_i+x_i A)v_r$ 再求 $x_i$ 导数核对。反对称性给 $2\langle J_i v_r,\partial_i v_r\rangle=\langle v_r,A v_r\rangle$。不用断言 $J_i\partial_i v_r$ 已定义，只要在 $\langle v_r,J_i\tau_xv_r\rangle=\langle J_i v_r,\tau_xv_r\rangle$ 中微分即可。因此条件 (1) 等价于
$$
 \boxed{\qquad
    \|J_i v_r\|^2+r^2\|\partial_i v_r\|^2
                                   \le r\|D v_r\|^2 .
       \qquad}                                                     \tag{3}
$$
差额是一个平方范数，无条件有反向不等式。还可查更弱的两项
$\|J_i v_r\|\|\partial_i v_r\|\le\|Dv_r\|^2/2$ 和两范数比为 $r$。前一项单用只给出某个正比，见下文。

## 平移后的首态内积

假定 (1) 在全部半径成立，令
$$
       F_{rs}(t,x)=\langle v_r,P_t\tau_x v_s\rangle,\qquad
       k_{rs}=F_{rs}(0,0).
$$
由 (2) 将 $J_i$ 移到两端，得到
$$
       (r+s+t)\partial_{x_i}F_{rs}=x_i\partial_t F_{rs}.
$$
写 $d=\sqrt{(r+s+t)^2+|x|^2}$，因此 $F_{rs}(t,x)$ 只依赖 $d$。这个恒等式沿 $d$ 固定、$t\ge0$ 的球帽积分即可，轴线处由连续性给出。不用场的任何尺度律。

在 $t=0$ 的两个本征方程中以对方测试并相减，得
$$
  (r\lambda_r-s\lambda_s)F_{rs}
        =(r^2-s^2-|x|^2)(-\partial_t F_{rs})
                                     -2r\, x\cdot\nabla_x F_{rs}.
$$
最后一项来自 $\langle J_i v_r,\tau_xv_s\rangle=-r\partial_{x_i}F_{rs}$。代入上一式得到 $(r-s)d\partial_d F_{rs}=-(r\lambda_r-s\lambda_s)F_{rs}$，故当 $r\ne s$ 时，
$$
   \boxed{\quad
       F_{rs}(t,x)= k_{rs}
            \left(\frac{r+s}{\sqrt{(r+s+t)^2+|x|^2}}\right)^{d_{rs}},
       \qquad d_{rs}=\frac{r\lambda_r-s\lambda_s}{r-s}.
        \quad}                                                     \tag{4}
$$
在 $r=s$ 也有此式，以 $d_{rr}=(r\lambda_r)'$ 解读。因为 $v_r$ 强连续，令 $s\to r$ 时对任意固定 $t>0,x=0$ 的配对趋于严格正数且小于一，$k_{rr}=1$，故差商确实收敛到有限严格正数，且导数连续。相近 $r,s$ 有 $k_{rs}>0$，全程不需假设相远时亦严格正。
