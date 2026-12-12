# 无源小盒填入真实角表后仍可读取高荷方向

Lacia，ising-max-09。候选。接[真实小球 (3)–(7)](jump.md)、[归一响应 (5)](regular.md)（2bcbbc13）、[单站增益 (5)–(7)](perturb.md)（2eb9c356）、05 [一层远隔双标 (2)–(5)](../../20261211-ising-c4-05/zero/wide.md)（e366ac3b）及 t13s [有号投影 (2)](../../20261211-tangent-uniqueness/higher/signed.md)（176765b9）。这里把[小球](jump.md)的误差从几何小量改为只依赖入口磁荷的量。填入的源可以达到空盒的一个**固定**比例。空盒可比宿主任意小。

## 量词

取题定三维最近邻单位耦合精确临界零场无限体积自由态实际磁切线。用宿主单位 $g(1)=1$。给固定常数 $C_0$，非负有界体窗 $A,b$ 和点 $x,y$ 都在 $Q_{C_0}$ 中。$\operatorname{supp} A$ 和 $x$ 均在 $Q_L(y)$ 外，$0<L\le1$。$b$ 支在 $Q_{c L}(y)$，$c>0$ 为充分小的**固定**常数。全表 $F(A+b)<1$。假定从 $y$ 朝外有一条统一空锥，确切地说有从 $y$ 出发的路径 $\zeta(s)$，$0\le s\le C_1$，终点在宿主充分远处，满足
$$
       |\zeta(s)-\zeta(t)|_\infty\le C_1 |s-t|,\qquad
       d(\zeta(s),\operatorname{supp} A\cup\{x\})\ge c_1(L+s).
                                                                    \tag{1}
$$
例如 $y$ 在向外推进的平面上，旧表及 $x$ 在后方且与 $y$ 有所需空隙，可取外法线。锥只为**填入之前**的表检验。$C_1$ 可统一取大，$c$ 可依赖 $c_1$。

写 $Q=1+J(A)$，$Q'=1+J(A+b)$，$g=g(L)$，$h_i=D_iJ$。$Q/g$ 足够大时，设 $e=(g/Q)^\eta$，有模型指数 $\eta>0$ 和依赖固定几何的常数，对 $z\in Q_{cL}(y)$，
$$
 \boxed{\begin{aligned}
        &\frac{(Q')^2\Gamma_{xz}(A+b)}{h_x(A+b)h_z(A+b)}
                                           =1+O(e),\\
        &\frac{Q' J_{xz}(A+b)}{h_x(A+b)h_z(A+b)}
                                           =2+O(e),\\
        &\frac{h_x(A+b)}{(Q')^2}
             =\frac{h_x(A)}{Q^2}
                 \left[1+O\!\left(e\,\frac{Q'-Q}{Q'}\right)\right].
 \end{aligned}}                                                     \tag{2}
$$
沿任意增加 $b$ 的非负方向都有 $d\sigma/d\tau=1+O(e)$，两时间为[小球 (8)](jump.md)的 $d q_x/h_x$ 和 $dJ/(1+J)^2$。允许 $b$ 触及标记 $z$，允许 $Q'/Q$ 无界。没有要求 $b$ 或它自己的任何子窗有固定的首根余量。

## 入射表的读数

下文无参数的导数都在 $A$ 算。先在格上取实现列，固定各连续输入后才取格极限。对 $z$ 在 $Q_{2cL}(y)$ 中，有
$$
 \begin{aligned}
    &q_z\asymp q_y,\qquad q_y\gtrsim Q,\qquad
                h_z=Q q_z[1+O(g/Q)],\\
    &\frac{Q^2 \Gamma_{xz}}{h_x h_z}=1+O(g/Q),\qquad
                   \frac{QJ_{xz}}{h_x h_z}=2+O(g/Q).
 \end{aligned}                                                       \tag{3}
$$
使用[内点 (3)](basin.md)给整条路上的 $q_i\gtrsim J$。按逆荷选面 (5) 的路径证明，从 $z$ 先接到 $y$，然后沿 (1) 将 $D_{z\infty}=1-(h_z-1)/(q_z J)$ 上盖于 $C g/Q$。同盒比较来自[单位球 (2)](../arbor/radius.md)和 04 [无源盒 (1)](../../20261211-scale-information/potential/bound.md)。这些比较也适用于在 $x$ 的格站上额外加角、将 $J$ 增大到 $J+\lambda Q$，$0\le\lambda\le1$ 的表，见[新表的微观条件](perturb.md)。相对亏量对数积分给 $q_z/J$ 的相对变化 $O(g/Q)$，继而 $h_z/Q^2$ 也只有该量级的相对变化。用单站增益 (6) 中 $\lambda=1/2,1$ 两式解出 (3) 次行。

[内外乘积 (5)](basin.md)给 $a=J(b)$ 满足
$$
                     a q_y\lesssim1,\qquad
                    g a\lesssim g/Q .                              \tag{4}
$$
这里只要求 $c$ 充分小，未令 $c$ 随 $Q$ 变化。小球第一稿若只取 $\epsilon=c^\eta$，在这里还不能使误差随入口磁荷消失。

## 弱荷球内沿任何一站作磁点投影

取居中的壁 $P=\partial Q_{\lambda_0 L}(y)$，$\lambda_0$ 是足够小的固定数，$c$ 较之再小。记 $V$ 为 $b$ 给壁 $P$ 的归一消息，$B_z$ 为带磁单位的单站在壁上的真空预测。若 $\delta$ 是 $g a$ 的一个小正上盖，则在格上极限范数意义下，
$$
       \boxed{\quad
        \left\|\frac{D_z V}{D_z J(b)}-i B_z\right\|_\infty
                               \le C g\,\delta^\theta .\quad}      \tag{5}
$$
$\theta>0$ 为模型指数。给一份角表和一个标记时可另选内部切面，最终壁 $P$ 不变。用到的范数估计可以同时涵盖靠近测试点的所有格站。

证明按 05 一层远隔双标的**单标**部分。选内部平移格边长 $l=L\delta^{1/4}$，使 $z$ 在自身小胞内且离壁至少固定小倍 $l$。记 $\Lambda=g(l)/g$，$\Lambda\lesssim\delta^{-\beta/4}$，$d=g(l)a\le\Lambda\delta$。由该稿 (2)–(3)，各小胞归一消息距一的范数上盖之和至多 $C d$。含标胞 $I$ 的消息按 $D_zJ(b|_I)$ 除过后的导数为 $X+iY$，偶部 $X$ 居中且 $\|X\|_\infty\le Cg(l)d$，奇部 $\|Y\|_\infty\le Cg(l)$、磁荷一。空胞有标时原证明同样成立。原格计算沿同一格单位，把点导数乘 $U_N$，磁荷除以 $U_N$。

将全部小胞归一消息相乘，除以该积的均值，再给 $P$ 条件化，恰为 $V$。对整份求导，用各胞范数的总和上盖得
$$
   \left\|\frac{D_z V}{D_zJ(b|_I)}
                      -i E[Y\mid P]\right\|_\infty\le Cg(l)d.
$$
确实原均值为 $1+O(d)$，导数本身居中，所扣均值导数按相同单位至多 $C g(l)d$。对该导数取远标也有
$D_zJ(b)/D_zJ(b|_I)=1+O(\Lambda d)$，由直径 $O(L)$ 的远标一次范数界。原格小胞磁荷若趋零，分母仍由单点导数至少一保障。把 $Y$ 和 $B_z$ 在小胞附近的真空预测比较，用有号投影，两者磁荷一、一次范数至多 $C g(l)$，故
$$
               \|E[Y\mid P]-B_z\|_\infty
                                  \le C\,g\,(l/L)^{\theta_0}.
$$
这里 $g=g(L)$。合并上述几项给 (5)。在格上可以直接选择平移，05 的原格 (2)–(3) 都按既定的站表及其自身磁荷计算。体窗方向可按正权相加，或先取相应点导数的格上收敛再对体窗积分。

## 逐项导数和消去小分母

取 $\delta=Cg/Q$，由 (4) 适用于全部 $b$ 的下表。设 $S$ 如小球稿，$W_1=-D_x S,\ W_2=-D_\infty S,\ W_3=-D_xD_\infty S$，外部标记均只动 $A$。对内部正方向用点号，记 $d\nu(z)=D_zJ(b)\,\dot b(z)\,dz$。给定一站时取相应点质量。由 (5) 及[小球 (4)–(6)](jump.md)，
$$
 \begin{aligned}
    -\dot S &= \int q_z\,d\nu+O(\delta^\theta q_y|\nu|),\\
    \dot W_1&= \int\Gamma_{xz}\,d\nu
                           +O(\delta^\theta\Gamma_{xy}|\nu|),\\
    \dot W_2&= \int h_z\,d\nu
                           +O(\delta^\theta h_y|\nu|),\\
    \dot W_3&= \int J_{xz}\,d\nu
                   +O\!\left(\delta^\theta
                                \sqrt{\Gamma_{xy}h_x h_y}\,|\nu|\right).
 \end{aligned}
$$
点式的远端传递同小球 (7)。用 (3)，缩小 $\eta$，在 $p=1-S$ 的坐标中可写成
$$
      \frac{dW_1}{dp}=\frac{h_x}Q(1+O(e)),\qquad
      \frac{dW_2}{dp}=Q(1+O(e)),\qquad
      \frac{dW_3}{dp}=2h_x(1+O(e)).                                \tag{6}
$$
任一非零方向有 $\dot p>0$。从零表沿射线积分，三式右侧各乘 $p$ 就给 $W_j$ 的近似，$0\le p<1$。由于
$$
    Q'=Q+W_2/S,\quad q_x(A+b)=q_x(A)+W_1/S,\quad
         h_x(A+b)=h_x+W_3/S+W_1W_2/S^2,
$$
得 $Q'=Q(1+O(ep))/S$，$h_x(A+b)=h_x(1+O(ep))/S^2$。用 (6) 再求一次导数，以上三式对 $p$ 的导数依次为 $Q/S^2$、$h_x/(Q S^2)$、$2h_x/S^3$ 各乘 $1+O(e)$。相除得到 (2) 的两个方向式。当前 $p$ 与 $(Q'-Q)/Q'$ 可比。所有计算对趋于零的 $S$ 仍为相对误差。

(5) 只要求支撑内的总磁荷小，(2) 的正幂还用到 (1) 及隔开的两侧。若仅有一张邻接的弱角薄层，未给出同一上盖。
