# 接触积分和正测度分解

**结论**　沿用 [双锥排序](dihedral.md)、[接触剖面](contact.md) 前两节和 [Newton 势](potential.md) 的输入。令 $F_{\rm axis},F_{\rm bulk}$ 分别表示 [Newton 势 (8)](potential.md) 的负半轴项和轴外项。若 $\Gamma$ 取 [接触剖面 (4)](contact.md) 的上极限，则

$$
\boxed{\displaystyle
F_{\rm MI}
\ \ge\
\int_0^\infty [\kappa z-\Gamma(z)]\,\frac{dz}{z}
+\frac12 F_{\rm bulk}.
}
\tag{1}
$$

两项非负且各自有限。也即接触积分至多取到 $F_{\rm axis}+\frac12F_{\rm bulk}$。这个加强不需要相切锥盘的重叠移动凸性、圆角熵极限或对角形变核。下文用抽象函数检验系数 $1/2$ 在这组排序条件下的最优性。仍缺与 $C_T$ 的锐比较及球面全局匹配。

## 分别插值

在 [双锥排序 (4)](dihedral.md) 的坐标中用 $p=1/g-1,\ q=1-1/h$，记相应双端互信息为 $\mathcal I[p,q]$。对严格正连续剖面，可先按 [应力参照量 (7)](capacity.md) 中的共形作用 $p\mapsto c p,\ q\mapsto q/c$ 把 $q$ 放入 $0<q<1$ 的图。使用正光滑切口及有限排序产生的分段光滑切口的互信息不等式。若需连续延拓，则只用沿整体尺度的单调夹逼，跳点不影响下面的尺度积分。

定义

$$
\begin{aligned}
B(p,q)&=\left\langle J\big((pq)^{-1/2}\big)\right\rangle-\mathcal I[p,q],\\
\mathscr D_2(p,q)&=\int_{\mathbb R} B(e^v p,e^v q)\,dv .
\end{aligned}
\tag{2}
$$

角平均按 $d\theta/(2\pi)$。以下只对**同序**的剖面作 (2) 的积分，即 $p,q$ 都是某一相同连续函数的非减函数，并且剖面本身连续。特别地两者相同或一者为常数都可。对这样的剖面 $B(p,q)\ge0$。确实，在均匀旋转的有限族中同时对两端按射线排序，互信息之和由 [双锥排序 (2)](dihedral.md) 不减。同序性保证各角度上排序没有改变配对值的集合。等距角采样与连续均匀角可以在误差 $2\pi/N$ 内耦合，故每个排序切口的两个分量都可由各自的常数分位值加减统一连续模夹住。包含单调性与同心函数 $J$ 的连续性给出角平均上界。这也适用于有平台的剖面。

于是 $\mathscr D_2$ 暂取 $[0,\infty]$ 中的值。$\mathscr D_2(f,f)$ 正是 [接触剖面](contact.md) 的 $\mathscr D(f)$。由换元和上述共形作用，$\mathscr D_2$ 对两端各自的正常数倍都不变，并且

$$
B(e^v p,e^v q)=B(e^{2v}p,q)=B(p,e^{2v}q).
\tag{3}
$$

这里允许在一个有限排序族中统一选取额外的 $c$，保证整个族都落在所用的图内。

取 $\omega>0$，写 $P=P_\omega(\theta)=\cosh\omega-\sinh\omega\cos\theta$。置

$$
D_\omega(t,u)=\mathscr D_2(P^t,P^u),\qquad 0\le t,u\le1 .
$$

**引理**　$D_\omega(t,u)$ 对每一个变量分别凸。

固定 $u$，取 $t_1,t_2\in[0,1]$ 及有理的 $0<\lambda<1$。写 $t_*=\lambda t_1+(1-\lambda)t_2$，$M=|t_1-t_2|\omega/2$。对 $L>M$，按比例 $\lambda,1-\lambda$ 混合两族 $(e^{2v}P^{t_i},P^u)$，$v$ 在 $[-L,L]$ 均匀。先取等宽网格的中点，以整数重数实现该比例。

按第一端逐点排序，第二端不动。这样角平均项之和精确保留，互信息之和由单端超模性不减，故全部 $B$ 之和不增。每个输出剖面都是 $P$ 的非减函数，因为每个输入都是，且比较步只取最小、最大。于是**每个输出与固定的 $P^u$ 仍同序**，其 $B$ 都非负。故可舍去靠近两端的分位，无须估计这些被舍项的绝对值。

在固定角度上，对第一端取半对数。连续样本分布为两个长度 $2L$ 的均匀区间的混合，中心为 $a_i=(t_i/2)\log P$。若 $-L+M<v<L-M$，则 $v+\lambda a_1+(1-\lambda)a_2$ 落在两区间的交内。此点的分位参数为 $(v+L)/(2L)$。故中央分位的第一端剖面恰为 $e^{2v}P^{t_*}$。离散样本的半对数与连续样本可以在一个网格间距内耦合，各角度上排序分位的误差也不超过该间距。中央部分逐点按正负常数尺度移动夹逼互信息即可，其关于 $v$ 单调，至多有可数个跳点。固定 $L,\omega$ 时所有剖面有统一正上下界，角平均项连续且有界。取网格极限并乘上 $2L$，得到

$$
\int_{-L+M}^{L-M} B(e^{2v}P^{t_*},P^u)\,dv
\le \sum_{i=1}^2\lambda_i \int_{-L}^{L} B(e^{2v}P^{t_i},P^u)\,dv,
\quad(\lambda_1,\lambda_2)=(\lambda,1-\lambda).
$$

用非负单调收敛及 (3) 即得第一变量的凸性。由 $|\log P|\le\omega$，有理比例趋近任意比例时，左侧剖面被目标剖面的正负常数尺度移动夹住。除可数尺度外被积项收敛，可用 Fatou 引理。第二变量用 (3) 最后一种形式同理证明。这里没有要求两个不同比例的剖面乘积在双端无关排序下不变，保持角平均项的关键是只排序一端。

## 四个端点

记 $\ell(d)=\log[(1+\cosh d)/2]$，并用 [Newton 势 (9)](potential.md) 的 $H(d)$。有

$$
D_\omega(0,0)=0,\qquad
D_\omega(1,1)=2F_{\rm MI}\ell(\omega),\qquad
D_\omega(1,0)=D_\omega(0,1)=H(\omega).
\tag{4}
$$

第二项是 [应力参照量 (8)](capacity.md) 的精确积分。对于混合端点，$P,1$ 是一对长度均为一、相对双曲距离为 $\omega$ 的未来向量的光投影。因此令 $z=e^{-v}$，(2) 的互信息项为 $J(z,\omega)$，角平均项为 $\langle J(z/\sqrt P)\rangle=U(z,\omega)$。交换两投影给相同结果。由 [Newton 势 (9)](potential.md)，$0\le H(\omega)\le F_{\rm MI}\ell(\omega)$，故四角和所有插值点都有限。两次中点凸性给出

$$
\boxed{\displaystyle
\mathscr D(\sqrt{P_\omega})=D_\omega(1/2,1/2)
\le\frac{F_{\rm MI}\ell(\omega)+H(\omega)}2 .
}
\tag{5}
$$

为明确 [Newton 势的远端一致可积性](potential.md#远端的一致可积性) 在这里的用途，在 $v>0$ 上记

$$
d\sigma(v)=\int_{\mathbb R}
\frac{\sinh v}{\cosh^2 v}\,\mathcal B J(e^\tau,v)\,d\tau\,dv .
$$

在不光滑处按 [Newton 势 (8)](potential.md) 的正测度推前理解。其总质量是 $F_{\rm bulk}$。该文 (9) 即

$$
H(\omega)=F_{\rm MI}\ell(\omega)-
\int_0^\infty [\log\sinh\omega-\log\sinh v]_+\,d\sigma(v).
$$

右侧正部除以 $\omega$ 后，对每个固定 $v>0$ 趋于一。对 $\omega\ge1$，商至多 $1+[-\log\sinh v]_+$。这一支配函数可积，常数项用总质量，另一项用上式取 $\omega=1$ 及 $\sinh1>1$。故

$$
\lim_{\omega\to\infty} H(\omega)/\omega
=F_{\rm MI}-F_{\rm bulk}=F_{\rm axis}.
\tag{6}
$$

特别地，无须对极大相对 boost 的逐点接触系数另加一致可积性假设。

## 从单个零点到两个零点

令 $\epsilon=1/\sinh\omega$，$a=\coth\omega=\sqrt{1+\epsilon^2}$，$L_\epsilon=\log(1/\epsilon)$，并取

$$
f_\epsilon(\theta)=\sqrt{\sin^2\theta+\epsilon^2},\qquad
g_\epsilon(\theta)=\sqrt{(a+1)(a-|\cos\theta|)}.
$$

$g_\epsilon$ 是 $\sqrt{P_\omega(\theta)}$ 与 $\sqrt{P_\omega(\theta+\pi)}$ 的较小者乘常数。由 [应力参照量 (7)](capacity.md) 的次模性、非负性、旋转和尺度不变性，

$$
\mathscr D(g_\epsilon)\le 2\mathscr D(\sqrt{P_\omega})
\le F_{\rm MI}\ell(\omega)+H(\omega).
\tag{7}
$$

此处舍去的逐点较大者也有非负排序差。对每个有限 $\omega$，两个剖面严格正，较小者只有普通的分段光滑折点。

另一方面，$g_\epsilon\ge f_\epsilon$ 且

$$
0\le\frac1{f_\epsilon}-\frac1{g_\epsilon}
=\frac1{f_\epsilon}
\left(1-\sqrt{\frac{a+|\cos\theta|}{a+1}}\right)
\le\frac{1-|\cos\theta|}{f_\epsilon}\le1 .
$$

故二者倒数的角平均均为 $(2/\pi)L_\epsilon+O(1)$。由 $0\le\pi\kappa x-J(x)\le2F_{\rm MI}$，对每个 $z>0$ 有

$$
\lim_{\epsilon\downarrow0}\frac{\langle J(z/g_\epsilon)\rangle}{2L_\epsilon}=\kappa z .
$$

包含单调性给 $\mathcal I[g_\epsilon/z,g_\epsilon/z]\le\mathcal I[f_\epsilon/z,f_\epsilon/z]$。因此以原来的 $\Gamma(z)=\limsup_{\epsilon\downarrow0}\mathcal I[f_\epsilon/z,f_\epsilon/z]/(2L_\epsilon)$ 有

$$
0\le\kappa z-\Gamma(z)
\le\liminf_{\epsilon\downarrow0}\frac{B(g_\epsilon/z,g_\epsilon/z)}{2L_\epsilon}.
$$

为免端点交换疑义，沿任意 $\epsilon_n\downarrow0$ 且 $L_{\epsilon_n}>0$ 的序列使用 Fatou 引理。取 (7)、(6) 和 $L_\epsilon/\omega\to1,\ \ell(\omega)/\omega\to1$，即得

$$
\int_0^\infty(\kappa z-\Gamma(z))\,\frac{dz}{z}
\le\liminf_n\frac{\mathscr D(g_{\epsilon_n})}{2L_{\epsilon_n}}
\le\frac{F_{\rm MI}+F_{\rm axis}}{2}
=F_{\rm MI}-\frac{F_{\rm bulk}}{2}.
$$

所有积分非负，右端有限。这证明 (1)，也同时控制了接触积分在零与无穷两个尺度端的收敛。对任意指定序列的上极限，同一论证成立。

## 系数检验

[双锥排序 (7)](dihedral.md) 的抽象函数族恰好使 (1) 取等。因此仅用这里的排序、球族共形条件与端点，不能增大 (1) 中 $F_{\rm bulk}$ 的系数。该检验不涉及真实 CFT 的存在。

沿用该族的常数 $A,\lambda>0$，$J(z)=A(\sqrt{1+2\lambda z^2}-1)$，$2F_{\rm MI}=A$，$\pi\kappa=A\sqrt{2\lambda}$。固定一端时，[该族的定义式](dihedral.md#双锥条件本身的限制) 对另一端各角度的依赖是局部积分，单端排序恒取等，故 $H=0$，$F_{\rm axis}=0$。以下直接计算接触积分，独立核查因子 $1/2$。

置 $x=\sqrt{2\lambda}\,z$，$y=\tan(\theta/2)$。此时 $d\theta/(2\pi)=dy/[\pi(1+y^2)]$，$1-\cos(\theta-\theta')=2(y-y')^2/[(1+y^2)(1+y'^2)]$。再令 $y=\eta e^t,\ \eta=\pm1$，$k_\epsilon(t)=(1+\epsilon^2\cosh^2t)^{1/2}$，则 $(1+y^2)f_\epsilon(\theta)=2|y|k_\epsilon(t)$。对两端符号求和得到

$$
\frac{\mathcal I_\lambda[f_\epsilon/z,f_\epsilon/z]}{A}
=\frac1{2\pi^2}\sum_{\pm}
\int_{\mathbb R^2}
\frac{\log\left(1+x^2 W_\pm(h)/(2k_\epsilon(t)k_\epsilon(t-h))\right)}{W_\pm(h)}
\,dt\,dh,\qquad W_\pm(h)=\cosh h\pm1 .
$$

令 $t=L_\epsilon v$。对几乎处处的 $(v,h)$，$(k_\epsilon(t)k_\epsilon(t-h))^{-1}$ 趋于 $\mathbf1_{|v|<1}$。当 $L_\epsilon\ge1$，有 $k_\epsilon(t)^{-1}\le 2\exp[-(|v|-1)_+]$。在 $|h|\le1$ 用 $\log(1+s)\le s$，在其余范围用 $\log(1+s)\le2\sqrt s$，后者使 $h$ 尾部按 $W_\pm^{-1/2}$ 可积。支配收敛给出真正的极限。除以 $2L_\epsilon$ 后对 $v$ 积分，再令 $r=h/2$，有

$$
\frac{\Gamma(z)}A=\frac1{2\pi^2}\int_{\mathbb R}
\left[\frac{\log(1+x^2\sinh^2 r)}{\sinh^2 r}
+\frac{\log(1+x^2\cosh^2 r)}{\cosh^2 r}\right]dr .
$$

用 $\int_0^\infty\log(1+x^2s^2)\,ds/s^2=\pi x$，并分别换元 $s=\sinh r,\cosh r$（取正半轴），得

$$
\frac{\kappa z-\Gamma(z)}A
=\frac1{\pi^2}\int_0^\infty\log(1+x^2s^2)\,k(s)\,\frac{ds}{s^2},\qquad
k(s)=1-\frac1{\sqrt{1+s^2}}-\frac{\mathbf1_{s>1}}{\sqrt{s^2-1}} .
$$

末项只在 $s>1$ 定义后以零延拓。对 $0<p<1$，$M(p)=\int_0^\infty s^{p-2}k(s)ds$ 绝对收敛。对前两项合起来分部积分，末项令 $s=1/\cos\theta$，再用 Euler Gamma 函数 $\Gamma_{\rm E}$ 的反射公式，得到

$$
\begin{aligned}
M(p)
&=\frac{\Gamma_{\rm E}((1+p)/2)\Gamma_{\rm E}(1-p/2)}{(1-p)\sqrt\pi}
-\frac{\sqrt\pi\Gamma_{\rm E}(1-p/2)}{2\Gamma_{\rm E}((3-p)/2)}\\
&=\frac{\sqrt\pi\Gamma_{\rm E}(1-p/2)}{2\Gamma_{\rm E}((3-p)/2)}
\left(\sec\frac{\pi p}2-1\right).
\end{aligned}
$$

由绝对收敛作 Mellin 积分交换，内积分为 $\int_0^\infty t^{-p-1}\log(1+t^2)dt=\pi/[p\sin(\pi p/2)]$，所以

$$
\int_0^\infty x^{-p}\frac{\kappa z-\Gamma(z)}A\,\frac{dx}{x}
=\frac{M(p)}{\pi p\sin(\pi p/2)}\longrightarrow\frac14
\qquad(p\downarrow0).
$$

极限在 $0<x<1$ 取 $0<p<1/2$，可由 $0\le(\kappa z-\Gamma(z))/A\le x/\pi$ 支配，在 $x\ge1$ 可用单调收敛。故接触积分为 $A/4=F_{\rm MI}/2$，与 $F_{\rm bulk}=F_{\rm MI}$ 合起来正好在 (1) 取等。

## 距离原题的缺口

若将完整理论的球面常数记作 $F$，则本判据可用的充分条件为

$$
(F-F_{\rm MI})+\int_0^\infty(\kappa z-\Gamma(z))\,\frac{dz}{z}
+\frac12 F_{\rm bulk}\ \ge\ k_s C_T .
$$

它保留了全局匹配项。单靠现有正性还没有给出上述左端与平移归一化应力系数的锐比较。
