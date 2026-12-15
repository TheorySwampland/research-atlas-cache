# 原始球窗斜率支付当前平方泡的相对增量

沿用[两宽稿](curvature-sharp.md)的球高斯 $p(x)=(4\pi)^{-3/2}e^{-|x|^2/4}$，
$$
 Q_R=E M_{1/R}(p)^2,\quad w(R)=RQ_R,\quad
 \chi_R=\sum_{\|x\|_\infty\le R}G(x),\quad B_R=\sum_{\|x\|_\infty\le R}G(x)^2,\quad
 j_R=\frac{\chi_R^2}{R^3 B_R}.
$$
这里 $M_{1/R}(f)=R^{-3}\sum_x f(x/R)\sigma_x$，$G(x)=E\sigma_0\sigma_x$。原始 $Q_R$ 取实半径，格盒取整数部分。

## 结论

三维临界最近邻原格有固定 $c>0$，对所有充分大的 $R$，
$$
 \boxed{\qquad
 u(R)=-\partial_{\log R}\log(R Q_R)\ge c j_R,\qquad
 l(R)= \partial_{\log R}\log(R^3 Q_R)\ge c j_R^{2/3},\qquad
 c/R\le j_R\le C .
 \qquad}                                                         \tag{1}
$$
因此令 $H(R,S)=\int_R^S j_r\,dr/r$，则
$$
 \boxed{\qquad
 (R/S)^3\exp(cH(R,S))\le\frac{Q_S}{Q_R}
            \le (R/S)\exp(-cH(R,S))\qquad(S\ge R).
 \qquad}                                                         \tag{2}
$$
这次两端都直接用采样高斯方差，不需[两宽稿 (1)](curvature-sharp.md#结论)的 $K/R^3$ 修正。上界一侧另有
$$
  S w(S) u(S)\le C(S/R)^2 R w(R)u(R)\qquad(S\ge R).              \tag{3}
$$
即任意远处的绝对斜率 $w(S)u(S)$ 都至多为当前值的 $C S/R$ 倍。实际上下面先证这个单向传播在正积分主项上有常数一，再利用长平台末端的四阶亏量证明积分主项足以吸收格误差。

除[两宽稿](curvature-sharp.md)及[原格轴向稿 (1)–(3)](curvature-axis.md)的输入（包括 [Ising I 的加权四点不等式](https://github.com/ACACIA0047/research-release/blob/989d7b7bd5e78193fcdd4581ea7bd5ba724ba4d1/manuscript/three-dimensional-ising/non-gaussian-qft/v3/en/paper.tex#L102-L109)）外，以下只增加 [Duminil-Copin–Panis 的定理 1.3](https://arxiv.org/pdf/2404.05700#page=5)。不需预先知道 $j_R$ 有统一正下界。

## 粗幂下界

记 $q(n)=G(ne_1)$。由[镜面比较](curvature-mirror.md#镜面比较)和滑动红外界，
$$
 q(k)\le C\min(k^{-1},\chi_n/k^3)\quad(1\le k\le4n),\qquad
 G(x)\le q(\|x\|_\infty).
$$
于 $\sqrt{\chi_n}$ 处分割，得
$$
 \sum_{k=0}^{4n}(k+2)q(k)\le C\sqrt{\chi_n},\qquad
 B_n\le 1+C\sum_{k\le n,\ k\ge1} k^2q(k)^2\le C\sqrt{\chi_n}.
$$
由前引反射电流式 (1.13)，在 $\beta_c$ 及大 $n$ 有
$$
 1\le C q(n)\left[\chi_{4n}+n\sum_{k=0}^{4n}(k+2)q(k)\right]
   \le C\chi_n^{3/2}/n^2.
$$
因此
$$
 \chi_R\ge c R^{4/3},\qquad
 C\ge j_R\ge c\chi_R^{3/2}/R^3\ge c/R,\qquad
 j_R\chi_R\ge c R^{1/3}.                                          \tag{4}
$$
$j_R$ 的上界用 Cauchy。固定倍径下 $\chi_R,B_R,j_R$ 各自双向可比。对 $B_R$ 只需用壳上界 $B_{2R}-B_R\le C\chi_R^2/R^3\le C B_R$。

## 从当前小斜率推开一整段平台

为避免混同 $B_R$，将[两宽稿 (5)–(8)](curvature-sharp.md#正的逆核)的凸函数记成 $\mathcal B$，取
$$
 X(t)=\sum_x e^{-t|x|^2}G(x),\quad Y(t)=tX(t),\quad D=t\partial_t,
 \quad \mathcal B(t)=\sum_x e^{-t|x|^2}\Delta_{\rm lat}^2G(x)+C_0t^2/2.
$$
对小 $t>0$，
$$
 \mathcal B''\ge1,\quad DY(t)=E(t)+O(t),\quad
 E(t)=\frac18\int_0^t \sqrt{s/t}(1-\sqrt{s/t})^2\mathcal B''(s)\,ds.
$$
$E(t)\ge ct$。对**全部** $0<t'\le t$，比较被积核即有
$$
 E(t')\le\sqrt{t/t'}\,E(t),\qquad
 |Y(t')-Y(t)|\le C(\sqrt{t/t'}-1)E(t).                            \tag{5}
$$
第二式将 $|DY|\le C E$ 积分。它只用绝对值，尚未预设 $DY$ 的符号。

写 $t=R^{-2}$，$L=\max(1,1/j_R)$。要证
$$
                           E(t)\ge c\,Y(t)/L .                   \tag{6}
$$
取待选固定 $M\ge2$，$n=\lceil MLR\rceil$。若 $E(t)\ge c_*Y(t)/(ML)$，其中 $c_*>0$ 是充分小的绝对常数，则已得 (6)。反之 (5) 在 $R\le r\le n$ 上给
$$
 \tfrac12 Y(t)\le Y(r^{-2})\le 2Y(t),\qquad
 \chi_r\asymp r^2 Y(t).
$$
比较常数与 $M,L$ 无关。令 $a=Y(t)\asymp\chi_R/R^2$，则
$$
 B_n\le B_R+C\sum_{R<k\le n} k^2q(k)^2
     \le C LR\, a^2+C n a^2\le C n a^2\asymp\chi_n^2/n^3.          \tag{7}
$$
因此 $j_n\ge c_0>0$，常数仍与 $M,L$ 无关。

## 末端的亏量回传到起点

由[原格轴向稿 (2)–(3)](curvature-axis.md)，(7) 迫使
$$
 d_n=\frac{n^7\Delta_{\rm lat}^2G(ne_1)}{\chi_n}\ge c_1>0 .
$$
具体地，固定一枚光滑紧支非负窗，支撑在 $[-1/4,1/4]^3$ 且中心小盒上至少为一。Ising I 的加权四点不等式给其标准化四阶亏量至少 $c j_n$，而轴向估计 (2) 给上盖 $C[\log^{-2}(2+1/d_n)+n^{-2}]^\beta$。这里只须对一个固定的正亏量反解。

按[正和稿 (8)–(9) 之间的横向低频下界](curvature-sum.md#保留一段尺度支付轴上读数)，可取 $r_0=c_2n\sqrt{d_n}$，使
$$
 c_3 n\le r_0\le n/4,\qquad
 \mathcal B''(r^{-2})\ge c r^7\Delta_{\rm lat}^2G(ne_1)\ge c'\chi_n
                   \quad(r_0/2\le r\le r_0).
$$
此时固定 $M\ge4/c_3$，则 $r_0/2\ge2R$。在 $E(t)$ 的积分中只保留这段 $s=r^{-2}$，长度 $\asymp n^{-2}$，平方因子至少 $1/4$，首个平方根至少 $R/n$。故
$$
 E(t)\ge c (R/n)n^{-2}\chi_n\ge c'(R/n)Y(t)\ge c''Y(t)/L .
$$
这就得到 (6)。先固定 (7) 的比较常数，再选 $M$，故没有常数循环。

## 去掉格误差

由 (4)、(6)，
$$
 E(t)\ge c\,j_R Y(t),\qquad E(t)/t\ge c j_R\chi_R\ge c R^{1/3}.
$$
所以 $DY(t)=E(t)(1+O(R^{-1/3}))$。返回格上采样时取 $t=(8R^2)^{-1}$，只改变固定倍径。由[两宽稿的 Poisson 公式](curvature-sharp.md#回到格心采样)，$w(R)$ 与 $c_*'Y(t)$ 及其一阶对数导数的差均为指数小量，$c_*'=8(8\pi)^{-3/2}$。故
$$
 w(R)u(R)=2c_*' E(t)(1+O(R^{-1/3})),\qquad
 w(S)u(S)\le (1+C R^{-1/3})(S/R)w(R)u(R)\quad(S\ge R).            \tag{8}
$$
得 (1) 第一式和比 (3) 更精细的版本。

再取 $a_0>0$ 充分小，$m=a_0 R j_R^{1/3}$。由 (4) 有 $1\ll m\le R$，且 Cauchy 给 $\chi_m\le C m^{3/2}\sqrt{B_R}\le\chi_R/2$。于是
$$
 -D X(t)=t\sum_x |x|^2e^{-t|x|^2}G(x)\ge c(m/R)^2\chi_R.
$$
利用 $R^3 Q_R=c_*' X(t)/8$ 加指数小余项，得到 (1) 第二式。积分给 (2)。

## 两宽的一阶绝对矩权重

取
$$
 v_R=2Q_{2R}/Q_R,\quad h_R=(1-v_R)(v_R-1/4),\qquad
 \mathcal N_R(f)=M_f\sqrt{Q_R}+\alpha h_R E|M_{1/R}(f)|,
$$
其中 $M_f=\sup_x(1+|x|)^5(|f|+|x|\,|\nabla f|)$。则 $1/4<v_R<1$ 且 $h_R\ge c j_R$。确实，在 $[R,2R]$ 应用 (1) 并用固定倍径可比，两端距离各至少 $c j_R$，两距离之和恒为 $3/4$。由 (8) 及[两宽稿 (9)](curvature-sharp.md#正的逆核)，$u(s)\le C u(R)$ 与 $l(s)\le C l(R)$ 都在 $R\le s\le2R$ 有效。因而[两宽稿末段](curvature-sharp.md#共享两端余量)可逐式使用原始 $Q$。对固定充分小的 $\alpha>0$ 和全部实 Schwartz 窗 $f\ne0$，同时有
$$
 \boxed{\qquad
 (R/S)^{3/2}\exp(cH(R,S))\le\frac{\mathcal N_S(f)}{\mathcal N_R(f)}
                   \le(R/S)^{1/2}\exp(-cH(R,S))\qquad(S\ge R).
 \qquad}                                                        \tag{9}
$$
两宽余量 $h_R$ 至少为 $c/R$，故逐半径扣除已知项并恢复一阶绝对矩时，额外除数的倒数至多为 $C R$。若再接入同题的[全尺度平方泡下增长](../../20261211-tangent-uniqueness/higher/bootstrap.md)给出的 $B_R\lesssim\chi_R^2/R^3$，则 (1) 两端余量和 $h_R$ 都有固定正下界，(9) 中可直接将 $h_R$ 换成一并相应取小 $\alpha$，把 $H(R,S)$ 换成 $\log(S/R)$。本节前面的估计均不以这一额外结果为前提。
