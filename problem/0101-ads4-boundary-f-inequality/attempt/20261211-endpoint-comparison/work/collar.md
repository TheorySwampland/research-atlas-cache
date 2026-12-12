# 相切的临界圆和墙积分

目标是[一阶转递](transport.md)式 (4) 的墙项。下文给出精确的单片归约、运动项的抵消，以及一种不要求熵核正则性的矩阵判据。真正要从物理理论证明的估计在末节列出。全程先在固定 $c$ 处理短程重整化，再取 $c\to\infty$。

## 相切的坐标

用 $L=1$、$W=Z=h$、$y\in H^2$ 和 $d\nu=d^2\mathbf y/y_0$。记 $r=|\mathbf y|$，本节的 $r$ 是双曲面空间坐标长度。圆切为 $h_v=v y_0$，$1\le v\le w$，其中 $w$ 固定。墙在 $W=c$。写

$$
 p_v=\sqrt{1-v^2/c^2},\qquad b_v=\operatorname{arcosh}(c/v).
$$

对极角 $\alpha$，先把 $\mathbf y$ 分为平行和垂直于 $e_\alpha$ 的坐标 $r_\parallel,r_\perp$。选快度 $b_v$ 把该方向上圆切与墙的交点送到双曲原点。新坐标记为 $(x_0,x_1,Y)$，逆变换为

$$
 y_0=\frac c v U_v,\qquad r_\parallel=\frac c v J_v,\qquad r_\perp=Y,
 \qquad U_v=x_0+p_vx_1,\quad J_v=x_1+p_vx_0 .
\tag{1}
$$

用 $U=h/c$ 描述轮廓。新坐标下圆切为 $U=U_v$，在墙上截出 $U_v\le1$ 的区域。临界圆写成 $U_1$。当 $v>1$ 时，这两圆在墙上**精确相切**。相对快度是 $b_1-b_v$，稍大于 $\log v$。虽在整张未截断锥上不保持旧比较的方向，在有墙的活动部分却有正确的包含关系。事实上

$$
 U_v-U_1=t_v(-x_1),\qquad t_v=p_1-p_v=\frac{v^2-1}{c^2(p_1+p_v)}.
\tag{2}
$$

当 $x_1>0$，两者都大于一，没有活动生成线。当 $x_1\le0$，右侧非负。此构造仅用于墙项，体内仍用[一阶转递](transport.md)的 $T_v$。

在 $J_v>0$ 的分支有

$$
 J_v^2=U_v^2-\frac{v^2}{c^2}(1+Y^2),\qquad
 x_0=\frac{U_v^2+p_v^2(1+Y^2)}{U_v+p_vJ_v},\qquad
 d\nu=\frac{dU_v\,dY}{J_v}.
\tag{3}
$$

因而 $U_v$ 在远离零的固定紧区间、$Y$ 有界且 $J_v>0$ 时，所用补片在 $H^2$ 的固定紧集内。与把整张临界切缩到双叉面不同，这里保留了完整临界切，只有熵变的测试局域化。

## 把墙项化成单片

取 $\chi_c(\mathbf y)=\chi(|\mathbf y|/c)$，其中 $\chi$ 在 $[0,1/3]$ 为一，在 $[1/2,\infty)$ 为零，$0\le\chi\le1$。记 $K_U(\psi)$ 为 $\mathcal E_c[cU]$ 对 $U$ 的一阶变分，所以原 $h$ 坐标中的测试为 $c\psi$。取固定 $\zeta\in C^\infty_c(\mathbb R)$ 非负，$\int\zeta=1$。在墙领圈中有严格的单位分解

$$
 \int_0^{2\pi} \mathbf 1_{r_\parallel>0}\,r_\parallel\,\zeta(r_\perp)\,d\alpha=1.
$$

这是对半圆作 $Y=r\sin(\varphi-\alpha)$ 的换元。$r$ 大于 $\zeta$ 的支集半径时，指标函数的切换处没有支集。令

$$
 \lambda_v(U)=1-\chi\!\left(\sqrt{U^2-v^2/c^2}\right),\qquad
 \psi_{v,c}=U_v J_v\,\zeta(Y)\lambda_v(U_v)
 \quad(J_v>0).
\tag{4}
$$

在 $\lambda_v$ 本应为零处光滑延为零，另一分支取零，再乘固定的上端截断，使它在 $U_v\le1$ 及其邻域不变，在 $U_v\ge 2$ 为零。$J_v$ 的分支选择也可用固定的光滑截断实现。对每个固定有限阶 $m$，

$$
 \|\psi_{v,c}\|_{C^m}=O_w(1),\qquad
 \|\psi_{v,c}-\psi_{1,c}\|_{C^m}=O_w(c^{-2}).
$$

所有测试都选在同一个固定紧集上。由 (1) 及转动对称性，

$$
 \boxed{\qquad B_c(v)=\frac{2\pi c}{v^2}\,K_{U_v}(\psi_{v,c}).\qquad}
\tag{5}
$$

两个 $1/v$ 分别来自 $y_0/c$ 与 $r_\parallel/c$。式 (5) 对分布成立，先在原坐标使用光滑单位分解，再对各方向的测试作等距变换。它要求 $E'_c(v)$ 包括交圈运动，且与局域测试使用同一形变泛函。遗漏 $r_\parallel$ 会漏掉大的周长因子。

令 $\theta$ 是固定的非负紧支光滑函数，在所有 $\psi_{v,c}$ 的支集邻域为一且不超过一。取

$$
 D=-\theta x_1,\qquad \widehat U_t=U_1+tD .
$$

当 $t=t_v$ 时，$\widehat U_t$ 的区域包住 $U_v$ 的区域，且二者在测试附近完全相同。对收缩区域用[外帽 SSA](shield.md)式 (1)，配对局域运动项即有

$$
\begin{aligned}
 K_{U_v}(\psi_{v,c})&\ge K_{\widehat U_{t_v}}(\psi_{v,c}),\\
 B_c(v)-v^{-2}B_c(1)&\ge
 \frac{2\pi c}{v^2}
 \big[K_{\widehat U_{t_v}}(\psi_{v,c})-K_{U_1}(\psi_{1,c})\big].
\end{aligned}
\tag{6}
$$

这是同一物理墙态上的比较。只要求非负测试处的一阶 SSA，或先用有限差再取一侧导数。$D$ 在 $x_1>0$ 的延拓不影响活动区。式 (6) 不把 $U_1$ 在远处换成较小的零面图。这样的替换在 SSA 中可能丢掉要比较的临界响应。

一个容易误用的替代是沿 $U_1+(-x_1)\min(t,\tau(x))$ 推进紧支终态，在每个时刻只取与圆切相同的部分。这个路径的移动前沿通常不光滑。在简单的圈函数模型中取 $R(u)=\int |\partial_\varphi u|^2\,d\varphi$。它在光滑匹配的比较器上精确满足格等式，每个常数背景上的一阶变分也为零，但非恒定终值 $\tau$ 的 $R(\tau)>0$。若对 $\min(t,\tau)$ 忽略移动前沿，积分一阶变分会错误地给零。这说明即使只求墙积分，仍要控制接触或采用真正的光滑比较。

## 墙上的运动与接触

### 原函数

采用[流原函数](primitive.md)的体项，以 $P$ 表示径向压力。由[体几何](geometry.md)，在活动区内

$$
 \mathcal T_{WW}=-\frac{P'(W)}{3W},\qquad
 K^N_U(\psi)=\frac{2\pi}{3}\int d\nu\,G_c(U)\psi,\qquad
 G_c(U)=\mathbf1_{U<1}\,c\int_{cU}^{c}\frac{P'(z)}z\,dz .
$$

先对光滑压力计算。由 (3) 和 (4)，精确有

$$
 K^N_{U_v}(\psi_{v,c})=
 \frac{2\pi}{3}\langle G_c(U), U\lambda_v(U)\rangle .
\tag{7}
$$

同一式也适用于 $\widehat U_{t_v}$。若 $G_c$ 已有共同的分布延拓，任何支在 $U=1$ 上的有限阶接触项在 (6) 的差中均精确消掉，因为 $U\lambda_v$ 在那里与 $v$ 无关。余下只支在 $U$ 约为 $1/3$ 至 $1/2$ 的内部带上，测试差的每一固定阶范数为 $O_w(c^{-2})$。故在该带上 $G_c$ 对固定阶测试的界是 $o(c)$ 即够。可用

$$
 G_c(U)=P(c)-\frac{P(cU)}{U}+\int_U^1\frac{P(cx)}{x^2}\,dx
$$

核查普通有界压力的情形。若墙上单独的 $P(c)$ 不存在，要按共同减除核查 $G_c$ 的内部带界。上式没有赋予 $P(c)$ 单独的有限值。

双曲墙面积的一阶变分为 $-\int d\nu\,\delta(U-1)\psi$，在测试 (4) 上恰为 $-1$，所以[流原函数](primitive.md)式 (4) 的面积系数不需另估。式 (7) 同样处理任何已经化成公共 $G_c(U)$ 乘测试的项。若响应还依赖切口的法向、倾角或导数，不能仅因它局域就套用此式。

### 固有尺度与法向图

取重心系中的 $x=(T,X_1,X_2)$，令 $x^2=-T^2+X_1^2+X_2^2$。未来锥上 $x^2=-1$，过去锥用相反时间方向。补片附近取 $W=cU$、$Z=\sqrt{c^2 U^2-1-x^2}$。度规为

$$
 dx^2-c^2dU^2+\frac{(c^2 U\,dU-x\cdot dx)^2}{c^2U^2-1-x^2}
 =(dx-x\,d\log U)^2+d\log^2 U+O_{C^\infty}(c^{-2}).
\tag{8}
$$

所有坐标限于上述固定紧集。墙交圈的横截性由 $J_v$ 的正下界保证。切口、法向平面和测试的有限阶几何数据在 $U_v$ 与 $U_1$ 间只改 $O_w(c^{-2})$。因此凡已识别为固定阶光滑局域响应、在这些固有坐标中系数及所用一阶导数为 $o(c)$ 的项，在 (6) 中都只付 $o_w(1)$。这包括有界系数的通常几何多项式，前提是已经在固定 $c$ 做了同一减除。

再看[临界比较](critical.md)的法向源。该文 $Y$ 记作 $Y_{\rm dS}=Z/S$，其中 $S=\sqrt{c^2-1}$，$d=c/S$。在墙上，

$$
 d-Y_{\rm dS}=\frac{1+x^2}{S(c+Z)} .
\tag{9}
$$

所以在本补片上它和固定阶切向导数都为 $O(c^{-2})$。沿单位法向作固定的光滑管状延拓也可以保持这一界。对有限有界的 $\alpha$，临界法向图的隐式方程在原墙上的误差为 $(Z-c)\sinh\alpha$，法向导数为 $S\cosh\alpha+cY_{\rm dS}\sinh\alpha\asymp c$，也给同样的界。临界向量场写成 $P_0\nabla V-V\nabla P_0$ 时，$V=Z-W=O_{C^\infty}(c^{-1})$，$P_0=T_{\rm old}+Z=O_{C^\infty}(c)$，因为逆变换含快度 $b_v$。两项在 (8) 中都为 $O(1)$。不能把逆变换的单项当成整个向量场的大小。

式 (9) 只估计局部源和有界的固有微分算子。若在 $Y_{\rm dS}$ 坐标出现 $\delta^{(j)}(Y_{\rm dS}-d)$，还要变换分布和体积元，不能对每一裸系数宣称衰减。把 $(Y_{\rm dS}-d)_+$ 写成 $(-1-x^2)_+/(S(c+Z))$ 后，固定阶固有导数在紧支光滑测试上仍为 $O(c^{-2})$。这一局部陈述不及于全 Milne 区，也不删去[临界谱计算](critical.md)中端部的接触项。

### 两种搬动切口的方式

第一种有一个显式的 AdS 等距变换。令 $V=Z-W$，取

$$
 \begin{aligned}
 X_1'&=X_1+ctV,\\
 Z'&=Z-ctX_1-\tfrac12 c^2 t^2 V,\\
 W'&=W-ctX_1-\tfrac12 c^2 t^2 V.
 \end{aligned}
$$

这是零旋转。$V$ 不变，$X_1^2+Z^2-W^2$ 也不变。在 $V=0$ 上 $U'=U-t x_1$，取 $t=t_v$ 恰把临界圆送到目标圆。此变换会移动墙。在 (8) 的图中 $cV=-(1+x^2)/(Z/c+U)$ 一致光滑，故补片里的墙法移与倾斜均为 $O_w(c^{-2})$。在墙上原锥处的一阶法移是 $-t c x_1/S$。它只在相切点为零。不能把[临界比较](critical.md)中整个交面上的源为零照搬到此处。

第二种保持物理墙。可以把 $\theta$ 的支集放在 $J_1$ 正且远离零的固定补片中。以 $x_1,Y$ 为双曲面坐标，在 $U$ 固定下沿 $x_1$ 运动。取向量场

$$
 b_t=-\frac{D}{\partial_{x_1}\widehat U_t}\partial_{x_1},
 \qquad
 a_t=-\frac{\psi_{v,c}}{\partial_{x_1}\widehat U_t}\partial_{x_1}.
$$

因 $\partial_{x_1}U_1=J_1/x_0$，分母有正下界。由 $\partial_t\widehat U_t+b_t\widehat U_t=0$，第一个场把 $U_1$ 运到 $\widehat U_t$，第二个场产生测试变分。零锥上可在所用区域外沿 $U$ 加截断。用附近坐标 $(1+x^2,x_1,Y,U)$ 保持第一和最后一个坐标不动，再作光滑紧支延拓，得到保持墙及零锥的时空向量场。它们和固定阶导数在 (8) 中一致有界，$a_t-a_0=O_w(c^{-2})$。把 $a_t$ 拉回 $b_t$ 的起始坐标后这个估计也不变。这里仅给出几何向量场，未声称一般空间微分同胚在真空表示中酉可实现。

## 一个无维数的熵率估计

式 (6) 中尚需处理熵。此处先在有限矩阵上证明，允许任意大的辅助系统。令纯化的系数矩阵为 $X$，$\|X\|_2=1$，左侧密度矩阵为 $XX^\dagger$。在固定切割上用自伴的 Hilbert–Schmidt 空间算符 $G$ 表示切向量，$i\dot X=G(X)$。记该方向的左熵导数为 $\mathfrak s(X,G)$。以下结论不假设左右谱有正下界。

令 $X=V|X|$ 为极分解，零谱处的幂限制在支撑上。定义

$$
 F_{X,G}(z)=\operatorname{Tr}|X|^{1-z}V^\dagger
       G\!\left(V|X|^{1+z}\right).
$$

则

$$
 \mathfrak s(X,G)=-2i F'_{X,G}(0),\qquad
 F_{X,G}(ia)=\langle X_a,G(X_a)\rangle_2,\qquad
 X_a=V|X|^{1+ia}.
\tag{10}
$$

直接对 $-\operatorname{Tr} XX^\dagger\log XX^\dagger$ 求导得 $-4\,\operatorname{Im}\langle X\log|X|,G(X)\rangle_2$，即第一式。零奇异值在一阶不贡献，因其平方至多为二阶小量。$X_a$ 与 $X$ 两侧的边缘态相同。

对另一个纯化 $Z_0$ 有

$$
 \|X_a-(Z_0)_a\|_2\le\sqrt{2(1+a^2)}\,\|X-Z_0\|_2 .
\tag{11}
$$

证明时取自伴分块矩阵 $\left(\begin{smallmatrix}0&X\\X^\dagger&0\end{smallmatrix}\right)$，对它使用实变量函数 $s|s|^{ia}$，在零处取零。标量 Lipschitz 常数为 $\sqrt{1+a^2}$。分别在两个自伴矩阵的本征基中展开 Hilbert–Schmidt 差的平方，标量不等式逐项成立。取右上块即得 (11)，左下块是 $X_{-a}^\dagger$，故保留 $\sqrt 2$。

设对两对数据 $(X,G)$、$(Z_0,H)$，在固定条带 $|\operatorname{Re}z|\le b$、$0<b<1$ 上 $|F|\le M$。又设所有实 $a$ 上

$$
 \|G(X_a)\|_2+\|H((Z_0)_a)\|_2\le B,\qquad
 \|(G-H)((Z_0)_a)\|_2\le \delta .
$$

令 $\epsilon=B\|X-Z_0\|_2+\delta$。则存在只依赖于 $b$ 的常数使

$$
 \boxed{\quad
 |\mathfrak s(X,G)-\mathfrak s(Z_0,H)|
 \le C_b\,\epsilon\big[1+\log^+(M/\epsilon)\big].
 \quad}
\tag{12}
$$

的确，用 (10)、(11) 和自伴性，虚轴上的 $F$ 差至多为 $\sqrt{2(1+a^2)}\epsilon$。以 $1-z^2$ 除该差，在虚轴上界为 $\sqrt 2\epsilon$，两侧条带边界上界为 $2M/(1-b^2)$。分别向左、向右用三线定理，再对以零为中心、半径

$$
 \frac{b/2}{1+\log^+\!\big[2M/((1-b^2)\epsilon)\big]}
$$

的圆用 Cauchy 导数估计，即得 (12)。$\epsilon=0$ 时由解析性直接得零。这里包含态和形变生成元同时改变的情形。

### 如何检验

一种充分条件是 $G$ 在两个共轭 Schatten 空间 $S_{2/(1+b)}$ 与 $S_{2/(1-b)}$ 上有界。Hölder 不等式及插值给条带界。另一种条件只用边缘矩。若

$$
 G(X)=\sum_j L_j X R_j,\qquad L_j=L_j^\dagger,\quad R_j=R_j^\dagger,
$$

则可取

$$
 B_X=\sum_j
  [\operatorname{Tr}XX^\dagger L_j^4]^{1/4}
  [\operatorname{Tr}X^\dagger X R_j^4]^{1/4}.
\tag{13}
$$

事实上 $\|L_j X_a R_j\|_2^2$ 是互相对易的左右平方算符乘积的期望，Cauchy–Schwarz 给出该界。同样的方法可检验生成元差。条带上用 Schmidt 基，单项的绝对值由

$$
 \sum_{i,k} p_i^{(1-\operatorname{Re}z)/2}
                 p_k^{(1+\operatorname{Re}z)/2}
     |(L_j)_{ik}(R_j)_{ki}|
$$

控制。以加权算术平均代替几何平均，再用行、列的 Cauchy–Schwarz，即得两侧二阶矩平方根的乘积。这不大于 (13) 的该项。单侧酉运动不改变熵率，可先在两次比较中选取一致的局域酉框架。

若没有条带上的控制，也有纯实时间的版本。只需在固定 $|a|<a_0$ 有上面的 $B,\delta$ 界，并且两个 $F(ia)$ 在零点有一致的二阶 Peano 展开。对两者作对称差，二次项消失。若 $\epsilon=O(c^{-2})$，取差分步长 $a=A/c$，则熵率之差乘 $c$ 至多为 $O(1/A)+o_A(1)$。先取 $c\to\infty$，再取 $A\to\infty$，仍给 $o(1/c)$ 的熵率差。这里的二阶是模时间，不是形变参数的二阶形状响应。

## 无迹的模矩阵元

上述判据还有一个直接的代数版本。设 $\mathcal A$ 是 von Neumann 代数，$\xi,\eta$ 是同一表示中的循环分离单位向量。取有限和 $G=\sum L_j R_j$，其中 $L_j\in\mathcal A$、$R_j\in\mathcal A'$ 都有界自伴。用

$$
 F_{\xi,G}(z)=
  \sum_j\langle R_j\xi,\Delta_\xi^{-z/2} L_j\xi\rangle,\qquad
 B_{\xi,G}=\sum_j
  \langle L_j^4\rangle_\xi^{1/4}\langle R_j^4\rangle_\xi^{1/4}.
$$

当 $\operatorname{Re}z>0$ 时把幂移到左边作为形式理解。由 $\|\Delta_\xi^{1/2}L_j\xi\|=\|L_j\xi\|$、$\|\Delta_\xi^{-1/2}R_j\xi\|=\|R_j\xi\|$，它在 $|\operatorname{Re}z|<1$ 解析并有界于 $B_{\xi,G}$。在矩阵标准表示中它就是 (10) 的函数。以下采用[标准形式与相对 Tomita 算符](https://arxiv.org/pdf/2004.02383#page=117)及 [Connes 的 cocycle 关系](https://arxiv.org/pdf/2004.02383#page=126)，约定 $\sigma_s^\xi(L)=\Delta_\xi^{is}L\Delta_\xi^{-is}$。

令 $\xi_0$ 为 $\xi$ 的左态在 $\eta$ 的自然锥中的代表。则 $\xi=V'\xi_0$，其中 $V'$ 是对易代数的酉元。记 $D'$ 为对易代数上从 $\eta$ 到 $\xi_0$ 的相对模算符。相对 Tomita 算符 $J(D')^{1/2}$ 将 $V'^*\eta$ 送到 $\xi$，将 $\eta$ 送到 $\xi_0$。故

$$
 |\langle\eta,\xi\rangle|
 \le\|(D')^{1/4}\eta\|\,
       \|(D')^{1/4}V'^*\eta\|
 \le\langle\eta,\xi_0\rangle^{1/2}.
$$

最后一个因子的界来自零次幂与半次幂的范数都为一。因此 $\|\xi_0-\eta\|\le\sqrt2\,\|\xi-\eta\|$。在左代数取

$$
 u_s=(D\omega_\xi:D\omega_\eta)_s
     =\Delta_{\xi_0\mid\eta}^{is}\Delta_\eta^{-is}.
$$

有 $\sigma_s^\xi(L)=u_s\sigma_s^\eta(L)u_s^*$。对 $x>0$ 使用 $|x^{is}-1|\le C(1+|s|)|\sqrt x-1|$，谱定理给

$$
 \|(u_s-1)\eta\|
 \le C(1+|s|)\|\xi_0-\eta\|,\qquad
 \|u_s^*\xi-\eta\|\le C'(1+|s|)\|\xi-\eta\|.
$$

在 $s=-a/2$ 处令 $G_s=\sum_j\sigma_s^\eta(L_j)R_j$。虚轴上的 $F_{\xi,G}(ia)$ 是 $G_s$ 在 $u_s^*\xi$ 上的期望。两侧平方算符对易，且

$$
 \langle \sigma_s^\eta(L_j)^4\rangle_{u_s^*\xi}=\langle L_j^4\rangle_\xi,
 \qquad \langle R_j^4\rangle_{u_s^*\xi}=\langle R_j^4\rangle_\xi .
$$

于是 $\|G_s u_s^*\xi\|\le B_{\xi,G}$。对另一有限和 $H$ 同理。因此 (12) 对 $-2iF'_{\xi,G}(0)$ 也成立，常数可取为

$$
 M=B_{\xi,G}+B_{\eta,H},\qquad
 \epsilon=C\big[(B_{\xi,G}+B_{\eta,H})\|\xi-\eta\|+B_{\eta,G-H}\big].
\tag{14}
$$

$B_{\eta,G-H}$ 可用代数张量积中差的任意有限自伴乘积分解。这里没有引入 III 型代数的绝对熵。

### 有限因子上的识别

再假设 $\mathcal A_n$ 是递增的有限矩阵因子，生成 $\mathcal A$，$L_{j,n}\in\mathcal A_n$ 一致有界、自伴、强收敛于 $L_j$。取 $G_n=\sum L_{j,n}R_j$。则在每个固定的 $\xi$ 上，有限因子的左熵率收敛，

$$
 \lim_n \left.\frac{d}{dr} S_{\mathcal A_n}(e^{-irG_n}\xi)\right|_{r=0}
 = -2i F'_{\xi,G}(0).
\tag{15}
$$

证明如下。记 $\mathcal H_n=\overline{\mathcal A_n\xi}$。在 $\mathcal H_n$ 上，$\xi$ 对 $\mathcal A_n$ 循环分离。有限矩阵的 Schmidt 展开给 (10)，其中对易侧向量 $R_j\xi$ 只需投影到 $\mathcal H_n$。Tomita 图 $(A\xi,A^*\xi)$ 随 $n$ 递增，Kaplansky 有界强星逼近使其并在极限图中稠密。因此图投影强收敛，左上块 $(1+\Delta_n)^{-1}P_{\mathcal H_n}$ 强收敛到 $(1+\Delta_\xi)^{-1}$。又 $P_{\mathcal H_n}\uparrow1$。把 $\Delta_n$ 在正交补上延为一，虚次幂强收敛。此处可用预解的有界谱演算，极限预解在零和一没有本征向量，故虚次幂对应的端点不连续性无碍。这样虚轴上的矩阵元收敛，条带上一致有界，解析正规族给零点导数的收敛。

式 (15) 比较的是切向量的读出。若沿路径使用同一个 $G$，左因子从某个 $n$ 起都已包含于 $\mathcal A_n$，且路径上的向量几乎处处循环分离，则 (15) 可用有界支配在有限参数区间积分。若生成元只能随 $n$ 逼近，不能据此把有限差中两组不同的态直接互换。物理墙的切割是否与这样的耗尽相容也要单独核定。

## 用于临界切

在同一墙的真实临界切 $U_1$ 上取固定局域扰动 $\widehat U_t=U_1+tD$，$0\le t\le O_w(c^{-2})$。式 (4) 的测试可写成这一族上随 $t$ 平滑变化的测试，因 $p_v=p_1-t$ 且 $v^2/c^2=1-(p_1-t)^2$。需要的只有这条短曲线和一组测试。若熵的一阶差能在同一切割上表示为 (10) 的差加已控制的局域项，并且该曲线的两个端点满足 (12) 的估计

$$
 \epsilon\,\big[1+\log^+(M/\epsilon)\big]=o_w(c^{-1}),
\tag{16}
$$

则由 (6)、(7) 得

$$
 \liminf_{c\to\infty}\int_1^w
   \big[B_c(v)-v^{-2}B_c(1)\big]\,dv\ge0.
$$

一致界可换成对 $v$ 的相应积分界。举例而言，若 $t$ 方向纯化速度、$B$ 以及测试生成元对 $t$ 的变化率在上述模态上均为 $O(c^\gamma)$，$0\le\gamma<1/2$，且 $M$ 只按多项式增长，则 $\epsilon=O_w(c^{-2+2\gamma})$ 足够。也可直接检验实时间版本。应用时必须在每个固定 $c$ 先把短程调节传到共同的熵率差，或有相应的调节一致估计。

更强但只在固定切割上陈述的一种充分条件如下。设上述 $a_t,b_t$ 在共同框架下有线性生成元表示，跨缝部分在这些向量场及 $(a_t-a_0)/t$ 上都能写成有界自伴乘积和，满足 $\sum_j\|L_j\|\|R_j\|=O(c^\gamma)$，$0\le\gamma<1/2$。若已剔除两侧各自的酉演化，应在剔除后的同一框架检查这条。以 $b_t$ 的生成元积分给向量距离 $O(c^\gamma t_v)$，而 $a_t$ 的生成元差给 $\delta=O(c^\gamma t_v)$，故 (12) 或 (14) 立即适用。用状态相关的四阶矩替代乘积范数时，仍须在实际路径上的相应状态检验那些矩。

这给出了单个临界态上局域生成元的充分判据，避免要求整个非临界帽的熵形状导数连续。它没有证明任意物理边界系统都可把改变交圈的形变实现为上述受控生成元。特别地，对光滑向量场作时空延拓并不使锐利切口上的应力插入自动成为有限范数的算符。将完整的紧支纯微分同胚直接当成非平凡的源脉冲，还会与守恒 Ward 恒等式混淆。部分迹与跨缝运动也须保留真实扇区。仅有静态半侧模包含或光滑球源的二点响应，不提供 (13) 或 (16)。
