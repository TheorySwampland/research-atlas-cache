# 原格双 Laplace 的正和与任意尺度段的严格比较

取[原格轴向稿](curvature-axis.md)的 $G,\chi_R,B_R,D(n),d_n,P_R,b_R(f)$。写
$$
 D(x)=\Delta_{\rm lat}^2G(x),\qquad D(n)=D(ne_1),\qquad
 A(t)=\sum_{x\in\mathbb Z^3}e^{-t|x|^2}D(x),\quad t>0 .
$$
这里 $A$ 是整格二点的带号和。$D(n)$ 在坐标轴上非负，整格 $D(x)$ 未假定非负。下面使用坐标与斜面反射、GKS、Wick 及[滑动红外界](https://arxiv.org/pdf/1912.07973#page=28)，不需连续场旋转或严格幂次输入。

## 主要估计

存在固定 $C_0$ 使
$$
 A''(t)+C_0\ge1,\qquad
 J(R)=A'(R^{-2})+C_0R^{-2},\qquad
 F(R)=\frac3{R^3}\int_0^R r^2J(r)\,dr.                             \tag{1}
$$
$J,F$ 都严格递减。对 $R\ge4$ 有
$$
 \boxed{\qquad
 F(R)\asymp J(R)\asymp\frac{\chi_R}{R^2},
 \qquad
 -\frac{d\log F(R)}{d\log R}\ge c (P_R+R^{-2})^5
              \ge c_f b_R(f)^{5/\beta}.
 \qquad}                                                        \tag{2}
$$
最后的 $\beta>0$ 用[轴向稿 (1)](curvature-axis.md#原轴正谱及横向差分)中的幂次，$f$ 为任意固定非零非负 Schwartz 窗。于是任意实 $S\ge R\ge4$ 都有
$$
 \frac{\chi_S}{\chi_R}\le C(S/R)^2
         \exp\left(-c_f\int_R^S b_r(f)^{5/\beta}\frac{dr}r\right).
                                                                    \tag{3}
$$
下面还给出只用一个原格单位就能在两端同时去掉比较常数的式 (14)。

## 四次方的分解和奇偶层

令 $\mathcal V$ 包含三个单位坐标方向和六个单位斜向 $(e_i\pm e_j)/\sqrt2$，$i<j$。坐标方向取 $c_v=1/3$，斜向取 $c_v=2/3$。展开即有
$$
                  |x|^4=\sum_{v\in\mathcal V} c_v(v\cdot x)^4.    \tag{4}
$$
考虑 $A''(t)$ 中一项。坐标方向在 $v\cdot x=n$ 的每层求和，$|n|\ge4$ 时
$$
  \sum_{y\in\mathbb Z^3\cap v^\perp} e^{-t|y|^2}D(nv+y)\ge0 .
$$
因为 $D(x)=E[(\Delta_{\rm lat}\sigma)_0(\Delta_{\rm lat}\sigma)_x]$，这层横向平移核由中间面反射正性为正定。格高斯是正定核，乘积的可和正定核在零频非负。斜向 $v=w/\sqrt2$，$w=e_i\pm e_j$ 时，先把和限制到 $w\cdot x$ 偶的子格并乘二。每层 $x=nw+y$、$y\in\mathbb Z^3\cap w^\perp$，中间站面 $w\cdot x=n$ 反射正，同样得到 $|n|\ge4$ 的非负性。两种方向有限初层的绝对值一致有界，由[轴向稿 (5)–(6)](curvature-axis.md#原轴正谱及横向差分)和 $\chi_r\le Cr^2$ 得 $|D(x)|\le C(1+|x|)^{-5}$。

斜向还欠
$$
 \left|\sum_x (-1)^{x_i+x_j}(v\cdot x)^4 e^{-t|x|^2}D(x)\right|\le C
 \qquad(t>0).                                                     \tag{5}
$$
为此只需
$$
       |\nabla_i^r D(x)|\le C(1+|x|)^{-5-r}\quad (0\le r\le3)
$$
其中 $\nabla_i$ 为前向一阶差分。这个上盖可直接将[横向矩估计 (6)](curvature-axis.md#原轴正谱及横向差分)用到 $l=4$。确实其证明中 $(-1)^l\Re T^l\ge w_j^l/2-C_lu^l$ 对 $l=4$ 同样成立，斜面上 $z^m u^4\le C m^{-8}z^{\lfloor m/2\rfloor}$ 对大 $m$ 有效。取最大绝对坐标为法向，额外每次差分的乘子至多 $z^{-1/2}(u+w_2+w_3)^{1/2}$，吸收负幂后在 $l=2,4$ 间插值，使用 $\chi_n\le C n^2$ 即得。固定小 $x$ 另用有界性。

$(v\cdot x)^4e^{-t|x|^2}$ 的 $r$ 阶差分由 $C(1+|x|)^{4-r}$ 一致上盖，$0\le r\le3$，可先求导再取单位段平均。故两因子乘积的三次差分由 $C(1+|x|)^{-4}$ 上盖。对交错符号沿第 $i$ 轴分部求和三次即得 (5)。所以选择固定 $C_0$ 后，$A''(t)+C_0$ 至少为一加上 (4) 中任一坐标方向的全部非负晚层乘 $1/3$。

## 这个和所测的幅度

令 $t=R^{-2}\le1$，$\gamma$ 为 $G$ 的协方差谱。对格 Laplace 乘子 $\omega(k)=4\sum_i\sin^2(k_i/2)$，
$$
 A(t)=(\pi/t)^{3/2}
       \int \omega(k)^2\sum_{m\in\mathbb Z^3}
           e^{-|k+2\pi m|^2/(4t)}\,\gamma(dk)
       \asymp t^2\chi_R.                                         \tag{6}
$$
最后一步只用[格高斯比较](curvature.md#严格下界的格点证明)。对任意固定 $b>0$，$\int e^{-b R^2|k|^2}\gamma(dk)\asymp_b R^{-3}\chi_R$，因为主频胞内格高斯别名项只改变有界正倍数。上界用 $|k|^4$ 乘主高斯后放宽其宽度。下界中 $|k|\le a/R$ 的谱质量至多 $C(R/a)^{-3}\chi_{R/a}\le Ca R^{-3}\chi_R$，故取固定小 $a$ 后，其余部分保留正常数比例的高斯质量，且 $\omega(k)^2\ge c_a t^2$。

$A(0+)=0$。$A(t)+C_0 t^2/2$ 严格凸，$J(R)$ 为此函数在 $t$ 处的导数。用 $[0,t]$ 及 $[t,2t]$ 的割线夹逼即得 $J(R)\asymp\chi_R/R^2$。当 $0<R<1$ 时增大固定 $C_0$ 使 $J(R)\asymp R^{-2}$，用 $A'(t)$ 在 $t\ge1$ 有界即可。由 $J$ 递减及 $\chi_R$ 递增，得 $J(R)\le F(R)\le C\chi_R/R^2$。分部积分得到
$$
 E(R)=F(R)-J(R)=\frac2{R^3}\int_0^R[A''(r^{-2})+C_0]dr,
 \qquad -\partial_{\log R} F(R)=3E(R).                             \tag{7}
$$
特别 $E(R)\ge 2/R^2$，$R^3 E(R)$ 递增。

## 保留一段尺度，支付轴上读数

对 $n\ge4$，以[轴向稿 (5)](curvature-axis.md#原轴正谱及横向差分)写
$$
 D(n)=\int z^n\,d\sigma(z,p),\qquad
 d\sigma=(u-w_2-w_3)^2 d\nu_{e_1}.
$$
只在乘上足够多次 $z$ 后积分。由同文 (6) 的 $l=3$，
$$
       \int |p|^2 z^n\,d\sigma\le C\chi_n/n^9                      \tag{8}
$$
对充分大的 $n$ 成立。取 $r_0=c_1 n\sqrt{d_n}$，由 $d_n\le C$ 可取 $c_1$ 使 $r_0\le n/4$。先设 $r_0\ge20$。由 (8)，至多半份 $D(n)$ 在 $|p|>1/r_0$，这里再缩小固定的 $c_1$。对 $r_0/2\le r\le r_0$，在 (4) 的坐标方向中保留整数层 $r\le l\le2r$。该层横向读数为
$$
 \begin{aligned}
 \sum_y e^{-|y|^2/r^2}D(le_1+y)
   &=\pi r^2\int z^l
          \sum_{k\in\mathbb Z^2} e^{-r^2|p+2\pi k|^2/4}\,d\sigma(z,p)\\
   &\ge c r^2 D(n).
 \end{aligned}
$$
因为 $z^l\ge z^n$，且低频带的主高斯有固定下界。乘回 $l^4 e^{-l^2/r^2}$ 并求和，得 $A''(r^{-2})+C_0\ge c r^7 D(n)$。代入 (7)，有
$$
 n^3 E(n)\ge c r_0^8 D(n)=c' n\chi_n d_n^5.                        \tag{9}
$$
若 $r_0<20$，则 $d_n\le C/n^2$，(9) 由 $E(n)\ge2/n^2$、$\chi_n\le C n^2$ 直接给出。有限多个初项可缩小常数。

现在对任意 $4\le n\le R$，$n\chi_n d_n^5\le C R^3 E(R)$。所以
$$
 \begin{aligned}
 R^2\chi_R P_R&=\sum_{4\le n\le R}n\chi_n d_n\\
 &\le C[R^3 E(R)]^{1/5}\sum_{n\le R}(n\chi_n)^{4/5}
 \le C R^2\chi_R\left(\frac{R^2 E(R)}{\chi_R}\right)^{1/5}.
 \end{aligned}                                                     \tag{10}
$$
加上 $E(R)/F(R)\ge c/\chi_R\ge cR^{-2}$，即得 (2)，再积分得 (3)。

## 两端都不留乘法常数

下面构造一个只看当前及过去尺度的单位。令
$$
 X(R)=\sum_x e^{-|x|^2/R^2}G(x),\quad
 W(R)=R^{-2}+\frac{\sum_{n\ge4} n^8 D(n)\phi(n/R)}{R^2 X(R)},
 \quad w(R)=W(R)^5 ,
$$
其中 $\phi$ 为 $[0,\infty)$ 到 $[0,1]$ 的固定光滑函数，在 $[0,1]$ 上为一，在 $[2,\infty)$ 上为零。$X\asymp\chi_R$ 且
$$
 W\asymp P_R+R^{-2},\qquad
 |\partial_{\log R} w|\le C w,\qquad
 \partial_{\log R}\log X\ge c W.                                 \tag{11}
$$
首项及导数上盖中用 $D(n)$ 非增，故将截止从 $R$ 放宽到 $2R$，正和至多增加固定倍数。$X$ 的导数上盖由滑动红外求和。

说明最后一个严格下界。在[轴向横差证明](curvature-axis.md#原轴正谱及横向差分)中，先不将二点用磁化率上盖，便有 $D(n)\le C n^{-4}G(\lfloor c_2 n\rfloor e_1)$，某个固定 $c_2>0$。这是因为斜面转移给出的 $G(\lfloor n/4\rfloor v)$ 至多为相同最大坐标的轴值，对奇数指标取前一个偶数即可。于是
$$
 \sum_{4\le n\le2R}n^8D(n)
 \le C\sum_{\|x\|_\infty\le R}|x|^2 G(x).
$$
确实每个 $N\le n<2N$ 的贡献至多 $C N^5 G(\lfloor c_2 N\rfloor e_1)$，右边取 $c_2N/4\le |x|_1\le c_2N/2$ 即可支付，由[镜面比较](curvature-mirror.md#镜面比较)。有限初段调常数。右边又至少是 $\chi_R-1\gtrsim\chi_R$，用到最近邻正相关。因此 $\partial_{\log R} X$ 同时支付 $W$ 的两项。

写 $I(r,R)=\int_r^R w(u)du/u$。选固定小 $a>0$，使 $a w\le1$，$-\partial_{\log R}\log F\ge a w$ 且 $\partial_{\log R}\log X\ge a w$。设
$$
        L(R)=\sup_{4\le r\le R} F(r)(r/R)^2 e^{aI(r,R)} .
$$
则 $F(R)\le L(R)\le C F(R)$，因为 $F(r)r^2\asymp X(r)$ 且 $X(r)e^{aI(r,R)}\le X(R)$。同时有全区间的精确比较
$$
 (R/S)^2 e^{aI(R,S)}\le\frac{L(S)}{L(R)}
                              \le e^{-aI(R,S)} \qquad(S\ge R\ge4).  \tag{12}
$$
下界只把旧区间的候选留到新终点。上界对 $r\le R$ 用 $(R/S)^2e^{aI(R,S)}\le e^{-aI(R,S)}$。对 $R<r\le S$ 用 $F(r)\le F(R)e^{-aI(R,r)}$ 后再作同一比较。

现在对每个实 Schwartz 窗取带一阶绝对磁化的范数
$$
 \mathcal N_R(f)=\sqrt{L(R)/R}
       \left(M_f+\lambda w(R)\frac{A_R(f)}{q(R)}\right),
 \quad M_f=\sup_x(1+|x|)^5\big(|f(x)|+|x|\,|\nabla f(x)|\big).       \tag{13}
$$
这里 $q(R)=\|M_{1/R}(p)\|_2$ 取一枚固定正球高斯 $p$，$\lambda>0$ 充分小且与窗无关。$\mathcal N_R$ 作为 $f$ 的函数是范数。对全部 $f\ne0$ 同时有
$$
 \boxed{\qquad
 (R/S)^{3/2} e^{cI(R,S)}
  \le \frac{\mathcal N_S(f)}{\mathcal N_R(f)}
  \le (R/S)^{1/2}e^{-cI(R,S)}
  \qquad(S\ge R\ge4).
 \qquad}                                                         \tag{14}
$$
事实上，按[铺盒估计](absolute.md#格点输入与紧性)，$A_R(f)/q(R)$ 及其几乎处处对数宽度导数由 $C M_f$ 控制，函数局部 Lipschitz。故 (11) 保证括号对数的变化至多 $C\lambda I(R,S)$。取 $C\lambda\le a/4$ 后用 (12)，可取 $c=a/4$。在正高斯混合上也可用保序的 $M_f=\sup(1+|x|)^5|f(x)|$，原因同[两宽稿 (15)](curvature-wide.md#同一个估计的范数形式)。

这里所有因子由原格给定。计算 (13) 用到整格高斯权和及固定的轴向截止规则。$w(R)>0$，故扣除已知的第一项后能逐窗精确恢复 $A_R(f)$。由 (2)、(11) 还有
$$
 I(R,S)\ge c_f\int_R^S b_r(f)^{5/\beta}\frac{dr}r
$$
对每个固定非负非零窗成立。若只读两端的原始平均绝对磁化，则 (13) 中的 $M_f$ 项不能略去。特别，(14) 给出的单向比较尚未排除两个窗的相对次序反转。
