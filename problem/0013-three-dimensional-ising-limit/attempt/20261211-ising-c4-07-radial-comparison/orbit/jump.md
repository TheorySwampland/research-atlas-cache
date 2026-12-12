# 固定传递动量下的两条 Cauchy 跳跃

Lacia，ising-c4-07。采用 [02 单纤维有理和式 (3)](../../20261211-ising-c4-02-entropy/balance/rational.md)、[其单纤维完整式 (1)](../../20261211-ising-c4-02-entropy/balance/vector.md) 中的 $u_X=0$、[本端质量波 (6)–(7)](fiber.md)。下文仍为候选。先用实动量核的源端导数直接得到 [02 二动量核 (2)](../../20261211-ising-c4-02-entropy/balance/high.md) 和 [wave 一阶导数 (1)](../wave/first.md) 的单纤维版本。再取两条 Cauchy 跳跃，恰好给 [chart 零点式 (4)](../chart/analytic.md) 的真实剪切行。不依赖高横动量等距、速度饱和或伸缩不变概率，也不要求 $dD_X$ 有密度。结论只及这一行及其反射，未替代该稿其余角动量结论。

## 记号和等式

取单条实际切线 $X$，令 $dD=d\rho_{2,X}$ 为真实剪切谱，$J_t,J_w:L^2(dD)\to\mathcal K_X$ 按等距归一。令 $z=iM$，在实动量公式中采用
$$
        [h(z)]_D=\frac12\int\{h(iM)+h(-iM)\}\,dD(M).
$$
有理式系数为实时相当于取实部。在 $p$ 为复参数时仍一律按所写的两点平均，不共轭 $p$。另记 $[u]_\pm=J_t^*u\pm iJ_w^*u$，此时所得系数属于 $L^2(dD)$。取 $q>0$ 固定，$p,r=p-q$ 为两个源参数。记
$$
 K_q(p)=\langle Z_p,\nu(q)Z_r\rangle,\qquad
 H_q(p)=\langle Z_p,\nu(q)Z'_r\rangle .
$$
$Z'_r=-v'_r$，只在 $\Lambda>0$ 读，在零谱上 $\nu(q)$ 为零。对 $p r\ne0$ 有
$$
 \boxed{\begin{aligned}
 K_q(p)
   &=\frac{q^2}4\left[\frac{z}{(q-z)(p-z)(q-p-z)}\right]_D,\\
 H_q(p)
   &=\frac{q^2}4\left[\frac{z}{(q-z)(p-z)(q-p-z)^2}\right]_D,\\
 \langle Z_p,\nu'(q)Z_r\rangle
   &=\frac{q}4\left[\frac{z(q-2z)}{(q-z)^2(p-z)(q-p-z)}\right]_D.
 \end{aligned}}                                                     \tag{1}
$$
末行只对中间测度乘子求导。真实剪切行满足
$$
 \boxed{\begin{aligned}
     [\nu(q)Z_{-q+iM}]_+(M)&=-\frac{q^2}{4(q-z)(q-2z)},\\
     [\nu(q)Z'_{-q+iM}]_+(M)&=-\frac{q^2}{4(q-z)(q-2z)^2}.
 \end{aligned}}                                                     \tag{2}
$$
此处 $M$ 是输出质量。审慎地说，对每个固定 $q>0$，先在 $\Re r<0$ 取关于 $r$ 全纯的逐质量版本，再对 $D$ 几乎每个 $M>0$ 代入所示参数。负行按 $z\to-z$。这没有把 $\nu$ 当作复平面上的有界算子函数。

## 仅用实动量

在共同交换谱先截去零长度和无穷长度两端。[质量波 (7)](fiber.md) 及 $|\nu(q)|\le \min(2,q^2\Lambda^2/2)$ 使 $K_q$ 的截断极限存在，即使 $p r=0$ 也如此。在轴端的连续性可直接展开 $Z_p=Z-v_p$，因为 $\nu(q) Z$ 为向量且 $v_p$ 在零点强连续。由楔反射与横反射复合的实结构，所需实动量配对均为实数。单独用楔反射的反线性及 $Z_p\mapsto Z_{-p}$，有
$$
     K_q(p)=K_q(q-p),\qquad
     \langle Z_p,\nu(q)Z'_r\rangle
             =-\langle Z'_{q-p},\nu(q) Z_{-p}\rangle .
$$
这些也可从 $\nu(q)^*=\nu(-q)$ 及单纤维的两反射换元直接推出。

在 [02 有理式 (3)](../../20261211-ising-c4-02-entropy/balance/rational.md) 取其 $s=p$，另两变量 $r=p-q$ 及 $q$，故
$$
 \begin{aligned}
  \langle v'_p,\nu(q)Z_r\rangle
   &=\frac{q^2}{4p}\left[
      \frac1{(p+z)^2}
         \left(\frac{r}{r-z}-\frac{q}{q+z}\right)\right]_D\\
   &=\frac{q^2}{4}\left[
             \frac{z}{(q-z)(p-z)^2(q-p-z)}\right]_D.
 \end{aligned}                                                      \tag{3}
$$
最后一步用 $r+q=p$ 并同时反转 $z$。由 $Z'_p=-v'_p$ 和第二个反射式，(3) 在 $q-p$ 的值就是 (1) 的 $H_q(p)$。沿 $p$ 求全导数，$K_q'(p)$ 等于 $H_q(p)$ 减 (3)。这恰为 (1) 首行的导数。该行的右端也连续过 $p=0,q$，因为 $|z/(p-z)|\le1$ 对实 $p$ 成立，另一分母在该轴附近离零，无穷质量处有 $O(M^{-2})$ 上盖。故仅能差同一常数。令 $p\to+\infty$，左端由 $\|\Lambda Z_p\|\,\|\Lambda Z_{p-q}\|$ 上盖趋零，右端由支配收敛趋零。这就定出常数。

现在对 (1) 首行求 $q$ 导数再加回 $H_q(p)$，即得末行。合法性可由 $|\nu'(q)|\le |q|\kappa$ 和 $\|\Lambda Z_p\|,\|\Lambda Z_r\|<\infty$ 直接验证。首行取两点平均后核为
$$
        \frac{M^2 q^2(M^2+p r-q^2)}
              {4(M^2+p^2)(M^2+r^2)(M^2+q^2)} ,
$$
即 [02 单纤维的核](../../20261211-ising-c4-02-entropy/balance/high.md)。特别保持 $p\ne0$ 送 $q\to0$，以 $q^2$ 除后按 $\Lambda$ 图连续性取极限，得
$$
               \|\Lambda Z_p\|^2=\frac12\int\frac{dD(M)}{M^2+p^2}.
$$
$dD=D_0\,dM$ 时，(1) 末行给 [wave 一阶公式](../wave/first.md)；也可直接由常密度下的首行沿 $q$ 求导并加 $H_q$。

## 在输出质量上取跳跃

把 (1) 的前两行关于 $p$ 延拓到开带 $0<\Re p<q$ 及开半平面 $\Re p<0$。左槽换为 $Z_{\bar p}$，右槽用 $r=p-q$。右侧的有理积分在两域内全纯。左侧以
$$
   Z_p=Z-v_p,\qquad
   v_p=J_t\frac{p^2}{N^2+p^2}-J_w\frac{Np}{N^2+p^2}
$$
理解，$N$ 为内部质量变量。$v_p$ 在任一半平面内为 Hilbert 值全纯函数，因正质量紧片上远离极点，高质量至多 $O(N^{-1})$。含一份 $Z$ 的配对先将 $\nu$ 或其伴随移到它上面。按实轴唯一性，(1) 的两行在上述两个区域成立。

在虚轴正段 $p=iM$ 比较从右减从左的分布跳跃。首行的左侧只有 $-\langle v_{\bar p},U(p)\rangle$ 有跳跃，其中 $U(p)=\nu(q)Z_{p-q}$ 对该段全纯。由两标签的系数，
$$
 -\langle v_{\bar p},U(p)\rangle
      =\frac12\int\left\{
        \left(\frac{N}{N+ip}-1\right)[U(p)]_+(N)
       +\left(\frac{N}{N-ip}-1\right)[U(p)]_-(N)\right\}dD(N).
$$
不要把远端的常数项单独拆出。只有第一项的 $N/(N+ip)$ 在 $N=M$ 处有跃度。其贡献为
$$
           -\pi i M\,[U(iM)]_+(M)\,dD(M).                          \tag{4}
$$
验证时先把 $M$ 限在正开区间的光滑紧测试内，取稍大的内部紧带。该带外两项的系数在 $L^2(dD)$ 内连续穿过虚轴，因而无跃度。带内 $U(p)$ 的标签读数在每个小复盒可有逐 $N$ 的全纯版本，任意更小盒中各固定阶导数的上确界有 $L^2(dD)$ 上盖。由 Taylor 级数和 Cauchy 估计对范数求和即得。奇异分母所在小盒内先以 $[U(iN)]_+(N)$ 代替 $[U(p)]_+(N)$，差被 $p-iN$ 整除，给无跳跃项。其余仅为
$$
       \frac1{N-M+i\epsilon}-\frac1{N-M-i\epsilon}
                    =\frac{-2i\epsilon}{(N-M)^2+\epsilon^2}
$$
的 Poisson 极限，先对 $dM$ 测试再对 $dD(N)$ 积分，证明 (4)。即使 $dD$ 奇异也成立。

(1) 首行右侧仅 $z=iN$ 时的 $1/(p-z)$ 有跃度，系数可在 $p=iN$ 代入，跃度为
$$
              \frac{\pi i M q^2}{4(q-iM)(q-2iM)}\,dD(M) .
$$
与 (4) 比较即得 (2) 首行。第二行只需令 $U(p)=\nu(q)Z'_{p-q}$，右端相应多一份 $(q-2iM)^{-1}$，证毕。

因此在真实剪切行上，随质量移动的这两条零点等式本身已经包含在实动量的压缩关系中。潜在的新约束主要在其余重数和其它自旋，或者来自不压缩的联合范数。
