# 单面迹读数的对数矩母函数

采用[白噪声稿](noise.md)的 $Y_s,Z_s,J_h$，本页**不需要** $b_X(s)$ 的正下界。令 $f$ 为固定紧支光滑平面实窗，$n=\lceil\log_2(1/h)\rceil$，$0<h\le 1/2$。则在任一条磁场切线上，
$$
 \boxed{\quad
   L_h=\int f(y)(Y_h(y)-Y_1(y))\,d^2y,\qquad
   \log E e^{\lambda L_h}
      =\tfrac12\lambda^2 J_h\|f\|_2^2
                    +O_{f,M}\big(\sqrt n\log(2+n)\big)
                 \quad(|\lambda|\le M).\quad}                        \tag{1}
$$
误差常数对切线一致。这里 $\lambda$ 不随 $\sqrt{J_h}$ 缩小。若 $J_h\asymp n$，这同时给出速度 $J_h$ 的一维大偏差率函数 $x^2/(2\|f\|_2^2)$，假设 $f\ne0$。

## 单层与删层

对紧支有界确定平面权 $g$，
$$
             \log E\exp\left(\lambda\int g Z_s\right)
                                        \le C\lambda^2\|g\|_2^2
                         \qquad(\lambda\in\mathbb R).                \tag{2}
$$
沿用[白噪声稿 (7)](noise.md)的单层加强式。尺度 $r$ 同色片积分为有界鞅差，上盖平方和至多 $C\|g\|_2^2(s/r)^{4\alpha-2}$。逐项用条件指数估计，再对各尺度和各色按平方根上盖比例用 Hölder，因 $\sum_{r\ge s}(s/r)^{2\alpha-1}<\infty$，得到 (2)。终端投影先在有限取值上计算，最后在上确界中趋零。同一证明给支在半宽 $s$ 面片、中心化、翻号偶、上确界至多 $C/s$ 的局部读数族及其平移。特别可处理非二幂的首尾差。

重复[白噪声稿 (5)、(6)](noise.md)的切分，这里改用
$$
        \ell=n^{-4},\qquad \delta=n^{-6},\qquad m=n^{-7},\qquad
        K=40/(2\alpha-1),\qquad a\asymp n^{-K}.
$$
$n$ 充分大。将尺度 $a$ 以上至一的 $O(\log n)$ 层删去，保留 $h$ 起不足 $a$ 的各二幂层。面上再以片宽 $\ell$、缝宽 $10\delta$ 切分，删去缝内读数。记各片保留和为 $H_i$，$S=\sum_i H_i$，$R=L_h-S$。缝隙总面积至多 $C_f\delta/\ell$。由 (2) 和 Hölder，
$$
 \begin{aligned}
      \log E e^{\lambda H_i}&\le C_f\lambda^2 n^2\ell^2,\\
      \log E e^{\lambda S}&\le C_f\lambda^2 n^2,\qquad
      \log E e^{\lambda R}\le C_f\lambda^2\log^2(2+n).
 \end{aligned}                                                      \tag{3}
$$
在最后一式中，缝部分的次高斯参数至多 $C_f n\sqrt{\delta/\ell}=O_f(1)$。保留同一组层只删去缝时，按二阶界甚至仅有 $O_f(n^{-1/2})$ 的二次范数费用。故由[白噪声稿 (2)、(3)](noise.md)和[面片稿 (2)](patch.md)，
$$
                      E S^2=J_h\|f\|_2^2+O_f(\log(2+n)).             \tag{4}
$$
这里先直接对保留层的完整窗口计算方差，少掉的迹积分至多 $O(\log n)$，再计缝内的二次范数与总二次范数之积。

## 给外部后计算指数

令 $\mathcal E$ 为各片扩大体立方的共同外部资料，如白噪声稿。则各 $H_i$ 条件独立，且一致地
$$
 \begin{aligned}
   \sum_i\|E[H_i\mid\mathcal E]\|_\infty&=o(1),\\
   \left\|\sum_i E[H_i^2\mid\mathcal E]-J_h\|f\|_2^2\right\|_\infty
                                      &\le C_f\log(2+n).
 \end{aligned}                                                      \tag{5}
$$
确实，条件均值合计至多 $C_f a^{2\alpha-1}\delta^{-2\alpha}$；条件二阶矩的近对误差至多 $C_f n(m/\delta)^{2\alpha}=O_f(1)$，远对误差至多 $C_f a^{4\alpha-2}m^{-4\alpha}=o(1)$。其余用条件独立及 (4)。

由 (3) 及片数 $O_f(n^8)$，
$$
          \Pr\{\max_i |H_i|>1/n\}\le C_f e^{-c_f n^4}.
$$
同一指数上盖也适用于 $\sum_i E[(1+H_i^2)\mathbf1_{\{|H_i|>1/n\}}]$，调整常数即可。因而除去概率 $O_f(e^{-c_f' n^4})$ 的坏外部资料后，相应的条件尾和仍为 $O_f(e^{-c_f' n^4})$。在好外部上计算
$$
           \prod_i E[e^{\lambda H_i}
                            \mathbf1_{\{|H_i|\le1/n\}}\mid\mathcal E].
$$
每个因子在一附近。二阶泰勒余项的绝对值之和至多 $C_M n^{-1}\sum_i E[H_i^2\mid\mathcal E]=O_{f,M}(1)$。把一阶、二阶系数的截断恢复只花指数小的误差。取对数再相加时，因各截断二阶矩至多 $n^{-2}$ 且总和为 $O_f(n)$，一阶系数的绝对值总和为 $o(1)$，对数的二次余量总和也有界。故在好外部上该积的对数一致等于
$$
                    \tfrac12\lambda^2 J_h\|f\|_2^2
                                      +O_{f,M}(\log(2+n)).
$$
坏外部或任一片超截断的贡献按 (3) 第二式及 Cauchy 至多 $\exp(C_{f,M} n^2-c_f'' n^4)$。因此
$$
           \log E e^{\lambda S}
               =\tfrac12\lambda^2 J_h\|f\|_2^2
                                      +O_{f,M}(\log(2+n)).          \tag{6}
$$

## 恢复删项

取 $p=1+\log(2+n)/\sqrt n$、$q=p/(p-1)$。上界由
$$
       \log E e^{\lambda L_h}
            \le p^{-1}\log E e^{p\lambda S}
                              +q^{-1}\log E e^{q\lambda R}.
$$
下界则由
$$
       \log E e^{\lambda S/p}
            \le p^{-1}\log E e^{\lambda L_h}
                            +q^{-1}\log E e^{-q\lambda R/p}.
$$
在 (6) 用放大一倍的固定参数区间，对余项用 (3)，再用 $J_h\le C n$，即证 (1)。

## 慢增长的迹积分

记 $d_n=\log(2+n)$。保留参数大小，可将 (1) 中的误差更精确地控制为
$$
          C_{f,M}\big[\lambda^2(d_n\sqrt{J_h}+d_n^2)+n^{-1}\big].
                                                                    \tag{7}
$$
确实，条件均值合计为 $O_f(n^{-2})$。好外部上的二阶余项由 (5) 计为 $O_{f,M}(|\lambda|^3)$，对数展开误差至多 $C_{f,M}(\lambda^2+n^{-2})$，而坏集仍是指数小。故 (6) 中误差可取 $O_{f,M}(\lambda^2 d_n+n^{-1})$。在两次 Hölder 中改取 $p-1=d_n/(\sqrt{J_h}+d_n)$，便得 (7)。

特别地，只要沿给定序列 $J_h/d_n^2\to\infty$，就有以下结论。

* $L_h/\sqrt{J_h}$ 的矩母函数逐个固定实参数趋于方差 $\|f\|_2^2$ 的中心高斯矩母函数。取有限组窗的线性组合也成立。若另有[白噪声稿](noise.md)中全尺度迹下界，指数矩的一致可积性还允许在其 (1) 中以实指数代替特征函数，极限因子相应为 $\exp(\|f\|_2^2/2)$。
* 对 $L_h/J_h$ 的闭集上界可用固定参数的指数估计，在有界区间取有限覆盖，并用任意大固定参数控制两尾。对任意点 $x$，用 $\lambda=x/\|f\|_2^2$ 的正指数改权，取 $f\ne0$。(7) 作用于 $\lambda$ 及其两侧相邻固定参数，给改权后 $L_h/J_h$ 在 $x$ 的任意邻域外概率指数小。还原改权即可给开集下界，速度仍为 $J_h$。

这个指数率描述的是假定分支上的波动，尚未从真实面边际的几何性质得到更小的压强上界。
