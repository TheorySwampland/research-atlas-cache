# 固定每一对磁端后的单角归属

在[原格的三角与单角检验 (1)](two-unit-magnetic-turn.md)中，$y$ 在切面上方、$z$ 在下方。固定面元 $x$，$I=\{A,B,C,D\}$ 的右上角为 $D$，$T=I\cup\{y,z\}$。用 $k,l$ 记两色合计在两条切向键、两条法向键的总单位数。以下均取 $k,l\ge1$。$L=\mathbf1_{B\leftrightarrow C}-\mathbf1_{A\leftrightarrow D}$ 非零时，两条相邻面键已接通三枚角，第四角单独接一枚磁端。按其接到 $y$ 或 $z$，将原带符号读数分为 $L_y,L_z$，两者在 $L=0$ 时均置零。记
$$
 B_{kl}(x;y,z)=A_6^G\,\mathbb E^{T,0}[(L_y-L_z)\mathbf1_{k,l}],
 \qquad A_6^G=\langle\sigma_T\rangle .
$$
权 $\gamma\omega_{yz}$、$N_x,N_1$ 及 $p_{kl}$ 均同上引原检验，$a_l=\chi_l/l^3$，$\delta_R=Ra_R$。下文在磁端对固定时先取完整切面。对原窗有
$$
 \gamma\sum_{y,z}\omega_{yz}\sum_{k,l\ge1}
           \left|\sum_x B_{kl}(x;y,z)\right|=o(1).                     \tag{1}
$$
弱分支还允许将绝对值移至逐面元，得 $O(\delta_R)$。正 Coulomb 分支中 (1) 用到了整面积分，而且逐处的绝对值一般达到阶一，见 (6)。这样即使对每对磁端及每组重数分别选取哪一端接单角，其整面读数也在绝对 $o(1)$ 内等于相应未分端读数的一半。此处允许上下磁端距切面不等，亦可在原正窗权上另乘任意有界的端点对权。

## 换色后只剩两条单磁腿

写 $e_A=e_D=1,e_B=e_C=-1$，$D_{iv}=\mathbf1_{i\leftrightarrow v}$。当 $k,l\ge1$，
$$
 L_y-L_z=\tfrac12\sum_{i\in I} e_i(D_{iy}-D_{iz}).                  \tag{2}
$$
四角全通时同一列的四个系数之和为零。否则，若单角 $s$ 接 $y$，两列角标记之和依次为 $e_s,-e_s$，交换两端则同时变号。若单角在面外绕回三角，归入全通情形。

以方格中心为坐标原点，在 $q,n$ 两道过键镜下用 $\alpha=(\alpha_q,\alpha_n)\in\{0,1\}^2$ 表示字符，$d=(1,1)$。取 $\chi_\alpha(D)=1$，向左、向下反射各乘 $\tau_\alpha=(-1)^{\alpha_q}$、$\eta_\alpha=(-1)^{\alpha_n}$。令
$$
 Q_\alpha=\tfrac14\sum_{i\in I}\chi_\alpha(i)\sigma_i,\quad
 P=\prod_{i\in I}\sigma_i,\quad
 V_\alpha(v)=\langle Q_\alpha(1+P)\sigma_v/2\rangle,\quad
 M_\alpha(v)=\langle Q_\alpha(1-P)\sigma_v/2\rangle .
$$
设 $[F,H]_-=F(y)H(z)-F(z)H(y)$。逐处有
$$
 B_{kl}=-4\frac{(2\beta_c)^{k+l}}{k!l!}
 \sum_\alpha e^{-2\beta_c(\tau_\alpha+\eta_\alpha)}
       \tau_\alpha^k\eta_\alpha^l [V_\alpha,M_{\alpha+d}]_- .          \tag{3}
$$
事实上将水平、法向面键的耦合分别改成 $s\beta_c,t\beta_c$，在 (2) 右侧对 $i,v$ 换色，保留总重数。因子是一条单角单磁腿和一条互补三角单磁腿，两者都保留配分比 $Z_{s,t}/Z_G$。对两种磁端放置取差。$P=-1$ 时成对的面键能之和均为零，两条局部腿分别为 $+M_i,-M_i$，其中 $M_i=\sum_\alpha\chi_\alpha(i)M_\alpha$。$P=1$ 时方格自旋是某个字符乘共同符号，故两条局部腿有相同部分
$$
 V_i(s,t)=\sum_\alpha\chi_\alpha(i)
   e^{2\beta_c[(s-1)\tau_\alpha+(t-1)\eta_\alpha]}V_\alpha .
$$
两乘积之差为 $-2[V_i(s,t),M_i]_-$。用 (2) 的 $1/2$ 和角标记作字符正交，再取 $s^kt^l$ 系数即得 (3)。等式可以先在关于两道镜对称的有限自由图计算，再耗尽。

## 逐端点的整面相消

内盘和二倍壳上以 $b\gtrsim R$ 记面元至端点的距离尺度，两腿均受 $C a_b/b^{|\alpha|}$ 控制。[两镜字符的磁腿界 (4)](plaquette-current-support.md) (3) 每项共带两阶格差。对所有重数绝对求和仅花固定常数，于是逐面元有 $\sum_{kl}|B_{kl}|\le C a_b^2/b^2$。每壳有 $O(b^2)$ 个面元，$a_b\le C\delta_R/b$，原磁权总和为 $O(R/a_R)$。这给出 $C\delta_R$ 的整面绝对界，也把半径 $HR$ 外的贡献压到 $C\delta_R/H^2$。

正 Coulomb 分支上，固定宏观盘内 $V_\alpha,M_\alpha$ 各是其普通磁腿 $\langle Q_\alpha\sigma_v\rangle$ 乘与端点无关的有界尺度系数，加一致的 $o(R^{-1-|\alpha|})$。[标量、偶极和四极矩的单点极限 (1)、(4)](plaquette-magnetic-quadrupole.md) 取缩放后面内位移 $w$、有符号法向距离 $s$，$K(w,s)=(|w|^2+s^2)^{-1/2}$。相应普通腿的首项为 $A_cR^{-1-|\alpha|}(-1/2)^{|\alpha|}\partial_q^{\alpha_q}\partial_s^{\alpha_n}K$，$A_c=\lim jG(jq)$。对 $[V_\alpha,M_{\alpha+d}]_-$，两种放置共用同一对系数。

这两个连续乘积的切面积分对每个 $Y_n>0>Z_n$ 相等。取切向二维 Fourier 变换，$K$ 的乘子为 $2\pi e^{-|s||p|}/|p|$。把同一个 $p$ 配给上磁端，$-p$ 配给下磁端。两腿合计恰有一次切向与一次法向导数。交换导数所属的两端，切向因子变号，法向因子 $-\operatorname{sgn}(s)|p|$ 也变号；未微分的乘积及平移相位不变。因此两个乘子逐动量相等。这些平面积分在空间绝对收敛；也可先截断低动量再取极限。原窗的法向缓冲给固定盘上一致的 Riemann 和。先固定 $H$，再用上段一致尾令 $H\to\infty$，便有 $\sup_{y,z}R^2|\sum_x[V_\alpha,M_{\alpha+d}]_-|\to0$。乘回磁权与可求和的重数系数，得到 (1)。原对称窗由整体反射给出的相等，在这里提升为在磁端对和重数上均可先取绝对值。

## 一个保留正权的重数选取

对一方向的正重数，偶数全部保留，奇数以 $t_c=\tanh\beta_c$ 的概率保留。两个方向独立；等价地直接乘确定的权 $w_kw_l$，$w_0=0$。用 $B_* = \sum w_kw_l B_{kl}$ 记该检验的两端放置差。置
$$
 c_0=(1-e^{-2\beta_c})^4,\qquad c_*=c_0\,\mathbb P(\sigma_A=\sigma_B=\sigma_C=\sigma_D).
$$
在每个面元和每对磁端上，
$$
 A_6^G\mathbb E^{T,0}[w_kw_l(L_y+L_z)]=c_*N_x,\qquad
 B_*=-4c_0[V_0,M_d]_- .                                              \tag{4}
$$
这里 $c_*\ge1/648$，因为 $t_c\ge1/5$，四角全同指示的展开为 $(1+\sum_{i<j}\sigma_i\sigma_j+P)/8$。为证 (4)，一方向在 (3) 的重数权之和为
$$
 \cosh(2\beta_c)-1+\tau t_c\sinh(2\beta_c)
              =(1+\tau)[\cosh(2\beta_c)-1].
$$
只余 $\alpha=0$，系数等于 $c_0$。对不分归属的和，用原精确恒等式 $A_6^G\mathbb E^{T,0}[L\mathbf1_{k,l}]=G_\times p_{kl}N_x$。求 $G_\times\sum p_{kl}w_kw_l$ 等于在单色 $AD$ 源矩 $\langle\sigma_A\sigma_D e^{\beta_c[(s-1)(E_{AB}+E_{CD})+(t-1)(E_{AC}+E_{BD})]}\rangle$ 施加相同系数选取。$P=-1$ 时没有正次系数，$P=1$ 时只余常字符，即四角全同，且其 $\sigma_A\sigma_D=1$。

在八站立方体的自由边界、$t=1/3$ 上，可独立枚举两份电流的奇边并求尽两色偶补边，取底面为所测面元。顶面相邻的两枚磁端给 (4) 左两读数 $0,8192/4100625$（上端位于 $A$ 正上方，另一端位于 $B$ 正上方）；顶面 $A,D$ 的对应点作为磁端给 $7168/4100625,0$。有限图等式 (4) 对这两种同侧端点放置也成立。

这个正权在所有仅依 $k,l\ge1$、取值于 $[0,1]$、消去其余三个字符的选取中使常字符系数最大。确实，令四种重数奇偶的总权包含 $(2\beta_c)^{k+l}/(k!l!)$。消掉三个非常字符要求四个总权相等；正偶、正偶类的容量至多 $[\cosh(2\beta_c)-1]^2$。上述乘积权保留这整类并在其余三类达到同一容量。

## 两个外半面上的阶一差额

在整张面上，(1) 给上端、下端归属各 $c_*N_1/2+o(1)$，对原对称窗两者在有限格距精确相等。但在每一对端点的投影以左 $x_q<\min(y_q,z_q)$ 的整个半面，$B_*\ge0$；以右 $x_q>\max(y_q,z_q)$ 时 $B_*\le0$。这是 (4) 的逐格符号。$V_0$ 为八个正号奇自旋矩除以八，$M_d(v)$ 的符号为 $(v_q-x_q)(v_n-x_n)$ 的符号，可由[四色正展开与普通双奇腿的比较](plaquette-current-support.md)得到。坐标 $x_q,x_n$ 始终指面中心。

正 Coulomb 分支给出这两片真实构形上的非零幅度。记 $v_R$ 为 $V_0$ 对普通标量磁腿在参考点的比，$m_R$ 为 $M_d$ 对普通四极矩的轴向幅度；两者均有固定正上下界。对前者也可直接用 $V_0\ge\langle Q_0\sigma_v\rangle/2$。写 $Y=y/R,Z=z/R$，法向原点移至切面，面内 $X=x_\parallel/R$。定义
$$
 H_{YZ}(X)=K(Y-X)\partial_q\partial_n K(Z-X)
            -K(Z-X)\partial_q\partial_n K(Y-X).
$$
这里 $X$ 的法向坐标取零，$K(U)=|U|^{-1}$。在任一固定切盘内一致有
$$
 B_*=-c_0 A_c^2 v_R m_R R^{-4}H_{YZ}(X)+o(R^{-4}).                  \tag{5}
$$
外壳已由前述 $O(\delta_R/H^2)$ 控制，故完整绝对量也有系数
$$
 \gamma\sum_{x,y,z}\omega_{yz}|B_*|
  =c_0\gamma A_c^2v_Rm_R\frac{R^2}{\chi_R}
     \int g(Y)f(Z)\int_{\mathbb R^2}|H_{YZ}(X)|\,d^2X\,dY\,dZ+o(1). \tag{6}
$$
此处用原磁窗归一化 $A_R^2=R^3\chi_R$。由于 $\partial_q\partial_n K(U)=3U_qU_n/|U|^5$，可在每侧各取一块与两窗投影有固定正间隔的宏观矩形，使 $|H_{YZ}(X)|$ 对所有端点均有同一正下界。两片外半面因此分别给 $+\Theta(1),-\Theta(1)$。又因每对端点的整面积分为零，两种符号在整张面各提供 (6) 的一半至 $o(1)$。弱分支由逐面元上界使 (6) 的左侧趋零。

具体地，在两端都标记的检验中，任选处处接上端，或只在左外半面改取接下端。两者都是原实际构形的子读数。在正分支，后一选择使读数严格降低一个有界且远离零的量，即该半面上 (5) 的原磁权积分；在弱分支，两者的差为绝对 $o(1)$。整面原 Ward 匹配仍要求不分归属的 $c_*rN_1=c_*\mathcal C_R+o(1)$。以上分别估定了归属差造成的真实阶一贡献与它在完整面上的相消。

## 归属差的一阶切向矩

沿 $q$ 乘面元中心的放缩位置，整面相消留下一个可显式积分的矩。切向原点可取窗间任一固定宏观位置。写 $w=Y_\parallel-Z_\parallel$、$h=Y_n-Z_n>0$，$u=(\cos\theta,\sin\theta)$，则
$$
 \begin{aligned}
 \gamma\sum_{x,y,z}\omega_{yz}\,\frac{x_q}{R}B_*
  &=-c_0\gamma A_c^2v_Rm_R\frac{R^2}{\chi_R}
     \int g(Y)f(Z)\,D(w,h)\,dY\,dZ+o(1),\\
 D(w,h)&=\int_0^{2\pi}\!(1+u_q^2)\,
             \frac{h}{h^2+(w\cdot u)^2}\,d\theta .                    \tag{7}
 \end{aligned}
$$
在正 Coulomb 分支，这一阶矩严格为负且与一同阶，即使两窗形状不互为反射也成立。弱分支上，在每个面元、每对磁端先取矩的绝对值后仍有 $O(\delta_R)$。事实上上文的二倍壳界允许多乘 $O(b/R)$，半径 $HR$ 外只花 $C\delta_R/H$。因此在正分支也可固定一个充分大的宏观盘，乘等于一的内盘光滑截断，其一阶矩仍严格为负。

为求积分，写 $a(X)=K(Y-X), b(X)=K(Z-X)$，$D_q=\partial_{X_q}|\nabla_X|$。上、下法向导数分别作用为 $-|\nabla_X|,+|\nabla_X|$，故 $H_{YZ}=-aD_q b-bD_q a$。$D_q$ 反自伴，$\int X_q H_{YZ}=\langle [D_q,X_q]a,b\rangle$。交换子的 Fourier 乘子为 $|p|+p_q^2/|p|$。插入两磁核的 Fourier 变换，再用极坐标对 $|p|$ 积分，取实部即为 (7) 的严格正核。为使分部求和完全在平方可积核上进行，可先对两腿共同截去 $|p|<\eta$，使用平滑径向截断；或者把整条推导作为 Fourier 分布的配对。具体地，对 $a,b$ 同乘低频趋零的平滑截断因子 $1-\psi(p/\eta)$（$\psi$ 在零的邻域恒一）。每条被删去的非微分腿及其 $j=1,2$ 次切向导数在 $|X|\le1/\eta$ 分别为 $O(\eta^{1+j})$（$j=0$ 包括在内），$D_q$ 作用后为 $O(\eta^3)$。在此盘上，$\int |X|\,|a|$ 为 $O(\eta^{-2})$，$\int |X|\,|D_q b|$ 一致有界，故乘积一阶矩的截断误差为 $O(\eta)$。盘外原核及截断后的两腿和 $D_q$ 腿分别为 $O(|X|^{-1})$、$O(|X|^{-3})$，常数一致（按 $|p|$ 分二倍壳分部积分即可）。盘外带 $|X|$ 的乘积误差也是 $O(\eta)$。所得交换子积分在 $p=0$ 绝对收敛，可直接移去截断。
