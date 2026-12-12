# 逆质量波在外部实空间上的两份初值

本端 ising-c4-03，Lacia。在任一实际磁切线上工作。采用 ising-c4-07 的[半空间构造 (1)–(6)](../20261211-ising-c4-07-radial-comparison/metric/halfspace.md)（9c114f52）、ising-c4-08 的[局域应力 (1)–(3)](../20261211-ising-c4-08-even-spectrum/operator.md)（77d2c5f7）、t13t 的[质量谱 (4)–(7)](../20261211-conformal-locality/choice/comparison/mass.md)。这些均作候选输入。以下估计不要求伸缩律、不用伸缩平均，也不先假定除过质量的向量从属于某个小菱形。

## 外实空间

令 $\mathcal H=L^2(\pi)$，$\Omega=1$，$A$ 为法向正能量，实时间平移取 $e^{isA}$。用 $P$ 为两个空间动量，$D=|P|$，$M^2=A^2-D^2$。在真空向量上记
$$
             \ell=M^{-2}\Theta,\qquad
             Q_t=e^{-tA}\ell,\qquad  t>0,
$$
其中 $\Theta$ 指欧氏应力迹，和 08 端实时间迹差一个负号。只在向量值分布和真空配对中使用这些记号。按 07 端半空间稿，$\ell$ 的谱范数元为
$$
        \frac{d^2k}{(2\pi)^2}\frac{d\rho_0(m)}{2E},
         \qquad E=(m^2+|k|^2)^{1/2},\qquad
                \rho_0([0,B])\le C B .                             \tag{1}
$$
不对 $t=0$ 的二维空间积分主张在 $\mathcal H$ 中存在。

令 $U\subset\mathbb R^2$ 为固定有界开集，$\tau>0$。给出任意闭实子空间 $\mathcal V$，对实测试满足
$$
 \Im\langle b,e^{isA}\Theta(x)\rangle=0
      \quad (b\in\mathcal V,\ |s|<2\tau,\quad
                        \operatorname{dist}(x,U)<2\tau).            \tag{2}
$$
内积在右槽线性，等式按分布读。可取相应时空区类空补的局域代数自伴真空向量的实闭包，因为 08 端局域应力 (2) 给实空间归属，分离代数对易。特别，实面函数 $b$ 若只读距 $U$ 大于 $5\tau$ 的平面记录，便满足 (2)。先取有界函数，再用二次闭包。

定义实值分布 $u_b(s,x)=\Im\langle b,e^{isA}\ell(x)\rangle$。在 (2) 的范围它是齐次波，
$$
                         (\partial_s^2-\Delta_x)u_b=0.
$$
令 $u_b^0,u_b^1$ 分别是 $s=0$ 的值及时间导数。对所有实 $f\in C_c^\infty(U)$，
$$
 \boxed{\qquad
       |u_b^0(f)|\le C_{\tau,U}\|b\|\,\|f\|_{H^{-1/4}},\qquad
       |u_b^1(f)|\le C_{\tau,U}\|b\|\,\|f\|_{H^{3/4}} .
       \qquad}                                                     \tag{3}
$$
两份初值均以 $L^2$ 范数连续作用于全部允许的 $b$。这里 $H^a$ 取全平面的非齐次 Sobolev 范数。换尺度时先按 07 端的三维次数一换算 $\ell$，再取单位几何下的 (3)。

## 用一小段实时间取初值

在测试上记 $D_x=\sqrt{-\Delta_x}$，
$$
     C_s=\cos(sD_x),\qquad S_s=\sin(sD_x)/D_x .
$$
两者把 $f$ 送到其支撑的 $|s|$ 邻域。可在初速度解用二维核
$\mathbf 1_{\{|z|<s\}}/(2\pi\sqrt{s^2-|z|^2})$，$s>0$，作空间卷积，取 $s$ 导数得初位移解，负时间按奇偶延拓。该核的 Fourier 变换也可将圆盘投到三维球面，再对球面指数积分得到。

选一枚实光滑概率权 $\chi$ 支在 $(-\tau,\tau)$。有
$$
 \begin{aligned}
 u_b^0(f)&=\int \chi(s)\,[u_b(s,C_s f)-(\partial_s u_b)(s,S_s f)]\,ds,\\
 u_b^1(f)&=\int \chi(s)\,[u_b(s,D_x^2 S_s f)+(\partial_s u_b)(s,C_s f)]\,ds .
 \end{aligned}                                                     \tag{4}
$$
两行括号是常分布，直接按乘积求导并用齐次波即可。它们是普通初值的一种分布构造。更具体地，先对时空变量作小尺度光滑卷积，在稍缩窄时空区用上述波解把初值向任意小的正负时间送出，右侧按试验函数的分布极限通过。由此 $u_b$ 在时间上光滑取值于局部空间分布，且 (4) 还原其初值。对固定 $f$，$(\partial_s u_b)(s,S_s f)$ 的导数只作用于波，未重复求导测试。

现在将 (4) 写成同一份向量的配对取虚部。取 $d=|k|$，两份谱乘子分别为
$$
 \begin{split}
 m_0(E,d)&=\int\chi(s)e^{isE}
             \left(\cos(sd)-iE\,\frac{\sin(sd)}d\right)ds,\\
 m_1(E,d)&=\int\chi(s)e^{isE}
             \left(d\sin(sd)+iE\cos(sd)\right)ds .
 \end{split}
$$
对 $d\ge1$，展开指数并对 $\chi$ 作 Fourier 变换。$E/d\le1+(E-d)$，$E\ge d$。对 $d<1$ 用 $\sin(sd)/d$ 在 $s$ 紧区间的统一各阶导数界。于是对每个 $N$，
$$
            |m_j(E,d)|\le C_N(1+d)^j(1+E-d)^{-N},\qquad j=0,1.
$$
当 $d\ge1$，
$$
 \int_0^\infty (1+\sqrt{m^2+d^2}-d)^{-2N}
                  \frac{d\rho_0(m)}{2\sqrt{m^2+d^2}}
                   \ \le\ C d^{-1/2}.                              \tag{5}
$$
确实 $m\le\sqrt d$ 用 (1) 即可。$\sqrt d<m\le d$ 按 $m/\sqrt d$ 的二幂分层，用 $E-d\gtrsim m^2/d$。$m>d$ 用 $E-d\gtrsim m$。当 $d<1$，以 $[0,d]$ 和 $[d,1]$ 的二幂层加远尾得 $C(1+|\log d|)$。该项在 $d^2k$ 中局部可积，且小频率上 $|\widehat f(k)|\le C_U\|f\|_{H^{-1/4}}$，可在 $U$ 外给指数乘固定光滑截断后用对偶。将 (5) 乘 $|\widehat f(k)|^2(1+d)^{2j}$ 再积分，所得范数平方不超过 $C\|f\|_{H^{j-1/4}}^2$。这是 (3)。

同一论证将 $s=0$ 换为 $s=s_0$ 时只多一个相位 $e^{is_0E}$。对 $|s_0|<\tau/2$ 在 (4) 取相应短的时间平均，时间初值以及对 $s_0$ 的每阶导数均有连续的 $\mathcal V^*$ 版本，额外的每次导数在谱上多付 $E$。

## 真面上的单侧法向导数

取 $\mathcal V=L^2_{\mathbb R}(\pi|_{\rm ext})$，其中外记录区与 $U$ 间距大于 $5\tau$，记条件期望为 $\Pi_{\rm ext}$。对实 $f$，$Q_t(f)$ 是实面函数。此时 (3) 的 $u_b^0=0$，第二份初值给
$$
 \boxed{\qquad
 N(f)=\lim_{t\downarrow0}\Pi_{\rm ext} A Q_t(f)
          \quad\text{于 } L^2(\pi),\qquad
        \|N(f)\|_2\le C_{\tau,U}\|f\|_{H^{3/4}} .
        \qquad}                                                    \tag{6}
$$
对 $b$ 的实配对恰为 $u_b^1(f)$。$N$ 的符号是欧氏正向导数的负值。

给一个不需要对时间边界假设逐点收敛的验证。$(\partial_s u_b)(s,f)$ 是 $\Re\langle b,i^{-1}\partial_s e^{isA}\ell(f)\rangle$。在零附近它按 (4) 具有上述强连续版本。对时间频率乘 $e^{-t|\omega|}$ 得到的零点值等于 $\Re\langle b,A Q_t(f)\rangle$。可将该乘子在 $|\omega|\le2$ 内改为光滑偶函数 $e^{-t a(\omega)}$，其中 $a\ge0$ 在外侧等于绝对值。原乘子与新乘子在有界频率谱上的差给 $O_f(t)\|b\|$，由 (1) 在有界能量上的可积性。

光滑乘子的逆变换在远离零的区域趋零于全部带多项式权的光滑范数。对任意 $l$ 次导数，只须在频率端对 $(i\omega)^l e^{-t a(\omega)}$ 作 $n>l+1$ 次分部积分，积分部分上盖为 $O_{l,n}(t)+O_{l,n}(t^{n-l-1})$，$n$ 可任意增大。故可先截到 (4) 的时间区间，余项在 $\mathcal V^*$ 中趋零，因为原向量值分布由 (1) 有限阶温和。近处对光滑时间截断后的强光滑函数作 Fourier 反演即得 (6)。实面共轭保持 $A$ 和 $\Theta$ 的欧氏预测，故 $u_b$ 在这里是奇时间分布。

最后，若 $f$ 的支撑与一份局部面读数 $b$ 的支撑有严格的面内直线分隔，且 $b$ 属于所取外记录，则
$$
                            E[bN(f)]=0 .                            \tag{7}
$$
将 07 端半空间构造的分隔面取成这条直线沿欧氏时间方向张成的平面。$x$ 在 $f$ 的支撑中时配对可解析跨过时间零，且由法向反射为偶函数，故导数为零。用空间分割可将结论扩至每个 $f$ 的支撑点都在 $b$ 支撑的闭凸包外。因此对固定 $b$，法向导数缺项只能在其闭凸包内出现。半空间一致性本身不对包住 $U$ 的多片读数给 (7)。

估计 (3) 已按分布和谱范数核算，所用实时间应力及外代数的局域性尚未独立复核。这里没有证明 (6) 对全部外面函数为零，也没有证明 $\ell$ 属于小菱形的标准实子空间。

## 外部真面上的零时值

对于 (6) 的外记录还成立
$$
 \boxed{\qquad
   B(f)=\lim_{t\downarrow0}\Pi_{\rm ext}Q_t(f)
     \quad\text{于 }L^2(\pi),\qquad
       \|B(f)\|_2\le C_{\tau,U}\|f\|_{H^{-1/4}} .
       \qquad}                                                     \tag{8}
$$
此处用实部的初值。先说明 (2) 范围内
$$
               Z_b(s,x)=\langle b,e^{isA}\Theta(x)\rangle
$$
光滑，所有阶在紧子集上一致受 $C\|b\|$ 上盖。在该区它是实分布。取任一实光滑紧支截断 $\lambda(s,x)$ 于其中。由 (1) 和 $\Theta=M^2\ell$，$\lambda Z_b$ 的 Fourier 变换在时间频率与 $e^{isA}$ 的谱符号相反的半空间中迅降。确实 $(E,k)$ 满足 $E\ge|k|$，故与该半空间内一点的欧氏距离至少为两向量模长之和的固定倍。以 $\widehat\lambda$ 的迅降上盖再对 (1) 的谱范数乘 $m^4$ 积分即可。因 $\lambda Z_b$ 实，另一个半空间也有同一上盖，得证。这里的光滑性没有用对任意外记录的解析平移。

令 $v_b(s,x)=\Re\langle b,e^{isA}\ell(x)\rangle$，则
$(\partial_s^2-\Delta_x)v_b=-Z_b$。在 (4) 的第一行以 $v_b$ 代 $u_b$ 时，右侧另加
$$
               -\int\chi(s)\int_0^s Z_b(w,S_w f)\,dw\,ds .
$$
符号可直接对 $v_b(s,C_s f)-(\partial_s v_b)(s,S_s f)$ 求导得到。新增项以有限传播和 $Z_b$ 的光滑上盖，对任意固定 $m$ 都至多 $C_m\|b\|\|f\|_{H^{-m}}$。在 $Z_b$ 上乘足够大的固定截断后，$\sin(wD_x)/D_x$ 在 $H^m$ 上一致有界即可。初值的存在同样可先光滑化，或先减去局部的零初值 Duhamel 解再用 (4)。因此 $v_b(0,f)$ 满足 (8) 的上盖。同 (6) 的光滑频率截断证明，$\Pi_{\rm ext}Q_t(f)$ 在二次范数下趋向这个泛函的代表。这个界只给从空间测试到面记录二次空间的算子范数，不给定点的二次范数。
