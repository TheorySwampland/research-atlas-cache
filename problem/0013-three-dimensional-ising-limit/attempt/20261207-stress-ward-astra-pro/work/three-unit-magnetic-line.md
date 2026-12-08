# 三个面电流单位的方向与磁端连线

在原六源配无源的两流中保留四角 $I=\{A,B,C,D\}$ 及上、下实际磁端 $y,z$。沿用[两枚单角磁端的逐重数公式 (1)–(3)](single-corner-magnetic-placement.md)。$k,l$ 是面内两色在切向 $q$、法向 $n$ 键上的总单位数。取两类互斥事件 $21=\{k=2,l=1\}$、$12=\{k=1,l=2\}$。剪切标记为 $L=\mathbf1_{B\leftrightarrow C}-\mathbf1_{A\leftrightarrow D}$。在这两类内，只要 $L\ne0$，面键便连起三角，单角与三角各接一枚磁端。写 $L_y,L_z$ 为按单角所接磁端拆开的 $L$。在每一面元 $x$、每一对磁端上，按真实六源矩 $A_6^G$ 加权的两种放置给
$$
 \begin{aligned}
 A_6^G\mathbb E[L_y\mathbf1_{21}+L_z\mathbf1_{12}]&=c_3N_x+J_x,\\
 A_6^G\mathbb E[L_z\mathbf1_{21}+L_y\mathbf1_{12}]&=c_3N_x-J_x,\qquad
 c_3=4\beta_c^3\pi_0 G_H(A,B)>1/6000 .                              \tag{1}
 \end{aligned}
$$
$H$ 为删去四条面键的图，$\pi_0=Z_H/Z_G$。$N_x=\langle(\sigma_A\sigma_D-\sigma_B\sigma_C)\sigma_y\sigma_z\rangle$ 是原剪切。两笔都是未加辅助权的原电流构形的读数。

正 Coulomb 分支上，**把两磁端连线与切面的交点沿第二切向轴平移成一直线**。按此线划分面元，可以至绝对 $o(1)$ 测出 $J_x$ 在全切面上的整个正部与负部，包含两磁端在 $q$ 方向的投影之间。两部均有非零的显式首项，见 (4)–(5)。

## 单磁偶极留下的差

取四角两个过键镜的单奇字符 $q,n$，在右上角取正。$Q_i$ 是单角自旋的 $i$ 字符投影，$P=\sigma_A\sigma_B\sigma_C\sigma_D$，$K_i(w)=\langle Q_i\sigma_w\rangle$。令 $M_i,V_i$ 分别在该矩中乘 $(1-P)/2,(1+P)/2$，有 $K_i=M_i+V_i$。记 $[F,H]_-=F(y)H(z)-F(z)H(y)$，$a=4\beta_c^3$。逐处有
$$
               J_x=-4a\big([V_q,M_n]_- -[V_n,M_q]_-\big).             \tag{2}
$$
事实上按切向与法向交换，未分归属的 $21,12$ 各给 $c_3N_x$。[单色 $AD$ 源的重数系数](two-unit-magnetic-turn.md) 可直接求出：删面图上，$G_\times p_{21}$ 是 $\beta_c^3\pi_0/2$ 乘 $\langle\sigma_A\sigma_D(E_{AB}+E_{CD})^2(E_{AC}+E_{BD})\rangle_H$，$E_{ij}=\sigma_i\sigma_j$。括号的自旋多项式为 $4(E_{AB}+E_{CD})$，得 (1) 中的常数。用 $\tanh\beta_c\ge1/5$、$\pi_0>7/10$ 及经第三轴绕行的三键路 $G_H(A,B)\ge\tanh^3\beta_c$，得所列严格下界。以 $B_{kl}$ 记原两种单角归属的差，则 $J_x=(B_{21}-B_{12})/2$。在上述逐重数公式中，二次、一次交换只将 $q,n$ 两单奇字符的系数对调；常字符、双奇字符均消去，留下 (2)。这里两个磁端仍在原格相同位置。

两个互补的局部单奇磁腿均保留原偶极的固定比例。远磁端置于 $q$ 镜的正半边时，
$$
                 c K_q(w)\le V_q(w),M_q(w)\le K_q(w) .              \tag{3}
$$
$n$ 方向同理，负半边同时变号。$M_i$ 的下界可用[两镜的四色正展开 (4)](plaquette-current-support.md)。为证 $V_q$ 的下界，只关于 $q$ 过键镜折叠。令 $a,b$ 为两条横面键的镜轨道，$D_a,D_b$ 为各键右端减左端的半差。$Q_q=(D_a+D_b)/2$。给定奇自旋站集 $U$，$D$ 自旋在 $U$ 上以铁磁耦合 $2\beta_c$ 取值；其余站只带偶自旋。$P=1$ 恰在 $a,b$ 同为奇站或同为偶站。因此 $V_q$ 就是在 $Q_q$ 的读数中要求 $a,b\in U$。当 $a,w\in U,b\notin U$ 时，把 $b$ 添入 $U$。在每站保留原符号自旋，变换只改动 $b$ 的有限条有界边权及过镜自键，所以新域概率至少是原概率的固定正比例。域内二点 $G_{U\cup b}(a,w)\ge G_U(a,w)$ 由 GKS。每个像至多计两次。对另一站标记 $b$ 作相同的比较即可；若远站在此奇镜上选取为镜对的正代表，物理磁端的奇投影正好是该 $D_w$。这也说明 (2) 在 $x_q<\min(y_q,z_q)$ 时逐格非负，在 $x_q>\max(y_q,z_q)$ 时逐格非正。

## 按两磁端连线分开原构形

记 $Y=y/R,Z=z/R$，将法向切面取为零。设 $h=Y_n-Z_n>0$，$X\in\mathbb R^2$ 为放缩面中心，嵌在法向坐标零处，令
$$
 \xi(Y,Z)=\frac{|Z_n|Y_q+Y_nZ_q}{h},\qquad
 H(Y,Z;X)=\frac{h(X_q-\xi(Y,Z))}{|Y-X|^3|Z-X|^3}.
$$
取 $\sigma_{x,y,z}=+1$ 当 $X_q<\xi(Y,Z)$，$-1$ 当 $X_q>\xi(Y,Z)$，相等时任取一号。固定非零接触记录、原磁权 $\gamma\omega_{yz}$，有
$$
 \gamma\sum_{x,y,z}\omega_{yz}\left||J_x|-\sigma_{x,y,z}J_x\right|=o(1). \tag{4}
$$
正 Coulomb 分支上还有
$$
 \begin{split}
 A_R^{\rm abs}:=\gamma\sum_{x,y,z}\omega_{yz}|J_x|
 ={}&2a\gamma A_c^2 b_R(1-b_R)\frac{R^2}{\chi_R}\\
 &\quad\cdot\int g(Y)f(Z)\!\int_{\mathbb R^2}|H(Y,Z;X)|\,d^2X\,dY\,dZ+o(1).
                                                                    \tag{5}
 \end{split}
$$
两部绝对质量各为 $A_R^{\rm abs}/2+o(1)$。$A_c=\lim_{j\to\infty}jG(jq)>0$；$b_R$ 是在原格固定参考方向测到的 $M_q/K_q$，与磁窗无关，(3) 给 $c\le b_R\le1-c$。所以 (5) 的首项有固定正上下界。弱分支的 $A_R^{\rm abs}$ 本身至多 $C\delta_R$，(4) 也成立，$\delta_R=\chi_R/R^2$。

为证，分离宏观紧集上 $M_i=b_R K_i+o(R^{-2})$，$V_i=(1-b_R)K_i+o(R^{-2})$；立方对称使 $i=q,n$ 用同一个 $b_R$。[单点偶极幅度及格上参考比 (4)](plaquette-magnetic-quadrupole.md) $K_i(w)=-(A_c/2)R^{-2}\partial_i|w/R-X|^{-1}+o(R^{-2})$。两偶极相乘给
$$
 [K_q,K_n]_-=(A_c^2/4)R^{-4} H(Y,Z;X)+o(R^{-4})
$$
一致于所有缓冲磁端。其分子是 $(Y_q-X_q)Z_n-(Z_q-X_q)Y_n=h(X_q-\xi)$；第二切向坐标只进入两个正分母。因而 (2) 中 $J_x=-2a A_c^2 b_R(1-b_R) R^{-4}H+o(R^{-4})$。局部误差即使先对各面元和端点取绝对值，在半径 $TR$ 的切盘仍为 $o_T(1)$。在盘外，(2)、(3) 及原磁腿一阶差给每个二倍壳的逐点上盖 $Ca_l^2/l^2$，$a_l=\chi_l/l^3\le C\delta_R/l$。如[单角整面求和](single-corner-magnetic-placement.md)，加回原磁权后尾至多 $C\delta_R/T^2$。这也给弱分支的全平面界。由 $||v|-s v|\le2|v-v_0|$（$s v_0=|v_0|$），无需对直线附近作除法即得 (4)–(5)。固定原磁端的整面 $\int H=0$：在面内 Fourier 表示中，相乘的两磁核分别给 $e^{-|Y_n||p|}/|p|,e^{-|Z_n||p|}/|p|$，交换切向与法向导数的端点时，二者的符号同时翻转。也可用[原归属差的逐磁端整面消去 (1)](single-corner-magnetic-placement.md)。取窗任一侧投影外相距固定宏观间隔的矩形使 $|H|$ 一致有正下界，故正部、负部均严格达到阶一。

在 (1) 中，若 $\sigma=+1$ 取第一行的两种构形，若 $\sigma=-1$ 取第二行的两种构形；余下的取互补集。两个互斥的原六源读数在整个切面因而分别是
$$
                    c_3N_1 + A_R^{\rm abs}+o(1),\qquad
                    c_3N_1 - A_R^{\rm abs}+o(1).                    \tag{6}
$$
以 $\gamma\omega_{yz}$ 求和和取号的顺序如 (4)。这些选择只读实际开边重数、磁端归属及两端点的位置。若 Ward 匹配，则 (6) 各自须给 $c_3\mathcal C_R/r\pm A_R^{\rm abs}+o(1)$。两笔共享的 $c_3N_1$ 系数仍须由原四、六次体项与固定接触匹配，(4)–(5) 定出了两笔之间的差。

## 同时保留全部奇总重数

以上构形还可扩到面内两方向都有电流且总重数为奇的整个事件。将 $21$ 换成 $k$ 正偶、$l$ 奇，将 $12$ 换成 $k$ 奇、$l$ 正偶，(1)–(6) 全部照用，只须把 $a$ 换成
$$
                    a_{\rm odd}=[\cosh(2\beta_c)-1]\sinh(2\beta_c),
 \qquad c_{\rm odd}=a_{\rm odd}\pi_0 G_H(A,B).                       \tag{7}
$$
确实固定正偶 $k$、奇 $l$ 时，(2) 的逐重数生成式仅把 $a$ 换成 $(2\beta_c)^{k+l}/(k!l!)$，因为每个字符的两个变量只取 $\pm1$。对未分归属的剪切系数也是如此：单色 $AD$ 中两方向面键能为零或 $\pm2$，取幂时 $k,l$ 的奇偶固定，所以去掉这同一阶乘权后，与 $21$ 的自旋矩完全相同。对全部这些 $k,l$ 及它们交换后的事件分别求和便得 (7)。任意一对这类正重数的取向差除以自身的阶乘权后，都有同一条几何分界线；所有奇总重数已经在原律下求尽。

## 用两种归属差的一阶矩恢复原平移接触

还有一个不含绝对值的原磁窗标定。仍取正 Coulomb 分支，用上节的 $a_{\rm odd}$ 代替 $a$，记相应的 $J_x$ 为 $J_x^{\rm odd}$。令 $B_*(x)$ 是[单角标量与四极矩读数 (4)、(7)](single-corner-magnetic-placement.md)中的原归属差。令 $c_0=(1-e^{-2\beta_c})^4$，$v_R,m_R$ 是同文标量与双奇磁腿的幅度。定义两个一阶矩
$$
 M_+=\gamma\sum\omega_{yz}X_q B_*(x),\qquad
 M_-=\gamma\sum\omega_{yz}X_q J_x^{\rm odd},\qquad X_q=x_q/R .
$$
这里 $x_q$ 取实际面中心的格坐标。沿同一原记录，
$$
 -\frac{1}{4\pi\gamma A_c}
 \left(\frac{M_+}{c_0 v_Rm_R}
        +\frac{M_-}{2a_{\rm odd} b_R(1-b_R)}\right)
        =\langle F_f F_g\rangle+o(1).                                \tag{8}
$$
两份系数只需单磁端标定，(3) 及标量、四极矩比较保证分母均远离零。特别将 $M_+,M_-$ 内的上窗换为原格中心差 $g_{R,q}(Y)=R[g(Y+q/R)-g(Y-q/R)]/2$，(8) 的右边恰为 $\mathcal C_R+o(1)$。这样固定接触和 (6) 的两笔物理剪切都可在同一有两枚真实磁端的六源并图中读出。

证明时记 $w=Y_\parallel-Z_\parallel$、$s=(h^2+|w|^2)^{1/2}$，$u=(\cos\theta,\sin\theta)$。为取 (5) 中 $J_x$ 的第一矩，按二倍壳带 $|X_q|$ 求尾至多 $C\delta_R/T$。在连续切面写 $A(X)=|Y-X|^{-1},B(X)=|Z-X|^{-1}$，$\Lambda=|\nabla_X|$。相应的混合偶极行列式为 $H=-\partial_q A\,\Lambda B-\partial_q B\,\Lambda A$，此处 $\partial_q$ 作用在面坐标 $X$。乘 $X_q$ 积分，分部求导给 $\langle B,\Lambda A+[X_q,\Lambda]\partial_q A\rangle$，乘子恰为 $|p|-p_q^2/|p|$。如同上引一阶矩，可先用同一个平滑低频截断再移去；在实空间 $\partial_q A,\Lambda B$ 分别是 $O(|X|^{-2}),O(|X|^{-3})$。去掉 $|p|<2\eta$ 的一阶腿在 $|X|\le 1/\eta$ 有 $O(\eta^2)$ 的误差，它与 $O((1+|X|)^{-2})$ 的另一腿或另一截断误差相乘、再乘 $|X|$ 积分，费用至多 $O(\eta)$。外部各截断一阶腿由二倍频壳分部积分一致上盖为 $C|X|^{-2}$，故余下的带矩误差也至多 $O(\eta)$。两磁核的面 Fourier 变换是 $2\pi e^{-|Y_n||p|}/|p|,2\pi e^{-|Z_n||p|}/|p|$。于是
$$
 \begin{split}
 D_-(w,h):=\int X_q H\,d^2X
 &=\int_0^{2\pi}(1-u_q^2)\frac{h\,d\theta}{h^2+(w\cdot u)^2}\\
 &=\frac{2\pi}{s+h}\left(1-\frac{w_2^2}{s(s+h)}\right).
 \end{split}
$$
末式可将 $u$ 分解到 $w$ 平行和垂直两轴，两个平方分量的积分分别为 $2\pi h/[s(s+h)]$ 和 $2\pi/(s+h)$，$w=0$ 时由连续性取值。$M_-$ 因而等于 $-2a_{\rm odd}\gamma A_c^2 b_R(1-b_R)(R^2/\chi_R)\int gf D_-+o(1)$。$M_+$ 的原先公式中对应 $D_+$ 的角因子为 $1+u_q^2$。两者相加后角积分为 $4\pi/s$，$s=|Y-Z|$；而 $\langle F_fF_g\rangle=A_c(R^2/\chi_R)\int gf/s+o(1)$。这证明 (8)。积分误差对原窗口支撑中的端点一致，$g_{R,q}$ 一致有界且在连续极限趋于 $\partial_q g$，故同一推导用于该有号窗。

例如两磁端的第二切向坐标相同时，$D_-=2\pi/(s+h)$。对外端切向差分后，混合偶极项在连续极限的接触核中所占比例正是 $s^2/[2(s+h)^2]$（$w_q>0$），介于 $1/8$ 与 $1/2$；标量、四极矩项给余下部分。式 (8) 在原三维磁窗上给出完整接触的读数。将它代入 (6)，剩下须证明原不分归属的角标记与这两个已标定的一阶矩之间的阶一匹配。

同一标定还可在**两枚磁源都固定为实际格点**时恢复接触。保持同一个宏观切向原点，定义
$$
 U_R(y,z)=-\frac{R}{4\pi A_c}\sum_x X_q
  \left[\frac{B_*(x;y,z)}{c_0 v_Rm_R}
        +\frac{J_x^{\rm odd}(y,z)}{2a_{\rm odd}b_R(1-b_R)}\right].
$$
正 Coulomb 分支上，两端法向缓冲为 $cR$，在原窗及其切向小宏观邻域内一致有
$$
 \frac{R}{2G(y,z)}\,[U_R(y-q,z)-U_R(y+q,z)]
 =\frac{R}{2G(y,z)}\,[G(y-q,z)-G(y+q,z)]+o(1).                      \tag{9}
$$
两边使用同一实际二点归一化。事实上上面取宏观盘、作 Riemann 和以及矩尾估计都逐端点一致，因此 $R(U_R-G)=o(1)$ 在该邻域一致成立。还需要一格差的精度。对 (2) 与 $B_*$ 中任一固定局部字符腿 $F_\alpha(u)$，在距面元 $l\gg1$ 时，
$$
 |\Delta_q^2 F_\alpha(u)|\le C l^{-3-|\alpha|}.
$$
沿端点与方格分离距离最大的一根坐标轴作 OS 转移。[局部字符在所有坐标镜的反射平方 (5)–(6)](plaquette-magnetic-quadrupole.md)使各经 $cl$ 层缓冲后的两个态范数分别为 $O(l^{-1/2-|\alpha|})$、$O(l^{-1/2})$。在剩下的 $cl$ 层上，若 $q$ 沿转移取法向二阶差，乘子 $(1-e^{-E})^2 e^{-clE}$；若 $q$ 切于转移面，单磁态谱锥给 $|e^{ip_q}-1|^2 e^{-clE}\le C/l^2$。由此得该界，普通磁腿的同阶估计也适用。只移动 $y$ 时，带两阶额外格差的每个局部乘积至多 $Cl^{-6}$。按二倍壳加 $|X_q|$ 再乘 $U_R$ 中的 $R$，故 $|\Delta_q^2(U_R-G)|\le C/R^3$。在 $m=\lfloor\eta R\rfloor$ 步上用割线斜率控制一阶格差，乘 $R^2$ 后上界为 $o_R(1)/\eta+C\eta$，可先固定 $\eta>0$ 再令其趋零。因 $G(y,z)\asymp R^{-1}$，得 (9)。这一步控制了直接差分真实格点磁源造成的误差，无需对原磁窗分部求和。
