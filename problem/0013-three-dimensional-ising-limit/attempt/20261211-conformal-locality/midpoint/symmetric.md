# 两份磁预解式的对称剪切测度

固定一枚实际切线。采用[零纵向转移 (1)–(5)](endpoint.md)、[单磁谱界 (1)](../light/scalar.md)、06 [单位置零集 (2)](../../20261211-c4-06-exterior-response/scalar/atom.md#一枚位置)及[排除零长度 (1)](exclude.md)的候选前提。写
$$
        B(dy)=J^*\mu(dy)J,\qquad R_\lambda(N)=(N^2+\lambda)^{-1},
                     \qquad \lambda>0 .
$$
$B$ 是磁质量空间上总质量为恒等的正算子值测度，按横反射为偶。由单位置零集和排除零长度，有 $B(\{0\})=0$。下文把[零转移稿](endpoint.md)中只对 $N$ 正紧片给出的式子应用到未截断的另一枚磁预解式。

## 结论

对 $\lambda,\tau>0$，有一份实对称的局部有限剪切质量测度
$$
      d\Gamma_{\lambda,\tau}(M)=\frac1{2\pi}
                  \int_N R_\tau(N)\mathscr H(M,N,\lambda).
                                                                    \tag{1}
$$
$M>0$，测度绝对连续于物理剪切谱 $\rho_2$。此式先作 $\lambda$ 的分布测试，下面证明有唯一的实解析代表。对每个紧参数盒存在常数 $C$，使
$$
      \|\Gamma_{\lambda,\tau}\|_{\mathrm{TV}([D,2D])}
             \le C
           \begin{cases}
                D^{5/2},&0<D\le1,\\
                D^{2\beta},&D\ge1 .
           \end{cases}                                              \tag{2}
$$
其中 $\beta<3/4$。对 $s>0$ 有
$$
 \boxed{\begin{aligned}
   \langle R_\tau, A_{\sqrt s} R_\lambda\rangle
          &= \langle R_\tau,R_\lambda\rangle
                   -s\int_0^\infty \frac{d\Gamma_{\lambda,\tau}(M)}{M^2+s},\\
   \langle R_\tau,J^*\Lambda^2J R_\lambda\rangle
          &=2\int_0^\infty \frac{d\Gamma_{\lambda,\tau}(M)}{M^2}.
 \end{aligned}}                                                     \tag{3}
$$
设 $y>0$，记 $B_y=B(\{x:|x|>y\})$。则
$$
 \boxed{\qquad
       \langle R_\tau,B_y R_\lambda\rangle
                   =\int_0^\infty e^{-yM}d\Gamma_{\lambda,\tau}(M).
             \qquad}                                                \tag{4}
$$
所以该 Laplace 核与其对 $y$ 的负导数都在 $\lambda,\tau$ 上正半定，前者在 $y\downarrow0$ 时趋于预解式 Gram 核。剪切测度本身未必由此正半定。对固定 $\lambda,\tau$，两核在 $\Re y>0$ 全纯，在正实 $y\ge1$ 分别为 $O(y^{-5/2})$ 与 $O(y^{-7/2})$。

## 去掉磁质量截断

先在应力带 $M\in[D,2D]$ 和磁带 $N\in[L,2L]$ 上计算。允许第一槽乘任一模至多一的 $M$ 谱函数。对 $\lambda$ 取固定正紧片的光滑测试，对 $\tau$ 允许在正紧片的一份共同复邻域中。关键的一点是，两份高质量相近时不能把角系数的所有导数都按整段宽度 $D$ 支付。

记 $\delta_\pm=\alpha-1/2,\beta-1/2$，分别用于低端和高端，并写
$$
          c(L)=
          \begin{cases}
              L^{\delta_-},& L\le1,\\
              L^{-2+\delta_+},& L>1 .
          \end{cases}
$$
这是 $\mathbf1_{[L,2L]}R_\tau$ 的磁二次范数上盖。对[零转移稿 (3)](endpoint.md#沿角轨道移回)在 $v=0$ 作同一角轨道平均，此时用宽度
$$
                      d=\epsilon(1+D^2+L^2)^{-1}.
$$
以 $v'=1-w'$，$\lambda'=\lambda+v'M^2$ 标记平均后的参数，则
$k^2=w'\lambda'-v'N^2$ 一致留在正紧段。$\kappa$ 与 $\kappa'$ 的测试也都可取在紧段。与[横截面上盖 (4)](endpoint.md#横截面的质量上盖)相同，角窗归一化只付 $d^{-1}$，用 $\log(b'/b)/d$ 的 Fourier 积分拆分两端。两槽的体积、谱与点型代价，合起来至多为
$$
                  C_\psi \sqrt D\, c(L)(1+D+L)^{2+\beta}.           \tag{5}
$$
这里 $\psi$ 是 $\lambda$ 的测试，费用只取支持盒内固定阶半范数。还须乘定义 $\mathscr H$ 的两行系数代价。

* 若 $D\le1$，系数及其固定阶缩放导数至多 $C D^2/(1+L)^4$。确实在原参数上 $Q^2=(N^2+\lambda+M^2)^2/(4M^2)-N^2$，在所用 $\lambda$ 段上还可写为
  $$
          Q^2=\frac{((M-N)^2+\lambda)((M+N)^2+\lambda)}{4M^2}.
  $$
  在平均坐标 $(M/D,N/L,\log(b'/b)/d,k)$ 中，$\lambda=(k^2+v'N^2)/w'-v'M^2$ 及指定阶导数均有共同上盖。对 $\Delta$ 可直接用 $|\Delta|\le Q$ 和显式公式。与 (5) 相乘按 $L$ 求二幂和给 $C_\psi D^{5/2}$。
* 若 $D>1$ 且 $L\le D/4$ 或 $L\ge4D$，同一计算的系数代价为 $C D^2/(D+L)^4$。前一范围按 $L$ 求和至多 $C_\psi D^{1/2+\beta}$，后一范围至多 $C_\psi D^{1/2+\beta+\delta_+-2}$。
* 若 $D>1,\ D/4<L<4D$，把两质量段各切成单位小段 $[j,j+1)$、$[k_0,k_0+1)$。两行系数及其固定阶导数按**单位**质量坐标计，至多 $C/(1+|j-k_0|)^2$。这是因为 $Q^2\asymp 1+(M-N)^2$，而 $\Delta$ 的固定正阶导数有共同上盖。其余变量仍用上面的坐标。为在单位段内作张量展开，可先把界延至略大段，另以原质量段的谱投影乘回两槽。固定段差 $j-k_0$，用两份槽向量的二次范数在段号上作 Cauchy，不用把块数乘进 (5)。再对段差求和，所付常数有限。由 (5) 得 $C_\psi D^{1/2+\beta+\delta_+}=C_\psi D^{2\beta}$。

上述系数估计在紧支的其余测试上只需固定多阶，因而各次张量展开可统一取可和的上盖。[前页的复测度论证](stieltjes.md#静止转动和上盖)逐项适用。对每个应力质量带，允许以有限个磁质量带截断逼近 (1)，在全变差范数按 $\lambda$ 的分布测试收敛。对 $\tau$ 的复紧邻域亦然，故关于 $\tau$ 是局部全纯的测度值分布。以上同时证明了 (2) 的 $\lambda$ 测试版本。

## 对称性及解析代表

按 (2) 的测试版本，除以 $M^2$ 后在高、低两端都二幂可和。故在[零转移稿 (1)–(2)](endpoint.md)乘另一份预解式撤去磁质量截断，得 (3) 的分布式。截断可取光滑带窗，在上述共同估计中对磁槽只用二次范数，不必计入窗导数。左端的极限也由二次范数得到，因 $A_{\sqrt s}$ 是收缩，而 $J^*\Lambda^2 J R_\lambda$ 存在见[热余量](../light/formfactor.md#收敛与换元)。$A_{\sqrt s}$ 自伴且保持实结构，故第一式关于 $\lambda,\tau$ 为实对称。

这迫使 $d\Gamma$ 同样实对称，先在 $\lambda,\tau$ 取分布测试。具体任一差测度 $\eta$ 满足
$$
       \int |d\eta|/M^2<\infty,\qquad
       \int d\eta/(M^2+s)=0 \quad(s>0).
$$
先令 $s\downarrow0$ 得有限测度 $d\eta/M^2$ 的总质量为零，再相减得它的全部 Stieltjes 变换为零，由两次 Laplace 唯一性即得 $\eta=0$。在带上的有界 Borel 函数测试后这给同一分布的对称性。因此关于任一变量，在另一变量作固定阶分布测试后都有带常数 (2) 的一致全纯估计。

为说明同时取值，取内紧矩形并略扩，记 $B_D$ 为 (2) 的两段幂。先对某个模至多一的带测试作配对，记所得参数分布为 $G$。由刚才的全纯估计及 Cauchy 公式，某个固定整数 $m$ 及所有 $j\ge0$ 满足
$$
       \|\partial_i^j G\|_{H^{-m}}\le C B_D A^j j!,
                           \qquad i=1,2 ,
$$
在扩大盒内部取紧支 Sobolev 测试。确实先对未求导的那个变量用固定阶测试半范数，再在另一个变量上积分，Sobolev 嵌入足够。取在小盒上恒一、支在扩大盒内的光滑窗 $\chi_n$，其至 $n+m$ 阶导数满足 $\|\partial^k\chi_n\|_\infty\le C(Cn)^k$，$n\ge1$。可将中间盒指示与 $n+m$ 枚宽 $c/(n+m)$ 的光滑概率窗卷积，每个导数分给一枚。对 $\chi_n G$ 在全平面用乘积法则，得
$$
      \|\chi_n G\|_{H^{-m}}+\sum_i\|\partial_i^n(\chi_n G)\|_{H^{-m}}
                                      \le C B_D A_1^n n! .
$$
用 Fourier 权 $(1+|\xi|^2)^n\le 3^n(1+|\xi_1|^{2n}+|\xi_2|^{2n})$ 给 $H^{n-m}$ 上盖，故所有固定盒内的混合导数都满足实解析估计，常数对带测试一致。这一论证也给全变差范数中的实解析性。先在两变量以光滑近似单位取值，每次都是可数可加的带测度。由一阶导数上盖它们对带上的任意有界测试一致 Cauchy，故有全变差极限，且保持对 $\rho_2$ 的绝对连续性。各阶导数同理。于是 (1)–(3) 对每个正参数都成立。

## 位置尾与正性

对 (3) 首式作逆 Fourier，与[零转移稿 (2)](endpoint.md)相同。在 $y\ne0$ 上得到连续密度
$$
             \frac12\int M e^{-M|y|}d\Gamma_{\lambda,\tau}(M).
$$
在 $|x|>y>0$ 积分即得 (4)，绝对换序由 (2)。$B_y$ 非负且随 $y$ 递减，故 (4) 右边的核正半定，负导数同样。由 $B(\{0\})=0$ 的确有
$$
            \lim_{y\downarrow0}\int e^{-yM}d\Gamma_{\lambda,\tau}(M)
                                  =\langle R_\tau,R_\lambda\rangle .
$$
这里是 Abel 极限。高质量端 (2) 并未给整个测度有限。对正实大 $y$，在 $D\asymp1/y$ 两侧按几何级数与指数衰减分别求和即得所述两幂。特别 $R_\lambda$ 的位置分布有每个 $0<p<5/2$ 的绝对矩。式 (4) 所得矩阵正性不适合直接给逐 $M$ 的符号。
