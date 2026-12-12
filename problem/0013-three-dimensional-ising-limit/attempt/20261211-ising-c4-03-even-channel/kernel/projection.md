# 线性最优估计的两条跳尾和精确的临界项

沿用[无尺度后验稿](jump.md)的候选输入与记号，另用 ising-c4-06 的[强度积分界][primitive]。本页处理读全空间真报告 $Y=W+\sqrt t X$ 的最优线性估计。$H$ 只定义在局部读数上。以下通过逐次扩大截断定义它在平方误差上的值，不假设 $H$ 在全场的二次空间上连续。

## 结论

设 $f_t$ 为 Wiener 滤波核，$q_t$ 为相应的组合核，
$$
 \widehat f_t(k)=\frac{t s(k)}{1+t s(k)},\qquad
 q_t=2 f_t-f_t*f_t=\partial_t(t f_t).                            \tag{1}
$$
这是 $X$ 对 $Y/\sqrt t$ 的线性最小均方估计所用的乘子，直接用两场的交叉谱 $s$ 和报告谱 $s+t^{-1}$ 相除即可。对单点按估计本身的均方极限理解。取光滑径向截断 $0\le\chi\le1$，在单位球恒一，支在二倍球。记 $f_{t,R}(v)=\chi(v/R) f_t(v)$，
$$
 L_{t,R}(x)=t^{-1/2}Y(f_{t,R}(x-\cdot)),\qquad
 e_{\rm lin}(t)
 =\lim_{R\to\infty}\lim_{L\to\infty}
 H\int_Q [M_{D_L}(x)-L_{t,R}(x)]^2 dx .
$$
这里 $Q$ 体积一，$k(t)=D_t(0)$ 为[后验均值平方][primitive]的单位体积响应。则
$$
 \boxed{\quad e_{\rm lin}(t)= k(t)-\int h(v)q_t(v)\,dv .\quad}     \tag{2}
$$
右端绝对收敛，$|e_{\rm lin}(t)|\le C A/t$。对 $0<t_1<t_2$，任选 $a_i$ 满足 $t_i T(a_i)=1$，有
$$
 \boxed{\quad
 \int_{t_1}^{t_2} e_{\rm lin}(t)\,dt
   =-\int_{a_2}^{a_1}4\pi r^2\mathcal J(r)h(r)\,dr+O(A).
 \quad}                                                            \tag{3}
$$
右端取有向积分，误差常数与两个强度无关。结合[跳核积分 (3)](jump.md)，在 $a_2<a_1\le1$ 时也可以把 $h$ 换成固定强度的 $V_u-V_u(0)$，只改变有界误差。因此无尺度律时，要求线性估计具有[错配稿 (2)][mismatch]一样的带号原函数上盖，恰等价于要求 $h$ 的跳核积分在所有环带上一致有界。

若 $K(v)=|v|^{p-3}$，$s(k)=\kappa_p |k|^{-p}$ 且 $H$ 恰为三次，则 $h(v)=c_H |v|^p$，$k(t)=0$。在 $\widehat f(k)=\int e^{-ik\cdot x}f(x)dx$ 的约定下，设 $I_p=\int(1-\cos k_1)|k|^{-3-p}\,dk$，有
$$
 \boxed{\quad e_{\rm lin}(t)=-\frac{4\pi c_H}{p I_p\kappa_p\,t} .\quad}  \tag{4}
$$
只要 $c_H\ne0$，该错配积分就对强度区间的对数长度线性增长。即使在普通二次范数下能用别的先验逼近最优线性估计，还必须控制这项外响应的尾部。

## 滤波核的两个尺度

由[逆核稿的 Stieltjes 表示][walk]，$f_t=\delta_0-(1/t)\mathcal F^{-1}[(s+1/t)^{-1}]$，在穿孔空间正且为径向的 Yukawa 核混合。作为整个空间的测度，$f_t$ 是总质量一的概率密度。确实 $s/(s+1/t)$ 对 $|k|^2$ 是 Stieltjes 函数，也可直接从逆核表示将每一项 $u/(u+\xi)$ 写成 $1-\xi/(u+\xi)$ 得到。逆谱在零点取零，在无穷趋向 $t$，故无局部二阶项，表示测度总质量 $t$，没有剩余原子。由[逆核稿 (1)、(7)][walk]或先在单位半径紧性比较再换单位，
$$
 f_t(v)\asymp \frac{t T(r)}{r^3(1+t T(r))^2},
 \qquad |v|=r>0,\qquad
 |\nabla^2 f_t(v)|\le C r^{-2} f_t(v).                             \tag{5}
$$
后式用正混合中 $r/2$ 的核控制导数再用前式，梯度也有同样的一阶估计。二点滑动幂满足 $p_->3/2$，故 $f_t\in L^2$，$f_t*f_t$ 有界。滤波对 $X$ 的部分也有二阶矩，核近处用 $K$ 局部可积和 $f_t\in L^2$，远处用 $K$ 有界和 $f_t\in L^1$。

在 $tT(r)\ge1$ 时，
$$
 \int f_t(u)\min(1,|u|^2/r^2)\,du\le \frac C{t T(r)},\qquad
 |q_t(v)|\le\frac{C}{t^2 r^3 T(r)^2}.                            \tag{6}
$$
第一项按壳用 $f_t(u)\le C/(t|u|^3 T(|u|))$，在零处求和用 $p_+<2$。第二项将卷积分成 $|u|<r/3$、$|v-u|<r/3$ 和余部。前两项各自在一条腿上用二阶 Taylor 余项，径向性消去一阶，少掉的质量由第一项控制。合计等于 $2f_t(v)$ 加 $O(f_t(v)/(tT(r)))$。余部用其中一条腿的上确界及另一条腿在 $r/3$ 外的总质量得同样误差。并且 $tT(r)<1$ 时仍有粗界 $|q_t(v)|\le C f_t(v)$，因卷积至少有一条腿在 $r/2$ 外，$f_t$ 径向非增，$f_t(r/2)\lesssim f_t(r)$。故
$$
               \int T(|v|)|q_t(v)|\,dv\le C/t .                    \tag{7}
$$
在自然半径 $a$ 满足 $tT(a)=1$ 时，$r\le a$ 可用 $T(r)\le C/t$ 与 $2f_t+f_t*f_t$ 的总质量，在 $r\ge a$ 用 (6) 的尾界，固定倍数模糊区可取粗界。利用同一换单位及完整壳局部化，$|k(t)|\le C A/t$，即[强度积分稿 (5)][primitive]取自然单位后单位强度的上盖。

## 截断里抵消的两条尾

固定 $R$ 时按[线性估计稿][linear]的条件化，先给定大盒内报告，保留距 $Q$ 很远的外代表。用[完整壳估计][input]去掉外代表与磁腿的条件协方差，积分私有噪声。$L_{t,R}$ 的交叉项为 $\int h f_{t,R}$，平方项为 $\int h(f_{t,R}*f_{t,R})$。用 $f_{t,R}$ 的局部二次逼近传递即可。此处无须截断质量等于一。

写 $q_{t,R}=2 f_{t,R}-f_{t,R}*f_{t,R}$，$\delta_R=f_t-f_{t,R}$。当 $tT(R)$ 足够大，
$$
           \int T(|v|)|q_{t,R}-q_t|(v)\,dv
                             \le \frac C{t^2 T(R)}.                 \tag{8}
$$
对 $|v|>4R$ 直接用 (6)，因为 $q_{t,R}$ 已经消失。对 $|v|\le4R$，
$$
 q_{t,R}-q_t=-2(\delta_R-f_t*\delta_R)-\delta_R*\delta_R .
$$
由 (5)，$\|\delta_R\|_1\le C/(tT(R))$，$\|\delta_R\|_\infty+R^2\|\nabla^2\delta_R\|_\infty\le C/(tR^3T(R))$。用 $f_t$ 偶及 (6) 第一项估计对称差，得右边逐点绝对值至多 $C/(t^2R^3 T(R)^2)$。这一区域体积 $O(R^3)$ 且 $T(|v|)\le C T(R)$，即为 (8)。由 $|h|\le CA T$ 得 (2)。单独的 $\int h f_{t,R}$ 与 $\int h(f_{t,R}*f_{t,R})$ 不必有极限。

## 原函数

由 Fourier 乘子恒等式得 (1) 最后一式，按分布求导即可，(6)–(7) 又允许在任意正紧强度区间积分后配 $h$。故所求原函数中的第二项精确为 $\int h(t_2 f_{t_2}-t_1 f_{t_1})$。在穿孔空间上，
$$
 \lim_{u\to\infty} u f_u=\mathcal J,\qquad
 |\mathcal J(v)-t f_t(v)|\le \frac{C}{t r^3 T(r)^2}
                                  \quad (tT(r)\ge1).              \tag{9}
$$
第一式的分布极限因 $u\widehat f_u=u-(s+1/u)^{-1}$，减项被 $1/s$ 的多项式上盖控制。在与零分开的紧区上再由 (6) 对 $u$ 从 $t$ 积到无穷，一致收敛及第二式同时成立。因此
$$
 \int T(|v|)\,
      |t f_t(v)-{\bf1}_{|v|>a}\mathcal J(v)|\,dv \le C .
$$
小半径直接用 $T(r)\le C/t$，大半径用 (9) 的二幂求和，过渡带用 (1) 的跳核估计和 (5)。对两端相减并应用[强度积分界 (1)][primitive]，得到 (3)。

最后在齐次情形，用 $|v|^p=I_p^{-1}\int(1-\cos(k\cdot v))|k|^{-3-p}\,dk$。由 (7) 可以交换两积分，且 $\int q_t=1$、$1-\widehat q_t=(1+ts)^{-2}$，故
$$
       \int h q_t=\frac{4\pi c_H}{I_p}
           \int_0^\infty\frac{\rho^{p-1}}{(\rho^p+t\kappa_p)^2}\,d\rho
                 =\frac{4\pi c_H}{p I_p t\kappa_p}.
$$
由 $k(t)=0$ 得 (4)。

## 缺口

这里没有给 (3) 左边独立于强度比的上界。直接令高斯先验代替实际 Ising 先验会在远处引入 (5) 的跳尾，不能引用任意幂后验屏蔽。即使有这种上界，变号的非齐次 $h$ 和二点检测不到的 $H$ 仍要单独处理。

[primitive]: ../../20261211-c4-06-exterior-response/information/primitive.md
[linear]: ../../20261211-c4-06-exterior-response/information/linear.md
[mismatch]: ../../20261211-c4-06-exterior-response/information/mismatch.md
[input]: ../../20261211-c4-06-exterior-response/information/input.md
[walk]: ../../20261211-tangent-uniqueness/rigidity/walk.md
