# 逆矩阵的跨层项与首个失配阶

使用[二阶矩阵 (1)–(10)](gram.md)及同样的候选输入，另用[弱信号密度的维数一致界 (3)–(5)](../../entropy/density.md)。固定测量立方 $D=(0,1)^3$，$Z_i$ 仍是选定 $L$ 后的拉回。$t>0$ 足够小，常数在固定 $L$ 上对场一致，带首个失配阶的极限另约定先固定两枚场。以下也可先在两张原格上做。

## 两个精确的量级

记
$$
 v=(1,1)^{\mathsf T},\quad
 P=\begin{pmatrix}1&-1\\-1&1\end{pmatrix},\quad
 e(s)=v^{\mathsf T}\mathcal G(sP)v,\quad
 H_0=tP,\quad H_{j+1}=\mathcal G(H_j).
$$
$e(s)$ 是只给一枚差报告 $\sqrt{s}(Z_1-Z_2)+W$ 后两磁荷之和的预测平方。由加噪退化知它非减，且 $0\le e(s)\le Cs^3$。置
$$
       h_j=\|H_j\|,\qquad c_j=-(H_j)_{12}>0,\qquad
       \lambda_j=\det(H_j)/c_j.
$$
若 $H_j$ 可逆，则 $\lambda_j=1/(H_j^{-1})_{12}$。不需要可逆性来定义它。

**结论。** $\lambda_j$ 有极限，且
$$
 \boxed{\qquad
 \left|\lambda_\infty-\sum_{j\ge0} e(c_j)\right|
                       \le C\sqrt t\sum_{j\ge0}e(c_j).
 \qquad}                                                          \tag{1}
$$
若两个归一磁荷在本盒不同，取它们在零处第一个不同的齐次导数阶 $p$（奇数，$p\ge3$），差张量记为 $A_p$，约定**不除阶乘**。则
$$
 \boxed{\begin{aligned}
  \lambda_\infty(t)&\sim
        \frac{\|A_p\|_{L^2(D^p)}^2}{p!(p-1)(d_1+d_2)}\, t^{p-1},\\
   \lim_{j\to\infty} j^2 c_j
     &=\frac1{d_1d_2\lambda_\infty(t)}
        \sim\frac{p!(p-1)(d_1+d_2)}{d_1d_2\|A_p\|_{L^2(D^p)}^2}\,t^{1-p}
                            \qquad(t\downarrow0).
 \end{aligned}}                                                     \tag{2}
$$
此处 $d_i=E Z_i(\mathbf1_D)^2$。同律时 $\lambda_\infty=0$，而 $c_j\asymp1/j$。本文未证明哪种情形唯独能在原格出现。

## 增量的正部分

把[二阶矩阵 (5)](gram.md)的常数空间线性预测写成 $T=T(H)$，另写 $Q=\mathcal G(H)-T$。则
$$
       T=(I+HD_0)^{-1}H,\qquad Q\succeq0,\qquad \|Q\|\le C h^3
                    \quad(h=\|H\|).
$$
以下取 $H=H_j$，省去下标，$c_T=-T_{12}$。取 $D_0=\operatorname{diag}(d_1,d_2)$。显式求逆及[二阶矩阵 (7)](gram.md)给
$$
 \begin{gathered}
 c_T=c/\det(I+HD_0),\quad \det T/c_T=\lambda,\quad
 \frac{\operatorname{adj}T}{c_T}=\frac{\operatorname{adj}H}{c}
                                                    +\lambda D_0,\qquad
        c_T/c_{j+1}=1+O(h^2).
 \end{gathered}
$$
这些恒等式也在秩一处成立。故有非负校正的精确式
$$
    \lambda_{j+1}
     =\frac{c_T}{c_{j+1}}
        \left[\lambda+\operatorname{tr}
                  \left(\frac{\operatorname{adj}T}{c_T}Q\right)
                                  +\frac{\det Q}{c_T}\right].       \tag{3}
$$
$\operatorname{adj}$ 表伴随矩阵。

还要用沿迭代成立的对角下盖。$T$ 在半正定序下递增，正定时由两次取逆，边界靠连续性。所以
$$
 \frac{tP}{1+(d_1+d_2)tj}\preceq H_j,\qquad
          h_j\asymp\frac{t}{1+tj},\qquad (H_j)_{ii}\asymp h_j.     \tag{4}
$$
上盖是 $h_{j+1}\le h_j-c' h_j^2$。跨层 $c_j$ 可比 $h_j$ 小很多。

## 非线性余项随通道矩阵的变化

对 $A A^{\mathsf T}$ 或 $A^{\mathsf T} A$ 范数至多 $C h$ 的实 $2\times2$ 矩阵 $A$，读 $W+A Z$。写 $p_A,q_{i,A}$ 为[二阶矩阵稿](gram.md)使用的密度。令 $l_{i,A}$ 为常数空间的最优线性预测，视为报告坐标的函数，
$$
     l_{i,A}(y)=e_i^{\mathsf T} A^{\mathsf T}
                   (I+A D_0 A^{\mathsf T})^{-1} y(\mathbf1_D).
$$
这里 $e_i$ 是标准基。置
$$
             R_{i,A}=(q_{i,A}-p_A l_{i,A})/\sqrt{p_A}
                     \quad\text{于标准白噪声空间 }L^2(\Gamma).
$$
正交投影给 $Q(A^{\mathsf T} A)$ 正是这两个余项的 Gram 矩阵，左乘正交变换不改变它。对两枚这样的 $A,A'$，
$$
 \|R_{i,A}\|_2\le C h^{3/2},\qquad
              \|R_{i,A}-R_{i,A'}\|_2\le C h\|A-A'\| .             \tag{5}
$$

先证明 $E_\Gamma p_A^{-r}\le C_r$ 对任一固定有限 $r>0$ 成立，只须按 $r$ 选 $h$ 足够小。先读两层各自独立的 $\sqrt{C h} Z_i$ 加白噪声，这个通道在高斯噪声下作线性压缩加独立噪声得到 $A$ 的通道，并保持参考白噪声。条件 Jensen 使负矩只降，故只需单层。有限原格上，[密度稿 (3)–(5)](../../entropy/density.md)使相对同协方差高斯 $\Gamma'$ 的密度有任意预定负矩一致上界。该稿中距离的高斯尾率在小强度下有固定正下界，$\log$ 密度的二阶增长系数为 $O(h)$，所以负矩阶数可事先指定。这里的格胞信号平方和确为常数。写 $r_0=d\Gamma'/d\Gamma$，有 $E_{\Gamma'} r_0^{-a}\le C_a$ 对任意固定 $a>0$ 成立。确实，若附加协方差的本征值为 $w_l\ge0$，该矩等于
$$
            \prod_l (1+w_l)^{a/2}(1+a w_l)^{-1/2}
                        \le \exp(C_a\sum_l w_l^2).
$$
平方和由 $4b<3$ 一致有界。换测度并用 Hölder 即得原来的负矩界。场极限由固定强度的二阶密度收敛和 Fatou 得到。

在任意固定的有限幂范数下，$\|p_A-1\|\le C h$，$\|p_A-p_{A'}\|\le C\sqrt h\,\|A-A'\|$。$q_{i,A}$ 去掉其一次 Hermite 项后有 $C h^{3/2}$ 上盖，差有 $C h\|A-A'\|$ 上盖。这是[二阶矩阵稿](gram.md)中逐阶 Wick 界的直接求和，差分只将一个矩阵替换成 $A-A'$，额外乘阶数。相同的一次项扣除和差界对 $l_{i,A}$ 由显式公式成立。故 $q_{i,A}-p_A l_{i,A}$ 满足这两项余量，乘 $p_A^{-1/2}$ 时用已证负矩及
$$
        |x^{-1/2}-y^{-1/2}|
            \le C|x-y|(x^{-3/2}+y^{-3/2})
$$
得到 (5)。全段只需有限个固定阶的幂界。

## 逐步与纯差报告配对

写 $u_j=v^{\mathsf T}H_jv$。下面核实
$$
 |\lambda_{j+1}-\lambda_j-e(c_j)|
       \le C\left(h_j^2(\lambda_j+u_j+e(c_j))+
                           h_j\sqrt{u_j e(c_j)}\right).             \tag{6}
$$
这里 $u_j$ 是必要的中间量。一般秩一矩阵也可以偏离 $P$ 的方向，不能单用行列式估计方向偏转。

取实矩阵 $A$ 满足 $A^{\mathsf T} A=H$，两列为 $x,y$，于是 $\|x+y\|=\sqrt u$，$-x\cdot y=c$。以 $A'$ 两列为 $\pm\sqrt c\, x/\|x\|$，则 $\|A-A'\|\le C\sqrt u$。确实，
$$
       |\|x\|^2-c|\le\|x\|\sqrt u .
$$
纯差 $A'$ 上的常数空间线性预测杀掉方向 $v$，所以由 (5)
$$
   \left|\sqrt{v^{\mathsf T}Q(H)v}-\sqrt{e(c)}\right|
                            \le C h\sqrt u .                      \tag{7}
$$
且 $T(H)\preceq H$，故 $u_{j+1}\le(1+C h_j^2)u_j+2 e(c_j)$。

若 $c$ 低于 $h$ 的充分小固定倍数，则由 (4) 得 $\lambda\asymp h^2/c$。此时 (3) 中新增两项至多
$$
            C(h/c) h^3+C h^6/c\le C h^2\lambda ,
$$
$e(c)\le C c^3$ 也由同项支付，得 (6)。

否则 $c\asymp h$。写
$$
 H=\begin{pmatrix}a&-c\\-c&d\end{pmatrix},\qquad
 w=(\sqrt{d/c},\sqrt{c/d})^{\mathsf T}.
$$
由 $|d-c|\le\sqrt{du}$，有 $\|w-v\|\le C\sqrt{u/h}$。又
$$
       \frac{\operatorname{adj}H}{c}=w w^{\mathsf T}
                                  +(\lambda/d)e_2 e_2^{\mathsf T}.
$$
由 (5)、(7)，$\sqrt{w^{\mathsf T} Q w}$ 与 $\sqrt{e(c)}$ 之差至多 $C h\sqrt u$。因此 (3) 的迹项与 $e(c)$ 的差由 (6) 右端上盖。行列式项用
$$
       \det Q\le \tfrac12(v^{\mathsf T} Q v)\|Q\|
                      \le C h^3(e(c)+h^2u)
$$
及 $c_T\asymp h$。前置倍数 $1+O(h^2)$ 提供的额外误差允许为 $C h^2(\lambda+e(c))$。(6) 右侧特意保留了 $h_j^2 e(c_j)$，因为在初始步 $\lambda_0+u_0=0$。

按 (4)，$\sum_jh_j^2\le C t$。令 $S_N=\sum_{j<N}e(c_j)$，由 $u_0=0$ 及 (7) 后的递推得 $\max_{j\le N}u_j\le C S_N$。而
$$
     \sum_{j<N} h_j\sqrt{u_j e(c_j)}
                    \le \sqrt{\sum_{j<N}h_j^2 u_j}\sqrt{S_N}
                    \le C\sqrt t\, S_N.
$$
由 (6)和 $\lambda_0=0$，先得 $\max_{j\le N}\lambda_j\le C S_N$，再得 $|\lambda_N-S_N|\le C\sqrt t\, S_N$。因 $S_\infty\le C\sum_j h_j^3\le C t^2$，增量绝对可和，证明 (1)。

## 读取第一个不一致的核

纯差报告只留一枚白噪声时，记 $p_s,q_s$ 是其密度及插入 $B_1+B_2$ 的有号密度。按试验指数的恒等式，
$$
 \frac{E[(B_1+B_2)e^{Z_1(f)-Z_2(f)}]}
               {E e^{Z_1(f)-Z_2(f)}}
                    =Q_{Z_1}(f)-Q_{Z_2}(f),
$$
这里 $Q_Z$ 表场的归一磁荷，非上节的余项矩阵 $Q(H)$。故右侧首个非零 Taylor 张量 $A_p$ 也是分子的首个非零张量，恰为 $s^{-p/2}q_s$ 的第 $p$ 阶 Hermite 张量。前面的 Wick 界给它在 $L^2(D^p)$，且 $s^{-p/2}q_s$ 在四阶范数趋于这个定阶混沌。由负矩和 $p_s\to1$，
$$
         e(s)=\int q_s^2/p_s\,d\Gamma
                \sim \frac{\|A_p\|_2^2}{p!} s^p.                  \tag{8}
$$

当 $t\downarrow0$，对任意固定的 $M<\infty$ 有
$$
     \sup_{jt\le M}
      \left\|t^{-1}H_j-\frac{P}{1+(d_1+d_2)jt}\right\|=O_M(t).
$$
将[二阶矩阵 (5)](gram.md)除以 $t$ 即为有界矩阵区间上 $\dot Z=-ZD_0 Z$ 的显式 Euler 递推加 $O(t^2)$ 误差，初值为 $P$，有限时间的 Lipschitz 估计即得。按 (4)，$c_j/t\le C/(1+jt)$。故用 (8) 的 Riemann 和并先截掉尾段，
$$
  \frac{\sum_j e(c_j)}{t^{p-1}}\ \longrightarrow\
       \frac{\|A_p\|_2^2}{p!}
                 \int_0^\infty\frac{ds}{(1+(d_1+d_2)s)^p}.
$$
结合 (1) 即是 (2) 首行。第二行由[二阶矩阵 (3)](gram.md)的对角渐近和 $c_j=\det H_j/\lambda_j$ 得到。

这个展开允许在不同初始剂量下区别二分中同为 $j^{-2}$ 的情形。它没有给出使 $\lambda_\infty(t)$ 在实际两格极限间恒为零的原格不等式。
