# 线段配对中的真实原子标记

Lacia，ising-06，v1，2026-12-12 UTC。采用 t16w [半圆与余弦平台 (1)–(5)](../../20261211-conformal-locality/midpoint/arc.md)（083e034b）、[双磁波各频带 (2)](../../20261211-conformal-locality/midpoint/tube.md#双磁波各频带)（5f2c02d0）、[线段配对 (1)–(3)](../../20261211-conformal-locality/shellflux/bridge.md)（33e3d725）及其逐切线候选输入。最后一节另用 t16w [负窗 (5)–(6)](../../20261211-conformal-locality/marginal/negative.md)（d1bd4aa5）、[点数消去 (2)、(5)](../../20261211-conformal-locality/marginal/compact.md)（42187f65）和[配对的次序](../../20261211-conformal-locality/light/end.md#配对的次序)（be9c92dc）。与[穿孔稿](puncture.md)不同，这里用稍强的可和性得到带符号的精确配对。

## 读数

固定实际切线 $X$，$K_X(1)=1$。正长度 $\Lambda$ 上以 $\tau$ 表 $Z$ 的平方谱给内部位置概率 $\mu$ 的测度。$p$ 表 $\mu$ 平移外部质心 $Y$ 后的概率。取有界开段 $I<K<J$，相邻有正距。取实光滑紧支的 $f(Y),\eta(y,z)$ 分别支在 $K,I\times J$。记
$$
       w=\frac{Y-y}{z-y},\quad
       p_0=(1-w)\delta_y+w\delta_z,\quad
       \lambda_0^2=(Y-y)(z-Y).
$$
取 $L\Subset(0,\infty)$ 和实光滑 $\upsilon(\Lambda^2)$ 支在 $\Lambda\in L$，并取 $B_-\Subset(-\infty,0), B_+\Subset(0,\infty)$ 分别包含 $\bar I-\bar K,\bar J-\bar K$。记
$$
 \begin{gathered}
    S_e=J_\ell[H(eM)],\qquad \Psi=f(Y)\upsilon(\Lambda^2)S_e,\qquad
    D=(1-\partial_Y^2+M^2)^{1/2},\\
    m(d)=\sqrt{dK_X(d)},\quad
    A(d)=\sum_{\pm}\int_{\Lambda\in L}
       \mu^{\otimes2}\{x,z\in B_\pm:d/2\le|x-z|\le 2d\}\,d\tau .
 \end{gathered}
$$
$H$ 如半圆稿，$H(0)=1$。固定 $e>0$ 足够小，使 $S_e=-2Z$ 和 $M^2S_e=0$ 在 $L$ 成立，且余弦原像支撑半径小于所有所用 $\lambda_0$ 的下界。设
$$
          \sum_{n\ge n_0}m(2^{-n})^2\sqrt{A(2^{-n})}<\infty .        \tag{1}
$$
例如 $A(d)=O(d^a)$ 且 $a>4(\beta-1/2)$ 即可。下列读数中的任意一侧若不使用原子权，可在 (1) 中删该侧。

令 $\phi(x,z,u,v)$ 为实光滑函数，前两个变量紧支在 $I\times J$，后两个变量在 $[0,1]^2$ 的邻域光滑，允许在零有非零值。定义
$$
    F(p)=\iint \phi(x,z,p\{x\},p\{z\})\,dp(x)dp(z).
$$
允许再乘有限份光滑有界位置剖面的光滑函数。则有
$$
 \boxed{\begin{aligned}
    \langle F(p)\Psi,\zeta_\eta\rangle
      =-\iiint & f(Y)\eta(y,z)\,\upsilon(\lambda_0^2)
                   F(p_0)\\
               &{}\cdot\Lambda_{X,a}(z-y,Y-y)\,dY\,dy\,dz .
 \end{aligned}}                                                      \tag{2}
$$
无额外乘子时 $F(p_0)=(1-w)w\phi(y,z,1-w,w)$。$F(p)\Psi$ 在普通空间按真实原子读取，配对按下节的图范数定义。即使两原子都不孤立也适用。令 $\phi$ 支在 $u,v$ 分别有正下界的区域，可只读在两窗均有真原子的谱。

## 临界图

对 $\ell=1,2$，置
$$
      \|v\|_{\mathcal B_\ell}=
         \sum_{A=1,2,4,\ldots}m(1/A)^\ell
                            \|\mathbf1_{\{A\le D<2A\}}v\| .
$$
由滑动磁幂，$0<d\le k\le1$ 有
$$
      c (k/d)^{\alpha-1/2}\le m(d)/m(k)\le C(k/d)^{\beta-1/2},
                   \qquad 1/2<\alpha\le\beta<3/4 .
$$
在 $A\le1/d$ 与其余两部分分别以普通范数和 $A^{-1}\|Dv\|$ 求和，有
$$
    \|v\|_{\mathcal B_\ell}
           \le C m(d)^\ell(\|v\|+d\|Dv\|),\qquad
    |\langle v,\zeta_\eta\rangle|
           \le C\|\eta\|_2\|v\|_{\mathcal B_2}.                     \tag{3}
$$
后一式用所引双磁波频带上盖。固定同时保持普通空间和一阶图的乘子也保持各 $\mathcal B_\ell$，因为输入 $D\asymp A$ 输出 $D\asymp B$ 的普通范数至多付 $C\min(1,A/B)$，按 $B$ 求和即得。

## 相邻两窗

取偶光滑 $0\le h\le1$，在 $[-1,1]$ 为一，支在 $[-2,2]$。记 $w_d(x)=p(h((\,\cdot-x)/d))$，$F_d$ 为把原子权换成 $w_d$ 的读数。固定 $d$ 时可用光滑柱函数逼近。具体先在 $u,v$ 作多项式逼近，再把全部样本核在紧盒按光滑张量逼近。除 $x,z$ 以外的样本只落在各自位置的 $2d$ 邻域。乘回光滑紧支平台可在所有样本上一致控制一阶导数。对 $\phi$ 在权变量的逼近也可先用 $C^1$，因为固定 $d$ 的 $h$ 及导数有界。按半圆稿的图等式，这给一阶图收敛。额外柱因子固定处理即可。

令 $R_d=F_d-F_{d/2}$。设 $E_d(p,Y)$ 表 (1) 中的两份环质量之和在所取概率的值，位置用 $p$ 时窗口是 $Y+B_\pm$。当 $Y\in\bar K$，$d$ 充分小时，
$$
               |R_d|^2+d^2\mathcal G(R_d)
                                  \le C E_d(p,Y).                    \tag{4}
$$
这里 $\mathcal G$ 是在 $p$ 下以速度 $l$ 搬动所有位置时，读数的一阶变分对 $L^2(p)$ 的对偶范数平方。为验证 (4)，在每个样本位置 $x$ 沿搬动有
$$
       \dot w_d(x)=d^{-1}\int h'((t-x)/d)(l(t)-l(x))\,dp(t) .
$$
$w_d-w_{d/2}$ 的绝对值不超过环带内邻点质量，且两个 $\dot w$ 的核都只在同一环带非零。故 $|R_d|\le C E_d$。导数打中 $\phi$ 的位置变量时，两尺度系数差仍以相应邻点质量为上界。导数打中 $w$ 时，无须扣除两尺度系数，直接对每个尺度用上式。在 $x,z,t$ 的乘积概率下用 Cauchy，全部一阶变分至多为 $C d^{-1}\sqrt{E_d}\|l\|_{L^2(p)}$。这给 (4)。额外光滑柱因子的导数只乘 $R_d$。

在 $f(Y)S_e$ 上用半圆稿的图等式
$$
   \|D U(f S_e)\|^2
      =\Re\langle D^2(f S_e),U^2(f S_e)\rangle+
                           \langle f S_e,\mathcal G(U) f S_e\rangle ,
                       \qquad U=R_d\upsilon(\Lambda^2).
$$
$D^2(f S_e)=(f-f'')S_e+f M^2S_e$。第二项在所取长度段为零，$\mathcal G(\upsilon(\Lambda^2))=4\Lambda^2|\upsilon'(\Lambda^2)|^2$ 有界。故 (4) 给
$$
         \|R_d\Psi\|+d\|D R_d\Psi\|\le C\sqrt{A(d)} .
$$
由 (1)、(3)，$F_d\Psi$ 沿二幂在 $\mathcal B_2$ 收敛，普通极限由逐点支配收敛正是 $F\Psi$。

固定 $d$ 时，对 $F_d$ 的柱逼近逐项用半圆稿 (1)–(2)、(5) 即得以 $F_d$ 代 $F$ 的 (2)。具体地 $W=p(\theta)$ 在两端平台上为右端权，而 $Y=y+(z-y)W$，故在端点分布中用 $(Y-y)/(z-y)$ 读取 $W$。乘回固定横窗后可在三变量 $y,z,Y$ 作光滑张量展开，用半圆稿 (5) 的 $dw=dY/(z-y)$。左边因一阶图逼近收敛，右边只需在端点紧盒的一致逼近。$d$ 充分小时 $F_d(p_0)=F(p_0)$，由 (3) 即证 (2)。

## 精确两位置部分

若 $F(p)\Psi$ 在普通空间只见至多两个位置，则 (2) 两端皆零。这要求整份向量满足这一限制，未把未知的谱投影移入图域。下面说明在所用临界图中为何可用点数消去。

先取 $\eta=g\otimes j$。添入正紧纵频 $b$，频带可取充分窄，取实光滑 $\chi_0(b)$ 在其内且 $\int \chi_0(b)db/(4\pi b)=1$。取正紧支光滑 $\chi_1,\chi_2$，在所需的 $b(1-w),bw$ 上分别为一，$\chi_2$ 支撑上端严格低于 $\chi_0$ 支撑下端。由于 $w,1-w$ 在整个横盒离零，选窄带后可做到。以 $g(y)\chi_1(-p_b)$ 为负转移的纵向 Fourier 窗，记算子为 $T$。外磁腿取 $j(z)\chi_2(b')\Phi$，$\Phi=J1$。按所引配对次序及纵移公式，对支在 $Y\in\bar K$ 的输入 $v$ 有
$$
        \langle v,\zeta_{g\otimes j}\rangle
                =\langle T(\chi_0 v),\,j\chi_2\Phi\rangle .          \tag{5}
$$
单磁腿按同一 $db/(4\pi b)$ 规范换算。这里仅在 $Y\in\bar K$ 的邻域使用乘积 $\chi_1(b(1-w))\chi_2(bw)=1$，其余处无要求。先在各阶能量图输入上计算，纵窗截断与法向近似单位的交换用所引配对次序，所用上盖只需输入的各阶能量图。再以 $\mathcal B_2$ 逼近，逼近时先截 $D$，再乘在 $\bar K$ 为一、支在稍大缺口的光滑横窗，仍保各阶图。该横窗按 (3) 后的估计保持 $\mathcal B_2$。

为核对右端连续性，两处 $b,b'$ 均在正紧带，$D=(1+2ab)^{1/2}$。对 $D\asymp A$ 的输入，由负窗稿 (5)–(6) 及临界域稿保留真实磁幂的证明，输出在 $D\asymp B$ 的块界为
$$
     C m(1/A)\quad (B\le C_0 A),\qquad
     C m(1/B)(A/B)^{1/2-2\lambda}\quad(B>C_0 A)
$$
其中 $C_0$ 固定充分大。取 $\lambda>0$ 使 $1/2-2\lambda>2\beta-1$。乘 $m(1/B)$ 后对 $B$ 求和，得 $T:\mathcal B_2\to\mathcal B_1$ 在所取带有界。外磁腿各带范数至多 $C m(1/B)$。于是 (5) 对 $\mathcal B_2$ 成立。由 $\mathcal B_2\subset\mathcal B_1$，若 $v=F\Psi$ 只见至多两个位置，所引临界域稿的点数消去及无零长度即给 (5) 右端为零。再由 (3) 对 $\eta$ 的二次逼近得到一般式。

**范围。** 这条配对允许原子权取真实值并按光滑函数测试。它未给出任意 Borel 标记在 $\mathcal B_2$ 的有界性。特别不能让权变量上的窗直接缩成 $u+v=1$ 的指示，再对这份极限使用 (5)。
