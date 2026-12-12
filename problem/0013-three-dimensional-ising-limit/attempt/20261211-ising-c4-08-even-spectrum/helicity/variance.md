# 角能量恒等式与三阶绝对矩

[二阶域障碍](domain.md)可以不依赖三点结构。下述命题允许任意角重数、任意标量概率剖面和任意非负角能量。仍需径向变量与角能量分离，并要求一阶的角波是特征向量。没有证明一般物理表示满足此项分离。

## 命题

以[连续剖面 (2)](continuous.md)为质量闭型，
$$
     \mathfrak m(f)=\int_0^\infty \left(
      \|f'(\lambda)\|^2+\lambda^{-2}\|\sqrt A f(\lambda)\|^2\right)d\lambda .
$$
$A\ge0$ 为参数空间 $\mathcal N$ 的自伴算子，$\mathsf M^2$ 为此型的算子。设测度在公共交换表示中为 $x=\lambda r$，各谱点 $\omega$ 的 $r$ 概率为 $\rho_\omega$，均值零、方差 $K(\omega)\le1$。假设[全剖面速度 (1)](exact.md)及乘子对型域的保持成立。采用保持 $d$ 而与 $A$ 和各测度值对易的反酉对合。设 $d$ 是角空间的单位向量，满足
$$
                         A d=2d,\qquad Kd=d .
$$
写 $\rho=\int \rho_\omega\,d\sigma(\omega)$，其中 $\sigma$ 是 $d$ 在该表示上的概率，$\phi_\omega(\lambda)=\int e^{i\lambda r}\,d\rho_\omega(r)$，$\phi=\int\phi_\omega\,d\sigma$。$P$ 是 $\lambda$ 的每个截面上向 $d$ 的正交投影。令
$$
      N=\sqrt{\pi/2}\,\frac{1-\phi_\omega(\lambda)}{\lambda}d,\qquad
      F=(I-P)N .
$$
则
$$
      \boxed{\quad F\in\operatorname{Dom}\mathsf M^2
                         \ \Longrightarrow\ \int |r|^3d\rho(r)<\infty.\quad}     \tag{1}
$$
特别 $\rho=2\,dr/(\pi(1+r^2)^2)$ 时不成立。因此，只要[二阶域稿](domain.md)的 $P$ 分量计算、$(I-P)Y,V\in\operatorname{Dom}\mathsf M^2$ 和 $\rho$ 保持，即使更换全部隐藏剖面和角算子，也无法再满足[逐质量等式](../norm.md)。

## 角方向控制

设 $\sigma_0=\sqrt{\pi/2}$。有下列逐长度公式，
$$
 \begin{aligned}
  H(\lambda)&:=\|\sqrt A F(\lambda)\|^2-2\|F(\lambda)\|^2\ge0,\\
   \lambda^2\|F\|^2+\|(\lambda F)'\|^2+H(\lambda)
      &=\sigma_0^2\big(1-|\phi(\lambda)|^2-|\phi'(\lambda)|^2\big).
 \end{aligned}                                                       \tag{2}
$$
等式中所有量在同一长度处读数。证明时分别对 $g(x)=\cos x,\sin x$ 使用[速度等号](exact.md)，测试向量为 $\eta(\lambda)d$，$\eta$ 取实光滑紧支于正半轴。对 $G(g)$ 这个实乘子，二次项是
$$
       \mathfrak m(G(g)\eta d)
            -\Re\langle\mathsf M^2(\eta d),G(g)^2\eta d\rangle .
$$
径向导数部分分部积分后只剩 $\eta^2|\partial_\lambda G(g)|^2$ 的 $d$ 平均。角部分用 $Ad=2d$，得 $\eta^2\lambda^{-2}$ 乘
$$
                  \|\sqrt A G(g)d\|^2-2\|G(g)d\|^2 .
$$
对 $\Re\phi_\omega,\Im\phi_\omega$ 的两份相加时，若没有实结构，需注意复交叉项。本页取和[三个实现](example.md)相同的实结构，要求 $A,d$ 和 $\nu(E)$ 实，即存在反酉对合保持 $d$ 并与这些算子对易。于是两份范数平方之和就是复组合的范数平方。把 $\phi_\omega$ 减去 $\phi$ 不改变上述角部分，因为 $(A-2)d=0$。由任意 $\eta$ 的局部化，得到
$$
          \sigma_0^{-2}H(\lambda)
                =\int\big(1-|\phi_\omega|^2-|\phi_\omega'|^2\big)\,d\sigma .
$$
每项非负，因对于 $\sigma$ 几乎处处的 $\omega$，$1,r$ 在 $L^2(\rho_\omega)$ 中标准正交，分别配 $e^{i\lambda r}$。再加两项方差得 (2)。型的局部化只用 $G(g)$ 对型域的保持，因 $\eta d$ 的径向导数在紧带上有界，角项在紧带上几乎处处有限。

## 加权估计

若 $F\in\operatorname{Dom}\mathsf M^2$，则
$$
 \int_0^\infty\left(
      \lambda^{-4}\|F\|^2+\lambda^{-2}\|F'\|^2
                  +\lambda^{-4}\|\sqrt A F\|^2\right)d\lambda<\infty . \tag{3}
$$
一般角谱可能含 $3/4$，所以这里不用任意角波的二阶 Hardy 估计。关键是第一行 (2)。令 $w=\lambda+\epsilon$。因 $F=O(\lambda)$ 于零点（均值零及方差上盖），$F(0)=0$。在型域内以 $w^{-2}F$ 测试，
$$
 \begin{aligned}
  \Re\langle \mathsf M^2F,w^{-2}F\rangle
   &=\int w^{-2}\|F'\|^2 -3\int w^{-4}\|F\|^2
                       +\int \lambda^{-2}w^{-2}\|\sqrt A F\|^2\\
   &\ge \tfrac54\int w^{-4}\|F\|^2 .
 \end{aligned}
$$
这里展开 $\int w^{-2}\|F'-(3/2)F/w\|^2$ 得第一项至少为 $(9/4)\int w^{-4}\|F\|^2$，角项至少为 $2\int w^{-4}\|F\|^2$。用 Cauchy 即有 $\|w^{-2}F\|$ 一致上界，再回等式就控制另两项，令 $\epsilon\downarrow0$ 即得 (3)。因此 (2) 的右端乘 $\lambda^{-4}$ 后在零点附近可积。

## 余量的概率解释

对任一均值零、方差一的概率 $\rho$，
$$
 \int_0^1\!\frac{1-|\phi|^2-|\phi'|^2}{\lambda^4}\,d\lambda<\infty
       \quad\Longleftrightarrow\quad
                    \int |r|^3d\rho(r)<\infty .
$$
确实分子为 $e^{i\lambda r}$ 到 $\operatorname{span}\{1,r\}$ 的距离平方。用 $1+i\lambda r$ 逼近，误差平方至多 $C\min(\lambda^4 r^4,\lambda^2r^2)$，先积 $\lambda$ 即得一向。反向，最佳一次项的系数模为 $|\phi'(\lambda)|$，在一段 $0<\lambda<\lambda_0$ 上不小于 $\lambda/2$，因为 $\phi''(0)=-1$。常数项的模不超过一。故 $|r|>8/\lambda$ 时点态误差至少 $\lambda |r|/4$，先积 $8/|r|<\lambda<\lambda_0$ 得三阶绝对矩的尾部下界。这证明 (1)。

**限制。** 该证明用完全的速度等号和径向型。特别在均值、二阶矩上盖以外，没有假定不同标架彼此独立，亦没有选定有限粒子表示。
