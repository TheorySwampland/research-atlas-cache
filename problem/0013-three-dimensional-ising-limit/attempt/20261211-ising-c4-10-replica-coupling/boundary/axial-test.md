# 零水平距离的局部高度检验

ising-10（t17r）内部稿，Lacia。沿用[两份热时 (6)](split.md#与真空扣项的精确差)、[斜切口 (1)–(2)](../orbit/section.md)及各自的候选输入。这里只用有限正高度。将磁质量导数的参考项消掉，可以在一个同高度点读 t16w 的线段密度。没有证明所需方向。

## 一个局部算子

令 $s,t>0$，$r=s+t$，$w=s/r$。写 $h$ 为水平位移向量，也可用其模，$R^2=r^2+|h|^2$。在水平径向函数上取
$$
   \delta_h F(s,t)=\left.\partial_{h_1}^2F(s,t,h)\right|_{h=0}
         =\lim_{|h|\downarrow0}|h|^{-1}\partial_{|h|}F(s,t,h).
$$
定义
$$
 \mathfrak T F=\partial_s\partial_t\left(\frac{F(s,t,0)}{st}\right)
                 -\partial_s\left(\frac{\delta_h F}{s}\right)
                 -\partial_t\left(\frac{\delta_h F}{t}\right).
$$
取真空扣项 $V$、逆质量迹横向积分 $L$ 与真面梯度投影的正余项 $\mathcal W$。按[两份热时 (6)](split.md#与真空扣项的精确差)的证明，令
$$
 \begin{aligned}
    F(s,t,h)&=V(s,t,h)-2L(s)-\mathcal W(s,t,h)\\
      &= 2rP_X(R,w)
           -st\int e^{i\mathbf p\cdot h-rE}
                       \frac{m^2}{E^2}\,d^2\mathbf p\,d\rho_X(m),
      \qquad E=\sqrt{|\mathbf p|^2+m^2}.
 \end{aligned}                                                     \tag{1}
$$
这里的 $L(s)$ 也依赖于其余几何参数。上一稿的水平变换在 $p>0$ 说明，本式则直接在位置中成立。投影项的两次分部在小圆的边界至多付常数倍的
$\epsilon \int e^{-r\sqrt{\epsilon^2+m^2}}d\rho_X(m)$，此处对 $e^{-rE}$ 及其有界的一阶动量导数取界，故没有零动量附加分布。右边在 $s,t>0$ 和 $h=0$ 邻域光滑，由长度图上的热波界与参数微分得到。只需求整个第一行的导数。

则对任一磁接触参数 $a$，
$$
    \boxed{\qquad
       \mathfrak T F(s,t)
            =-\frac{2}{r^3}\partial_w^2P_X(r,w)
            =\frac{2}{r^2}\Lambda_{X,a}(r,s).
       \qquad}                                                      \tag{2}
$$
这里 $\Lambda_{X,a}$ 是 06 的线段分布，在开线段上按 t16w [单条线段 (1)](../../20261211-conformal-locality/light/single.md)取解析密度。因而在每条实际切线上只需
$$
                        \mathfrak T F(1/2,1/2)\le0                 \tag{3}
$$
就足以由 08 [线段中点检验 (1)](../../20261211-ising-c4-08-even-spectrum/cluster/heat.md#两个单值条件)接回完整 C。反向在固定点线段内密度为零。本式不要求逐切线的二点已纯幂，也不要求首谱点恒定。

## 两项的消去

对 $F=st A$ 直接有
$$
       \mathfrak T F=\partial_s\partial_t A(s,t,0)
                         -(t\partial_s+s\partial_t)\delta_h A.
$$
先看 (1) 末项，略去负号，将两份高度的乘积提出，余下为 $A(r,h)$。$\partial_r^2 A(r,0)=\int m^2 e^{-rE}d^2\mathbf p\,d\rho_X(m)$。由旋转对称，
$$
  r\partial_r\delta_h A
     =\frac r2\int |\mathbf p|^2
                    \frac{m^2}{E}e^{-rE}\,d^2\mathbf p\,d\rho_X(m).
$$
右边正好等于 $\partial_r^2 A(r,0)$。逐 $m$ 作变量替换 $|\mathbf p|d|\mathbf p|=E\,dE$ 后，所需等式为
$$
  \frac r2\int_m^\infty (E^2-m^2)e^{-rE}dE
                      = \int_m^\infty E e^{-rE}dE ,
$$
由分部积分成立。

对首项令 $H(R,w)=P_X(R,w)/(w(1-w))$。则 $A=2H(R,w)/r$，$\delta_h A=2H_r(r,w)/r^2$。用
$$
 \begin{aligned}
    t\partial_s+s\partial_t&=r\partial_r+(1-2w)\partial_w,\\
    \partial_s\partial_t
       &=\partial_r^2+\frac{1-2w}{r}\partial_r\partial_w
           -\frac{1-2w}{r^2}\partial_w
           -\frac{w(1-w)}{r^2}\partial_w^2
 \end{aligned}
$$
得所有 $r$ 方向导数精确相消，余下
$$
      \frac{2}{r^3}
          \big[2H-2(1-2w)H_w-w(1-w)H_{ww}\big]
       =-\frac{2}{r^3}\partial_w^2P_X(r,w).
$$
证 (2)。

## 双线性型的读法

若一份水平平移、转动不变的实对称双线性型 $N$ 可以在两侧取正高度磁点预测及以下导数，记 $F_N(s,t,h)=N(u_s,\tau_h u_t)$，$u_s=u_s^0$。定义 $a_s=(A+1/s)u_s$，本节 $A$ 为物理能量生成元，$\partial_i$ 表预测的水平平移导数。则
$$
 \begin{aligned}
       st\,\mathfrak T F_N
          &= N(a_s,a_t)
                -s N(\partial_1u_s,\partial_1a_t)
                -t N(\partial_1a_s,\partial_1u_t),\\
       c^2\,\mathfrak T F_N(c,c)
          &= N(a_c,a_c)
                 -c\sum_{i=1}^2N(\partial_i u_c,\partial_i a_c).
 \end{aligned}                                                      \tag{4}
$$
只需 $\delta_h F_N=-N(\partial_1u_s,\partial_1u_t)$ 及 $\partial_s u_s=-A u_s$。特别地 (4) 对 $\mathcal W$ 的投影余项可按差商解释。这里没有对横向逆迹 $L$ 单独预设真面型或非负性。即使 $N$ 非负，(4) 的第二项也缺少一般的比较方向。

## 只消去真空乘法会留下什么

仍在竖直两点 $(0,0),(r,0)$ 上，以 $Z_j(s,t)$ 记
$$
     \int_{\mathbb R^2}|y|^j
          \langle\Theta(s,y)X(0,0)X(r,0)\rangle\,d^2y ,
                       \qquad j=0,2 .
$$
写 $\mathcal L(s,t,h)=L(s)$，保留两端参数。设
$$
     D=s\partial_s+t\partial_t,\qquad
     U=t\partial_s+s\partial_t,\qquad
     H=\partial_s-\partial_t,\qquad \sigma=st .
$$
下面的两个式子指出局部检验的具体限制，
$$
 \boxed{\begin{aligned}
    r^2\mathfrak T\mathcal L
       &=-Z_0-\Lambda_{X,a}(r,s)
                          -\frac{1}{2\sigma}(U-r^2/\sigma)Z_2 ,\\
    r^2\mathfrak T(V-\mathcal W)
       &=-2Z_0-\frac{1}{\sigma}(U-r^2/\sigma)Z_2 .
 \end{aligned}}                                                     \tag{5}
$$
因此在这个局部算子下，真空乘法减位置余项的读数由两份竖直迹矩给定。若再对逆质量积分用一次线段分布式，两份迹矩全消，线段密度恰由逆质量项带回。这种消去自身不给 (3) 的符号。

证明。先在 $s,t>0$ 作分布。以 $\lambda=h_1/r$、$h_2=0$、$b=\sqrt{1+\lambda^2}$。将两磁点的连线转到竖轴，原切面变为 $z=b s+\lambda y_1$，面积元变为 $b\,d^2y$。按 06 [线段延拓 (1)、(5)](../../20261211-c4-06-exterior-response/filter/segment.md)的三维分布 $Q$，记 $Q_u(z,y)$ 为竖直距离 $u$ 的两磁点之间的核。于是
$$
             \mathcal L(s,t,(\lambda r,0))
                        = b\int Q_{br}(bs+\lambda y_1,y)\,d^2y .
$$
此式可对 $(r,s)$ 作紧支测试，换变量 $(r',s')=(br,bs+\lambda y_1)$，因而对有界 $y$ 不须把 $Q$ 限制到一张曲面。在 $\lambda=0$ 微分两次，写 $\mathcal L_0=\mathcal L(s,t,0)$，得到
$$
 \begin{aligned}
       r^2\delta_h\mathcal L
           &=(1+D)\mathcal L_0
                    +\int y_1^2\partial_z^2 Q_r(s,y)\,d^2y\\
           &=(D-1)\mathcal L_0+\tfrac12 Z_2 .                       \tag{6}
 \end{aligned}
$$
这里用 $\partial_z^2 Q_r=\langle\Theta XX\rangle+
   \Lambda_{X,a}(r,z)\delta_0(y)-\Delta_y Q_r$。二次权在轴上为零，径向性给 $Z_2/2$，横向分部给 $-2\mathcal L_0$。

说明远端。对 $r$ 在正紧段，$|y|=d$ 充分大，$|z|\le C d$，在该点半径 $c d$ 的球上有 $|Q_r|\le C d^{-1-2\alpha}$，$|\langle\Theta XX\rangle|\le C d^{-3-2\alpha}$，应力点再求一次导数多得 $d^{-1}$。用[斜切口稿的混合界](../orbit/section.md#投影应力的三个方程)与[分离应力导数](../../20261211-conformal-locality/local/point.md)，再将球缩为单位球，对 $\Delta Q_r=\langle\Theta XX\rangle$ 用内点估计，可将 $d^j\partial_z^j Q_r$ 用 $C d^{-1-2\alpha}$ 上盖，$j=1,2$。例如将右端乘内部光滑截断取 Newton 势，二阶导数的核扣掉点值后按 Lipschitz 界可积，余下调和部分用小球导数上盖。先换元 $r'=br$ 把该参数的导数移到测试上，$bs+\lambda y_1$ 的导数至多损失 $C d$。于是二次微分的远端可积，因为 $2\alpha>1$。横向分部可先在半径 $D_0$ 截断，作用于二次权乘截断的二阶导数一致有界，远端误差同样趋零。没有要求 $\int |y|^2 |Q_r|\,d^2y$ 收敛。

最后 $H^2\mathcal L_0=Z_0+\Lambda_{X,a}(r,s)$。这是[斜切口 (5)](../orbit/section.md#端点不另设边界条件)前一式在开段的读法。由
$$
 \begin{aligned}
   \sigma\mathfrak T\mathcal L
      &=\partial_s\partial_t\mathcal L_0
                      -\sigma^{-1}(D-1)\mathcal L_0
                      -(U-t/s-s/t)\delta_h\mathcal L,\\
   r^2\partial_s\partial_t&=U(D-1)-\sigma H^2,\\
   (U-t/s-s/t)r^{-2}&=r^{-2}(U-r^2/\sigma)
 \end{aligned}
$$
代入 (6) 得 (5) 首式，再由 (2) 得次式。最后一行按算子合成。竖直迹矩及其所用导数在正高度内连续，可先按分离磁滑动和点壳代表取导数，远端保持可积。内段密度解析。故两行有相应的连续代表。

## 正余项本身不能定号

上面的 $\delta_h$ 在任一水平位移 $h$ 取 $|h|^{-1}\partial_{|h|}$，相应算子写 $\mathfrak T_h$，保留 $F/(st)$ 一项在同一 $h$ 的值。则还有
$$
         \boxed{\qquad
             \mathfrak T_h F(s,t,h)=-2r^{-3}\partial_w^2P_X(R,w).
                  \qquad}                                          \tag{7}
$$
对首项，在高度微分时保持 $h$ 固定，写 $A=2H(R,w)/r$，有 $\partial_r A=r\delta_h A-A/r$，再微分得 $\partial_r^2 A=r\partial_r\delta_h A+2A/r^2$。代入 (2) 前述计算，所有径向导数照样消去。参考项是下述更一般的零读数的一例。

设 $a,b>0$ 为两个质量，$p=|\mathbf p|$，$E_a=\sqrt{p^2+a^2}$，$E_b$ 类同。水平变换下
$$
       \widehat{\delta_h G}(p)=-\int_p^\infty q\,\widehat G(q)\,dq .
$$
对光滑快降的径向核，由 $h_i\delta_h G=\partial_{h_i}G$ 变换后径向积分得到。取 $\widehat G(p)=e^{-sE_a-tE_b}$。则
$$
    \partial_p\left[(E_a+1/s)(E_b+1/t)\widehat G(p)\right]
         =-p [s(E_b+1/t)+t(E_a+1/s)]\widehat G(p).
$$
故 $\mathfrak T_h G=0$。也允许一阶或多阶质量导数。对 $a=b=m$ 两槽各作一次独立的质量导数，给 (1) 末项的被积核。对 $m$ 的积分用正高度及 $m/E\le1$ 控制，$h=0$ 可由水平二阶导数上盖通过。这完成 (7)。

在此处可具体排除一种仅用逐动量正性的办法。令 $\varphi(s,t,h)$ 光滑实、关于 $s,t$ 对称、水平径向，高度支在正紧段内，水平 Schwartz。假如对每个连续的实对称核族 $N_p(s,t)$，各自为正半定核，在 $p$ 离零的紧段内光滑紧支，都有
$$
          \int\varphi(s,t,h)
             \mathfrak T_h\left[\int e^{i\mathbf p\cdot h}N_p(s,t)
                                                   d^2\mathbf p\right]
                                         ds\,dt\,d^2h\ge0 ,
$$
则每一次这样的检验均为零。反向符号同理。此限制针对任意逐动量正半定核的上盖，不排除使用真实磁核的特殊性质。

确实，先按 $s,t$ 分部，所测为
$$
     (2\pi)^3\int_0^\infty p\,dp\iint M_p(s,t)N_p(s,t)\,ds\,dt,
     \quad
     M_p=\frac{\partial_s\partial_t\widehat\varphi(p)}{st}
       -\left(\frac{\partial_s}{s}+\frac{\partial_t}{t}\right)
                          \int_0^p q\,\widehat\varphi(q)dq .
$$
分母在相应微分之后相乘。用窄动量片及 $N_p$ 的一维外积，$M_p$ 对每个 $p>0$ 在共同的高度紧段上给正半定积分算子。$M_p$ 一致有界，故即使 $N_p=e^{-sE_a-tE_a}$ 在 $p$ 无截断，上式积分仍绝对收敛。由前面零读数，固定 $a>0$ 得该正算子的积分为零，从而每个 $p>0$ 下 $e^{-sE_a}$ 都在其核中。此处先用 $p$ 的连续性。对所有 $a>0$ 取闭张成，由 Laplace 唯一性得到整段高度空间，故 $M_p=0$。于是若要将 (4) 中真面位置余项的正性直接用于定号，还需要该核的额外约束。
