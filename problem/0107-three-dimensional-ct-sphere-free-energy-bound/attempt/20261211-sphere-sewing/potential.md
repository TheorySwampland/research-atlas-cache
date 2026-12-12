# 两球互信息与三维 Newton 势

**结论**　在 [双锥排序](dihedral.md) 的互信息、锥 Markov、SSA、共形与同心两端输入下，两球互信息离局域窄缝项的差是三维空间上一个正测度的 Newton 势。势在原点的值恰为 $2F_{\rm MI}$。测度分为负半轴上的接触部分和其余的混合条件互信息部分，二者均非负。不另设倾斜两球的窄缝常数，不预设大相对 boost 的极限存在。下文在非光滑处按分布读微分算子。该表示的物理输入及与题面的距离见末节。

## 两球运动学

用 [dihedral.md](dihedral.md) (4) 的未来向量 $P,Q$，时间分量取正号内积。记
$$
z=(P^2Q^2)^{-1/4},\quad
a=\cosh d=\frac{P\cdot Q}{\sqrt{P^2 Q^2}},\quad b=\sinh d,\quad
\alpha=\log z+d/2,\quad\beta=\log z-d/2.
$$
允许交换 $\alpha,\beta$。记互信息为 $V(\alpha,\beta)=J(z,d)$，同心值为 $J(z)=J(z,0)$。当 $P,Q$ 的空间分量共线时，$e^{2\alpha},e^{2\beta}$ 分别为 $(P^- Q^+)^{-1},(P^+ Q^-)^{-1}$，次序可换。

### 凸性和增长

$V$ 在两个变量上分别单调非减且各自凸。单调性只需缩小一个正光分量。固定 $\beta$，分别用第一端和第二端的正光分量作乘性缩小，使 $\alpha$ 各增加 $h>0$，其区域都增大。双端混合差非负，给出
$$
V(\alpha+2h,\beta)-2V(\alpha+h,\beta)+V(\alpha,\beta)\ge0.
$$
另一端同理。由球的包含夹逼，紧集上有界，故各自凸且联合局部 Lipschitz。这里任何有限矩形都可选足够小的 $Q$ 的整体尺度，以避免外锥坐标图的限制。

单端排序给出
$$
0\le J(z,d)\le U(z,d):=
\left\langle J\left(\frac z{\sqrt{a-b\cos\theta}}\right)\right\rangle
\le J_{\rm loc}(z,d):=\pi\kappa z
\left\langle(a-b\cos\theta)^{-1/2}\right\rangle ,
\tag{1}
$$
其中角平均已归一。只在最后一步用了同心凸性和窄缝斜率。$J_{\rm loc}$ 的名称表示它等于将局域线性窄缝项代入单端角平均。式 (1) 在有限分离处是精确不等式。

### 椭圆算子

记 $D=\partial_{\log z}$。用 [dihedral.md](dihedral.md) 的跨端混合差得到
$$
\mathcal B J=
\left(\frac a4D^2+bD\partial_d+a\partial_d^2+\frac1b\partial_d\right)J\ge0 .
\tag{2}
$$
如果只取局部 Lipschitz 的球族，原文的 Fejér 核非负分离证明仍可先在 $(P,Q)$ 上按分布取极限。对 $d>0$，到两个不变量的映射局部为满秩下沉，链式法则可以在该局部坐标中用平滑逼近验证，故 (2) 是分布不等式。暂不需要在 $d=0$ 除以 $b$。

## 欧氏坐标

引入辅助的 $\mathbb R^3$，极径 $R$、极角 $\vartheta$，第三轴为极轴。定义
$$
\boxed{\displaystyle
 R=\frac{a^2}{z^4},\qquad \tan\frac{\vartheta}{2}=b .
}
\tag{3}
$$
函数对方位角不变。正半轴是同心族。$d\to\infty$ 对应负半轴方向。取 $u=\log z-\tfrac12\log a$，$w=\log b$，有
$$
\frac{b^2}{a^3}\mathcal B
=\partial_w^2+\frac{\sin^2\vartheta}{16}(\partial_u^2-4\partial_u).
$$
这是由 $D=\partial_u$、$\partial_d=(a/b)\partial_w-(b/2a)\partial_u$ 代入得到的。再用 $R=e^{-4u}$、$\partial_w=\sin\vartheta\,\partial_\vartheta$，
$$
\boxed{\displaystyle \mathcal B=\frac{4 R^2}{a}\Delta_{\mathbb R^3}.}
\tag{4}
$$
因此 $J$ 离开两条轴时次调和。在正半轴的每个紧内段，$J$ 局部 Lipschitz，故没有额外的负线源。具体地，在弱梯度公式中用半径 $\epsilon$ 的轴管截断，截断梯度为 $O(1/\epsilon)$，管体积为 $O(\epsilon^2)$，误差趋零。

### 线性窄缝项

写 $\mathbf X$ 为欧氏坐标，$e_3$ 为轴向单位矢量。有
$$
J_{\rm loc}(\mathbf X)
=\frac{\kappa}{\sqrt2}\int_0^\infty
 \frac{s^{-1/4}}{|\mathbf X+s e_3|}\,ds .
\tag{5}
$$
验证时令 $v=s/(R+s)$，$\xi=\sin(\vartheta/2)=b/a$。右端成为
$$
\frac{\kappa R^{-1/4}}{\sqrt2}\int_0^1
v^{-1/4}(1-v)^{-3/4}(1-4\xi^2 v(1-v))^{-1/2}\,dv .
$$
除以 $\pi\kappa R^{-1/4}$ 后，$\xi^{2n}$ 的系数为 $(1/4)_n(3/4)_n/(n!)^2$，与 (1) 中 $(1-\xi\cos\theta)^{-1/2}$ 的角平均相同。$\kappa=0$ 时两边均为零。故 $J_{\rm loc}$ 离开负半轴是调和的。

## 正测度表示

定义 $\Psi=J_{\rm loc}-J$。由 (1)、(4)、(5)，$\Psi$ 在
$\mathbb R^3\setminus\{-s e_3:s\ge0\}$ 上是非负超调和函数。下式成立，
$$
\boxed{\displaystyle
 \Psi(\mathbf X)=\int_{\mathbb R^3}\frac{d\mu(\mathbf Y)}{|\mathbf X-\mathbf Y|},
 \qquad d\mu=-\frac1{4\pi}\Delta\Psi\ge0,\qquad
 2F_{\rm MI}=\int_{\mathbb R^3}\frac{d\mu(\mathbf Y)}{|\mathbf Y|}.
}
\tag{6}
$$

给出延拓与归一化细节。

* **轴的延拓。** 在删去的半轴上取邻域下极限。对有界球中的调和比较，给 $\Psi$ 加上 $\eta\log(C/\varrho)$，$\varrho$ 是到整条轴的距离，$C$ 大于该球内的最大距离。此项在离轴处调和，在趋于轴时一致发散。由 $\Psi\ge0$ 可先删去细轴管做比较，取管半径至零再令 $\eta\downarrow0$。这证明延拓仍超调和，包括原点。函数局部可积也直接由 (5) 的控制得到。
* **没有加法常数。** 在越来越大的同心球上用零边界的正 Green 核取得 Riesz 分解的势部分。由调和比较，它不超过非负超调和函数本身，球增大时单调趋于 (6) 中的全空间积分。剩下的差在分布意义下调和、非负，因而是常数。正轴 $R\to\infty$ 时 $0\le\Psi\le\pi\kappa R^{-1/4}\to0$，常数为零。此论证也可以从球内的 Green 公式开始，先作正平滑再取超调和代表。
* **原点。** 在正半轴趋于原点，由同心窄缝展开得 $\Psi\to2F_{\rm MI}$，从而延拓值 $\Psi(0)\le2F_{\rm MI}$。任意固定的 $\vartheta<\pi$ 上，(1) 给
  $$
  \Psi\ge J_{\rm loc}-U=
  \left\langle\pi\kappa q-J(q)\right\rangle,\qquad
  q=\frac z{\sqrt{a-b\cos\theta}}.
  $$
  当 $R\downarrow0$，右边趋于 $2F_{\rm MI}$。用 $\Psi(0)$ 支配小球面的平均，再用 Fatou 引理得到反向不等式。特别地，$\mu$ 在原点没有原子。这一步不要求所有倾斜构型的窄缝余项一致趋零。

## 极大相对 boost 的边界量

固定 $\beta$，由单变量凸性存在
$$
K(\beta)=\lim_{\alpha\to+\infty}\frac{V(\alpha,\beta)}{\alpha}.
$$
事实上令 $d=\alpha-\beta$，(1) 中角平均的核此时含
$$
\frac z{\sqrt{a-b\cos\theta}}
=\frac{e^\beta}{\sqrt{\sin^2(\theta/2)+e^{-2d}\cos^2(\theta/2)}} .
$$
其角平均为 $e^\beta[(2/\pi)d+O(1)]$。可在 $0$ 与 $2\pi$ 两端各减去 $\big[(\theta/2)^2+e^{-2d}\big]^{-1/2}$ 的相应局部项验证。故
$$
0\le K(\beta)\le2\kappa e^\beta .
$$
$K$ 非减且凸。由于 $V(\alpha,\cdot)/\alpha$ 在大正 $\alpha$ 时是一族局部一致有界的凸函数，该极限在每个紧 $\beta$ 区间上一致。这里的 $K$ 与 [contact.md](contact.md) 的 $\Gamma$ 采用不同的接触几何。$K$ 只涉及圆形切口。

当 $\mathbf X$ 靠近轴上 $-s e_3$，$s>0$ 固定时，$\varrho=R\sin\vartheta$，$d=\log(1/\varrho)+O(1)$，$\beta=-\tfrac14\log(4s)+o(1)$。这些估计在轴的每个紧内段上一致。因此
$$
\lim_{\varrho\downarrow0}
 \frac{\Psi(\varrho,-s)}{\log(1/\varrho)}
=\sqrt2\,\kappa s^{-1/4}-K\!\left(-\tfrac14\log(4s)\right)
=:m(s).
\tag{7}
$$

### 轴上的测度

在 (6) 中将 $\Psi$ 对 $s$ 的紧支撑光滑测试函数积分，再在 $\epsilon<\varrho<2\epsilon$ 的横向环带上作归一化面积平均，最后除以 $\log(1/\epsilon)$。由 (7) 得到 $m(s)ds$。另一方面，Newton 核的这一平均极限作为 $s$ 的分布，若源点在轴外则为零，若源点在 $-s_0 e_3$ 则为 $2\delta_{s_0}$。后者由 $\int_{-1}^1 (t^2+\varrho^2)^{-1/2}dt=2\log(1/\varrho)+O(1)$ 得出。

积分交换可用下述支配。对有界源点，先沿轴积分后至多出现常数乘 $1+\log_+(1/|X_\perp-Y_\perp|)$。环带平均该量至多为 $O(1+\log(1/\epsilon))$，由平面缩放和对数局部可积性得出。远源点在取商前就由 $C/|\mathbf Y|$ 控制，(6) 已给出可积性。故轴上测度恰为 $m(s)ds/2$，没有遗漏奇异线测度。

## 两部分的球面公式

对 (6) 分解轴上和轴外贡献，得到
$$
\boxed{\displaystyle
F_{\rm MI}=
\int_{\mathbb R}\big(2\kappa e^\beta-K(\beta)\big)\,d\beta
+\int_0^\infty\int_{\mathbb R}
\frac{\sinh d}{\cosh^2 d}\,\mathcal B J(e^\tau,d)\,d\tau\,dd .
}
\tag{8}
$$
第二项在不光滑时表示正分布的加权积分。轴上换元是 $s=e^{-4\beta}/4$。轴外由 (4) 得 $d\mu=a\mathcal B J\,d^3\mathbf X/(16\pi R^2)$，再用 $|dR|/R=4\,|d\tau|$（固定 $d$）和 $d\vartheta/dd=2/a$。两个非负项分别有限。$\mathcal B$ 是跨端混合差的正投影，(8) 没有用具体的跨端熵 Hessian 对角公式。

### 有限距离的校验

令 $H(d)=\int_{\mathbb R}[U(e^\tau,d)-J(e^\tau,d)]d\tau$。设 $R_d=\sinh d$。一个直接推论为
$$
\begin{aligned}
H(d)+\int_0^d\int_{\mathbb R}
 \log\frac{R_d}{\sinh v}\,
 \frac{\sinh v}{\cosh^2 v}\mathcal B J(e^\tau,v)\,d\tau\,dv
=F_{\rm MI}\log\frac{1+\cosh d}{2}.
\end{aligned}
\tag{9}
$$
下文独立说明其中的收敛和无边界项。


写 $B_0=U-J\ge0$，用 (4) 前的 $u,w$，令
$$
\mathcal L=\partial_w^2+\frac1{16\cosh^2 w}(\partial_u^2-4\partial_u)
=\frac{b^2}{a^3}\mathcal B .
$$
对 $P_\theta=a-b\cos\theta$、$q=z/\sqrt{P_\theta}$，有
$$
\mathcal B U=\frac12\left\langle\frac{q^2J''(q)}{P_\theta}\right\rangle,
\qquad
\int_{\mathbb R}\mathcal L U\,du=F_{\rm MI}\frac{b^2}{a^3}.
\tag{10}
$$
确实，$U$ 满足 [dihedral.md](dihedral.md) 的 $\mathcal A U=0$，因为在一个未来向量中每项只依赖一个零投影，波算子将它消去。故 $\mathcal B U=\tfrac a2(D+2\tanh d\,\partial_d)(D-1)U$。用 $aP_\theta-b\,\partial_d P_\theta=1$ 给出第一式。用 $\langle 1/P_\theta\rangle=1$ 和同心正矩给出第二式。可先对 $\log z$ 平滑，再取正测度极限。

取 $\psi_A(u)=(1+e^{u-A})^{-2}$，$A\to+\infty$。函数 $H_A(w)=\int B_0\psi_A\,du$ 有限且在 $w\to-\infty$ 时趋零，由 (1) 直接支配。记 $q_0(w)=1/(16\cosh^2 w)$。分布积分分部得
$$
H_A''=\int\psi_A(\mathcal L U-\mathcal L J)\,du
-q_0(w)\int(\psi_A''+4\psi_A') B_0\,du .
$$
非紧支撑的测试函数可先截断。由 $B_0\le J_{\rm loc}$ 控制截断误差，正源项由 (8)、(10) 可积。因 $|\psi_A''+4\psi_A'|\le 16\psi_A$，
$$
H_A''\le F_{\rm MI}\,b^2/a^3+16 q_0 H_A .
$$
在任一 $w\le W$，固定 $A$ 时 $H_A$ 有界，右侧在负无穷端有一阶矩。将其从 $-\infty$ 作两次原函数并与 $H_A$ 相减，余下凹函数的负无穷端极限为零，故余下项非正。于是
$$
H_A(w)\le F_{\rm MI}\int_{-\infty}^w(w-v)\frac{e^{2v}}{(1+e^{2v})^{3/2}}\,dv
+16\int_{-\infty}^w(w-v)q_0(v)H_A(v)\,dv .
$$
以 $W-v$ 控制第二项中的 $w-v$，Gronwall 不等式给出仅依赖 $W$ 的一致上界。于是 $H=\lim H_A$ 在每个这样的半轴有界且有限。

在精确等式中同样作两次原函数。这里正源 $\int\psi_A\mathcal L J\,du$ 在负无穷端也有一阶矩。可由 $H_A$ 有界、其余项具有一阶矩得到。具体地，先减去其余项从 $-\infty$ 开始的二次原函数，剩余凹函数 $h$ 有有限左极限，其右导数从零开始非增，故 $h(-\infty)-h(W)=\int_{-\infty}^W(W-v)(-h'')(dv)$。令 $A\to\infty$ 后，$\psi_A$ 导数项由上述一致界和支配收敛消失，正源项用单调收敛。最后
$$
\int_{-\infty}^w(w-v)\frac{e^{2v}}{(1+e^{2v})^{3/2}}\,dv
=\log\frac{1+\sqrt{1+e^{2w}}}{2}.
$$
用 $w=\log\sinh d$ 还原尺度就得到 (9)。特别地 $0\le H(d)\le F_{\rm MI}\log[(1+\cosh d)/2]$。

### 远端的一致可积性

将 (9) 除以 $\log\sinh d$，令 $d\to\infty$。在 $\sinh v\ge1$ 的区间，对第二项用支配收敛。在 $\sinh v<1$ 的区间，额外的 $|\log\sinh v|$ 权由 (9) 的一个有限距离值控制。得到
$$
\lim_{d\to\infty}\frac{H(d)}{d}
=F_{\rm MI}-\int_0^\infty\!\!\int_{\mathbb R}
  \frac{\sinh v}{\cosh^2 v}\mathcal B J(e^\tau,v)\,d\tau\,dv
=\int_{\mathbb R}(2\kappa e^\beta-K(\beta))\,d\beta.
$$
左侧被积函数 $(U-J)(e^{\beta+d/2},d)/d$ 非负，且逐点趋于右侧被积函数。故由积分收敛和 Scheffé 引理也在 $L^1(d\beta)$ 收敛。这排除了向平移后的对数变量两端丢失有限质量的可能。

另由 $\mathcal A B_0=-\mathcal A J\le0$，在 $\log z$ 上以平滑截断积分并令截断趋于一，得 $H_{dd}+\coth d\,H_d\ge0$。这里在上式每个紧内区间使用 $H$ 的局部有界性，导数落到尺度截断上的项由支配收敛消去。因此 $\sinh d\,H_d$ 非减，不能在任何内点为负，否则向零端积分会违反 (9) 给出的上界。故 $H$ 非减。连续性也由 (9) 右侧与带正部对数核的局部积分直接得到。

## 与目标的距离

(8) 把同心公式中的正矩分开。若单端排序处处取等，$J(z,d)=U(z,d)$，则第一项为零，由 (10) 得第二项就是 $F_{\rm MI}$。这包括 [dihedral.md](dihedral.md) (7) 的抽象函数检验，说明单靠分解的正性不足以约束 $C_T$。要回到题面仍须证明
$$
 (F-F_{\rm MI})+\int_{\mathbb R}(2\kappa e^\beta-K(\beta))\,d\beta
 +\int_0^\infty\!\!\int_{\mathbb R}\frac{\sinh d}{\cosh^2d}
 \mathcal B J(e^\tau,d)\,d\tau\,dd\ \ge\ k_s C_T .
$$
与 [应力参照量](capacity.md) 的比较要允许跨尺度的贡献。没有在这里将真实代数的互信息截距认作任何全局完成的球面值。
