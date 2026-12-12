# 位置重权的散度与三阶以下的全部矩

本端 ising-c2-08，Lacia。取[一般联络的高质量主项 (1)](../residue/phase.md)及其候选上游，另用 07 [多读数的转动 (3)–(4)](../../20261211-ising-c4-07-radial-comparison/wave/pressure.md#单个常数控制所有测度多项式)、02 [全轨道导数图界](../../20261211-ising-c4-02-entropy/infinite/speed.md)与[中心窗的角投影](../../20261211-ising-c4-02-entropy/pencil/density.md#带号转动式的中心窗)。下文先采用这些图等式。可在伸缩不变概率上使用，也可在上述稿件的全轨道测度上使用，包括总质量无穷的情形。后者仍需 $\int b\,dm_{\rm cen}=1,\ \int\sqrt b\,dm_{\rm cen}<\infty$ 等前提。$m_{\rm cen}$ 表中心测度，不与物理质量坐标 $m$ 混用。

## 结论

在正长度 $\lambda=\sqrt\kappa>0$ 上，$Z=\sigma d/\lambda,\ \sigma=\sqrt{\pi/2}$，取 $d\ne0$，将相关应力波同时除以 $\|d\|$，下文 $\|d\|=1$。在每个交换谱点记位置概率为 $p$，写 $p(f)=\int f(x)p(dx)$，有 $p(x)=0,\ p(x^2)=\lambda^2$。在 $d$ 的共同谱下，$x=\lambda y$，$y$ 的条件概率与长度无关，边缘律为 $\rho(dy)=\langle d,\nu(dy)d\rangle$。采用
$$
 \begin{gathered}
   G(g)=\mu(g),\qquad N_a=G(1-e^{iax})Z,\qquad
   R_a=\left(\frac{a-im}{a+im}\right)^S\mathfrak r,\qquad
        Y_a=R_a N_a,\\
     F_1(m)=(1+m^2)Y_1(m)=e+E(m),\qquad E\in L^2(dm;\mathcal W).
 \end{gathered}
$$
$S$ 是静止自旋，$J=\mathsf M S$ 为 07 的 Pauli–Lubanski 标量，$\mathsf M=m$。末行是本页的**额外前提**，由[一般联络稿](../residue/phase.md#结论)等价于单差 $Y_1-a^{-2}Y_a\in\operatorname{Dom}\mathsf M^2$ 对一枚 $0<a<1$ 成立，亦等价于 $Cv_1$ 有全局二次代表。不要求 $Cd=0$，不要求 $e$ 为三半阶通道，不要求 $E(m)\perp e$。则
$$
           \boxed{\qquad \int |y|^s\,d\rho(y)<\infty
                               \qquad(0<s<3).\qquad}               \tag{1}
$$
未在一般联络下得到三阶端点。若再有 $Cd=0$，可转至[有限不变片](../residue/center.md)并用[临界矩 (1)](moment.md)。有限片使用时仍须单独保留相应的单差图条件。

## 相位微分消项

以 $\mathcal H^\delta$ 记乘 $(1+\mathsf M^2)^{\delta/2}$ 后取普通二次范数的 Hilbert 级。设 $g,k\in C_c^\infty(\mathbb R^\times)$ 为实函数，且
$$
                             k'=xg'-g .
$$
有许多这种组合。例如在正半轴取非零光滑紧窗的导数为 $g$，再奇延拓。正半轴上 $g$ 的积分为零，故 $k=xg-2\int_0^x g(t)dt$ 为偶的离零紧窗。则
$$
    \boxed{\quad
       \mathcal L_g=2J G(g)Z-\mathsf M^2 G(k)Z\in\mathcal H^{-\delta}
                              \qquad(0<\delta<1).
       \quad}                                                       \tag{2}
$$
两项先按有限质量及自旋带定义。若另有 $m E'(m)\in L^2(dm)$，(2) 还可取 $\delta=0$。

记 $D=m\partial_m$。由 02 [全轨道导数图界](../../20261211-ising-c4-02-entropy/infinite/speed.md)，$Y_a$ 在 $a>0$ 对质量一阶图局部实解析，且 $Y_a(m)=Y_1(m/a)$。于是每阶 $D^lY_1\in\mathcal H^1$，故 $D^lE\in\mathcal H^{-1}$。结合 $E\in\mathcal H^0$ 得 $DE\in\mathcal H^{-\delta}$ 对任意 $0<\delta<1$ 成立。具体地，在 $m\asymp R\ge1$ 的对数环上，取固定形状稍宽截断，改用 $\log m$ 的酉坐标 $u\mapsto\sqrt m\,u(m)$。固定任一整数 $n$ 阶的 Sobolev 范数至多 $C_nR$，零阶一致有界。用 Fourier 插值，一阶至多 $C_n'R^{1/n}$。取 $1/n<\delta$ 以二幂求和，小质量端直接用 $\mathcal H^{-1}$。

写 $F_a=(m^2+a^2)Y_a/a^2$。$a>0$ 时 $F_a(m)=e+E(m/a)$，$a<0$ 时取 $F_{|a|}$ 的横反射。令 $g(x)=\int\widehat g(a)e^{iax}da$，$k$ 同理。由 $k''=xg''$，
$$
     a^2\widehat k(a)=i\,\partial_a\big(a^2\widehat g(a)\big).
$$
又 $G(g)Z=-\int\widehat g(a)N_a\,da$，因为 $g(0)=0$。在有限自旋、正质量紧带上使用
$$
  N_a=\frac{a^2}{m^2+a^2}R_a F_a,\qquad
   \partial_aR_a=\frac{2iJ}{m^2+a^2}R_a .
$$
对 $a$ 分部并用 $\widehat k$ 的式子消去全部未微分 $F_a$，得到
$$
 \mathcal L_g=-i\int a^2\widehat g(a)R_a\partial_a F_a\,da
                        -\int a^2\widehat k(a)N_a\,da .             \tag{3}
$$
在 $a=0$ 两侧的边项为零，因为常向量只在紧质量带上用，余项的普通范数为 $O(\sqrt{|a|})$。又 $\|N_a\|=\sqrt{|a|}\|N_1\|$，且
$$
   \|\partial_aF_a\|_{\mathcal H^{-\delta}}\le
   |a|^{-1/2}\max(1,|a|^{-\delta})\|DE\|_{\mathcal H^{-\delta}} .
$$
所以 (3) 在所称图中绝对可积，可解除共同截断。此处利用单差主项的方式是把它在导数中消掉，未对 $e$ 单独假定自旋正则性。

## 重权的方向

用 $\mathbf E[\cdot]=\langle Z,(\cdot) Z\rangle$ 表位置共同谱上的积分，具体是条件概率参数在 $d$ 方向的概率测度再乘 $\sigma^2 d\lambda/\lambda^2$。对实乘子多项式 $P=P(p(f_1),\ldots,p(f_n))$ 无常数项，$f_i$ 光滑紧支且原点消失，写
$$
             U(x)=\sum_i P_i f_i(x),\qquad
               \operatorname{Cov}_p(f,h)=p(fh)-p(f)p(h).
$$
07 [压力稿 (4)](../../20261211-ising-c4-07-radial-comparison/wave/pressure.md) 的两式在位置变量上即
$$
 \begin{aligned}
    2\langle PZ,J G(g)Z\rangle
       &=\mathbf E[p(x U'g')-\operatorname{Cov}_p(U',g)
                                        -\operatorname{Cov}_p(g',U)],\\
    \langle\mathsf M PZ,\mathsf M G(k)Z\rangle
       &=\mathbf E[\operatorname{Cov}_p(U',k')],\\
     \|PZ\|_{\mathcal H^1}^2&=\mathbf E[P^2+\operatorname{Cov}_p(U',U')].
 \end{aligned}
$$
从而
$$
 \boxed{\quad
     \langle PZ,\mathcal L_g\rangle
      =\mathbf E[p(U')p(xg')-\operatorname{Cov}_p(g',U)] .
       \quad}                                                       \tag{4}
$$
右边对应把 $p$ 以 $e^{-t g'}$ 重权并归一、再平移回均值零，在 $t=0$ 的导数。本文只用导数，不要求变换实现为酉群。

说明图输入的范围。有限概率时零动量传递及多乘子极化可直接用[径向旋转 (3)](../rotation/radius.md#乘子极化)。无限中心测度时，按 02 [中心窗的角投影](../../20261211-ising-c4-02-entropy/pencil/density.md#带号转动式的中心窗) 的同一逐纤维传递使用两式。对支离零紧窗 $g$，该处关于正频紧带测试的分部式可用于 $g$ 的 Schwartz 频率系数并分正负半轴，详见 06 [零参数图收敛 (2)–(4)](../../20261211-c4-06-exterior-response/limit/endpoint.md)。也可直接用 (3) 的图上盖，将两项合并后与 $PZ$ 配对。质量项及 $PZ$ 的图可积性来自[循环压缩 (2)](../ward/cyclic.md)及条件二阶矩，零端用剖面原点消失后一阶 Taylor 扣除。各标量项在角概率参数上有相同的可积上盖，故可在逐中心等式中解除中心截断。若仅采用有限不变概率的 07 输入，则只在该范围读取 (1)。

在 (4) 中允许代入
$$
       P=h(\lambda^2)p(\psi),\qquad
       U=h(\lambda^2)\psi+h'(\lambda^2)p(\psi)x^2 ,
                 \qquad h\in C_c^\infty((0,\infty)),\
                 \psi\in C_c^\infty(\mathbb R^\times).
$$
具体取 $f_B=x^2\eta(x/B)^2$，$\eta$ 光滑紧支、在原点附近为一。可先按[多乘子稿](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#迭代与光滑函数)对固定 $B$ 在谱盒上作多项式逼近。$p(f_B)\to\lambda^2$ 且 $p(|f_B'|^2)\le C p(f_B)$，所以在 $h,h'$ 的支撑上虽可能 $\lambda$ 很大，导数的条件二次范数仍一致有界。同时 $\lambda$ 有统一正下界。条件二阶矩及支配收敛给图极限及 (4)。具体对差的图范数用第三式。$p(f_B')\to0$，$p(f_B g')\to p(x^2g')$ 也可直接传递。

## 方差加权的概率

以上述奇 $g$ 令 $\chi=g'$、$\psi(x)=x^2\chi(x)$。给定单份 $p$，写
$$
            \pi(dx)=x^2p(dx)/\lambda^2,\qquad
                       a=p(\psi)=\lambda^2\pi(\chi).
$$
$\pi$ 为概率。对 $0<\beta\le2/3$，取
$$
      h_\epsilon(\lambda^2)=\lambda^{\beta-2}
                         \eta_0(\lambda)\,\eta_1(\lambda/\epsilon).
$$
$\eta_0,\eta_1$ 在 $[0,\infty)$ 光滑、值在 $[0,1]$，$\eta_0$ 在 $[0,1]$ 恒一、$[2,\infty)$ 恒零，$\eta_1$ 非减且在 $[0,1]$ 恒零、$[2,\infty)$ 恒一。取 $P=h_\epsilon a$。在 (4) 的右侧代入 $p(x)=0$，得
$$
 \begin{aligned}
  -\langle PZ,\mathcal L_g\rangle
    =\mathbf E\Big[&
       h_\epsilon\lambda^2 \pi(\chi^2)
            +h_\epsilon'\lambda^4\pi(\chi)^2\\
       &-h_\epsilon p(\psi')p(x\chi)
          -(h_\epsilon+\lambda^2 h_\epsilon')\,a\,p(\chi)\Big] .
 \end{aligned}                                                       \tag{5}
$$
撇号为对 $\lambda^2$ 的导数。末行在 $\lambda\le1$ 的绝对值至多 $C\lambda^{\beta+2}$，因为各紧支读数都支离零，故有 $C\lambda^2$ 上盖。$1\le\lambda\le2$ 上直接有界。首行在 $\lambda\le1$ 由内截断的非减性及 $\pi(\chi)^2\le\pi(\chi^2)$ 至少为
$$
             (\beta/2)\,h_\epsilon\lambda^2\pi(\chi^2).
$$
因此
$$
    \tfrac\beta2\mathbf E\big[\mathbf1_{2\epsilon<\lambda<1}
                       \lambda^\beta\pi(\chi^2)\big]
                \le C+\|\mathcal L_g\|_{\mathcal H^{-\delta}}
                                      \|PZ\|_{\mathcal H^\delta} .    \tag{6}
$$

## 矩的迭代

令 $I$ 为包含 $\chi,\psi'$ 支撑的离零紧环，$I$ 可取对称。$P_L$ 表将 $P$ 再乘一枚长度环 $\lambda\asymp L$ 的二幂分割，$L\le2$。由上文的质量图式，
$$
 \begin{aligned}
  \|P_L Z\|^2&\le C L^{2\beta} \mathbf E[\mathbf1_{\lambda\asymp L}\pi(I)],\\
  \|P_L Z\|_{\mathcal H^1}^2
          &\le C L^{2\beta-2}\mathbf E[\mathbf1_{\lambda\asymp L}\pi(I)] .
 \end{aligned}
$$
第二行中 $p(\psi'^2)\le C\lambda^2\pi(I)$，导数作用于长度因子时用 $p(x^2)=\lambda^2$。而
$$
      \mathbf E[\mathbf1_{\lambda\asymp L}\pi(I)]
                \le C L^{-1}\int_{|y|\asymp1/L}|y|^2d\rho(y).
$$
对两图作谱插值，再按长度环用三角不等式及 Cauchy，任意 $\tau>0$ 有
$$
   \|P Z\|_{\mathcal H^\delta}^2
             \le C_\tau\left(1+\int_{|y|\ge1}|y|^{3-2\beta+2\delta+\tau}
                                                          d\rho(y)\right).
$$
这一步是普通的有损求和，未将长度投影与质量投影交换。各上盖与 $\epsilon$ 无关。另一方面让 $\epsilon\downarrow0$，(6) 左侧除去 $\beta/2$ 的积分等于
$$
   \sigma^2\int y^2 \int_0^1 \lambda^{\beta-2}\chi(\lambda y)^2
                                            d\lambda\,d\rho(y),
$$
它在 $|y|$ 大时正好积分 $\sigma^2 |y|^{3-\beta}$ 乘一个严格正常数。因而只要 $3-2\beta+2\delta+\tau$ 阶矩有限，便得 $3-\beta$ 阶矩有限。

从 $\beta=2/3$ 开始，取 $\delta=\beta/8,\ \tau=\beta/4$。右侧指数为 $3-3\beta/2$，首步正好二阶，此后每步把 $\beta$ 乘 $2/3$。于是得 (1)。

若 $DE\in L^2$，直接用 $\delta=0$ 的普通二次范数，不需二幂求和的 $\tau$。以 $\beta=1/2$ 开始逐次折半，由 (6) 得
$$
        \int |y|^{3-\beta}d\rho\le C\beta^{-2}\qquad(0<\beta\le1/2).
$$
确实各常数可在此区间一致，$T_\beta=1+\int_{|y|>1}|y|^{3-\beta}d\rho$ 满足 $\beta T_\beta\le C(1+\sqrt{T_{2\beta}})$。在二幂上归纳再用单调性即可。

**端点。** $\beta=0$ 时 (5) 的首行在去截断的环上只有 $\operatorname{Var}_\pi(\chi)$。若方差几乎全由单个离零位置贡献，这个数不再控制 $\pi(\chi^2)$。不能由本页推出一般联络下的三阶矩。
