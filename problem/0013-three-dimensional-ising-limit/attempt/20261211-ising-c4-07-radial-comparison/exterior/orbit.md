# 同一无穷远源的全部实半径

Lacia，ising-07。采用[无穷远点 (1)–(4)](infinity.md)、[预解的物理图 (1)–(8)](pole.md)、[球面坐标 (1)、(4)](../ground/coordinate.md)及各自候选输入。固定任一实际切线，$\Lambda=\Lambda_X$，仍以 $g$ 为磁单位。这里用 $C_{r,x}=Q_x+r^2 A$ 表未除半径的二次时钟，$r>0$，$x\in\mathbb R^2$，故 $B=C_{1,0}$。令 $J_i^x=J_i-x_i A$，$U_{r,x}=C_{r,x}^{-1}\Lambda$。省去 $x$ 表零中心。

## 一份图内的差

无穷远源在面平移下不变，$U_{r,x}=\tau_x U_r$。各 $U_{r,x}$ 都不在 $\operatorname{Dom}\sqrt B$，却有
$$
 \boxed{\begin{aligned}
   U_{r,x}-U_{s,z}&\in\operatorname{Dom}B,\\
   C_{r,x}(U_{r,x}-U_{s,z})
        &=(s^2-r^2+|x-z|^2) A U_{s,z}
                         -2\sum_i(z_i-x_i)J_i^x U_{s,z}.
 \end{aligned}}                                                     \tag{1}
$$
因此 $(r,x)\mapsto U_{r,x}-U_{1,0}$ 在 $B$ 图中实解析，且
$$
  \boxed{\quad C_{r,x}\partial_r U_{r,x}=-2r A U_{r,x},\qquad
               C_{r,x}\partial_{x_i} U_{r,x}=2J_i^x U_{r,x} .\quad} \tag{2}
$$
各处 $C_{r,x}$ 有相同图域。确实由[共同图 (1)–(2)](../../20261211-tangent-uniqueness/harnack/rotation/radial.md)和[坐标作用](../ground/coordinate.md)，任一图域均包含在 $A,J_i$ 的图域内。各型域相同，展开两速度的差即得共同图域与局部等价图范数。故 $\Lambda$ 由[无穷远点 (1)](infinity.md)在任一图的对偶中定义。平移改变 $K(|y|)$ 的相对量在 $|y|\to\infty$ 时趋零，故 $\Lambda$ 平移不变。用同一[磁环](pole.md#用磁环逼近) $Z_l$ 在两个预解中逼近，取普通预解差公式。右侧只需任一份 $W_{s,z,l}$ 在 $A,J_i$ 图中强收敛。固定中心改坐标后，磁环窗仅平移 $O(1/l)$ 并按固定倍率换元，[物理图证明](pole.md)原样适用，因为该稿在所有非负概率窗支在固定分离环、上确界一致的情形有共同上盖，末段也允许两份不同窗取差。于是由闭性得 (1)。$C_{r,x}$ 在共同图上是多项式，逆算子由局部 Neumann 级数实解析，(1) 固定右槽即得解析性。微分给 (2)。

## 真实半径的变化量

令
$$
           G(r)=\|D U_r\|_2^2,\qquad H(r)=\int_0^r 2s G(s)\,ds .
$$
则
$$
 \boxed{\begin{aligned}
        G(r)&\asymp 1/(r^3 g(r)^2),\qquad H(r)\asymp 1/(r g(r)^2),\\
       \Lambda(U_{r,x}-U_{s,z})&=H(s)-H(r),\\
       (D U_r,D U_s)&=\frac{H(s)-H(r)}{s^2-r^2}\qquad(s\ne r).
 \end{aligned}}                                                     \tag{3}
$$
单位半径的上界由物理图。为给 $G(1)$ 正下界，在 (1) 的前置稿[物理图 (1)](pole.md)取同一固定正磁窗 $\xi(f)$，用 $P_t\xi(f)$ 代替它，$t>0$ 固定充分小，配对仍有正下盖。确实 $\|AU_1\|_2$ 一致有界，面磁窗时间连续性由二点和滑动幂给出。再用 $\|D P_t\xi(f)\|\le C_f/\sqrt t$。按 $r$ 改单位，$\Lambda$ 变为新切线的无穷远点除以 $g(r)$，$U_r$ 变为其单位预解再除以 $r g(r)$。这给 $G$ 的上、下盖。$\alpha>1/2$ 保证 $H$ 在零端收敛并给所列比较。

对 (2) 取 $\Lambda$，即将右端与 $U_{r,x}$ 配对。半径微分给 $-2r G(r)$，水平微分为零，由关于中心反射。用 (1) 的共同图解析性积分即得 (3) 第二行。最后对同中心的 (1) 作同一配对即可。这里没有单独定义发散的 $\Lambda(U_r)$。

更一般地，
$$
 \begin{aligned}
     H(s)-H(r)
          &=\int [s^2+|y-z|^2-r^2-|y-x|^2]D_y U_{r,x}D_yU_{s,z}\,d\mu .
 \end{aligned}                                                       \tag{4}
$$
用 (1) 与 $U_{r,x}$ 配对。梯度上的一次位置权由[环带 (4)](pole.md)和 $\beta<1$ 绝对可积，在等式中仍先用磁环再传图极限，远档尾和至多固定倍的 $\sum_R R^{2\beta-2}$。这一步须先取两速度之差，不能分成两个无穷远自配对。

## 球面坐标的误差

取零中心，$C=C_{r,0}$，$\rho(y)=r^2+|y|^2$，令 $\Pi_\rho$ 为 $L^2(\rho\,d\mu)$ 上到 $D\operatorname{Dom}\sqrt C$ 的正交投影。用
$$
        m(y)=\rho(y)^{-1}(2r y_1,2r y_2,2r^2).
$$
第三坐标已将常数一加回，故 $|m|^2=4r^2/\rho$，$m_iDU_r$ 均可在该空间取投影。则
$$
 \boxed{\begin{aligned}
       \sum_{i=1}^3\|(1-\Pi_\rho)m_iD U_r\|_\rho^2
                   &= r^2(2G(r)+rG'(r)),\\
       \frac{d}{dr}\big(r^2G(r)\big)&\ge0 .
 \end{aligned}}                                                     \tag{5}
$$
先核对投影公式。前两项的投影为 $2r D C^{-1}J_iU_r$，第三项为 $2r^2 D C^{-1}AU_r$。以任意型域向量的梯度作测试，先对磁环作微分配对再传极限，因 $m_iD$ 从物理型域至加权空间连续。由 (2)，
$$
        G'(r)=-4r(AU_r,C^{-1}AU_r).
$$
对水平的一项有 $2(J_i U_r,\partial_{x_i}U_{r,x}|_{x=0})=G(r)$。确实 $\Lambda$ 对 $U_{r,x}-U_{r,0}$ 的读数恒为零，沿 $x_i$ 两次微分 (1) 或 (2)，给
$$
           0=4(U_r,J_i\partial_{x_i}U_{r,x}|_{x=0})
                                     -2(U_r,AU_r).
$$
故前两份投影平方和恰为 $2r^2G(r)$，第三份为 $-r^3G'(r)$，未投影三份平方和为 $4r^2G(r)$，证 (5)。

另有 $\mathscr Y_r=(\partial_r^2+r^{-1}\partial_r+\Delta_x)U_{r,x}|_{x=0}\in\operatorname{Dom}B$，满足
$$
 \boxed{\qquad
          A\mathscr Y_r\perp\mathcal M,\qquad
          -\Lambda(\mathscr Y_r)=2(2G(r)+rG'(r))\ge0 .
           \qquad}                                                  \tag{6}
$$
$\mathcal M$ 是零高度磁线性闭张成。第一项因[磁配对 (1)](pole.md)及换元给
$$
                (A U_{r,x},\xi(f))
                    =\int\frac{f(y)}{r^2+|x-y|^2}\,d^2y .
$$
对每个 $y$，分母的倒数正是四维调和核，$r$ 是另两坐标的半径。第二项对 (3) 微分即得。$\mathscr Y_r$ 不可能对所有 $r$ 同时为零，因为 $r^2 G(r)\asymp1/(r g(r)^2)$ 在 $r\to0$ 时趋零而在 $r\to\infty$ 时发散。这说明即使已知 $A U_{r,x}$ 全部线性磁配对，向量本身的四维调和方程仍不成立。(5) 在纯幂、尺度律情形仍有正量，此处没有由它得到首态谱速度的单边判据。
