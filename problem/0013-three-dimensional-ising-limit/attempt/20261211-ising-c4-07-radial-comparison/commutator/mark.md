# 远尾中保留原子质量标记

本端 ising-c4-07，Lacia。采用[比值稿 (1)–(4)](slope.md)及[多次取样 (1)–(7)](../wave/multiple.md)的候选条件。仍用伸缩不变概率，写 $E=\mathbb R^\times$。本页沿用多次稿的 $B_g$，与比值稿中 $B_g$ 反号。

## 标记极限

取多次稿的一条共同子列 $v\to+\infty$，记 $\eta_v=v^2\rho|_E$、$\mathbb E_v$ 为 $Z_v$ 的平方权，$\Pi$ 为非零正 Radon 测度 $\eta$ 的极限控制测度。单次的余量写成 $d=\beta_1-\int\eta\,d\Pi$。令 $W(\rho,x)=\rho(\{x\})$。则在位置 $x$ 的离零紧段上，有带标记的弱收敛
$$
 \boxed{\begin{aligned}
  \lim_v\mathbb E_v\!\int h(x)\,\psi(v^2W)\,\eta_v(dx)
    &=\int\!\!\int h(x)\psi(\eta(\{x\}))\,\eta(dx)d\Pi
                           +\psi(0)\,d(h)
 \end{aligned}}                                                       \tag{1}
$$
其中 $h\in C_c(E)$，$\psi$ 为 $[0,\infty)$ 上至多多项式增长的连续函数。对数平均的共同子列同样成立。特别每个整数 $n\ge2$ 的全对角都可精确读取，不会有严格异点合并产生的额外质量。具体地，$\mu^{[n]}(dx)$ 表同一谱点上 $\rho(\{x\})^{n-1}\rho(dx)$，则
$$
  v^{2n+1}\langle Z_1,\mu^{[n]}(v\,dx)Z_1\rangle
       \longrightarrow \int\!\sum_{a\in E:\,\eta(\{a\})>0}
                              \eta(\{a\})^n\delta_a(dx)d\Pi .         \tag{2}
$$
此处仍按原来的共同子列或对数平均。$n=2$ 可以不取子列，见比值稿。

## 同点与近点

固定紧集 $K\Subset E$。由二次测度的模糊收敛和[比值稿 (2)](slope.md)，
$$
 \lim_{\delta\downarrow0}\limsup_v\mathbb E_v
       \iint_{K^2}\mathbf1_{0<|x-y|\le\delta}\eta_v(dx)\eta_v(dy)=0 .
                                                                    \tag{3}
$$
确实可先从二次测度减掉其整个对角限制，余下正测度趋于 $\beta_2$ 的非对角部分。对紧闭的 $\{|x-y|\le\delta\}\cap K^2$ 取上极限，再令 $\delta$ 下降。这里二次对角的精确收敛很关键。

在 $K^n$ 取光滑近对角窗，要求 $|x_i-x_1|\le\delta$，并在全对角为一。其与精确全对角指示函数之差受 $n-1$ 份 (3) 的指示函数和控制，另有 $n-2$ 槽自由积分。在 $\eta_v(K)\le L$ 时多付 $L^{n-2}$。其余误差用 $\mathbb E_v\eta_v(K)^{n+1}/L$ 一致控制。先取 $v$ 极限，再去 $\delta$，最后增大 $L$。在极限端用支配收敛及 $\beta_n=\int\eta^{\otimes n}d\Pi$，得到 (2)。可以把 $K$ 取成比 $h$ 支撑稍大并给各槽放入连续紧截断。此论证对多个位置分别要求一组相等或不等也成立，只需对各对指标作有限次的同类估计。

取 $\psi(m)=m^k$，$k\ge1$，(2) 即为 (1)，$k=0$ 用 $\beta_1$。对非负 $h$，左端标记测度各阶矩受 $C_h^{k+1}((k+1)!)^2$ 一致控制。于是该列有限测度紧，每个弱极限有同样矩。把 $m$ 换成各半概率的 $\pm\sqrt m$，偶数阶矩与上述矩相同，奇数阶为零。对充分小的 $a>0$，$\cosh(a\sqrt m)$ 的级数可积分，故 Fourier 变换在某一条带全纯，由零点 Taylor 系数唯一确定。因而 (1) 的目标测度就是唯一弱极限。多项式增长可由高一阶矩去截断，再对 $h$ 线性化。以上均只用积分后的上盖，对数平均版本同证。

## 再调制一次

在膨胀空间中取 $g\in C_c^\infty(E)$，$g_v(y)=e^{ivy}g(y)$。有
$$
    \boxed{\quad
      \left\|\frac{B_{g_v}}{v}
              +v\,g(-X)e^{-ivX}\iota Z_v\right\|=O_g(v^{-1/2}).
         \quad}                                                     \tag{4}
$$
写 $g(y)=\int\varphi(s)e^{isy}ds$。先限在正长度带，按定义
$$
   \frac{B_{g_v}}v=-\int\varphi(s)\frac{(v+s)^2}v
                         e^{-i(v+s)X}\iota Z_{v+s}\,ds .
$$
$Z_{v+s}$ 先换成 $Z_v-s v'_v$。在 $|s|\le v/2$，误差范数至多 $Cs^2 v^{-3/2}$，由质量有理波的二阶导数给出。积分后付 $O_g(v^{-1/2})$。在其余部分，用差 $v_v-v_{v+s}$ 的平方根增长及 $\varphi$ 的迅降。$Z_v$ 项的首项正好给 (4) 中被减者，余项含紧支于 $E$ 的一阶和二阶导数。在此位置窗上，$\|\mathbf1_{-X\in\operatorname{supp}g}\iota Z_v\|=O_g(v^{-1})$ 由单次极限得到。$v'_v$ 的全部项也带同一位置窗，系数为 $O_g(v)$。用 $\|\Lambda v'_v\|=O(v^{-3/2})$，此界由 [02 长度式 (3)](../../20261211-ising-c4-02-entropy/contact.md) 的参数微分及伸缩给出。各项在去长度带后均收敛，得 (4)。

因而对有界连续 $\psi$，
$$
 \lim_v v^{-2}\langle B_{g_v},\psi(v^2W)B_{g_v}\rangle
   = \int\!\!\int |g(-x)|^2\psi(\eta(\{x\}))\,\eta(dx)d\Pi
                   +\psi(0)\int |g(-x)|^2d(dx).                     \tag{5}
$$
也可以在左边加一个有界连续的位置乘子，在右边两个积分都按 $x$ 乘同一函数。换言之，先取一次远尾的质量比例，再调制测试，原子质量乘第二个调制频率的平方恰好读出极限样本中的原子质量。

## 单次余量的夹逼

令 $\eta^a$ 为 $\eta$ 的原子部分，$\beta_{*,a}=\int\eta^a d\Pi$，$\beta_*=\int\eta\,d\Pi$。对一条对数平均的共同子列，这两者都为偶的 $-3$ 次齐次测度，因多次稿末段的伸缩关系在取原子部分后仍成立。以 $\liminf^{\rm av}$、$\limsup^{\rm av}$ 表示沿这条子列对 $d v/v$ 归一平均后的下、上极限。则对实 $g$，
$$
  \boxed{\begin{aligned}
   \int |g|^2\,d\beta_{*,a}
       &\le \liminf{}^{\rm av}_{v\to\infty}
               \frac{\|\mathbf1_{W>0}B_{g_v}\|^2}{v^2}\\
       &\le \limsup{}^{\rm av}_{v\to\infty}
               \frac{\|\mathbf1_{W>0}B_{g_v}\|^2}{v^2}
         \le \int |g|^2\,d\beta_* .
  \end{aligned}}                                                     \tag{6}
$$
左界取 $\psi$ 从下逼近正半轴指示函数，使用 (5) 和反射。右界取[多次稿 (6)](../wave/multiple.md#有限质量比例的代价)，对 $g_v$ 的实虚两部相加。两平方相加成立，因为实测试的 $B$ 在楔实结构下为实，且 $W$ 保持该实结构。导数平方除以 $v^2$ 只剩 $|g|^2+|g'|^2/v^2$。

当 $\Pi$ 几乎处处 $\eta$ 为纯原子时，(6) 的两端相等，此时对高频调制取平均可以反向恢复单次保留量。一般情形尚未排除放大后仍有非原子部分，也未把调制平均的等式提升为每个固定测试上的等式。
