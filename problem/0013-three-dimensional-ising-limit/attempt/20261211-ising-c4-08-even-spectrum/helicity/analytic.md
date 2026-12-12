# 泄漏方向上横坐标分布的必要下界

沿用[对称势](potential.md)、[卷积式](convolution.md)和[径向表示](../radial.md)。本页的 $d=u_t(1)$ 是径向表示中的向量，$D$ 是 $J_t$ 的范数平方。$y$ 为以 $\lambda=\sqrt\kappa$ 为单位的横坐标，$\nu$ 是该变量的算子值分布。

**结论。** 若 $F_2+G_2\ne0$，则对每个 $\beta>1$，存在有限常数 $C_\beta$，使所有充分大的 $R$ 均有
$$
 \boxed{\qquad
    (d,\nu(|y|\mathbf1_{\{|y|>R\}})d)\ \ge\ \exp(-C_\beta R^\beta).
 \qquad}                                                             \tag{1}
$$
因而若这一个方向的分布具有某个 $p>1,\ c>0$ 的 $\exp(c|y|^p)$ 矩，或只在有界区间上有质量，就可消去泄漏。没有证明物理测度有该附加性质。一般二阶矩上盖容许 (1)。

## 迹核的复延拓

对[对称势 (3)](potential.md)的两个二阶矩核 $A,B$，把 $x,z$ 分别延拓到开右半平面。用实 Hilbert 空间的复双线性延拓，所得函数全纯。按[卷积式](convolution.md)的参考二次型比较，令 $x$ 的实部为 $a>0$，有
$$
          \|\sqrt\kappa J_j \psi_x\|
          \le C a^{-5/2}(1+|x|/a),\qquad j=t,w .
$$
这里直接积分 $M^3 e^{-xM}$ 的一阶导数和除以 $M$ 的平方。对 $x$ 的固定阶导数上盖只多付相应的 $a^{-1}$ 幂次。由此有 $A,B$ 及所需导数的乘积上盖。

$D^2R=A+6a_0(x+z)^{-5}$，其中 $a_0$ 是对称势页的标量常数。沿同增方向两次积分给 $R$ 的全纯延拓。对另一个势，记 $m=(x+z)/2,\ u=(z-x)/2$，则
$$
         S(x,z)=m^{-3}S(1,1)
                 +u^2\int_0^1(1-v)B(m-vu,m+vu)\,dv .
$$
因为 $\delta^2 S=B$，对称性给 $u=0$ 处一阶导数为零。积分路径的两坐标实部均正。因此
$$
        \phi_F=D^2S,\qquad \phi_G=\delta^2R+2a_0(x+z)^{-5}
$$
也在该双半平面全纯。

用 $Z=F,G$ 记
$$
     h_Z(w)=\phi_Z(e^{-w/2},e^{w/2}).
$$
它在 $|\Im w|<\pi$ 全纯，实轴上为 $e^{5w/2}\phi_Z(1,e^w)$。固定更小闭带，令 $r=\min(|x|,|z|)$、$L=\max(|x|,|z|)$，在上述代入下 $rL=1$，两坐标实部至少为各自模的固定比例。在 $S$ 的表达式中 $D$ 为 $\partial_m$，积分中若 $0\le v\le1$，较大坐标实部至少 $cL$，另一个至少 $c(r+(1-v)L)$。于是 $D^2 S$ 的积分项至多
$$
       C L^2 L^{-5/2} \int_0^1
                   b(r+bL)^{-9/2}db\le C L^{-5/2}r^{-5/2}=C .
$$
对 $\delta^2 R$ 则用
$$
     C\int_0^\infty s(r+s)^{-9/2}(L+s)^{-5/2}ds\le C .
$$
两处显式的 $m^{-5}$ 项也有界。因此 $h_Z$ 在各更小闭带有界。实轴上由[卷积式 (3)](convolution.md)知 $\int |h_Z(u)|e^{|u|/2}du<\infty$。

这足以推出每个 $\alpha<\pi$ 有
$$
             |\widehat h_Z(\xi)|\le C_\alpha e^{-\alpha|\xi|}.      \tag{2}
$$
给出一种细节。实轴的一阶导数由稍大带上的 Cauchy 估计有界，故实轴逐点有 $|h_Z(u)|\le C e^{-|u|/4}$，否则该点附近与其高度成比例的一段就会超过上面的加权积分。在 $0\le\Im w\le\alpha'$，取 $\alpha<\alpha'<\pi$，把 $h_Z$ 乘
$$
            \exp\left(\pm\frac14
                         (w+i w^2/(2\alpha'))-\epsilon w^2\right).
$$
下边界及上边界均有与 $0<\epsilon\le1$ 无关的上盖。在下边界高度为 $0$ 时用实轴衰减，上边界高度为 $\alpha'$ 时一次增长正好消失。先对有限矩形用最大值原理，再令竖边趋远和 $\epsilon\downarrow0$。得高度为 $\alpha$ 的线上至少有 $e^{-(1-\alpha/\alpha')|\Re w|/4}$ 衰减，带内另半由共轭给出。移 Fourier 积分得 (2)。

## 径向函数的解析性

令
$$
    U(s)=(d,\nu(|y|^s)u_t(s)),\qquad \sigma=3/2.
$$
由[径向表示 (5)](../radial.md)、(2) 和
$|\Gamma(5/2+i\xi)|^2=\pi(\xi^2+1/4)(\xi^2+9/4)/\cosh(\pi\xi)$，
$$
             |U(\sigma+i\xi)|\le C_\gamma e^{-\gamma|\xi|}
                                  \qquad (0<\gamma<\pi/2).           \tag{3}
$$
定义 $Y(v)=\int_{\mathbb R} U(\sigma+i\xi)e^{-i\xi v}\,d\xi/(2\pi)$。于是 $Y$ 在 $|\Im v|<\pi/2$ 全纯且在每个更小闭带有界。若 $F_2+G_2\ne0$，则径向表示 (2) 给 $U(1)>0$，所以 $Y$ 非零。取一枚 $\eta\in C_c^\infty(-1,1)$ 使 $Z=Y*\eta$ 非零，它也满足上述闭带上盖。

令 $U_{\le R}$ 为 $U$ 中对 $\nu$ 加入 $|y|\le R$ 截断所得函数。对 $\Re s>\sigma$ 它全纯，范数不超过 $C R^{\Re s}$，$R>1$，用[径向表示 (1)](../radial.md)的收缩即可。于是它在 $\Re s=\sigma$ 上的逆变换支在 $(-\infty,\log R]$。确实，对支在 $\log R+\epsilon$ 以右的紧支测试，把积分线右移，测试的指数衰减多出 $e^{-\epsilon(\Re s-\sigma)}$，对虚部多次分部积分给可积性。另一方面，
$$
 \sup_\xi |U(\sigma+i\xi)-U_{\le R}(\sigma+i\xi)|
 \le \sqrt D\, (d,\nu(|y|\mathbf1_{\{|y|>R\}})d)^{1/2} .
$$
对 $\nu$ 使用 Cauchy，两个平方权分别是 $|y|$ 和 $|y|^2$。故记 (1) 的左端为 $m(R)$，有
$$
       |Z(v)|\le C m(R)^{1/2}\qquad (v>\log R+1,\ v\ \text{实}).    \tag{4}
$$

## 沿条带的下界

取 $\alpha=\pi/(2\beta)$，再取 $\alpha<r<\pi/2$，并以常数归一使 $|Z|\le1$ 于高度不超过 $r$ 的闭带。写 $U_0=\log R+2+r$，$N=-\log(C m(R)^{1/2})$。$R$ 大时 $N>0$，若 $m(R)=0$ 则 (4) 已与全纯唯一性矛盾。

在矩形 $|\Re v-U_0|< r,\ 0<\Im v<r$ 中，对次调和函数 $\log |Z|$ 用最大值原理。取比较调和函数
$$
 -N\cos\!\left(\frac{\pi(\Re v-U_0)}{2r}\right)
        \frac{\sinh(\pi(r-\Im v)/(2r))}{\sinh(\pi/2)} .
$$
下边由 (4)，其余三边由归一。下半矩形同理，得到 $\log |Z(U_0+it)|\le-c N$，$|t|\le\alpha$。最后固定一个实点 $v_0$ 使 $Z(v_0)\ne0$，在 $v_0-1<\Re v<U_0,\ |\Im v|<\alpha$ 用比较函数
$$
       -cN\cos(\beta\Im v)\,
            \frac{\sinh(\beta(\Re v-v_0+1))}
                 {\sinh(\beta(U_0-v_0+1))}.
$$
代入 $v_0$ 得 $N\le C e^{\beta U_0}$，即 (1)。

**缺口。** 本页的额外条件只涉及泄漏向量 $d$ 的一份标量分布。$|y|$ 的有界性和二阶矩为一有不同强度。尚未在真实切线的光线读数上排除 (1) 所允许的尾部。
