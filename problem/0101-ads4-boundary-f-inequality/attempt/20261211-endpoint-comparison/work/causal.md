# 两条光滑历史的因果源功

**结论**　[实时变分](pulse.md)的最优切向量可以用两条分别在轴上光滑的源历史近似。其功的二阶系数可直接用球面质量谱计算。固定足够大的有限支撑就能吸收全部试态损失，允许有限墙上的位移二点标度次数为八，也不需要把非光滑角谐波代入球面二点分布。还须把这个计算接到实际的非线性源功。两条历史分别光滑，不保证它们在类光视界上拼成一个时空光滑源。

本节先计算给定因果响应的系数，最后区分其中可传到去正则极限的量和仍需物理证明的量。恒等式均针对一个理论的完整响应。两个理论的差不能直接赋予正谱。

## 因果坐标

沿用 [半球响应](response.md) 的单位球角坐标，令 $s$ 为实 boost 时间。写

$$
p=u e^s,\qquad q=u e^{-s},\qquad v=pq=u^2,\qquad
P=p/2,\qquad Q=q/2,\qquad Y=P+Q .
$$

静态楔 $W$ 为 $p,q>0,\ pq\leq1$，$v=1$ 处方位角收缩。嵌入坐标为 $(p,q,y)$，$pq+|y|^2=1$，诱导度规为 $dp\,dq+dy^2$。取 $M=2\pi^2$。对无方位角依赖的插入，含周期因子的积分及时间导数为

$$
d\mu=2\pi\,d{\rm vol}_{\rm dS}=M\,dp\,dq=M\,ds\,dv,\qquad
\dot f=(p\partial_p-q\partial_q)f.
$$

在 $p>0$ 上，$\xi=\log p,\ y=pz$ 给出度规 $-d\xi^2+e^{2\xi}dz^2$。楔内观察点的因果过去与 $p>0$ 相交的部分都在 $q>0$。事实上其坐标满足 $|z'|\le |z|+1/p'-1/p<1/p'$。对 $q$ 和因果未来有反向陈述。

令 $D_p=p\partial_p$，$\mathcal L=-\Box_{\rm dS}$。对只依赖 $p$ 的源，

$$
\mathcal L=D_p(D_p+2).
$$

取 $\lambda>0$。令 $R_{\lambda,\rm ret}$ 为 $\lambda+\mathcal L$ 的推迟逆。先令 $h(p)$ 在 $p$ 很小时为零。对固定观察点，过往源可在其因果过去之外光滑截断。平直切片上的平移不变性和零初值给

$$
(R_{\lambda,\rm ret}h)(p)=\int_0^\infty k_\lambda(w)h(pe^{-w})\,dw,\qquad
k_\lambda(w)=e^{-w}\frac{\sinh(w\sqrt{1-\lambda})}{\sqrt{1-\lambda}} .
\tag{1}
$$

根为零时取极限，虚根时用实正弦。$|k_\lambda(w)|\le w$。因此对 $\operatorname{Re}\zeta>0$，由 $p\downarrow0$ 处的光滑截断定义

$$
R_{\lambda,\rm ret}(p_+^\zeta)
=\frac{p^\zeta}{\lambda+\zeta(\zeta+2)}\qquad\text{在 }W.
\tag{2}
$$

这在楔内是严格的因果公式。$p_+^\zeta$ 本身在 $p=0$ 一般不光滑，连 $p_+$ 也在零点不可微。推导没有把它当作全局光滑测试函数。超前逆 $R_{\lambda,\rm adv}$ 对 $q$ 满足同式。

### 联合减除

采用 [球谐插值](harmonic.md) 的 $A_j,s_j=j(j+2),\mathcal A(s),I_m(s),c,\rho$。写 $g(s)=\mathcal A(s)/M$。对单个质量 $g_\lambda(s)=1/(\lambda+s)$。若二点分布的对角标度次数小于九，取 $m=2$ 即够。先在 $\lambda$ 的紧子区间上截谱，并补一个至多二次的多项式，令常数核 $c$ 加上截谱与多项式所得的球谐值在 $j=0,1,2$ 恰为 $A_j$。去截断时，$g(3)$ 与 $g'(3)$ 分别按该插值的值和导数取极限。常数核不产生交换子，其 $j=0$ 的响应单列。

因果规则是每个质量用式 (1)，局部多项式 $B$ 用 $B(\mathcal L)$。下文中的 $R_{\rm ret},R_{\rm adv}$ 指这个共同延拓。若明确要对 $p^\zeta$ 先做因果截断，可令 $h_\delta=p^\zeta\chi_0(p/\delta)$，其中 $\chi_0$ 在一以下为零、二以上为一。每个固定阶 $D_p^j h_\delta$ 皆有与 $\delta$ 无关的 $O_j(p^{\operatorname{Re}\zeta})$ 界。质量插值余项对应

$$
\frac{(-1)^{m+1}}{\prod_{j=0}^m(\lambda+s_j)}
R_{\lambda,\rm ret}\prod_{j=0}^m(\mathcal L-s_j)h_\delta .
$$

小质量由式 (1) 控制。大质量用 $\lambda R_{\lambda,\rm ret}f=f-R_{\lambda,\rm ret}\mathcal L f$ 再得一阶衰减。于是紧观察区上的界只需 $\int_0^1 d\rho/\lambda$ 和 $\int_1^\infty \lambda^{-m-2}d\rho$ 有限。对 $\zeta$ 求导只多出对数，同样成立。这个减除也适用于下文只依赖 $p$ 的光滑截尾源。

将此规则认作物理的因果响应，需要同一实时间延拓。对离点的每个质量它可由球面 Green 方程的切片初值核对。以赤道欧氏时间 $\tau$ 表示，在源点两侧作解析延拓，Green 方程给场值连续及法向导数的单位跳跃。两边界值之差乘相应的 $i$ 后即为零场值、单位速度的双曲方程解，限制到未来得式 (1) 所用的逆。对一般谱须允许这一延拓在分布意义取边界值，且推迟积在重合点使用同一局部变分。只知球面离点核时，最后一条不能省略。

## 试态与功

令 $W_-,W_+$ 为 $s<0,s>0$ 的两半。先用 $\theta=DW/M$ 表示尺度密度，$W$ 在 $DW$ 等球面表达式中仍表示实负对数配分函数。为兼容有限墙，记源相对于静态基准的展开为

$$
\sigma_t(F)=-tF+\tfrac12 t^2 d F^2+O(t^3).
$$

边界代表中 $\sigma_t(F)=-\log(1+\tanh t\,F)$，$d=1$。下文用 $\theta=X/M$、$g_1=g(3)=-3dX/M$，此时 $X=DW$。有限墙上的 $d,X$ 在末节给出。

选固定光滑函数 $\chi$，$0\le\chi\le1$，在 $[0,1+\epsilon_0]$ 为一，在 $[2,\infty)$ 为零，$0<\epsilon_0<1$。取 $b>2$。记两条源历史的一阶剖面为

$$
S_0=P\chi(p),\qquad
S=P\chi(p)\chi(q/b),\qquad T=S+Q\chi(p/b)\quad(s\geq0).
\tag{3}
$$

取有限参数的历史为

$$
\sigma_S=\chi(p)\chi(q/b)\big[\sigma_t(Y)-\sigma_t(Q)\big],\qquad
\sigma_T=\sigma_S+\chi(p/b)\sigma_t(Q)\quad(s\ge0).
$$

于是 $\partial_t\sigma_S|_0=-S$、$\partial_t\sigma_T|_0=-T$。从静态过去沿 $\sigma_S$ 演化至未来，再沿 $\sigma_T$ 反演至切面。有限 Gibbs 核中相应试态为 $U\rho_r U^\dagger$。$\sigma_T=\sigma_t(Y)$ 在切面一整条时间邻域成立。$\sigma_S$ 在过去视界 $p=0$ 为零，$\sigma_T-\sigma_S$ 在未来视界 $q=0$ 为零。两个函数分别是光滑嵌入坐标函数在各自区域的限制，还可分别光滑延拓到紧支源。对固定 $b$ 可以统一选小 $t$。其一次酉生成元的驱动剖面在 $W_-$ 为 $S$，在 $W_+$ 为 $S-T$，正是截尾的 $u f_*$。有限 $t$ 特意先作源的差再截尾，原因见式 (18) 后对局部导数的检查。

若两次演化的端部没有剩余功，协变的能量变化为

$$
\mathscr W_t=\int_W \dot\sigma_S\,\Theta_S(t)\,d\mu
 -\int_{W_+}\dot\sigma_T\,\Theta_T(t)\,d\mu .
\tag{4}
$$

$\Theta_T$ 是把切面实际态沿 $T$ 正向推进后的密度，$\Theta_S$ 是在未来换到 $S$ 再反向推进后的密度。对于无源导数的有限系统，式 (4) 是对两段演化分别求能量变化，含源导数时须使用完整变分。写 $B_S=\partial_t\Theta_S(0)$、$B_T=\partial_t\Theta_T(0)$。切面实际源 $Y$ 的一次响应为 $g_1Y$。若可对式 (4) 用该同一因果响应，则

$$
\begin{aligned}
\mathscr W'_0&=-2X/3,\\
\mathscr W''_0&=dX/2+J,\qquad
J=-2\int_W\dot S B_S\,d\mu+2\int_{W_+}\dot T B_T\,d\mu .
\end{aligned}
\tag{5}
$$

前两个局部系数是切面上 $\int_0^1\sqrt v\,dv=2/3$ 和 $\int_0^1 v\,dv=1/2$。具体地，积分中的零阶密度为常数，它与两条源的全时间导数配对后只取决于 $\sigma_T$ 的切面值，无须分别规定两条历史的二阶剖面。此处 $\partial_t$ 是对**参数**求导，点号只表示 boost 导数。

## 精确计算基准项

先保留 $S_0$ 的 $p$ 截尾，去掉式 (3) 中含 $b$ 的两处截尾。令 $T_0=S_0+Q$，$B=R_{\rm ret}S_0$。对真源 $Y$ 的修改 $S_0-P$ 只发生在切面未来，故

$$
B_{T_0}=g_1Y+R_{\rm ret}(S_0-P)=B+g_1 Q .
$$

沿 $S_0$ 逆演化时再减去 $R_{\rm adv}Q=g_1Q$，所以 $B_{S_0}=B$。基准项只是计算二阶系数的辅助量，不要求在无限支撑上定义非线性演化。

在 $p\le1$ 有 $B=g_1P$。将两半合并，得到

$$
\begin{aligned}
J_0
&=-2g_1\int_{W_-} P^2\,d\mu-2g_1\int_{W_+} Q^2\,d\mu
  +2\int_{W_+}Q(g_1D_p S_0-B)\,d\mu\\
&=-\frac{Mg_1}{4}
 +\frac M2\int_1^\infty \frac{g_1D_p S_0-B}{p^2}\,dp .
\end{aligned}
\tag{6}
$$

最后一项不可丢掉。写 $x=\log p$、$f(x)=S_0(e^x)$，在 $x\le0$ 有 $f=e^x/2$。因果传递函数 $G(\zeta)=g(\zeta(\zeta+2))$ 给出

$$
\int_0^\infty e^{-x}B(e^x)\,dx
 =g_1\int_0^\infty e^{-x}f(x)\,dx-\tfrac12G'(1).
\tag{7}
$$

对单个质量，式 (1) 的内积分平移 $w$ 后恰为 $e^{-w}(\int_0^\infty e^{-x}f(x)\,dx+w/2)$。对多项式，用零点所有阶导数 $f^{(j)}(0)=1/2$ 分部积分即得。$G'(1)=4g'(3)$。而 $\int_0^\infty e^{-x}f'(x)\,dx=\int_0^\infty e^{-x}f(x)\,dx-1/2$。于是

$$
J_0=-Mg_1/2+Mg'(3),\qquad
\mathscr W''_{0,\mathrm{base}}=2dX+\mathcal A'(3).
\tag{8}
$$

若直接令 $S_0=P$ 遍及全部未来，式 (6) 最后一项看似逐点为零。但是式 (4) 的端部能量不再有同一消失性质，式 (7) 的两个积分也发散。这个替换会漏掉有限项。

## 截尾损失

记 $H=P(\chi(q/b)-1)$、$I=Q(\chi(p/b)-1)$。$H$ 只在 $W_-$ 非零，$I$ 只在 $W_+$ 非零。式 (3) 在各自区域等于 $S_0+H,T_0+I$。令 $\Delta_R=R_{\rm ret}-R_{\rm adv}$，两支的一次响应为

$$
B_T=B+g_1Q+R_{\rm ret} I,\qquad
B_S=B+R_{\rm adv} H+\Delta_R I .
\tag{9}
$$

这是先沿 $T$ 从切面向前，再沿 $S$ 从未来向后的因果初值公式。对 $s<0$ 的部分，也可从真源向过去加入 $H-Q$，再加未来驱动 $I$ 所产生的齐次解。

### 单质量

在 $\mathscr K=L^2((0,1),M\,dv/v)$ 上取

$$
T_\lambda=-4v\partial_v\big(v(1-v)\partial_v\big)+\lambda v
$$

的非负能量型实现，$v=1$ 取方位角收缩的正则条件。对无方位角依赖的源，$\lambda+\mathcal L=v^{-1}(\partial_s^2+T_\lambda)$。对实源 $h$ 定义

$$
\mathcal E_\lambda(h)=
\left\|\int_{\mathbb R} e^{is\sqrt{T_\lambda}}v h(s,\cdot)\,ds\right\|_{\mathscr K}^2.
\tag{10}
$$

推迟逆的时间核为 $\mathbf 1_{s>s'}\sin((s-s')\sqrt{T_\lambda})/\sqrt{T_\lambda}$，作用于 $vh(s')$。由分部积分与交换两个时间，

$$
-2\int_W\dot h R_{\lambda,\rm ret}h\,d\mu
=2\int_W\dot h R_{\lambda,\rm adv}h\,d\mu
=\mathcal E_\lambda(h).
$$

这些配对在此处允许 $S_0,H,I$ 及各自的点导数。相应的 $\|vh(s)\|_{\mathscr K}$ 随 $|s|$ 至少指数衰减，可以用时间核的 $|s-s'|$ 界。代入式 (9) 后，线性 $H$ 项由推迟和超前互为转置及 $B=R_{\rm ret} S_0$ 抵消。线性 $I$ 项中含 $S_0$ 者同样抵消，余下者用 $R_{\rm adv}Q=g_1 Q$，仅需在 $I$ 的因果未来使用 $Q$。二次项为

$$
J_\lambda-J_{0,\lambda}
=-\mathcal E_\lambda(H)-\mathcal E_\lambda(I)
 -2\int_W\dot H\,\Delta_{R,\lambda} I\,d\mu
=-\mathcal E_\lambda(H-I).
\tag{11}
$$

### 局部接触

在 $H$ 的支撑区取 $x=\log q$、$v=pq$，则 $\partial_s=-\partial_x$。有

$$
H=\frac{v}{2b}F(x-\log b),\qquad
F(x)=e^{-x}(\chi(e^x)-1)\in\mathcal S(\mathbb R).
$$

令 $D_x=\partial_x$。$\mathcal L$ 在基底 $1,v$ 上的矩阵为

$$
\begin{pmatrix}
D_x(D_x+2)&-4(D_x+1)\\
0&(D_x+2)(D_x+4)
\end{pmatrix}.
$$

对局部多项式 $B_{\rm loc}$，以 $v/2$ 乘在两侧并对 $dv$ 积分所得算子记为 $L_{\rm loc}(D_x)$。若 $s_0=z(z+2),s_2=(z+2)(z+4)$，则

$$
L_{\rm loc}(z)=\frac{B_{\rm loc}(s_2)}{12}
 -\frac{z+1}{2}\frac{B_{\rm loc}(s_2)-B_{\rm loc}(s_0)}{s_2-s_0}.
$$

特别地 $L_{\rm loc}(1)=B_{\rm loc}(3)/12$，保证线性尾项与基准 $P=v e^{-x}/2$ 的交叉严格相消。$I$ 区域交换 $p,q$，基准为 $Q$。在 $B_{\rm loc}=1,s,s^2$ 三种情形，

$$
12 L_{\rm loc}(z)=1,\quad z^2+2,\quad (z^2-4)^2 .
$$

它们都是偶多项式，故 $\int F' L_{\rm loc}(D_x)F\,dx=0$。这样式 (11) 中没有任何二次及以下局部多项式的贡献，包括系数随截谱发散的情形。更高阶不具备这条一般结论。

同一事实可由 Green 恒等式检查。$B_{\rm loc}(\mathcal L)$ 的 boost 边界双线性流在类光面上只含 $\mathcal L^k S$ 与 $\mathcal L^{j-1-k}S$ 的值和切向导数，其中 $j$ 是该项的次数。$p=0$ 时 $S=0$。$q=0$ 时 $T-S=0$，而 $\mathcal L(T-S)$ 在该面上的非零部分只在 $p\ge b$，那里 $S$ 恒为零。这解释了为什么选用两个分开的 $p$ 截尾。这里检查的是从同一光滑球面接触项延拓出的流，不能排除另加的缝合面项。

### 大质量和视界

对 $h=vF(\log q)/2$，在 $v\asymp\delta$ 作二进光滑分割，记相应的源为 $h_\delta$。靠近 $v=1$ 留一个正则块。$x=\log q=\tfrac12\log v-s$，所以每块的 $s$ 剖面只是平移的快速衰减函数，$v\partial_v$ 作用也保持相同估计。于是

$$
\int_{\mathbb R}\|v\mathcal L^N h_\delta(s)\|_{\mathscr K}\,ds
\leq C_N\sqrt M\,\delta^{2-N}.
$$

在式 (10) 的向量积分中，$v(\lambda+\mathcal L)h_\delta$ 的积分为零。对 $s$ 分部积分两次即可，径向函数在相应算子域内。因此

$$
\mathcal E_\lambda(h_\delta)^{1/2}
\leq C_N\sqrt M\,\delta^2\min\{1,(\lambda\delta)^{-N}\}.
\tag{12}
$$

取 $N>2$，以 $\delta=1/\lambda$ 为界求和，得到 $\mathcal E_\lambda(h)^{1/2}\leq C\sqrt M/(1+\lambda)^2$。时间平移、反射不改变范数。特别地

$$
0\le\mathcal E_\lambda(H-I)
\leq \frac{K M}{b^2(1+\lambda)^4},
\tag{13}
$$

其中 $K$ 只依赖固定截尾函数。若 $\max(1,\operatorname{sd}G)<\alpha<9$，由 [球谐插值](harmonic.md) 的质量壳界，式 (12) 对 $\rho$ 的平方积分再开方后为 $O(\delta^{(9-\alpha)/4})$，取 $N$ 足够大。故这些尾在联合耗散范数中属于楔内光滑紧支源的闭包。先截掉小 $v$ 壳，再截断各剩余块的 $s$ 即可。它比只在每个固定质量证明视界截断可行更强。

### 固定支撑的单侧界

设 $\mathcal E_b=\int\mathcal E_\lambda(H-I)\,d\rho(\lambda)$。按联合减除合并式 (8)、(11)，

$$
\boxed{\mathscr W''_0=2dX+\mathcal A'(3)-\mathcal E_b .}
\tag{14}
$$

令 $R=(A_0-A_1)/3+\mathcal A'(3)$，$R_2=3(A_2-A_0-\frac83(A_1-A_0))/40$。由 [球谐插值](harmonic.md) 的式 (2)，

$$
R-R_2=\frac{5cM^2}{24}
+15M\int_{(0,\infty)}
 \frac{d\rho(\lambda)}{\lambda(\lambda+3)^2(\lambda+8)} .
$$

式 (13) 给 $\mathcal E_b\le K' b^{-2}(R-R_2)$，$K'$ 与谱及墙的位置无关。固定 $b>\max(2,\sqrt{K'})$ 即有

$$
R-\mathcal E_b\ \geq\ R_2 .
\tag{15}
$$

不必取非线性源的无限支撑极限。若还要对 UV 的余项作上界，设 $T_3$ 为 $A_j$ 在 $s_j=0,3,8,15$ 的三阶差商的相反数。二次多项式在其中消失，常数核给 $cM^2/360$，质量项给 $M\int d\rho/[\lambda(\lambda+3)(\lambda+8)(\lambda+15)]$。逐项有

$$
15T_3\le R-R_2\le75T_3 .
\tag{16}
$$

故在二阶系数的比较中，$T_{3,\rm UV}\to0$ 与 $R_{2,\gamma}-R_{2,\rm UV}$ 的下界已足够，不要求两个 $R_2$ 分别有限。这个观察不能把 Gibbs 下界变成 UV 所需的上界。

## 只用正向态的有限差分

有另一种实现式 (4) 的充分条件，可免去对反向演化态求导。先取无源导数的固定迹系统。设历史 $\sigma_A$ 在 $W_-$ 为真源 $\sigma_t(Y)$，在 $W_+$ 为 $\sigma_T$。记 $\sigma_A,\sigma_S$ 对应的生成元为 $K_A,K_S$。令 $\rho_A(z)$ 为实际切面态沿 $A$ 推进的态，负时间段就是原来的真实态。令 $U_S(z,s)$ 表示沿 $S$ 从 $s$ 演化到 $z$。在 $z\ge s$，

$$
\begin{aligned}
O(z,s)&=U_S(z,s)\dot K_S(s)U_S(z,s)^\dagger,\\
\partial_z\operatorname{Tr}(\rho_A(z)O(z,s))
&=\frac{i}{2\pi}\operatorname{Tr}\rho_A(z)[K_A(z)-K_S(z),O(z,s)] .
\end{aligned}
$$

两端取 $z=s$ 和演化终点，再对 $s$ 积分。对有静态端部的有限演化这是恒等式，若在无穷远拼接仍要求式 (4) 的端部条件。结果可以写成

$$
\begin{aligned}
\mathscr W_t
={}&\int_{W_-}\dot\sigma_S\,\Theta_A\,d\mu
 +\int_{W_+}(\dot\sigma_S-\dot\sigma_A)\,\Theta_A\,d\mu\\
 &+\iint_{W\times W}\dot\sigma_S(X_1)
 \mathcal B_t(X_1,X_2)(\sigma_A-\sigma_S)(X_2)\,d\mu_1d\mu_2 .
\end{aligned}
\tag{17}
$$

具体说，令 $V_\sigma$ 为 $K$ 对局部源的导数，空间积分含入 $d\mu/ds$。对 $\sigma_S$ 到 $\sigma_A$ 的直线取平均，用横线表示。把 $K_A-K_S$ 写成 $\overline V(\sigma_A-\sigma_S)$ 的空间积分，把 $\dot K_S$ 写成 $V_S\dot\sigma_S$ 的空间积分。$\mathcal B_t$ 的非局部部分便是上式中 $\overline V(X_2)$ 与沿 $S$ 推到 $z=s_2$ 的 $V_S(X_1)$ 的交换子，取 $i/(2\pi)$ 乘 $\rho_A(z)$ 的期望，支撑 $s_2\ge s_1$。把单点项中 $V_S$ 改写成 $V_A$，另有局部项 $-\langle\overline{\partial_\sigma V}\rangle_A\delta_\mu(X_1,X_2)$。这正是二阶源变分要求的符号。若作用非线性但无源导数，仍不必把它线性化才得式 (17)。

在零参数，$\mathcal B_0=R_{\rm adv}$。式 (17) 的最后一项已经显含 $t^2$，所以只需混合核的**连续性**。前两个单点项所需的一阶响应只在光滑的正向源下求。事实上 $\sigma_A-\sigma_t(Y)$ 在真源上只修改 $p>1+\epsilon_0$ 的部分，可为所需的紧观察区向 $q<0$ 光滑延拓并截尾。因果性保证这个外延不影响楔内的正向响应。将 $A$ 的一阶响应和 $\mathcal B_0$ 代入式 (17)，正好恢复式 (9) 在式 (5) 中的配对。

### 含时间导数的有限核

设 $K$ 光滑依赖 $\sigma,\dot\sigma,\ldots,\sigma^{(J)}$，无其它显式时间依赖。可有任意有限个源坐标，以下省略相应的求和。记

$$
D_H O=\partial_s O+\frac{i}{2\pi}[K,O],\qquad
K_j=\frac{\partial K}{\partial\sigma^{(j)}},\qquad
V=\sum_{j=0}^J(-D_H)^j K_j .
$$

定义面变分和能量算符

$$
\mathcal C[\delta\sigma]=\sum_{j=1}^J\sum_{k=0}^{j-1}
 (-D_H)^k K_j\,\delta\sigma^{(j-1-k)},\qquad
E=K-\mathcal C[\dot\sigma].
$$

直接错项相消给 $\delta K=V\,\delta\sigma+D_H\mathcal C[\delta\sigma]$。取 $\delta\sigma=\dot\sigma$ 得

$$
D_H E=V\dot\sigma .
$$

静态时 $E=K$。因两条源在拼接端的各阶时间导数相符时面变分也相符，对这个能量有式 (4)，$V$ 取上述 Euler 变分。

若在切片坐标固定的表象中，lapse $n(s)$ 通过

$$
K[n]=n K\big(\sigma,n^{-1}\partial_s\sigma,\ldots,
(n^{-1}\partial_s)^J\sigma\big)
$$

进入开核，则 $E$ 正是内部的 lapse 插入。事实上在 $n=1$ 处，第 $j$ 个导数参数的变分为 $-\sum_{k=0}^{j-1}\partial_s^k(\delta n\,\sigma^{(j-k)})$。在演化核内分部积分，导数移至 $K_j$ 变为 $-D_H$，对紧支 $\delta n$ 得到 $\delta n\,E$。在静态坐标中改变环境的时间参数而固定图的坐标函数，正给出这种重参数化。若核还含独立的面连接、轴项或度规变分，须先纳入同一变分规则。

在依赖有限阶源导数、无其它显式时间依赖的光滑酉基底变换 $B$ 下，$\widetilde K=BKB^\dagger+i2\pi\dot B B^\dagger$。有

$$
\delta\widetilde K=B\,\delta K B^\dagger
  +i2\pi\widetilde D_H\big((\delta B)B^\dagger\big).
$$

由 $\widetilde D_H(BOB^\dagger)=B(D_H O)B^\dagger$，并从最高阶 $\delta\sigma^{(j)}$ 向下比较系数，得 $\widetilde V=BVB^\dagger$、$\widetilde{\mathcal C}=B\mathcal C B^\dagger+i2\pi(\delta B)B^\dagger$。特别地 $\widetilde E=BEB^\dagger$。这一步明确扣掉了裸时间导数的改基底项。

现在在式 (17) 的推导中改用 $O(z,s)=U_S(z,s)V_S(s)U_S(z,s)^\dagger$。令 $\Delta\sigma=\sigma_A-\sigma_S$。沿两组源导数间的直线作平均，

$$
K_A-K_S=\sum_j\overline K_j\,\partial_z^j\Delta\sigma,\qquad
V_S-V_A=-\sum_j\overline{\partial_j V}\,\partial_z^j\Delta\sigma .
$$

后一式可能用到 $2J$ 阶。因而式 (17) 保持原样，只须将混合核替换为

$$
\mathcal B_t(s,z)=\sum_j(-\partial_z)^j
\left[
\frac{i}{2\pi}\mathbf1_{z\ge s}
\operatorname{Tr}\rho_A(z)[\overline K_j(z),O(z,s)]
-\delta(z-s)\operatorname{Tr}\rho_A(s)\,\overline{\partial_j V}(s)
\right].
$$

导数击中阶跃函数的接触必须保留。静态离点部分的第二个插入正是 $V$。时间导数 $p\partial_p-q\partial_q$ 与两条视界均相切，故移导数不会单独生成视界的 delta。这里证明的是有限核的算符恒等式。对连续空间，还须控制空间分部积分的轴端项、重合点的共同重整化，并把上述 $E$ 识别为几何的协变开角能量。

### 两个独立的类光截断

若混合核有局域因果支撑 $X_1\preceq X_2$，只要 $p_1>0,q_2>0$ 就有 $p_2\ge p_1>0,\ q_1\ge q_2>0$。式 (17) 最后一项除以 $t^2$ 后，可以写成核对

$$
(p_1)_+(q_2)_+\,a_t(X_1)b_t(X_2)
\tag{18}
$$

的配对。这里 $a_t=\dot\sigma_S/(tp)$，$b_t=(\sigma_A-\sigma_S)/(tq)$ 各自光滑。因 $q_1\le2b$，第二个源在较大的 $q_2$ 处可光滑截掉。又因 $p_1\le2$、$p_2\le2b$，两者都可取紧支外延，且在 $t\to0$ 时光滑收敛。一个插入只截 $p$，另一个只截 $q$。额外在每个插入上同时截两个方向会引入不必要的尖点。

以下给出不依赖标度次数的投影判据。设静态核在整个 dS 乘积上是同时等距不变的分布。将它乘任意紧支光滑函数，再按 $(p_1,q_2)$ 推前到零点邻域，得到光滑密度。只靠近其中一个零点时，按该单一坐标推前也有同样结论。

为证此事，用嵌入坐标上的两个无穷小等距变换

$$
L_j^p=y_j\partial_p-\tfrac12 q\partial_{y_j},\qquad
L_j^q=y_j\partial_q-\tfrac12 p\partial_{y_j}.
$$

在两个点上同时作用。$L_j^p$ 将 $p_1$ 变为 $y_{1,j}$ 且不动 $q_2$，$L_k^q$ 将 $q_2$ 变为 $y_{2,k}$ 且不动 $p_1$。在 $p_1=0$ 时 $|y_1|=1$，在 $q_2=0$ 时 $|y_2|=1$。用有限分割使各自选中的分量远离零。推前的 Fourier 变换用相位 $\xi p_1+\zeta q_2$，按 $|\xi|,|\zeta|$ 较大者选择相应生成元，除以该局部非零分量再分部积分。由不变性，生成元落到分布本身给零，故可作任意多次，超过分布在紧集上的阶数后即得任意幂衰减。

这个论证也给出一个具体的非静态充分条件。若 $\mathcal B_t$ 有因果外延，在紧集上分布收敛到 $\mathcal B_0$，且在上述同时生成元作用至 $N+4$ 次后，所有所得分布均有同一个与 $t$ 无关的 $N$ 阶界，则 Fourier 变换有一致 $O((1+|\xi|+|\zeta|)^{-4})$ 界。推前密度于是局部一致收敛，式 (18) 对应的配对收敛。在远离一个或两个零点的区域只用单一投影或通常的光滑收敛。还可直接假设这些局部推前为弱收敛的有限测度，因为正部函数连续。所用的锐截断须由同一因果配对实现，不能另在视界加独立接触。

对静态质量积分，这里的共同有限阶界也可直接验证。在全局 dS 时间 $\tau$ 的任一紧区间内，令 $U=\cosh\tau\,R_{\lambda,\rm ret}f$，有

$$
U''+(\lambda-1-\operatorname{sech}^2\tau\,\Delta_{S^2})U
=\cosh\tau\,f .
$$

将 $|U'|^2+(1+\lambda)|U|^2+\operatorname{sech}^2\tau\,|\nabla U|^2$ 对 $S^2$ 积分，求导并用零初值，得到与 $\lambda$ 无关的有限区间能量界。再用 $\lambda R_{\lambda,\rm ret} f=f-R_{\lambda,\rm ret}\mathcal L f$，大质量多一阶衰减。对双变量测试函数可在未作用的变量上再控制两阶导数，用三维 $H^2$ 到连续函数的嵌入在该变量取值。结合联合减除即得共同的分布阶数，超前逆同理。这说明静态核对式 (18) 的配对确实可由联合截谱传递。

对固定质量，式 (18) 的锐截断与先在楔内算超前逆给出同一配对。可先把正部函数乘上在零点附近为零的光滑截断。由因果支撑，所需区域便是楔内紧集。再在全局有限时间带上用刚才的能量界，两个截断的源均在 $L^2$ 中收敛。这里对单质量的 $L^2$ 极限不需要在质量无穷大时保持一致，一致控制已经由投影给出。

在静态配对中还需检查局部导数是否击中正部函数。让 $\mathcal L$ 始终作用在第二个变量。第一插入只取 $p_1\le2$，在与它重合的 $q_2=0$ 邻域内，$\sigma_A-\sigma_S=\sigma_t(Q)$。对只依赖 $q$ 的函数，$\mathcal L=D_q(D_q+2)$，故任意次作用在 $\mathbf 1_{q>0}\sigma_t(Q)$ 上都没有视界接触。$\chi(p_2/b)$ 的变化区与第一插入分离。这样式 (18) 在零参数处确实给出前述楔内的接触计算，对常系数多项式的这一核对还适用于有限参数。

若径直使用 $\sigma_t(S),\sigma_t(T)$ 两条历史，则有潜在问题。对无方位角依赖、在 $q=0$ 为零的光滑 $D(p,q)$，

$$
\mathcal L^2(\mathbf 1_{q>0}D)
=\mathbf 1_{q>0}\mathcal L^2D
+16\delta(q)\,\partial_p^2\partial_qD(p,0).
$$

这是由 $\mathcal L$ 中的混合项 $(2pq-4)\partial_p\partial_q$ 直接得到的。以对数源为例，$D=\sigma_t(T)-\sigma_t(S)$ 在 $p\le2$ 时有 $\partial_qD(p,0)=-\tanh t/[2(1+\tanh t\,S(p,0))]$，二次 $p$ 导数一般非零。与第一插入相乘虽只从 $t^3$ 开始，仍不宜在固定 $t$ 去正则时忽略。式 (3) 后的非线性历史避开了这项。

式 (17) 避免预设反向态在视界上可微。它仍要求正向态与另一套动力学间的混合交换子在同一减除下有上述连续性。一般的光滑源极限没有自动给出这一点。在静态二阶层面，局部多项式的检查已在上文给出。

一个可直接检查的情形是固定二次动力学的玻色场与线性外力。沿 $S$ 演化线性场只在齐次解之外增加一个数乘恒等算符的特解，交换子与 $\rho_A$ 和 $S$ 都无关。因此无源导数时混合核就是静态核。这里检验的是驱动演化，不声称一般高斯理论的复合位移或质量变分也有常数交换子。

反过来，单有因果支撑和光滑测试函数上的收敛还不够。选 $p_1=0,q_1=1$ 和 $p_2=1,q_2=0$、横向 $y_1=y_2$ 的两点，第二点严格在第一点类时未来。在它们的小邻域把 $p_1,q_2$ 当作两个局部坐标，其余坐标乘上单位积分的光滑截断。对 $f\in C_c^\infty(\mathbb R)$ 取局部密度

$$
\delta^{-4}f''(p_1/\delta)f''(q_2/\delta)\,dp_1dq_2 .
$$

对光滑函数分部积分四次得到 $O(\delta^2)$，但与 $(p_1)_+(q_2)_+$ 配对为 $f(0)^2$。这只是说明弱收敛的逻辑边界，没有把这个密度实现为物理交换子。

## 有限墙的法向功

本节的 $C=\cosh x,\ S_c=\sinh x$ 均为墙的量。选择基准墙 $C_r=\eta C$、$x_r=\operatorname{arcosh} C_r$，$\eta=\operatorname{sech}t$。这是按交圈相同选取，区别于直接令 $x_r=x+\log\eta$。交圈半径严格相等。偏心球墙在静态坐标的法向图为 $x_r+\sigma_t(Y)$，满足

$$
\cosh(x_r+\sigma_t)+\tanh t\,Y\,\sinh(x_r+\sigma_t)=C_r .
$$

因此 $\sigma_t(0)=0$，$x_r''(0)=-\coth x$，$\sigma'_0(Y)=-Y$，$\sigma''_0(Y)=\coth x\,Y^2$。以此隐函数在 $Y,Q$ 的值按式 (3) 后的规则构造两条法向图。固定 $b$ 后小 $t$ 时均为光滑微扰，切面附近的 $T$ 图与实际墙精确相符。

若墙源和耦合随法向图按同一协变规则移动，$X=W_x$ 是完整位移，含体压力、面应力和混合矩，见 [帽态的墙位移](cap-wall.md)。此时 $d=\coth x$。常数图给 $A_0=-W_{xx}$。对固定 $x$ 的球墙作等距平移，其图的一、二阶变化为 $-Y$ 和 $d(Y^2-1)$。用欧氏 $\langle Y^2\rangle=1/4$ 得

$$
A_1=-3dW_x .
$$

式 (4) 的 $\Theta$ 在此是**完整法向功密度**。若将移动墙拉回到固定坐标域，协变变分将体上的 Lie 导数插入分部积分到墙，额外的切片变分必须跟着变换。对法向位移只取诱导度规的迹，或把随角面基底变化的裸生成元代入式 (4)，都不由本计算支持。

将式 (14) 与 [实时变分](pulse.md) 的有限墙系数合并，$\delta_t f=f_t-\eta f_0$。保留主要的三项可得

$$
\begin{aligned}
&\partial_t^2\left[W(x_r)-\eta W(x)-\delta_t f\,W_x+\mathscr W_t\right]_{t=0}\\
&\qquad=\left[1-\frac23(\coth x+\tanh x)\partial_x+\frac13\partial_x^2\right]W
 +R-\mathcal E_b .
\end{aligned}
\tag{19}
$$

一阶项精确为零。上式微分算子精确消去 $S_c^3$，且 $\coth x+\tanh x-2=O(C^{-4})$。另外仍有 $-\delta_t h\,X_{0|\gamma}$、混合矩、交圈和可能的面连接项。$X_{0|\gamma}$ 是 UV 位移在流态的期望，不能以球面 $W_x$ 替换。

### 绝对流的 UV 校准

若能对绝对量 $\Psi=N_{\rm abs}-S_{\rm ent}$ 用同一熵弦上界，可以只在流的一边做动态 Gibbs 变分。一个必要的常数核对如下。对 UV 绝对量，暂设

$$
W_0=d_3 C^3+d_1 C+F_0+O(C^{-1}),\qquad X_0=\partial_x W_0
$$

且导数有相应渐近，或在局部平移窗中按分布取有限部。在同一静态开核和 $0^+$ 跳面约定下，半球值的几何部分为

$$
W_0-(f_0+h_0)X_0,\qquad
 f_0=\frac{S_c}{3C},\qquad h_0=-\frac{(C-1)^2}{3C S_c^3}.
$$

其常数是 $F_0-2d_3$。若 UV 的弦差为 $(1-\eta)(F_0-2d_3)$，且 $(X_{0|\gamma}-X_0)/C^3\to0$，则

$$
-\delta_t h\, X_{0|\gamma}\ \longrightarrow\ -2d_3(1-\eta).
$$

这与 UV 上界中的同项抵消。式 (19) 的微分算子作用在 $W_0$ 上趋于 $F_0$。这样可以处理绝对流的正谱。这里校准的是两侧的数值，仍须证明 UV 弦差确实取该值。尤其要排除半球处被误算成常数的有限周长项，及独立的角面贡献。

## 尚未排除的障碍

* 式 (3) 避免了在双曲固定集取 $u f(s)$ 的非光滑延拓，但不能在两处视界同时作任意平滑的零延拓。若 $S$ 在 $p=0$ 的全部横向导数为零，且 $T-S$ 在 $q=0$ 的全部横向导数为零，则它们在 $p=q=0$ 的一阶导数均为零。这与切面邻域 $T=(p+q)/2$ 矛盾。一般的两个独立光滑外延也会改变跨视界的因果初值。式 (12) 解决了二点耗散范数中的截止问题，未证明非线性演化可以任意跨越该视界。
* 要在固定正 $t$ 先去正则再用式 (14)，一个充分条件是式 (4) 在极限中成立，端部额外功为 $o(t^2)$，并且两个实际密度差商 $(\Theta_S(t)-\theta)/t,(\Theta_T(t)-\theta)/t$ 在配对 $\dot S,\dot T$ 时趋于式 (9)，在配对其余光滑系数时有足够的局部有界性。这样只需功密度的一阶弱响应，无须熵的二阶极限。式 (1)–(15) 严格确定候选导数及其质量积分，不由二点核单独推出这个非线性弱极限。
* 另一种足够条件是共同调节本身给出二阶弦不等式，或给出在 $t\downarrow0$ 时误差一致为 $o(t^2)$ 的版本。那时式 (15) 允许只将三个光滑球谐及静态量传到极限。若只有每个固定 $t$ 的极限上界，仍不可直接对调节量求导后取极限。
* 有限墙上需要确认为实际法向位移所用的同一源族、协变切片连接、视界荷和 null 参考演化。光滑球面多项式接触的计算不确定这些独立数据。尤其式 (4) 所涉的是整片移动墙上的功，不能用单个 null 切口的位移小量代替。
