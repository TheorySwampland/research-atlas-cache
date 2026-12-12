# 非线性二导数算符的增长截断极限

**定理。** 对下述明确量子化的锥模型，在所有保留的自由度上取最低谱，并让球谐截止随荷增长，得到

$$
\inf\sigma(\widehat H_{q,L})-\mu q-Z_L\longrightarrow C>0,\qquad
Z_L=\sum_{\ell=0}^L\big[4(\ell+1/2)^2-t/2\big].
\tag{1}
$$

其中 $t=1-\delta$，$C$ 是[高斯有限项](fluctuation.md)。充分的截止条件为 $L\to\infty$ 且 $(L+1)^9\log(2L+2)/q\to0$。证明对全部保留的振子同时估计，容许离开小涨落区域，并非先逐模取极限再交换无穷和。

**范围。** 以下取固定 $X$ 支、坐标图内的玻色非线性哈密顿量，指定正则坐标的度量和排序。它是一个独立的算符问题。$Z_L$ 指定了所比的局域减法。它和完整 CFT 的匹配、图外自由度、旋量及重模的耦合还需其他论证。即使 (1) 成立也未构造单个以 $q$ 为荷的局域 CFT。

## 算符定义

沿用[度量](cone.md)。取一组标准实正交球谐，$V_L$ 是 $\ell\le L$ 的实张成空间，$V_L'$ 去掉常值，$M=L+1$。设

$$
\rho,x\in V_L,\qquad p,y\in V_L',\qquad
r=r_0+\rho,\quad u=\frac{x}{r_0\sqrt A},\quad
p=r_0\sqrt A\,\psi_{\rm osc},\quad y=r_0\sqrt B\,\varphi_{\rm osc},
\qquad 4\pi r_0^2=\frac{q}{A\mu}.
$$

取 $r>0, |u|<1$ 处处成立的开域 $\mathcal U$。$\psi_{\rm osc},\varphi_{\rm osc}$ 为去掉全局相位后的实角函数。两个总动量分别为 $q,0$。$P_z(\Omega)=\sum_a Y_a(\Omega)(-i\partial_{z_a})$ 是与 $z=\rho,x,p,y$ 的系数共轭的动量，按相应的模集求和。

在 $L^2(\mathcal U)$ 中用系数 Lebesgue 测度。首先在 $C_c^\infty(\mathcal U)$ 上定义下列二次型，取 Friedrichs 闭包。下式中的系数乘动量平方一律表示先施加动量再按系数对模方加权。写 $v=\rho/r_0$，$D_0=(1+v)^{-2}$，

$$
\begin{aligned}
\widehat H_{q,L}
={}&\frac12\int_{S^2}\left[
 P_\rho^2+D_0(1-u^2)P_x^2
 +\frac{D_0}{1-u^2}
 \left(P_p+r_0/2-2xP_y/r_0\right)^2
 +D_0 P_y^2
\right]d\Omega\\
&+\frac12 G+\frac18\int r^2 d\Omega,\\
G={}&\int_{S^2}\left[
 |\nabla\rho|^2+(1+v)^2\left\{
 \frac{|\nabla x|^2}{1-u^2}+(1-u^2)|\nabla p|^2+
 |\nabla y+\sqrt{B/A}\,u\nabla p|^2
 \right\}\right]d\Omega .
\end{aligned}
\tag{2}
$$

这是先把连续正则哈密顿量用坐标与动量密度表示、再作相同球谐截断的定义。由 $P_\psi=r_0\sqrt A (P_p+r_0/2)$ 和 $P_\varphi=r_0\sqrt B P_y$，有 $(P_\psi-uP_\varphi)/(r_0\sqrt A)=P_p+r_0/2-2xP_y/r_0$。动量的常数由总荷及 $\mu\sqrt A=1/2$ 固定。二次型为有限个光滑一阶算子平方及非负势组成，形式伴随在测试域上定义，因而可闭。

## 远离平衡处的下界

令 $R=\int r^2$，$I$ 为[有效惯量](cone.md)在 $T=0$ 时的值。对每个构型及测试波函数值，角动量密度的两个积分是 $q$ 乘波函数和零。以正交化的 Killing 场对这两个复数动量密度作 Cauchy，式 (2) 的角动能至少为 $q^2/(2I)$ 乘波函数模方。故

$$
\widehat H_{q,L}-\mu q\ \ge\ U_q
=\frac{(q-\mu I)^2}{2I}+\frac{A(R+4G)-I}{8A}.
$$

写 $d^2=\|\rho\|_{H^1}^2+\|x\|_{H^1}^2$，采用 $L^2$ 范数平方与梯度范数平方之和。存在独立于 $q,L$ 的 $c>0$ 使

$$
U_q\ge c\left(G+\min\{d^2,q/\log(2M)\}\right).
\tag{3}
$$

为证此式，由[经典式 (6)–(7)](cone.md) 控制 $G$ 和 $R\bar u^2$，故 $\int r^2u^2\le C_1 U_q$。又由 (4) 的惯量公式有 $|I-AR|\le C_2 U_q$。记 $R_0=4\pi r_0^2$。第一项给 $(\sqrt I-\sqrt{A R_0})^2\le2U_q/\mu^2$，于是 $(\sqrt R-\sqrt{R_0})^2\le C_3 U_q$。常值与去均值的正交分解、$r\ge0$ 及 Poincaré 界给 $\int(r-r_0)^2\le C_4U_q$。具体地，$\sqrt R-\sqrt{4\pi}\,\overline r$ 的平方不大于 $\int(r-\overline r)^2$。最后 $r_0|u|\le r|u|+|r-r_0|$ 控制 $\|x\|_2$。

为控制 $x$ 的导数，用球谐加法公式和 Cauchy 得

$$
\|z\|_\infty^2\le
\left(\sum_{\ell=0}^L\frac{2\ell+1}{4\pi(1+\ell(\ell+1))}\right)\|z\|_{H^1}^2
\le C_5\log(2M)\|z\|_{H^1}^2 .
$$

若 $U_q\le c_0 q/\log(2M)$，取固定 $c_0$ 足够小，则对 $\rho$ 应用此界给出 $r\ge r_0/2$。此时 $G$ 控制 $\|\nabla x\|_2^2$。否则 $U_q$ 已大于所需截断值的常数倍。合并即得 (3)。

## 小管内的算符比较

令

$$
H_2=\frac12\int\left[P_\rho^2+P_x^2+(P_p-\rho)^2+(P_y-x)^2
-tx^2+\sum_{z=\rho,x,p,y}|\nabla z|^2\right]d\Omega .
\tag{4}
$$

它在全系数空间上定义。两个相位没有零模动量。其中常值 $\rho,x$ 振子的势能系数分别为 $1,\delta$。非零模上 $\lambda\ge2$，故 (4) 以统一正系数从下控制全部动量平方、坐标平方及梯度平方。这可直接由 $(P_y-x)^2+(\lambda-t)x^2$ 控制 $P_y^2+\lambda x^2$，另一个块相同。$P_y$ 与 $x$ 对易。

用上面的对数界。取 $d\le 2b$，$\epsilon=b\sqrt{\log(2M)/q}$ 足够小，则 $|u|+|v|\le C_5\epsilon$，且

$$
(1-C_6\epsilon)H_2\ \le\ \widehat H_{q,L}-\mu q
\ \le\ (1+C_6\epsilon)H_2 .
\tag{5}
$$

这是对支撑在小管内波函数的型比较。为见所有大常数都已消失，把 $D_0/(1-u^2)=1-2v+3v^2+u^2+O(\epsilon(v^2+u^2))$。动量无关部分减去 $\mu q$ 后恰为 $\frac12(\rho^2+\delta x^2)$ 的积分加 $O(\epsilon)d^2$。动量一次项中 $r_0\int P_p/2$ 为零，余下 $-\rho P_p-xP_y$，误差由 $C\epsilon$ 乘坐标平方和动量平方控制。动量二次及空间梯度部分的系数误差均为 $O(\epsilon)$。由 (4) 的一致强制性合并即得 (5)。

## 局域化

令 $a_* = M^9\log(2M)/q\to0$，取 $b=M^{3/2}a_*^{-1/4}$。则

$$
b^2/M^3=a_*^{-1/2}\to\infty,\qquad
\epsilon M^3=a_*^{1/4}\to0,\qquad
M^2/b^2\to0.
$$

取光滑分割 $\chi_{\rm in}^2+\chi_{\rm out}^2=1$，只依赖 $d/b$，在 $d\le b$ 时 $\chi_{\rm in}=1$，$d\ge2b$ 时 $\chi_{\rm in}=0$。IMS 二次型恒等式的误差为 $O(M^2/b^2)$。确实角动量不作用于该分割，径向与 $x$ 动量的系数在分割的梯度支撑上一致有界，球谐正交性把平方误差化为系数空间梯度平方。由 $1+\ell(\ell+1)\le M^2$，系数空间中 $d$ 的 Lipschitz 常数至多为 $M$。

记 $e_L=\inf\sigma(H_2)$。用 (3)、(5) 得

$$
\inf\sigma(\widehat H_{q,L})-\mu q
\ \ge\ \min((1-C_6\epsilon)e_L,c b^2)-O(M^2/b^2).
\tag{6}
$$

此处用了 $b^2\ll q/\log(2M)$。[二次频率](fluctuation.md) 给出 $e_L=O(M^3)$。由 $b$ 的选择，右边为 $e_L-o(1)$。

对上界可将 (4) 的归一基态 $\Psi_2$ 乘 $\chi_{\rm in}$。由强制性，外区概率为 $O(e_L/b^2)=o(1)$。基态方程给

$$
\frac{\langle\chi_{\rm in}\Psi_2,H_2\chi_{\rm in}\Psi_2\rangle}
{\|\chi_{\rm in}\Psi_2\|^2}
=e_L+O(M^2/b^2) .
$$

用二次型乘法分部积分即得该式，一阶磁项在实部相消。截断态在小管内，可再作相位系数方向的紧支撑逼近。由 (5) 得到与 (6) 一致的上界 $e_L+o(1)$。最后

$$
e_L-Z_L=\sum_{\ell=0}^L R_\ell\longrightarrow C,
$$

且余尾的绝对值至多 $t^2/(6M)$。这就证明了式 (1) 在 $M^9\log(2M)/q\to0$ 下成立。

## 扰动和切向费米子

同一论证的局部版本允许加入一个有限维辅助空间。假定小管内的比较型为

$$
H_2+H_{\rm sp},\qquad H_{\rm sp}\ge0,\quad\inf\sigma(H_{\rm sp})=0 ,
$$

误差在型意义下不超过 $\eta_q(1+H_2)+o(1)$，$\eta_q M^3\to0$。再假定分割误差为 $o(1)$，外区减去 $\mu q$ 后有下界 $c b^2-O(M^3)$。则 (1) 仍成立。下界直接把 (5) 的误差系数增加 $\eta_q$，上界用基态张量积。

这里给出在**小管内**怎样检查这类误差。例如截断四个实切向旋量，保留 $1\le n\le M$ 的球面 Dirac 本征模。取随两角平移不变的正交标架，用固定点联络的两个转速 $1/2$ 定义 $H_{\rm sp}$，减去对应自由真空能。各频率均为正。对有限 CAR 场 $\chi(\Omega)$，单点算符范数为 $O(M)$，因为归一球旋量的点值平方和由旋转不变性为总模数除以球面积。故双线性和四次项的单点范数分别为 $O(M^2)$ 和 $O(M^4)$。

在 $|v|,|u|\le C\epsilon$ 中，单位径向和角向标架的联络系数对归一涨落坐标为 $O(q^{-1/2})$，对背景角速度的耦合与平衡值之差为 $O(\epsilon)$。可从 $dr,r\sqrt A\,d\theta,r\sqrt A\,\sin\theta\,d\psi,r\sqrt B(d\varphi+u\,d\psi)$ 直接得到。曲率在正交标架中为 $O(q^{-1})$。以标准二导数结构，即动量的联络移位、空间 Dirac 联络和曲率四次项计，有以下型界。

* 背景动量为 $O(\sqrt q)$，与联络移位的乘积给已列入 $H_{\rm sp}$ 的转速，余项为 $O(\epsilon M^2)$。
* 与波动动量的交叉项及空间联络的期望绝对值至多为 $C M^2 q^{-1/2}(1+\langle H_2\rangle)^{1/2}$。把一阶导数放在波函数一侧，用 Cauchy 及 (4) 的强制性即可。对称排序取实部。
* 移位平方以及曲率四次项至多为 $C M^4/q$。

第二项可以用 $\alpha_q(1+\langle H_2\rangle)+C M^4/(q\alpha_q)$ 控制，取 $\alpha_q=\sqrt{M/q}$ 即有 $\alpha_q M^3=M^4/(q\alpha_q)=\sqrt{M^7/q}\to0$。所以这些局部耦合不会移动常数。这个估计并未在锥尖使用 $1/r$ 的小量展开。若外区也有上述独立下界，才可用该扰动推论。原始式 (2) 的无条件结论只涉及写明的玻色算符。

## 匹配目标

令 $M=L+1$，则
$$
Z_L=\frac43 M^3-\left(\frac13+\frac t2\right)M .
$$

这个多项式没有常数。选取它由[半整数减法](fluctuation.md)规定。截断算符问题表明，在适当慢的联合极限中，低模内部的非线性及离开平衡管的局部化误差都可严格处理。它不意味着任意紫外正则化的物理 Hamiltonian 恰好减去这个多项式。尤其不能在每个固定的有限 $L$ 直接把 (2) 当作原题亲本的变分下界。

对严格反例而言，一个可用的匹配输入是，在选定的增长截止下，把 $F=0$ 低能态等距映到上述管内模型与一个正能量辅助空间，管外得到足够的独立下界，且软模型下界只损失 $o(1)$ 或一个小于 $C$ 的常数。要建立这种输入，需要物理理论到该量子化之间的估计，特别是对近锥尖、高空间频率和未保留重模的控制。
