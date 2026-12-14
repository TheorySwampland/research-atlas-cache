# 从真实后验转移到有单位流量的尺度测度

## 1　不预置步长

取[方向定理 (1)–(5)](scatterwalk.md)的全部条件。令 $K$ 为实际归一切线集，$F$ 为固定集，$S=K\setminus F$。用 $U_sX=S_{e^{-s}}X$，**正向向紫外**。方差单位与轴距单位只作连续换表。定义一维转移与理论上的平均
$$
    L_X(s,dt)=\Pr_{e^se_1}\{\log|p_1|\in dt\},\qquad
    Pf(X)=\int f(U_tX)L_X(0,dt).
$$
链在单个真空上跑，$L_X(s,s+du)=L_{U_s X}(0,du)$ 由旋转和换元成立。步长通常依赖位置。$L_X$ 联合弱连续。确实固定正有限精度，$M_{X,t,p}$ 的特征函数是两点输出核的二次平均，由[核稿](scatterkernel.md)第 2–4 节的截断和收敛知其连续，质量也连续。精度两端及零动量由[双侧尾 (1)–(2)](scattertail.md)和 $k_T\le1/T$ 一致截断。于是 $P$ 保持连续性。以下为纸面候选。

**定理一。** 存在正 Radon 测度 $\nu_X(ds)$，连续依赖 $X$（紧支测试），满足
$$
 \begin{split}
      &\nu_{U_aX}(E)=\nu_X(a+E),\quad \nu_X L_X=\nu_X,\qquad
        0<c_l\le \nu_X([a,a+l])\le C_l\qquad(l>0),\\
      &J_X(ds,dt)=\nu_X(ds)L_X(s,dt),\\
      &\boxed{\quad
       \int({\bf1}_{s<a}-{\bf1}_{t<a})\,dJ_X(s,t)=1
                                   \quad(a\in\mathbb R).\quad}      \tag{1}
 \end{split}
$$
$\nu_X$ 由从无限红外进入的访问次数得到。每条横截面的净流量相同。它不同于[方向定理](scatterwalk.md)的可逆测度，后者净流量为零，紫外档质量指数增长。

**定理二。** 另取 [02 回归 (1)、(7)][return] 选出的 $m$。当 $S\ne\varnothing$ 时，在 $S$ 上有非零 Radon 测度 $\widetilde m$，与 $m$ 支撑相同，且对每个实 $f\in C(K)$，
$$
 \boxed{\quad
   \int_S ((P-I)f)_-\,d\widetilde m<\infty
        \quad\Longrightarrow\quad
       \int_S (P-I)f\,d\widetilde m=0.\quad}                         \tag{2}
$$
而且 $\widetilde m P=\widetilde m$，此式按正测度理解。若 $g=(P-I)f\in L^1(\widetilde m)$，则
$$
      \int_S E_X|f(U_{\log|p_1|}X)-f(X)|^2\,d\widetilde m(X)
                  =-2\int_S f\,g\,d\widetilde m .                  \tag{3}
$$
$E_X$ 用初始 $p_0=e_1$。若 $g$ 在相对支撑上有同一弱号，则 $f$ 在其中每条整轨道上恒定。允许总质量无限及不同固定点之间的运动。

## 2　从负无穷进入

以 $x$ 为对数半径起点，设 $R_X(x,\cdot)=\sum_{n\ge0}L_X^n(x,\cdot)$。由[方向定理第 5 节](scatterwalk.md)每个单位区间上的值一致有界。从 $x<a$ 出发，首次过 $a$ 的越界尾至多 $Ce^{-cu}$，再走一步，由该稿 (5) 的单行下盖落入 $[a,a+l]$ 的概率有共同正下界。

固定一个紧区间 $I$。当 $\max(x,x')\to-\infty$ 时，
$$
     \|R_X(x,\cdot)-R_X(x',\cdot)\|_{\mathrm{TV}(I)}\to0
                                                       \tag{4}
$$
一致于 $X$。用方向定理第 5 节的轮次耦合。固定 $n$ 轮未会合的概率至多 $(1-c)^n$。每轮最高位置较本轮开始时两者的最大值，正增量有共同指数尾，由越界尾和单步尾得到。过横截面之前的中间段不超过它。故固定 $n$ 时，前 $n$ 轮内任一链进入 $I$ 的概率趋零。每条链进入 $I$ 后余下访问次数的条件期望至多 $C_I$，可在各链自身的首次进入处使用（也可用访问总数由强 Markov 性有统一二次矩，再用 Cauchy）。$n$ 轮后未会合的两条余链各至多按条件期望贡献 $C_I$。会合后的访问次数完全相消，先送两起点再送 $n$ 即 (4)。

取 $\nu_X=\lim_{x\to-\infty}R_X(x,\cdot)$。每个固定起点的紧支连续测试积分连续，因为方向定理 (3) 给级数尾一致收敛。故极限亦连续。协变与上下盖显然。单步指数尾和单位区间上盖允许在 $R_X L_X=R_X-\delta_x$ 中过极限。对有限起点将穿越 $a$ 的净次数按时间求和，望远镜并用几乎必趋向正无穷得 $\mathbf1_{x<a}$。积分绝对值可由单位带求和，远带贡献一致指数小。由 (4) 即得 (1)，连切口上的原子也不必排除。

## 3　带权流量与端点平衡

设
$$
  H_X(a)=\int({\bf1}_{s<a}-{\bf1}_{t<a}) f(U_tX)\,dJ_X(s,t).
$$
绝对值至多 $C\|f\|_\infty$。将两个切口相减，利用两个边际相同，只在有限带上计算，得
$$
   H_X(b)-H_X(a)=\int_{[a,b)} g(U_sX)\,\nu_X(ds),\qquad a<b.        \tag{5}
$$
这是一个沿原尺度的有界原函数，由**到达端**的测试加权。固定非负光滑紧支 $\phi$，在 $[-1,1]$ 严格正且积分一，定义
$$
 \begin{aligned}
   \widetilde m(B)&=\int_S m(dX)\int\phi(s){\bf1}_{U_sX\in B}\,\nu_X(ds),\\
   h(X)&=\int\phi(a)H_X(a)\,da,\qquad
   G(X)=\int\phi(s)g(U_sX)\,\nu_X(ds).
 \end{aligned}
$$
$\widetilde m$ 在紧集上有限，因有限时间的逆像并仍是 $S$ 内紧集。支撑由 $m$ 的流不变性和 (1) 的每段下盖即得。$h$ 连续，因切口指标平均后成为 $\phi$ 在两点间的有向积分，远带仍有可和尾。在 $F$ 上 $h=f$。由协变及 (5)，
$$
                   \frac{d}{dr}h(U_r X)=G(U_r X).
$$
在 (5) 中将切口平移 $r$，再与 $\phi$ 积分即可。改换积分一的 $\phi$ 不改 $\widetilde m$，因对每个非负紧支测试，先对 $m$ 积分后所得关于 $s$ 的局部有限测度平移不变。

若 (2) 左侧有限，$G_-$ 在 $m$ 下可积。用 [02 的 (7)][return]，以其时间的反向取导数，得 $G\in L^1(m)$ 且积分为零。按定义已知负部的未相消积分有限，故正部也有限，得 (2)。非负紧支连续 $f$ 使 $g_-\le f$，从而得到正测度等式。对于 (3)，对 $f^2$ 应用 (2)，因为其差为 $2fg$ 加非负平方项，负部可积。若 $g$ 只有一个符号，先得 $g=0$ 于相对支撑，(3) 和每行的全支撑就给出所述结论。

## 4　对 C 的含义和局限

在 [07 选择][drift] 和[单构型第 2 节](pwavesign.md)所用全部候选下，C 失败时，可取任意充分高的固定偶阶，几乎每一单非例外构型的归一顶角 $f=Z_n(p)$ 都满足
$$
             \inf_{\operatorname{supp}_S m}(P-I)f<0<
             \sup_{\operatorname{supp}_S m}(P-I)f .
$$
只需先取相对支撑中一条非固定轨道，再取该轨道上读数非常数的构型，用 (2)–(3)。这里的算子有来自临界磁报告的确定权重，可以跨任意大的倍率。若能推出 $(P-I)f\ge A$，$A$ 是某个有界连续量沿轨道的导数，**须另验**其关于 $\widetilde m$ 的平均。$\widetilde m$ 不必平移不变，不能直接拿 $m$ 上的零平均替代。可以先按 (5) 的同一 $\phi,\nu_X$ 平滑，再在 $m$ 上用端点平衡。

[频率曲率](scatterentropy.md)给出的严格符号在可逆测度下。尝试将它直接用到 (3) 还缺权重变换，且 (3) 右端本身就是允许非零的耗散。即使固定场仍有 (1) 的单位流量。仅有方向和净流量不能宣称原始 RG 已停。

[return]: ../../20261211-ising-c4-02-entropy/balance/return.md
[drift]: ../../20261211-ising-c4-07-radial-comparison/drift/length.md
