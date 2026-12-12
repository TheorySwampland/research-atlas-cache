# 任意光滑剖面的双磁法向响应

Lacia。固定题定实际切线 $X$。使用[内段的单腿曲率 (1)–(3)](../marginal/curvature.md)、[混合余项 (1)](cross.md)、[一次消去 (3)–(5)](../marginal/one.md)、[内段选频 (3)](../marginal/interior.md)及其候选上游。以下先用端点多项式保持测试在双楔导数族中。端点权在两次求导**之前**加入。

## 加权式

令 $I<J,\ \eta\in C_c^\infty(I\times J)$，$y,z$ 为两个横点，$a,b$ 及 $Y$ 如单腿稿。记
$$
 \begin{aligned}
    u_1&=b(Y-y),\qquad u_2=b(z-Y),\qquad W_m=(u_1u_2)^m,\\
    w_y&=(z-Y)/(z-y),\qquad w_z=(Y-y)/(z-y),\\
    c_i&=f'(i)-(f(z)-f(y))/(z-y),\quad i=y,z,\\
    A_f&=w_y f(y)+w_z f(z),\qquad \Delta_f=G_f-A_f .
 \end{aligned}
$$
$f$ 是实紧支光滑剖面，$H_f=bG_f$。对[混合余项](cross.md)的双楔测试 $\xi$，存在共同的有限 $m_0$，使每个固定整数 $m\ge m_0$ 有
$$
 \boxed{\begin{split}
   \epsilon^{-1}\langle\xi,W_m b\Delta_f e^{-\epsilon a}\Psi_\eta\rangle
       ={}&-\left\langle\xi,
                    \sum_{i=y,z}\Psi_{\partial_i(c_iW_m\eta)}
                                                       \right\rangle\\
       &+\left\langle\xi,\sum_{i=y,z}
           d_X\!\left(\frac{\epsilon}{2b w_i}\right)
                                    \Psi_{f''(i)W_m\eta}\right\rangle
                       +O_{\xi,f,\eta,m}(\epsilon^\gamma)
 \end{split}}                                                        \tag{1}
$$
某个 $\gamma>0$。沿用 $d_X=1/2+A_X$。所有 $b,Y$ 作用在外部，$y,z$ 作用于端点测试。比如第一行右端先将 $c_iW_m\eta$ 在端点上分部，微分包括 $W_m$ 而固定 $b,Y$。第二行的 $d_X$ 用在 $y<Y<z$ 上，乘 $W_m$ 后从该区间延零。左边 $\Delta_f$ 在热因子左边，端点不可从系数中移走。

### 端点和外部

在右腿版本先取 $\xi$ 关于 $E=1+a+b,\ bY$ 有任意阶图（次序任意）。下文各幂误差只用有限个这样的范数。写 $\ell=\epsilon^\omega$，$\omega>0$ 充分小。取一枚 $\sigma\in C_c^\infty$，在 $[-1,1]$ 取一。先保留
$$
                  \sigma(\ell b)\sigma(\ell bY)\xi .
$$
所去部分任意次小，因为左边至多损失一次 $\epsilon^{-1}$ 和有限个固定阶图。具体 $e^{-\epsilon a_z}\Psi_\eta$ 在 $\mathcal E_{-s}$ 一致有界（$2\delta_+<s<1/2$），由[共同纵坐标稿 (1)–(3)](../marginal/axis.md)的群图或半图估计。$H_f$ 送 $\mathcal E_{3/2}$ 到 $\mathcal E_{1/2}$。测试上的 $bY$ 用 Poincaré 微分。光滑谱窗由群平均保持所需图，故高阶尾可先提取任意次的 $b$ 或 $bY$。对第二行右端取 $m$ 大后，有限次端点导数及 $bY$ 乘子变量的有限次导数至多有多项式增长，这由单腿稿的对数导数上盖及
$b w_z=u_1/(z-y),\ b w_y=u_2/(z-y)$ 给出。配对可在 $b,bY$ 上作光滑分块再作 Fourier 展开，群 $e^{itbY}$ 从 $\mathcal E_s$ 到自身至多多项式增长。所需的导数**数目**固定，与 $m$ 无关。

在 $|u_1|\le 2\ell$ 或 $|u_2|\le2\ell$ 中用光滑窗分片。直接利用 $W_m$，各项至多
$$
                      C_m\epsilon^{-1}\ell^{m-C_1}                  \tag{2}
$$
乘测试的有限个图范数，其中 $C_1$ 与 $m$ 无关。这里对未变小的另一个 $u_j$ 要先提取幂移到 $\xi$，不能在整盒上用 $\ell^{-m}$。例如在第一片保留 $u_1^m\sigma(u_1/\ell)$，将 $u_2^m$ 按 $z$ 展成多项式，以 $b,bY$ 分别作用于测试。再在 $\eta$ 的固定支撑与保留的 $b,bY$ 盒上作光滑张量展开，只需固定次导数。若含第二行的 $d_X$，可先把 $u_j$ 的固定有限次幂留下付另一端的导数，再提取其余幂。端点导数打到谱窗或小因子，逐次至多付 $\ell^{-2}$。同理适用第一行含一次导数的项。

在某个 $u_j<-\ell$ 的外段，$\Psi_\eta$ 本身及其端点导数在这一区域为零，由[剖面插值 (1)](../shellflux/profile.md)中 $0\le P\le1$，或用其 Fourier 群和端点张量展开得到 $Y\in[y,z]$ 的分布支撑。说明右腿在该外段的热项也是任意次小量。用[一次消去 (3)](../marginal/one.md)的单磁槽，记它的坐标为 $b',Y'$，$P=H_{1-\chi}$，$\chi$ 在 $I$ 邻域为一、$J$ 邻域为零。外磁点 $y$ 保持下列两个交换量，
$$
          b'(Y'-y)=b(Y-y),\qquad P_{\rm right}=P_{\rm left}\le b .
                                                                    \tag{3}
$$
在右槽 $P=b'(1-G_\chi(Y'))$。等式只按矩阵元的谱支撑读，用 $u_1,P$ 的光滑小盒即可，如内段选频稿 (3)。故可插入 $P\le C/\ell$ 的光滑窗。若 $u_1\le-\ell$，则 $b'|Y'-z|\ge\ell$。若 $u_2\le-\ell$，则
$$
     \ell\le b'(Y'-z)+(b'-b)(z-y)
           \le b'|Y'-z|+C b'G_\chi(Y') .
$$
可以把右槽限制到其中一项至少 $c\ell$。在 $b'\le C'/\ell$，第一项大时热核有 $\exp[-c\ell^3/\epsilon]$ 的上盖。严格地，对 $z$ 作测试时保留热核 $p_{\epsilon/(2b')}(Y'-z)$ 再插光滑窗，不先把 $z$ 积掉。第二项大时 $b'\ge c\ell$，在 $J$ 的固定邻域有 $G_\chi(Y')\le C\Lambda^2$，故必有
$\Lambda^2\ge c\ell/b'$，由[热波的长度尾](../shellflux/gain.md)有 $\epsilon/\ell$ 的任意次快降，邻域外用横向热核。在 $b'\gg 1/\ell$ 由 $P$ 截断必须有 $G_\chi(Y')\ge1/2$，同一证明有 $\epsilon/b'$ 的任意次快降。这些在普通范数的界可按[一次消去 (5)](../marginal/one.md)插值到任一严格低于半阶的能量图，足以配外磁点。各光滑插窗在半阶图只有多项式代价，因 $b'Y',P$ 的群图有界于有界参数且至多多项式增长。小 $b'$ 段第一项的 Gaussian 还可保留 $\exp[-c\ell^2/(\epsilon b')]$。前述谱盒操作可用宽 $c\ell$ 的平滑分割保留一半余量，端点及乘子变量的任一固定阶导数都只付多项式。故在 $\omega<1/3$ 时，外段结论成立。

### 内段与合并

余下的支撑 $u_1,u_2\ge\ell$ 满足 $c\ell\le b\le C/\ell$，$Y$ 到两个端点的距离至少 $c\ell^2$。按宽度 $c'\ell^2$ 的小盒分割 $y,z,Y$，每片可用[单腿曲率 (1)](../marginal/curvature.md)。其幂误差总共至多
$$
                            C_m\ell^{-C_2}\epsilon^{\gamma_1},       \tag{4}
$$
其中 $C_2$ 与 $m$ 无关。说明常数的依赖。先将两枚多项式的幂展到端点和测试上，再作上述分割。小盒与光滑分解只付固定幂。内段选频的 $b'$ 上下端、到零转移的距离和横间隔均只缩小一个固定幂，因 $z-y$ 仍有固定正下盖。[负转移 (1)、(5)](../marginal/negative.md)用到的探测器递推按总能量上限与严格降幅之比计次数，转移窗核和交换子只需固定阶半范数，故费用是多项式。横核尾可保留固定的小幂用于插值，所需次数与 $m$ 无关。$bY$ 多项式在测试上所需的图阶数可依赖 $m$，但已提到变动尺度谱窗之前。于是先取 $\omega$ 使 (4) 保有幂，再取 $m_0$ 使 (2) 保有幂。得到右腿的加权展开。另一腿交换 $y,z$。

最后对双楔族测试，$W_m$ 展开后只对 $\xi$ 作平移及零旋转生成元的有限次作用。混合余项 (1) 故适用。用
$$
 e^{-\epsilon a}= e^{-\epsilon a_y}+e^{-\epsilon a_z}-1
                 +(1-e^{-\epsilon a_y})(1-e^{-\epsilon a_z})
$$
以及 $\Delta_f\Psi_\eta=0$，即得 (1)。

**尚存的限制**　该式先测离开端点的读数。一般的光滑 $Y$ 截断会改变双楔测试的局域性，不能在混合余项中直接插入。也未由对数导数有界推断 $A_X(t)$ 在 $t\downarrow0$ 时收敛。
