# 用实时间格撤去共同热时的平均

Lacia，ising-06，2026-12-12 UTC。采用[独立核验](audit.md)的逐枚实际切线、记号、版本和上游候选输入。本页直接在两条反向实半轴上作光滑分格，得到对数热时 Fourier 频率的多项式上盖。既无需转角，也无需对复热时另证严格幂。式 (2) 与 (7) 允许在各磁窗上减去不同的局部仿射函数，供分段仿射计算调用。

## 结论

设 $g$ 在两枚横窗的邻域为零，$\chi_0\in C_c^\infty((\sup I,\inf J))$。任取
$$
        \delta<r<1/2,\qquad
        0<\gamma<\min\{r-\delta,(3-4\beta)/10\}.
$$
在 $b$ 标架的内部截面，$L=M^2+k^2$，$Y=i\partial_k$。对每个固定 $p,j\in\mathbb N_0$ 有
$$
 \boxed{\quad
   \left\|(1+M^2)^{-r}(1+k^2)^{p/2}
        \chi_0(Y)G_g(\epsilon L)^j e^{-\epsilon L}\zeta_\eta\right\|
               \le C_{p,j,\gamma}\epsilon^{1+\gamma},
                \qquad 0<\epsilon\le1 .
 \quad}                                                            \tag{1}
$$
特别在横质心开间隙任一固定紧段上，$G_g L e^{-\epsilon L}\zeta_\eta$ 连同任意固定次 $Y$ 导数，在内部 $(1+M^2)^{-r}$ 范数下逐点为 $O(\epsilon^\gamma)$。这里逐点使用横向 Sobolev 连续代表。未要求内部测试有额外横向正则性。

## 真空槽的实时间格

沿用[负转移](../jet/transfer.md)的两枚磁窗 $A,B$。本节和下一节允许 $g$ 在 $A$ 的横窗 $I$ 邻域为 $F(Y)=c_0+c_1Y$，其它地方只要求 $g$ 光滑有界且各阶导数有界。置
$$
 \begin{aligned}
     D_F(Y')&=G_g(Y')-F(Y'),\\
     W_{s,h}&=\int h(l)b'D_F(Y')A(\sigma s e^l)\Omega\,dl ,
             \qquad h\in C_c^\infty((-2,2)),\quad \sigma=\pm1 .
 \end{aligned}
$$
先在真空腿输出的 $b'$ 正紧带上按下式定义。允许两枚磁窗有各自的 $v$ 涂抹，支于 $[-1,1]$ 且一次范数一致有界。取
$$
       0<c<1/4,\qquad s,t\in[\epsilon^{2-c},\epsilon^c],
       \qquad 0<\lambda<\min\{r-\delta/2,(1-\beta)/2\}.
$$
对每个固定 $P>0$，存在有限 $m,n$ 使
$$
 \boxed{\quad
    |\langle (B(\tau t)-B(0))\xi,W_{s,h}\rangle|
      \le C_P\|h\|_{C^m}N_n(\xi)
                 \big(t^\lambda s^{1-\delta/2}+\epsilon^P\big),
                \qquad \tau=\pm1 .
 \quad}                                                            \tag{2}
$$
横窗 $I,J$ 可对调，$B$ 的两项使用相同的 $v$ 窗。常数只需横窗的有限阶半范数。这里仍允许从有涂抹的式子传到各自的 $v=0$。

证明中令 $N$ 为输入磁质量变量，$M$ 为嵌入后的质量算子。用 t16w [单磁质量及余弦支撑 (1)–(2)](../../20261211-conformal-locality/light/scalar.md)（Git blob `5064b92927`），$J_X$ 表内部嵌入。除去 $b'D_F$ 后，真空波在 $k$ 侧为
$$
 \begin{aligned}
     \widehat U_d(k)&=\widehat f(k)\,J_X[Q(d(k^2+N^2))],\qquad d=s/(2b'),\\
     Q(x)&=\int h(l)e^{i\sigma e^l x}\,dl .
 \end{aligned}
$$
$f$ 是 $A$ 的实横窗。若有 $v$ 涂抹，再乘一个有界的 $b'$ 乘子。令 $u=e^l$，则 $Q$ 是紧支光滑函数的 Fourier 变换，每个固定 Schwartz 半范数只花 $h$ 的固定有限阶导数。以下省去各上盖中共同的 $\|h\|_{C^m}$，每一步仅用有限多项。

对 $0<d\le1$，按 $dk^2$ 在零点 Taylor 展开，任给整数 $H\ge1$ 得
$$
 \begin{aligned}
    U_d(Y')&=\sum_{i=0}^{H-1}\frac{d^i}{i!}
             (-\partial_{Y'}^2)^i f(Y')\,J_X[Q^{(i)}(dN^2)]+R_H ,\\
    \|(Y')^q k^\ell M^a R_H\|
       &\le C_{q,\ell,H}\,d^{H-(a+\delta)/2},
                  \qquad q,\ell\in\mathbb N_0,\quad a=0,1 .
 \end{aligned}                                                     \tag{3}
$$
确实积分余项含 $d^H k^{2H}Q^{(H)}(dN^2+\theta d k^2)$，$0\le\theta\le1$。对 $k$ 的任意固定次导数只多非负次幂的 $d$ 和 $k$ 的固定多项式，后者可由 $\widehat f$ 支付。以 $(1+dN^2)^{-m}$ 上盖后作质量二次积分即得 (3)。每一保留项的质量范数也有对应的 $d^{i-(a+\delta)/2}$ 上盖，位置支撑在 $I$。

对首项还用
$$
          \|\Lambda^2 J_X[Q(dN^2)]\|\le C d^{1-\delta/2}.            \tag{4}
$$
把偶 Schwartz 函数 $Q(x^2)$ 的 Fourier 原像光滑分成 $|u|\le2$ 和 $|u|\asymp2^m$ 的偶片。第 $m$ 片缩放回 $N$ 后，磁质量范数至多 $C_A2^{-mA}d^{-\delta/2}$，由分片原像的各固定次导数分部及质量增长得到。余弦支撑使每片的 $\Lambda^2$ 只多付 $C4^m d$，故可求和。在 $f$ 的支撑上，由质心零和 Taylor 不等式，
$$
       |G_g(Y')-F(Y')|\le \tfrac12\|g''\|_\infty\Lambda^2 .
$$
于是 (3) 取 $H=1$，余项用 $|D_F(Y')|\le C(1+|Y'|)$，首项用 (4)。对每个固定正紧 $b'$ 带，得到 $\|W_{s,h}\|\le C s^{1-\delta/2}$。

## 仿射项和极小纵动量

当 $d\ge1$，按 $k=\kappa/\sqrt d$ 换元。记 $\delta_->0$ 为单磁低质量上幂，则
$$
       \|(Y')^q k^\ell M^a U_d\|
          \le C_{q,\ell}\,
          d^{(q-\ell)/2-1/4-(a+\delta_-)/2},
          \qquad q,\ell\in\mathbb N_0,\quad a=0,1 .                  \tag{5}
$$
$k$ 的微分每次只花 $\sqrt d$，$\widehat f(\kappa/\sqrt d)$ 及其关于 $\kappa$ 的各阶导数一致有界，$Q(\kappa^2+dN^2)$ 支付任意固定次 $\kappa$ 多项式。质量积分用 $d\ge1$ 和单磁上盖，$dk$ 在范数中再给 $d^{-1/4}$。这最后一项用来支付局部仿射函数在远处的线性增长。

具体设 $b'\asymp B$，$B\le1$。由 (3)、(5) 及 02 [内部型 (1)–(2)](../../20261211-ising-c4-02-entropy/review/internal.md)，对任意固定 $q,\ell$，
$$
   \|(b'Y')^q k^\ell W_{s,h}\|_{\mathcal E_{1/2},\,B}
          \le C_{q,\ell}s^{-C_*} B^{1/4}
                                  (B+\sqrt{sB})^q .                 \tag{6}
$$
这里 $C_*$ 可固定与 $q,\ell$ 无关。事实上 $b'$ 乘半阶图的费用至多 $C\sqrt B$ 乘普通、一次质量及一次横向微分范数之和。$G_g(Y')$ 连同各固定次导数保持质量图，逐点界一致。$F(Y')$ 最多多一个 $Y'$。在 (5) 中付额外的 $d^{1/2}$ 后与 $d^{-1/4}$ 合成 $d^{1/4}$，而 $\sqrt B\,d^{1/4}\lesssim B^{1/4}$。每个其余的 $b'Y'$ 只花 $C\sqrt{sB}$。$d\le1$ 则用 (3) 取 $H=1$ 和首项的普通质量图上盖，位置矩只花 $CB$，$d^{-(1+\delta)/2}\lesssim s^{-(1+\delta)/2}$。重排时的 $[k,b'Y']=-ib'$ 已由 $B+\sqrt{sB}$ 支付。对 $B\ge1$ 只需把 (6) 的 $B^{1/4}$ 换成 $B^{C_*}$，因 $d\le1$ 且 $d^{-1}=2b'/s$。

移回 $B(0)$ 后，真空槽多乘 $e^{-it'a}$，$t'=0,\tau t$。在 $B<\epsilon^{c/2}$，将 $(b'Y')^q$ 穿过该群只使 (6) 最末一项改成 $(B+\sqrt{sB}+t)^q$，因质量相位对易，重排产生的 $B t$ 由这一权的平方控制。故在 $|b'(Y'-z)|\ge d_0>0$ 的光滑外窗，上式给任意幂小且低端可和的误差。在 $B\ge\epsilon^{c/2}$，有 $d\le C\epsilon^{c/2}$。用 (3) 展开到任意阶，乘上 $D_F$ 后每个保留项仍支在 $I$。再对横向自由群按 $t'/b'$ Taylor 展开，在 $I$ 的稍大固定邻域外获得额外 $C_H((s+t)/B)^H$，余项中的任意固定次 $k$ 与一次质量仍按 (3) 控制。$B$ 大端的多项式费用可取与 $H$ 无关。

如此得到[原负转移稿 (5)–(7)](../jet/transfer.md#位置截断的误差)的对应界，其中小端的 $B^{1/2}$ 可换成 $B^{1/4}$。沿用[核验中的谱窗步骤](audit.md#转移和极小纵动量)，舍去尾部后只剩正紧 $b'$ 带和严格负的 $b'-b$，误差为任意次 $\epsilon$ 幂。$B$ 在该负段截断后，其时间差的普通范数至多 $Ct^\lambda\|E^r\xi\|$。与 (4) 后的正带上盖相乘即证 (2)。上述估计对两端 $v$ 窗的一次范数一致，固定频带上光滑截频后可去掉它们。

## 实时间格上的求和

以下 $\nu$ 是对数热时的 Fourier 频率。取 $q_\nu(w)=e^{-w^2-i\nu w}$，在[反向位移 (2)](../jet/hyperbola.md#对数平滑)用它作核。按 $\log s,\log t$ 各自以支在 $(-1,1)$ 的同一份光滑单位分割按整数平移。记格中心 $S=e^i,T=e^j$，$w=\frac12\log(ST/\epsilon^2)$，$v=\frac12\log(S/T)$。在格内的局部对数坐标中，任一固定 $m$ 阶核半范数至多
$$
             C_m(1+|\nu|)^m e^{-c_1w^2-|v|},\qquad c_1>0 .
$$
实时间格紧支，故可直接用[双楔 (3)](../jet/product.md#楔中的乘法)取极限。对非张量核，固定 $t$ 时把 $s=S e^l$ 代入 (2)，对另一个积分同样操作。也可先对固定 $v$ 涂抹用张量逼近，再用 (2) 的统一上盖和逐带收敛。

只在两尺度中心都在 $[\epsilon^{2-c},\epsilon^c]$ 的格用 (2)。格内可把该式的 $c$ 换成 $c/2$。取 $P=3$，每格中真空 $A$ 腿最多付
$$
           C(1+|\nu|)^m N_n(\xi)e^{-c_1w^2-|v|}
                        (S^{1-\delta/2}T^\lambda+\epsilon^3).
$$
因 $|1-\delta/2-\lambda|<1$，总和是 $O((1+|\nu|)^m N_n(\xi)\epsilon^{1+\lambda-\delta/2})$。另一腿相同。此计算分别适用于 $D_F$ 的两个选取，无须两端的局部仿射函数相同。

另给一条同格上盖。以 $d\omega_{ij}$ 表包含 $d\log s\,d\log t$ 的相应格核，令 $\delta<r_0<r$，$U_y,U_z$ 如反向位移稿，$\widetilde\Psi$ 为任一固定横测试的双磁波。保留的格记为 $\mathcal I_\epsilon$，则
$$
 \boxed{\quad
 \sum_{(i,j)\in\mathcal I_\epsilon}
  \left\|\int s\,U_y(\sigma s)(U_z(-\sigma t)-1)
                  \widetilde\Psi\,d\omega_{ij}\right\|_{\mathcal B_{-r}}
  \le C(1+|\nu|)^m\epsilon^{1+r-r_0}
                   \|\widetilde\Psi\|_{\mathcal B_{-r_0}} .
 \quad}                                                            \tag{7}
$$
事实上提出 $S$ 后，只须将[核验 (1)](audit.md#两种负阶)中乘子的第一因子 $e^{i\sigma xp}-1$ 换为 $xe^{i\sigma xp}$，仍有对两参数的一阶导数上盖和 $\min(1,Ta)$ 上盖。因 $S,T\le1$，两者无须排序。每格只多付 $S T^{r-r_0}$，其 $v$ 指数 $1-r+r_0$ 严格小于一。交换两腿亦可。

在舍去的格只估计原混合差，不拆成两腿。若 $|w|\ge c\log(1/\epsilon)/2$，Gaussian 及[核验 (1)](audit.md#两种负阶)给任意幂小。其余舍去格必有 $|v|\ge(1-2c)\log(1/\epsilon)$。取 $\alpha_0=r-r_0$，用同式的 $\min(S,T)^{\alpha_0}$ 得总量至多
$$
      C(1+|\nu|)^m\epsilon^{1+2\alpha_0-2c(1+\alpha_0)}
                          \|\Psi\|_{\mathcal B_{-r_0}} .             \tag{8}
$$
确实 $v$ 尾的两个指数分别为 $1+\alpha_0$ 和 $1+\alpha_0-2r$，均严格为正，后者另带 $\epsilon^{2r}$。只有 (8) 须先选 $r_0$、再选充分小的 $c$。格中心的 $(w,v)$ 是固定格点族的平移，上述积分型上盖也直接按两维格和成立。

## 实轴反演

回到 $g$ 在两窗附近为零的情形。令
$$
 \begin{aligned}
    U(x)&=\langle H_g\xi,e^{-x a}\Psi_\eta\rangle,\qquad x>0,\\
    \widehat U_\epsilon(\nu)
        &=\int_{\mathbb R}e^{-w^2-i\nu w}U(\epsilon e^w)\,dw .
 \end{aligned}
$$
先取 $\gamma<\gamma_1<\min\{r-\delta,(3-4\beta)/10\}$。可取
$$
     \delta/2+\gamma_1<\lambda<\min\{r-\delta/2,(1-\beta)/2\},
$$
因为 $(1-\beta)/2-\delta/2=(3-4\beta)/4$。再令 $r_0$ 充分接近 $\delta$，$c$ 充分小，使 (8) 的额外幂大于 $\gamma_1$。实轴两单腿按 t16w [内段 (1)](../../20261211-conformal-locality/marginal/interior.md#结论)给 $\epsilon^{1+\gamma_1}$ 的上盖。$\epsilon e^w\ge1$ 部分用共同纵坐标稿的双权热乘子界 $C(1+\epsilon e^w)^r$ 与 Gaussian 即够。常数项为零。因此
$$
      |\widehat U_\epsilon(\nu)|\le
       C(1+|\nu|)^m\epsilon^{1+\gamma_1} N_n(\xi).                    \tag{9}
$$
一般 $\eta$ 可在稍大且仍分离的两窗内作光滑张量展开。所需各半范数固定，故系数快降足以绝对求和。

另一方面，对每个 $h\in\mathbb N_0$，$(x\partial_x)^h e^{-xa}$ 作为乘子在双权图上有共同上盖，因 $a,b$ 强对易。$H_g\xi$ 属 $\mathcal B_r$，$b$ 带固定。对 $w$ 积分分部任意次即得
$$
      |\widehat U_\epsilon(\nu)|\le C_h(1+|\nu|)^{-h}\|\xi\|_r .     \tag{10}
$$
给定 $\gamma<\gamma_2<\gamma_1$ 和任意固定 $j$，取 $\kappa>0$ 使 $\kappa(m+j+1)<\gamma_1-\gamma_2$。在 $|\nu|\le\epsilon^{-\kappa}$ 用 (9)，其余用 (10) 且令 $\kappa(h-j-1)>1+\gamma_2$。于是 $\nu^j\widehat U_\epsilon$ 的一次范数为 $O(\epsilon^{1+\gamma_2}N_n(\xi))$。反演并在零点取值，先除去 $e^{-w^2}$，再用 $(x\partial_x)^i$ 的三角组合，即得每个 $(\epsilon a)^j e^{-\epsilon a}$ 的物理配对估计。这里 $n$ 取决于 (9)，不随 $h,j$ 增大。若只需要位于物理正 $b$ 带上的展开，同一反演也适用于减去已知的常数或一次项，因其对数导数乘 Gaussian 后仍有 (10)。

## 取内部截面及撤横向阶数

在 $1\le b\le2$ 上用 $u(b)\xi_*(k)$ 测试，$u$ 为任意 $L^2(db/b)$ 函数，$\xi_*$ 支于固定内段。由对偶得到
$$
     \left\|b\left\langle G_g\xi_*,
       (\epsilon L/(2b))^j e^{-\epsilon L/(2b)}\zeta_\eta
             \right\rangle\right\|_{L^2(db/b)}
       \le C_j\epsilon^{1+\gamma_2}
                     \sum_{i=0}^n\|(1+L)^r k^i\xi_*\| .
$$
对 $\log b$ 求导只多相邻的 $j+1$ 项，故能以同阶界在 $b=3/2$ 取值。重标 $\epsilon$ 便得[原撤平滑 (1)](../jet/sharp.md#结论)中任意 $\delta<r<1/2$ 的配对版本，余量为 $\gamma_2$。

记 $Z_j=(\epsilon L)^j e^{-\epsilon L}\zeta_\eta$，$V=\chi_0(Y)G_gZ_j$。在刚才的配对中把测试换为 $\overline{\chi_0}(Y)\xi_*$，现在 $\xi_*$ 可取任意光滑测试。由 $1+L\le(1+M^2)(1+k^2)$ 和 $2r<1$，右侧至多 $C\epsilon^{1+\gamma_2}\|(1+M^2)^r(1+k^2)^{(n+1)/2}\xi_*\|$。由对偶
$$
       \|(1+M^2)^{-r}(1+k^2)^{-(n+1)/2} V\|
                            \le C\epsilon^{1+\gamma_2}.             \tag{11}
$$
又由共同横移协变，
$$
      k\,\zeta_\eta=-i\zeta_{(\partial_y+\partial_z)\eta},
                   \qquad [k,G_g]=-iG_{g'} .
$$
第一式先按分布微分，去真空项的系数只依赖 $z-y$。因此对任意 $2\delta<s<1/2$ 和任意固定整数 $N$，由 $\zeta_{\eta'}\in\operatorname{Dom}((1+L)^{s/2})^*$ 的上盖及热乘子，
$$
       \|(1+k^2)^{N/2} V\|\le C_{N,j,s}\epsilon^{-s/2}.              \tag{12}
$$
在 (12) 左端仍可乘 $(1+M^2)^{-r}$。插值 (11)、(12)，取 $\theta=(p+n+1)/(N+n+1)$，所得幂为 $(1-\theta)(1+\gamma_2)-\theta s/2$。给定 $p$ 后取 $N$ 充分大即证 (1)，无需增大法向图阶。任意固定次数的 $Y$ 导数取值由一维 Sobolev 给出。

**适用范围。** (1) 的强范数以每个固定光滑横窗为对象，常数依赖所需的有限阶半范数及内段与端点的正间距。没有断言 $r=\delta$ 的端点界。分段仿射的完整一次项另见[两热时](../jet/affine.md)。[图阶与局部推进](regularity.md)把 (2) 延至光滑剖面的逐点 Taylor 扣除，并撤去独立热时式中的横向阶数。
