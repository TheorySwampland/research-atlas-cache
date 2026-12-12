# 整锥等号分支的矛盾

本端 ising-c4-07，Lacia。条件步骤。固定伸缩不变概率，假定迹平均 $A>0$。采用[迹多项式子空间与光面位移 (1)–(3)](../orbit/subspace.md)、[两光线和式 (1)](../../20261211-ising-c4-02-entropy/sum.md)、[截锥判据 (1)](../../20261211-ising-c4-08-even-spectrum/criterion.md)及其上游候选。若再设[整锥读数 (11)](../orbit/deficit.md) $K_*=0$，则压缩应力满足[有限 Laurent 三点稿](laurent.md)的全部条件，具体如下。

* [压缩与光面位移 (1)–(3)](../orbit/subspace.md)给同向外楔上的共同提升、对任意有界剖面和二次剖面的强约化、两外端为压缩波时的全光线。其 $P$ 约化静止自旋和反射，所以 (1)–(2) 的参考质量、剪切常数与截锥比较均可用。
* [压缩应力 (1)–(6)](../orbit/projected.md)在整锥等号下给标准部分上的几何伸缩、压缩场自身的局域性及三端惠更斯性质。由该稿 (1) 和递增图的预解积分，有有限 Laurent 三点稿的 (4)。
* [角估计 (1)–(3)](../tensor/angle.md)与[三端半整数幂 (1)–(6)](../tensor/laurent.md)用于这份压缩场，给所需的分离三点 (3)。下文**不需要**另外几页两参数位置压缩的计算。

## 命题

在上述候选前提下，任意伸缩不变概率若有 $A>0$，则 $K_*>0$，允许为正无穷。这里未处理 $0<K_*\le+\infty$。

## 用和式定系数

记 $J_t=PJ_t^{\rm orig},\ J_w=PJ_w^{\rm orig}$，$P$ 是迹多项式闭空间投影。记两份列的平方常数为 $D$，不再携带投影标号。正长度 $\Lambda=\sqrt\kappa>0$ 上，
$$
 \begin{gathered}
     Z=J_t1=-J_\ell1/2,\quad f(M)=\frac{M^2}{1+M^2},
            \quad g(M)=\frac M{1+M^2},\\
     Z_1=J_t f+J_w g,\qquad
     \|\Lambda Z_1\|^2=\pi D/4,\qquad
         \langle Z,\kappa Z_1\rangle=2\langle Z,\nu(1)Z\rangle .
                                                                    \tag{1}
 \end{gathered}
$$
最后两式是在 $P$ 上重读的和式，见[真空支撑稿末段](../orbit/subspace.md#强投影后原向量式仍成立)。因 $A>0$，由截锥判据有 $Z\ne0$，所以 $D>0$。

在[有限 Laurent 三点 (5)](laurent.md)中令 $J_1=J_w,J_2=J_t$。则
$$
    \|\Lambda Z_1\|^2
       =D\int_0^\infty(f'^2+g'^2)dM+
                       \rho\int_0^\infty M^{-2} f^2dM
       =\frac{\pi}{4}(D+\rho).                                     \tag{2}
$$
两份列横反射相反，交叉项为零。这里 $f'^2+g'^2=1/(1+M^2)^2$，另一被积函数为 $M^2/(1+M^2)^2$。比较 (1) 得 $\rho=0$。

核对不衰减的 $f$。令 $H$ 为实偶的 Schwartz 函数，余弦原像支在有限段，$H(0)=1$。取 $f_\epsilon=H(\epsilon M)-(1+M^2)^{-1}$。在零点它二阶消失，属于三半阶算子 $h_2=-\partial_M^2+2/M^2$ 的域。$f_\epsilon-f$ 的一、二阶导数范数分别为 $O(\sqrt\epsilon),O(\epsilon^{3/2})$，带 $M^{-1}, M^{-2}$ 的底空间范数也分别有这两个上盖。故 (2) 的读数是 $f_\epsilon$ 的极限。实际上 $\Lambda J_t f_\epsilon,\kappa J_t f_\epsilon$ 分别由截锥投影比较是 Cauchy 列，在任何远零长度带上极限可由[长度常波 (3)](../../20261211-ising-c4-08-even-spectrum/tail.md)识别，零长度部分自动为零。$g$ 在 Dirichlet 拉普拉斯的算子域内。故含 $\kappa Z_1$ 的读数也可这样取极限。

## 常波读数

因 $\rho=0$，从压缩型及前段强收敛得普通向量等式
$$
                  J_t^*\kappa Z_1=-D f'' .
$$
确实先用 $f_\epsilon$，在正质量紧支测试上分部，另一列由反射消去，再去 $\epsilon$。将左槽换成 $J_t H(\delta M)$ 并令 $\delta\downarrow0$，右边的积分因 $f''$ 可积而趋于
$$
                     -D\int_0^\infty f''(M)dM=0 .
$$
左边恰为 (1) 末式的左端，所用常波近似与和式相同。于是 $\langle Z,\nu(1) Z\rangle=0$。

但在[径向表示 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/radial.md)上，$Z=\sqrt{\pi/2}\,d/\lambda$，$d\ne0$。条件位置 $\lambda y$ 中的 $y$ 均值零、方差一，令 $\rho_d$ 为按 $d/\|d\|$ 取的边缘概率。由反射和 Tonelli，
$$
     \langle Z,\nu(1)Z\rangle
        =\frac{\pi}{2}\|d\|^2\int\!\int_0^\infty
                     \frac{1-\cos(\lambda y)}{\lambda^2}
                                     d\lambda\,d\rho_d(y)
        =\frac{\pi^2}{4}\|d\|^2\int|y|d\rho_d(y)>0 .
$$
这就是矛盾。用到三端的地方只有 (2) 所引的质量微分型。本页没有把有限 Laurent 式视作一般三点函数的性质。
## 总量可以无穷

对[轨道归约](../orbit/average.md)所用的 $\sigma$ 有限不变测度，假设 $0<\int B_X(1)d\pi(X)<\infty$，此处 $B_X(r)$ 表迹二点。若 $K_*=0$，由[整锥损失 (12)](../orbit/deficit.md)，$B_X(r)=r^{-6}B_X(1)$ 对几乎所有中心成立。取满足此条件且 $1/n\le B_X(1)\le n$ 的中心集。条件可只在正有理 $r$ 上使用再取连续性，故该集可测，且由尺度换元严格不变。各集测度有限，至少一个集的迹平均为正。

在非零的这份限制上，归一为概率后仍有 $K_*=0$。例如[剩余群 (5)–(6)](../orbit/entropy.md)在标准部分上约化该中心投影，且全体迹虚时波在标准部分被剩余群固定。限制后仍然如此，几何伸缩在虚时点波上的期望为零，由归一 Gram 核 $(r+s)^{-6}$ 直接微分即可。因此递增图极限给限制后的零期望，与概率结论矛盾。这里用的是含中心增广网的分解，未对无限测度作总真空向量的假设。
