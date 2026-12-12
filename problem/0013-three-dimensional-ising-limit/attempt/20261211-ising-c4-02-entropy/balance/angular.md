# 扣除剪切主项后的全自旋余项

ising-c4-02，Lacia。候选稿。引用 ising-c4-07 的[任意输出自旋](../../20261211-ising-c4-07-radial-comparison/global/angle.md)及[固定总动量插值](../../20261211-ising-c4-07-radial-comparison/global/residue.md)为上游，另用[逐纤维能量和式](energy.md)。本页在 $\sigma$ 有限不变测度上使用这些式子，明确何处仍有全轨道有限范数。对任意输出的因果限制也沿用该端候选证明，本页只处理伸缩、质量权和截断的变化。

## 结论

取[混合稿](mixed.md)中伸缩不变的 $m$，$\int\sqrt b\,dm<\infty$。对每个 $r\ne0$ 定义
$$
    N_r=\nu(r)Z,\qquad
    W_r=\frac{r^2}{M^2+r^2}(v_r-2r v'_r),\qquad
    Y_r^\natural=\frac{r^2}2\kappa Z_r+W_r .
$$
$Y_1^\natural$ 正是[能量稿](energy.md)的 $Y^\sharp/2$。按单纤维先相加，才取直积分。由能量稿和换元，$N_r,Y_r^\natural$ 都是整个内部空间的向量，且
$$
      \|(M^2+r^2)^{1/2}N_r\|^2,\quad
      \|(M^2+r^2)^{1/2}Y_r^\natural\|^2
                             \ \le\ 2B|r|^3 .                     \tag{1}
$$
对 $r<0$ 使用横向反射。$B=\int_S\Re\langle Z_X,\nu_X(1) Z_X\rangle dm$。

在 $M>0$、翻号偶的内部表示取 $L^2(dM;\mathcal V)$，$\mathcal V_j$ 是静止自旋 $j\in\mathbb Z$ 的重数空间，$P_j$ 为投影，$\mathfrak r$ 为横向反射，$P_j\mathfrak r=\mathfrak r P_{-j}$。采用 [07 的标架约定](../../20261211-ising-c4-07-radial-comparison/global/angle.md)，取
$$
     R(r,M)=\frac{r-iM}{r+iM},\qquad
     F_j(r,M)=1-(-1)^jR(r,M)^j-
                         \frac{2jr(jr-iM)}{r^2+M^2}.
$$
存在固定 $a_j\in\mathcal V_j$，$j\ge2$，使
$$
 \boxed{\quad
     P_jY_r^\natural-R(r,M)^jP_j\mathfrak r N_r
                       =F_j(r,M)a_j\qquad(j\ge0).
 \quad}                                                             \tag{2}
$$
$j=0,1$ 时右侧为零。负自旋的式子对 $-r$ 用横反射即得。系数有精确的加权上盖
$$
 \boxed{\quad
         \frac{2\pi}{3}\sum_{j\ge2}
             j(j-1)(j+1)(3j-2)\|a_j\|^2\le 4B .
 \quad}                                                             \tag{3}
$$
本页只给正质量部分的式子，未假定其它子空间没有质量零谱。若 $B=0$ 则这些系数全零；反向未证明。

## 平滑中心截面

全空间按 $m$ 积分的 Poincaré 群和几何伸缩仍为强连续酉表示，见[截锥判据](cone.md)。单位伸缩和 Lorentz 群在开未来类时动量上作用传递。于是 [07 任意自旋稿](../../20261211-ising-c4-07-radial-comparison/global/angle.md)的 Mackey 表示完全适用，外部变量为 $db\,dv/b$，内部为 $dM$，$U_a f(M)=\sqrt a f(aM)$。这不要求存在平方可积的全空间真空。

令 $\xi$ 是 $S$ 上有界实函数，支于有限测度紧集。取 $h\in C_c^\infty(\mathbb R;\mathbb R)$，置
$$
           \zeta(X)=\int h(t)\xi(\sigma_tX)\,dt .
$$
则所有伸缩导数都同样属于 $L^2(m)\cap L^\infty(m)$，只将 $h$ 换为相应导数并改变符号。真空截面 $\Omega_\zeta=(\zeta(X)\Omega_X)_X$ 有限。三种应力波作用于此截面时都有从 $L^2(dM)$ 出发的有界质量嵌入，记 $J_{j,\zeta}$。由 Cauchy，
$$
 \begin{aligned}
   \|J_{j,\zeta}f\|^2
     &\le \|h\|_1\int |\xi(Y)|^2\,dm(Y)
          \int |h(t)|\,\|J_{j,\sigma_{-t}Y} f\|^2\,dt\\
     &\le C_h \|\xi\|_{L^2(m)}^2\|f\|_{L^2(dM)}^2 .
 \end{aligned}
$$
首行按二重积分读。第二行由[有限窗质量上盖 (3)](ward.md)。$\zeta$ 的每个固定阶伸缩导数也成立。$J_{j,\zeta}$ 与 $M$ 交织，故在 $dM$ 表示中是乘一份本质有界的重数向量。尤其剪切的 $P_2 J_{t,\zeta}$ 记为 $h_\zeta(M)$，并有 $P_2 J_{w,\zeta}=i h_\zeta(M)$。此处 $h_\zeta$ 不必在质量上常值。

## 有限中心截面上的因果限制

取两份应力作用于 $\Omega_\zeta$ 的交换子向量分布。在外部类时总动量固定正紧片上，用上面的表示取任意固定重数方向。以下三点核对将 07 的任意自旋稿用于这些向量。

* 每一应力能量估计按纤维积分，右端乘 $\|\zeta\|_2$。共同平移窗取 Fourier 变换在总动量紧片上为一，给差变量的向量值温和分布，取值于该片的二次空间。对总动量 $p$ 的伸缩群导数，除差变量的群导数以及量纲、测度因子外，还多出把 $\zeta$ 换成其伸缩导数的同类向量。故所有群导数局部平方可积，温和分布估计的阶数按固定阶导数选取。Lorentz 方向不引入标签导数。按该稿的 Sobolev 论证得到光滑 $p$ 版本。
* 固定 $M$ 的静止系分裂、转动谐波以及沿输入虚度的管内限制只用 Lorentz 协变。在正质量紧片上的统一阶数按[有限窗色散](dispersion.md)处理，不以伸缩将每个 $M$ 强行换成一。
* [有限窗通量](ward.md)的两端局域有界测试配对可乘任意有界中心权，先对时间长度一的区间成立。对任一给定底点 $X$，这在 $\sigma_tX$ 的几乎每个 $t$ 上给选择的测试。对全 $m$ 由 Fubini 及不变性得到同一测试的恒等式。这里可用共同可数表，或直接在带光滑中心权的截面上积分。两侧的有界型和应力测试的能量界在此类截面上仍成立。故按 07 的小角平均及时间磨光，外端可换成任意光滑正质量波包，另一端可取真应力窗作用于 $\Omega_\zeta$。右端仍是对应的逐纤维 $H_g$。纵向截断的共同谱上盖使用上节 $J_{j,\zeta}$ 的有界性。更直接地，将同一空间先限在 $\zeta$ 的支撑上，另乘尺度稍宽的平滑中心截面在该支撑恒一，以使上述有界测试各自真空向量和流向量均可积。

于是得到 07 的逐侧多项式输入，惟 $j=2$ 时要保留真实剪切方向。其产生的显式单侧项为 $h_\zeta(M)r^3/(r+iM)$，反向同样。它只依赖输出质量和一枚动量。按[有理稿 (1)](rational.md)的逐侧消去，把该条式子的首个系数改成 $h_\zeta(M)$，无需修改其余运算。其余 $j$ 不出现这个真空项。

## 余项和截面极限

按 [07 固定总动量稿 (1)–(6)](../../20261211-ising-c4-07-radial-comparison/global/residue.md)在每一正紧质量带降次。所需的实动量增长界由[零动量稿 (2)](zero.md)乘 $\|\zeta\|_2$，任意固定正阶的 $v_r$ 参数导数界由 $J_{*,\zeta}$ 的有界性。$j\ne2$ 的各步均不需同一伸缩频率，只在最后识别质量无关性时才使用伸缩。$j=2$ 时从逐侧有理式在 $q\to0$ 的关系中出现
$$
        -h_\zeta(M)\frac{r^3}{(r+iM)^3} .
$$
这恰是 $-P_2(\zeta W_r)$，因 $P_2(\zeta v_r)=h_\zeta r/(r+iM)$。其余另一极点的系数乘 $F_2(r,M)$，见该稿 (1) 对 $j=2$ 的恒等式。故对全部 $j\ge0$，
$$
       P_j(\zeta Y_r^\natural)-R(r,M)^j P_j\mathfrak r(\zeta N_r)
                        =F_j(r,M)a_{j,\zeta}(M).                   \tag{4}
$$
正质量紧片上 $a_{j,\zeta}$ 局部平方可积，可逐个重数方向处理再合并。确实 $F_j$ 对 $j\ge2$ 在固定 $r$ 的实质量上除了有限个点以外不为零，避开零点可从左边除出，补片可另选 $r$。对 $j=0,1$ 右边为零。

取 $0\le\xi_n\uparrow1$ 是有限测度紧集的指示，$h$ 固定为非负、积分一。则 $\zeta_n\to1$，由 (1) 使 (4) 左侧对每个 $r\ne0$ 在全质量二次范数中收敛。先用 $r=1$ 在各正质量紧片中除出极限 $a_j(M)$，必要时用另一 $r$ 补片。由此任意固定 $r$ 的等式都使用同一系数。伸缩时有
$$
             U_a N_r=\sqrt a\,N_{r/a},\qquad
             U_a Y_r^\natural=\sqrt a\,Y_{r/a}^\natural
$$
于整个不变直积分。故 $a_j(aM)=a_j(M)$ 在 $dM$ 下几乎处处成立。对数坐标中分布的平移不变性给常向量 $a_j$，得 (2)。

## 加权常数

在正质量上定义酉
$$
                    \mathcal R=\sum_{j\in\mathbb Z}
                                  R(1,M)^jP_j\mathfrak r .
$$
它与质量强对易。由 (1)，$Y_1^\natural-\mathcal R N_1$ 的能量至多 $8B$。正负自旋按 $r=\pm1$ 和横反射贡献相同。令 $w=(iM-1)/(iM+1)$，则
$$
      (1+M^2)F_j(1,M)
                   =-2j(j-1)+4\sum_{n=1}^{j-1}(j-n)w^n .
$$
由 $M=\tan\theta$，在全实轴积分再取一半，得
$$
 \int_0^\infty(1+M^2)|F_j(1,M)|^2\,dM
    =\frac{\pi}{2}\left(4j^2(j-1)^2+16\sum_{n=1}^{j-1}n^2\right)
    =\frac{2\pi}{3}j(j-1)(j+1)(3j-2).
$$
这就证明 (3)。在真实的两剪切标签所张成的单纤维子空间中，$j=2$ 部分的 $a_2$ 是 $u_X$ 乘剪切正自旋向量再除八的直积分表示，见 (1) 后的扣除。该分量对 (3) 的贡献等于 $\pi D_u/8$，与[能量稿 (3)](energy.md)相符。

**仍缺。** (3) 是余项向量的能量控制，未由它证明余项为零或 $B=0$。也没有将任意角动量和沿未知质量零部分延拓。
