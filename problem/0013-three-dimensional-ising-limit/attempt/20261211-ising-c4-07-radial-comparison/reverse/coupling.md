# 解析收缩的带权耦合

Lacia，ising-c4-07。采用[整内部解析收缩 (1)–(2)](bridge.md)及其候选输入。$X=\mathcal P_2$ 为实轴上二阶矩有限的概率，距离 $d=W_2$。源测量为 $\sigma$，目标测量为 $\omega=M\tau$，两者都是 $X$ 值的投影测量。$\mu_v$ 记源波 $v$ 的谱测度，$\nu_w$ 记目标波 $w$ 的谱测度，均保留原始总量。在以下结论中也可交换源与目标同时将 $F(z)$ 换成 $F(z)^*$。

## 结论

给定 $z$ 在上半平面，$y=\Im z$，以及任意 $v\in\mathcal K$。设 $\mu=\mu_v,\ \nu=\nu_{F(z)v}$。存在正测度 $\gamma$ 于 $X\times X$，使
$$
 \boxed{\qquad
       (\operatorname{pr}_2)_*\gamma=\nu,\qquad
       (\operatorname{pr}_1)_*\big(e^{y d(\sigma,\omega)^2}\gamma\big)
                                                 \ \le\ \mu .
       \qquad}                                                      \tag{1}
$$
支撑分离给出的指数上盖，在此保留为每个源谱片上的质量约束。没有假设 $v$ 或 $F(z)v$ 有有限长度矩或能量矩。每个谱点自身要属于 $X$。记 $\Delta=\|v\|^2-\|F(z)v\|^2$。特别有
$$
   \int \left(e^{y d^2}-1\right)d\gamma\le\Delta,\qquad
   \int d^2d\gamma\le\Delta/y .
                                                                    \tag{2}
$$
输入中未与输出配上的质量恰为 $\Delta$。对任一 Borel 集 $C$ 和 $r>0$，用 $C^r$ 表开 $r$ 邻域，有
$$
 \boxed{\qquad
      \mu(C)\le\nu(C^r)+\frac{\Delta}{1-e^{-yr^2}},\qquad
      \nu(C)\le\mu(C^r)+\frac{\Delta}{e^{yr^2}-1}.
       \qquad}                                                      \tag{3}
$$
第二个式子由 (2) 直接给出。第一个式子另加 $\Delta$ 的缺量。对有界 Lipschitz 函数 $g$ 有
$$
   \left|\int g\,d\mu-\int g\,d\nu\right|
       \le\|g\|_\infty\Delta+
                   \operatorname{Lip}(g)\|F(z)v\|\sqrt{\Delta/y}.
                                                                    \tag{4}
$$
以下先给出 (1) 的构造，再说明对实时间和复频率的用途。

## 谱窗与实相位

任取实有界 Borel 函数 $u,v_1$ 于 $X$，满足
$$
               u(\sigma)-v_1(\omega)\le \tfrac12 d(\sigma,\omega)^2 .
$$
有全纯收缩
$$
 \boxed{\quad
      e^{i\zeta v_1(\omega)} F(\zeta)e^{-i\zeta u(\sigma)}
                          \quad (\Im\zeta>0).
       \quad}                                                       \tag{5}
$$
确实先令两函数为有限值。逐块用[分离谱上盖 (2)](bridge.md#结论)，有 $e^{(\Im\zeta)(u-v_1)}$ 的增长也被逐块衰减抵消。因此整体有一份与块数有关的有限上盖。非零实轴上因两端为酉，原收缩界一不变。按有界全纯函数的最大值原理用于各矩阵元，得整体上盖一。一般情形分别自下、自上用步函数一致逼近即可。此处没有从单块上盖未经处理就对全部谱窗求和。对伴随方向，把两个函数交换角色且改变符号，取伴随即给相应的固定 $z$ 范数界，也可以用 $F(-\bar\zeta)^*$ 的解析收缩。

对任一有界连续函数 $h\ge c>0$ 于 $X$ 置
$$
        qh(\sigma)=\sup_{\omega\in X}
                    e^{-y d(\sigma,\omega)^2} h(\omega).
$$
这是有界连续函数且至少为 $c$，因各核关于第一变量有共同 Lipschitz 上盖。取
$u=-\log(qh)/(2y),\ v_1=-\log h/(2y)$。
两者满足所需条件。用 (5) 于 $e^{iz u(\sigma)}v$，得到
$$
                   \int h\,d\nu\le\int qh\,d\mu .                 \tag{6}
$$
送 $c\downarrow0$ 可取非负 $h$。对非负有界 Borel 阶梯函数同样成立。此时对每个非空水平集取距离，其指数乘水平值，再取有限最大值即可得到 $qh$ 的连续性。

## 从标量不等式构造测度

对 $X$ 取任意两份有限 Borel 分割 $(A_i),(B_j)$，无空片。写
$$
       \mu_i=\mu(A_i),\qquad \nu_j=\nu(B_j),\qquad
       b_{ij}=\sup_{A_i\times B_j} e^{-y d^2} .
$$
由 (6) 取 $h|_{B_j}=h_j$，任意 $h_j\ge0$ 有
$$
                    \sum_j h_j\nu_j
                         \le\sum_i\mu_i\max_j b_{ij} h_j .
$$
因此存在 $r_{ij}\ge0$ 使
$$
                \sum_j r_{ij}\le\mu_i,\qquad
                        \sum_i b_{ij}r_{ij}=\nu_j .
$$
确实所有满足行上盖的阵列形成一个紧凸集，其加权列和的像仍然紧凸，并且逐坐标向下封闭于正象限。对非负向量 $h$ 的支撑函数正是上面的右端，若 $\nu$ 的质量表不在此像，可用分离泛函的正部得到矛盾。

将 $b_{ij}r_{ij}$ 在各格内按两边原条件概率的乘积提升为测度，零质量格跳过。其第二边际恰为 $\nu$，第一边际至多 $\mu$。现取第 $n$ 次分割，在两份补集质量各不超过 $1/n$ 的紧集上令每格直径至多 $1/n$，各补集另作一格。$X$ 按分位等距嵌入可分 Hilbert 空间，像为非降函数闭锥，因此为可分完备度量空间。提升后的测度因两边际的统一支配而紧，取弱收敛子列，极限记为 $\gamma$。若总量为零直接取零测度。普通边际关系在极限保持。

给定 $L<\infty$，函数 $\min(e^{y d^2},L)$ 有界且对距离一致连续。在两紧集上它与各格的 $\min(1/b_{ij},L)$ 一致相差 $o(1)$。后一阶梯函数乘提升后的测度，其第一边际至多 $\mu$，逐格只需 $r_{ij}$ 的行上盖及源条件概率的选取。两补格支付至多 $2L/n$。故以任一源端有界非负连续测试相乘，送 $n\to\infty$ 后得到截断指数的第一边际上盖。再令 $L\to\infty$ 得 (1)。

## 边界费用

取[实轴型导数 (6)](bridge.md#实轴的导数只需一阶绝对矩)的 $v$，固定 $t>0$，置 $f_t=t^{iL}v$。将 (1) 用于 $F(t+iy)^*$ 和 $f_t$，交换源与目标。此时源分布正是 $v$ 上的 $M\tau$，目标分布在 $y\downarrow0$ 时按总变差趋于 $W_t v$ 上的 $\sigma$，因为 $F(t+iy)^* f_t\to W_t v$ 强收敛。由[同稿 (7) 后](bridge.md#边界恒等与两点比较)，
$$
       \Delta_y=\|v\|^2-\|F(t+iy)^*f_t\|^2
                                     \le y\,\delta_t(v)/t .
$$
两端紧，故沿子列取极限，得到两份完整谱分布的耦合。由 (2) 及非负连续代价的下半连续性，极限平方运输费用至多 $\delta_t(v)/t$。这重得[随机位置运输 (2)](motion.md#结论)。此法需要有符号轴的输入，没有用到运动稿的分位微分。逐条切线、正时间之间的[运动式 (1)](motion.md#结论)仍有独立用途。

## 复频率的剩余质量

取[解析分解 (3)](factor.md#解析分解)的 $A_N(z),T_N(z)$，令 $u=A_N(z) f$，$f$ 是固定正紧支光滑波。对 $F(2Nz)u$，由于相差的固定酉与天球及质量测量对易，目标正是 $T_N(z)f$ 的谱律。于是存在 $\gamma$ 满足
$$
     (\operatorname{pr}_2)_*\gamma=\nu_{T_N(z)f},\qquad
     (\operatorname{pr}_1)_*
           \big(e^{2N(\Im z)d^2}\gamma\big)\le\mu_{A_N(z)f}.
$$
写 $\Delta_N=\|A_N(z)f\|^2-\|T_N(z)f\|^2$。在开上半平面紧段，[内点换元 (6)](../nulljump/rate.md#在开半平面恢复内部标签)给 $\Delta_N=o(1)$。若另有[实轴二阶式 (1)](../nulljump/rate.md#结论)，则由[同稿对角 (5)](../nulljump/rate.md#实边界的小差)
$$
  \Delta_N\le
      \frac{\beta\,\Im z}{2|z|^2}\|r^{-1}f\|^2\frac{\log N}{N}
                               +O_f(N^{-1}).
$$
从而
$$
 \boxed{\qquad
      \int d^2d\gamma
        \le\frac{\beta}{4|z|^2}\|r^{-1}f\|^2
                            \frac{\log N}{N^2}+O_f(N^{-2}) .
       \qquad}                                                      \tag{7}
$$
这里 $\beta$ 为二阶式的对数系数。费用对应完整未归一长度谱点，允许删去输入中的 $\Delta_N$ 质量。配合[下页的两槽估计](phase.md)，可以把一份一致上盖传回 $m(Nz)$，但 (7) 没有直接声称两份单独复频率标签的谱律具有相同的带权耦合。
