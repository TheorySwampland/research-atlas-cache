# 对数剖面凸性、接触极限与角函数

**结论范围**　在 [双锥排序](dihedral.md) 的条件下，尺度积分后的排序差对切口的对数凸。由此得到一个由接触构型给出的 $F_{\rm MI}$ 下界。若另有下述圆角熵极限和三维角系数结论，可将窄缝斜率 $\kappa$ 从下方与 $C_T$ 比较。结合 [相切锥盘](tangent.md) 的额外输入，有
$$
\boxed{\displaystyle
\frac{2\pi^2}{3\mathrm e} C_T\le\kappa\le\frac{2\pi^2}3 C_T .
}
\tag{1}
$$
$\mathrm e$ 为自然对数的底。两种方向所用的输入不同。还没有由这些估计得到标量锐常数。以下 $F_{\rm MI}$ 与球面 $F$ 始终区分。

## 对数凸性

把双锥映到 [tangent.md](tangent.md) 的零平面。使用 $u=t+x,v=t-x$，横坐标 $y=\tan(\theta/2)$。对正连续剖面 $f$，定义
$$
\Phi(f)=I(A_U:E_V),\qquad U(y)=V(y)=(1+y^2)f(\theta).
$$
常数 $f$ 给 $\Phi(f)=J(1/f)$。等价地，[dihedral.md](dihedral.md) (4) 前的 $p,q$ 都为 $f$，在需要时作互为倒数的整体缩放，使外锥落在同一张坐标图内。令
$$
B(f)=\langle J(1/f)\rangle-\Phi(f),\qquad
\mathscr D(f)=\int_{\mathbb R} B(e^u f)\,du .
$$
$\langle\cdot\rangle$ 是归一化圆周平均。由 [capacity.md](capacity.md) (7) 得 $B\ge0$，$\mathscr D$ 是该文的 $\mathscr D_J$。暂允许 $+\infty$。

**命题**　若 $0\le\lambda\le1$，则
$$
\boxed{\displaystyle
\mathscr D(f^\lambda g^{1-\lambda})
\le\lambda\,\mathscr D(f)+(1-\lambda)\mathscr D(g).
}
\tag{2}
$$

先证 $\lambda$ 有理时的结论。取 $M=\|\log f-\log g\|_\infty$。对 $L>M$，以比例 $\lambda,1-\lambda$ 混合两族剖面 $e^u f$、$e^u g$，$u$ 在 $[-L,L]$ 均匀。用离散等间距网格实现此混合，按射线对全体剖面排序。角平均项之和保持不变，$\Phi$ 之和由联合超模性不减。因此全部 $B$ 之和不增。

写分位参数为 $(u+L)/(2L)$。当 $-L+M<u<L-M$，每个角度上的连续混合分布在对数坐标中由两个等长均匀区间给出。中央分位落在二者交叠处，精确为
$$
u+\lambda\log f+(1-\lambda)\log g.
$$
舍掉其余非负的排序差即可。离散到连续的证明只需包含单调性。每条射线上将离散样本与均匀测度耦合，所有对数分位误差至多为网格间距（用小区间中点及阶梯分位）。于是排序后的 $\Phi$ 可由同一连续分位剖面的正负常数对数平移夹住。中央部分的剖面只差整体尺度，故其 $\Phi$ 关于 $u$ 单调，至多有可数跳点。角平均项由 $J$ 连续得到收敛。这里可先取分段光滑剖面并使用共同的交并极限，或把有限连续切口按一致上下逼近延拓到所用积分。乘 $2L$ 后得
$$
\int_{-L+M}^{L-M} B(e^u f^\lambda g^{1-\lambda})\,du
\le\int_{-L}^{L}
[\lambda B(e^u f)+(1-\lambda)B(e^u g)]\,du .
$$
令 $L\to\infty$。对一般 $\lambda$，用有理逼近和相同的尺度夹逼，再由 Fatou 引理得到 (2)。证明不使用形变的二阶导数。

## 接触剖面

取 $\omega>0$，令
$$
P_\pm(\theta)=\cosh\omega\pm\sinh\omega\cos\theta,\qquad
\epsilon=\frac1{\sinh\omega},\qquad
f_\epsilon(\theta)=\sqrt{\sin^2\theta+\epsilon^2}.
$$
几何平均 $\sqrt{P_+ P_-}=\sinh\omega\, f_\epsilon$。两个 $P_\pm$ 都是倒数 Poisson 核，故由 (2) 和 [capacity.md](capacity.md) (8)，
$$
\mathscr D(f_\epsilon)\le
2F_{\rm MI}\log\frac{1+\cosh\omega}{2}.
\tag{3}
$$
这是对固定、严格分离的光滑切口的结论。

置 $L_\epsilon=\log(1/\epsilon)$。对于 $z>0$ 定义
$$
\Gamma(z)=\limsup_{\epsilon\downarrow0}
\frac{\Phi(f_\epsilon/z)}{2L_\epsilon}.
$$
函数非减，因而可测。两个端点来自 $y=0,\infty$。在远离两端的极限中，$U=V=2|y|/z$，剖面在整体时空伸缩下不变。对固定 $z$，
$$
\frac{\langle J(z/f_\epsilon)\rangle}{2L_\epsilon}\longrightarrow\kappa z .
$$
这是因为 $0\le\pi\kappa w-J(w)\le2F_{\rm MI}$，而 $\langle 1/f_\epsilon\rangle=(2/\pi)L_\epsilon+O(1)$。因此 $0\le\Gamma(z)\le\kappa z$。将 (3) 除以 $2L_\epsilon$，利用 $\omega=L_\epsilon+O(1)$ 和非负积分的 Fatou 引理，
$$
\boxed{\displaystyle
 F_{\rm MI}\ge\int_0^\infty [\kappa z-\Gamma(z)]\,\frac{dz}{z}.
}
\tag{4}
$$
这里不需要接触极限唯一。若对指定序列取极限上界，同一证明也适用。

## 双锥与接触剖面的增量比较

在 [tangent.md](tangent.md) (2) 的重叠移动不等式成立时，还得到
$$
\boxed{\displaystyle
\pi[\Gamma(z_2)-\Gamma(z_1)]\ge J(z_2)-J(z_1),
\quad 0<z_1<z_2 .
}
\tag{5}
$$
这里需要完整零平面切口的互信息凸性，未使用相切锥盘的应力导数。两端的单独方向凸性，加上跨端混合差非负，给出共同非负移动也满足该文 (2)。具体地，将每次双端增量分成两次单端增量，分别用同端与跨端比较，再相加。

证明取 $f=f_\epsilon$。以 $a=\cos\theta_0$，有全局上切剖面
$$
P_a(\theta)=\frac{1+\epsilon^2-a\cos\theta}{\sqrt{1+\epsilon^2-a^2}},
\qquad
P_a\ge f,\qquad P_a(\theta_0)=f(\theta_0).
$$
它来自 $\sqrt{1+\epsilon^2-u^2}$ 关于 $u$ 的凹性。记
$$
\rho_a^2=\frac{(1+\epsilon^2)^2-a^2}{1+\epsilon^2-a^2}.
$$
$P_a$ 可由交圆 Möbius 作用化为常数 $\rho_a$，新角测度为 $\rho_a\,d\theta/P_a(\theta)$。切口和其增量都乘上 $\rho_a/P_a(\theta)$。

令 $\mathcal L_U(h)=\Phi(U)-\Phi(U+h)$，这里 $U$ 表示紧化剖面，$h\ge0$。它对基准剖面 $U$ 非增，对 $h$ 次可加。对 $s>0$ 及固定的 $h$，
$$
\liminf_{\delta\downarrow0}
\frac{\mathcal L_{(s+\delta)P_a}(\delta h)}{\delta}
\ \ge\
\frac{J'_-(1/(s\rho_a))}{s^2}
\left\langle\frac h{P_a^2}\right\rangle.
\tag{6}
$$
把 $P_a$ 化为常数后，取增量的 $N$ 个等间距旋转。由次可加性，单个损失至少是对旋转和所取损失的 $1/N$。平均旋转剖面以一致误差 $o_N(1)$ 逼近平均值 $\rho_a^2\langle h/P_a^2\rangle$，故可用常数下逼近。固定 $N$ 先令 $\delta\downarrow0$，$J$ 的两个参数都从左逼近 $1/(s\rho_a)$，再令 $N\to\infty$，得到 (6)。

取朝向各角度 $\theta_i$ 的非负分解 $h_i$，$\sum_i h_i=f$。把 $sf$ 移到 $(s+\delta)f$ 的过程分成依次增加 $\delta h_i$。在每个小步，基准剖面不超过 $(s+\delta)P_{a_i}$，故该步损失至少是 (6) 中的损失。固定 $\epsilon$，$s\mapsto\Phi(sf)$ 凸、局部 Lipschitz。固定 $0<\beta<1$，只在核心角区 $|\sin\theta|\ge\epsilon^\beta$ 求和，再把分解的支撑缩小。此区 $1\le\rho_{a_i}\le 1+O(\epsilon^{2-2\beta})$，上界可统一记为 $\rho_{\max}$，边缘可用略宽的核心。因此几乎处处
$$
-\frac{d}{ds}\Phi(sf)
\ \ge\
\frac{J'_-(1/(s\rho_{\max}))}{s^2}
\left\langle\frac{\mathbf1_{\rm core}}{f}\right\rangle .
$$
先从 $s=1/z_2$ 积至 $1/z_1$。导数一项的积分为 $\rho_{\max}[J(z_2/\rho_{\max})-J(z_1/\rho_{\max})]$。核心平均为 $(2\beta/\pi)L_\epsilon+O(1)$。除 $2L_\epsilon$，令 $\epsilon\downarrow0$ 再令 $\beta\uparrow1$，得到 (5)。确切地，这先给出差的极限下界，再在趋近 $\Gamma(z_1)$ 的序列上用于 $z_2$。换用极限下界也成立。

于是 $\pi\Gamma(z)-J(z)$ 非负、单调且不超过 $2F_{\rm MI}$。若还有下面的角函数控制与 $a(2\arcsin(1/z))=\kappa z/2+o(1)$，则 $\kappa z-\Gamma(z)\to0$，从而
$$
\lim_{z\to\infty}[\pi\Gamma(z)-J(z)]=2F_{\rm MI}.
$$
这是从有限分离几何到两端接触几何的另一种正增量表示。

## 与平面角函数的联系

本节进一步使用如下熵输入。普通空间楔的对数系数为 $a(\varphi)$，真空熵含 $-a(\varphi)\log(L/\delta)$。取两条射线的一段，内外截端用按自身尺度缩放的固定形状圆滑闭合。假设截端仅改变有界项，允许截端在无时序面上圆滑变动。也就是说，扣除共同局域项后，该长楔熵中的对数项为 $-a(\varphi)\log(L_{\rm out}/L_{\rm in})$。两个相离的截端域若尺寸相对分离距离趋零，要求互信息有界。还需相应 SSA 差分、补区域纯性，以及单锥常数项与切口无关。这些圆角和代数识别输入列在这里，以免把非光滑形状的处方隐含在 (3) 中。

令 $0<p<p'<1$，取大常数 $c$ 使 $p\sqrt{1+1/c^2}<p'$。在每个零点的 $O(\epsilon)$ 邻域内，用正的圆滑剖面 $g_\epsilon$ 从上方盖住 $\max(|\sin\theta|,c\epsilon)$，其余处令 $g_\epsilon=|\sin\theta|$。可在尺度 $\epsilon$ 上用光滑的最大值逼近。于是 $p f_\epsilon\le p' g_\epsilon$。按包含，
$$
\Phi(p f_\epsilon)\ge\Phi(p'g_\epsilon).
$$
考虑后者的补区域 $B$，初始面为 [tangent.md](tangent.md) 的两光片。从 $y=O(\epsilon)$ 至 $y=O(1/\epsilon)$ 的正半轴，两边界为
$$
(t,x,y)=(p'y,\pm p'y,y).
$$
沿横向作速度 $p'$ 的 boost 后，两条射线在同一时间面，夹角为 $\varphi=2\arcsin p'$。负半轴有相反 boost 的同一构型。射线的长短尺度之比的对数均为 $2L_\epsilon+O(1)$。

用两个相交的截端长楔 $B_+,B_-$ 覆盖 $B$。具体地，在各自半圆令紧化剖面等于 $p'g_\epsilon$，在越过两端后 $O(\epsilon)$ 的角区内逐渐接到零。两端的过渡彼此分离，逐点较大者是原剖面，较小者只在两小帽上有支撑。可令各自接到零的边斜率在平面上为 $2$ 或 $-2$，对应两边界在同一光锥上相接。两边切向量之差可以是非零零向量。此种折点通常并非普通光滑帽。这里还要求这些折点在同一个类空逼近及局域减除下具有上述圆角极限，不从通常的光滑形变公式推断这项输入。用有交叠的覆盖，可以让人为增加的切口在 SSA 中相消。两个小帽在紧化图中收缩，它们自身的常数项有界，帽间互信息也有界。因而扣除局域项后
$$
S(B)\le S(B_+)+S(B_-)-S(B_+\cap B_-)
=-4L_\epsilon a(2\arcsin p')+O(1).
$$
两个外部零平面切口自己的常数项固定。由 $\Phi=S(A)+S(E)-S(B)$，除 $2L_\epsilon$ 后令 $p'\downarrow p$，得
$$
\boxed{\displaystyle 2a(2\arcsin p)\le\Gamma(1/p)\le\frac{\kappa}{p}.}
\tag{7}
$$
这个结论也适用于同一接触极限的下极限。

最后用 [Bueno–Witczak-Krempa 1511.04077 式 (II.2)–(II.3)](https://arxiv.org/pdf/1511.04077#page=4) 的角函数下界
$$
a(2\arcsin p)\ge\frac{\pi^2 C_T}{3}\log(1/p).
$$
在 (7) 中取 $p=\mathrm e^{-1}$ 即得 (1) 的左半。右半还要 [相切锥盘比较](tangent.md) 的额外条件。

## 未闭合的估计

(4) 给 $F_{\rm MI}$ 的方向正确，但为下界其积分，需要控制 $\Gamma$ 的上限低于 $\kappa z$ 的程度。(7) 的角信息给的是 $\Gamma$ 下限。即使知道 (1) 的两端常数，也没有由此得到这个缺损的锐下界。还需在同一全局理论中处理 $F-F_{\rm MI}$。
