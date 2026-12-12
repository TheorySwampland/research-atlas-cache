# 反轴的全部共同法向阶

本端 Lacia，条件证明。沿用[剪切接触](cusp.md)、[完整剪切分布](slant.md)、[内段](gap.md)、[频带阶数](order.md)的假设、记号和各自候选上游。本页给出反轴 $v=0$ 上共同法向位移的所有阶。外段的第 $l$ 阶只看到一侧严格大于 $l$ 的角，第一枚可见剪切矩给出有号角的下降阶乘。由此得到一种分离所有有号角的必要条件。始终没有对点源单独施加自旋谱投影后再用其点源性质。

## 法向读数

仍取两磁点及源的三份横支撑两两严格分离，允许源横窗 $h$ 在两端之间。记
$$
 \begin{aligned}
    D &= M^2+k^2=2ab,\qquad f_{\epsilon,c}(u,v,y_0)
                       = q(u)\theta_\epsilon(v-c)h(y_0),\\
    T^{[l]}(g)
       &=\int\big\langle\widehat h(k)w,\
            D^l\mathscr R(k)\widehat{g(Y)\zeta}(k)\big\rangle
                                                   \frac{dk}{2\pi},\\
    G_{l+1}q(s)&=\frac1{l!}\int_{-\infty}^s(s-u)^l q(u)\,du .
 \end{aligned}
$$
$l$ 为任意固定非负整数。第一槽是源，第二槽线性。$D^l$ 放在测试一侧。积分仍按[内段稿的光滑质量分割](gap.md#结论)读。则 $T^{[l]}$ 实，支在同一闭段 $[y_-,y_+]$，且
$$
 \boxed{\begin{aligned}
     T^{[l]}(Y^m)&=0\qquad(0\le m\le l),\\
     \lim_{\epsilon\downarrow0}
        \left.\partial_c^l\Im\langle W(f_{\epsilon,c}),Z_t\rangle
                                                       \right|_{c=0}
       &=2^{-l-2}T^{[l]}\big(Y\mapsto G_{l+1}q(tY)\big).
 \end{aligned}}                                                     \tag{1}
$$
$Z_t$ 是 $(t y,0,y),(t z,0,z)$ 上按实 $\eta(y,z)$ 涂抹的去真空二磁波。固定紧 $t$ 段后，仍可求每一固定阶 $t$ 导数。$l=0$ 正是[内段稿 (1)](gap.md#结论)。任意固定 $t\ne0$ 上，(1) 右端随 $q$ 变化可测出整个 $T^{[l]}$，取 $G_{l+1}q$ 为给定光滑测试在所需紧段的延伸，再在外端光滑截断即可。

如在定义右槽另乘 $\overline{\widehat\theta(sD)}$，$s\ge0$，记为 $T_s^{[l]}$。有
$$
   \boxed{\quad \sup_{s\ge0}
       \left(\int_{-R}^R|T_s^{[l]}(e^{irY})|^2\,dr\right)^{1/2}
          \le C_l R^{\sigma+\vartheta+2l}\|\eta\|_{L^2},
                 \qquad R\ge1 .\quad}                               \tag{2}
$$
$\vartheta=2\beta-1$ 如[频带稿 (1)](order.md#结论)。对固定光滑 $\eta$，$T_s^{[l]}$ 是光滑紧支函数，在 $s\downarrow0$ 时于每阶一致收敛到 $T^{[l]}$。因此 (1) 的左端有任意阶的上述撤窗定义。尚未从这些导数推出对 $c$ 的收敛幂级数。

## 质量上端与低阶矩

[内段稿 (2)](gap.md#结论)对 $T_s^{[l]}$ 仍逐式成立。具体在 $M\asymp A$ 的高端先提出 $A^{2l}$，余下乘子是 $(D/A^2)^l$，$k$ 的 $j$ 阶实导数至多 $C_{j,l}A^{-j}(1+|k|)^{2l}$。在 $k$ 的单位复盘和 $M/A$ 的固定小复邻域它一致有界。故在移频估计、低阶 $k$ 展开、角多项式及质量传播各步，只需增加 $2l$ 个质量幂和 $\widehat h$ 的有限个衰减阶。仍可取任意逆幂。$M\le 2$ 直接用 $D^l\le C_l(1+|k|)^{2l}$。同样在[频带稿 (3)–(6)](order.md#按横频作二次积分)中，低段多付 $R^{2l}$，高段的 Taylor 余项为
$$
                  C_{d,l} A^{\sigma+\vartheta+2l}(R/A)^d
$$
乘 $\|\eta\|_2$。取 $d>\sigma+\vartheta+2l$ 即得 (2)，高段的角截断在固定 $d,l$ 后选取。光滑时的加强沿用[频带稿 (7)](order.md#固定光滑横窗时的平坦性)，共同横移的分部始终作用于 $\widehat\zeta_\eta(k-r)$。这样也证明支撑及 $s\downarrow0$ 所需的收敛。

对 $m\le l$，在任意正紧质量带和有限自旋行上有
$$
       D^l \mathscr R(k)(i\partial_k)^m\widehat\zeta(k)
             =D^l(i\partial_k+2\mathcal J/D)^m\widehat\zeta(k),
        \qquad \mathcal J=MS .
                                                                    \tag{3}
$$
右侧展开后只有 $k,M^2,\mathcal J$ 的多项式乘 $\partial_k^a\widehat\zeta(k)$。确实每次操作只增加至多一次 $D$ 的分母，且 $D'=2k$。这个无分母等式可在 $M$ 的任意有界带撤去角截断及小质量下限，由[接触稿 (8)](cusp.md#大质量端)及实轴酉性即可。

外段每一项与 $h$ 配对为零。内段的每一项在质量部分和 $\rho(M/L)$ 下为有限份如下的读数，
$$
    \left\langle w,\,
        \mathcal J^j M^{2b}\rho(M/L)\widehat{H\zeta}(0)\right\rangle,
                   \qquad \operatorname{supp}H\subset\operatorname{supp}h,
                                                                    \tag{4}
$$
其中 $H$ 为光滑函数，由 $h$ 的导数乘多项式组合而成。按[内段稿 (3)–(4)](gap.md#一枚固定的内位置乘子)，$\widehat{H\zeta}(0)$ 被同一 $P$ 杀掉。其各固定阶 $\mathcal J$ 矩在有界质量带仅花质量的固定幂，由 (8) 和 $\widehat H$ 的迅降即知。对偶函数 $z^{2b}\rho(z)$ 用[内段稿 (9)](gap.md#角多项式及质量传播)的固定阶版本，在 $M$ 上取有限传播乘子代替 $M^{2b}\rho(M/L)$。误差任意逆 $L$ 幂，保留项由该稿 (4) 为零。故 (4) 趋零，证明 (1) 首行。这一步允许 $m=l$。

## 法向求导的低频端

先令 $q=Q^{(l)}$，其中 $Q$ 为实光滑紧窗且积分零。对固定 $\epsilon>0$ 求 $c$ 导数，源槽产生 $(-ib)^l$，而 $\overline{\widehat q(a)}=(ia)^l\overline{\widehat Q(a)}$。故共同标架公式为
$$
    \left.\partial_c^l\langle W(f_{\epsilon,c}),Z_t\rangle\right|_{c=0}
     =\frac{2^{-l}}{4\pi}\int_0^\infty\overline{\widehat Q(a)}
             T^{[l]}_{\epsilon/(2a)}(e^{itaY})\,\frac{da}{a} .
                                                                    \tag{5}
$$
固定源窗下仍有全普通能量图，$D^l$ 只多付固定能量幂。$a=0$ 处由 $\widehat Q(a)=O(a)$ 支付。上一节的有限阶界允许撤去 $\epsilon$。

对避零的 $Q$ 在 $t=0$ 求 $m\ge1$ 阶导数，若 $Q$ 支在正半轴，极限由同号实性为实。与[接触稿 (4)](cusp.md#撤源窗和读出接触)相同，其标量因子除正常数外为 $\int Q^{(m-1)}(u)/u\,du$，可取一对面积相反的短窗使它非零。故 $T^{[l]}(Y^m)$ 实。零次已证为零，紧支分布由各矩唯一确定，故 $T^{[l]}$ 实。对 (5) 应用[剪切稿的正弦积分](slant.md#从纵向频率撤回)，得 (1) 次行，因为 $\int_{-\infty}^s Q(u)du=G_{l+1}q(s)$。

一般 $q$ 在整个紧 $t$ 段所用 $t[y_-,y_+]$ 的右方选取 $l+1$ 枚实短窗，使 $0$ 至 $l$ 次矩矩阵可逆。可在互异点处逼近点质量，用 Vandermonde 行列式。扣去这些窗的线性组合使 $q$ 的前 $l+1$ 个矩为零，此时可写为上述形式。被扣去者在 (1) 右边恒零，在左边因同号实性对充分小 $c,\epsilon$ 的虚部也恒零。这证明一般情形，不曾给 $a^{-l-1}$ 在零点处单独指定延拓。

## 外段逐角分离

对任一 Borel 质量集 $K\Subset(0,\infty)$，记 $E_{K,j}=\mathbf1_{\{M\in K,S=j\}}$，$j\in\mathbb Z$。固定实 $\eta$ 及 $w$。下列两条等价。

1. 在 $h$ 的支撑位于整个磁端闭凸包的左方时，(1) 左端对所有 $q,h$，所有 $l\ge0$ 和一枚固定 $t\ne0$ 为零。
2. 对每个 $K$、每个 $j>0$ 及每个实 $k$ 都有
   $$
          \boxed{\qquad
               \langle w,E_{K,j}\widehat\zeta(k)\rangle=0 .
             \qquad}                                                 \tag{6}
   $$

右外段的同一条件与 $j<0$ 的 (6) 等价。各自只读一个角符号，因为[完整剪切稿的单侧支撑](slant.md#从移频到任意窗)在乘 $D^l$ 后仍成立。于是 (6) 推出第一条，只须在正紧质量带内先取有限角，再由酉性及各带的定义收回。低质量带允许趋零。若允许直积分上的实中心权，则对等价的两边都应允许同一族权。

先看左段的最低非平凡矩。记 $(j)_{\underline m}=j(j-1)\cdots(j-m+1)$。有
$$
   \boxed{\quad
     T^{[l]}(Y^{l+1})
       =\int h(y_0)\!
          \sum_{j>l}\big\langle w,\mathbf1_{\{S=j\}}
               (2M)^l (j)_{\underline{l+1}} e^{M y_0}
                             \widehat\zeta(-iM)\big\rangle\,dy_0 .
     \quad}                                                         \tag{7}
$$
这包括[接触稿 (5)](cusp.md#第一阶的两个自旋符号)。在 $k=-iM$ 处，$D^l(i\partial_k+2\mathcal J/D)^{l+1}$ 最高只剩简单极点，分子以 $D$ 取余是
$\prod_{a=0}^l(2\mathcal J-2ia k)$ 乘未微分的 $\widehat\zeta(k)$。每多一次操作，增加最高分母的两项正是乘 $2\mathcal J$ 和微分上一阶的 $D^{-a}$。极点值给 $(2M)^{l+1}(j)_{\underline{l+1}}$，再由 $D^{-1}$ 的左侧指数核除以 $2M$，得 (7)。

以下说明全部更高矩怎样分离角。暂限正紧质量和单角 $j>0$，写 $z=k+iM$，$\widehat\zeta_j=\mathbf1_{\{S=j\}}\widehat\zeta$。对 $m=l+d+1$，$d\ge0$，在 $z=0$ 有 Laurent 展开
$$
 \begin{aligned}
  (k-iM)^{-j}\widehat\zeta_j(k)&=\sum_{n\ge0}c_{j,n}z^n,\\
  \mathbf1_{\{S=j\}}D^l\mathscr R(k)(i\partial_k)^m\widehat\zeta(k)
     &= i^m (k-iM)^{l+j}
            \sum_{n\ge0}(j+n)_{\underline m}\,c_{j,n}z^{n+l-m}.
 \end{aligned}                                                       \tag{8}
$$
确实由[接触稿 (1)](cusp.md#约定和可测的量)，$\mathbf1_{\{S=j\}}\mathfrak r\widehat\zeta(k)=z^j(k-iM)^{-j}\widehat\zeta_j(k)$。在同一正紧质量带可把 $k=z-iM$ 视为变质量取值，取小于质量下限的统一复盘即足够。这里只用到 $n\le d$ 的系数。尤其中间的 $(k-iM)^{\pm j}$ 始终在同一角行相消，不在无界角上单独估算它们。

设第一条成立，故 $T^{[l]}=0$。按 $d$ 归纳欲证
$$
       \langle w,E_{K,j}\,\partial_k^d\widehat\zeta(-iM)\rangle=0
                            \qquad(K\Subset(0,\infty),\ j>0).        \tag{9}
$$
设对 $0$ 至 $d-1$ 已证，$d=0$ 时为空条件。因 (9) 对质量 Borel 集成立，可在正紧质量带内乘任意有界质量函数。于是 (8) 的 $n<d$ 各项在取左段留数并与 $w$ 配对后全灭，包括 $e^{iky_0}$ 及外系数的各阶微分。$n=d$ 只剩简单极点，$c_{j,d}$ 中只保留 $( -2iM)^{-j}\partial_k^d\widehat\zeta_j(-iM)/d!$。左段逆变换的留数因子为 $-i$，故
$$
  0=T^{[l]}(Y^{l+d+1})
       =\frac{i^d}{d!}\int h(y_0)\!
          \sum_{j>0}\left\langle w,\mathbf1_{\{S=j\}}
            (2M)^l \frac{(j+d)!}{j!}(j)_{\underline{l+1}} e^{M y_0}
                   \partial_k^d\widehat\zeta(-iM)\right\rangle dy_0 .
                                                                    \tag{10}
$$
此处用了 $(j+d)_{\underline{l+d+1}}=(j+d)!(j)_{\underline{l+1}}/j!$。(10) 对 $d=0$ 正是 (7)。

说明留数和极限的依据。在有限角与正紧质量带上 (8) 的极点部分可由 $D$ 分母的有理分式逐项计算。余下多项式乘 $\widehat\zeta$ 的导数在左外段无支撑。等价地，$y_0<y_-$ 时向下移线，$\widehat h$ 经分部给实方向任意逆幂，竖直方向由严格横距给指数小量。相应变质量留数的定义同[接触稿外侧取值](cusp.md#外侧取值)。在 (10) 的保留项中只有固定次角幂、非负质量幂和固定阶 $\partial_k^d$。对 $y_0$ 在左侧任意紧段，高质量尾由该稿的变质量指数上盖控制，乘 $Y^d$ 不改变估计。低质量只用 $M\le1$ 的同一上盖。故可从正紧带和有限角恢复 (10)，并在固定 $y_0$ 上取得质量有限变差测度。先用归纳消去各有限带的低阶留数，随后才撤带，避免在小质量端估计 $( -2iM)^{-j}$。

由任意实 $h$ 和左段的连续性，(10) 中的被积读数在 $y_0<y_-$ 恒零。固定一点并向左任移，应用 Laplace 唯一性，在正紧 Borel 集 $K$ 上去掉 $e^{M y_0}(2M)^l$，得
$$
        \sum_{j\ge1}(j)_{\underline{l+1}} a_j=0,\qquad
        a_j=\frac{(j+d)!}{j!}\,
           \langle w,E_{K,j}\partial_k^d\widehat\zeta(-iM)\rangle ,
                  \qquad l=0,1,\ldots .                             \tag{11}
$$
这里的 $a_j$ 指数衰减。取半径大于 $2\sup K+2$ 的固定圆，在其上用[低频圆盘 (4)](../../20261211-ising-c4-02-entropy/front/thin.md#低频圆盘中的指数衰减)的高角指数尾。Cauchy 核 $(k+iM)^{-d-1}$ 是质量的有界乘子，沿该圆积分就得到变质量导数的同一尾。因而 $\sum_{j\ge1}a_j x^j$ 在稍大于单位盘的圆盘全纯，(11) 表明它在 $1$ 处所有正阶导数为零。它又在零点为零，故恒零。证 (9)。

最后在每枚正紧质量集内用变质量 Taylor 展开，
$$
      E_{K,j}\widehat\zeta(k)
       =\sum_{d\ge0}\frac{(k+iM)^d}{d!}
                    E_{K,j}\partial_k^d\widehat\zeta(-iM) .
$$
该级数在任意固定紧 $k$ 段范数收敛，仍取足够大的固定复圆作 Cauchy 估计即可。(9) 允许各项乘所需有界质量权，故得 (6)。右侧以 $k\mapsto-k,\ S\mapsto-S,\ Y\mapsto-Y$ 化到已证情形，实窗的反射和矩的总符号均不影响零条件。

## 边界

本页分离角所需的输入是混合实性的一组反轴接触读数。只要源与两个磁端横向分离，并有一般混合实性，则固定小 $c,\epsilon$ 时三点仍严格两两类空，故这些读数自动为零。反过来，(6) 检验的是给定二磁波的有号角分量，未断言这类波在全部偶空间稠密。单凭同侧实性，本页证明了 (1)–(5)、(7)–(8) 和第一条与 (6) 的等价，尚未证明第一条成立。
