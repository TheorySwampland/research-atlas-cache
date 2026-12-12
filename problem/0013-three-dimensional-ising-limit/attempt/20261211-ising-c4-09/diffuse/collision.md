# 在有限二点能量测度的活跃处取二阶迹

Lacia，ising-09。采用[孔隙稿 (5)](pore.md)、[二阶删根 (1)](trace.md)、[三标碰撞](../cosine/stretch.md)、[四点融合 (1)][fusion]及[远端传递 (3)][charge]的候选输入。本页不要求测度有体密度，也不用其支撑上的平方场积分有界。每次取迹前先选一块活跃紧集让近对角的**一次二点势**一致可去。

## 远腿插入

取实际切线正倍数 $Z$，$K=K_Z$。非负有限测度 $v,a,b$ 均有有限二点能量，支于同一固定紧集。$f$ 是与该紧集正距的非负紧支光滑概率窗。沿用磁荷 $Q=Q_Z$，$m=m_Z(v)$ 和密度
$$
       p=DQ(v),\qquad q=D(m_Z(v)[f]),\qquad l=-D(p[f]).
$$
密度按所用非负有限能量参考测度理解。多项式和指数以共同正磨光由二点范数定义，见[孔隙稿](pore.md)。令 $R_f(a,b)$ 为在 $v$ 处沿 $f$ 对原二阶矩 $E_v Z(a) Z(b)$ 求导，$R_\infty(a,b)$ 为同式把 $f$ 换成远移的概率窗、除以到该窗的零场参考二点后送远。再记
$$
 \begin{aligned}
   I_f(a,b;v)&=\operatorname{Cov}_0(Z(a)Z(b),Z(f)Z(v)),\\
   I_\infty(a,b;v)&=
       \iiint [K(i-z)+K(j-z)-\rho_Z(i,j,z)]\,da(i)\,db(j)\,dv(z).
 \end{aligned}
$$
这些 $I$ 非负，$I_f$ 的核至多 $C_f(K(i-z)+K(j-z))$，$I_\infty$ 中方括号至多 $K(i-z)+K(j-z)$。零场四点展开送远即得 $I_\infty$，绝对可积性由 Cauchy 的混合能量界。于是
$$
 \begin{gathered}
       0\le R_f(a,b)\le I_f(a,b;v),\qquad
       0\le R_\infty(a,b)\le I_\infty(a,b;v),\\
       -2m[f] R_\infty(a,b)
          \le D_f R_\infty(a,b)\le I_\infty(a,b;f).                 \tag{1}
 \end{gathered}
$$
前两条用[双针 (5)](pore.md)。最后一条按[二阶式 (1)](trace.md)把第一枚导数取远腿，第二枚取 $f$，下盖只留负项。各式先固定磨光，再在切线上送远，最后去磨光。右侧去磨光也可直接以零场四点及包含一枚远腿的三次磁荷张量取极限，均由 Wick、一阶泛函和有限能量控制。这里作为双针的 $a,b$ 不必与背景分离，原有限图式允许重合，分离只用于下面的极限。

求商给出
$$
 \begin{aligned}
 D^2Q(v)[a,b]
     &=R_\infty(a,b)-m[a]p[b]-m[b]p[a],\\
 D^2(m_Z(v)[f])[a,b]
     &=R_f(a,b)-m[a]q[b]-m[b]q[a],\\
 D^2(p[f])[a,b]
     &=D_f R_\infty(a,b)-q[a]p[b]-q[b]p[a]+m[a]l[b]+m[b]l[a].
 \end{aligned}                                                     \tag{2}
$$
末式中的 $p[f]$ 视为 $v$ 的函数。它是首式在 $f$ 方向的导数。按 $0\le p\le1$、$q\le K*f$、$l\le2m[f]p$，这些固定源上的一阶量有限，$m\le K*v$。

## 在源上作局部化

设 $\omega$ 为非零有限二点能量正测度，可取为两份背景之和。对任意 $\epsilon_0>0$，可取紧集 $E_0$，使 $\omega(E_0^c)<\epsilon_0$，$m,p,q,l$ 的相对于 $\omega$ 的代表在 $E_0$ 连续，且
$$
                 \lim_{\delta\downarrow0}\sup_{i\in E_0}
                   \int_{|z-i|<\delta} K(i-z)\,dv(z)=0 .          \tag{3}
$$
这由混合能量有限、无原子及 Egoroff、Lusin 定理得到。对有限多个背景、附加密度可以同时取相同紧集。

若 $a_n,b_n$ 是支在 $E_0$ 上的有限能量概率，均受 $\omega$ 的某个有限倍支配，二者的支撑同时缩到 $i_0\in E_0$，则
$$
      R_f(a_n,b_n),\quad R_\infty(a_n,b_n),\quad
                     D_f R_\infty(a_n,b_n)\longrightarrow0 .
$$
由 (3) 去掉 $z$ 在两近标的 $\delta$ 邻域内的项。其余部分在对 $v$ 积分的意义下，$I_\infty$ 的核趋零，因为 $\rho_Z(i_0,i_0,z)=2K(i_0-z)$。$I_f$ 用偶块融合，当 $z$ 与 $f$ 不相交时可直接在固定比例距离外对两腿作估计，碰撞近项已经去掉。$I_\infty(a_n,b_n;f)$ 因 $f$ 分离直接趋零。这里各 $a_n,b_n$ 的方差可无共同上盖。

故 (2) 的三式极限依次为
$$
        -2m(i_0)p(i_0),\qquad -2m(i_0)q(i_0),\qquad
                2m(i_0)l(i_0)-2p(i_0)q(i_0).                      \tag{4}
$$
特别在没有额外监测项的人工对目标 $J=B_X(x)-D_Y(y)-\delta F_c(x,y)-\delta_X |x|$ 中，若极大点 $x,y$ 有有限二点能量，取 $E_0$ 同时使 $\lambda=dy/dx$ 连续。用 $x|_A/x(A), y|_A/x(A)$ 作两侧方向，$A$ 是 $E_0$ 中趋向一点的小球截集，质量为正。收费沿该射线为仿射。由 (4)，在 $x$ 几乎处处有
$$
      m_X H_X-p_X q_X
            -\lambda^2(m_Y L_Y-p_Y q_Y)\le0,\quad
        H_X=l_X+\epsilon(p_X+q_X),\qquad L_Y=l_Y .                  \tag{5}
$$
用 $\omega=x+y$ 取紧集，$x$ 集中在限制到 $E_0$ 的支撑上这一句只在 $E_0$ 中按 $x$ 几乎处处理解，最后令 $\epsilon_0\downarrow0$。由[一阶变分 (3)](pore.md)取 $\zeta=0$，当 $\delta_X=0$ 时，(5) 要与
$$
              \lambda^2(c\lambda m_X-m_Y)L_Y
                         \le p_X q_X-\lambda^2 p_Y q_Y             \tag{6}
$$
同时成立。式 (5)–(6) 只是必要条件。若让两侧有不同探针，式中各自的一阶量也随之改变。

## 一项更强的局部必要条件

[三阶斜率 (1)](../slope.md) 给 $L_Y^2\le4p_Y q_Y(1-b_Y(y)[f])$，而 $4\epsilon^2 p_X q_X\le H_X^2$。前者可对 $y$ 和任意非负概率测度方向先用磨光，按上述同一局部化即得密度式。$L_Y\ge\delta>0$ 时 $1-b_Y(y)[f]>0$。若 $\delta_X=0$，则 (6) 蕴含
$$
 m_Y-c\lambda m_X\ \ge\
       \frac{L_Y}{4}
            \left(\frac{1}{1-b_Y(y)[f]}-\frac{c^2\lambda^4}{\epsilon^2}\right).
                                                                    \tag{7}
$$
特别是在 $c\lambda^2\le\epsilon/2$ 的活跃部分，右边不小于 $3L_Y/16$。未得到相反方向的统一界。若仍有[全层双针代价](pore.md)，不能将 (4) 用于其整份二阶和，见[近对角项 (5)](trace.md)。

[fusion]: ../../20261211-tangent-uniqueness/higher/odd-projection.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
