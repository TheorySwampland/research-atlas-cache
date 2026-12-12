# 泄漏向量的乘子循环方向

采用[径向联络](connection.md)的记号。设 $d=u_t(1)\ne0$，以下常令 $d_0=d/\|d\|$，$\mathcal P$ 为实光滑紧支 $g$ 的无量纲乘子 $\nu(g)$ 及恒等所生成的复多项式代数。此处仅论真长度 $\lambda=\sqrt\kappa>0$。本页不要求 $C=0$，也不要求 $Cd$ 是 Hilbert 向量。

## 压缩型

对 $F,G\in\mathcal P$，
$$
 \begin{aligned}
        C(Fd_0,Gd_0)&=0,\\
        A(Fd_0,Gd_0)&=\tfrac94\langle Fd_0,Gd_0\rangle+
                               \langle d_0,\Gamma(F,G)d_0\rangle,\\
        \Gamma(F,G)&=\tfrac12[F^*,[A,G]] .
 \end{aligned}                                                       \tag{1}
$$
确实由 [connection (8)](connection.md) 和型对易，第一式得证。由 (3) 的角二阶式，$\Gamma$ 在两因子分别遵从乘积规则，第一槽取复共轭。对实 $F,G$ 展开二重对易子，利用实结构将 $A(Fd_0,Gd_0)$ 与交换两槽的项认同，再用 (8) 即得第二式，复数情形通过极化。$\Gamma(F,F)$ 是非负乘子。具体对每个谱点的概率 $\rho_\omega$，把 $F$ 看成若干 $\nu(g_j)$ 的多项式，取
$$
              h_F(y)=\sum_j \partial_j F\,g'_j(y)
$$
其中系数在该点取值。则 $\Gamma(F,F)$ 是 $h_F$ 在 $L^2(\rho_\omega)$ 中到 $1,y$ 所张成空间的平方距离，由 $1,y$ 标准正交和 [connection (3)](connection.md) 即得。

对紧支光滑的 $\lambda$ 波 $f(\lambda)$，取值先限于有限维的 $\mathcal P d_0$ 张成，(1) 及 [connection (1)](connection.md) 给
$$
 \|\mathsf M f\|^2
   =\int_0^\infty\left(\|f'\|^2+2\lambda^{-2}\|f\|^2
                    +\lambda^{-2}\mathcal E(f)\right)d\lambda,\qquad
     \mathcal E(Fd_0)=\langle d_0,\Gamma(F,F)d_0\rangle .              \tag{2}
$$
换元中 $\lambda^{-1/2}f$ 的 $x=\log\lambda$ 导数平方在 $d x$ 下给 $\int(\|f'\|^2-\|f\|^2/(4\lambda^2))d\lambda$，故势常数为二。$C$ 的两槽都在该循环方向，整项消失。此处没有要求该空间约化 $\mathsf M$ 或 $A$。

## 三阶绝对矩

令 $\rho(dy)=\langle d_0,\nu(dy)d_0\rangle$，$\phi(\lambda)$ 为其特征函数，$\Phi(\lambda)=\nu(e^{i\lambda y})$ 为乘子。取 $\sigma=\sqrt{\pi/2}$，令
$$
                   F(\lambda)=
                      \frac{\sigma}{\lambda}
                         (\phi(\lambda)-\Phi(\lambda))d_0 .
$$
在 $\lambda=0$ 的谱空间上取零。这是[全输出范数稿](../norm.md) 中 $N$ 在每个长度点减去其 $d$ 投影后再除 $\|d\|$。有
$$
 \boxed{\quad F\in\operatorname{Dom}\mathsf M^2
                  \quad\Longrightarrow\quad
                 \int |y|^3\rho(dy)<\infty .\quad}                  \tag{3}
$$
这个结论将 [helicity 角能量稿](../helicity/variance.md) 的三阶障碍延至一般真长度联络。这里为**充分前提**，未由逐质量等距式推出左端。

先说明能量公式可用。把 $\Phi(\lambda)$ 的指数乘光滑截断 $\chi(y/j)$，在正长度紧段上 $\nu(g)$ 的 Hilbert 值及其一阶 $\lambda$ 导数作用在 $d_0$ 后收敛。对后者用 $\rho$ 的二阶矩及测度的 Cauchy 界。$\mathcal E$ 的图收敛则只需关于 $y$ 的导数在 $L^2(\rho)$ 收敛，由 (1) 的距离公式控制。固定截断时可用有限张量和在 $\lambda,y$ 紧盒上同时近似所需各阶导数。因此 (2) 对 $F$ 乘紧支径向窗成立，且
$$
 \lambda^2\|F\|^2+\|(\lambda F)'\|^2+\mathcal E(F)
       =\sigma^2\big(1-|\phi(\lambda)|^2-|\phi'(\lambda)|^2\big).     \tag{4}
$$
具体地，三项依次为条件特征函数的方差、条件导数的方差和 $e^{i\lambda y}$ 到每一条件 $1,y$ 张成空间的均方距离，均乘 $\sigma^2$。

近零时 $F=O(\lambda)$，$F'=O(1)$，因零均值、单位方差给 $|1-\Phi|\le\lambda^2/2$、$|\Phi'|\le\lambda$。由 $e^{i\lambda y}-1$ 的平方均值，$\mathcal E(F)=O(\lambda^2)$。大端 $F,F'=O(1/\lambda)$，$\mathcal E(F)=O(1)$。故在两端用二幂光滑截断逼近时，(2) 给出 Cauchy 列，极限即 $F$，它在 $\mathsf M$ 域中。对 $w=\lambda+\epsilon$，$\epsilon>0$ 固定，$w^{-2}F$ 同理。通过双线性版 (2)，在 (3) 左端的假设下，
$$
 \begin{aligned}
 \Re\langle\mathsf M^2 F,w^{-2}F\rangle
   &=\int w^{-2}\|F'\|^2-3\int w^{-4}\|F\|^2
         +\int \lambda^{-2}w^{-2}(2\|F\|^2+\mathcal E(F))\\
   &\ge \tfrac54\int w^{-4}\|F\|^2 .
 \end{aligned}
$$
各积分用 $d\lambda$。末式由展开 $\int w^{-2}\|F'-3F/(2w)\|^2$ 得到。两端边项由上述界消失。用 Cauchy 知 $\|w^{-2} F\|$ 一致有界，回代并令 $\epsilon\downarrow0$ 得
$$
          \int_0^1 \lambda^{-4}
               (\|F\|^2+\lambda^2\|F'\|^2+\mathcal E(F))d\lambda<\infty .
$$
由 (4)，右边括号所示残差 $1-|\phi|^2-|\phi'|^2$ 乘 $\lambda^{-4}$ 在零附近可积。它等于 $e^{i\lambda y}$ 到 $\operatorname{span}\{1,y\}$ 在 $L^2(\rho)$ 的距离平方。最佳仿射逼近中一次项系数模为 $|\phi'(\lambda)|\ge\lambda/2$，对充分小 $\lambda>0$ 成立，常数项模至多一。所以 $|y|>8/\lambda$ 时误差至少 $\lambda |y|/4$。将平方乘 $\lambda^{-4}$，对 $\lambda>8/|y|$ 积至固定小端点，得到 $|y|^3$ 的尾部可积性。

**局限。** 即使 (1) 的循环方向很大，$Cd$ 可能有垂直于它的分量。若 $\mathcal P d$ 在 $\mathcal V_A$ 中图稠密，(1) 才直接给全体 $C=0$。未在实际网验证这项图稠密性。
