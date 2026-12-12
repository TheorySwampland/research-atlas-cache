# 同一条非固定切线上的整个复热半平面

ising-max-10，Lacia。三维最近邻单位耦合、精确临界、零场无限体积自由态。采用[变步长回归 (2)–(7)](walk.md)和[小步长 (1)–(4)](small.md)（fa475144、a4856abb），02 [复热圆盘 (1)–(3)](../../20261211-ising-c4-02-entropy/glancing/disk.md)，03 [高斯压力 (1)](../../20261211-ising-c4-03-even-channel/support/gaussian.md)、[严格性 (1)](../../20261211-ising-c4-03-even-channel/support/penalty.md)，12 [任意实点 (1)、(4)](../../20261212-ising-12-scale-flow/cone/shift.md)及所列候选输入。后四份 Git blob 分别为 57d7871e、ae0c4044、f37c23a2、ca32f947。12 已可对预先固定的各参数及其预定平均作回归。本页给同一失败见证的全参数结论，可以在看到切线后再挑测量。

## 结论

在一枚实际切线的增广网，$K_X(1)=1$。仍用 $Q=\Lambda^2,\ H=M^2,\ U_z=e^{-zH}\Phi,\ n(t)=\langle\Phi,U_t\rangle$，并记
$$
   P_X(y)=-4|z|^2 n'(1)-\|\Lambda U_z\|^2,\qquad z=1/2+iy .
$$
这是 03、12 的 $\mathfrak d_X(e^{-zm^2})$。若 Comparator C 失败，则给定任意 $B>0$，在 02 回归测度支撑中有一枚非固定切线 $X$，**下列各式在这一枚同时成立**。
$$
 \boxed{\begin{gathered}
    \log\frac{n(e^{2x})}{n(1)}\le x\,\frac{2n'(1)}{n(1)}
                                                \quad (|x|\le B),\\
    \left\|\exp\!\left(\frac{2\Re z-1}{8|z|^2}Q\right)U_z\right\|^2
                  < n(1)                       \quad (\Re z>1/2),\\
       \inf_{y\in\mathbb R}\frac{P_X(y)}{1+|y|}>0 .
 \end{gathered}}                                                     \tag{1}
$$
另有一组**有界**的长度测量。任取 $0<h\le B$，置
$$
   \theta=e^{-h},\qquad t=\frac{1}{1+\theta},\qquad
           p=\frac{\theta^{-1}-\theta}{4}.
$$
则同一条 $X$ 有
$$
       \boxed{\qquad
              \langle U_t,e^{-pQ} U_t\rangle>n(e^h)
                                                 \quad(0<h\le B).
                  \qquad}                                           \tag{2}
$$
$B$ 只限制第一行的区间和 (2)，另两行无上限。没有证明让 $B$ 趋于无穷时见证仍可留在非固定集。

若能在每条实际切线上选一枚 $y$ 使 $P_X(y)\le0$，或仅使 (1) 的下确界为零或负，即足以推出完整 C。所需的 $y$ 不必有共同上界。也可在各切线上自选用 (1) 第二行或 (2) 的反向弱号，或违反第一行。固定点处各严格比较都是等号，由固定点热波表示。未证一般切线有相反的测量。全正实格距、参考高斯真实标准差、全部混合矩、另一正归一化下非零弱子列的量词依[全格距归约](../predict/single.md#对题面量词)。

## 同时选出的尺度比较

用小步长稿的
$$
        f_X(x)=\log n(e^{2x})-\log n(1),\qquad g(X)=2n'(1)/n(1).
$$
由[实轴换元](one.md#反证时的同一见证)符合该稿的条件，连续导数用质量谱的 Laplace 收敛和滑动幂。以下几族都满足该稿的方差归一化尾条件，故可**并为一族**，取 $X$ 在全部分布下均有 $E f_X\le0$。

* 支在 $[-B,B]$ 的全部非平凡居中概率。因此有 (1) 第一行。
* 对 $|w|<1$，在单位圆取从 $w$ 出发的 Poisson 概率 $\omega_w$，用
$$
          x=\log\frac{|1-\zeta|}{|1-w|},\qquad \zeta\sim\omega_w .     \tag{3}
$$
均值为零，因 $\log|1-w|$ 为对应边值的 Poisson 积分。置 $d=|1-w|,\ q=(1-|w|)/d$。在 $l\ge\log 2$ 上，
$$
         \Pr(|x|>l)\le C q e^{-l},\qquad E x^2\ge c q.
$$
负尾用 $|1-\zeta|<d e^{-l}$ 处 $|\zeta-w|\ge d/2$，正尾用 $|\zeta-w|\ge|1-\zeta|/2$ 后积分 $|1-\zeta|^{-2}$。下盖只取 $d/4<|1-\zeta|<d/2$，弧长至少 $c d$，密度至少 $c q/d$。因此 (3) 在整个圆盘有一致的二阶矩归一化指数尾。
* 对 $0<\epsilon\le1/2$，取归一化后的对称分布
$$
        \mathbf1_{|x|>\epsilon}\frac{\cosh x}{\pi\sinh^2x}\,dx.
                                                                    \tag{4}
$$
比较二阶矩时归一化因子相消，分母在 $[1,2]$ 有固定下盖。此族用于无穷虚热时。
* 对 (2) 的参数，以相同概率取 $h/2$ 或 $-h/2+x$，其中 $x$ 取 (3) 的 $w=-\theta$。均值为零，二阶矩为 $h^2/4+E x^2/2$。由 $h$ 有界及 (3) 的估计同样满足条件。

## 圆盘和边界

对 $\Re z>1/2$，令 $r=|z|^2,\ w=1-1/\bar z$，则 $|w|<1,\ z=r(1-w)$。02 圆盘稿的列写为
$$
        F_r(w)=\exp\left(\frac{1+w}{1-w}\frac{Q}{8r}\right)U_{r(1-w)} .
$$
其范数平方等于 (1) 第二行左侧。由该稿外函数分解，
$$
  \log\|F_r(w)\|^2
       \le \int\log n(r|1-\zeta|^2)d\omega_w(\zeta)
       \le \log n(1).                                                \tag{5}
$$
第二步正是 (3) 同时给的比较。第一步严格，因为内点取等使该稿归一化列 $I_r$ 恒为单位向量，故 $X$ 固定。

在边界 $z=1/2+iy$ 固定 $y$，向内取 $\Re z=1/2+\epsilon$。上稿归一化列在圆心的范数邻域内一致小于一，因为 $r\to1/4+y^2>0$，圆心亏损连续且严格。对与 $I_r(w)$ 同向的单位向量作标量配对后用 Schwarz 引理的圆盘自同构形式，得
$$
      1-\|I_r(w)\|^2\ge c_{X,y}(1-|w|^2),
        \qquad 1-|w|^2=(2\Re z-1)/|z|^2 .
$$
由 (5) 的第二步，(1) 第二行左侧的内法导数严格负。微分由 02 圆盘的 Gaussian 分片留有正的长度指数余量，导数为
$$
       2 n'(1)+\frac{\|\Lambda U_{1/2+iy}\|^2}{2|1/2+iy|^2}.
$$
故全部有限 $y$ 的 $P_X(y)>0$。

对 (4) 取消归一再取主值得
$$
       \int_0^\infty(f_X(x)+f_X(-x))
                           \frac{\cosh x}{\pi\sinh^2x}\,dx\le0 .
$$
按 12 的 (4) 后换算，这正是 03 严格性 (1) 右侧的负数，取 $a=1/2$，符号因两支合并不受 $x\leftrightarrow-x$ 影响。故
$\lim_{y\to+\infty}P_X(y)/(4y)=L_X(1/2)>0$，允许正无穷。再用实结构和有限带的连续性即得 (1) 第三行。不能仅由每个有限参数的严格性推断这一步。

## 相反的长度指数

写 $s=\theta t,\ s+t=1,\ r=st$。在 $w=-\theta$ 有 $r(1-w)=s$，$F_r(w)=e^{pQ/2}U_s$。此时
$\frac12\log(r|1-\zeta|^2)=-h/2+x$，$x$ 如 (3)。由第四族及外函数严格性，
$$
     \log\|e^{pQ/2}U_s\|^2
        <\int\log n(r|1-\zeta|^2)d\omega_{-\theta}(\zeta)
        \le 2\log n(1)-\log n(e^h) .
$$
最后以 $e^{-pQ/2}U_t$ 配对，内积为 $n(1)$，Cauchy 即给 (2)。固定点上等号是[单实步 (2)](short.md)。
