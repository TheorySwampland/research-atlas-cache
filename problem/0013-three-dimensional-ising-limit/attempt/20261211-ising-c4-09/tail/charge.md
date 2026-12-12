# 一胞内两份实际磁荷与反复微替换的质量费用

本端 Lacia，ising-09。采用[磁荷分配 (1)](../cosine/packet.md)、[切口 (1)–(2)](../cosine/seam.md)、[固定深度的切分损失 (1)](../cosine/spill.md)、[三标传递及碰撞连续性](../cosine/stretch.md)、[共同短距微替换 (1)](../cascade.md)和[滑动幂](../polar/magnet.md)所用候选前提。**条件推导，待复核。** 本页用实际磁荷作两侧输入，省去把 $Y$ 的实磁荷展开到五次的步骤。输出是对每枚胞单独结算内场时的单侧误差。外场、其它代价以及从变分点取得弱胞上盖另计。

## 结论

$X$ 为实际切线的正常数倍，$Y=X(k\,\cdot)$，$k$ 固定为 $2$ 或 $3$。记 $K=K_X$，$G(r)=\sqrt{K(r)}$，$A_Z(v)=-[s^3]Q_Z(sv)=\tfrac16\iiint\rho_Z\,dv^{\otimes3}$。取全部共同短距极限
$$
       \big(X(r\,\cdot)/G(r),Y(r\,\cdot)/G(r)\big)
                          \longrightarrow (U,V),\qquad r\downarrow0 .
$$
置
$$
                c=\inf_{U,V,p}\frac{A_V(p)}{A_U(p)}
                             \in (0,\infty),
$$
$p$ 取光滑非负紧支概率窗。正性和有限性用三标核与直径二点的双向比较及定倍滑动幂。此处只取这对 $X,Y$ 的共同短距极限，不取全部其它实际切线。

取 $0<t\le1$，$ct^2\le1/2$。$g$ 为非负有界紧支体密度，$h=g/t$，$\mu=g\,dx$。任一可测有界集 $C$ 的三份数据写成
$$
         M_C=\mu(C),\qquad x_C=Q_X(h\mathbf1_C),\qquad
                               y_C=Q_Y(g\mathbf1_C).
$$
零质量项取零。设 $y_C\ge\zeta M_C$，$0<\zeta\le1$，这可以由 $b_Y(g)\ge\zeta$ 在 $\mu$ 几乎处处及 GHS 得到。用一套预定二进立方网格 $\mathcal P_j$，胞宽 $r_j=2^{-j}$，$j\ge0$，$K_j=K(r_j)$。令
$$
        q_C=G(r_j)x_C,\qquad E_j=\sum_{C\in\mathcal P_j} K_j x_C^3 .
$$
给定非增的 $\eta_j\downarrow0$。假定在所用起始层 $J$ 及其后
$$
                     \sup_{C\in\mathcal P_j}q_C\le\eta_j
                                         \quad(j\ge J).          \tag{1}
$$
只要 (1) 由先行估计给出，本页不再用梯度幂下界。可以在任一固定 $J$ 层胞上只保留其中的源，以下右边只计该胞后代。

定义
$$
     z_*=\sqrt{(1-\zeta^2/4)/c},\qquad
     f(z)=\frac{z}{\sqrt{1-cz^2}}\quad(0\le z\le z_*) .
$$
在 $z_*$ 之后沿该处切线延拓 $f$。写 $F(x,y)=x f(y/x)$，$x>0$，$F(0,0)=0$。有只依模型、两侧单位、$\zeta$ 和 $\eta$ 的非增序列 $\alpha_j\downarrow0$ 及 $J_0$，对 $J\ge J_0$ 及所有上述密度和 $t$ 成立
$$
 \boxed{\quad
   \sum_{C\in\mathcal P_J}
    \left(F(x_C,y_C)-\frac{M_C}{\sqrt{1-ct^2}}\right)_+
                       \le \sum_{j\ge J}\alpha_j E_j .
       \quad}                                                     \tag{2}
$$
层权可取更大的任意趋零上盖。固定 $t,g$ 时 $E_j$ 在细端可和，常数及阈值不依 $t$ 和密度峰值。这里的误差用各层的 $X$ 磁荷收费。若只用[相对精度](../diffuse/continuum.md)在一整胞估计变分值，直接得到的系数会含该胞内所有子层的最大归一磁荷，逐层计费时有量词差别。

## 对应的微替换

若 $M_C>0$，$a=x_C/M_C\in(0,1/t]$。将总质量 $M_C$ 的同一软窗在两表用[反复微替换](../polar/tail.md)处理，使有效 $X$ 倍数为 $a$。对固定共同极限及模板，只需令 $2A_U(p)L=a^{-2}-t^2$。相应有效 $Y$ 质量在模板比逼近 $c$ 后为
$$
                  y^*(M_C,x_C)=
              \frac{M_C}{\sqrt{1-ct^2+c M_C^2/x_C^2}} .           \tag{3}
$$
这是进入外部问题的有效软窗质量，窗自身的磁荷还须另算。若 $y_C/x_C\le z_*$，将 $F(x_C,y_C)$ 与 $M_C/\sqrt{1-ct^2}$ 比较即可判别 $y_C$ 与 (3) 的次序。更精确地，对未截断的 $z/\sqrt{1-cz^2}$ 取反函数，其导数在正半轴上至多一，故
$$
        (y_C-y^*)_+\le
         \left(F(x_C,y_C)-M_C/\sqrt{1-ct^2}\right)_+ .
$$
若 $y_C/x_C\ge z_*$，有 $F(x_C,y_C)\ge 2y_C/\zeta\ge2M_C$，右端至少 $(2-\sqrt2)M_C$。故 (2) 对 $(y_C-y^*)_+$ 的和也成立，只多绝对常数。固定有限枚胞可在同一模板比下分别取所需的 $L$，不要求下确界由某一模板取得。

## 切分的凸余量

将非空父胞 $C$ 分为若干底胞 $D$。写 $\Delta x=\sum_D x_D-x_C$，$\Delta y=\sum_D y_D-y_C$，两项均非负。令 $z=y_C/x_C$，$u=\min(z,z_*)$。支撑切线的两份斜率为
$$
       F_y=f'(z)=(1-cu^2)^{-3/2},\qquad F_x=-c u^3 f'(z).
$$
于是有精确式
$$
 \begin{aligned}
     F(x_C,y_C)-\sum_D F(x_D,y_D)
                 &= f'(z)\big(cu^3\Delta x-\Delta y\big)-I_C,\\
     I_C&=\sum_{D:x_D>0}x_D
       \big[f(y_D/x_D)-f(z)-f'(z)(y_D/x_D-z)\big]\ge0 .
 \end{aligned}                                                     \tag{4}
$$
用 $f''(v)=3cv(1-cv^2)^{-5/2}\ge 3cv$ 在截断前的值，有
$$
         I_C\ge c_0\sum_D x_D(u-y_D/x_D)_+^3 .                    \tag{5}
$$
只需控制底胞中 $Y$ 磁荷相对偏小的一侧。$z>z_*$ 时支撑线仍是 $z_*$ 处同一条直线。

## 随机分组

在每个 $J$ 层立方内按[随机切分的几何](../../20261211-c4-01-dilation-order/terminal/cut.md)，沿最长边在中三分之一内均匀独立切开，不需附加该稿的壁积分条件。保留宽度门槛 $r_j$ 处的首枚胞，即最长边首次不超过 $r_j$ 的后代，若已在门槛就保留原胞。它的最长边在 $[r_j/3,r_j]$ 内，最短边至少为最长边的三分之一。记该层保留胞为 $\mathcal B_j$。每过三代最长边至多为原来的 $2/3$，故沿每条路径每个二幂宽度至多用有界步。固定 $a<b$，将 $\mathcal B_a$ 的每枚胞 $C$ 作为组顶，$\mathcal B_b$ 在 $C$ 中的胞作为底胞 $D$。若两层留了同一胞，(4) 左边恒零。

令 $d=b-a$。给定至 $\mathcal B_a$ 的历史后，组内切面将直径为 $s$ 的固定一组三点切到不同底胞的概率至多 $C\min(1,s/r_b)$，常数与 $d$ 无关。事实上在首次切开前三点走同一路径，逐次条件概率至多 $C s$ 除以当前最长边，沿该路径求几何和即可。若只用固定 $d$，整个组的切数有统一的有限上界，所有切面坐标的条件密度至多为 $C_d/r_a$。

记 $\xi_C,\upsilon_C$ 为两份**仅在 $C$ 内施场**的[磁荷分配](../cosine/packet.md)，总量为 $x_C,y_C$。切线上如
$$
      d\xi_C=h\mathbf1_C\int_0^1 b_X(s h\mathbf1_C;\cdot)\,ds\,dx .
$$
对 $D\subset C$，$\xi_C(D)\le x_D$、$\upsilon_C(D)\le y_D$。令 $A_Z^\times(\nu)$ 为 $A_Z(\nu)$ 中三标不全在同一底胞的部分。对非负测度写
$$
    E_l(\nu)=K_l\int\nu(B_{r_l}(v))^2\,d\nu(v),\qquad
    W_a(\nu)=\sum_{l\ge a}2^{-(l-a)/2} E_l(\nu).
$$
对每一固定 $d$，条件于上述历史，
$$
 \begin{aligned}
   \left|\mathbb E\big(\Delta x-A_X^\times(\xi_C)\big)\right|
                           &\le o_d(1) W_a(\xi_C),\\
   \left|\mathbb E\big(\Delta y-A_Y^\times(\upsilon_C)\big)\right|
                           &\le o_d(1) W_a(\upsilon_C),           \tag{6}\\
       \mathbb E\Delta x&\le C_d W_a(\xi_C),\qquad
       \mathbb E\Delta y\le C_d W_a(\upsilon_C).
 \end{aligned}
$$
这里 $o_d(1)\to0$ 当 $a\to\infty$，独立于 $g,t$ 及历史。传递细节见[本页的切口说明](cut.md)。

还用到
$$
      \sum_{C\in\mathcal B_a}
           \big(E_l(\xi_C)+E_l(\upsilon_C)\big)
                      \le C E_l\qquad(l\ge a).                   \tag{7}
$$
由三点容量的双向比较、两侧二点可比及 $t\le1$，有 $y_P\le C x_P$ 对所有可测胞 $P$ 成立。一枚 $r_l$ 立方只碰有界枚组顶胞。对每份分配，其在每枚 $r_l$ 网格胞 $P$ 中的质量不超过 $x_P$ 或 $y_P$。因球只碰有界个邻胞，对邻胞质量积用三份立方的均值即可。此处与 $a,l$ 不相干的常数不含组宽。另有 $\sup_{C\in\mathcal B_a}G(r_a)x_C\le C\eta_a$，由有界重叠、次可加和 (1) 得到。

## 同一底胞的软代理

在每一底胞 $D$ 中取固定光滑概率窗 $\rho_D^0$，中心为胞心，半径 $r_b/100$。对 $C$ 中的分配 $\nu$ 写 $\bar\nu=\sum_D\nu(D)\rho_D^0\,dx$。这里的上标用来与三标核区别。对 $Z=X,Y$，$\nu=\xi_C,\upsilon_C$，任意 $N\ge10$ 有
$$
 \begin{aligned}
   \mathbb E\big|A_Z^\times(\nu)-A_Z(\bar\nu)\big|
      \le{}& \omega(N)\sum_{l=a}^{b} E_l(\nu)
         +C_N \sum_{l\ge a}2^{-|l-b|/2}E_l(\nu),
                \qquad \omega(N)\longrightarrow0 .              \tag{8}
 \end{aligned}
$$
$\omega,C_N$ 不依 $a,d$，允许先以常数倍放大。确实每枚原标独立按所在底胞的代理概率移动。原三标直径 $s>N r_b$ 时必跨胞，移动距离至多 $r_b$，由[三标碰撞连续性](../cosine/stretch.md)在直径单位下的一致模，误差至多 $\omega(N) K(s)$。一致性也可按直径归一，依实际切线紧性及碰撞延拓反证。按 $r_{l+1}<s\le r_l$ 求和得到第一项。直径不超过 $N r_b$ 时，原核保留的概率至多 $C\min(1,s/r_b)$。代理核平均值即使在同胞也至多 $C K_b$，只需对一枚标用密度上盖 $C/r_b^3$ 及 $2\beta<3$。当 $s\le r_b$，$K_b/K(s)\lesssim(s/r_b)^{2\alpha}$，$2\alpha>1$。故细侧甚至可用 $2^{b-l}$，粗侧仅有 $O(1+\log N)$ 层，放入第二项即得 (8)。

对固定组宽 $d$，同窗有
$$
                   c A_X(\bar\nu)\le A_Y(\bar\nu)
                                  +o_d(1)K_a|\nu|^3 .              \tag{9}
$$
非空时将 $\bar\nu$ 归一为概率，平移及按 $r_a$ 缩至单位盒。归一密度有固定紧支和依 $d$ 的各阶上盖。任一违反列可同步取共同短距极限及光滑窗极限。三点近碰撞以可积二点上盖，分离处用三标传递，于是极限违背 $c$ 的定义。这里不需 $\rho_Y\ge c\rho_X$ 逐个三标成立。

## 只补不足的质量

在每一底胞将 $u\xi_C(D)$ 和 $\upsilon_C(D)$ 取较小者，再按同一 $\rho_D^0$ 摊开，记所得测度为 $\nu_0$。按 (5)，
$$
 \begin{aligned}
   |u\bar\xi_C-\nu_0|
      &\le \sum_D(u x_D-y_D)_+ +\Delta y\\
      &\le C_d x_C^{2/3} I_C^{1/3}+\Delta y .
 \end{aligned}
$$
确实分配少于各自独立荷，$Y$ 的差额和就是 $\Delta y$。底胞数有只依赖 $d$ 的上盖，每枚 $x_D\le x_C$，对 (5) 用 Hölder 即得次行。这里 $\bar\xi_C$ 指 $\xi_C$ 的代理。因代理概率的三标积分至多 $C K_b$，由删去质量的三线性展开、(9) 及 $\nu_0\le\bar\upsilon_C$，
$$
  c u^3 A_X(\bar\xi_C)-A_Y(\bar\upsilon_C)
       \le C_d K_a x_C^2
                   \big(x_C^{2/3} I_C^{1/3}+\Delta y\big)
                                    +o_d(1) K_a x_C^3 .            \tag{10}
$$
(9) 在此用于保留的较小质量，允许其中各底胞权依切口变化。$f'(z)$ 有固定上盖。将 (10) 乘 $f'(z)$ 后，含 $I_C$ 的项由 Young 不等式上盖为
$$
      \tfrac12 I_C+C_d [G(r_a)x_C]^3 x_C
                     \le \tfrac12 I_C+o_d(1) K_a x_C^3 .
$$
含 $\Delta y$ 的项在条件平均后至多 $C_d\eta_a^2 W_a(\upsilon_C)$，由 (6) 即得。

用 (6)、(8) 代回 (4)，吸收上述 $I_C/2$，在所有组顶胞求和，用 (7)。记 $U_j=\sum_{C\in\mathcal B_j}F(x_C,y_C)$，则
$$
 \begin{aligned}
   \mathbb E(U_a-U_b)\ \le{}&
     \epsilon_d(a)\sum_{l\ge a}2^{-(l-a)/2} E_l\\
     &+\omega(N)\sum_{l=a}^b E_l
           +C_N\sum_{l\ge a}2^{-|l-b|/2} E_l .                    \tag{11}
 \end{aligned}
$$
对每个固定 $d$，$\epsilon_d(a)\to0$ 当 $a\to\infty$。由于 $U_a$ 在组内切分前已确定，同一式也在给定至 $\mathcal B_a$ 的历史后成立。第三项的常数独立于组宽。首项之所以允许只在固定组宽取极限，是因为下一步组宽可取得任意慢。

## 组宽和层权一起选择

先取非减整数 $m_j\to\infty$，相邻值之差至多一，$m_j\le\sqrt{j+1}$，并可要求 $m_{j+4m_j}\le2m_j$ 及
$$
                \max_{1\le d\le4m_j}\epsilon_d(j)
                              \le 1/m_j\qquad(j\ge J_0).
$$
只需在充分靠后的层号才从 $m$ 升至 $m+1$，相邻升级位置之差可要求大于 $10(m+1)$。另取非减整数 $N(m)\to\infty$，$C_{N(m)}\le \sqrt m$ 在充分大 $m$ 时成立。必要时把 $\omega$ 换为非增上盖。

在 $J$ 后将全部层号依次分成相邻整数区间。首区间长度 $m_J$，其后每个区间长度取前一区间末端的 $m_j$。各区间独立均匀选一枚层号，独立于切分树。从 $J$ 开始，以相邻两枚选中层号作为 (11) 的 $a,b$。若 $b$ 所在区间的长度为 $m$，则 $d\le 2m$，且 $m\le 2m_a$，故可用上式并取 $N=N(m)$。对每一固定 $l$ 估计三行的系数。

* 首项至多 $\sum_{a=J}^l 2^{-(l-a)/2}/m_a$，趋零一致于 $J\ge J_0$。
* 中项至多有两次覆盖。覆盖 $l$ 的组所用 $m$ 在 $l\to\infty$ 时一致趋于无穷，因 $b\ge l$ 且 $b$ 所在区间起点至多距它 $\sqrt{b+1}$。所以这一项的系数一致趋零。
* 最后一项按每一候选 $b$ 的入选概率 $1/m$ 平均，至多 $\sum_{b>J}2^{-|l-b|/2}/\sqrt{m(b)}$，其中 $m(b)$ 为所在区间长度。由同一长度下盖及几何可和性，一致趋零。

取这三份系数和在所有允许 $J$ 下的上盖，再取随 $l$ 的非增上盖，得到 (2) 的 $\alpha_l$。它可加任意趋零的正余量。若只用一枚 $J$ 层立方内的源，(7) 右边逐层只计它在原网格的后代，系数不变。

最后，将 (11) 沿选中的层号望远镜求和。对固定 $t,g$，$U_b\to |g|/\sqrt{1-ct^2}$。事实上独立胞的磁荷在细端与各自质量之比一致趋一，由有界密度及[分胞磁荷极限](../audit/compact.md)的二点估计，两表各用一次。$y_D/x_D\to t<z_*$，且 $F(x_D,y_D)\le C y_D$，可取期望极限。右端用非负级数即可。先逐枚 $J$ 层胞使用此结论，再对正差求和，证毕 (2)。

## 使用顺序

若已得与新增层权无关的 (1)，可在此之后选 $\alpha_j$，以[分盒代价](../cell.md)的二次版本收费。这里的 $\alpha_j$ 无须可和，$Z_\alpha=\sum\alpha_j E_j\le C\|\alpha\|_\infty |h|$ 由合并损失望远镜得出。一次强度固定的微替换，任何固定层读数先传到有效场，细端用 $\sup_{l\ge j}\alpha_l$ 乘磁荷望远镜的整份质量上盖，一致趋零。故微替换没有新增费用。若要吸收 (2) 的误差，可将收费权取成 $\sqrt{\alpha_j}$ 再乘任一固定小正系数。给定足够细的 $J$，费用便以任意固定倍覆盖 (2) 的右边。这里只对内场的磁荷结算作出结论，没有把 $\sum K_j x_C^3$ 当作分离探针的实际改变量。
