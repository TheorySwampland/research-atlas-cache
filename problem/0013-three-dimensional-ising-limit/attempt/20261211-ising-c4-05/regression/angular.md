# 逐槽修正的角向二阶式

**条件推导。** 采用 t13v [逐槽修正 (1)–(3)](../../20261211-ising-kac-fold/generator/velocity.md)、[单环 (2)–(3)](../../20261211-ising-kac-fold/generator/annulus.md)、[强入口 (1)–(3)](../../20261211-ising-kac-fold/generator/strong.md)、[法向一次权 (1)](../../20261211-ising-kac-fold/generator/loss.md)和本端[分离二阶式 (1)](../energy/second.md)、[仿射消去 (2)](../energy/affine.md)。局部通量与标记均沿用这些候选输入。思路来自 03 [同一复二次权 (2)](../../20261211-ising-c4-03-even-channel/cluster/mobius.md)。以下把两处法向通量的重合点消去，保留两项不同的角向积分。一项精确测出 t13v 的单窗缺陷，另一项还含无迹二次权的平方。

## 记号与结论

固定一枚实际切线。真面磁迹为 $\xi$，径向二点为 $K(r)$，$\mathcal L=r\partial_r$。设 $f$ 为实光滑紧支面窗，$\widetilde f(x)=f(-x)$。记
$$
 M_f=\langle-\mathcal L K/2,f\ast\widetilde f\rangle,\qquad
 H_f=\langle\mathcal L^2 K/4,f\ast\widetilde f\rangle,\qquad
 Z_f=\|V(f)\|_2^2-H_f .
$$
这里 $V$ 取[逐槽稿](../../20261211-ising-kac-fold/generator/velocity.md)的单位，$M_f=E[V(f)\xi(f)]$。$M_f$ 与下述随机测度 $M$ 不同。写 $F_t^x=X(x,t)$，$u_t^x=E[F_t^x\mid\xi]$，$t>0$。磁点按[强入口](../../20261211-ising-kac-fold/generator/strong.md)使用正高度小壳代表。用[分离二阶式](../energy/second.md)的固定参考窗，记 $b_x=b_{F_t^x}$、$c_x=c_{F_t^x}$ 和
$$
 \Lambda_t(x,y;dz,dw)=\frac{1}{4t^2}
 E\!\left[
   \big(c_x(z,w)c_y(z,w)-2k(z,w)b_x(z)b_y(w)\big)
                  M(dz)M(dw)\right]\quad(z\ne w).
$$
这是有号核。以下对 $x,y$ 用 $f(x)f(y)\,d^2x\,d^2y$ 积分，记作 $\int_f$。真面坐标用复数记法，$p_x(z)=z-x$。取实光滑截断 $\chi=1$ 于单位圆盘，在二倍圆盘外为零，令 $\chi_R(z)=\chi(z/R)$，$R$ 始终充分大，使 $\chi_R=1$ 于 $\operatorname{supp}f$ 的一个邻域。定义
$$
 \delta_x=\chi_R(z)\overline{p_x(z)}-\chi_R(w)\overline{p_x(w)},\qquad
 \begin{aligned}
 B_2&=p_x(z)p_y(w)\,\delta_x\delta_y,\\
 B_0&=\overline{p_x(z)}p_y(w)\,\delta_x\overline{\delta_y}.
 \end{aligned}
$$
在 $|z|,|w|\le R$ 时，$B_2=p_x(z)p_y(w)\overline{(z-w)}^2$，$B_0=\overline{p_x(z)}p_y(w)|z-w|^2$。定义实数
$$
 J_j(f)=
 \lim_{R\to\infty}\lim_{t\downarrow0}\lim_{S\to\infty}
 \operatorname{Re}\int_f\iint_{z\ne w}
   \chi_S(z)\chi_S(w)B_j\,\Lambda_t(x,y;dz,dw)
 \qquad(j=0,2).
$$
内层 $S>4R$。不把三重极限换成无截断绝对积分。则两极限存在，且
$$
 \boxed{\qquad
 J_2(f)=M_f-H_f-2Z_f,\qquad
 J_0(f)=-Z_f-\|S_2(f)\|_2^2 .
 \qquad} \tag{1}
$$
$S_2$ 是下节定义的复无迹二次权向量，范数用复共轭。以上向量和标量延至实 Schwartz 窗，$J_j$ 对此类窗用最外层的紧支逼近定义。

特别地，取标准高斯概率密度 $\phi$。在 t13v [单窗判据 (1)–(2)](../../20261211-ising-kac-fold/generator/commutator.md)及其选择链的前提下，完整 C 等价于每一枚实际切线上都满足
$$
 \boxed{\qquad J_2(\phi)\ \ge\ M_\phi-H_\phi .\qquad} \tag{2}
$$
这个右端严格正。确实按[磁质量谱计算 (8)](../../20261211-ising-kac-fold/generator/loss.md)，写 $a=\sqrt{m^2+|p|^2}$、$b=|p|^2/a^2$、$d\nu=(2\pi)^{-2}d^2p\,d\rho(m)/(2a)$，有
$$
 M_f-H_f
 =\int\big(b-\tfrac34 b^2\big)|\widehat f(p)|^2\,d\nu>0
 \qquad(f\ne0).
 \tag{3}
$$
因为伸缩后二点谱密度相对于原测度的一阶对数导数为 $-2+b$，二阶对数导数为 $-2b(1-b)$，所以两系数分别为 $1-b/2$ 与 $(1-b/2)^2-b(1-b)/2$。这同时验证了 (2) 所用的 $H_\phi$ 正是单窗稿的 $F''(0)/4$。

## 强入口与一次权

对任意面权 $a$ 简写
$$
 R_t^x(a)=\frac{1}{2t}L_a u_t^x,\qquad
 \partial_\pm=\partial_1\pm i\partial_2 .
$$
复权均按线性延拓，配对取双线性。刚性旋转给
$$
 R_t^x(p_x)=\tfrac12\partial_+u_t^x,\qquad
 R_t^x(\overline{p_x})=\tfrac12\partial_-u_t^x .
 \tag{4}
$$
导数只作用于磁点位置。对 $x$ 作光滑窗积分后，$t\downarrow0$ 的强极限即把右边的 $u_t^x$ 换为 $\xi(x)$，由时间传递的强连续性。另有二次权强极限
$$
 \int f(x)R_t^x(|p_x|^2)\,d^2x\longrightarrow V(f),\qquad
 \int f(x)R_t^x(p_x^2)\,d^2x\longrightarrow S_2(f).
 \tag{5}
$$
首式正是[强入口 (1)](../../20261211-ising-kac-fold/generator/strong.md)。第二式的实部和虚部用同一证明，单环上把 $|u|^2$ 换为 $u_1^2-u_2^2$ 或 $2u_1u_2$。单环的上界只用支撑和一次导数，中心盘的尺度范数仍为 $O(t^2)$。固定环上的强收敛先以固定高度的应力协方差替换再用磁点入口，也不依赖权的符号。故二式的近端和远端求和上盖相同。两向量的磁线性配对为
$$
 E[V(x)\xi(y)]=-\mathcal L K(r)/2,\qquad
 E[S_2(x)\xi(y)]=-\tfrac12 (y-x)\partial_+ K(y-x),
 \qquad r=|y-x|.
 \tag{6}
$$
其中 $\partial_+$ 作用于差变量。由[单环 (3)](../../20261211-ising-kac-fold/generator/annulus.md)两点版，对下段列出的截断多项式权 $a(x,z)$，它们在 $z=x$ 二阶消失，有
$$
 \lim_{t\downarrow0} E[R_t^x(a(x,\cdot))\,\xi(y)]
          =\tfrac12 a(x,y)K_0(|x-y|),\qquad K_0(r)=-K'(r)/r ,
 \tag{7}
$$
这里和下文只需把 $a$ 限于截断后的多项式，并按 $x,y$ 作光滑窗积分。二阶消失后右侧在平面局部可积。

说明所需截断的强收敛。紧支权为 $\chi_R$ 或 $\chi_R^2$ 乘以 $p_x^2,|p_x|^2$ 或这两项再乘以关于 $z$ 的线性多项式及其复共轭的线性组合时，在 $R$ 固定下可用 (5) 的逐环论证。具体地在 $x$ 的支撑上取 $R$ 足够大，中心和小环上原截断恒为一，额外的线性因子可分为中心值和一次增量，后者的尺度范数再得一倍半径。其余有限环可将 $\chi_R(x+u)$ 在 $x,u$ 上乘紧支后作 Fourier 展开，迅降系数允许带一次导数按[单环 (2)](../../20261211-ising-kac-fold/generator/annulus.md)逐项传递。乘子的 $x$ 部分并入 $f(x)$，故得强极限与 (7)。线性多项式的系数也允许含 $y$，因为只用有限项的变量分离。

对至多二次的 $p_x$ 多项式去掉 $\chi_R$，在 $x$ 支撑半径 $r_0$ 固定时，$d\gtrsim R$ 单环误差的二次范数至多
$$
 C_{f,r_0}\,d^{j-2}g(d)(d/r_0)^{\rho/2},\qquad j=1,2,
$$
其中 $g(d)=\sqrt{K(d)}$，$0<\rho<1$ 取单环稿的常数。按单环大半径界和 $g(d)\lesssim d^{-\alpha}$、$\alpha>1/2$ 可和。截断过渡环也有同一上盖，用上段 Fourier 展开，位置按 $d$ 换单位后各阶导数一致有界。这给出截断的一次权先取 $t\downarrow0$、再取 $R\to\infty$ 时仍有 (4)，二次权仍有 (5)。三次权只在 $R$ 固定时取强极限。

## 对角消去

固定 $R,S,t$，把 $\chi_S(z)\chi_S(w)B_j$ 展成 $z,w$ 的有限个分离权之和。对每一项 $a(z)b(w)$ 以双线性配对
$$
                     E[R_t^x(a)R_t^y(b)]
 \tag{8}
$$
计算再相加，结果正是 $J_j$ 三重极限内的积分在取实部之前的值。理由如下。

两处通量分离时用[二阶式 (1)](../energy/second.md)。两权的总和在 $z=w$ 处连同所有一阶导数消失。按[仿射消去 (2)](../energy/affine.md)在宽 $\ell$ 的方片上分割，近对共同中心为 $z_0$。若总权写为 $B(z,w)=\sum_i a_i(z)b_i(w)$，则
$$
 B(z,w)=B(z,z_0)+B(z_0,w)
       +\sum_i (a_i(z)-a_i(z_0))(b_i(w)-b_i(z_0)).
$$
前两项各在一端有二次消失，末项两端各一次。每项两侧的尺度范数乘积为 $O_{R,S,f}(\ell^2)$，每对局部通量再给 $O_t(\ell)$，见[局部块估计 (2)](../energy/block.md)。近对共 $O_S(\ell^{-2})$，故不留接触项。分离核两项在紧片上分别受 $C_t|z-w|^{-3}d^2z\,d^2w$ 控制，由[两点核 (2)](../energy/kernel.md)及有界 $b_x,b_y$。乘上二次消失后可直接去掉小带。这里不需要核在 $z,w$ 交换下对称。

先送 $S\to\infty$。每项在两个变量上均有 $\chi_R$，或者一端有 $\chi_R^2$ 而另一端只有一次权。前一种在 $S>4R$ 不变，后一种用 (4) 的无穷远截断收敛，$t>0$ 固定且 $x,y$ 在紧集上，故可在 (8) 中取极限。再送 $t\downarrow0$，两端各自按 (4)–(5) 及截断说明取强极限。所有变量经有限项分离后分别在各自的光滑窗下取极限。以下只在双线性配对意义下用点记号。

## 核对两个角向系数

令 $r=y-x$ 暂为复向量，$q(z)=\overline{p_x(z)}p_y(z)$。先展开 $B_2$，省略两端截断标记时四项为
$$
 \begin{split}
  &|p_x(z)|^2\overline{p_y(z)}\,p_y(w)
    +p_x(z)|p_y(w)|^2\overline{p_x(w)}\\
  &\hspace{12mm} -|p_x(z)|^2 |p_y(w)|^2 -\overline{q(z)}q(w).
 \end{split}
 \tag{9}
$$
前两项应各在三次权端乘 $\chi_R^2$。第一项的 $w$ 端给 $\partial_+\xi(y)/2$。固定权内的参数 $y$，将导数作用于另一独立的磁位置 $y'$ 后再读 $y'=y$。按 (7)，因 $\partial_+\overline{(y'-y)}=2$，留下
$$
           \tfrac12\chi_R(y)^2|y-x|^2K_0(|y-x|) .
$$
也可直接对 $y$ 的测试分部积分。将 $\overline{p_y(z)}$ 留在测试内时，$z=y$ 后此因子为零，只剩微分该因子的项。这一写法无需在 $y'=y$ 限制未磨光的分布。故配 $f(x)f(y)$ 得 $M_f$。另一项相同。对后两项，截断为 $\chi_R(z)\chi_R(w)$，可送 $R\to\infty$。第三项去掉负号为 $\|V(f)\|_2^2$。

为计算末项，按 (4)–(5)，$\overline{q(z)}$ 与 $q(w)$ 的两个入口分别为
$$
        V(x)-\tfrac12\bar r\,\partial_+\xi(x),\qquad
        V(y)+\tfrac12\bar r\,\partial_+\xi(y).
$$
令 $T(y-x)=E[V(x)V(y)]$。对径向二点 $K$，两交叉项之和为 $-\mathcal L^2K/2$，两磁导数项为
$$
        \tfrac14\bar r^2\partial_+^2K
                =\tfrac14(\mathcal L^2-2\mathcal L)K .
$$
故末项去掉负号的配对是 $Z_f+M_f$。带权一、二阶分布导数可先删掉半径 $\varepsilon$ 的小圆，边界误差为 $O(\varepsilon^{2-2\beta})$，$\beta<3/4$ 是滑动幂上端。这里用 $|rK'|\lesssim K$，二次导数同阶上盖也可由磁质量谱微分得到。故没有额外的对角分布。合并 (9) 四项得到
$$
    2M_f-\|V(f)\|_2^2-(Z_f+M_f)=M_f-H_f-2Z_f .
$$

对 $B_0$，对应四项为
$$
 \begin{split}
   &\overline{p_x(z)}^2 p_y(z)p_y(w)
     +\overline{p_x(z)}\,\overline{p_x(w)}p_y(w)^2\\
   &\hspace{12mm} -\overline{p_x(z)}^2 p_y(w)^2-q(z)q(w).
 \end{split}
 \tag{10}
$$
前两项按 (7) 同样处理，但 $\partial_+(y'-y)=0$ 及其共轭给零。第三项去掉负号为 $\|S_2(f)\|_2^2$。末项第一端改为 $V(x)-r\partial_-\xi(x)/2$，第二端不变。交叉项仍为 $-\mathcal L^2K/2$，两磁导数项成为 $|r|^2\Delta K/4=\mathcal L^2K/4$，故末项去掉负号为 $Z_f$。这也与[同一复二次权 (2)](../../20261211-ising-c4-03-even-channel/cluster/mobius.md)一致。至此证 (1)。

## 尚缺的估计

(2) 要求整份角向积分至少为 (3) 的量。即便舍去三点积，也仍有 $\operatorname{Re}(p_x(z)p_y(w)\overline{(z-w)}^2)$ 的符号。将 $z-w$ 转至实轴后，它对应平行分量之积减去垂直分量之积，再乘 $|z-w|^2$。本页只消去了重合项，没有从分离核本身推出这个比较。
