# 临界紧性的一份标量反测

Lacia 与 03 同期想到。这里只检验[频格 (1)](packet.md)、[真实平移 (5)](spinor.md)、03 [定向降阶 (1)–(3)][axis]以及本端[角关系 (1)–(5)](degree.md)的力量。与 03 的[两旋量模型][column]分开。两列模型没有能量正性；下例有正平移和正确的降阶，却没有真实的全方向交和正质量物理扇区。**不是 Ising 切线。**

## 一个独立的正坐标

$0<\delta<1/4,\ d=1/2+\delta$。令
$$
     \mathcal L_0=L^2_{\rm even}
        \left(\mathbb R^2_x\times(0,\infty)_z,\
                      d^2x\, 2\delta z^{2\delta-1}dz/\pi\right),
       \qquad P=\max(|x|^2,z) .
$$
偶性只对 $x\mapsto-x$。$SL_2(\mathbb R)$ 只以 $F(x,z)\mapsto F(g^t x,z)$ 作用，伸缩为 $e^{-dt}F(e^{-t/2}x,e^{-t}z)$。物理平移频率在 $x$ 的酉 Fourier 侧取
$$
     b=\xi_1^2,\quad a=\xi_2^2,\quad k=2\xi_1\xi_2,\quad E=a+b .
$$
因而 $\cos(2t\sqrt b)$ 是两向平移平均，$E=-\Delta_x/4$。这些算子与 Lorentz 群及伸缩的关系由二次旋量式直接给出，$M^2=4ab-k^2=0$。两轴推进导数平方和在除原点外沿 $x$ 当前径向的线性组合贡献 $|s\partial_s|^2$，$s=|x|^2$。据 $ds$ 上的 Hardy 不等式，仍有 $1/4$ 谱隙。初取支在原点外的光滑紧窗，再由径向弱导数和对数变量分部即可。

在 $P\le R$ 上，取有号阶乘规范代表为 $\mathbf1_{P\le R}x_+^{j+m}x_-^{j-m}$。它们在开内带有[旋量稿 (5)](spinor.md)的平移公式以及[共同角 (2)](degree.md)的升降式。$D$ 在 $|x|^2>z$ 是两倍角方向，$4V=(1,D)$，在 $|x|^2<z$ 两者都为零，直接由伸缩导数和平方梯度得到。各项都满足 12 [定向偏差 (1)][comparison]。谱带上的多项式范数为
$$
     \boxed{\qquad
        \mathfrak n_{\sqrt R}(F)^2
             = R^{2\delta}\int_{|x|^2\le R}|F(x)|^2\,d^2x/\pi .
         \qquad}                                                     \tag{1}
$$
因此缩小 $R$ 到 $rR$ 后的范数平方至多是原值的 $r^{2\delta}$ 倍，满足[临界衰减 (1)](endpoint.md)；同阶乘规范的换行 $B_{0,m}$ 为等距，03 的 $D_0=0$。在单位盘，旋量测试与这些多项式的配对就是普通二次配对，闭张成中代表为 $G(x)\mathbf1_{P\le1}$，从内圆盘 $H^\delta$ 到该空间紧。可用低频截断及紧支上的 Fourier 核平方可积证明。

## 全部复参数的降阶

在 $H=L^2(D_1,d^2x/\pi)$ 上，令 $N=x\cdot\partial/2$，$w$ 为任意实单位方向，$\partial_w=w\cdot\partial$，$h=(N+q)^{-1}f$，$f$ 为偶多项式，$\Re q\ge\delta$。则 03 定向稿的算子满足
$$
 \boxed{\begin{aligned}
   \Re\left\langle f,\big((w\cdot x)\partial_w+d\big)f
                                 -\tfrac12\partial_w^2 h\right\rangle_H
      &=\delta\|f\|^2+\tfrac12\Re(q)\|\partial_w h\|^2\\
      &\quad+\frac1{2\pi}\int_{\partial D_1}
                    |(w\cdot n)f-\tfrac12\partial_w h|^2\,dS .
 \end{aligned}}                                                     \tag{2}
$$
分部时用
$\partial_w f=(N+q+1/2)\partial_w h$，且 $2\Re\langle u,Nu\rangle_H=-\|u\|^2+\int_{\partial D_1}|u|^2dS/(2\pi)$。边界的实交叉项正好配平方。故这些收缩及任意有限次复合也无法单独判定存留正性。

## 实际缺口

取纵推进 $g_t=\operatorname{diag}(e^{t/2},e^{-t/2})$。在上例有
$$
         e^{-t}U_t P U_t^*
               =\max\{x_1^2+e^{-2t}x_2^2,e^{-t}z\}
                  \downarrow x_1^2 .
$$
如果 $P$ 是所有轴的二次光荷真交，按 t16x [极限 (1)][ray]，这就指定了该轴的荷。转动后所有方向的上谱只剩 $|x|^2$，无法恢复 $z$。故实际的 $P$ 真交性质是可区分此例的一项输入。另在实际扇区中 $M>0$，例中处处 $M=0$。不由此推断这两项单独或合用必能给足所需下盖。

[axis]: ../../20261211-ising-c4-03-even-channel/jet/axis.md
[column]: ../../20261211-ising-c4-03-even-channel/jet/column.md
[comparison]: ../../20261212-ising-12-scale-flow/combination.md
[ray]: ../../20261211-ising-kac-fold/mellin/ray.md
