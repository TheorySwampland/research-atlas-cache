# 三个原轴距的平方余量

取三维各向同性最近邻 Ising 在精确临界逆温、零场的无限自由态。写 $q(n)=\langle\sigma_0\sigma_{ne_1}\rangle$，并置

$$
r_n=\frac{q(2n)}{q(n)},\qquad
B_n=\frac{q(n)q(3n)}{q(2n)^2},\qquad d_n=(1-2r_n)_+ .
$$

采用下列两份原模型研究稿的估计，存在模型常数 $a>0,\ C<\infty$，使每个充分大整数 $n$ 都满足

$$
 B_n\ \ge\ \frac43\left(1+a\,\frac{d_n^2}{(2r_n)^2}\right)-C n^{-1/2}
 \ \ge\ \frac43(1+a d_n^2)-C n^{-1/2}.                         \tag{1}
$$

三维无质量核 $1/r$ 的三点比恰为 $4/3$。式 (1) 从实际入口 $r_n$ 给出超过它的余量。先前的式 (Y4a) 在 $n,2n,4n$ 比较连续两次倍尺的增长，要求 $r_n\le b_0<1/2$，余量的大小依赖预设的 $b_0$。这里使用弦所需的 $n,2n,3n$，同一常数 $a$ 适用于趋近 $1/2$ 的入口。[先前的两步估计 (Y4a)](../20261209-relative-annulus-gain/record-profile.md)

## 原模型输入

令 $\chi_R=\sum_{\lVert x\rVert_\infty\le R}\langle\sigma_0\sigma_x\rangle$。平面删键的研究稿给出 $q(n)\asymp\chi_n/n^3$、$\chi_n\ge c n^{3/2}$ 以及 $\chi_r/\chi_R\le C(r/R)^{1+\epsilon}$ 对全部 $1\le r\le R$ 成立，可缩小 $\epsilon$ 使 $0<\epsilon<1$。滑动红外比较给反方向的 $\chi_R/\chi_r\le C(R/r)^2$。因此有 $q(n)\ge c n^{-3/2}$，而且对全部整数 $s\ge1$

$$
 c s^{-2+\epsilon}\ \le\ \frac{q(sn)}{q(n)}\ \le\ C s^{-1}.     \tag{2}
$$

这里的常数独立于 $s,n$。点态 Yukawa 研究稿从同一原模型的轴向 Stieltjes 测度取 $m=\sqrt{\text{质量平方}}$，得到有限正测度 $\rho$ 和

$$
 H(u)=\int_{[0,\infty)}e^{-um}\rho(dm),\qquad
 \left|q(n)-\frac{H(n)}{4\pi n}\right|\le C n^{-2}.
$$

结合下界即有 $H(n)=4\pi n q(n)[1+O(n^{-1/2})]$。对充分大整数 $n$ 以及任意整数 $s\ge1$，(2) 给 $H(sn)/H(n)\ge c s^{-1+\epsilon}$，上界为 $1$。常数对所有 $s$ 一致。特别地，存在 $0<d<1$ 和 $N_0$，使 $H(2t)\ge d H(t)$ 对每个整数 $t\ge N_0$ 成立。相同的倍尺下界对 $q$ 也成立，允许使用另一个常数。这些原格比较继承所引仓内研究稿的证明状态。下文只使用其零阶点态结论和倍尺下界。[平面删键与磁化率，式 (1) 及临界下界](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md) · [滑动磁化率界的已发表依据，定理 5.6](https://arxiv.org/html/1912.07973v4#S5.SS3) · [原模型的点态 Yukawa 展开，式 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md)

## 倍尺下界迫出的方差

设 $F(j)=\int_{[0,1]}t^j\,\nu(dt)>0$，且 $F(2j)\ge dF(j)$ 于全部整数 $j\ge N_0$。固定 $n\ge N_0$，以 $t^n\nu(dt)/F(n)$ 为概率律，写 $X=t^n,\ z=EX=F(2n)/F(n)\ge d,\ \delta=1-z$。有一个显式常数

$$
 K=2\log(2/d),\qquad a_d=\frac d8\exp[-(K+1)/d]
$$

使 $\operatorname{Var}X\ge a_d\delta^2$。

若 $\delta>0$，取整数 $k=\lceil K/\delta\rceil$。$F$ 单调非增，且 $(2k+1)n\le2(k+1)n$。在半径 $(k+1)n$ 使用同一个倍尺下界，得到

$$
 \frac{EX^{2k}}{EX^k}=
 \frac{F((2k+1)n)}{F((k+1)n)}\ge d .
$$

在 $X\le1-\delta/2$ 上，有 $X^k\le e^{-k\delta/2}\le d/2$。在其补集上，用 $X^{2k}\le1$。故

$$
 \Pr(X>1-\delta/2)\ge(d/2)EX^k .
$$

Jensen 给 $EX^k\ge z^k$。又 $-\log z\le(1-z)/z\le\delta/d$ 且 $k\delta\le K+1$，遂有 $z^k\ge e^{-(K+1)/d}$。该事件上的 $X-z$ 大于 $\delta/2$。取平方并积分即得所需方差下界。$\delta=0$ 时结论直接成立。特别是 $\delta$ 很小时，要用到的未来半径仍受同一个模型常数 $d$ 控制。

对 **原轴转移** 先作一次精确应用。转移的正谱给 $q(j)=\int_{[0,1]}t^j\nu_{\rm ax}(dt)$。可先在横截面有限、轴向双无限的自由柱使用非负自伴转移，再以自由柱耗尽得到原两点和正谱表示。倍尺下界取自耗尽后的 (2)。令 $E_{\rm ax}$ 为该轴谱在 $n$ 处的倾斜，$X=t^n$，有精确的 $E_{\rm ax}X=r_n$、$E_{\rm ax}X^2=q(3n)/q(n)$。因此对某个 $a_{\rm ax}>0$

$$
 B_n=1+\frac{\operatorname{Var}_{\rm ax}X}{r_n^2}
 \ \ge\ 1+a_{\rm ax}\left(\frac{1-r_n}{r_n}\right)^2 .           \tag{3}
$$

式 (3) 的方差恒等式在原两点上精确成立。[正轴转移，附录 A.3](https://arxiv.org/html/1912.07973v4#A1.SS3) · [自由柱的转移与原两点](../20261209-relative-annulus-gain/plane-block.md)

对 **原磁质量谱** 再取 $F=H$，即取 $t=e^{-m}$，现在 $X=e^{-nm}$、$z=H(2n)/H(n)$。同一证明给 $\operatorname{Var}X\ge a_d(1-z)^2$。包含径向因子 $1/(4\pi n)$ 后，原格的两个无量纲比满足

$$
 2r_n=z+O(n^{-1/2}),\qquad
 B_n=\frac43\,\frac{EX^2}{z^2}\,[1+O(n^{-1/2})].
$$

由于 $z\ge d$ 且 $EX^2\le z$，第二式的误差也是一致的加性 $O(n^{-1/2})$。函数 $x\mapsto(1-x)_+/x$ 及其平方在这里出现的正紧区间上均为 Lipschitz。将 $z$ 换为 $2r_n$ 并用 $EX^2=z^2+\operatorname{Var}X$，得到 (1)。这也处理了 $2r_n$ 略超出 $1$ 或 $d_n$ 小到与原格误差同阶的情况。

## 与弦的符号比较

令 $\theta=\log2/\log3$、$\alpha=2-1/\theta\in(0,1)$，则 $2^\alpha=4/3$。所问的弦 $c_n=(1-\theta)\log q(n)+\theta\log q(3n)-\log q(2n)$ 满足

$$
 c_n=\theta\log B_n+(2\theta-1)\log r_n,\qquad
 c_n\ge0\ \Longleftrightarrow\
 B_n\ge\frac43(2r_n)^{-\alpha}.                                   \tag{4}
$$

特别是 $r_n\ge1/2$ 的全部整数入口，(1) 给 $(-c_n)_+\le C n^{-1/2}$，对所问的 $(\log n)/n$ 权可和。对于 $d_n>0$，实际所需的因子是 $(1-d_n)^{-\alpha}=1+\alpha d_n+O(d_n^2)$（$d_n\downarrow0$）。(1) 给出了平方项，同 $1/2$ 保持固定距离时它给固定正余量。仍须估计其余尺度上，相对 (4) 阈值的负偏差的加权总和。[原弦与加权负部，式 (5)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-scale-path/work/axial-chord-curvature.md)

平方量级对于统一倍尺假设已经可以出现。固定 $b>0$，取拉普拉斯变换 $H_L(u)=(1+u/L)^{-b}$，各 $L>0$ 都有 $H_L(2u)\ge2^{-b}H_L(u)$。令 $x=n/L\downarrow0$，则 $1-z=bx+O(x^2)$，而

$$
 \frac{E X^2}{z^2}
 =\left(\frac{(1+2x)^2}{(1+x)(1+3x)}\right)^b
 =1+bx^2+O(x^3).
$$

这一族可取 $n,L$ 同时趋于无穷，用于检验倍尺不等式能保证的余量阶数。原 Ising 模型额外带有电流几何。取四点 $0,n,2n,3n$（坐标单位为 $e_1$），记 $p_{\rm 交}$、$p_{\rm 嵌}$ 为两份独立有源电流按 $(0,2n),(n,3n)$ 或 $(0,3n),(n,2n)$ 配对时，四端在并图中全连的概率。换源给出 $q(2n)^2p_{\rm 交}=q(n)q(3n)p_{\rm 嵌}$，故 (1) 也给出了实际接通率比 $p_{\rm 交}/p_{\rm 嵌}$ 的下界。对固定 $n$，两次试验都有正的全连概率，因为给定奇偶后，可强制有限条预定实边的重数为正。比较同一比例与 (4) 的阈值即可识别这两种配对还需提供的增益。[随机流换源与四阶恒等式，§3.1](https://arxiv.org/html/1912.07973v4#S3.SS1)

## 由原四点约束入口的质量损失

本节另采用仓内待独立复核的反泡四点下界。令 $G(x)=\langle\sigma_0\sigma_x\rangle$，$\mathcal B_n=\sum_{\|x\|_\infty\le n}G(x)^2$，$b_n=n^3 q(n)^2/\mathcal B_n$。由 $q(n)\asymp\chi_n/n^3$ 和 $\chi_n^2\le(2n+1)^3\mathcal B_n$，有 $0<b_n\le C$。写 $\delta_n=1-H(2n)/H(n)$。存在与半径无关的 $c,C>0$，使所有充分大的整数 $n$ 都满足

$$
 \delta_n\ge c b_n,\qquad d_n+C n^{-1/2}\ge c b_n,\qquad
 B_n\ge\frac43(1+c b_n^2)-C n^{-1/2}.                              \tag{5}
$$

先前的磁化率幂界在近 Coulomb 的长区间上约束两端的平方泡份额。式 (5) 从一个指定的原轴距，直接将入口的份额与 $n,2n,3n$ 的行列式相比。[先前的区间估计 (7)–(8) 与反泡输入的复核状态](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/susceptibility-power-bound.md)

固定非负光滑紧支窗 $\psi$，让它在一个小立方上有正下界。写 $M_R=\sum_x\psi(x/R)\sigma_x$，$D_R(\psi)=3-E M_R^4/(E M_R^2)^2$。反泡稿给每个充分大 $R$ 的 $D_R(\psi)\ge c_\psi\chi_R^2/(R^3\mathcal B_R)$，常数取决于这个固定窗。若 (5) 的首式不成立，可取整数 $n\to\infty$ 使 $\delta_n/b_n\to0$，从而 $\delta_n\to0$。在这列上取

$$
 s=\left\lceil\max\{(\delta_n+n^{-1})^{-1/2},\,1/b_n\}\right\rceil,\qquad R=sn .
$$

则 $s\to\infty,\;s b_n\ge1$，且 $s\delta_n\le\delta_n+\sqrt{\delta_n}+\delta_n/b_n\to0$。对任意整数 $k\ge1$，在 $n$ 处的原磁质量谱上有 $1\ge H(kn)/H(n)=EX^{k-1}\ge1-(k-1)\delta_n$。因此对于每个 $0<u_0<u_1<\infty$，所有 $u\in[u_0,u_1]$ 的 $H(uR)/H(n)$ 一致趋于 $1$。取 $k=\lceil us\rceil$ 作下界，且最终 $us\ge1$，即可同时处理实半径。[反泡四点定理 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)

由全角点态 Yukawa 误差及 $q(R)\ge cR^{-3/2}$，有 $G(\lfloor Ry\rfloor)/q(R)\to |y|_2^{-1}$ 于穿孔紧集上一致。在单位 $R^3q(R)$ 中，半径 $hR$ 的磁量由 $\chi_{\lfloor hR\rfloor}/[R^3q(R)]\le C(h+R^{-1})^{1+\epsilon}$ 控制（$0<h\le1$）。临界格点自身的项也包含在该界中。因此先取 $R\to\infty$，再令 $h\downarrow0$，协方差在分布意义下没有对角接触项。用同一枚 $\psi$ 归一方差，全部场律聚点的协方差都是相同的 Coulomb 核，正常数由 $\psi$ 决定。原模型的场紧性、固定测试矩收敛和 Coulomb 刚性适用于每个这样的子列，迫使 $D_R(\psi)\to0$。确实，若四矩仍有固定偏差，抽取该偏差列的场律收敛子列，极限按刚性为高斯，固定窗的四阶矩必趋于 $3$。[全角格点误差](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md) · [同一固定窗的场紧性与矩收敛 (FI1)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md) · [任一原磁矩子列的有限质量谱刚性，含单一零质量](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-stress-reconstruction/work/finite-spectrum-rigidity.md)

另一方面，MMS 比较在 $\|x\|_\infty=j$ 上给 $G(x)\le q(j)$。对 $n\le j\le R$ 有 $q(j)\le C H(n)/j$，因为点态误差对全部 $j\ge n$ 相对一致且 $H$ 递减。每壳至多 $Cj^2$ 站，故 $\mathcal B_R\le\mathcal B_n+C R H(n)^2$。又 $\chi_R\asymp R^2H(R)\asymp R^2H(n)$，以及 $R H(n)^2/\mathcal B_n\asymp s b_n\ge c$。这些常数均独立于所选序列。反泡估计遂给 $D_R(\psi)\ge c'_\psi>0$，矛盾。这证明首式存在统一的 $c>0$。由 $|\delta_n-d_n|\le C n^{-1/2}$ 得第二式，再由 $b_n\le C$ 及 (1) 得第三式。即使采用这项四点输入，(4) 所需的一阶余量仍取决于同一尺度上的 $d_n$。

进一步采用同一轴谱已有的 $O(|x|^{-3})$ 点态展开，可吸收 (5) 中的全部格点误差，得到某个 $c>0$ 使

$$
 1-2r_n\ge c b_n,\qquad B_n\ge\tfrac43[1+c(1-2r_n)^2]\ge\tfrac43(1+c' b_n^2)
 \qquad(n\ \text{充分大}).                                          \tag{6}
$$

事实上在 $1\le j\le n$，红外上界及平面删键的 $\chi_j/\chi_n$ 估计给 $q(j)\le C\min\{j^{-1},\,n^2q(n)/j^2\}$。置 $A=n^2q(n)\ge c\sqrt n$。按 $j\le A,\ j>A$ 分段，即得 $\mathcal B_n\le 1+C\sum_{j\le n}\min\{1,A^2/j^2\}\le C'A$，于是 $b_n\ge c n q(n)\ge c'n^{-1/2}$。较精细的展开将 $2r_n-z$ 及 (1) 中的加性误差都改为 $O(n^{-3/2})=o(b_n^2)$。先得 $1-2r_n\ge c b_n$，再将此误差吸收进 $(1-2r_n)^2$ 的系数即得 (6)。[有界角向误差与格点展开，式 (3)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-scale-path/work/bounded-angular-error.md)

同一估计在相邻原格距上还有有符号的推论。写 $h_n=nq(n)$，上述展开的零阶和一阶差分给 $h_n-h_{n+1}=[H(n)-H(n+1)]/(4\pi)+O(n^{-3})$。因 $H$ 凸，分子至少为 $[H(n)-H(2n)]/n\ge c H(n)b_n/n$，后者至少为 $c'n^{-2}$。因此 $\log(h_n/h_{n+1})\ge c b_n/n$ 对每个充分大 $n$ 成立。同时每个立方壳至多增加 $C n^2 q(n)^2$ 的平方泡，给 $\log(\mathcal B_{n+1}/\mathcal B_n)\le C b_n/n$。选小的固定 $\gamma>0$，便得 $nq(n)\mathcal B_n^\gamma$ 最终逐个整数递减。这些估计确定了实际原磁振幅的下降方向。(4) 还比较前后两个对数尺度段的下降速率。
