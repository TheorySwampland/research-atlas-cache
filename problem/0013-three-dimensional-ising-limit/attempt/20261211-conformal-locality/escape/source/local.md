# 低质量单磁源的局部弱零

采用[局域磁压缩 (1)–(3)](jet.md)、[单轴实空间及模生成元](../../disk/parallel.md#两个实定位)、02 [逐切线长度](../../../20261211-ising-c4-02-entropy/review/orbit.md)、08 [截锥剖面](../../../20261211-ising-c4-08-even-spectrum/ward/profile.md)及各自候选前提。楔、截锥及真局域的接口采用同一实际磁场网。若使用增广网的剖面，需要该网的实空间在相应区域有真磁局域实向量的稠密性，见下文的明确使用处。

## 条件和结论

写 $M$ 为质量、$J$ 为单磁等距、$\Lambda$ 为真实内部长度，$n_X(t)=t^{-1}K_X(1/t)$，$m_X(t)=\sqrt{n_X(t)}$。一列 $t\downarrow0$ 上令
$$
      W_t=J[\mathbf1_{m\le t}]/l_t,\qquad
                    l_t>0,\qquad n_X(t)=o(l_t).
$$
假定对某个 $\sigma<1/2$，有
$$
              \|(1+\Lambda)^{-\sigma} W_t\|\le C .
                                                                    \tag{1}
$$
则在每个固定 $L<\infty$，
$$
                  \boxed{\quad
                  \mathbf1_{\Lambda\le L} W_t\rightharpoonup0 .
                         \quad}                                     \tag{2}
$$
可将 $\mathbf1_{m\le t}$ 换成 $e^{-m^2/(4t^2)}$，或换成任意实函数 $f_t(m)$，满足每个固定 $j$ 有 $|f_t(m)|\le C_j(1+m/t)^{-j}$，并保持 (1)。这里的范数和弱收敛均允许在固定一枚实际切线上使用，不用磁权或伸缩不变性。

真正的局部估计是对每个固定截锥内部的 Poincaré 光滑局域实向量 $\Psi$，以及外变量 $b,k$ 的光滑紧支 $z$，$b>0$，有
$$
                       \langle z W_t,\Psi\rangle\longrightarrow0 .
                                                                    \tag{3}
$$
该估计在 $\|\Psi\|+\|B\Psi\|+\|b\Psi\|$ 有界、局域区域留在一个固定有界菱形内时一致，$B$ 是所用零轴的推进。它只需要局域实向量到截锥实空间的包含。

## 单截锥的图界

取零坐标 $2ab=k^2+M^2$，外测度 $db\,dk/b$，$Y=i\partial_k$。写
$$
       \mathcal Q=b(Y^2+\Lambda^2),\qquad
       \mathscr C=e^{i\mathcal Q}K(W),\qquad
       e^{isB}\xi(b,Y)=\xi(e^s b,Y).
$$
$K(W)$ 为纵向正半线对应的实楔空间，$\Delta_W=e^{-2\pi B}$。$\mathscr C$ 是纵向切口 $g(y)=y^2$ 的实截锥空间，允许一次固定比例的光轴换元。若 $\Psi\in\mathscr C\cap\operatorname{Dom}B\cap\operatorname{Dom}b$，则
$$
                  \|\sqrt{\mathcal Q}\Psi\|^2
                            \le\langle\Psi,B\Psi\rangle .
                                                                    \tag{4}
$$
确实先截 $Y^2+\Lambda^2\le L$，此投影保持楔实空间，因与推进、楔共轭对易，同样保持 $\mathscr C$。截后 $e^{-i\mathcal Q}\Psi$ 属于 $B$ 域及实楔，其 $B$ 期望非负，来自 $\|e^{-\pi B}\xi\|=\|\xi\|$ 和 Jensen。用 $B=-ib\partial_b$ 换回，再去截断即可。此处未假设一般局域向量的 $\Lambda$ 有紧支撑。

不妨 $0<\sigma<1/2$。由 (1)、(4)，对 $z$ 满足右端有限的任意外测试有
$$
  |\langle z W_t,\Psi\rangle|
       \le C_\Psi\|(1+b^{-\sigma/2})z\|_{L^2(db\,dk/b)} .
                                                                    \tag{5}
$$
因为对内部长度用 Cauchy，
$\min(1,b^\sigma)(1+\Lambda)^{2\sigma}\le C(1+b\Lambda^2)$。$C_\Psi$ 可由 (3) 所述共同图范数控制。

## 从空间动量回到外测试

先取尖截断。用[局域压缩 (1)](jet.md)的两份 Cauchy 数据，写
$$
       A_t^*(\mathbf p)=l_t^{-1}\int_{m\le t} A_m(\mathbf p)d\rho_X(m),
             \qquad
       B_t^*(\mathbf p)=l_t^{-1}\int_{m\le t} B_m(\mathbf p)d\rho_X(m).
$$
它们的空间逆 Fourier 变换均支在固定紧盘内，下面证明在温和分布中有界。对 Schwartz 测试 $\varphi(\mathbf p)$，由 $A_m,B_m$ 的表达及 $d^2\mathbf p/E_m=db\,dk/b$，只需估计 $\xi_m$ 与下列外波的配对及其共轭，
$$
      z_m(b,k)= E_m(\mathbf p_m)^h\,\varphi(\mathbf p_m),\qquad
       h=0,1,\qquad
       \mathbf p_m=((a-b)/\sqrt2,k),\quad a=(m^2+k^2)/(2b).
$$
空间反射和复共轭可吸收入 $\varphi$。此处 $z_0$ 满足 (5)，因为
$$
  |z_0|\le C_N(1+b+k^2/b)^{-N},\qquad
  |z_m-z_0|\le C_N(1+b+k^2/b)^{-N}\min(1,m^2/b)
                                                  \quad(m\le1).
$$
常数只付固定 Schwartz 半范数。确实沿 $m^2$ 积分时 $a+b$ 只增大，且 $|\mathbf p_m|\ge E_m-1$。令 $k=\sqrt b\,v$，在 $b\le1$ 上 (5) 的平方仅须积 $b^{-1/2-\sigma}$，差的普通范数平方至多
$$
            C\int_0^\infty b^{-1/2}\min(1,m^4/b^2)db\le C' m .
$$
因此换成 $z_0$ 后的磁配对由 (5) 支付，更换费用至多
$$
                C_\varphi\|\Psi\|\,t^{1/2}m_X(t)/l_t=o(1),
$$
因为 $m_X(t)\ge c t^{\delta_+}$，$\delta_+<1/4$。这证明温和分布界。

由支撑在同一紧盘，$A_t^*,B_t^*$ 作为整个复空间动量的全纯函数在每个紧集上有共同上盖。具体地仍用固定紧支窗乘指数作测试。另一方面由[全部 Taylor 系数 (2)](jet.md#结论)，任何固定阶的零点导数至多
$C_{j,R}n_X(t)\|\Psi\|/l_t$，趋于零。故这两个全纯函数在复紧集上连同每个固定阶导数都趋于零。这个紧性步骤允许每个阶数有不同且未知的常数。

对 (3) 的固定光滑紧支 $z(b,k)$，在空间动量中积分时，用 $b_0(\mathbf p)$ 代替 $b_m(\mathbf p)$，并用 $E_0$ 代替 $E_m$。测试的支撑在 $b$ 正紧段、$k$ 紧段，对小 $m$ 对应同一空间紧环，离开 $\mathbf p=0$。因此测试改动费用由 $C t^2 m_X(t)\|\Psi\|/l_t$ 控制，余下正是 $A_t^*,B_t^*$ 的固定紧环配对。这就证明 (3)。

对一般 $f_t$，以上 $t$ 上盖在各质量带 $2^j t$ 上乘任意 $C_N 2^{-jN}$，$j\ge0$，以滑动幂求和。在 $m>1$ 用[局域压缩稿](jet.md#支撑和各阶普通界)的普通多项式上盖和磁谱增长即可。空间外波 $z_m$ 此时也仅付 $m$ 的固定多项式，由 $a+b\lesssim m+|\mathbf p_m|$。以上证明不变。

## 用纵向实测试去掉图范数

对实光滑紧支 $f(Y),\varphi(v)$，令 $z(b,Y)=ib\widehat\varphi(b)f(Y)$，$\widehat\varphi(b)=\int e^{ibv}\varphi(v)dv$。它满足 (5)，故由逼近也有 (3)。对 $\Psi\in\mathscr C$ 考察实线性泛函
$$
                    \Im\langle z W_t,\Psi\rangle .
$$
取 $L^2>\sup\operatorname{supp}\varphi$，其值不变地可用 $\mathbf1_{\Lambda\le L}W_t$ 替代 $W_t$。确实楔反酉在 $b,Y$ 上逐点保持内部实结构，磁波及长度截断均实。在被去掉的部分乘 $e^{-i\mathcal Q}$，对应的纵向测试平移到 $v<0$。故这部分在 $\mathscr C$ 的辛正交补，见[同轴实支撑 (5)](../../disk/parallel.md#两个实定位)的实楔计算。先截有限 $Y,\Lambda$ 再取普通范数极限即可。于是这些泛函在整个 $\mathscr C$ 上有共同**普通范数**上盖，来自 (1)。

这里使用 $\mathscr C$ 由截锥内部的真实局域自伴真空向量实线性稠密生成。对于所引增广网，由 08 [增广网定义 (1)](../../../20261211-ising-c4-08-even-spectrum/ward/algebra.md#增广实空间)及[对楔的并](../../../20261211-ising-c4-08-even-spectrum/criterion.md#只用对楔的并得到圆盘实向量)，内菱形的楔交代数含于稍大菱形的真磁场代数。有限多枚紧含菱形的元的积可按各自支撑取小余量，整体仍在某个固定有界菱形的真磁局域代数中，也仍在截锥内。局域向量还可在留有余量的小区域内用实平滑群卷积做到 Poincaré 光滑。于是刚得的泛函趋零推广至 $\mathscr C$ 全体。这个步骤只用一侧实截锥，不要求两份同轴实空间的交属于有界菱形。

最后对任意实内部向量 $w$ 支在 $\Lambda\le L_0$，取非零 $f$ 支在 $|Y|\le L_1$，取非零实 $\varphi$ 支在 $v>L_0^2+L_1^2$。于是 $z w\in\mathscr C$，因为反向平移后仍在正半轴。对这个向量使用刚得的结论，测试中的 $\varphi$ 换成 $\varphi'$。两份外波的辛配对绝对值为
$\|f\|_2^2\int_0^\infty b^2|\widehat\varphi(b)|^2 db>0$。故 $\langle W_t,w\rangle\to0$。实结构复化给 (2)。
