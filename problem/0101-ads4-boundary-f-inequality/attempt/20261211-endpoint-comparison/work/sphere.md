# 光滑球面的端点比较

目标是[题面](../../../problem.md)的相对实自由能差。球面计算独立于区域熵，得到一类端点正和式的严格障碍，以及若干球面单侧界。末节另给有限开核的二阶响应引理。一般量子情形仍待证明。

## 单侧界与凹性

设 $W(R)=-\log|Z_\gamma(S^3_R)|$，固定体理论并减去共同的体项。在需要流上光滑球面延拓的论证中，采用 UV 主算符的 Weyl 变换引入尺度，保留必要的局域减除。记

$$
D=R\partial_R,\qquad P=(1-D)(1-D/3),\qquad
p=R^{-2},\qquad e(p)=R^{-3}[W(R)-F_{\rm UV}].
$$

精确恒等式为

$$
PW-F_{\rm UV}=\frac43 R^3 p^2 e''(p).
$$

体积和一次曲率局域项只给 $e$ 增加仿射函数。流上检验不额外添加有限高阶曲率项。于是 $PW\le F_{\rm UV}$ 等价于 $e$ 凹。若 $W(R)=c_3R^3+c_1R+F_{\rm IR}+o(1)$，凹性已经蕴含端点不等式。事实上，$e(p)=c_3+c_1p+(F_{\rm IR}-F_{\rm UV})p^{3/2}+o(p^{3/2})$，凹函数位于 $p=0$ 的右切线以下。这里无需对余项求导。题面没有给出一般流上的此种凹性。

## 线性源的精确检验

固定一个惰性的可容许体理论及不变边界条件，例如正质量自由标量的标准量子化。边界另有独立实共形标量 $\chi$，按以下作用量流动，

$$
S=\frac12\int\sqrt h\,\chi(-\nabla^2+\mathcal R/8+m^2)\chi
  +\int\sqrt h\,j\chi,\qquad
m>0,\qquad j=b m^{5/2},\qquad b\in\mathbb R.
$$

两个平面 UV 扰动为 $:\chi^2:$ 与 $\chi$，维数为 $1$ 与 $1/2$。固定每个 $b$ 后都有唯一稳定真空。平面配方使质量为 $m$ 的高斯场只平移常数。球面正算子和实线性源给出反射正的高斯测度，反射保持其均值。流上未添加独立的曲率源。UV 是共形标量，IR 的额外边界因子有隙且平凡。体因子在相对式中逐项抵消，故不改变题面的两次极限次序。

令 $x=mR$，$a=3/4$，$V=2\pi^2$。配方给出

$$
\begin{aligned}
W_b-W_0
 &=-\pi^2 b^2\frac{x^5}{x^2+a}\\
 &=-\pi^2 b^2\left(x^3-ax+\frac{a^2x}{x^2+a}\right),\\
P(W_b-W_0)&=-\frac{8\pi^2b^2a^2x^5}{3(x^2+a)^3}.
\end{aligned}
$$

线性源保持两个端点的实常数并将单侧界推向允许的一侧。此结论对任一固定光滑代表 $h=R^2h_0$ 也能检验。令 $A_0=-\nabla_{h_0}^2+\mathcal R[h_0]/8$，则精确增量为 $-b^2 x^5\langle 1,(A_0+x^2)^{-1}1\rangle_{h_0}/2$。共形协变性及圆球上的正性保证 $A_0>0$。UV 该增量消失，IR 的前两项只含 $x^3\langle1,1\rangle$ 与 $-x\langle1,A_01\rangle$。余项由 $x^{-1}\|A_01\|^2$ 乘固定常数控制。光滑线性探针只需在同一配方中平移源，保留下来的有隙响应是局域的。行列式与 $b$ 无关，实球面常数由同一高斯测度继承。真空平移没有引入新的拓扑因子或独立的端点归一化。

### 分离点二次型的障碍

考虑 $\log Z$ 对 Weyl 因子的二阶变分。把边界场按共形权重移回固定圆球后，两项扰动分别乘 $e^{2\sigma}$ 和 $e^{5\sigma/2}$。一阶插入在整体符号之外为 $\Theta=m^2\chi^2+(5/2)j\chi$。令 $t$ 为单位球两点夹角的余弦，

$$
K_{b,R}(t)=R^6\langle\Theta(u)\Theta(v)\rangle_c,
\qquad
\mathcal G_z=(-\nabla^2_{S^3}+a+z)^{-1}.
$$

$\mathcal G_z(t)$ 表示相对于单位球体积元的核。对 $t<1$，将 $\chi$ 减去均值 $-j/(m^2+a/R^2)$ 后由 Wick 公式得

$$
K_{b,R}-K_{0,R}
=b^2 x^5\left(\frac52-\frac{2x^2}{x^2+a}\right)^2\mathcal G_{x^2}(t).
\tag{1}
$$

系数除 $b^2$ 外严格正，$\mathcal G_{x^2}(t)$ 逐点正且具有反射正性。因此任何与理论无关、非零、非负的分离点测度作用于 $K$，都不能给出 $\Delta F$ 的普适下界或等式。固定 $m$ 后让 $|b|$ 任意大即可。若提出的是 $\Delta F\le$ 正二次型，则上述论证不排除它，但该方向不蕴含所求符号。

还可允许有符号的角权重。设 $d\mu(R)$ 为固定正测度，$L_R$ 是 $C^\infty([-1,1))$ 上连续的线性泛函，随 $R$ 可测，与 $m,b$ 无关。此空间采用紧集上各阶导数一致收敛的拓扑，因而每个泛函的支集远离重合点。若

$$
L_R(\mathcal G_z)\ge0\quad(z>0),\qquad
\Delta F\ \ge\ C+\int d\mu(R)\,L_R(K_{b,R})
\tag{2}
$$

对所有 $m,b$ 成立且积分有限，其中 $C$ 与 $b$ 无关，则 $L_R=0$ 对几乎处处的 $R$ 成立。这个条件包括由远离赤道的反射正测试得到的二次型，允许测试函数本身变号。

证明如下。由 (1) 和 (2)，对每个 $m>0$ 都有 $L_R(\mathcal G_{m^2R^2})=0$ 几乎处处成立。取可数稠密的 $m$ 集并利用连续性，对同一个满测度集上的每个 $R$ 得到 $L_R(\mathcal G_z)=0$，$z>0$。写 $\theta=\arccos t$，$w^2=z-1/4$，有

$$
\mathcal G_z(\cos\theta)
=\frac{\sinh(w(\pi-\theta))}
       {4\pi\sin\theta\,\sinh(\pi w)}.
$$

这由径向 Green 方程、$\theta=\pi$ 处光滑性与 $\theta=0$ 处 $1/(4\pi\theta)$ 奇性确定。在任意远离重合点的紧集上，它关于 $z$ 亚纯，在 $z=1/4-n^2$，$n=1,2,\ldots$ 处的留数为非零常数乘 $\sin(n\theta)/\sin\theta=U_{n-1}(t)$。故 $L_R$ 消去全部多项式。多项式在紧区间的任意有限阶 $C^k$ 范数下稠密，可先逼近最高阶导数再积分。连续性给出结论。

这里并未声称一般边界迹必有某种谱分解。检验 (2) 只用了一族可容许的自由理论。这个排除结论不适用于依流调节的投影、含重合点减除的分布、跨尺度带符号抵消或高阶相关的非线性组合。

### Ward 恒等式与减除

将 $\Gamma$ 定为对单位球体积元取变分的 $\log Z$ 的完整 Weyl Hessian。在圆球上有

$$
J=(D^2-3D)\log Z=\iint d\Omega_u d\Omega_v\,(1-u\cdot v)\Gamma(u,v).
$$

事实上，取共形自同构的 Weyl 因子 $\sigma=-\log(\cosh s+u_i\sinh s)$，在 $s=0$ 求二阶导，再对 $i=1,\ldots,4$ 求和，得到右边的一阶球谐项为 $3D\log Z$。这与 [Benfatto–Pannell–Stergiou，第 3 节](https://arxiv.org/html/2611.28205v1#S3) 的球谐处理有关。这里仅对上述具体模型使用这个 Ward 恒等式。

线性源引入的二阶插入接触项正比于 $\delta(u,v)$，不进入 $J$。由 (1) 或直接求导得到同一结果，

$$
J_b-J_0=\frac{3\pi^2}{2}b^2
\frac{x^5(x^2+5a)}{(x^2+a)^3}.
$$

这项处处为正，IR 的线性发散恰由曲率项消去。减去 $(3\pi^2/2)b^2 x$ 后表达式变号，且关于 $d\log x$ 的积分精确为零，后者也可由作用在 $a^2x/(x^2+a)$ 上的 $D^2-3D$ 直接看出。分离点正性没有固定减除后积分的符号。这个检验直接针对端点和式，区别于 [Santoni–Scardino](https://arxiv.org/abs/2603.09799) 所研究的全流单调性。

## 标量行列式的联合凹性

同一个高斯模型的 $b=0$ 部分还满足比单侧界更强的性质。令 $s$ 为质量平方，可以当作辅助变量。设 $G(z)$ 是一个实共形标量在球上的 $-\log Z$ 减去零质量值，$z=s/p>-3/4$。选择保留 $G'(0)=0$ 的谱减除，即无源 UV 共形标量一次插入取零。球谐谱给出

$$
f(z):=-G'(z)=\frac\pi4\sqrt{z-1/4}\coth(\pi\sqrt{z-1/4}),\qquad
f'(z)=\frac12\sum_{n=1}^\infty\frac{n^2}{(n^2-1/4+z)^2}>0.
$$

第一式也可由 [Santoni–Scardino，式 (11)](https://arxiv.org/html/2603.09799v1) 翻转 $\log Z$ 的符号得到。对 $z<1/4$ 取实解析延拓。利用 $\sinh$ 的乘积，

$$
f(z)^2=\frac{\pi^2}{16}(z-1/4)+\frac1{16}
\prod_{n=1}^\infty\left(1+\frac{z-1/4}{n^2}\right)^{-2}.
$$

乘积为正且严格对数凸，故 $(f^2)''>0$。定义

$$
A(z)=3\int_0^z f(y)\,dy-\frac{f(z)^2}{f'(z)},\qquad
A'(z)=\frac{f(z)(f^2)''(z)}{2f'(z)^2}.
$$

由 $A(0)=f(0)=0$ 和 $f'>0$ 得 $A(z)\ge0$，且只有 $z=0$ 取等。对 $E(p,s)=p^{3/2}G(s/p)$ 有

$$
E_{ss}=p^{-1/2}G''<0,\qquad
E_{pp}-\frac{E_{ps}^2}{E_{ss}}
=\frac1{4\sqrt p}\left(3G-\frac{G'^2}{G''}\right)
=-\frac{A}{4\sqrt p}\le0.
$$

因此 $E$ 在凸域 $p>0,\ s>-3p/4$ 上联合凹。固定 $s\ge0$ 即得精确单侧界。上一节的实常源只在 $E$ 上加 $-Vj^2/[2(s+ap)]$，仍然联合凹。此推导允许滤过自由能在 IR 附近回升。

另一个应用是局域 $O(N)$ 向量模型的均匀大 $N$ 鞍点。相关模型的严格临界极限、有限四次耦合与红外展开也见 [Scardino，第 VII 节](https://arxiv.org/html/2608.02447v3#S7)。取规范化 $\lambda(\chi_i\chi_i)^2/(4N)$，$\lambda>0$。辅助质量 $s$ 的驻值问题在每分量上给出

$$
\sup_{s>-3p/4}\left[E(p,s)-\frac{V}{4\lambda}(s-m_0^2)^2\right].
$$

这里 $m_0^2$ 是吸收线性质量减除后的参数。负二次项来自辅助场平方配方，驻点在实 $s$ 方向取极大，积分的陡降方向为虚轴。联合凹函数对部分变量求上确界保持凹性，直接对两组近似极大点作凸组合即可。这证明使用该均匀鞍点的 $O(N)$ 阶单侧界。临界调谐 $m_0^2=0$ 时最优 $s=0$，故此阶为等号，不能由它判断 $O(1)$ 阶的符号。没有据此假定所有边界流都有同类辅助场表示。

## 固定体标量的径向变分

下面给出不要求自主三维应力张量的经典检验。取正定靶度量 $G_{ij}$ 的两导数标量作用量，固定 AdS 半径并以 $L=1$ 为单位。以 UV 常数解为原点，固定体势减去其 UV 值，记为 $U$。仅考察旋转对称的光滑极小鞍点。令 $u=R/\sinh\rho$，$f=\sqrt{1+pu^2}$，则

$$
ds^2=\frac1{u^2}\left(\frac{du^2}{f^2}+R^2d\Omega_3^2\right),\qquad
\mathcal E(p,\phi)=\int_0^\infty\frac{du}{u^4}
\left(\frac12u^2 f\,|\phi'|_G^2+\frac{U(\phi)}f\right).
$$

此处 $\mathcal E$ 是去掉正总因子 $V$ 及经典耦合后的体作用量密度。假设固定源的变分域不依赖 $p$，必要的减除在固定剖面上至多仿射依赖 $p$，且可在重整化后对此变分问题作二阶求导。更简单的充分情形是无额外表面有限项，所有变分和下列积分均收敛。边界作用若在固定变量上对 $p$ 凹也可保留。处理带算符混合的边界条件时须单独验证这些要求。

定义 $K=u^2 f^2|\phi'|_G^2/2$ 与 $H=K-U$。由径向场方程，

$$
uH'=6K,\qquad H(0)=0,\qquad H(u)\ge0.
$$

先对固定剖面求偏导，再在鞍点应用场方程。若 $u f^{-5}H$ 在两端消失，分部积分给出

$$
\begin{aligned}
4\,\partial_p^2\mathcal E
&=\int_0^\infty du\,f^{-5}(-K+3U)\\
&=\int_0^\infty du\,f^{-5}\left(\frac{uH'}3-3H\right)\\
&=\int_0^\infty du\,f^{-5}H\left(-\frac{10}3+\frac{5pu^2}{3f^2}\right)\le0 .
\end{aligned}
$$

在某一 $p$ 的极小剖面上固定 $\phi$，用它给 $p\pm\delta$ 的极小值作上界，故极小值的中心二阶差商上极限不超过这个偏导。光滑极小分支上即得所需凹性。更一般地，若极小值连续且上述检验在每个内点成立，也可用弦比较。若函数在某条弦之下，减掉弦和足够小的正二次函数后在区间内部取得严格低于两端的极小值，与二阶差商上极限非正矛盾。

这个结果只涉及限定的经典鞍点。一般量子期待值没有这里的逐点 $K\ge0$，迹二点正性也受 (1) 的检验限制。如何得到一般量子 $e(p)$ 凹性，或者绕过它直接比较端点，尚未解决。

## 正双迹流的全尺度单侧界

本节给出上述单侧界在一整族非自主边界理论中的解析证明。取自由实标量的备用量子化，$q=2\nu\in(0,2)$，$\nu^2=9/4+m_{\rm eff}^2L^2$，沿正双迹耦合 $\lambda$ 流动。把正归一化吸收进 $\lambda$，置 $x=\lambda R^q$。还可包含 $q=2$ 这个独立三维共形标量质量流。记 $F_q=W-F_{\rm UV}$。由球谐上的高斯积分，

$$
k_n=\frac{\Gamma(n+(1+q)/2)}{\Gamma(n+(1-q)/2)},\qquad
F_q(x)=\frac12\sum_{n\ge1}^{\rm ren}n^2\log(1+x/k_n),\qquad n=\ell+1 .
\tag{3}
$$

体的固定边界值行列式在比值中抵消。谱和与局域减除约定可参见 [Scardino，式 (40)–(43) 及第 VI.1 节](https://arxiv.org/html/2608.02447v3#S6)。该文给出了 $DPF_q$ 全程为负的精确阈值 $q\le\sqrt{37/13}$。这里证明的结论为

$$
\boxed{PF_q(x)<0\qquad (0<q\le2,\ x>0).}
\tag{4}
$$

因此即使 $DPF_q$ 变号，$PF_q$ 仍严格低于 UV 值。证明只用球谐谱，分部求和的比较对象是从 UV 累计到当前尺度的积分。

### 收敛区间的恒等式

先取 $3/2<q\le2$。UV 扰动取共形正规序，球面一次插入为零，故将 (3) 中的对数换成 $\log(1+x/k_n)-x/k_n$ 后级数绝对收敛。此选择下记

$$
u_n=\frac{x}{x+k_n},\qquad
\delta_n=u_n-u_{n+1},\qquad
A_n=n(n+1),\qquad M_n=2n+1,\qquad t_n=\frac{q}{M_n}.
$$

因 $k_{n+1}/k_n=(1+t_n)/(1-t_n)$，有

$$
M_n\delta_n=q(u_n+u_{n+1}-2u_nu_{n+1}).
$$

令 $r_n=x/k_n-u_n$，同一递推给出 $M_n(r_n-r_{n+1})=q(r_n+r_{n+1}+2u_nu_{n+1})$。乘 $A_n$ 后求和，利用 $A_n M_n-A_{n-1}M_{n-1}=6n^2$ 和 $n^3r_n\to0$，得到

$$
(3-q)\sum n^2r_n=q\sum A_n u_nu_{n+1}.
$$

现在 $D=qx\partial_x$，$-DF_q=(q/2)\sum n^2r_n$。再求一次导数并代入上式得

$$
J:=(3D-D^2)F_q=\frac{q^2}{4}\sum_{n\ge1} A_n\delta_n^2 .
$$

置 $I_n(x)=\int_0^x\delta_n(y)^2\,dy/y$。由 $D[(1-D/3)F_q]=J/3$ 及 UV 初值，

$$
-PF_q=\frac13\left[J-\int_0^R J(r)\frac{dr}{r}\right]
=\frac{q}{12}\sum_{n\ge1}A_n(q\delta_n^2-I_n).
\tag{5}
$$

### 正余项

取 $g(v)=3v^2-2v^3$，令

$$
c_n=A_n I_n(\infty),\qquad d_n=\sum_{i<n}c_i,\qquad
T_n=A_n(q\delta_n^2-I_n)+d_{n+1}g(u_{n+1})-d_ng(u_n).
$$

由于 $d_1=0$，$d_n=O(n)$，且在当前收敛区间 $d_ng(u_n)\to0$，(5) 右边等于 $(q/12)\sum_n T_n$。下面证明每个 $T_n$ 对所有 $0<q\le2$ 都严格为正。

固定 $n$，简写 $A=A_n,M=M_n,t=t_n,u=u_n,v=u_{n+1},\delta=u-v$。记 $h=2t/(1-t)$，则 $u=(1+h)v/(1+hv)$，

$$
\delta=\frac{hv(1-v)}{1+hv},\qquad
I_n=\int_0^v\frac{h^2w(1-w)}{(1+hw)^2}\,dw,\qquad
I_*:=I_n(\infty)=2\left(\frac{\operatorname{arctanh}t}{t}-1\right).
$$

定义 $B=3I_*(1+t)^2/(4t^2)-1/2$。需要的单模估计是

$$
I_n-I_*g(v)\le B\delta^2.
\tag{6}
$$

为证此式，置 $H(v)=B\delta^2-I_n+I_* g(v)$，则 $H(0)=H(1)=0$。导数除去正因子 $v(1-v)/(1+hv)^3$ 后为

$$
2Bh^2(1-2v-hv^2)-h^2(1+hv)+6I_*(1+hv)^3 .
$$

多项式在 $v=1$ 为零，除以 $1-v$ 后为开口向下的二次式，首项系数 $-6I_*h^3$。在 $v=0$ 其值为 $h^2[3I_*(1+t^2)/t^2-2]>0$，这里用了 $I_*\ge2t^2/3$。故 $H'$ 在 $(0,1)$ 上至多从正变负一次，结合端值即得 (6)。

上述递推还给出 $g(u)-g(v)=\delta^2(3/t-2\delta)$。代回得到

$$
\frac{T_n}{A\delta^2}\ge q-B-\frac{3d_n}{At}.
\tag{7}
$$

由 $\operatorname{arctanh}$ 的正项级数，

$$
S(t):=\frac{3I_*}{2t^2}\le1+\frac{3t^2}{5(1-t^2)},\qquad
B\le t+t^2\left(\frac12+\frac3{10}\frac{1+t}{1-t}\right).
$$

若 $n=1$，有 $t\le2/3$，故 $B\le t+2t^2<3t=q$，且 $d_1=0$。若 $n\ge2$，有 $t\le2/5$，故 $B\le t+(6/5)t^2<3t/2$。同时

$$
c_n=\frac{q^2}{6}(1-M^{-2})S(t)
\le\frac{q^2}{6}\left(1+\frac{2}{M^2-4}\right).
$$

最后一步由 $q\le2$ 代入 $S$ 的上界可得。因 $\sum_{i\ge1}2/[(2i+1)^2-4]=2/3$，所以 $d_n\le(q^2/6)(n-1+2/3)$。对 $M\ge5$，(7) 右边严格大于

$$
q\left[1-\frac{3}{2M}-\frac{M(M-5/3)}{M^2-1}\right]
=\frac{q(M-3)^2}{6M(M^2-1)}>0 .
$$

这就证明了 $T_n>0$。

### 小 $q$ 及共振点

现将恒等式 $-PF_q=(q/12)\sum T_n$ 延拓到 $0<q\le2$。被延拓的是已消去两项局域自由度的量。固定 $x>0$，右端实解析。具体地，在每个正实 $q$ 的充分小复邻域中，$t=O(1/n)$，$v=O(n^{-\operatorname{Re}q})$，$d_n=q^2(n-1)/6+O(1)$。从积分式直接展开可得

$$
I_n-I_*g(v)=O(t^3v^2),\qquad
\delta=O(tv),\qquad
q-\frac{3d_n}{A_nt_n}=O(1/n).
$$

将 $T_n$ 写成 $A_n\delta_n^2(q-3d_n/(A_nt_n))+2d_n\delta_n^3-A_n(I_n-I_*g(v))$，即得 $T_n=O(n^{-1-2\operatorname{Re}q})$，局部一致绝对收敛。未重排的 (5) 在小 $q$ 处不必收敛。

左端的实解析性也直接来自 (3)。在给定正实 $q$ 附近，只对充分大的 $n$ 展开对数至 $j=J_0$，取 $(J_0+1)\operatorname{Re}q>3$。由对称 Gamma 比的 Stirling 展开，

$$
n^2 k_n^{-j}=n^{2-jq}\left(1+b_j(q)n^{-2}+O(n^{-4})\right).
$$

余项局部一致可和。需重整的和只涉及 $x^j\zeta(jq-2)$ 与 $b_j(q)x^j\zeta(jq)$，系数另乘对数展开中的常数。一次项使用共形一次插入的减除。也可从大 $n$ 递推直接验证此选择，令 $a_n=k_n^{-1}$，则

$$
2(3-q)\sum_{n=1}^N n^2 a_n=A_N(M_N+q)a_{N+1}.
$$

在半整数截断变量 $N+1/2$ 下右侧只有幂 $3-q-2k$。这是因为 $A_N$ 为该变量平方减 $1/4$，而 $(M_N+q)a_{N+1}$ 是常数乘以参数关于 $1/2$ 对称的 Gamma 比。这给出零的一次项有限部，可能出现的 $q=1$ 常数只乘 $x\propto R$，由 $P$ 消去。

在 $jq=3$ 或 $1$ 时，$P(jq)=(1-jq)(1-jq/3)$ 消去相应简单极点。这个解析值包括局域对数项的尺度导数。事实上，若指数在 $jq=a_0\in\{1,3\}$ 处共振，调节和中的 $1/n$ 给出 $x^j\log(\mu R)$ 乘同一留数，故滤过值为 $P'(a_0)x^j$ 乘该留数，与 $P(jq)\zeta(1+jq-a_0)$ 的极限一致。不同局域幂次减除留下的 $R^3,R$ 均由 $P$ 消去。于是左端与右端在正实 $q$ 区间实解析，既在 $3/2<q<2$ 上相同，就在整个区间相同。由逐模严格正性得到 (4)。

这个证明使用了 (3) 的精确 Gamma 比递推。一般相互作用边界流没有已知的同类递推，故 (4) 不能直接推广为题面的全称结论。

## 带角向导数的开核引理

这一节独立于前述双迹例。它推广[半球响应](response.md)的有限核引理，给出[谱核减除](spectral.md)所需的局域二阶项。要点是角能量应包含切面基底及源导数的变分。直接取一个依赖面基底的裸演化生成元会漏项，可对照[有限墙的面基底检验](cap-wall.md)。

### 假设和可观测量

沿用 [response.md](response.md) 的 $t,\tau,u,X=u\cos\tau,\sigma_t$ 及 $W=-\log Z$ 约定。先在固定有限维迹中工作。令 $N(\tau)>0$ 是角 lapse，$\mathfrak d=N^{-1}\partial_\tau$，写演化方程为

$$
\partial_\tau U(\tau,0)=-\frac{N(\tau)}{2\pi}
 K[\sigma,\mathfrak d\sigma,\ldots,\mathfrak d^m\sigma](\tau)U(\tau,0),
\qquad T=U(2\pi,0).
$$

假设 $K$ 在源零附近二次可微，允许任意有限阶角向导数和任意空间剖面。静态零源时 $K[0]=K$ 为常 Hermitian 算符，$\rho=e^{-K}/\operatorname{Tr}e^{-K}$。各角的局域泛函无显式角坐标，角重参数化通过 $N\,d\tau,\mathfrak d$ 协变实现，反射将演化核送到伴随核。源在切面附近可光滑周期延拓。令 $N=1$ 时的 $\operatorname{Tr}T[\sigma_t]$ 恒定，常数源的一阶变分为 $DW$。定义闭合振幅的 lapse 响应

$$
\delta_N(-\log\operatorname{Tr}T)\big|_{N=1}
=\int_0^{2\pi}\frac{d\tau}{2\pi}\,E_t(\tau)\delta N(\tau),
$$

保持 $\sigma_t$ 的坐标剖面不动。这个定义允许 $\int\delta N\ne0$，故需要对总开角的变分。只允许周期微分同胚会留下未定的均值。有限核内由演化方程规定开角变化，外加的尖点、缝合或轴项若未由该方程实现，须另算。

有限阶角导数形式本身可以从较弱的开核条件得到。若固定面基底中的短段核在长度为零时为单位、可微、相邻区段可乘，瞬时生成元就由短段核的一侧长度导数给出。假定短段核只依赖该闭区段邻域内的源，瞬时生成元在零源的一二阶变分都是对光滑源连续的多线性映射。对每个固定空间剖面，若任一个测试源在该角附近为零，则足够短的区段不见这个扰动。这使一阶变分在角变量上支于该点，二阶变分在两角变量上支于同一点对。点支撑分布是有限阶 $\delta$ 导数的线性组合，故在所需的有限组空间剖面上得到有限阶角导数。也可直接在紧空间面上用支于固定角截面的分布的法向有限阶展开。若面基底按角重参协变，局部换到固有角坐标便得到上述 $\mathfrak d$。这一步在轴附近要求相应的开核或先取光滑截断，也不自动给出跨调节的阶数上界。

### 消去一次响应中的角导数

写一次响应为 $\sum_{j=0}^m V_j[\mathfrak d^j\sigma]$，$V_j$ 是空间剖面上的线性算符值映射。实剖面上 $V_j^\dagger=(-1)^j V_j$。记 $\mathcal A=\operatorname{ad}_K/(2\pi)$，换面基底

$$
G=\frac1{2\pi}\sum_{j=1}^m\sum_{k=0}^{j-1}(-\mathcal A)^k
 V_j[\mathfrak d^{j-1-k}\sigma],\qquad
U'(\tau_2,\tau_1)=e^{G(\tau_2)}U(\tau_2,\tau_1)e^{-G(\tau_1)}.
$$

新生成元为 $e^G K[\sigma]e^{-G}-2\pi(\mathfrak d e^G)e^{-G}$。它的一次项相对原来减去 $2\pi(\mathfrak d+\mathcal A)G$，故恰剩

$$
V[\sigma]=\sum_{j=0}^m(-\mathcal A)^j V_j[\sigma].
$$

换基底对全部周期的 $N,\sigma$ 都保持整周迹，因而保持 $E_t$ 和闭合 Hessian。在 $N=1$ 的反射对称帽上，面处 $\mathfrak d^{j-1-k}\sigma_t$ 只有偶阶项非零，此时 $j+k$ 为奇，故 $G(0)^\dagger=-G(0)$。面上相似变换是酉的，熵也不变。下文对 $\rho_t=T_t/\operatorname{Tr}T_t$ 取新基底。用 $D_{\rm rel}(\rho_t\Vert\rho)-\langle K\rangle_{\rho_t}=-S(\rho_t)+\log\operatorname{Tr}e^{-K}$ 可见所比较的组合不依赖此基底。

### 二阶局域项与切面能量

记 $\eta=\dot\sigma_0=-u\cos\tau$，$\zeta=\ddot\sigma_0=u^2\cos^2\tau-1$。新生成元的二阶项为 $V[\zeta]+B[\eta,\eta]$，其中 $B$ 表示对源的二阶导数，无 $1/2$ 因子。只在静态热态中取 $B$ 的期望。限制 $\eta=-u f(\tau)$，任意实周期 $f$。由周期分部积分，存在实系数 $b_j$ 使

$$
\int\frac{N d\tau}{2\pi}\langle B[-uf,-uf]\rangle_\rho
=\int\frac{N d\tau}{2\pi}\sum_{j=0}^{m'} b_j(\mathfrak d^j f)^2,\qquad
B_*(s)=\sum_{j=0}^{m'} b_j s^j .
$$

这里的 $\rho$ 在等式中固定。实际计算 $E_t$ 时先对演化迹作一次 Duhamel 变分，变分插入已经是 $t^2$ 阶的 $B$ 项时，才能在其中用静态热态。这样不会遗漏 $N$ 改变总周期导致的态变分。静态期望中由演化时序产生的整项对易子迹为零。

令 $E_B$ 为上式对 $N$ 的局域变分，在 $N=1,f=\cos\tau$ 处求值。利用角重参 $\delta N=\partial_\tau\epsilon$，$\delta f=\epsilon\partial_\tau f$，Euler 导数为 $2B_*(-\partial_\tau^2)f=2B_*(1)f$，从而

$$
\partial_\tau E_B=2B_*(1) f\partial_\tau f.
$$

另取常数 $N$，上式泛函为 $NB_*(N^{-2})/2$，其导数在 $N=1$ 为 $B_*(1)/2-B_*'(1)$。因此

$$
\boxed{E_B(\tau)=B_*(1)\cos^2\tau-B_*'(1).}
\tag{8}
$$

例如 $b_1(\mathfrak d f)^2$ 在切面 $\tau=0$ 给零，$b_2(\mathfrak d^2 f)^2$ 则给 $-b_2$。即使余弦的奇阶导数在切面消失，也不能据此忽略整个导数响应。

以 $V=V[u]$ 定义 [response.md](response.md) 的 $C_1,dw,Q$。恒迹二阶恒等式为

$$
\tfrac12\langle V[u^2]\rangle_\rho-DW+\tfrac12 B_*(1)=\tfrac12 C_1.
$$

故不含态变分的瞬时 lapse 插入二阶期望，由 (8) 给出

$$
\langle V[u^2]\rangle_\rho-DW+B_*(1)-B_*'(1)=DW+C_1-B_*'(1).
$$

一次项已无角向导数，所以对应的态交叉项仍为 $-2C_1$。加上 [response.md](response.md) 的有限维相对熵 Hessian 后得到

$$
\left.\partial_t^2
\big[E_t(0)-\langle K\rangle_{\rho_t}+D_{\rm rel}(\rho_t\Vert\rho)\big]\right|_0
=DW-Q-B_*'(1).
\tag{9}
$$

在真实的物理切口比较中应使用左侧整体。各项拆开时随面基底变化的态导数不必逐项抵消。

若有限调节尚未精确保留 Möbius 对称，令 $\mathcal W_a(t)=-\log\operatorname{Tr}T_a[\sigma_t]$。恒迹二阶等式右边改成 $C_1/2+\mathcal W_a''(0)$，(9) 右边相应多出 $2\mathcal W_a''(0)$。只要同一减除后的光滑路径响应趋于不变球面值，即 $\mathcal W_a''(0)\to0$，此误差就消失。无需要求每级调节的整周振幅已精确不变。

### 与角谱减除的一致性

$\log Z$ 的完整二阶角频响应是连通项减去 $B_*$。正整数频率的 $s=n^2$ 延拓在有限核内为

$$
\mathcal C(s)=\int\frac{\omega^2}{\omega^2+s}\,dw(\omega)-B_*(s),
\qquad
-\mathcal C'(1)=Q+B_*'(1).
$$

因此 (9) 正是 $DW-Q_{\rm joint}$。零频原子只改变零模。若接触项总阶数至多二，$B_*$ 至多一次，符合 [spectral.md](spectral.md) 的两次减除。高阶局域项在有限核的 (8)–(9) 中仍精确保留，但不可无条件套用两次减除的正性结论。

此引理能去掉有限角核中无导数源的要求。对一般连续 QFT，仍须把完整的物理角能量识别为同一含总开角变分的 lapse 响应，证明局域源描述在切口上成立，并将 (9) 的组合传至同一分布极限。仅有零源球面振幅和周期微分同胚 Ward 恒等式没有给出这些条件。

### 只由整数模控制开核极限

以下是 [spectral.md 的角谱极限判据](spectral.md#仅保留角谱正性) 的一个变体，允许任意一致有界的接触多项式次数，且不要求零频系数收敛。设 $a$ 表示一列调节，且

$$
\mathcal C_a(s)=P_a(s)+\int\frac{\omega^2}{\omega^2+s}\,dw_a(\omega),\qquad
\deg P_a\le d,\qquad dw_a\ge0 .
$$

这里 $P_a$ 是角频接触多项式，与前面的尺度算符 $P$ 无关。假定对每个正整数 $n$，**已经共同减除**的 $\mathcal C_a(n^2)$ 收敛到 [spectral.md](spectral.md) 的 $C_n$。则

$$
-\mathcal C_a'(1)\longrightarrow Q_{\rm joint}.
\tag{10}
$$

取 $s_i=i^2$，$i=1,\ldots,d+2$，用前 $d+1$ 个节点插值出多项式 $L_a$。对有理核作精确插值，得

$$
\mathcal C_a(s)-L_a(s)
=(-1)^{d+1}\prod_{i=1}^{d+1}(s-s_i)
\int\frac{\omega^2\,dw_a(\omega)}
{(\omega^2+s)\prod_{i=1}^{d+1}(\omega^2+s_i)} .
$$

在最后一个节点取值，正性和假设保证 $\int \omega^2\,dw_a/\prod_{i=1}^{d+2}(\omega^2+s_i)$ 一致有界。在 $\operatorname{Re}z\ge\delta>0$ 上，

$$
\left|\frac{\omega^2+s_{d+2}}{\omega^2+z^2}\right|
\le 1+\frac{|s_{d+2}-z^2|}{\delta^2}
$$

因为 $|z+i\omega||z-i\omega|\ge\delta^2$。故 $\mathcal C_a(z^2)$ 在右半平面局部一致有界，在每个上述闭半平面有与 $a$ 无关的多项式增长界。由正规族定理，每个子列可抽出局部一致收敛的子子列。极限在所有正整数处等于 $C_n$。将其与 [spectral.md 的延拓](spectral.md#延拓唯一性与球谐表达) 之差除以足够高次的 $(1+z)$ 后，在 $\operatorname{Re}z>1/2$ 为有界全纯函数，正整数零点违反非零有界函数的 Blaschke 条件。因此极限唯一，局部一致收敛也给出导数收敛，即 (10)。

这一论证允许调节中的高阶局域项及向无穷大频率逃逸的谱权，只要求它们在整数模中已有相容的总极限。若只能控制远离轴的光滑角源，应先对 $u$ 加同一个光滑轴截断使用此引理。把该结果认成未经轴截断的实际切口响应，仍需轴邻域的统一控制。
