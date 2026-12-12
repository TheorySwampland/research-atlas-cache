# 虚移首态在谱锥上的严格幂增益

采用[径向谱 (3)](profile.md)、主端[指数矩 (1)–(3)](../sphere/tube.md)、[磁零点稿的虚移方程](../sphere/residue.md#弱方程不需整份物理能量)、t16v [标记传播 (1)–(3)][prop]、[推进配对 (2)][boost]、[二次位置图 (1)][domain]及 07 [标记水平平移 (1)][fiber]的候选输入。固定任意实际切线 $Y$ 的半径一首态，$B=A+Q$，$Bv=\lambda v$，$\|v\|=1$，$\lambda$ 在 $(1,\infty)$ 的共同紧段。$P$ 为一轴水平动量，$p$ 为水平动量模，$A\ge p$。写
$$
       \theta=1-s,\qquad U=e^{\theta P}v,\qquad
       d\nu_s=\text{向量 }U/\|U\|\text{ 的 }(A,p)\text{ 联合谱概率}.
$$
用 $E$ 表 $A$ 的谱变量。以下估计对 $Y$ 一致，不需检测前历史、同半径条件或 $b(Y)\ne0$。

## 结论

记 $p_*>1$ 为[标记传播稿][prop]的严格自由壁臂指数。任给 $0<\delta<\min(1,2p_*-2)$，取整数 $L\ge\sup_Y\lambda_Y$。有共同常数 $p_1,C$，使对一切充分小的正 $s$，
$$
 \boxed{\begin{aligned}
   \int_{p\ge p_1} (1+sp)\frac E p
             (1-e^{-s(E-p)})^{2L}d\nu_s(E,p)&\le C s^{\delta/2},\\
   s \int(E-p)d\nu_s(E,p)&\le C s^{\delta/(4L)} .
 \end{aligned}}                                                    \tag{1}
$$
第二行也可把 $p$ 换成 $P$，用主端[角平均 (5)](../sphere/radial.md#虚水平位移)证明中 $\langle p-P\rangle\le C$ 的部分。这给出真实无号谱相对锥的正幂增益。尚未得到 $\int(E-p)d\nu_s=O(1)$，也不声称去掉因子 $s$ 后右端趋零。

特别地，[绝对亏损 (1)](defect.md)中的极限一定满足
$$
                           \boxed{\quad R=N .\quad}                 \tag{2}
$$
等号按局部一次空间读。仍可能有 $R-H>0$。这里 $H=\|V\|^2$ 是弱极限的内部长度热范数，(2) 控制的是弱收敛**之前**的两份径向密度。

## 标记位置与热的交换

$D$ 为真面物理梯度，$S_t=e^{-tK}$ 为标记传递，$S_tD=D e^{-tA}$。$y$ 是标记位置乘子。由[传播 (1)][prop]有
$$
 \boxed{\quad
       \|[y,S_t]G\|\le C_\delta t^\delta
                      \|(t+|y|)^{1-\delta}G\|\qquad(t>0)
      \quad}                                                       \tag{3}
$$
在 $yG$ 二次可积时成立。确实按 $t+|y|\asymp R$ 分二幂档，输入档记为 $S$，输出档记为 $R$。在两个宽 $t$ 的小片间，中心距 $d$，交换子块范数至多 $Ct(1+d/t)^{1-2p_*}$。只须扣去两小片各自的中心，再用传播稿 (1)。

当 $R,S$ 可比，对小片按行和列求和，块范数至多
$$
    Ct\sum_{0\le j\le C S/t}(1+j)^{2-2p_*}
                        \le C_\delta t^\delta S^{1-\delta}.
$$
当 $R\gg S$，用两档小片个数的平方根乘积，给
$$
      C R (R/t)^{-2p_*}(R/t)(S/t)
              = C S (t/R)^{2p_*-2}
              \le C t^\delta S^{1-\delta}(S/R)^\delta .
$$
$S\gg R$ 时同理得到 $C t^\delta S^{1-\delta}(R/S)$。在档指标上再作 Schur 检验得 (3)。可先对有限片验证后按[传播 (2)][prop]去截断。

## 在正管宽内搬动质量窗

固定 $0<t\le1/(4L)$，置
$$
        \phi=(1-e^{-ts(A-p)})^L,\qquad
        \widetilde\phi=(1-e^{ts p}S_{ts})^L .
$$
第二个 $p$ 在标记水平平移的谱中，和 $K$ 强对易。这里没有假设 $K\ge p$。$\widetilde\phi$ 只用在下述有足够指数矩的向量上。

对 $0\le u\le 2Lts\le s/2$，令 $U_u=e^{u p} U$。有
$$
       \|U_u\|+\sqrt s\,\|D U_u\|+\|y D U_u\|\le C\|U\| .           \tag{4}
$$
第一项因 $e^{2up}I_0(2\theta p)\le C I_0(2(\theta+u)p)$，这里 $I_0$ 用[径向谱 (4)](profile.md)的角平均。此界由 $I_0(z)\asymp e^z/\sqrt{1+z}$ 和 $\theta\ge1/2$。再由[同虚移稿 (2)](../sphere/branch.md)控制两份相邻管宽的范数比。另两项取[指数矩稿 (1)](../sphere/tube.md)的实相位 $\theta P+u p$，其斜率至多 $1-s/2$。正管宽保证先截断后可去掉。

在标记空间，用 (3) 和 $[y,e^{u p}]$ 在 Fourier 侧的一阶导数，得
$$
 \begin{aligned}
    \|[y,S_u e^{u p}]D U\|
      &\le C u^\delta\|(u+|y|)^{1-\delta}D U_u\|
                         +u\|D U_u\|\\
      &\le C s^{\delta/2}\|U\|,\qquad
         \|S_u e^{u p}yD U\|\le C\|U\|.
 \end{aligned}                                                      \tag{5}
$$
第二行用 Hölder 及 (4)。由交织，$D\phi^j U=\widetilde\phi^j DU$ 对 $j=1,2$ 成立，位置乘子移过两种幂的误差都至多 $C s^{\delta/2}\|U\|$，展开为有限个 (5) 即可。故 $\phi U,\phi^2 U$ 在 $B$ 的最大型域，且
$$
 \boxed{\quad
       |\Re Q(\phi^2 U,U)-Q[\phi U]|
                             \le C s^{\delta/2}\|U\|^2 .
       \quad}                                                      \tag{6}
$$
确实主项都是 $\|\widetilde\phi\, y D U\|^2$，因 $\widetilde\phi$ 自伴且 $y D U$ 在其二次幂的域内。(4) 与 $[y,e^{u p}]$ 处理这一步，无需在整个标记空间给虚移的算子范数上盖。

## 本征方程和推进项

将 $\phi^2 U$ 放在以下方程的第一槽，内积对第二槽线性，
$$
        \big[(1-\theta^2)A+Q+2i\theta J-\lambda\big]U=0 .
$$
$J$ 为沿 $P$ 的推进。以下记 $z=ts(E-p)$，用 $z/(e^z-1)$ 在零处的连续值。按[推进配对 (2)][boost]，有
$$
       \Re\, 2i\theta\langle\phi^2 U,J U\rangle
           =\left\langle U,\,
            2L\theta\,\frac Pp\frac{z}{e^z-1}\phi^2 U\right\rangle .
                                                                    \tag{7}
$$
左边先按位置型解释。确实 $[A,J]=iP$，$[P,J]=iA$。所以 $i[\phi^2,J]$ 等于右槽中的乘子去掉 $\theta$，可用实推进在联合谱上直接微分，$[A-p,J]=-i(A-p)P/p$。该乘子有界，动量模的折角可按几乎处处微分和有界差商处理。真空补中 $p=0$ 的谱为零，见 10 [径向通量 (1)][envelope]或由 $A$ 加权密度与非真空零能量排除。

为在 (7) 使用此导数，可先将两份 $U$ 换成 $\chi_N(p) U$，其中 $\chi_N$ 为半径 $N$ 的光滑截断。该向量是 $v$ 的水平 Schwartz 乘子像，按推进稿 (2) 积分可在推进算子域中使用，且 $J$ 的配对等于位置型。乘 $\phi^2$ 后的推进域由上述有界差商给出。再撤 $\chi_N$，因它与 $\phi^2$ 对易，$U$ 与 $\phi^2 U$ 在位置型中都强收敛，证明 (7)。这里不要求 $U$ 本身在 $J$ 的算子域。

## 正系数

由 (6) 后用[径向谱 (3)](profile.md)的正型，
$$
         Q[\phi U]\ge -\langle A V_\theta\rangle_{\phi U},
       \qquad V_\theta=\Delta w/w+2\theta(w'/w)P/p+\theta^2 .
$$
因此本征式的实部和 (7) 给出
$$
    \int \phi^2
       \left[ E\big(1-2\theta^2-\Delta w/w-2\theta(w'/w)\mu\big)
                -\lambda+2L\theta\mu\,\frac{z}{e^z-1}\right]
                           d\nu_s \le C s^{\delta/2},               \tag{8}
$$
其中 $\mu=I_0'(2\theta p)/I_0(2\theta p)$。在 $v$ 的联合谱上，给定 $E,p$ 的角度是均匀的，虚移后其余弦均值恰为 $\mu$。这里 $w$ 取[径向谱](profile.md)的显式函数。

将中括号乘 $p/E$。其第一项为
$$
       2\theta s p+\lambda-1/2-\theta(\lambda-1)+O(p^{-1})
                    \ \ge\ 2\theta s p+1/2-O(p^{-1}) .
$$
用 $\Delta w/w=1-\lambda/p+O(p^{-2})$、$w'/w=-1+(\lambda-1)/(2p)+O(p^{-2})$ 和 $\mu=1-(4\theta p)^{-1}+O(p^{-2})$。最后一式可在比值 $1-\mu$ 的角积分中用 $u=\sqrt{2\theta p}\,\varphi$，由 $1-\cos\varphi=\varphi^2/2+O(\varphi^4)$ 和 Gaussian 支配，分子与分母各有相对 $O(1/p)$ 误差。

大 $p$ 及小 $s$ 保证 $2L\theta\mu\ge\lambda$，故中括号的其余项乘 $p/E$ 后至少为
$$
             -\lambda z p/E\ \ge\ -\lambda t s p ,
$$
因为 $z/(e^z-1)\ge1-z$。于是 $p\ge p_1$ 时中括号至少是 $c(1+sp)E/p$。在 $p<p_1$ 时负部至多 $C(1+E)$，乘 $\phi^2\le ts E$ 后积分为 $O(s)$。这里 $\|U\|\ge1$，$e^{\theta P}$ 在此段有界，$\|A v\|\le C$ 由[二次位置图][domain]。代回 (8)，用 $1-e^{-t u}\ge t(1-e^{-u})$，证 (1) 首行。

在 $s(E-p)\ge1$ 上可直接由首行控制 $s(E-p)$，在其余部分用 $2L$ 次矩和 Hölder。低动量段直接用 $\|A v\|\le C$，得到次行。若沿[绝对亏损稿](defect.md)的列取极限，任一正紧 $x$ 段上 $s p$ 有共同正下盖，且
$$
      \int \chi(p/r^2)(E/p-1)d\nu_s=O_\chi(s^{\delta/(4L)})
           \qquad\big(\chi\in C_c^\infty((0,\infty))\big).
$$
乘检测端有界的 $\|Z_\epsilon\|^2$，再用该稿 (3)，即得 (2)。未将 $M_Y$ 处于 $r^2$ 之下的全部质量判为 $O(r)$，这两档之间仍可有逃逸。

[prop]: ../../20261211-tangent-uniqueness/harnack/rotation/propagation.md
[boost]: ../../20261211-tangent-uniqueness/shell/ground/boost.md
[domain]: ../../20261211-tangent-uniqueness/harnack/rotation/radial.md
[fiber]: ../../20261211-ising-c4-07-radial-comparison/shell/fiber.md
[envelope]: ../../20261211-ising-c4-10-replica-coupling/orbit/envelope.md
