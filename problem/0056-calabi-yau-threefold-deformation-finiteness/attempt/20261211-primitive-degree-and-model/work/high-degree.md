# 大原始次数下的余切丛与倾斜稳定性

本节处理光滑题定 $X$、$\rho(X)=1$、$H$ 为 ample 且生成 $\operatorname{Pic}(X)/\mathrm{tors}$ 的情形。记 $d=H^3$、$c=c_2(X)H$。这里的估计是本次纸面推导，尚待独立核查。最后的倾斜稳定性结论在下列明确的预印本输入下成立，未独立审定这些输入的全部证明。没有得到 $d$ 的上界。

## 结论

1. 存在绝对常数 $b_0>0$，在每个 $d$ 足够大的对象上，除有限条曲线外的每一点都有 $\varepsilon(H;x)\ge b_0d^{1/3}$。进一步，余切丛在余维一上有任意大次数的对称幂，其生成所需的 $H$ 扭转次数除以幂次至多为 $O(d^{-1/3})$。
2. 若一条整曲线 $\gamma$ 的正规化映射 $f$ 满足 $\mu_{\max}(f^*T_X)>C_1 d^{-1/3}H\gamma$，其中 $C_1$ 是适当的绝对常数，则 $H\gamma=O(d^{1/3})$ 且 $\mu_{\max}(f^*T_X)=O(1)$。适当增大 $C_1$ 后，这种曲线的条数有绝对上界。
3. 用 [Li–Liu–Perry–Zhao, Generalized Bogomolov–Gieseker inequalities via Frobenius, arXiv:2610.18595v1](https://arxiv.org/pdf/2610.18595v1) 的约定，简称 LLPZ。对每个 $\nu^H_{\alpha,\beta H}$ 半稳定对象 $E$，写 $v_i=H^{3-i}\operatorname{ch}_i^{\beta H}(E)$，$\Delta=v_1^2-2v_0v_2$。则存在绝对常数 $C_2$，使全体 $\alpha>0,\ \beta\in\mathbf R$ 均有

$$
 \boxed{\quad
 \alpha^2\Delta+4v_2^2-6v_1\left(v_3-C_2d^{-2/3}\sqrt{\Delta}\right)\ge0 .
 \quad}                                                       \tag{1}
$$

这相当于把极化按体积归一化后使用统一的广义 Bayer–Macrì–Toda 误差。在原始整极化下误差趋于零，不等于逐个对象上误差为零。LLPZ 的 Remark 5.4 以 $\Omega_X^1(uH)$ 整体生成的整数 $u$ 给出 $24u^2$。本节用余维一上的对称幂生成取代这一条件，处理大正特征中所有随 $p$ 增长的截断幂，并重作 Frobenius 斜率估计。

## 从很一般点到余维一

由[结式 Chern 界](resultant.md#秩一及更一般的应用)有 $c\le C_0d^{1/3}$。在 [mass.md 的计数](mass.md#秩一的限径应用)中，直径条件只用来提供此界。因此可取绝对小常数 $\delta>0$，使 $H$ 次数至多 $\delta d^{1/3}$ 的所有整曲线在每个固定模型上都只有有限条，其中有理曲线及法丛不半稳定的光滑椭圆曲线的条数另有绝对上界。此处可将 $\delta$ 再缩小，使 $3\delta<K^{-2/3}$，$K=2\sqrt{13}$。

在这些曲线外取任意 $x$。对通过 $x$ 的整曲线写 $q=H\gamma$、$m=\operatorname{mult}_x\gamma$。若 $m=1$，则 $q/m>\delta d^{1/3}$。若 $m\ge2$ 但 $p_a(\gamma)\le1$，则 $m=2$，仍有 $q/m>\delta d^{1/3}/2$。若 $m\ge2$、$p_a(\gamma)\ge2$ 且 $q\le d$，由[点重数](curve.md#点的重数)和[一维支撑属界](support.md#定理-1)得

$$
 m^{3/2}/4\le p_a(\gamma)\le2K q^{3/2}/\sqrt d .
$$

若 $q>d$，仍按点重数一节，在 $|H|$ 中取两个于 $x$ 消失到 $\lceil d^{1/3}/4\rceil$ 阶的独立截面。每个 $H$ 除子整，它们的交的次数为 $d$，至少一个不含 $\gamma$。这给出 $q/m\ge d^{1/3}/4$。合并即得结论 1 中的 Seshadri 下界。

现在取 $s=b_0d^{1/3}/2$，在[两点 jet 行列式](resultant.md#两点-jet-行列式)中用 $h=H$。可对上述余维至少二的例外集之外的所有点使用同一对 $a,q$。取所有行列式的首项及所需幂的线性张成，得到某个 $M$、整 $t$ 和

$$
 W\subset H^0(X,\operatorname{Sym}^M\Omega_X^1(tH)),
 \qquad t/M<8/s ,
$$

使在这些点的每个完整射影切平面纤维上无共同零点。下证对每个实数 $u>t/M$，所有充分大整数 $r$ 都有

$$
 \mathcal O_X(-t_rH)^{\oplus N_r}\longrightarrow
                  \operatorname{Sym}^r\Omega_X^1,
 \qquad t_r\le ur,                                           \tag{2}
$$

且在余维一满射。

逐纤维工作。在三个变量的多项式环中，$W$ 的像中可取三个次数 $M$ 的齐次式，无共同射影零点。它们形成正则序列，商环最高非零次为 $3(M-1)$。故次数 $r>3(M-1)$ 的所有形式均由 $W$ 乘次数 $r-M$ 的形式张成。反复应用此结论，写 $r=kM+j$，使 $0\le j\le3(M-1)$ 且所需的前 $k$ 步均满足此严格不等式。只对有限个这样的 $j$，预先取使 $\operatorname{Sym}^j\Omega_X^1(t_jH)$ 全局生成的非负整数 $t_j$。全局截面相乘即得 (2)，用 $t_r=kt+t_j$。选取三个纤维多项式时允许依赖点，因为全局映射使用全部乘积。这里没有从射影纤维无基点直接推断同一幂次的向量丛生成。

## 不满足小斜率界的曲线

在 [resultant.md](resultant.md) 中用上面的 $s,h$，记 $C=8/s$，结式取三个次数 $M$ 的截面，$M$ 可被六整除。如果 $\lambda=\mu_{\max}(f^*T_X)>2Cq$，则 $\gamma$ 包含在该文的总消失阶像中。沿 $\gamma$ 的一般光滑点取一条一般方向的横截弧，其上结式的阶数等于在 $\gamma$ 泛点沿理想的阶数。由该文式 (7) 得到非零有效除子 $R$ 满足

$$
 R\equiv 3 M^2 t H,\qquad
 \operatorname{ord}_\gamma R\ge(M/6)^3 .
$$

若采用六次幂后取得的系统，这里的 $M,t$ 都指取幂后的值。由加权平均有一素分支 $P\equiv aH$，$a\ge1$，其泛重数 $r=\operatorname{ord}_{\gamma} P\ge a/(648C)$。当 $d$ 足够大时 $r\ge2$。由 [chern.md 的一阶算子](chern.md#大特征上的准备) 在特征零取从 $\mathcal O_X(P)$ 到 $\mathcal O_X(P+12H)$ 的算子，符号在 $P$ 一般点横截。作用在典范截面上，所得除子不含 $P$，在 $\gamma$ 上至少消失到 $r-1$ 阶。沿 $\gamma$ 泛点的二维正则局部环，两式的交重数至少为 $r(r-1)$，可由吹起闭点的局部交数公式得到。因此

$$
 q r(r-1)\le a(a+12)d,\qquad q=O(d^{1/3}).
$$

再用 [support.md 的式 (6)](support.md#正规化与正次数线丛)，取 $B=T_X$ 或 $\Omega_X^1$。若首个斜率层为线丛，取它在 $f^*T_X$ 中的包含。若为秩二，取其行列式在 $f^*\Omega_X^1$ 中的包含。对该线丛张量正规化曲线的典范线丛后应用式 (6)，取大特征极限再令阈值下降，得到

$$
 \lambda-1\le |e(X)|/2+
 K(c+q)\max\{\sqrt{(c+q)/d},(c+q)/d\}=O(1).
$$

这里 $|e(X)|=O(1)$ 来自 [chern.md](chern.md#结论) 与 $c=O(d^{1/3})$。故提高结论 2 的斜率阈值常数后，所有失效曲线都满足 $q<\delta d^{1/3}$。法丛半稳定的光滑椭圆曲线上，$T_X$ 的限制为两个零斜率半稳定丛的扩张，不能失效。计数即得。

## 广义 BMT 的输入和范围

下文只需结论 1。对固定 $X,H$，若有 (2) 的一个固定块 $r$，其中 $u>0$，则可在 (1) 中用常数 $24u^2$ 代替 $C_2d^{-2/3}$。斜率一律用 $H^2c_1/(d\,\operatorname{rk})$。$\mathcal A_\beta$ 表示按此斜率在 $\beta$ 处倾斜的心，包含 $\mu_{\max}\le\beta$ 的无挠层移位 $[1]$ 与无挠商的最小斜率大于 $\beta$ 的层。倾斜斜率为 $\nu_{\alpha,\beta}=(v_2-\alpha^2 v_0/2)/v_1$，分母为零时取 $+\infty$。

所用外部结论如下。

* [LLPZ v1，§2](https://arxiv.org/pdf/2610.18595v1#page=6) 的倾斜稳定性基本性质、判别式、半圆移动、引理 2.10、2.11 的连续性论证、命题 2.12 和 2.14。使用 [§4](https://arxiv.org/pdf/2610.18595v1#page=20) 的引理 4.3、4.8、4.10。下文取 $K_X\sim0,\ B_0=0$，故无需扭曲 Frobenius 及非平凡的行列式校正。
* [LLPZ v1，§5，Lemma 5.1 和 5.2](https://arxiv.org/pdf/2610.18595v1#page=31) 给出倾斜半稳定对象的特化和统一的大体积不等式。依赖其引用的特化结果，未重新证明。下文按 §5.3 的极限方法计算。没有直接用其结论 1.1 去改小其中常数。
* [Langer, Theorems 3.2、6.1 与 Corollary 6.3](https://annals.math.princeton.edu/wp-content/uploads/annals-v159-n1-p04.pdf) 及[勘误](https://annals.math.princeton.edu/wp-content/uploads/annals-v160-n3-p10.pdf)。在大素特征几何纤维上，$\Omega_X^1$ 仍半稳定且斜率零。这来自原特征零对象的 Ricci-flat 多重稳定性及半稳定性的开性。故纤维上所有斜率半稳定无挠层强半稳定，满足通常判别式不等式，张量时取无挠商保持强半稳定。以下在 LLPZ 记号中可取 $\epsilon=0$。

## 截断幂的余维一表示

固定 $D>3u$，取有理数即可。以下对每个给定 $X,H,r,D$ 作展布，再取足够大的特征 $p$。对 $0\le j<r$ 另取固定整体满射到 $\operatorname{Sym}^j\Omega_X^1$ 的若干 $\mathcal O_X(-t_jH)$。它们和 (2) 只有有限个，可以同时展布，余核的支撑在所有纤维上余维至少二。这由真性和纤维维数上半连续性得到。预先展布这些固定映射的核，并用泛平坦性保留核。它们的最小斜率有统一下界 $-K_0$，因为只需对有限多个层取一次足够正的扭转使其生成。所有常数允许依赖固定对象。

对 $0\le\ell\le3(p-1)$，写 $\ell=kr+j$，$0\le j<r$。将 $k$ 个 (2) 和一个余项映射张量，再接到对称幂及 [LLPZ Lemma 4.3](https://arxiv.org/pdf/2610.18595v1#page=21) 的截断幂 $T^\ell(\Omega_X^1)$。所得映射

$$
 \mathcal O_X(-b_\ell H)^{\oplus N_\ell}\longrightarrow T^\ell(\Omega_X^1),
 \qquad b_\ell=kt_r+t_j\le u\ell+O_X(1)                       \tag{3}
$$

在余维一满射。其核 $R_\ell$ 在非零时满足 $\mu_{\min}(R_\ell)\ge-b_\ell-K_1$，其中 $K_1$ 与 $p,\ell$ 无关。事实上，在余维一逐个实行张量因子的满射，核的相应分层由一个固定的初始核、若干已替换的对称幂和若干未替换的负线丛张成。每个对称幂都是半稳定斜率零，因为来自零斜率半稳定张量幂的商，且行列式次数为零。最后一个从对称幂的张量积到截断幂的满射之核同样半稳定斜率零，因该截断幂也为零斜率。此处各行列式均由 $\det\Omega_X^1$ 的幂给出。由强半稳定张量积定理及斜率过滤，每一层最小斜率至少为 $-b_\ell-K_0$。取逐步复合映射在原直和中的核，分层的商为无挠层，在余维一与上述描述相同，故有相同斜率界。这证明所需估计。特别地，当 $p$ 足够大时同时有

$$
 0\le b_\ell<pD,\qquad \mu_{\min}(R_\ell)>-pD .             \tag{4}
$$

## Frobenius 斜率界

令 $\mathfrak F$ 为绝对 Frobenius。$\mathfrak F^*,\mathfrak F_*$ 在 $\mathcal A_\beta,\mathcal A_{p\beta}$ 之间分别沿正向和反向正合。前者由平坦性与强半稳定性给出。对后者，$\mathfrak F^*\mathfrak F_*G$ 的过滤因子是 $G\otimes T^\ell(\Omega_X^1)$。对于无挠半稳定 $G$ 它们均半稳定且斜率相同，故 $\mathfrak F_*G$ 半稳定，斜率除以 $p$。再对一般层使用 HN 过滤及扭子层即可。

取 $A\ge2D$。若 $E$ 在 $\mathcal A_\beta$ 中 $\nu_{A,\beta}$ 半稳定且斜率零，声称 $\mathfrak F^* E$ 的每个 $\nu_{pA,p\beta}$ 的 HN 斜率都在 $[-3pA/4,3pA/4]$。

分母零的子对象不能出现。其无挠移位部分由 $\mu_{\max}(\mathcal H^{-1}E)\le\beta-A$ 排除，维数至多一的层则由伴随 $\mathfrak F_*\dashv\mathfrak F^*$ 及 $E$ 的半稳定性排除。这里用到 $\omega_X$ 平凡。设首因子 $G$ 斜率为 $\mu>3pA/4$。由 LLPZ 引理 4.8 及 (4)，有

$$
 \sqrt{(pA)^2+\mu^2}-\mu+b_\ell<pA,\qquad
 G(-b_\ell H)\in\mathcal A_{p\beta},\quad
 \nu_{pA,p\beta}^{-}(G(-b_\ell H))>0.
$$

令 $\mathcal T$ 为此心中最小倾斜斜率严格为正的对象及零。它对商和扩张封闭。下证 $G\otimes T^\ell(\Omega_X^1)\in\mathcal T$。它首先属于该心，因为零斜率强半稳定丛的张量保持定义该心用到的斜率范围。令 $C_\ell$ 为 (3) 的锥，使用导出张量积。在余维一，
$$
 \mathcal H^{-1}(G\otimes^{\mathbf L} C_\ell)
      =\mathcal H^0(G)\otimes R_\ell .
$$
若右侧有非零无挠商，它的最小斜率至少为 $p\beta+pA-pD>p\beta$，由 LLPZ 引理 2.10、强半稳定张量和 (4) 得到。余维二以上的差异不影响无挠商的 HN 斜率。另一方面 $\mathcal H^0(G\otimes^{\mathbf L} C_\ell)$ 的维数至多一，且没有更高上同调层。转到倾斜心，故此锥张量的第零上同调只是一个维数至多一的层。这一步允许 (3) 在曲线上失去满射。由长正合列，$G\otimes T^\ell(\Omega_X^1)$ 是 $G(-b_\ell H)^{\oplus N_\ell}$ 的某个商与维数至多一的层的扩张，故在 $\mathcal T$ 中。

Frobenius 过滤遂给 $\mathfrak F^*\mathfrak F_*G\in\mathcal T$。伴随给 $\mathfrak F_*G\to E$ 非零，其像 $I$ 在原心中有斜率至多零，但 $\mathfrak F^*I$ 是 $\mathfrak F^*\mathfrak F_*G$ 的非零商。斜率按 $p$ 倍缩放，矛盾。下界按 LLPZ 引理 4.10 对偶。具体地，取 $E^\sharp=\tau^{\le0}\mathbf R\mathcal H om(E,\mathcal O_X)[1]$，其中截断指对移位后的复形取截断。该对象在参数 $-\beta$ 上半稳定且斜率零。Frobenius 平坦并与此截断对偶交换。末因子的截断对偶嵌入 $(\mathfrak F^*E)^\sharp$，斜率变号，应用已证上界。这里末因子之前的子对象也无无穷斜率子对象。此即所需区间。

## 大体积极限与常数

为核对新斜率界在 LLPZ 后半段的适用性，这里保留极限计算。先设 $A\ge2D$，$A^2,\beta\in\mathbf Q$。给定特征零 $\nu_{A,\beta}$ 半稳定且斜率为零的对象 $E$，由 LLPZ 引理 5.1 在趋于无穷的大特征上取半稳定特化 $E_p$，使 $v_0,v_1,v_2$ 保持、$v_3$ 不减，第一 Chern 类按原类特化。所需的全部开条件在选取特化之前固定。令 $G_i$ 为 $\mathfrak F^*E_p$ 的倾斜 HN 因子，按斜率递减排列。各因子的 $\widehat v_j$ 指用 $p\beta$ 扭转的数值，置
$$
 w_i=\frac{\widehat v_1(G_i)}{p v_1(E)},\quad
 t_i=\frac{\nu_{pA,p\beta}(G_i)}{pA},\quad
 y_i=\frac{pA\widehat v_0(G_i)}{\widehat v_1(G_i)},\qquad
 z=A v_0(E)/v_1(E).
$$
于是 $w_i>0$，且由判别式及上节得到
$$
 \sum w_i=1,\qquad \sum w_it_i=0,\qquad
 \sum w_i y_i=z,\qquad
 |t_i|\le3/4,\qquad y_i^2+2t_i y_i\le1 .
$$
特别 $|y_i|\le 2$。引理 2.8 将 $G_i$ 沿半圆移到参数 $(pA\sqrt{1+t_i^2},p\beta+pAt_i)$，此处倾斜斜率为零。第二参数仍有理。由引理 5.2 的统一大体积不等式，设其中的固定校正曲线类为 $\Gamma_p$。展开回原参数得到

$$
 \widehat v_3(G_i)
 \le\frac{p^2 A^2}{6}(1+4t_i^2)\widehat v_1(G_i)
 +\frac{p^3 A^3}{3}t_i\widehat v_0(G_i)
 +\Gamma_p\cdot\operatorname{ch}_1^{(p\beta+pAt_i)H}(G_i).
$$

对 $i$ 求和并除以 $p^3v_1(E)$，最后一项为 $O(p^{-2})$。确实，按 $p\beta$ 扭转的第一类相加后是原特化第一类的 $p$ 倍，余项由 $|t_i|,|y_i|$ 有界及 $\Gamma_p H$ 固定得到。故

$$
 \frac{v_3(E)}{v_1(E)}-\frac{A^2}{6}
 \le \frac{A^2}{3}\sum_i w_i(2t_i^2+t_i y_i)+o(1).            \tag{5}
$$

若 $z<0$，将所有 $(t_i,y_i)$ 同时取负并逆序，从此可写 $\sum w_i y_i=|z|$。还有
$$
 \sum_{t_i\le0} w_i(1-y_i)\ge0.
$$
在未反号时，取由原非正斜率因子构成的商对象。其第零通常上同调层是 $\mathcal H^0(\mathfrak F^*E_p)$ 的商，无挠部分最小斜率至少 $p\beta+pA$。其负一上同调层的最大斜率至多 $p\beta$。这给出所写不等式。反号时取原非负斜率因子构成的子对象，负一上同调层最大斜率至多 $p\beta-pA$，同理可得。这里用的是本节的强半稳定性以及引理 2.10，故没有额外斜率误差。

对于 $|t|\le3/4,\ y^2+2ty\le1$，有
$$
 \begin{aligned}
 2t^2+ty&\le \tfrac32-\tfrac34 y+\tfrac12t,\\
 2t^2+ty&\le a(1-y)-\tfrac12t,\qquad
 a=\begin{cases}3/4&t\le0,\\15/4&t>0.\end{cases}
 \end{aligned}
$$
把 $y$ 项移到左边，用 $y\le\sqrt{1+t^2}-t$。所得上界
$t^2-at+(t+a)\sqrt{1+t^2}$ 在 $t+a\ge0$ 时凸，分别取全区间及两个半区间的端点弦即得。加权平均后得到
$$
 \sum_iw_i(2t_i^2+t_i y_i)
 \le \tfrac32\min\bigl(1-|z|/2,\ \tfrac52(1-|z|)\bigr)
 \le \tfrac32\sqrt{1-z^2}.
$$
最后一步可分别在 $|z|\le4/5$ 与 $|z|\ge4/5$ 上取第一项与第二项再平方。由 (5) 和 $\Delta(E)=v_1(E)^2(1-z^2)$，得
$$
 v_3(E)-\frac{A^2}6 v_1(E)\le \frac{A^2}2\sqrt{\Delta(E)} .
$$

特别取 $A=2D$。按 LLPZ 引理 2.11 的论证，延拓到该 $A$ 和任意实 $\beta$ 的零斜率对象。具体地，对稳定对象，若 $v_0=0$ 则零斜率已经使 $\beta$ 有理，否则在零斜率曲线上从 $A'\ge A$ 的一侧取有理 $\beta'\to\beta$，由 $2v_2^{\beta'}= (A')^2 v_0$ 知 $(A')^2$ 有理。可这样取的原因是 $v_2^\beta$ 的导数为 $-v_1^\beta\ne0$。稳定性开性和连续性给极限，半稳定情形用 LLPZ 引理 2.9。至此在 $A=2D$ 的常数为 $2D^2$。由 LLPZ 命题 2.12 传到任意 $\alpha>0$，常数至多增加 $(2D)^2/6$，再由命题 2.14 得全参数的 (1)，常数 $(8/3)D^2$。令 $D$ 下降至 $3u$ 即得 $24u^2$。在高次数时由 (2) 可取 $u=O(d^{-1/3})$。有限的较小次数上用 $10H$ 很 ample 和 LLPZ Remark 5.4 取固定上界，放大 $C_2$ 即可。

## 两个数值禁区

下列推论沿用 (1) 的输入。首先，设 $C\subset X$ 是任意一维闭子概形，$q=HC$，允许非约化结构和嵌入点。则
$$
 p_a(C)-1\le
 \min_{a\in\mathbf Z_{\ge1}}\left(\frac{2a q^2}{3d}+\frac q{3a}\right)
          +\sqrt2 C_2 d^{-1/6}\sqrt q .                      \tag{6}
$$
事实上，对 $\beta=-1/a$，$\mathcal I_C$ 是 $\mathcal A_\beta$ 中的无挠层。它的 $v_1=d/a$ 是正分母的最小可能值，因为 $H$ 在模挠线上原始且 Picard 数为一。它无分母零的非零子对象。这样的子对象都是维数至多一的层和无挠层移位 $[1]$ 的扩张，两者到 $\mathcal I_C$ 的态射均为零。因此对任意 $\alpha>0$ 都倾斜半稳定。此处
$$
 v_2=\frac d{2a^2}-q,\quad
 v_3=p_a(C)-1-\frac qa+\frac d{6a^3},\quad \Delta=2dq .
$$
在 (1) 中令 $\alpha$ 下降至零，并对 $a$ 取最小即得 (6)。若 $q\le d$，取 $a=\lfloor\sqrt{d/q}\rfloor$，有 $1/2\le a\sqrt{q/d}\le1$，从而主项至多为 $q^{3/2}/\sqrt d$。若 $q/d\to0$ 且 $q/d^{1/3}\to\infty$，取最接近 $\sqrt{d/(2q)}$ 的整数，得到主项常数 $2\sqrt2/3+o(1)$，误差为低阶。$q$ 很小时仍应使用 [support.md](support.md) 中无附加项的界。

其次，取任意光滑 $i:S\hookrightarrow X$ 属于 $|H|$，$K=H|_S$，$P\in\operatorname{Pic}(S)$，令
$$
 x=\left\{\frac{KP}{d}\right\},\qquad
 \delta=\frac{(KP)^2}d-P^2 .
$$
对所有这样的 $S,P$ 同时有
$$
 \delta\ \ge\ \frac{x(1-x)}3d-2C_2d^{1/3}.                  \tag{7}
$$
将 $P$ 加上 $K$ 的整倍数使 $KP=xd$，两个量不变。取 $E=i_*\mathcal O_S(P)$，在 $\beta=0$ 处为纯二维层，分母 $v_1=d$ 最小。同样无非零分母零的子对象，因此对任意 $\alpha>0$ 倾斜半稳定。由 Grothendieck–Riemann–Roch，
$$
 v_0=0,\quad v_2=d(x-1/2),\quad
 v_3=d(x^2/2-x/2+1/6)-\delta/2,\quad \Delta=d^2.
$$
再于 (1) 取 $\alpha\to0$ 即得 (7)。这个禁区不要求 $P$ 或 $K-P$ 有效，也不要求 $S$ 是很一般成员。

## 对原始次数问题的含义

对光滑秩一的假想大次数序列，(1) 使固定斜率处的广义不等式接近经典 BMT 形式。必须有实际的半稳定对象及足够大的违约量才能由此排除序列。仅有数值向量落在禁区不够，且对 $\operatorname{ch}_i$ 与 $d$ 同阶的对象，允许的原始第三特征误差仍可达 $O(d^{1/3})$。
