# 任意支撑的行列式与曲线投影

本次推导，atlas-56。约定 [光滑秩一](center.md)的 $X,H,d,k$，其中 $d=H^3$，$k=d^{1/3}$。固定整数 $R\ge2$ 及 $0<\delta<1$，以总重数上界 $6R$ 取[中心定理](center.md#定理)的好开集 $U_A$。所需 $k$ 下限、$A$ 及所去掉的整曲线条数上界只依赖 $R,\delta$。以下 $r\ge1$ 为任意整数，允许远大于 $d$。

## 所有长度的 Seshadri 界

定义
$$
             w_R(r)=\begin{cases}
                         r^{1/3},&r\le R,\\
                         R^{1/3}\lceil r/R\rceil,&r>R .
                     \end{cases}
$$
对支撑在 $U_A$ 中的任一长 $r$ 的零维概形 $Z\subset X$，
$$
        \varepsilon(H;I_Z)\ \ge\
              \frac{(1-\delta)k}{5\sqrt[3]6\,w_R(r)} .          \tag{1}
$$
若 $r\le R$，可将分母的 $5$ 去掉。若 $Z$ 约化，对所有 $r$ 均可用分母 $w_R(r)$。这里 Seshadri 常数按[吹起](center.md#吹起与限制)定义。

先给同一点处长理想的压缩论证。设 $(\mathcal O,\mathfrak m)$ 是 $X$ 在一点 $x$ 的局部环，$J$ 为余长 $s$ 的 $\mathfrak m$ 准素理想。给定整曲线 $C$ 通过 $x$，用 $v_i$ 表示其正规化在 $x$ 上方各分支的阶，$b_i=v_i(J)>0$，对 $\gamma>0$ 置
$$
          J_\gamma=\{f\in\mathcal O:v_i(f)\ge\gamma b_i
                                            \ \text{对所有 }i\}.
$$
则对每个整数 $m\ge1$，
$$
           \operatorname{length}\mathcal O/J_{1/m}
                         \le 1+(s-1)/m .                       \tag{2}
$$

事实上，以 $\min_i v_i/b_i$ 过滤 $\mathcal O$，分次代数 $G$ 分级在离散非负有理数中。它嵌入 $\bigoplus_i\mathbf C[t_i]$，其中 $\deg t_i=1/b_i$。次数 $\alpha$ 的像取每个分支在次数 $\alpha b_i$ 处的系数，若非整数则为零。乘法相容，像全为零恰好说明滤过阶更高。所有分支均为零的函数不贡献分次项。$G$ 的零次部分为对角常数。$\operatorname{length}\mathcal O/J_{\gamma}$ 是次数小于 $\gamma$ 的分次项维数之和。

逐支看前 $i-1$ 个投影的公共核在第 $i$ 个多项式环中的像。每个次数上 $G$ 的维数，等于这些像的维数之和。每个像所出现的正次数对加法封闭，因为该像对乘法封闭，且位于整环内。若其中小于 $1/m$ 的正次数集合非空，记最大者为 $\alpha$。将这组正次数分别加上 $0,\alpha,\ldots,(m-1)\alpha$，得到 $m$ 组两两不交、小于 $1$ 的正次数。于是
$$
  m\big(\operatorname{length}\mathcal O/J_{1/m}-1\big)
                   \le\operatorname{length}\mathcal O/J_1-1\le s-1 ,
$$
最后用 $J\subset J_1$。这就给出 (2)。

为证 (1)，按曲线定义测试每条整曲线 $C$，记 $q=HC$。记在正规化上各点的理想阶之和为 $M_C(J)$，不遇支撑点时取零。若 $r\le R$，由重数至多长度的六倍及中心定理，$M_C(I_Z)\le (6r)^{1/3}q/((1-\delta)k)$。若 $Z$ 约化，不论 $r$ 大小，直接每 $R$ 点为一组相加即得所述加强。

一般 $r>R$ 时，对每个局部长 $s>R$ 的支撑点取
$$
                          m=\left\lceil\frac{s-1}{R-1}\right\rceil .
$$
若曲线经过该点，则由 (2) 可用长度至多 $R$ 的 $J_{1/m}$ 测试，且 $M_C(J)\le mM_C(J_{1/m})$。这里替代理想可以依赖测试曲线，因为中心定理同时适用于全部这种理想。上述 $m$ 的总和至多 $3r/R$。其余局部长至多 $R$ 的点，按总长度不超过 $R$ 分组，尽量合并，则组数至多 $2\lceil r/R\rceil$，因为任两组总长之和大于 $R$。逐组使用中心定理，按这些权重相加即证 (1)。

## 任意支撑的 Frobenius 估计

设 $T$ 为光滑射影整曲线，$Z\subset X\times T$ 为在 $T$ 上有限平坦的长 $r$ 的族，几何一般纤维的支撑在 $U_A$。写
$$
     l=\deg\pi_*\mathcal O_Z,\qquad q=\operatorname{pr}_X^*H\cdot[Z],
               \qquad \pi:X\times T\to T.
$$
若这些一般纤维的联合 Seshadri 常数至少为 $s>0$，则
$$
                        l+\frac{3q}{s}\ge0 .                   \tag{3}
$$
因此总可代入 (1) 的右端。特别地在 $r\to\infty$ 且 $k\to\infty$ 的序列上，如果对每个固定 $A>0$，几何一般纤维各支撑点最终均不在次数 $\le Ak$ 的整曲线上，则
$$
                          -l\le o(1)\,r q/k .
$$
这是先固定 $R$ 后用 (1)，再让 $R$ 任意增大。常数 $s$ 可以小于一。

为证明 (3)，任取正整数 $a,b$ 使 $(b+3)/a<s$。在各个好纤维上用[吹起消没与 Skoda 定理](center.md#吹起与限制)，$aH$ 的截面满射至模 $I_Z^{b+1}$ 的截面，故也在参数泛点成立。只需对固定的 $a,b$ 展布。按[定点行列式论证](punctual.md#展布与-frobenius-厚化)，在充分大特征 $p$ 下于 $X\times T$ 取 $Z'=V(I_Z^{[p]})$。相同的参数约化论证适用于一般纤维的有限多个局部环，取一个共同的 $\nu$，有 $I_Z^{3p+\nu}\subset I_Z^{[p]}$ 在参数泛点成立。也可先作有限参数覆，分开所有几何泛支撑点。此时 $l,q$ 同乘覆盖次数，不影响不等式。

置 $m=\lceil(3p+\nu)/b\rceil$。按同一文中的分次代数论证，$maH$ 截面在泛点生成 $Z'$ 上的限制。该论证可直接在半局部环中进行，或者在每个支撑点分别乘起所需首项，同时令其它点的各因子模 $I_Z^{b+1}$ 为零。$K_X$ 平凡、$Z$ 有限平坦，故 $\int\operatorname{ch}_4(\mathcal O_Z)=l$ 仍成立，因 $\operatorname{ch}_3(\mathcal O_Z)=[Z]$ 推到 $T$ 为 $r[T]$。于是
$$
                  0\le \deg\pi_*(\mathcal O_{Z'}(maH))
                         =p^4 l+p^3 ma q.
$$
令 $p\to\infty$ 得 $l+3a q/b\ge0$。再使 $b/a$ 趋近 $s$ 即得 (3)。

## 对称积上的两两碰撞

当所有点都来自同一条光滑参数曲线 $B$ 的映射 $g:B\to X$ 时，可用两两碰撞把常数 $3$ 降为 $2$。设 $T$ 为光滑射影整曲线，给定 $r$ 个映射 $y_i:T\to B$，要求 $g y_i$ 在一般点的值互异，且这些点的联合 Seshadri 常数至少为 $s>0$。写 $\Delta_{ij}$ 为 $B^r$ 中相应两坐标相等的除子，则
$$
         \boxed{\quad \sum_{i<j}\deg (y_i,y_j)^*\Delta_B
                       \le\frac2s\sum_i\deg (g y_i)^*H .\quad}  \tag{4}
$$
左边也就是 $\sum_{i<j}\Delta_{ij}$ 对该参数曲线的次数。它等于 $B$ 上这一族有效除子的有限代数行列式次数的负数。确实，在 $B\times T$ 逐个加入 $y_i$ 的图，结构层限制到先前各图之和时，核为新图上的线丛，次数恰为它与先前各图交数的负数。因而 (4) 亦可对 $B^{(r)}$ 中的参数曲线使用，先作有限覆排序，最后除以覆盖次数。这里要求一般点的 $r$ 个像互异。

取 $(b+3)/a<s$。选取 $rN$ 个 $aH$ 的截面，对 $r$ 组 $b$ 阶 jet 作评价行列式，其中 $N=\binom{b+3}3$。可在参数一般点选到行列式非零，由吹起消没即知。在 $B^r$ 上这个行列式是 $\boxtimes_i g^*\mathcal O_X(aNH)$ 的截面。由[两点 jet 的消失阶](resultant.md#两点-jet-行列式)，其零除子至少为
$$
                        M\sum_{i<j}\Delta_{ij},\qquad
                          M=N(b+2)/2.
$$
这里可以按任意两个行块展开。对应的两点行列式沿 $X\times X$ 的对角理想有至少 $M$ 阶，因而拉到 $B\times B$ 后至少含 $M\Delta_B$。在 $B^r$ 中各 $\Delta_{ij}$ 是互不相同的素除子，可以直接相加。这一做法允许参数曲线在同一个参数值有许多点同时碰撞，也不要求 $g$ 在碰撞点浸入。对 $T$ 拉回并取次数得 (4)，因为 $aN/M=2a/(b+2)$ 可趋于 $2/s$。

## 曲线投影与 gonality

设 $g:B\to X$ 为从光滑射影整曲线到 $X$ 的非恒定映射，$q=\deg g^*H$。设 $f:B\to D$ 为到光滑射影曲线的 $r$ 次有限映射，且 $g$ 在其一般纤维上单射。若一般纤维的 $r$ 个像的联合 Seshadri 常数至少为 $s$，则
$$
                    g_B-1-r(g_D-1)\le 2q/s .                 \tag{5}
$$
这里 $g_B,g_D$ 表示曲线的亏格。

事实上，取 $D$ 的有限正规覆盖 $T$ 分开 $f$ 的一般纤维，覆盖次数为 $m$。在 $T$ 上所得的各有理映射 $y_i$ 延拓为态射，(4) 的右端为 $2m q/s$，因为各图推回 $B$ 的次数总和是 $m$。左端恰为 $m$ 乘分歧除子次数的一半。若某支的分歧指数为 $e$，在 $T$ 的一个上方点取覆盖的局部次数 $e'$，有 $e\mid e'$。在合适坐标中相应的 $e$ 个根是 $t^{e'/e}$ 乘各个 $e$ 次单位根，故贡献 $\binom e2 e'/e=(e-1)e'/2$。相加并用 Riemann–Hurwitz 得 (5)。

若 $g$ 是某整曲线的正规化，则可取 $D=\mathbf P^1$、$r=\operatorname{gon}(B)$。当 $g(B)$ 遇到 $U_A$ 时，普通互异点的 (1) 给
$$
                \boxed{\quad
                    g_B+r-1\le
                    \frac{2w_R(r)}{1-\delta}\,\frac{q}{k} .
                         \quad}                                \tag{6}
$$
更一般地，对于 $r\ge R$，可直接对 (4) 中每个 $R$ 元子集使用联合 Seshadri 常数下界 $(1-\delta)k/R^{1/3}$。按每个指标和每对指标的出现次数计数，得到
$$
                    g_B+r-1\le\frac{2R^{1/3}}{1-\delta}
                                      \frac{r-1}{R-1}\frac qk .
$$
故在 $k\to\infty$ 且 $q/k\to\infty$ 的序列上，若 $r\to\infty$，则 $g_B+r-1=o(rq/k)$，无需对 $r$ 的增长作上界假设。若 $r$ 固定，则 $\limsup (g_B+r-1)k/q\le2r^{1/3}$。

## 对称积参数的范围

对 (4) 的任意参数曲线，令 $d_i=\deg y_i$，常映射取零。在 $B$ 的全纯一形式空间取正交归一基 $\omega_j$，内积约定为 $\langle u,v\rangle=(\mathrm i/2)\int u\wedge\bar v$。则
$$
        \sum_{i<i'}\deg (y_i,y_{i'})^*\Delta_B
           =(g_B+r-1)\sum_i d_i
                 -\sum_{j=1}^{g_B}\left\|\sum_i y_i^*\omega_j\right\|^2 .
$$
事实上，对角类的 Künneth 展开中，两个点类给每对的 $d_i+d_{i'}$，中间的一次上同调配对项给 $-2\operatorname{Re}\sum_j\langle y_i^*\omega_j,y_{i'}^*\omega_j\rangle$。相加并用 $\|y_i^*\omega_j\|^2=d_i$ 即得。最后一项为零恰当 $T$ 到 $B$ 的 Jacobian 的 Abel 和映射为常数，因为各个一形式和就是其微分的分量。因此在固定 $B,r$ 且仅使用同一个 $s$ 下界时，碰撞次数除以 $\sum_i d_i>0$ 至多为 $g_B+r-1$，无基点铅笔达到该值。

这一步仍未给 $d$ 的上界。例如在 $d$ 充分大时，[原始嵌入](singular-elliptic.md#结论)允许取两张一般 $H$ 截面的交 $B$，再用 $H|_B$ 的一个无基点铅笔。此时 $q=r=d$，$g_B=1+d$，其一般纤维在 $X$ 中是三个 $H$ 截面的完全交。由于该纤维的理想用 $H$ 扭转后全局生成，联合 Seshadri 常数至少为 $1$，由体积界恰等于 $1$。于是 (5) 的两侧都是 $2d$。
