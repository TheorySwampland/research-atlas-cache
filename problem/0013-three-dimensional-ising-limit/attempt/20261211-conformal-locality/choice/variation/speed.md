# 有限个原格磁矩的两种倍率差控制全部阶的速度

用[原格幂精度稿](../drift/rate.md)和[整体变形的单射性](injective.md)。本页**不假定实际切线具有尺度律**。固定一对非负非零的光滑紧支分离窗 $u_0,v_0$。令 $t=\log R$，
$$
 \begin{aligned}
   A_R(f)&=R^{-3}\sum_i f(i/R)\sigma_i,\qquad
       D(R)=E[A_R(u_0)A_R(v_0)],\\
   F_{\mathbf f}(t)&=D(R)^{-n/2}E\prod_{i=1}^n A_R(f_i).
 \end{aligned}
$$
$\mathbf f$ 为任意一组两两分离的光滑紧支窗。所有偶数阶均可用，奇数阶恒为零。下文的测试可限于各窗非负。

**结论。** 存在有限组 $\mathcal P$、常数 $q,\rho>0$ 和 $t_0$。只在每个二幂尺度比较两种倍率，写 $t_j=j\log 2$，
$$
           d_j=\max_{\mathbf h\in\mathcal P,\ k\in\{2,3\}}
             |F_{\mathbf h}(t_j+\log k)-F_{\mathbf h}(t_j)| .
$$
则对每个 $\mathbf f$，有
$$
 \boxed{\quad |F'_{\mathbf f}(t)|\le C_{\mathbf f}
         \left[e^{-qt}+\sup_{j:\,t_j\ge t_0}
                          e^{-\rho|t-t_j|}d_j\right]\quad(t\ge t_0).\quad} \tag{1}
$$
因此 $d_j\to0$ 足以使所有切线各自尺度协变。若 $\sum_j d_j<\infty$ 则 Comparator C 成立。有限表未显式选出，尚无原格可和估计。这里的绝对和仅为充分条件。

## 原格峰与全部固定倍率

沿用[迹窗 (7)](../drift/window.md)的 $a(t)=b(e^t)$，参数取[幂精度版本](../drift/rate.md)。有 $\lambda,c_*>0$，对任意固定分离磁矩，
$$
    |F'_{\mathbf f}(t)|\le C_{\mathbf f}\left[e^{-\lambda t}
                   +\sup_{|w|\le t/2}e^{-c_*|w|}a(t+w)\right].      \tag{2}
$$
$c_*$ 可统一，如[速度稿](../drift/flow.md)所述，权重来自奇磁投影的统一余量与远端偶混合。对一组固定窗的一切紧倍率也统一。固定辅助数 $0<q_0<\lambda/4$。设有 $s_i\to\infty$ 满足
$$
 \begin{aligned}
          a_i=a(s_i)&\ge e^{-q_0 s_i},\\
          a(s_i+w)&\le (1+o(1))e^{\rho_i|w|}a_i,\qquad
                         s_i+w\ge t_0,\quad \rho_i\downarrow0 .     \tag{3}
 \end{aligned}
$$
若对应磁切线 $X$ 有尺度律，则按[峰列构造](../drift/peak.md)和[双向径向谱](../drift/spectrum.md)，取子列得到一个非零 $v\in M_X$。这里无需该空间一维。事实上 (3) 对任意固定倍率给 (1) 型峰列界，原格误差除以 $a_i$ 仍消失，正如[幂精度稿](../drift/rate.md)。极限插入有精确的双向三阶上盖，因此能量恰三，无需三附近统一谱隙。

在这样的列上，每个紧区间的 $w$ 都满足
$$
                  F'_{\mathbf f}(s_i+w)/a_i\longrightarrow L_v(\mathbf f)
                        \qquad\text{一致于 }w .                    \tag{4}
$$
右边与 $w$ 无关。说明这个取极限的过程。在 $s_i$ 单位上，用倍率 $l=e^w$ 同时放大 $\mathbf f$ 和参考窗，$f^{(l)}(x)=l^{-3} f(x/l)$。于是左边分子的微分精确等于在 $s_i$ 对这两组放大窗作归一微分，参考窗取放大后的版本。在两组磁腿附近按[两磁系数稿 (3)–(4)](../drift/coefficient.md)去掉半径 $l\tau$ 的邻域，在远端以半径 $lN$ 截断。对 $n$ 枚磁标分别扣掉同一单腿系数，参考双窗的 $n/2$ 次幂恰好抵消。其余磁腿各有分离固定小盒，条件均值一致有界，故[逐环微分 (1)–(2)](../drift/isolation.md)给出相同的误差
$$
               C_{\mathbf f}\big(\tau^{\zeta/2}+N^{-\alpha}\big)
$$
于除 $a_i$ 后的上极限。此处 $\rho_i$ 最终小于 $\min(\alpha,\zeta/2)$，$\zeta$ 为奇投影余量。固定截断后，用峰列分离配对并把标记换成固定小磁窗，再送窗宽到零。每次只换一标，其余投影在分离小盒的读数有一致界。该步骤的平移差估计和格误差仍为[两磁系数稿](../drift/coefficient.md)的相同估计，常数允许依赖磁阶。因所有窗固定分离，在 $l$ 随 $i$ 收敛到任意正常数时也成立。

明确写出截断后的极限。以 $C_{\mathbf f}=E\prod X(f_i)$ 记轴距一单位的磁矩，$C_0=EX(u_0)X(v_0)$，并以 $B_v^{\tau,N}(\mathbf f)$ 表[整体积分 (1)](injective.md)在磁坐标积分内，插入变量另乘
$$
                  \chi(z/N)-\sum_j\chi((z-x_j)/\tau),
$$
$\chi$ 是[倍率微分稿](../drift/coefficient.md)的同一截断。则
$$
 L_v(\mathbf f)= C_0^{-n/2}
      \lim_{\tau\to0,\ N\to\infty}
         \left[B_v^{\tau,N}(\mathbf f)
                       -\frac{n C_{\mathbf f}}{2 C_0}
                                      B_v^{\tau,N}(u_0,v_0)\right]. \tag{5}
$$
这是对分子及分母作商微分。倍率 $l$ 的版本把所有窗和两个截断半径同时放大。$O_v$ 的维数三抵消 $d^3z$，磁腿给 $l^{-n\Delta}$，恰与分母相消。这证明固定截断极限不含 $l$。前面的尾部误差可任意小，因此 (4) 成立。

至少一个 $\mathbf f$ 使 (5) 非零。若 $c_X(v)\ne0$，取 $\mathbf f=(u_0^{(2)},v_0^{(2)})$，由[二点倍率速度 (2)](../drift/coefficient.md)得到 $2^{-2\Delta}8\pi\log2\,c_X(v)$。若 $c_X(v)=0$，(5) 只剩 $C_0^{-n/2}B_v(\mathbf f)$，用[单射性 (2)](injective.md)。可用非负分离窗，并取自固定的可数稠密表，因各个分离紧几何内 (5) 连续。

## 选取有限多组

按次序穷尽可数稠密表，包含上述二点倍率窗。声称存在固定 $\rho\in(0,c_*)$、固定有限初段 $\mathcal P$ 及 $c>0$，使一切充分大的 $s$ 在
$$
       a(s)\ge e^{-q_0s},\qquad
       a(s+w)\le(1+\rho)e^{\rho |w|}a(s)\quad(s+w\ge t_0)           \tag{6}
$$
时，其左邻二幂时刻 $t_j\le s<t_{j+1}$ 都有 $d_j\ge c\,a(s)$。

反设不成立。取 $\rho_i\downarrow0$、表长趋无穷、$c_i\downarrow0$，得到 (3) 且每个固定表项在对应 $t_{j(i)}$ 的两种倍率差都是 $o(a_i)$。$a_i$ 有界，所以未经除法的差趋零。取 $s_i-t_{j(i)}$ 和两时刻的磁律同时收敛的子列。极限在左邻时刻对二倍、三倍的归一伸缩均不变。因分离磁矩决定律，两个倍率生成稠密乘法群，磁场伸缩连续，故该极限对所有倍率不变。正的归一化比由连续乘法性给出纯幂。于是 $s_i$ 时刻的轴距一切线也有同一尺度律。这是本页取得尺度前提的地方。

现在可用 (4)。在 $[t_{j(i)},t_{j(i)}+\log 2]$ 积分，除以 $a_i$ 后的极限为 $(\log2)L_v(\mathbf f)$，对每个固定表项都为零。与 (5) 的非零性矛盾。即得 (6) 的结论。

## 离开峰的位置

令 $0<q<\min(q_0,\rho)$，
$$
       H(t)=\sup_{s\ge t_0}e^{-\rho |s-t|}\max(a(s),e^{-qs}).
$$
若 $H(t)>2 e^{-qt}$，选一近似极大点 $s$ 使 $e^{-\rho|s-t|}a(s)\ge H(t)/(1+\rho)$，可预先取 $\rho<1/2$。该点满足 (6)，因为 $a(s)>e^{-qs}$，且 $H(s)\le e^{\rho|s-t|}H(t)$。当 $t\to\infty$ 时这些 $s$ 一致趋于无穷，故用对应 $d_j$ 上盖 $a(s)$。于是
$$
             H(t)\le C e^{-qt}+C\sup_{t_j\ge t_0}
                                      e^{-\rho|t_j-t|} d_j .
$$
结合 (2) 即得 (1)。若 $d_j\to0$，每一固定分离磁矩导数趋零，故任一切线对全部固定倍率的归一伸缩不变。若 $d_j$ 可和，(1) 的右端在半轴可积，全部分离磁矩收敛，再用[原格探针论证](../drift/probe.md)恢复固定题面探针单位下的全律唯一性。
