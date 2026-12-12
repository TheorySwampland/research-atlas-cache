# 五个角频率在所有零轴的二次位置界

沿用[固定极点 (1)–(4)](../light/pole.md)、[磁余弦支撑 (2)](../light/scalar.md)、02 [热核传播 (1)](../../20261211-ising-c4-02-entropy/heat.md)、[角零点 (1)](../../20261211-ising-c4-02-entropy/front/angular.md)及 07 [正质量表示](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)等候选输入。另用 07 [乘子链式公式 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)在含磁列的扇区，下文单独说明这一传递。以下逐实际切线，允许各项上盖一致的切线列。

## 结论

记 $M$ 为质量，$S$ 为静止自旋，$\mathcal J=MS$，$J$ 专指磁嵌入。对 $R\ge2$ 置
$$
   c_R=(1-\mu(\cos Rx))J\left[\frac{R^2}{m^2+R^2}\right],
   \qquad \|(1+M)^{-m_0}c_R\|\le d_R,
   \qquad d_R\ge1 .                                                \tag{1}
$$
这里 $m$ 是磁质量变量，$m_0$ 任一固定非负整数。$\delta_+=\beta-1/2<1/4$。取两条任意未来零轴 $n,n'$，时间分量均为 $1/\sqrt2$。在 $n$ 的标架读 $b=p\cdot n$、横动量 $k$、$a=(M^2+k^2)/(2b)$、$E=1+a+b$ 和
$$
                 Q_n=b(Y^2+\Lambda^2),\qquad Y=i\partial_k .
$$
给定时空 Schwartz 测试 $f$。在 $n'$ 的标架以 $b'=p\cdot n'$ 定义归一波
$$
      w_{n'}=b'^2\widehat f(p)c_R/d_R,\qquad
      w_{n'}^0=\mathbf1_{|S|\le2}w_{n'} .
$$
这就是[极点稿](../light/pole.md#五份角频率)多作一次光向微分后的波。存在 $u_{n,n'}$，使对一切整数 $l\ge0$ 和 $0\le h<3/2$ 有
$$
 \boxed{\begin{aligned}
   \|E^l(w_{n'}-u_{n,n'})\|+\|E^l(w_{n'}^0-u_{n,n'})\|
       &\le C_{f,l} R^{\delta_+-1}/d_R ,\\
   \|\sqrt b\,(1+Y^2+\Lambda^2)^{h/2} E^l u_{n,n'}\|
       &\le C_{f,l,h,m_0}.
 \end{aligned}}                                                      \tag{2}
$$
常数与两轴的相对角无关，$u_{n,n'}$ 在 $|S|\le2$ 上精确等于 $w_{n'}^0$。修正允许随所测轴 $n$ 变化，**没有**直接在修正前的波上断言无界位置矩。$n=n'$ 时 $u_{n,n}=w_n$。

特别，令 $0\le g\le1$ 支在 $|y|>T\ge1$，$H_{n,g}=b\int g(Y+x)\mu(dx)$，则
$$
   \|H_{n,g}^{1/2} E^l w_{n'}^0\|
          +\|H_{n,g}^{1/2} E^l w_{n'}\|
              \le C\left(T^{-1}+ R^{\delta_+-1}/d_R\right).         \tag{3}
$$
由 $H_{n,g}\le\min(b,Q_n/T^2)$ 和 (2) 的 $h=1$ 即得。若 $f$ 的空间部分圆对称，(2)–(3) 适用于五份真实空间角频率各自的波，用 $n'$ 的有限 Fourier 求和逐一取出即可。特别在能量紧序列空间里，每一份都没有任一轴的远端光向动量。以下不假设不同轴的光线荷彼此对易。

## 转动的支撑性质

需要如下局部结论。若 $v\in\operatorname{Dom}M\cap\operatorname{Dom}\mathcal J$ 且 $\mathbf1_{\Lambda>T}v=0$，则
$$
                         \mathbf1_{\Lambda>T}\mathcal J v=0 .      \tag{4}
$$
这只说生成元一次作用后的支撑，未把静止自旋谱投影视为局部算子。

说明所用的奇扇区输入。取 07 [反向旋转 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md#记号及结论)、[各自搬运](../../20261211-ising-c4-07-radial-comparison/commutator/shear.md)和 02 [加权旋转 (1)](../../20261211-ising-c4-02-entropy/audit/mixed.md#结论)中的两端楔测试。三者在使用内部标架以前容许任意有界 Hermitian 局域元，双代表中搬运的是应力，乘在真空尾上的测试只需算子范数。把测试换成翻号奇部不改变两份支撑、各项图估计和模反射，翻号与 Poincaré 群及光面荷对易。按[逐条切线传递](../marginal/fiber.md#有限时间段的物理估计)采用保留中心权的一段有限时间，末端紧测试的应力真空上盖使用该段上的有界质量密度。此次在[内部式 (2)–(3)](../../20261211-ising-c4-07-radial-comparison/commutator/internal.md#外变量下的计算)选奇部即可，因[全扇区零壳排除](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)使相同的 $\mathcal J=bN+kB-aG_{\rm sh}$ 公式适用。奇部紧局域测试的复张成在奇空间稠密，用[共同图稠密性](../../20261211-ising-c4-07-radial-comparison/wave/product.md#内部测试的图稠密性)先作小群卷积及推进 Gaussian，再按[向量式拆回](../marginal/fiber.md#先拆回向量式)保留中心与 $b,Y$，选共同纤维后换回指定切线。07 [幂稿的测试递推](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#只在一端作图逼近)用于这组测试时不含调和应力波 $Z_p$，给出本页所需的链式公式。这也给[双径向反测](../marginal/rotation.md#所用输入)提及的含磁列版本所用的共同测试条件。以上仍以所引物理图估计为候选前提。

为证 (4)，取任意实光滑紧支 $0\le h_0(x)\le x^2$，记 $H=\mu(h_0)$。若 $q$ 光滑紧支于 $(T^2,\infty)$，则 $q(H),q'(H),q''(H)$ 都消去 $v$。在 07 幂稿的稠密测试 $z$ 上，
$$
 \mathcal J q(H)z
   =q(H)\mathcal J z+q'(H)(\mathcal J H z-H\mathcal J z)
                        -\tfrac12 q''(H)[H,[\mathcal J,H]]z
$$
在 $\operatorname{Dom}M$ 的反对偶中成立，二重交换子为实乘子。与 $v$ 配对得零，左端等于 $\langle q(H)z,\mathcal J v\rangle$，先按质量、自旋共同截断即可。于是 $q(H)\mathcal J v=0$。取 $h_0\uparrow x^2$，由共同谱有界收敛及 $\mu(x^2)=\Lambda^2$ 得 (4)。这一证明与 07 [转动保持支撑](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md#转动保持该支撑)相同。

## 截去极点的余弦尾

置 $\nu_R=1-\mu(\cos Rx)$。对 $\Re s>0$ 令 $C(s)=\nu_R J[R^2/(m^2+s^2)]$。先用单个指数 $1-\mu(e^{iRx})$，另一指数用横反射。在 $\Re s\ge R/4$ 有
$$
                          \|C(s)\|\le C R^{\delta_+}(1+|s|/R)^d .
$$
整数 $d$ 可固定。由[磁质量累积](../light/scalar.md#磁质量)，$m\le2|s|$ 时用 $|m^2+s^2|\ge(\Re s)^2$，余段用 $O(R^2/m^2)$。先限制在任意有限自旋及正紧质量带。在 $|j|\ge3$ 上按[角零点](../../20261211-ising-c4-02-entropy/front/angular.md#零点)除以
$$
    \left(\frac{s-R+i\operatorname{sgn}(j) M}
                    {s+R/2+i\operatorname{sgn}(j) M}\right)^{|j|-2}.
$$
因 $\Re s=R/4$ 线上模一，除后再除 $(1+s/R)^{d+1}$ 作最大模，在整个截断上仍有同一常数的多项式上盖。无穷半圆先固定截断再放大，逐谱点零点的取法同[固定极点稿](../light/pole.md#近零输出质量的静止自旋)。在 $s=R/2+i\tau$ 或 $s=R$，分式模平方距一至少为 $c/(1+(\tau/R)^2+(M/R)^2)$，后者取 $\tau=0$。把幂乘回，解除截断，连同低行及横反射得任意整数 $j_0\ge0$ 的
$$
  \left\|(1+M/R)^{-2j_0}(1+|S|)^{j_0} C(s)\right\|
       \le C_{j_0} R^{\delta_+}(1+|\tau|/R)^{d+1+2j_0}.             \tag{5}
$$
在 $s=R$，$M\le R/4$ 时高行还可多取 $M/R$，因分式模至多 $2M/(3R)$，除掉一次幂后余幂仍吸收 $|j|^{j_0}$。在 $M>R/4$ 多用一份 $(1+M)^{-1}$。于是
$$
       \|(1+M)^{-2j_0-1}(1+|S|)^{j_0}
                       \mathbf1_{|S|>2}c_R\|
                    \le C_{j_0}R^{\delta_+-1}.                     \tag{6}
$$

选 $\eta$ 实偶光滑，$[-1/2,1/2]$ 为一，$[-1,1]$ 外为零。对 $T\ge1$ 定义
$$
    c_{R,T}=\nu_R J\left[
              R\int_0^\infty \eta(t/T)e^{-Rt}\cos(tm)\,dt\right].
$$
由[余弦支撑](../light/scalar.md#长度支撑)和 $\nu_R$ 与 $\Lambda$ 对易，$c_{R,T}$ 支在 $\Lambda\le T$。原点处偶延拓有尖点，可在时间变量作偶近似单位卷积，质量侧乘一致有界且逐点趋一的因子，原变换由分部得 $O_{R,T}((1+m)^{-2})$，故能按磁质量范数去卷积，支撑也由谱闭性恢复。

令 $\zeta(t)=\mathbf1_{t>0}(1-\eta(t/T))e^{-Rt/2}$，$\widehat\zeta(\tau)=\int e^{i\tau t}\zeta(t)\,dt$。则
$$
      c_R-c_{R,T}=\frac1{2\pi}\int
         \widehat\zeta(\tau)\frac{R/2+i\tau}{R} C(R/2+i\tau)\,d\tau .
$$
对每个固定 $d'$ 有 $\int|\widehat\zeta(\tau)|(1+|\tau|/R)^{d'}d\tau\le C_{d'}e^{-cRT}$，按 $Rt$ 为变量作分部即可。由 (5) 对任意 $j_0$，
$$
   \|(1+M)^{-2j_0}(1+|S|)^{j_0}(c_R-c_{R,T})\|
                        \le C_{j_0}R^{\delta_+}e^{-cRT}.            \tag{7}
$$
这一步保证截去余弦尾后仍能在质量磨光的波上取任意次 $\mathcal J$。只用原极点在低质量段的有限自旋近似未必保持这项域性质。

## 质量窗与长度矩

对偶 Schwartz 函数 $\varphi$、$\sigma>0$ 及固定 $j_0\ge0$，令
$$
       v=(\mathcal J/\sigma)^{j_0}\varphi(M/\sigma)c_R/d_R,
                \qquad \sigma_0=\min(1,\sigma).
$$
对任意 $h\ge0$ 有某个固定整数 $m_1$ 和有限阶 Schwartz 半范数，使
$$
           \|(1+\sigma_0\Lambda)^h v\|
                  \le C(1+\sigma)^{m_1}\|\varphi\|_{\mathcal S_{m_1}} .
                                                                    \tag{8}
$$
普通范数由 (1)、(6) 得到，因 $(\mathcal J/\sigma)^{j_0}=(M/\sigma)^{j_0} S^{j_0}$。任意 $T\ge1$，用 $c_{R,T}$ 代 $c_R$，并将 $\varphi$ 的余弦原像乘 $\eta(\cdot/T)$。由 (1)、(6)、(7) 及余弦原像的 Schwartz 快降，两次替换在普通范数中总费用至多
$$
               C_N (1+\sigma)^{m_2}\|\varphi\|_{\mathcal S_{m_2}}T^{-N}
$$
对任意 $N$，允许 $m_2$ 随 $N$ 增大。由 02 [热核传播 (1)](../../20261211-ising-c4-02-entropy/heat.md#内部传播)及 07 [热核到余弦波的推导](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md#质量波的有限速度)，$\cos(tM)$ 将 $\Lambda\le T$ 的波送到 $\Lambda\le T+|t|$。因此替换后的波在取 $\mathcal J$ 以前支在 $\Lambda\le T+T/\sigma$。截断的质量乘子是偶 Schwartz，故由 (5)、(7) 各阶 $\mathcal J$ 作用后仍在 $\operatorname{Dom}M\cap\operatorname{Dom}\mathcal J$。逐次用 (4)，该支撑一直保持。最后 $T+T/\sigma\le2T/\sigma_0$，对 $T$ 二幂求和得 (8)。

## 换轴而不除质量

写 $n'=A n+B\bar n+C e$，$n\cdot\bar n=1$，$e$ 为单位空间横轴。$A,B,C$ 一致有界，且 $2AB=C^2$。于是
$$
    b'=A b+B a-C k,\qquad
    \cos\phi-1=-\frac{BM^2}{bb'},\qquad
    \sin\phi=\pm\frac{M(Cb-Bk)}{bb'} .
$$
$\phi$ 是两个适配标架在静止系的角差。第一份角公式取 $n\cdot n'=B$，第二份取 $p,n,n'$ 三列行列式。正负按换轴相位的约定固定，使第 $j$ 行因子为 $e^{ij\phi}$。置 $c=\cos\phi-1$，$s=\sin\phi$。对 $|j|\le2$ 有恒等式
$$
       e^{ij\phi}=1+i j s+j^2 c+
          \tfrac i3 j(j^2-1)s c+\tfrac16 j^2(j^2-1)c^2 .
$$
令 $\sigma=\sqrt b,\ x=M/\sigma,\ y=k/\sigma$，则
$$
     a=(x^2+y^2)/2,\quad b'=A b+B(x^2+y^2)/2-C\sigma y,
        \quad H=\pm(C\sigma-B y).
$$
把上式乘 $b'^2$，在每一行将 $x j$ 写成 $z=\mathcal J/\sigma$。所得多项式为
$$
        B_0=b'^2+i b'H z-B b'z^2
                 -\tfrac i3 BH z(z^2-x^2)+\tfrac16 B^2z^2(z^2-x^2).
                                                                    \tag{9}
$$
在 $n$ 标架定义 $u_{n,n'}=B_0\widehat f(p)c_R/d_R$，所有行都用这个多项式。低五行精确相同。高行用 $|B_0|\le C b'^2(1+|S|)^4$，由 (6) 及 $db\,dk/b$、$\widehat f$ 快降即有 (2) 首行。在 $b\le1$ 处，$dk=\sqrt b\,dy$，$a\ge y^2/2$，$b'\le E$，故小 $b$ 无需另设正下界。

对 (9) 中的每个 $z^{j_0}$，将其余系数连同 $E^l\widehat f$ 看作 $x$ 的偶 Schwartz 函数。它和对 $y$ 的任意固定次导数的各个固定阶半范数都由 $C_N(1+b+|y|)^{-N}$ 控制，因为 $a+b=(x^2+y^2)/2+b$。因此在固定 $b,y$，由 (8) 及 $Y=i\sigma^{-1}\partial_y$，可对 $\sigma_0\Lambda$ 及 $\sigma_0 Y$ 分别取任意整数阶，仍有这些快降上盖。两者强对易，取任意实 $h\ge0$ 给
$$
       \|(1+Y^2+\Lambda^2)^{h/2}E^l u_{n,n'}(b,\cdot)\|_{L^2(dk;\mathcal K)}^2
                      \le C_N \sqrt b\,\sigma_0^{-2h}(1+b)^{-N}.
$$
此处 $Y$ 是整条 $k$ 轴上的导数，先按 $y$ 作普通二次积分。再乘 $b$ 按 $db/b$ 积分，零端只需 $h<3/2$。这证明 (2)。

**边界。** $h>1$ 控制的是质心和整份概率的标准差，并不自动给出概率在横位置的 $2h$ 阶矩。这里尚未把 (3) 变成物理面梯度的位置上盖，亦未证明低能紧性。
