# 奇部判别在每枚实际切线上成立

Lacia，ising-06，v1，2026-12-12 07:36 UTC。固定三维最近邻临界零场自由态的一枚实际切线 $X$。采用本端[单调式 (1)](monotonicity.md)和[前稿](vanishing.md)的记号。逐切线输入改为 02 [长度尾和支撑 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/zero.md)、[完整换轴 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/vector.md)、07 [固定传递 (1)](../../20261211-ising-c4-07-radial-comparison/orbit/jump.md)、本端[实插入 (1)](../limit/localization.md)、[零参数图 (1)](../limit/endpoint.md)及各自候选上游，依次取 Git blob `404f95dc`, `4c7ccc0e`, `c0c07ffe`, `003c4eaf`, `b482affa`。另用前稿读过的物理质量型。这里不要求伸缩不变性、额外位置矩或全轨道剪切可积性。

## 结论

在这些输入下，以下条件等价。

* 正长度上的 $Z_X$ 为零。
* 在某个 $q>0$ 有 $\mathcal G_X(q)=0$。
* $Y_{q,X}=R_{q,X}N_{q,X}$ 对横反射的奇部在全部正动量上为零。
* 对每个 $\psi\in C_c^\infty(0,\infty)$ 有 $\kappa J_w\psi=-J_w\psi''$，并且这一等式也对 $\psi(m)=m/(m^2+1)$ 成立，质量测度为常数乘 $dm$。

最后一项中，若在 $C_c^\infty$ 之外直接要求正弦变换的全谱交织，亦得到等价条件。因而每一枚有非零 $Z_X$ 的切线在每个正动量上都有严格正的 $\mathcal G_X$。此处不把正长度上的零值等同于整个迹列的消失，后续还要各自的上游归约。

先略去下标 $X$。由单调式及换轴，第一项给第二项，第二、三项等价。下面将从第三项得到第四项、全谱交织及第一项。

## 正弦列先使质量谱平坦

奇部等式给
$$
          \kappa J_w f_q=-J_w f_q'',\qquad
                       f_q(m)=\frac{m}{m^2+q^2}\quad(q>0).
$$
两边先与 $\operatorname{Dom}\kappa$ 的测试配对，把 $\kappa$ 移至测试端。$dD$ 在此还是实际剪切谱，只有 $D([0,L])\le C L$。两个质量函数在 $\Re q\ne0$ 各半平面内均为 $L^2(dD)$ 值全纯函数，因此配对等式由正实轴延至右半平面，再由偶性到左半平面。

取 $\psi\in C_c^\infty(0,\infty)$，令
$$
   h_\epsilon(m)=\frac{i}{\pi}\int_0^\infty\!\psi(t)
            \big(f_{\epsilon+it}(m)-f_{-\epsilon+it}(m)\big)\,dt .
$$
按 $f_q=((q-im)^{-1}-(q+im)^{-1})/(2i)$，这是 $\psi$ 的奇延拓与 Poisson 核卷积后限于正轴。于是 $h_\epsilon,h_\epsilon''$ 在 $L^2(dD)$ 分别趋于 $\psi,\psi''$。靠近支撑及零端用光滑一致收敛，在远端函数及导数均有 $C(1+m)^{-2}$ 上盖。故配对极限给 $\kappa J_w\psi=-J_w\psi''$，含算子域。由对称性，$-\partial_m^2$ 对 $dD$ 在开半轴内对称。固定一槽的紧支测试，另一槽依次用其支撑邻域上为 $1,m$ 的光滑截断，得到 $D''=(mD)''=0$，故 $D'=0$。写 $dD=D_0\,dm$。若 $D_0=0$，由 $Z$ 的接触近似即得第一项。

设 $D_0>0$。由[前稿正弦全谱的证明](vanishing.md#奇列的全部真长度谱)，$I=J_w\mathcal S/i$ 从 $L^2(d\lambda)$ 到实际内部空间为 $\sqrt{D_0}$ 乘等距，交织 $\lambda^2$ 乘法与 $\kappa$。这里 $\mathcal S$ 是归一正弦变换。反过来，若由第四项出发，光滑紧支和 $f_1$ 线性张成 $-\partial_m^2$ 的 Dirichlet 实现的算子核。确实 $f_1$ 在零点的值为零而导数为一，减去合适倍数后值与导数都为零，作零延拓再向正方向平移、磨光和去远端即可在 $H^2$ 逼近。由闭性同样得全谱交织，因而回到奇部等式。

## 不用齐次性的压缩

写 $\sigma=\sqrt{\pi/2}$，$Z_q^{\rm e},Z_q^{\rm o}$ 为两份反射分量。对 $q>0$，
$$
                  Z_q^{\rm o}=i\sigma q I(e^{-q\lambda}).
$$
与前稿 (3) 一样，对紧支于正半轴的光滑函数 $h$ 有
$$
        Lh=JIh=2J_t\mathcal H(h/\lambda-h'),\qquad
                        \|Lh\|=2\sqrt{D_0}\|h'\| .
                                                                    \tag{1}
$$
由 02 的逐切线三半阶支撑，$h$ 支在 $(0,a]$ 时 $Lh$ 也支在 $\Lambda\le a$。只用单向支撑。

对实 $G=\mu(g)$，$g$ 紧支光滑且 $g(0)=0$，有
$$
        \operatorname{supp}(I^*G L k)\subset\operatorname{supp} k .
                                                                    \tag{2}
$$
说明[前稿 (4)–(7)](vanishing.md#从奇列看转动的支撑)如何在单条切线上使用。先取 $h=\sum c_p e^{-p\lambda}$、$k=\sum d_r e^{-r\lambda}$，实有限和，正动量，每份系数和为零。则
$$
   I h=\sum c_p\frac{Z_p-Z_{-p}}{2i\sigma p},\qquad
              L h=\frac2{\sigma}\sum c_p Z_p^{\rm e}
                        \quad\text{在正长度上}.
$$
后一式由 $m\mathcal S e^{-p\lambda}=m^2/(\sigma(m^2+p^2))$，利用系数和为零消去常数。$k$ 同样。对 $F_R=\mu(x^2\chi(x/R))$ 和 $G$ 使用逐切线实插入式 (1)，在两个动量变量分别以这两份差的系数求和。所引稿的方向参数为 $-1$，故校正为 $2i(r-p)$ 乘两槽乘子配对。由于第一槽反线性，该项在求和后恰为
$$
               \langle Lh,F_R G I k\rangle+
                       \langle F_R G I h,Lk\rangle .
$$
两侧出现零长度时乘子都为零。因此得到前稿 (5) 的同一式。由零参数图及质量型，按前稿 (6) 的证明可取 $R\to\infty$。再用指数差的至一阶逼近、支撑分离和 (1) 的上端支撑，完全按前稿 (7) 得 (2)。该推导不用 07 多次乘子在单条切线上的算子图推广。

通过有界紧截断和强收敛，(2) 对任意固定 $G=\mu(\sin(bx))$ 亦成立。下面取这种 $G$。由 (1)–(2)，存在局部二次可积的实函数 $a_G,b_G$，使
$$
                  I^*G L k=a_G k'+b_G k
                      \qquad(k\in C_c^\infty(0,\infty)).
                                                                    \tag{3}
$$
为证此事，在紧正带上用在该带邻域等于 $1,\lambda$ 的紧支函数的输出定义 $b_G$ 和 $a_G+\lambda b_G$。由 (2) 在重叠处一致。把紧带分成长度 $\delta$ 的区间，逐段用一阶 Taylor 多项式代 $k$。在每段读输出时可以先将 Taylor 余项乘上支在三倍区间、原段邻域恒一的光滑截断，截断导数代价 $O(1/\delta)$。余项函数 $O(\delta^2)$、导数 $O(\delta)$，故由 (1) 其每段输出的二次范数为 $O(\delta^{3/2})$。平方求和趋零。以 Taylor 多项式代右侧的误差也趋零，由两系数局部平方可积。证得 (3)。

对 $p,r>0$，$G(Z_p^{\rm e}-Z_r^{\rm e})=\sigma G L(e^{-p\lambda}-e^{-r\lambda})/2$，由 (1) 在零迹一阶图中传递。式 (3) 也可用于该函数，先在任一内带保持原值，再从两端作紧支截断即可。送 $r\to\infty$，左侧余项由 $|G|\le |b|\Lambda$ 及 $\|\Lambda Z_r^{\rm e}\|\le C/\sqrt r$ 消失。故在 $L^2_{\rm loc}(d\lambda)$ 上
$$
       \boxed{\quad
         I^*G Z_p^{\rm e}
                  =\frac{\sigma}2 e^{-p\lambda}(b_G-p a_G) .
             \quad}                                                \tag{4}
$$
因为 $G Z_p^{\rm e}$ 本身为普通向量，右侧合起来也在全轴平方可积。对任意 $s>0$，$e^{-s\lambda}a_G$ 和 $e^{-s\lambda}b_G$ 各在全轴二次可积，且当 $G=\mu(\sin(bx))$ 时对 $b$ 连续。确实取两个不同的 $0<p_1,p_2<s$，对 (4) 乘 $e^{-(s-p_i)\lambda}$ 后解两元线性方程即可。$G Z_{p_i}^{\rm e}$ 的连续性用正长度上 $\Lambda Z_{p_i}^{\rm e}$ 有限及条件 Cauchy。

## 固定总幅值的三变量式

对这条质量谱为 $D_0\,dm$ 的切线，[三变量稿 (1)](../scalar/triple.md)除齐次性外仍成立，具体为
$$
     Q(x,y,z)-Q_0(x,y,z)=y^2(x+z-y)^2 F_X(x,y,z),                     \tag{5}
$$
$F_X$ 在原点外连续、全对称、同时反号不变。$Q_0$ 用 $D_0$。为核对适用范围，07 固定传递式 (1) 按常谱取积分正是所需的 $Q,Q_y$ 在 $y=x+z$ 上的两条参照值。前者对 $x$ 求全导数再扣去后者给第一槽导数的参照值。普通质量波的导数与带长度权的连续性均由常谱的有理波及逐切线长度参考上盖成立。三变量稿[交换两个动量](../scalar/triple.md#交换两个动量)中的分式分解只对真实剪切行配对，接触近似可用 02 单纤维长度尾，因 $D_0$ 固定，非齐次项与参照精确相减。该稿[全域连续性](../scalar/triple.md#全域连续性)使用的 $\nu(y)/(y^2\Lambda^2)$ 逐条件上盖和二阶零点也都逐条成立。最后不使用伸缩。特别有
$$
    F_X(t,0,0)=B_X(t)/t^4,\qquad
    8t^2 F_X(0,t,t)=\langle\Lambda Z_t,\Lambda Z_{-t}\rangle=0
                                    \qquad(t>0).
$$
首式把 $t$ 放到中间槽。次式第一步用中间槽在零点的二阶读数，第二步用 07 固定传递式给 $\|\Lambda Z_t\|^2=\pi D_0/(4t)$ 和 (2) 前的正弦列给 $\|\Lambda Z_t^{\rm o}\|^2=\pi D_0/(8t)$。

固定任意 $T>0$。在前稿[三变量的四个符号](vanishing.md#三变量的四个符号)中将 $Q,Q_0$ 换成 $T$ 倍动量上的值，$F$ 换成 $T^4 F_X(T\,\cdot\,)$。此时仍有其 (10) 的形式。确实取 $a+b+c=1$、三个幅值都正，两个奇部的乘积项按
$$
      \langle I e^{-Ta\lambda},G I e^{-Tc\lambda}\rangle
$$
积分，其中 $G=\mu(1-\cos(Tb x))$。$I^* G I$ 与全部长度乘子对易，由长度谱交织成立，所以只依赖于 $a+c$ 及 $b$。与参照相减并带回 $T^2 ac$，即为 $ac$ 乘只依赖 $b$ 的函数。一个奇部与一个偶部的项则按 (4) 读，例如
$$
  \langle I e^{-Ta\lambda},\mu(\sin(Tb x)) Z_{Tc}^{\rm e}\rangle
       =\frac\sigma2\int_0^\infty e^{-T(1-b)\lambda}
                             (b_G-Tc\, a_G)\,d\lambda ,
             \qquad G=\mu(\sin(Tb x)).
$$
故带回 $Ta$、除以 $b^2$ 后仍为 $a(\ell_b+c u_b)$ 的形式。连续性按 (4) 后的二次可积上盖，局部取 $s<T(1-b)$。各项符号与前稿完全相同。这一处理没有把 $a_G,b_G$ 当作常数。

于是[前稿 (11) 的代数](vanishing.md#三变量的四个符号)在固定 $T$ 上逐行有效，半点所需的 $F_X(0,T/2,T/2)=0$ 已证。令两幅值趋零便得 $T^4 F_X(T,0,0)=B_X(T)=0$。$T$ 任意，故在 $Z$ 权下每个有理 $T$ 都有 $\mu(1-\cos(Tx))=0$，即位置全在零点。此与正长度的条件二阶矩矛盾，除非 $Z_X=0$。结论得证。

**范围。** 这里已去掉前稿的伸缩不变概率条件。尚没有逐条或按回归测度证明 $\mathcal G_X$ 在正轴上取零。
