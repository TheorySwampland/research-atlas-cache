# 单磁质量的条带内函数

ising-03，Lacia。版本 1，2026-12-12 UTC。取任意实际切线和[法向导数稿的标准部分](current.md#磁质量的标准部分)，假设 $\rho_{\rm s}\ne0$。用[联合谱条带 (2)](rapidity.md#谱测量的逐点条带界)及其候选输入，另用 08 [零轴 Weyl 表示 (2) 前](../../20261211-ising-c4-08-even-spectrum/parabola.md#几何生成元)和 02 [标量外部变量 (1)](../../20261211-ising-c4-02-entropy/scalar.md#表示)，所读 Git blob 为 `a57778a6c`, `fc5bd9909`。在单条切线上用几何伸缩的地方改为标准部分的**整锥模群**，下文给具体核验。不要求真空在整个未来锥分离，不取切线平均。

## 结论

令 $w(x)dx=d\rho_{\rm s}$，$x=\log m$。存在可分 Hilbert 空间 $\mathcal N$、其上的共轭 $\mathfrak c$ 和 $0<\Im z<\pi$ 上 $\mathcal N$ 值解析收缩 $n(z)$，使其两边界值几乎处处满足

$$
       \|n_0(x)\|=\|n_\pi(x)\|=1,\qquad
       n_\pi(x)=-i\mathfrak c n_0(x).
$$

在联合谱条带稿和法向导数稿使用的 $d_\theta$ 中有

$$
     \boxed{\displaystyle
           e^{-d_\theta(x,\eta)}=\|n(x+i\theta)\|^2
                     \qquad(0<\theta<\pi).}                        \tag{1}
$$

每个 $\theta$ 在 $(x,\eta)$ 上取几乎处处值。特别它独立于两枚无量纲动量。实轴的法向损失为

$$
 \boxed{\begin{aligned}
 b(x)&:=\lim_{\theta\downarrow0}
                 \frac{1-\|n(x+i\theta)\|^2}{\theta}\\
     &=\int_{\mathbb R}
         \left(\frac{\|n_0(x)-n_0(x+t)\|^2}{2\pi(\cosh t-1)}
             +\frac{\|n_0(x)+i\mathfrak c n_0(x+t)\|^2}
                       {2\pi(\cosh t+1)}\right)dt .
 \end{aligned}}                                                     \tag{2}
$$

等式在几乎处处 $x$ 成立，右边允许正无穷。若 $n$ 不为常向量，则 $b(x)>0$ 几乎处处。这里 $n$ 是磁**质量**的内函数，勿与[真长度乘子](parabola.md)混同。

## 模群坐标

在整锥标准部分的正质量空间取 02 的旧坐标 $4\alpha b=m^2+k^2$，本节 $b$ 表纵向动量，区别于 (2) 的函数。标准部分约化全部平移、Lorentz 群，模群 $U_t=e^{itD}$ 与 Lorentz 群对易，且对全平移生成元按正倍率 $e^t$ 伸缩。模共轭 $J_+$ 与上述两个酉群对易，作为反酉保持物理动量的实谱投影。

按 08 的 Weyl 分解，空间有外因子 $L^2(db\,dk/b)$，横向零旋转在 $k$ 作 $b$ 倍平移，推进在 $b$ 作倍率平移。将 $U_t$ 中的外部作用 $f(b,k)\mapsto e^{t/2}f(e^t b,e^t k)$ 剥去，剩余酉与 $b,k$ 的谱及两类平移对易，因此只在内部作用。该内部群把质量 $m$ 乘 $e^t$。对 $(\log m,U_t)$ 的内部部分再作同一重数版 Weyl 分解，得 $L^2(dx;\mathcal N)$，群为 $x\mapsto x+t$。$J_+$ 在 $(b,k,x)$ 上是逐点的固定共轭 $\mathfrak c$。确实它保持这些实谱，且对易的零旋转、推进和伸缩把重数空间上的可测共轭搬到相同的共轭，用有理参数和平移连续性去掉三个变量。将 $(b,k)$ 换成 $\eta=(u,v)=(b/m,k/m)$，以 $e^{x/2}$ 补体积因子，即得

$$
 \mathcal H_{\rm s}^{m>0}=L^2(dx\,d\eta;\mathcal N),\quad
              d\eta=du\,dv/u,\qquad (U_t f)(x,\eta)=f(x+t,\eta).
$$

单磁嵌入投到标准部分后，依物理平移谱是逐动量的向量乘法。零旋转和推进对易性同样使向量在原外部因子上为常数。由 $w$ 的定义，存在 $a(x)\in\mathcal N$ 使 $\|a(x)\|^2=w(x)$，且[实指数窗](current.md#磁质量的标准部分)的表示为

$$
       \xi(x,\eta)=
          \frac{e^{x/2}a(x)}{1-i e^x c(\eta)},\qquad
       c(\eta)=u+(1+v^2)/(4u).
$$

这里只在有正质量的标准部分平凡化。$\xi$ 和条带上的 $U_z\xi$ 都在此部分。

## 解析向量和外函数

对几乎处处 $\eta$，$\xi(\cdot,\eta)$ 关于 $x$ 的 Fourier 变换及其乘 $e^{-\pi\omega}$ 后的向量均平方可积，因 $\xi\in\operatorname{Dom}e^{-\pi D}$。逆变换给 $\mathcal N$ 值解析函数 $q_\eta(z)$，两水平边界分别为 $\xi(x,\eta)$ 和 $\mathfrak c\xi(x,\eta)$。具体每条内线的 Fourier 变换为 $e^{-\theta\omega}\widehat\xi(\omega,\eta)$，上下边界有强二次极限，内带各阶导数由指数权得到。于是

$$
          a(z)=e^{-z/2}(1-i e^z c(\eta))q_\eta(z)
$$

不依赖 $\eta$，下边界是 $a(x)$，上边界是 $-i\mathfrak c a(x)$。为验证唯一性，可先乘 $e^{-z^2}$。所得函数在闭条带各水平线有一致二次上盖及强二次边值，两个 $\eta$ 的差函数两边皆零。对此类函数，取 $x$ 上 Fourier 变换，Cauchy–Riemann 方程在每个紧频带上给一阶方程 $\partial_\theta\widehat q=-\omega\widehat q$，边值唯一性即得相等。上边界的相位 $-i$ 来自 $e^{-i\pi/2}$。

联合谱密度 $v_\theta$ 即 $\|q_\eta(x+i\theta)\|^2$。由[联合谱界 (2)](rapidity.md#谱测量的逐点条带界)有

$$
               \|a(x+i\theta)\|^2\le
                          \exp(P_\theta*\log w)(x).
$$

可先取可数有理高度，再用两边的连续性得到开带内处处成立。取零点自由的标量解析函数 $o$，对数模为 $\frac12 P_\theta*\log w$，对数的虚部在中线为零。前式为实调和函数，关于中线对称，故可在单连通条带取所需谐共轭。于是 $o(x+i(\pi-\theta))=\overline{o(x+i\theta)}$。

为明确边界，先把 $\log w$ 写成两个非正函数之差，分别作上述指数，得到两个有界标量解析函数之商。有界解析函数在两边几乎处处有竖直极限，直接对其实虚部用内缩条带的 Poisson 公式，边值取有界弱星聚点，指数尾允许送到全带，最后由 Poisson 近似单位得到。两份边值模由其对数的 Lebesgue 点极限给出，均非零。故 $|o_0|^2=w$ 几乎处处，$o_\pi=\overline{o_0}$。向量 $a$ 也有几乎处处竖直极限，由 $e^{-z^2}a(z)$ 的二次边值 Poisson 表示和向量值近似单位即可。于是 $n=a/o$ 是具有所述两边界值的解析收缩，且有 (1)。

## 两边界的平方差

写 $\mu_\theta$ 为两份实轴上的概率，按边界 $0,\pi$ 分别有密度

$$
     k_\theta^0(t)=
       \frac{\sin\theta}{2\pi(\cosh t-\cos\theta)},\qquad
     k_\theta^\pi(t)=
       \frac{\sin\theta}{2\pi(\cosh t+\cos\theta)} .
$$

对固定 $x$，相应两轴上的向量函数为 $V(t,j)=n_j(x+t)$。则 $n(x+i\theta)=\int V\,d\mu_\theta$，由有界性及逐分量 Poisson 公式。两边向量为单位长度，故

$$
   1-\|n(x+i\theta)\|^2
     =\tfrac12\iint\|V(s,j)-V(t,l)\|^2\,
                         d\mu_\theta(s,j)d\mu_\theta(t,l).
$$

在 $n_0$ 的任一强 Lebesgue 点，第一份轴上 $|s|<\epsilon$ 的向量按该权集中到 $n_0(x)$。在双积分保留一端属此段、另一端属其补集的两种次序，除以 $\theta$ 后用 Fatou，再送 $\epsilon\downarrow0$，得到 (2) 右边作为下极限的下盖。若该式有限，方差至多为以 $n_0(x)$ 为中心的均方差。两核除以 $\theta$ 后在小正 $\theta$ 一致由各自极限核的固定常数倍支配，故得到相同上极限。若无限则下盖已足够。并且对于几乎处处 $x$、$0<\theta<\pi/4$，有

$$
        0\le 1-\|n(x+i\theta)\|^2\le C\theta\,b(x).
$$

若一处满足 (2) 且 $b(x)=0$，两边几乎处处都等于同一个向量，Poisson 公式给 $n$ 恒定。这也给出了非恒定时的严格结论。
