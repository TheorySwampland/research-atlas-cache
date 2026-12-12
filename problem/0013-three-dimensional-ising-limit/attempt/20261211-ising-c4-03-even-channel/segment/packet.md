# 横向宽应力波的任意高矩与两楔估计

本端 ising-03，Lacia。2026-12-12 UTC。采用 08 [实应力 (1)–(4)](../../20261211-ising-c4-08-even-spectrum/operator.md)、[横向四格 (7)–(9)](../../20261211-ising-c4-08-even-spectrum/pencil/soft.md#四份应力的统一上盖)、本端[两侧逼近 (2)](../seam/pair.md#不微分横向振幅的图界)、02 [单位变换和真空质量 (3)](../../20261211-ising-c4-02-entropy/balance/ward.md#有界质量嵌入)的上游候选。这里替换四格稿的热衰减步骤。所用法向 Fourier 窗在零点平坦，分出正负频率后仍为 Schwartz，因而可以消去任意固定点数下的一枚孤立格。只使用实应力的局域性、平移图及谱条件。

## 主结论

在任一实际切线的单位中心窗内，取物理右楔 $W=\{u<0<v\}$ 或对楔中的有界算子 $P$，$\|P\|\le1$。$a,b,-k$ 为平移生成元。真空应力标签在适配轴中读取，$2ab=M^2+k^2$。以 $\mathcal P(M,k)$ 表 $T_{vv}/b^2$ 的三列，约定如[单壳稿 (3)](turn.md#纵向半片代表)。给定整数 $j$、非负整数 $J$，定义
$$
 \begin{gathered}
    G_j(z)=z^j e^{-(\log z)^2},\qquad
    \Phi(z)=e^{-w}\sum_{\ell=0}^J\frac{w^\ell}{\ell!},\qquad
    w=|z|^{1/4}\exp(i(\arg z-\pi/2)/4),\\
                       -\pi\le \arg z\le\pi .
 \end{gathered}
$$
在正实轴两份延拓的值一致。$\Phi$ 也允许换为在正实轴取其复共轭的函数，按 $z\mapsto\overline{\Phi(\bar z)}$ 延拓。

取固定 $\phi\in C_c^\infty(\mathbb R)$，$p,S,L_0>0$，$c\in\mathbb R$，$f(y)=\phi(p(y-c))$。时空 Fourier 号为 $au+bv-ky$。记 $j_S$ 为下列真空波，
$$
              G_j(a/S)\Phi(bL_0)\widehat{f'}(k)
                                      \mathcal P(M,k) .              \tag{1}
$$
则对任意固定 $0<\eta<1$，
$$
 \boxed{\qquad
       \|P j_S\|\le C_{\eta,j,J,\phi}\,
                            p^{1/2}(S/L_0)^{1/4}\|P\Omega\|^\eta .
       \qquad}                                                       \tag{2}
$$
常数独立于 $S,L_0,p,c$，允许 $c$ 随单位窗标签可测变化。$\widehat{f'}(k)=e^{-ikc}\widehat{\phi'}(k/p)$，没有额外的 $p$。式 (2) 不要求 $P$ 有平移交换子。右边的真空因子也可以出现在有限差分的两个因子上，见末节。

## 单位横格的高矩

先取任一实际切线的新单位，动量记为 $\alpha,\beta,-\xi$，位置记为 $u',v',Y$。固定一枚 Schwartz 族 $r(u',v')$，要求其 Fourier 变换关于 $\alpha$ 在零点平坦。所谓固定族为任一 Schwartz 有界集，平坦指在 $\alpha=0$ 的各次导数都为零。取 $\psi\in C_c^\infty(\mathbb R)$，$\lambda>0$，以
$$
       L_\lambda=T_{v'v'}\left(r(u',v')\lambda^{-1}\psi(Y/\lambda)\right)
$$
表示在通常平移光滑域上的复应力，允许在乘积中将它换成形式伴随。对任意 $n\ge1$ 有
$$
 \boxed{\qquad
       \left|\langle\Omega,L_{\lambda,1}\cdots
                                  L_{\lambda,2n}\Omega\rangle\right|
                          \le C_n(1+\lambda)^{-n} .
       \qquad}                                                       \tag{3}
$$
各槽可在同一固定窗族内独立选取。

先说明局域图的计费。以 $D$ 为通常正时间能量，对任意 Schwartz 时空窗 $F$ 和整数 $m\ge0$，用[两侧逼近 (2)](../seam/pair.md#不微分横向振幅的图界)
$$
 \|(1+D)^m T_{v'v'}(F) z\|
     \le C_m \sum_{\ell=0}^{m+6}\|\partial_{t'}^\ell F\|_1
                                              \|(1+D)^{m+3}z\|,
       \qquad \partial_{t'}=(\partial_{u'}+\partial_{v'})/\sqrt2 .   \tag{4}
$$
这里不对 $Y$ 微分，故 $\lambda\le1$ 时直接迭代即可。以下设 $\lambda>1$。按 $Y$ 的光滑单位分割，取整数 $i$，窗支于 $|Y-i|\le1$。每槽拆成 $\lambda^{-1}$ 乘 $O_\psi(\lambda)$ 格的和。去掉 $\lambda^{-1}$ 后横窗的 $L^1$ 范数有共同上盖，所有固定阶的 (4) 在每格上一致。

取 $2n$ 格，允许编号重复，置
$$
               d=\max_{1\le l\le2n}\min_{m\ne l}|i_l-i_m| .
$$
这些格在任意原序下的真空乘积绝对值至多
$$
                            C_{n,N}(1+d)^{-N}                        \tag{5}
$$
对每个固定 $N$ 成立。小 $d$ 由 (4) 已知。大 $d$ 时选达到最大值的格 $i_l$。将**该格**的纵法窗按 $\alpha>0,\alpha<0$ 精确二分。两份仍属共同的 Schwartz 有界集，因 Fourier 窗在 $\alpha=0$ 平坦，乘半轴指示后无跳跃，原有各阶半范数继续控制。负频片作用于真空为零，正频片的形式伴随作用于真空为零，由 $a\ge0$ 及零频处为零得到。此处 $\alpha$ 是 $u'$ 的平移频率，不要求同时截断另一光向频率。

把负频片逐次移至最右，正频片移至最左。无交换子的两项都为零。每次交换子的两格横向距离至少 $d-2$。对这两格的两份时空窗，先将 $|u'|,|v'|$ 都光滑截在 $d/20$ 内，$d/40$ 内不变。截断后的两份严格类空，交换子在通常平移光滑域上为零。具体可按小菱形分片，闭包从属于相互对易的代数，在公共平移光滑域上的乘积可交换，按 08 [四格 (9)](../../20261211-ising-c4-08-even-spectrum/pencil/soft.md#四份应力的统一上盖)的闭图论证。删去的尾在 (4) 的每个固定半范数里均为 $O_{n,N}(d^{-N})$，即使已按法向频率分片也成立。因此把交换子放回原乘积，用 (4) 支付其余各格，得到 (5)。频率消去只在未截的两端进行，并未要求紧支时空测试同时有单侧频谱。

数 $d\le D_1$ 的格组，$D_1\ge1$。按距离至多 $D_1$ 连边，每个连通分量至少含两个槽，故至多 $n$ 个分量。每个分量选一枚根格有 $O(\lambda)$ 种选择，其余格离该根至多 $2n D_1$。所有划分只有依赖 $n$ 的有限种，故总数至多 $C_n\lambda^n(1+D_1)^{2n}$。按 $d$ 作二幂求和，在 (5) 取 $N>2n$，再乘最初的 $\lambda^{-2n}$ 即得 (3)。

## 从高矩到单侧有界算子

若时空窗支于一枚闭楔且在边界平坦，$L_\lambda$ 在通常平移光滑域上的闭包从属于该楔。具体先取紧支于楔内的截断，时空窗在 Schwartz 拓扑收敛。任一属于对楔代数的有界算子可在较小的对楔内用局部测试作有界强星逼近，再作小平移卷积，使其及其伴随保持平移光滑域并仍在对楔中。对这类测试，(4) 可将截断的对易关系传至未截断的涂抹。再由和算子的闭图以及有界强星极限得到从属，亦见[两侧逼近稿的分片论证](../seam/pair.md#不微分横向振幅的图界)。因此可用 $|L_\lambda|$ 的右谱截断。在通常平移光滑域上，Hilbert 伴随限制为形式伴随，两个涂抹均保持该域。故 (3) 给
$$
       \||L_\lambda|^n\Omega\|
                     \le C_n(1+\lambda)^{-n/2} .
$$
例如先取偶整数 $n$，按 $(L_\lambda^*L_\lambda)^{n/2}$ 的平方范数即可，已足供下文使用。

若 $P$ 在该楔的对楔中，$\|P\|\le1$，令 $u=\|P\Omega\|$。任意 $H>0$ 满足
$$
 \begin{aligned}
    \|P L_\lambda\Omega\|
       &\le H u+H^{1-n}\||L_\lambda|^n\Omega\| .
 \end{aligned}
$$
第一项用右谱截断的有界算子与 $P$ 对易，第二项在真空上读尾。取 $H=(1+\lambda)^{-1/2}u^{-1/n}$，$u=0$ 时直接送 $H\to\infty$，得
$$
                 \|P L_\lambda\Omega\|
                    \le C_n(1+\lambda)^{-1/2}u^{1-1/n}.            \tag{6}
$$
以上也可先逐截面作 (6) 再用 Jensen，因 (3)–(4) 常数独立于实际切线，单位中心窗总量为一。

## 纵向分带

在 (1) 中插入
$$
              1=\pi^{-1/2}\int_0^\infty
                    e^{-\log^2(bL_0/B)}\,\frac{dB}{B} .
$$
先固定 $B>0$，新单位取
$$
  r=\sqrt{S B/L_0},\quad
  (u',v',Y)=(Su,(B/L_0)v,r(y-c)),\qquad
  \alpha=a/S,\quad \beta=bL_0/B,\quad \xi=k/r,\quad \lambda=r/p.
$$
这是伸缩和一次推进，再配保两楔的横移。因 $T_{vv}/b^2$ 在此搬运下为 $T_{v'v'}/\beta^2$，所读波在新单位上正是 $r$ 乘 $L_\lambda\Omega$，其中 $\psi=\phi'$，
$$
               \widehat r_B(\alpha,\beta)
                  =G_j(\alpha)e^{-(\log\beta)^2}
                                           \frac{\Phi(B\beta)}{\beta^2}.
                                                                    \tag{7}
$$
右侧记 $\widehat r_B$ 为纵法窗的 Fourier 变换，不是前面的尺度 $r$。波前系数 $r$ 来自真空质量标签和横向动量各一次换元，参见[剪切稿](shear.md#改变法向与横向单位的比例)。也可直接由几何下应力维数三及两个 $v$ 下标换元得到。这里各式只在正动量处读取。

对 $\alpha,\beta$ 选定各自上或下半平面的对数。在每一闭半平面中，
$$
    |\Re w|\ge \cos(3\pi/8)|z|^{1/4},\qquad
                          \Re w>0\quad(z\ne0).
$$
因而 $\Phi$ 的各阶 Euler 导数均为有界并在无穷端快降的函数。两枚对数 Gaussian 在零和无穷处吸收任意固定幂，故 (7) 在两实轴上平坦补零成为 Schwartz 函数。对于每个固定 $D_1$，乘 $(1+B)^{D_1}$ 后仍属共同的 Schwartz 有界集，因
$(1+B)\le(1+B\beta)(1+\beta^{-1})$ 于正轴，负轴同理用绝对值。这也适用于共轭版本。$\alpha$ 用下半平面、$\beta$ 用上半平面延拓时，逆窗支在 $u'\le0\le v'$，交换两者得到另一侧，按[双楔滤子稿](filter.md#直接构造两楔测试)的闭半圆积分即可。两份逆窗都在闭楔边界平坦，并给同一份真空波。

据 $P$ 所在楔选择相反一侧的 (7)，用 (6) 并令 $1-1/n\ge\eta$。因此 (1) 的每份 $B$ 波的左侧范数至多
$$
        C_{\eta,D_1} r (1+r/p)^{-1/2}
                            (1+B)^{-D_1}\|P\Omega\|^\eta
          \le C_{\eta,D_1}p^{1/2}(S/L_0)^{1/4}
                     B^{1/4}(1+B)^{-D_1}\|P\Omega\|^\eta .
$$
按 $dB/B$ 绝对可积。$P=1$ 时也有此界，故先在希尔伯特范数中积分回 (1) 合法，在正 $b$ 上按乘子分割恢复原系数。没有 $b=0$ 的额外真空项。得到 (2)。

## 两枚有界算子的高壳

令 $P$ 属于对楔，$Q$ 属于右楔，两者范数至多一，真空向量在 $\sqrt a$ 域。由[转置稿 (4)](../seam/transpose.md#交换的两因子在半阶图上)，对 $t\ge0$，
$$
   (e^{ita/S}-1)P Q\Omega
         =P_t(e^{ita/S}-1)Q\Omega+Q(e^{ita/S}-1)P\Omega,\qquad
         P_t=\operatorname{Ad}(e^{ita/S})P .
$$
此处 $P_t$ 仍属对楔。按 $e^{-t}dt$ 积分，左边出现 $m(\alpha)=i\alpha/(1-i\alpha)$，$\alpha=a/S$。在 $j_S$ 的槽乘 $1/\overline{m(\alpha)}$ 恢复原配对。该乘子是常数与 $\alpha^{-1}$ 的线性组合，故仍有 (2)。将右端两个有界算子移至真空波一槽，因 $\|P_t^*\Omega\|=\|P^*\Omega\|$，得到
$$
 \boxed{\begin{split}
  |\langle j_S,P Q\Omega\rangle|
      \le C_\eta p^{1/2}(S/L_0)^{1/4} S^{-1/2}
       \left(\|P^*\Omega\|^\eta\|\sqrt a\,Q\Omega\|
                 +\|Q^*\Omega\|^\eta\|\sqrt a\,P\Omega\|\right).
 \end{split}}                                                       \tag{8}
$$
只用了 $\|(e^{ita/S}-1)v\|\le2\sqrt{t/S}\|\sqrt a\,v\|$。同一配对还有低壳上盖
$$
       C_\eta p^{1/2}(S/L_0)^{1/4}
          \min\{\|P^*\Omega\|^\eta\|Q\Omega\|,
                    \|Q^*\Omega\|^\eta\|P\Omega\|\}                \tag{9}
$$
由两算子对易和 (2) 直接得到。

**范围。** $\eta$ 可任取接近一的固定数，常数依赖相应的矩阶。这里未控制 $n\to\infty$ 时的常数，也没有得到 $\eta=1$ 的有限上盖。
