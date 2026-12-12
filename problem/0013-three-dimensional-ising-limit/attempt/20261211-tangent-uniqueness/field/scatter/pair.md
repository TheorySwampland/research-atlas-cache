# 用一档尺寸和同一剂量的小窗分散磁权重

在[模板稿 (1)–(2)][template]与[单窗分裂 (1)–(4)][satellite]的条件下，沿用 $X,Y,U,V,b,p,\alpha_i,\beta_j,f$。除这些输入外用 t16y [两团未除式][addition]和[尺度幂 (1)][array]，以及本端[有号投影 (1)–(2)][signed]。均为候选。以下各 $\mu_Z(F)=\sum_i a_{Z,i}(F)\delta_{\alpha_{Z,i}(F)}$、$A_Z(F)=\max_i a_{Z,i}(F)$、$S_Z(F)=\sum_i \alpha_{Z,i}(F)^2 a_{Z,i}(F)^3$ 取[分散稿][fragment]的规范。

## 结论

有一枚固定光滑紧支概率窗 $f$，对任意 $x_*$ 在其闭支撑外，可以取 $h_n$ 使
$$
  \boxed{\begin{aligned}
     &0\le h_n\in C_c^\infty(B_{1/n}(x_*)),\qquad\int h_n\le1/n,\\
     &A_X(f+h_n)+S_X(f+h_n)\longrightarrow0,\\
     &A_Y(f+h_n)\longrightarrow A_Y(f),\qquad
                  S_Y(f+h_n)\longrightarrow S_Y(f).
  \end{aligned}}                                                     \tag{1}
$$
而且 $Y$ 的每个原正根都有一枚趋向它的新根，所带磁权重趋于旧权重。未要求新根的排名保持不变。与[逐次平分][fragment]不同，每个 $h_n$ 都是若干枚完全相同、两两分离的微窗的平移和。每张表只用一档微观宽度 $r$。一枚微窗内部可有有限多份同一 $p$ 的平移，振幅按[模板稿][template]选择。术语“同一剂量”指一张表上各枚微窗的振幅一致，未限制内部不同位置的振幅相同。

## 配对几何

先固定需处理的排名数 $m$，取[模板稿 (2)][template]的 $p_r,p_*$，$\epsilon=1/g_X(r)$，$h_{r,x}=\epsilon r^{-3}p_r((\cdot-x)/r)$。在远离 $f$ 的任意指定小开球内选一个闭小球。取其中 $N$ 个互异内点 $x_j$。固定不同的正数 $\gamma_1,\ldots,\gamma_N$。每个 $x_j$ 旁再放一个中心 $x_j+s_j e_1$，其中
$$
           \epsilon K_X(s_j)=\gamma_j^2 .
$$
由于二点连续且按[尺度幂][array]在零端趋无穷，可以选到这样的 $s_j\to0$。$g_X(s_j)/g_X(r)=\gamma_j\sqrt\epsilon$，故 $r/s_j\to0$。在 $m,N$、中心、$\gamma_j$ 都固定后送 $r\downarrow0$，所有微窗最终分离。记
$$
     F_r=f+\sum_{j=1}^N (h_{r,x_j}+h_{r,x_j+s_j e_1}).
$$
该增加量的总质量是 $2N\epsilon\int p_r\to0$。

## 有效多项式

固定 $i\le m$，写 $\alpha=\alpha_i$。记
$$
 \begin{gathered}
         M(t)=M_{X,f}(t),\quad H(t)=H_{X,f}(t),\quad
         M_*(t)=M_{U,p_*}(t),\quad H_*(t)=H_{U,p_*}(t),\\
         L=M_*'(\alpha),\qquad
         D=-H_*(\alpha)/L>0,\qquad
         A(t,x)=E[X(x)\sin(tX(f))],\\
         d_j^2=\frac{H_*(\alpha) A(\alpha,x_j)}
                                     {L M'(\alpha)}>0,\qquad
         \omega_j=D\gamma_j .
 \end{gathered}
$$
严格正性、分离点连续性和单根性见[单窗分裂稿][satellite]。$d_j$ 在所选闭球上有与 $N$ 无关的正上下界，固定 $i,m$ 即可。令
$$
       B(z)=\prod_{j=1}^N(z^2-\omega_j^2),\qquad
       P(z)=B(z)\left[z-\sum_{j=1}^N d_j^2
                 \left(\frac1{z-\omega_j}+\frac1{z+\omega_j}\right)\right].
$$
在 $t=\alpha+\sqrt\epsilon\,z$ 及任意固定 $z$ 复紧集有
$$
 \boxed{\begin{aligned}
       \frac{M_{X,F_r}(t)}
            {\epsilon^{N+1/2}L^{2N}M'(\alpha)}&\longrightarrow P(z),\\
       \frac{H_{X,F_r}(t)}
            {\epsilon^N L^{2N}H(\alpha)}&\longrightarrow B(z).
 \end{aligned}}                                                      \tag{2}
$$

### 一对的内部与外部

记 $M_r=M_{X_r,p_r}$、$H_r=H_{X_r,p_r}$。第 $j$ 对上两个复指数的乘积记为 $W_j$。两窗在 $X_r$ 尺度内相距 $s_j/r\to\infty$，且其轴二点为
$$
          K_{X_r}(s_j/r)=\epsilon^2 K_X(s_j)=\epsilon\gamma_j^2 .
$$
故按[两团展开 (3)][profile]的未除式，
$$
 \begin{aligned}
       E W_j
          &=M_r(t)^2-\epsilon\gamma_j^2 H_r(t)^2+o(\epsilon)
            =\epsilon L^2(z^2-\omega_j^2)+o(\epsilon),\\
       \mathcal L_X(W_j)
          &=i\epsilon\left(2M_r(t)H_r(t)+O(\epsilon)\right)
            =2i\epsilon^{3/2} L H_*(\alpha) z+o(\epsilon^{3/2}).
 \end{aligned}                                                       \tag{3}
$$
输入对轴距一规范的实际切线及固定紧支光滑有界窗族一致。只需[t16y 多盒稿 (2)][addition]在两个复读数上按绝对一阶矩计费，及共同的尺度幂余量。这里 $M_r(\alpha)=0$ 精确成立，故没有微模板收敛速度的要求。第二行先将整个对子视作 $X_r$ 的读数，再将远端磁标乘回 $\epsilon$。

传到宏观端时，直接对 $W_j$ 施一次外投影会损失一个 $\epsilon$。须先把两个微指数分别条件到半宽 $s_j/5$ 的格面。每份条件均值与 $M_r(t)$ 的差按[有号投影][signed]和正臂上盖至多
$$
                 C\,g_X(s_j)/g_X(r)=O(\sqrt\epsilon)
$$
于上确界。因为 $M_r(t)=O(\sqrt\epsilon)$，给定两面后的乘积上确界为 $O(\epsilon)$。该乘积仍保留 $E W_j$、$\mathcal L_X(W_j)$ 及与宏观外部的全部配对。

再投到以 $x_j$ 为中心、半宽为充分小固定常数 $\ell$ 的外层格面，取各个外层盒互离且与 $f$ 分离。记第二次投影为 $E W_j+V_j$。由[有号投影 (1)–(2)][signed]对上一步乘积应用，有
$$
 \begin{aligned}
        \|V_j\|_\infty &=O(\epsilon^{3/2}),\\
        E[V_j\exp(i t X(f))]
              &=-2\epsilon^{3/2}L H_*(\alpha) z A(\alpha,x_j)
                                                      +o(\epsilon^{3/2}).
 \end{aligned}                                                       \tag{4}
$$
确实第二步余项至多
$$
        C_\ell\,\epsilon\,\frac{g_X(\ell)}{g_X(s_j)}
                                      (s_j/\ell)^\eta
                                      =o(\epsilon^{3/2}) .
$$
首项是 (3) 第二行乘以中心磁点的外投影，后者与宏观指数的配对为 $i A(t,x_j)$。上述条件化均可先在原格作，对每个 $r$ 先送格距到零。格上 $g$ 比沿列与所写轴二点根之比一致可比，远端磁标与磁点各自的格胞单位精确相消。式 (4) 的范数按格极限上极限理解，不需要对不连续的整面投影作联合场律极限。复紧集上的统一性由固定窗指数矩及投影式的绝对一阶矩上盖给出。

### 合并各对

按最近邻性，计算 $M_{X,F_r}$ 时可以把每对换成 $E W_j+V_j$，计算 $H_{X,F_r}$ 时同样成立，因为可先与远处自旋配对。分母展开中全常数项给 $M(t)\prod E W_j$，单个 $V_j$ 项按 (4) 计算，含两个以上时每项为 $O(\epsilon^{N+1})$。分子中全常数项给 $H(t)\prod E W_j$，其余由[固定盒远端一次上盖][charge]为 $O(\epsilon^{N+1/2})$。代回 (3) 即得 (2)，其中
$$
        P(z)=zB(z)-\sum_j 2d_j^2 z\prod_{k\ne j}(z^2-\omega_k^2).
$$
同样的内外投影在固定频率复紧集上给
$$
       M_{X,F_r}\longrightarrow M_{X,f}M_{U,p_*}^{\,2N},\qquad
       M_{Y,F_r}\longrightarrow M_{Y,f}M_{V,b p_*}^{\,2N} .
                                                                    \tag{5}
$$
此时不用小频率邻域的额外 $\epsilon$。每份投到内部格面后的误差只需 $o(1)$，由 $r/s_j\to0$ 和[两场都成立的滑动幂][array]足够。$Y$ 侧的单窗是 $Y_r(b_r p_r)$，$b_r$ 有界，即使 $b=0$ 也有共同指数矩。

## 根与质量

$P/B$ 在每两个相邻极点之间严格递增，由负无穷到正无穷，两边外侧亦各有一个根。故 $P$ 的 $2N+1$ 枚根 $\zeta$ 全部实且简单，均异于 $\pm\omega_j$。由 (2) 每一枚都给 $F_r$ 的一个根 $\alpha+\sqrt\epsilon(\zeta+o(1))$，而 (5) 的乘积在 $\alpha$ 恰有 $2N+1$ 重根，在小固定邻域中无其它根。按[磁权重公式 (1)][satellite]求导得每个新根的质量趋于
$$
         \boxed{\qquad
             \frac{a_{X,i}(f)}{1+\sum_j d_j^2
                [(\zeta-\omega_j)^{-2}+(\zeta+\omega_j)^{-2}]} .
                  \qquad}                                          \tag{6}
$$
这些质量相加等于 $a_{X,i}(f)$，由 $B/P$ 的简单分式在无穷远的一次项可知。$Y$ 原来的各 $\beta_i$ 在 (5) 的第二极限中仍为单根，故只有一枚新根靠近，质量趋于原值。后一点用[小质量扰动的弱连续性][satellite]，无需控制更后出现的排名。

## 一次处理前若干枚根

取 $\gamma_j=j N^{-1/4}$，$1\le j\le N$。若 $|\zeta|\le D N^{3/4}$，则它距某个极点至多 $D N^{-1/4}$，故 (6) 的分母至少为 $c_m N^{1/2}$。在两边外侧，
$$
       \zeta^2
           \le \left(2\sum_j d_j^2\right)
                     \sum_j d_j^2[(\zeta-\omega_j)^{-2}
                                      +(\zeta+\omega_j)^{-2}]
$$
由 $P(\zeta)=0$ 和 Cauchy。仍有同样下盖。$c_m>0$ 可依模板及球，在前 $m$ 个 $i$ 上取最小即可。因而每份极限质量至多为 $C_m N^{-1/2}a_{X,i}(f)$。

给定精度 $\eta>0$ 先取 $m$ 使两场其余根质量和均小于 $\eta$，再取 $N$ 使上述上盖小于 $\eta$。最后沿模板稿短距列取 $r$ 足够小。由 (5)–(6)，可以保留前 $m$ 组的总质量误差小于 $\eta$，又使 $X$ 各单枚新根质量小于 $2\eta$。增加总质量可任意小，故两场未跟踪的质量各至多 $3\eta$。对 $Y$ 可将前 $m$ 枚跟踪根的高度和权重同时逼近任意指定精度。$X$ 在固定盒内由[实荷上盖][fragment]有 $\alpha a\le C$ 与 $\sum_{\alpha>L} a\le C/L$，所以 $A_X\to0$ 给 $S_X\to0$。$Y$ 在未跟踪部分的 $S$ 至多为 $C^2$ 乘未跟踪质量，跟踪部分由有限枚根连续性处理。取 $\eta\downarrow0$，令 $m\to\infty$，每次都在指定 $B_{1/n}(x_*)$ 内重新选闭小球及全部参数，即得 (1)。

## 等质量的有限表

若只需固定一个 $i$，可另选 $\gamma_j$ 在有限个根上精确取等质量极限。设 $x_j$ 先各自固定并在最后逼近同一点，使 $d_j\to d>0$。取表长 $2N$ 的对称数表 $\pm\omega_j$ 为概率论 Hermite 多项式经 $d$ 倍伸缩后的根。即 $B$ 为首一 $B_{2N}$，其中
$$
         B_0=1,\quad B_1=z,\quad
         B_{k+1}=z B_k-k d^2 B_{k-1}.
$$
由递推归纳有 $B_k'=k B_{k-1}$，且所有根实、单纯、相邻阶严格交错，后一结论在上阶各根代入递推、观察符号即可。此时 $P=z B-d^2B'=B_{2N+1}$，$P'=(2N+1)B$，故 (6) 各为 $a_{X,i}(f)/(2N+1)$。若一对之外再加一枚孤立同形微窗，极点表附加零，用相同投影证明即可读奇数个卫星的版本。该有限表选择不用于 (1)。

[template]: template.md
[satellite]: ../sector/satellite.md
[fragment]: ../sector/fragment.md
[addition]: ../../../20261211-scale-rigidity/response/addition.md
[array]: ../../../20261211-scale-rigidity/zero/array.md
[signed]: ../../higher/signed.md
[profile]: ../sector/profile.md
[charge]: ../../transport/charge.md
