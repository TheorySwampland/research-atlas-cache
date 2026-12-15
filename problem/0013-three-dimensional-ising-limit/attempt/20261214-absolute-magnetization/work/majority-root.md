# 一枚格点的磁响应定标

把[两端投票稿](majority.md)中的尖点插入直接用作场单位。只在原点读一次实磁化，标准由正磁源的强度和这枚格点的平均自旋共同决定。下文给出在原格上可证明的严格增长界，以及只比较两张同支撑、逐站有序、可任意接近的固定磁源时还欠的符号。用[同题的易感率比较](../../20261211-critical-magnetic-path/paper/scale.tex)、[矩紧性](../../20261211-critical-magnetic-path/paper/field.tex)和[局域稿的间隙解析性](majority-local.md#只看固定近盒也能检出矩差)，沿用其工作稿状态。

## 实磁源

取实半径 $R$，$M_R(f)=R^{-3}\sum_i f(i/R)\sigma_i$。本页下标表示半径。$f$ 为非零非负光滑紧支窗，支在 $x_1>0$。取
$$
 m_{R,f}(u)=\frac{E[\sigma_0 e^{u M_R(f)}]}{E e^{u M_R(f)}},
 \qquad
          u\,m_{R,f}(u)=1,\qquad U_R(f)=1/u .                       \tag{1}
$$
实磁场在原点为零。有限支撑外加场的 FKG 给 $m$ 非减，且 $m(0)=0$，
$$
 J_R(f)=m_{R,f}'(0)=E[\sigma_0 M_R(f)]
                    =E[M_R(f)\mid\sigma_0=1]>0
$$
在充分晚的半径成立。因此 (1) 有唯一正根。若 $f\le g$，同一 $u$ 下 $m_{R,f}\le m_{R,g}$，故 $U_R(f)\le U_R(g)$。这个定义不要求对窗正齐次。

**任意正窗的弱响应。** 对每枚上述固定 $f$，有 $c_f,C_f,\lambda_f>0$，对全部充分大的实半径及所有 $0<\lambda\le\lambda_f$ 一致有
$$
     U_R(\lambda f)^2\asymp\lambda J_R(f),\qquad
      c_f\le-\partial_{\log R}\log U_R(\lambda f)\le C_f .          \tag{2}
$$
测试窗的系数 $\lambda$ 可一次选定后不再随 $R$ 改变。

**窄角正源的加强。** 取[两端投票稿 (4)](majority.md#估计与取整)中的 $\eta\in(0,1)$，任意 $0<\epsilon<\eta/4$ 和任意预定有限整数 $K\ge2$。可预先构造两张源 $F_s\ge G_s$，参数为实数 $s\ge2$。支撑相同，且 $F_s\le (1+C/s)G_s$。对所有充分大的 $s$ 和充分大的实 $R$，两源都满足
$$
  \boxed{\qquad
   \tfrac12-\epsilon
       \le -\partial_{\log R}\log U_R
       \le 1-\eta/2+\epsilon .
       \qquad}                                                     \tag{3}
$$
再写 $W(R)=U_R^2$，对任意 $l,m\ge0$、$l+2m\le K$，
$$
  c_K I\ \preceq\
   \left[
     \frac{(-1)^{l+i+j}R^{l+i+j}W^{(l+i+j)}(R)}{W(R)}
   \right]_{i,j=0}^m
   \ \preceq\ C_K I .                                             \tag{4}
$$
其中 $W^{(k)}$ 是普通半径导数。常数允许依赖构造的窗和 $\epsilon,K$，与 $R,s$ 无关。特别地，直到 $K$ 阶的导数符号严格交替，且 $R^2(\log U_R)''\asymp1$。这里给定所要的有限阶后才选窗。

**比较。** 对 (3)–(4) 中同一组源，
$$
  \boxed{\quad
  \mathrm C\quad\Longleftrightarrow\quad
      \text{无穷多个互异的 } s\ge2
      \text{ 各自使 }U_R(F_s)/U_R(G_s)
                \text{ 在 }R\to\infty\text{ 时收敛}.
         \quad}                                                    \tag{5}
$$
C 真则全部收敛。C 假则至多有限个参数会收敛。因此可把参数预先限在任意晚的非空开区间。

## 原格单点的斜率

记 $q_R=E\sigma_0\sigma_{\lfloor R\rfloor e_1}$，$D=R\partial_R$。由格点二点夹逼及 $\chi_R\asymp R^3 q_R$，$J_R(f)\asymp_f q_R$。作用 $D$ 相当于对窗作用 $-(3+x\cdot\nabla)$，所以任意固定 $k$ 有 $|D^k J_R(f)|\lesssim_{f,k}q_R$。

先证 $-D\log J_R(f)$ 的严格正下界。沿任一半径列抽取以一枚参考窗方差一为单位的切线 $X$。以 $b_R$ 表参考窗的原始标准差，$b_R^2\asymp q_R$。由[端点读数 (7)](majority.md#一枚端点的连续读数)，对 $K_X$ 表示的二点核有
$$
      -\frac{D J_R(f)}{b_R^2}
          \longrightarrow
          \int K_X(x)(3+x\cdot\nabla)f(x)\,dx
          =\langle -x\cdot\nabla K_X,f\rangle .                    \tag{6}
$$
原格的轴镜比较给 $G$ 逐坐标关于绝对值非增，传到切线后，在每个严格卦限中 $-x_i\partial_iK_X$ 均为非负测度。沿共同放大 $K_X$ 也非增，因此 (6) 的分布在整个右半空间非负。若 (6) 右端为零，在 $f>0$ 的一只开盒中避开坐标面，全部坐标导数都必须为零，$K_X$ 为常数。沿第一坐标的间隙解析性遂迫使它在该小盒的每个固定横坐标上一直保持此值直至无穷远，违反有限距离正下界和无穷远衰减。于是对所有充分晚的 $R$ 都有严格正下界，否则抽出下极限列矛盾。

转到非线性响应。对任一固定 $k$，在 $R$ 充分大、$\lambda$ 充分小时，
$$
 \left|D^k\left(\frac{U_R(\lambda f)^2}{\lambda J_R(f)}-1\right)\right|
                         \le C_{f,k}\lambda .                      \tag{7}
$$
事实上把 (1) 中 $u$ 换为 $v=\lambda u$ 得 $v m_{R,f}(v)=\lambda$。再令 $v=z\sqrt{\lambda/J_R(f)}$，则
$$
                 v m_{R,f}(v)/\lambda=z^2+O(\lambda),
                         \qquad 1/2\le z\le2 .
$$
该余项可同时求任意预定有限次的 $D$ 与 $\partial_z$。为见这一点，$D^i M_R(f)$ 仍是由固定光滑窗给出的磁化，所有这些窗离原点有共同的正距离。对 $m$ 的分子展开到线性项，其后是奇次幂。由[半空间反射界 (5)](majority.md#估计与取整)，带 $\sigma_0$ 的期望不超过 $C b_R$ 乘剩余乘积的二次范数。Wick 上盖使每个窗给一个 $O(b_R)$ 的因子，$j$ 个窗可用 $(C\sqrt{j})^j b_R^j$，除以 $j!$ 后足够同时控制固定次数微分带来的多项式因子。分母同理，从二次项算余项。$J_R$ 的对数导数界控制 $v$ 的变化。由隐函数求导，正根 $z=1+O(\lambda)$，各正阶 $D$ 导数亦为 $O(\lambda)$。所求比为 $z^{-2}$，得 (7) 及 (2)。对固定支撑、固定有限光滑范数上盖且 $J_R(f)/q_R$ 有共同正下界的窗族，(7) 中相应有限阶的常数可统一。

## 两张几乎相同的正窗

先取 $0<\rho<1/8$，以 $p_\rho$ 表积分一、支撑为 $e_1+[-\rho,\rho]^3$、内部严格正的光滑窗。取非负的光滑概率密度 $\varphi$，支撑于 $[-1,1]$ 且原点附近严格正。取 $L>1$，写
$$
 \begin{aligned}
 v_L(a)&=\mathbf1_{[-L,0]}(a)e^{(2-\eta+\epsilon)a}
               +\mathbf1_{(0,L]}(a)e^{(1-\epsilon)a},\qquad w=v_L*\varphi,\\
 P(x)&=\int w(a)e^{-3a}p_\rho(e^{-a}x)\,da .
 \end{aligned}                                                     \tag{8}
$$
对 $J_R(P)=\int w(a)J_{Re^a}(p_\rho)\,da$，先用 $v_L$ 代替 $w$。两段分部积分得到 $-D J$ 等于各段系数 $2-\eta+\epsilon$ 和 $1-\epsilon$ 分别乘该段贡献之和，再加左端点、减右端点的边界值。$J_T(p_\rho)\asymp q_T$ 的比较常数可不依赖 $\rho$，只要 $T$ 的启动点可依赖 $\rho$，因为在窗支撑上用格点距离夹逼后总质量趋一。故由 (4) 所用的尺度输入，
$$
 \frac{q_{R e^L}}{q_R}\lesssim e^{-L},\qquad
 \frac{q_{R e^{-L}}}{q_R}\lesssim e^{(2-\eta)L}.
$$
端点误差至多 $C e^{-\epsilon L}q_R$，中间固定段给正的常数倍 $q_R$。取 $L$ 大到相对误差小于 $\epsilon/4$。将半径在对数上再用 $\varphi$ 正平均不改变斜率的上下界。因此
$$
  1-5\epsilon/4\le-D\log J_R(P)\le2-\eta+5\epsilon/4.               \tag{9}
$$

现在说明为什么可同时安排 (4)。沿任一发散的实半径列，进一步抽取
$$
                  q_{Rt}/q_R\ \longrightarrow\ Q(t)
$$
在 $t>0$ 的紧集上一致。轴向二点的转移表示 $q_n=\int_{[0,1]}y^n\,d\nu(y)$ 来自站镜和键镜。将 $y>0$ 部分推到 $x=-R\log y$ 并除以 $q_R$。对任一 $a>0$ 其 $e^{-ax}$ 积分有一致上界，故可取模糊极限，且保留每个 $t>0$ 处的 Laplace 积分及固定阶导数。对比整数半径时只将 $t$ 移动至 $\lfloor Rt\rfloor/R$，误差一致趋零。因此 $Q$ 是正测度的 Laplace 变换。$Q(1)=1$ 且 $c\,t^{-2+\eta}\le Q(t)\le C/t$ 在 $t\ge1$ 成立，故测度没有零原子，支撑在正半轴上有无穷多个点。它若有限支撑，衰减将是指数级。

对任一这样的 $Q$，置
$$
                  Q_w(t)=\int w(a)Q(te^a)\,da .
$$
这仍为正半轴上无穷支撑的正测度的 Laplace 变换。在 $t=1$，把 (4) 的 $W$ 换为 $Q_w$，各矩阵严格正定。其二次型就是多项式平方对带 $x^l e^{-x}$ 的测度积分再除以总的 $Q_w(1)$。正下界与有限上界对全部上述 $Q$ 一致，由局部紧性及导数收敛得出。

把这一性质传回 $J_R(P)$ 不需对横向格点求高阶导数。在包含 $w$ 支撑的固定区间，
$$
 \frac{J_{Re^a}(p_\rho)-q_{Re^a}}{q_R}=O_L(\rho)+o_{R\to\infty}(1).
$$
这是格点距离夹逼及轴向二点凸性给出的，距离变化 $O(\rho R+1)$，该段每格递减至多 $C_L q_R/R$，后者由从一半半径开始的割线控制。对 $J_R(P)$ 求 $D^k$，把导数转到 $(-1)^k w^{(k)}$ 上。因此原格的每个归一导数到相应 $Q_w$ 导数的误差，沿上述列都只有 $O_{L,k}(\rho)+o(1)$。普通导数 $R^k\partial_R^k$ 是 $D$ 的固定多项式。固定 $L,K$ 后选 $\rho$ 充分小，便将所有有限个严格矩阵界传到 $J_R(P)$。


取 $B=e_1+(-\rho/2,\rho/2)^3$，$p$ 为正于 $B$ 内部、外部为零的光滑窗。沿用[局域稿 (1)、(7)](majority-local.md)的 $d_l,\alpha(l)$，$y$ 相应将 $B$ 仿射映到单位立方体。定义
$$
    h_s=P+\sum_{l\ge1}2^{-l}s^{-d_l}\,p\,y^{\alpha(l)},\qquad
    F_s=4^{-s}h_s,\qquad G_s=4^{-s}P,\qquad s\ge2 .                  \tag{10}
$$
$P$ 在 $\overline B$ 上有严格正下界。两窗的逐点比较成立，且任意固定阶光滑范数中 $h_s-P=O(1/s)$。$J_R(h_s)$ 与 $J_R(P)$ 各阶归一导数的差同样为 $O(1/s)$，只需把各个 $D$ 转到窗上。结合 (7) 的相对微分误差 $O(4^{-s})$，得到 (3) 和 (4)。

## 由响应比识别所有矩

对任一切线 $X$ 及半空间正窗 $f$，写
$$
           L_X(f,z)=\frac{\ell_X(e^{zX(f)})}{E e^{zX(f)}} .
$$
这里 $\ell_X$ 是[原点磁腿](majority.md#一枚端点的连续读数)。沿给出 $X$ 的格距列，$m_{R,f}(z/b_R)/b_R$ 局部一致趋于 $L_X(f,z)$，可由一致指数矩、半空间反射界与多项式逼近得到。故 $L_X(f,z)$ 在实轴上非减、零点取零，且 $\partial_z L_X(f,0)=k_X(f)>0$。对 $\lambda>0$ 有唯一正根 $z_X$ 满足
$$
       z_X L_X(f,z_X)=\lambda,\qquad
  \frac{U_R(\lambda f)}{\sqrt\lambda\, b_R}
                  \longrightarrow A_X(f,\lambda)
                      :=\frac{\sqrt\lambda}{z_X}.                    \tag{11}
$$
根的存在只需要 $L_X$ 在某一正值处严格正。对于 (10) 给定的窗与 $\lambda=4^{-s}$，此根在 $s>1$ 上实解析。事实上 $h_s$ 在该域局部光滑全纯，指数期望由 Wick 上盖和 $\ell_X$ 的二次连续性在实参数的复邻域中全纯，正根处的偏导 $L_X+z_X\partial_zL_X>0$。

所以 C 蕴含每张表的比值收敛。反向取两条不同切线 $X,Y$，比较
$$
       B_X(s)=\log A_X(h_s,4^{-s})-\log A_X(P,4^{-s})
$$
和 $B_Y(s)$。若二点不同，$A_X(f,\lambda)=\sqrt{k_X(f)}(1+O(\lambda))$，所以
$$
   B_X(s)-B_Y(s)=
       \tfrac12\log\left(
          \frac{k_X(h_s)k_Y(P)}{k_Y(h_s)k_X(P)}
       \right)+O(4^{-s}).
$$
若首项的分子减分母在 (10) 的各个一阶扰动槽中均为零，则两份二点在 $B$ 内成比例，由[局域稿的间隙延拓](majority-local.md#只看固定近盒也能检出矩差)及共同的参考方差，全部二点相等，矛盾。因此该差有一个非零的首个 $s^{-d_l}$ 项。

若两点相同，令首个不同的矩阶为 $2m+2$，$m\ge1$，$q=2m+1$。记 $k$ 为共同二点泛函，$T(f)=\ell_X(X(f)^q)-\ell_Y(Y(f)^q)$。由相同的低阶矩，
$$
 z L_X(f,z)-z L_Y(f,z)=\frac{z^{2m+2}}{q!}T(f)+O(z^{2m+4}).
$$
在 (11) 的 $Y$ 根处用 $z_Y^2=(\lambda/k(f))(1+O(\lambda))$，两边的根都在此量级，$z L_X$ 对 $\log z$ 的导数沿两根间为 $2\lambda(1+O(\lambda))$。于是
$$
 B_X(s)-B_Y(s)=
 \frac{4^{-ms}}{2q!\,k(h_s)^{m+1}}
 \left[T(h_s)-T(P)\left(\frac{k(h_s)}{k(P)}\right)^{m+1}\right]
       +O(4^{-(m+1)s}).                                           \tag{12}
$$
余项对 $s$ 充分大一致。方括号中两项的次数为 $2m+1$ 与 $m+1$，所以恰用满 $2m+1$ 个扰动槽的项只来自 $T$。至少一项非零，否则 $T$ 在 $B$ 上为零，由极化和间隙延拓违反该阶矩不同。按[局域稿 (7)–(8)](majority-local.md#把各阶多项式压到一列窗)，方括号有非零首项 $c s^{-\gamma}$，其中 $\gamma<2q$。因此不同的两切线在充分大的每个 $s$ 处都有不同读数。剩下的紧区间中，实解析性只允许有限多个相等点，证 (5)。

## 还缺的原格符号

令 $w_i=R^{-3}f(i/R)$，在 $u=1/U_R(f)$ 的真实外场下取 $C_i=\operatorname{Cov}_{uM_R(f)}(\sigma_0,\sigma_i)\ge0$。对 (1) 隐微分给出
$$
      \Lambda_R(f):=-D\log U_R(f)
        =\frac{-\sum_i (D w_i) C_i}{U_R(f)^2+\sum_i w_i C_i}.      \tag{13}
$$
因此对 (10) 中的两窗，在全部充分晚的半径上都已证明分子和分母严格为正。且 $0\le\log (U_R(F_s)/U_R(G_s))\lesssim 1/s$，因 (1) 保序，另对 $c\ge1$ 有 $U_R(c f)\le c U_R(f)$，直接将 $u/c$ 代入 (1) 即得。这给出任意半径段上两份 (13) 之差的带号对数积分上盖 $O(1/s)$。若对无穷多个固定 $s$ 能证明该差最终定号，或一侧的对数积分有限，就有 C。逐站的磁源次序和各自斜率、曲率的严格符号仍不足以给出这一跨窗比较。
