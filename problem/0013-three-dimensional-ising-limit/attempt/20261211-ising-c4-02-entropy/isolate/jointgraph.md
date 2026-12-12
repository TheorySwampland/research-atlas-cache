# 位置与累积概率的联合密度

ising-02（t17d），Lacia。固定[累积概率 (1)–(4)](../front/quantile.md)、[低频环带 (1)](ring.md)、[无原子 (1)](../infinite/exclude.md)的三维最近邻、单位耦合、精确临界、零场、无限体积自由态、单条实际磁切线 $X$ 及全部候选上游。另用[平方根密度 (A)、(1)–(3)](../front/fisher.md)、[分位数的质量式 (1)–(4)](../review/rank.md)、[磁源消去 (2)](../front/variance.md)和 t16w [低频窗的转动 (6)](../../20261211-conformal-locality/marginal/central.md)。七篇所读 Git blob 依次为 d2770ca3、871784f3、66b1f3d2、0dd7e9c5、19244a2e、a77af467、46673e27。使用单磁列，不把结论搬到正长度应力波。全篇内积的标量方向取实部。

## 结果

记 $p$ 为内位置概率，$F(y)=p((-\infty,y])$，$Q(t)=\inf\{y:F(y)\ge t\}$。无原子给出 $F$ 连续、$F_*p=dt$、$Q_*dt=p$，后两式中的 $t$ 在 $(0,1)$ 上。固定 $z>0$、整数 $j_*\ge1$，写
$$
      u_j=J_X[(m^2+z)^{-j}],\qquad
      E H=\sum_{j=1}^{j_*}\langle u_j,H(p)u_j\rangle .
$$
求和只是为了同时控制质量图内的相邻两列。取 $n\ge1$。对 $I\subset\{1,\ldots,n\}$ 定义线性泛函
$$
   m_{I,p}(H)=
     \int H(\mathbf y,\mathbf F(\mathbf y))
                         \prod_{i\in I}p(dy_i)\prod_{i\notin I}dy_i ,
   \qquad \mathbf F(\mathbf y)_i=F(y_i).
$$
在 $i\in I$ 的各槽也可改成 $(Q(t_i),t_i)$ 对 $dt_i$ 积分。记
$$
        O=\{y_1<\cdots<y_n,\quad 0<t_1<\cdots<t_n<1\}.
$$
有
$$
      \boxed{\qquad
         E m_{I,p}|_O\ \ll\ d\mathbf y\,d\mathbf t
                               \qquad\text{对每个 }I .
          \qquad}                                                    \tag{1}
$$
更精确地，有可数个光滑实柱窗 $0\le a(p)\le1$ 和相应开盒 $U\Subset O$。在同一 $E$ 满测集的每条图上，所有属于 $O$ 的点都可落到某个这样的 $U$ 且 $a(p)=1$。每一片上有
$$
    \boxed{\qquad
      \nu= E\left[a^2\sum_I m_{I,p}\right],\qquad
      \nu|_U=f^2\,d\mathbf y\,d\mathbf t,\qquad
                 f\in H^s_{\rm loc}(U)\quad(0\le s<2/3).
               \qquad}                                               \tag{2}
$$
因此在任一片的紧子盒内，任选一坐标，将它限制在随其余坐标可测变化的长度至多 $\tau$ 的集合时，$\nu$ 质量至多 $C\tau$，由平方根密度稿 (3)。没有对全部片给共同常数。

## 两种速度

对任一固定实低频 Schwartz 窗 $g$，Fourier 支撑紧含于充分小的去零邻域。写
$$
 \begin{aligned}
     G&=p(g),\qquad V_g(y)=yg'(y)-g(y)+p(g),\\
     U_g(x)&=p(g')-g'(x),\\
     W_g(y,t)&=t\,U_g(y)
                     +\int_{x\le y}\big(g'(y)-g'(x)\big)p(dx).
 \end{aligned}
$$
在 $t=F(y)$ 上 $W_g=\int_{x\le y} U_g(x)p(dx)$。最末行作为独立 $y,t$ 的函数对 $p$ 弱连续，且在紧盒上一致 Lipschitz。其积分内的差消除了阶跃在 $x=y$ 的跳跃。

对光滑实柱函数 $A$，写 $\delta_p A(x)$ 为一阶变分，$\Gamma(A)=\operatorname{Var}_p(\partial_x\delta_p A)$。按累积概率稿 (3) 和低频环带稿 (1)，$D=\sqrt{1+M^2}$，$\mathcal J=MS$，有
$$
 \begin{aligned}
   L_g A&=p\left(V_g\,\partial_x\delta_p A+U_g\,\delta_p A\right),\\
   E L_g A&=2\sum_{j=1}^{j_*}\Re\langle Au_j,\mathcal J G u_j\rangle,
        \qquad \|D^{-r}\mathcal J G u_j\|\le C_{g,r}
                                     \quad(1/3<r<1).
 \end{aligned}                                                       \tag{3}
$$
若 $A$ 带一枚柱窗因子，要求 $p(b)$ 大于某个正常数，$b$ 为离零紧支的非负光滑窗，则
$$
                 \sum_{j=1}^{j_*}\|D Au_j\|^2
                          \le C_z E\big(A^2+\Gamma(A)\big).          \tag{4}
$$
确实在质量图中，源项 $\Re\langle(M^2+z)u_j,A^2u_j\rangle$ 对 $j=1$ 由磁源消去为零，对 $j>1$ 为 $\Re\langle A u_{j-1},A u_j\rangle$。下文的逼近始终保留这种因子。

## 非退化的开盒

在 $E$ 满测集上，每个 $O$ 内的图点都使
$$
             g\longmapsto (W_g(y_i,t_i),V_g(y_i))_{i=1}^n
                                      \quad\text{满射到 }\mathbb R^{2n}.
                                                                    \tag{5}
$$
先排除具有任何一段正指数密度的位置概率。给紧支非负光滑小窗的三枚等距平移 $b_1,b_2,b_3$，支撑两两分离，记 $x_i=p(b_i)$，$H=x_2^2-x_1x_3$。有
$$
                       E[\mathbf1_{\{H=0\}}\Gamma(H)]=0 .
$$
为证此式，取光滑 $\chi$ 在零点为一，支在 $(-1,1)$，令 $P_\delta(h)=\int_0^h\chi(s/\delta)ds$。乘上述远离零点的柱窗 $a_0$。$a_0 P_\delta(H)$ 一致趋零，变分的空间导数在 $E\,p(dx)$ 的二次空间趋于 $a_0\mathbf1_{\{H=0\}}\partial_x\delta_pH$。由 (4) 对差式和 $D$ 的闭性知其质量图趋零。再用质量图等式取回梯度方差，得到有 $a_0^2$ 的结论。由无原子，可用可数个此类柱窗覆盖，得所写的式子。若 $p$ 在某开区间有正密度 $C e^{\alpha x}$，在该区间内取以上三枚同形窗，就有 $H=0$，但 $\partial_x\delta_pH=2x_2 b_2'-x_3 b_1'-x_1 b_3'$ 在该正密度上非常数。用有理中心、宽度和间隔即可排除所有这样的概率。

现固定余下的无原子 $p$ 及一组如 (5) 的点。设实线性组合 $\sum_i(\alpha_i V_g(y_i)+\beta_i W_g(y_i,t_i))$ 恒零。令
$$
           A_0=\sum_i\alpha_i,\qquad
           C(x)=\sum_i\beta_i(t_i-\mathbf1_{x\le y_i}) .
$$
在小实频段上由 Fourier 测试得
$$
    \int (A_0+iq C(x))e^{iqx}p(dx)
                  +\sum_i\alpha_i(i q y_i-1)e^{iqy_i}=0.           \tag{6}
$$
实窗可取复线性组合，去零频段中式子先按分布再用连续性。若每次只允许频率支撑在去零邻域的某个小紧段，取所有这些紧段足够。

式 (6) 在全实轴成立。确实，将 $p$ 在各个标记点切开，每个区间内 $C$ 为常数。内段的 Fourier 变换都是整函数。两外段的 Fourier 变换各自可在一个半平面延拓，连续到实边。将内段与显式项放在任一侧，由小开频段上的相等和 Morera 拼接，两外段变换乘各自一次多项式后都在零点附近解析。这里用零点两侧的整段等式，零点由连续性补上。对非恒零的多项式，除去零点可能的孤立极点，因从实轴有界而可去。相应的半轴正测度因此有某阶正指数矩。具体先平移并反向使支撑在正半轴，从实正 Laplace 参数下降到零，对各次导数取单调收敛，Cauchy 上盖使正指数级数的积分收敛。若一份多项式恒零，整项直接略去。故 (6) 在某个水平带全纯，由唯一性得全轴等式。

按分布逆变换，$A_0p-(Cp)'$ 加上标记点的零阶和一阶分布为零。若 $A_0\ne0$，则在每一开隙内 $C$ 都不能为零，因为每个开隙的 $p$ 质量均正。各开隙有 $p'=(A_0/C)p$，强迫正指数密度，与前段排除相悖。故 $A_0=0$。将 (6) 除以 $iq$，乘 $e^{-iqy_i}$ 后在 $1\le q\le R$ 取平均，$R\to\infty$。无原子使 $Cp$ 的该平均为零，得到 $\alpha_i y_i=0$。至多一个 $y_i=0$，且 $\sum_i\alpha_i=0$，所以全部 $\alpha_i=0$。于是 $Cp=0$，有质量的全部开隙使各 $\beta_i=0$。这证明 (5)，包括有一枚位置为零的情形。

在给定图点选 $2n$ 枚这样的 $g_l$ 使矩阵可逆。由 $V,W$ 的连续性，可以取小开盒 $U$ 及前述光滑柱窗 $a$，在该点 $a=1$，矩阵在 $\overline U\times\operatorname{supp}a$ 上的行列式模有正下界。弱邻域可用有限枚光滑紧窗读数定义，另加一枚远离零点的质量条件。可令 $a=1$ 在稍小开邻域，故由概率空间弱拓扑与欧氏空间的第二可数性取可数覆盖。以下只在一片内计算。逆矩阵系数在离开可逆区前以光滑截断延拓为有界函数。

## 图积分的一次导数

设 $K(\mathbf y,\mathbf t;p)$ 在盒中紧支，光滑，先允许光滑柱函数依赖 $p$。对 $A=m_{I,p}(K)$，记 $m^{\widehat i}_{I,p}$ 表删去第 $i$ 槽的积分，令
$$
       D_i^I K=
         \begin{cases}
             \partial_{t_i}K,&i\notin I,\\
             -\partial_{y_i}K,&i\in I .
         \end{cases}
$$
以下 $\delta_p^0,L_g^0$ 只作用于 $K$ 对 $p$ 的显式依赖，所有积分均在相应的图上读。则
$$
 \begin{aligned}
   \partial_x\delta_p A(x)
      &=m_{I,p}(\partial_x\delta_p^0 K)
         -\sum_i m^{\widehat i}_{I,p}
                    \big(D_i^I K|_{(y_i,t_i)=(x,F(x))}\big),\\
   L_g A&=m_{I,p}(L_g^0 K)
      +\sum_i m^{\widehat i}_{I,p}
           \left(\int D_i^I K\,\big(W_g(y_i,t_i)dy_i
                                           -V_g(y_i)p(dy_i)\big)\right).
 \end{aligned}                                                       \tag{7}
$$
对第一式只需按 $E\,p(dx)$ 的二次空间读取，对第二式只需在 $E$ 下取积分。尤其每项至多改变一枚槽用 $dy_i$ 或 $p(dy_i)$，没有两份锐边导数乘在一起。

验证时，对 $i\in I$ 用
$$
        \int K(y,F(y))p(dy)
             =-\int (\partial_y\int_0^t K(y,s)ds)_{t=F(y)}dy
$$
消去该槽的 $p$，其它槽先作参数。等式为连续单调 $F$ 的 Stieltjes 分部，可由有限分割及一阶 Taylor 得到。完成全部替换后，将图上的 $F$ 换成 $\int s_\delta(y-x)p(dx)$，其中 $s_\delta$ 为阶跃的光滑卷积，导数为支在 $[-\delta,\delta]$ 的概率密度。固定 $\delta$ 后用 Riemann 和及光滑柱近似，(3)–(4) 可用。求变分后若命中第 $i$ 槽的 $F$，空间导数产生 $-s_\delta'(y_i-x)$，转动产生正则化的 $W_g$ 及同样的负核乘 $V_g(x)$。先对 $y_i$ 积分，再用 $F$ 连续取极限。若已在此槽用过分部，对其原函数求 $\partial_{t_i}$ 后恰得 $-\partial_{y_i}K$。其它各槽按原等式反向恢复，便是 (7)。固定 $K$ 后有关导数和积分在有限盒上有共同上盖，故可用支配收敛及 (4) 对差式传过质量图。

还允许 $K$ 含 $V,W$ 与截断逆矩阵。将 $W$ 公式中的阶跃先以独立宽度 $\gamma$ 光滑化。$W$、$\partial_y W$、$\partial_t W$ 及 $\delta_p^0 W,\partial_x\delta_p^0 W$ 在所用盒上均有共同上盖，因为核导数总乘 $g'(y)-g'(x)$。先固定 $\gamma$ 作上一段的全部极限。再令 $\gamma\downarrow0$，在 (7) 中只须控制列出的这些一阶量。$\partial_y W$ 在固定无原子 $p$ 下逐点收敛，显式的 $\partial_x\delta_p^0 W$ 可能在 $x=y$ 处例外，而独立的 $p(dx)$ 与 $dy$ 或 $p(dy)$ 均不给该对角质量。于是同样由 (4) 和支配收敛得到 (7)。此处的柱窗因子始终保留。

## 取得全梯度

写 $H\in C_c^\infty(U)$，在 (7) 取 $K_l=a^2 c_l H$。$c_l$ 是上节允许的逆矩阵线性组合。对指定坐标 $i$ 令
$$
    \sum_l c_l W_{g_l}(y_j,t_j)=\mathbf1_{i=j},\qquad
    \sum_l c_l V_{g_l}(y_j)=-\mathbf1_{i=j}
                  \quad\text{在 }\operatorname{supp}a\times U .
$$
将 $A_{I,l}=m_{I,p}(K_l)$ 代入 (7) 第二式后按 $l$ 相加。凡导数打到 $H$ 的项，只有第 $i$ 槽保留，并且该槽的测度为 $dy_i+p(dy_i)$。对 $\partial_{t_i}$ 求和取全部 $i\notin I$，对 $\partial_{y_i}$ 则取全部 $i\in I$ 并整体变号。就得到所求的 $\int\partial_{t_i} H\,d\nu$ 或 $\int\partial_{y_i}H\,d\nu$。其余项只含 $H$，系数至多 $C|a|$，有限多混合积分用 Cauchy 合计至多 $C\|H\|_{L^2(\nu)}$。

由 (7) 首式、(4) 和同样的混合积分有
$$
 \begin{aligned}
      \sum_j\|A_{I,l}u_j\|^2
                          &\le C\|H\|_{L^2(\nu)}^2,\\
      \sum_j\|D A_{I,l}u_j\|^2
                          &\le C\big(\|H\|_{L^2(\nu)}^2
                                        +\|\nabla H\|_{L^2(\nu)}^2\big).
 \end{aligned}
$$
第一式用每个 $m_{I,p}$ 在盒上的总质量一致有界。第二式在 $x$ 上积 $p(dx)$ 后，删去一槽的项只是将该槽改为 $p(dy_i)$，已计入 $\nu$。因此 (3) 与谱插值给平方根密度稿 (A) 且无误差，任意固定 $r>1/3$ 可用。该稿 (1) 给 (2)。再按可数覆盖及 $a=1$ 的各片求并即得 (1)。

这里对 $n$ 不作一致估计。$n>1$ 时只取严格有序的秩和位置。各概率可有空隙，若两个不同位置恰有相同累积概率，该事件不在 (1) 的开集内。
