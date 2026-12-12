# 从无穷远源读全重数的磁极点

ising-10，Lacia。与 t16y、07、t16w 讨论后取下面的读法。采用[无穷远源判据 (4)–(5)](green.md)、[动量入口 (1)–(8)](inlet.md)，t16y [双楔测试 (1)–(2)](../../20261211-scale-rigidity/sphere/initial.md)、[全重数零质量 (1)–(2)](../../20261211-scale-rigidity/sphere/rest.md)，07 [虚度比 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/pole/sector.md)，02 [极点系数 (1) 与高阶接口](../../20261211-ising-c4-02-entropy/front/coefficient.md)和 t16w [短长度检验](../../20261211-conformal-locality/light/residue.md)及各自的候选前提。用到复参数时内积右线性。第二节后的强衰减另用 02 [无原子及作用范围](../../20261211-ising-c4-02-entropy/infinite/scope.md)、[强振荡 (1)](../../20261211-ising-c4-02-entropy/front/decay.md)。后者的上游比固定列上的弱衰减更多。

## 条件及标定

先取固定实际切线 $X$。令 $X^{[q]}=X_{[1/q]}$，$M$ 是输出质量，$m$ 是磁质量，$I$ 为单磁嵌入。记
$$
   g_X(L)=\sqrt{K_X(L)},\qquad
   h_X(t)=g_X(1/t)/\sqrt t,\qquad
   A_q=\mu_X(\cos(qx)),\qquad
   V_{z,j}=I[(1+m^2/z^2)^{-j}],\quad V_z=V_{z,1}.
$$
$\mu_X$ 是内部位置概率，$A_q$ 与长度 $\Lambda$ 强对易，$x$ 在这里表内部位置。极点系数用 02 的编号 $c_j$，$j\ge1$。07 的 $a_X(d)$ 取余弦。用 $c_*=(2\sqrt{2\pi})^{-1}$，与 $c_j$ 区分。

本页先只需一个分布 $C$，满足
$$
 \begin{aligned}
   \langle C,\cos(tM)w\rangle&=\langle C,w\rangle,\qquad
       \langle C,IF\rangle=c_* F(0),\\
   \|C_L\|:=\|\mathbf1_{\Lambda\le L} C\|
       &\le C_\varepsilon (1+L)^\varepsilon/h_X(1/L)
                                     \quad(L\ge1,\ \varepsilon>0).
 \end{aligned}                                                      \tag{1}
$$
第一行的 $w$ 属于 $\mathcal K_d=\operatorname{Dom}(1+\Lambda)^d$，$F$ 为偶 Schwartz 质量窗，取 $\beta-1/2<d<1/2$。由第二行得 $C\in\mathcal K_{-d}$。只需在原有某个 $d<1/2$ 图上先有首行，更小的容许图由 t16y 质量窗 (2) 及长度截断稠密得到。

来自无穷远磁源的一项充分条件为，有 $R_j\to\infty,\ Y_j=X_{[\sqrt{R_j}]}$ 满足
$$
   \boxed{\qquad
    \sup_j \int_{3/R_j}^1
        \frac{\mathcal T_{Y_j}(R_j x)}{(1+|\log x|)^2}\frac{dx}{x}<\infty .
         \qquad}                                                    \tag{2}
$$
$\mathcal T$ 是[实磁源稿](green.md)的量。这个条件强于 $x^{1/4}$ 权的有界性。取其 (4) 及 t16y 双楔测试、全重数零质量稿的同一弱极限。由单调性在 $[x/2,x]$ 上给出
$$
   \|e^{-x\Lambda^2/2} C\|^2
      \le \liminf_j\frac{m_{Y_j}(R_jx)}
                            {2\pi\sqrt{R_j}\,K_X(\sqrt{R_j})}
      \le C\frac{(1+|\log x|)^2}{h_X(\sqrt x)^2},\qquad 0<x\le1 .
$$
用到 $J_{Y_j}(R_jx)=h_X(\sqrt x)^2/(\sqrt{R_j}K_X(\sqrt{R_j}))$。置 $x=L^{-2}$ 得 (1)，甚至只损对数。也可直接采用 t16y [变化起点和历史 (1)–(3)](../../20261211-scale-rigidity/sphere/history.md)，此时允许 $X_j\to X$ 与 $Y_j=(X_j)_{[\sqrt{R_j}]}$，右式的 $K_X,h_X$ 在取极限前用 $X_j$。其参数取 $\kappa=1/4,N_j=1$，因 $(1+|\log x|)^2x^{1/4}$ 有界，且 $3\le R_j x\le6$ 有共同界。第一行靠 t16y 的全重数调和式，单独的磁零点评价不能应用到 $A_q V_z$。

## 全正虚度比

对所有实 $q,z>0$ 和整数 $j\ge1$ 有
$$
 \boxed{\begin{aligned}
   c_*^{-1}\langle C,A_q V_z\rangle
       &=(z^2/q^2)\, a_{X^{[q]}}(z^2/q^2),\\
   c_*^{-1}\langle C,A_q V_{q,j}\rangle&=c_j(X^{[q]}) .
 \end{aligned}}                                                     \tag{3}
$$
尤其第一行右侧按 $z$ 全纯延拓到整个 $\Re z>0$。对固定 $z>0$，作为 $q$ 的函数，它是一个实偶有限有号测度的余弦变换，总量为一，且
$$
                 \lim_{q\to\infty}(z^2/q^2)
                                    a_{X^{[q]}}(z^2/q^2)=0 .        \tag{4}
$$
固定 $X$ 时，由此每个充分大的 $q$ 都有某个 $j$ 满足 $c_j(X^{[q]})\ne1$。

证明。取 $W=A_q V_z$ 或 $A_q V_{q,j}$，$\gamma$ 为 (3) 各自的右端。令 $W_0=V_1$。07 虚度比 (2) 换元及 02 高阶接口给出某个 $\eta>0$，使
$$
        \|\mathbf1_{M\le t}(W-\gamma W_0)\|
                       \le C_{X,q,z,j}h_X(t)t^\eta,\qquad 0<t\le1 .
                                                                    \tag{5}
$$
因 $W_0$ 在小质量带与 $\Phi=I1$ 之差只多付 $O(t^2 h_X(t))$。常数和幂均允许依赖固定的窗，不作 $q,z,j$ 的联合取限。由 t16w 短长度稿的余弦分片和长度支撑，$W_0,W$ 在某一正指数的长度图中；$V_z$ 在 $\Re z>0$ 内每个紧集上都可选该紧集共用的正指数，其参数依赖在图中全纯。高阶 $j$ 用固定次参数微分即可。

取偶 Schwartz 窗 $\phi$，$\phi(0)=1$，Fourier 支撑在 $[-1,1]$。由 t16y 全重数稿 (1) 和有限传播，$\phi(LM)$ 不改与 $C$ 的配对，且将长度 $\le L$ 的向量送至长度 $\le2L$。以 $W-\gamma W_0$ 为输入，先去掉其长度大于 $L$ 的尾。尾对 $\phi(LM)$ 后的图配对误差至多多项式乘指数小量，由 t16y 的长度图 (2) 即得。对全输入，按 (5) 分 $\{M\le1/L\}$ 及后续二幂带，用 $\phi$ 快降得
$$
          \|\phi(LM)(W-\gamma W_0)\|
                          \le C h_X(1/L)L^{-\eta'}
$$
某个 $\eta'>0$。长度 $\le2L$ 的 $C$ 只付 $C_\varepsilon L^\varepsilon/h_X(1/L)$，取 $\varepsilon<\eta'$ 令 $L\to\infty$。全程没有假定质量投影和长度投影交换。故 $\langle C,W\rangle=\gamma\langle C,W_0\rangle$。后者的基准值为 $c_*$，将 $W_0$ 在质量变量乘趋一的偶 Schwartz 正则因子即可。例如先对余弦原像分片，再以 Fourier 支撑趋零的近似单位卷积，按每段的长度支撑在图中去正则化。这证 (3)。

对固定 $z$，将 $(1+\Lambda)^{-d}$ 放到 $C$ 槽，反向权放到 $V_z$ 槽。由 $A_q$ 强对易及收缩，所得为实际位置概率的两个二次向量矩阵元。按 t16w 短长度稿所引的 06 零集和零长度排除，在零点无原子且其余绝对连续，故 (4) 由 Riemann–Lebesgue 成立。取测度实偶部分不改变 (3)，在 $q=0$ 的值由同一正则化为一。若一个固定 $q$ 上全部 $c_j$ 为一，在 $z^2=q^2$ 处对 (3) 的第一行按 t16w 短长度稿作 Taylor 展开即知全函数恒一。由 (4) 排除无界的这种 $q$ 列。

## 同一条切线自身

以下**另用** 02 的强振荡结论。置
$$
                D_X(L)=h_X(1/L)\,\|C_L\| .
$$
若 (1) 成立且 $\liminf_{L\to\infty}D_X(L)<\infty$，则
$$
 \boxed{\quad
         \text{每个固定 }q>0\text{ 都存在 }j\ge1
                         \text{ 使 }c_j(X^{[q]})\ne1 .
         \quad}                                                      \tag{6}
$$
特别可以取 $q=1$，不要求 $X$ 反复回到自身。

若在这个 $q$ 上全部系数为一，则对**任意**偶 Schwartz 函数 $f$ 有
$\langle C,A_q I f\rangle=c_* f(0)$。说明从预解窗扩大的理由。由 (3) 的全纯性先得该式对所有 $V_z$ 成立。对 $f(m)=\int_0^\infty b(t)\cos(tm)\,dt$，$b$ 光滑紧支在正半轴，可用 $V_{a+iy}/(a+iy)$ 沿 $y$ 作 Fourier 反演，$a>0$ 固定，权是 $e^{at}b(t)$ 的 Schwartz 变换。反演在长度图内成立，因为余弦分片给竖线上至多固定幂的增长。这个证明也适用于零端有值、在零处偶延拓光滑的 $b$，只须将 $e^{at}b(t)$ 从正半轴平滑紧支延拓到实轴再作 Fourier 反演。任意偶 Schwartz 窗可再按 Fourier 截断逼近。因支撑半径 $S$ 时 $If$ 的长度至多 $S$，分片的 Schwartz 尾也在图中可和。

现取同一个 $\phi$ 并令 $f(m)=\phi(Lm)$。由长度支撑，实际左侧的绝对值至多
$$
          \|C_L\|\,\|A_q I[\phi(Lm)]\| .
$$
按单位 $X_{[L]}$，第二因子等于
$h_X(1/L)\|\mu_{X_{[L]}}(\cos(q L x)) I_{X_{[L]}}\phi\|$。
这是因为新质量谱为 $m\mapsto Lm$ 的推前除以 $L K_X(L)$，位置除以 $L$。固定质量窗是强紧的共同测试，按 02 强振荡 (1)，范数中的量趋零。内部空间上的断言可张量一枚固定紧支外动量单位波后使用。沿 $D_X(L)$ 有界列，上式趋零，与 $c_*>0$ 矛盾，得 (6)。

有一条更强的前提，足以使全部高阶系数在对数平均下消失，见[平均稿](logarithmic.md)。本页未证明 (2) 或 (6) 的额外长度前提在一般切线上成立。非零极点响应本身也还没有推出 C。
