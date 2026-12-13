# 前向实壳延拓到正交点

本页固定严格升温零场，实际同列欧氏不变。沿用[去低壳四点](forward.md)，区别是各对分组后的非真空空间均为**偶**，由[偶谱下缘](field.md#聚类和两个谱下缘)已在 $2m$ 以上。故令所有二二分组的多项式 $P=1$。只需用[有限种低壳](discrete.md)删去每条外腿低于 $\Lambda<2m$ 的单磁质量，写 $D(s)=(m^2-s)D_1(s)$。

对同一非负、非零、实径向 $f\in C_c^\infty$，令 $U_f$ 为四枚平移磁窗的四阶累积量，**未取负号**。$\mathcal W$ 表 $\prod_i D(\Delta_i)U_f$ 的相对坐标 Laplace 变换，总权为零。则 $\Lambda$ 充分接近 $2m$ 时，$\mathcal W$ 在
$$
      (P,-P,Q,-Q),\qquad
          P=m n,\quad Q=m b,\qquad n\perp b,\quad |n|=|b|=1
 \tag{1}
$$
以及 $Q$ 乘以 $[0,1]$ 中任一实系数后的共同复邻域内绝对收敛。不仅小虚部允许，整个实部在所述开域内的管均允许。将 $\mathcal W$ 除以各 $D_1$ 并除以窗因子 $M(p)=\int e^{-p\cdot x}f(x)\,dx$，取负号，得到正交点附近的四腿截肢 $\mathcal A$。以
$$
    P=(\omega_p,i p_x,i p_y),\quad
    Q=(0,m,0),\qquad
    \omega_p=\sqrt{m^2+p_x^2+p_y^2}
$$
为正交点附近的一条取壳族，坐标次序为 $z,x,y$。则
$$
    \boxed{\qquad
       \mathcal A(P,-P,Q,-Q)
                       =\mathfrak a(i p_x),\qquad
               \mathfrak a(0)>0 ,
        \quad}
 \tag{2}
$$
$\mathfrak a$ 在原点实解析、偶，在复邻域全纯。此处仍约定 $\mathcal A$ 取**负四阶**，物理振幅的符号另作换算。

## 核对角度余量

在[相反两对 (2)](forward.md)取两条有向直径夹角为 $2\theta$，将角度范围扩大到 $\theta_0\le\theta\le\pi/4$。在直径归一且权取等的图形上，沿两正权角平分线，记 $c=\cos\theta,\ s=\sin\theta$。该稿所得
$$
             a=d=\alpha\le1-c,\qquad
                 b_{\rm gap}=c-\alpha\ge\sqrt2-1,\qquad
                  u+v\ge2s
$$
依然成立。高能传递的 $3mc$ 严格大于 $2m$，交叉项 $2\Lambda c$ 亦然。对低能分档的极限值，仍须验证
$$
       \lambda c+2s b_{2m}(\lambda)>2m
                       \qquad (2m\le\lambda\le3m).
$$
[斜反射 (1)](tilted.md)给 $2b_{2m}'(\lambda)>-1$，故即使 $c=s$ 也严格递增。左端点处只需
$$
        \tan(\pi/8)=\sqrt2-1<
                              2(1-2^{-2/3})^{3/2}.
$$
可直接平方比较。故[返回有限截断](forward.md#返回可用的有限截断)的紧性证明适用。中间所用最低能量 $\Lambda$ 由偶隙保证，不必删掉其它通道。$Q=0$ 时用该稿的直径界，整个 $Q$ 线段由凸性。任意固定阶位置导数仍只作用于同样的去壳窗，故沿任一单独的虚频趋无穷，闭内管上的 $\mathcal W$ 有任意阶反幂下降。

## 严格正号及几何不变量

以总权零的实点从内缩放到 (1)。对 $\rho<1$，$\rho P,\rho Q$ 的模小于 $m$，在初始管中由分部积分有
$$
       \mathcal W=\prod_i D(p_i^2)\,\widehat U_f .
$$
令 $\rho\uparrow1$，左右外因子用最低磁壳及[指数权双侧 (1)](tree.md)。两个不为零的二二和在正交点的模为 $\sqrt2 m$，第三个为零，主泡都有限。故
$$
      0<\frac{Z^4}{3(B(0)+2B(\sqrt2m n))}
            \le\mathcal A(mn,-mn,mb,-mb)\le C_* Z^4 .
 \tag{3}
$$
因 $M$ 在实点附近非零，商在该处有普通全纯意义。它与窗无关，由初始管的恒等式。这片取壳延拓与[真实上缘 (4)](range.md)相同。在任意固定 $\theta_0>0$ 和 $\pi/4$ 之间有共同管。较小角用[亚阈值 (3)](below.md)，两处用向内缩放的重叠开域比较。

在 $P^2=Q^2=m^2$ 且 $P,Q$ 在实正交对附近时，实正交群不变使取壳值只依赖于 $\nu=P\cdot Q/m$。可取 $Q=m b$，$P=\nu b+\sqrt{m^2-\nu^2}\,n$ 定义解析代表。对实近点 Gram 矩阵相同即轨道相同，按外壳的实局部坐标逐变量延拓到复邻域。换 $Q$ 的符号交换两腿，所得代表为偶函数。代入上述小 $p$ 即得 (2)。这一步不要求在远复角有全局的解析性。
