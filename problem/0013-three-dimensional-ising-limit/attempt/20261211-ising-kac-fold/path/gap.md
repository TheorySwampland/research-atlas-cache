# 同一符号的全频带严格收缩

沿用[回归严格差 (1)–(7)](return.md)的反证测度、角表示和候选前件。$N_p=(1-\mu(e^{ipx}))Z$，$M$ 是完整内部质量。本页把逐频率的 $J>B$ 加强为**全部正频率的有限线性组合共用同一个严格常数**。也给出不分频率的剖面收缩。这里不要求角概率无原子。

## 共同常数

记 $\mathbb E$ 为 $d\sigma(\nu)d\nu(y)d\nu(z)$ 上的积分，$\nu$ 均值零、方差一，$D=\mathbb E|y|=2B/\pi>0$。定义
$$
     a=\frac{\mathbb E[\mathbf1_{yz>0}\sqrt{|yz|}]}{D},
       \qquad c=\frac{\mathbb E\sqrt{|yz|}}{D}.
$$
则 $a<1/2,\ c<1$。对任意复数 $u_j$ 与正实数 $p_j$ 有
$$
 \boxed{\qquad
   \left\|\sum_j u_j N_{p_j}\right\|^2\le
           \frac{a}{1-a}
          \left\|\sum_j u_j p_j^{-1} M N_{p_j}\right\|^2 .
         \qquad}                                                     \tag{1}
$$
有限和的最优常数正是 $a/(1-a)$。对负频率同样成立。不同符号混用时，以 $c/(1-c)$ 代替右侧常数可用，但没有断言这个比值严格小于一。

还有一个位置形式。令 $d\zeta(x)=(B/\pi)x^{-2}dx$，$g$ 为任一 $L^2(\zeta)$ 函数，则
$$
 \boxed{\qquad
       \|\mu(g)Z\|^2\le c\|g\|^2_{L^2(\zeta)}.
       \qquad}                                                      \tag{2}
$$
$c$ 也是最优。$g$ 若只支在一个半轴，最优常数为 $a$。在 02 [调和质量式](../../20261211-ising-c4-02-entropy/harmonic.md)的输入下，离零光滑紧支 $g$ 满足
$$
     (1-c)\int |g'|^2d\zeta\ \le\
       \|M\mu(g)Z\|^2
         =\int |g'|^2d\zeta-\|\mu(g')Z\|^2\ \le\ \int |g'|^2d\zeta .
                                                                    \tag{3}
$$
在一个半轴可把 $1-c$ 换成 $1-a>1/2$。这里 $c$ 与模型选定的回归测度有关。未给对其它测度统一的严格余量。

## 位置算子

设 $E=\{yz>0,\ y\ne z\}$。由[回归稿 (7)](return.md#两次同号取样) 有 $\mathbb E\mathbf1_E>0$。每份 $\nu$ 两侧的绝对一阶矩相同，无零位置原子，故 $\mathbb E[\mathbf1_{yz>0}|y|]=D/2$。因而
$$
     \frac12-a=\frac1{2D}\mathbb E[
             \mathbf1_E(\sqrt{|y|}-\sqrt{|z|})^2]>0,\qquad
     1-c=\frac1{2D}\mathbb E[(\sqrt{|y|}-\sqrt{|z|})^2]>0 .           \tag{4}
$$

令 $b_\pm(t)=e^{-t/2}g(\pm e^t)$，记 $\epsilon_y=\operatorname{sgn}y$。在 $\lambda^{-2}d\lambda\,d\sigma(\nu)$ 中作 $t=\log\lambda$ 换元，得
$$
 \begin{aligned}
  \|\mu(g)Z\|^2
       &=\mathbb E\left[\sqrt{|yz|}\int
           \overline{b_{\epsilon_y}(t+\log|y|)}
                            b_{\epsilon_z}(t+\log|z|)\,dt\right],\\
  \|g\|^2_{L^2(\zeta)}
       &=\tfrac D2\big(\|b_+\|^2+\|b_-\|^2\big).
 \end{aligned}
$$
先取紧支离零 $g$，一般情形由一次取样等距和条件 Cauchy 延拓。每一对的内积模至多为两个平方范数之半和。用反射对称性即得 (2)，单侧则限制 $yz>0$。两侧相同地取 $b_\pm=(2T)^{-1/2}\mathbf1_{[-T,T]}$，再送 $T\to\infty$，任意固定对数平移的内积趋一，由支配收敛取到最优常数。单侧仅留一份。由调和式立即有 (3)。

## 频率算子

对 $p,q>0$ 有
$$
 \begin{aligned}
 \langle N_p,N_q\rangle
    &=\tfrac\pi2\mathbb E[p|y|+q|z|-|py-qz|]\\
    &=\pi\mathbb E[\mathbf1_{yz>0}\min(p|y|,q|z|)] .
 \end{aligned}                                                       \tag{5}
$$
这是按 $\lambda$ 积分两份振荡差，反射去虚部；绝对可积由对两份差作 Cauchy 得出。由 02 [正负参数内积 (6)](../../20261211-ising-c4-02-entropy/balance/spin.md#正负参数上的精确内积)，
$$
     \langle N_p,N_q\rangle+
       \langle p^{-1}M N_p,q^{-1}M N_q\rangle=2B\min(p,q).
$$
在 $s=\log p$ 令 $U(s)=p^{-1/2}N_p$，$V(s)=p^{-3/2}M N_p$，写 $k(t)=e^{-|t|/2}$。则两份平移不变 Gram 核之和是 $2B k(t)$，首份核是
$$
       2B\,\mathbb E\left[
            \frac{\mathbf1_{yz>0}\sqrt{|yz|}}D\,
                    k(t+\log|y/z|)\right] .
$$
相位正负由 $y,z$ 交换无关紧要。因 $\widehat k(\xi)=(1/4+\xi^2)^{-1}$，首份和全份的谱密度比值为
$$
 \boxed{\quad
    A(\xi)=\frac{\mathbb E[
         \mathbf1_{yz>0}\sqrt{|yz|}\cos(\xi\log|y/z|)]}{D},
                 \qquad 0\le A(\xi)\le A(0)=a<\tfrac12 .
       \quad}                                                       \tag{6}
$$
非负性也可按 $\nu$ 分两侧写成两个模方。Gram 比较给 (1)。取长区间平均 $(2T)^{-1/2}\int_{-T}^T (U,V)\,ds$，用 $k\in L^1$ 和支配收敛，首份相对总量的比值趋 $a$，每段可用有限和逼近，故最优。

若混合 $p>0$ 与 $p<0$，按正负号分两份，首份谱密度矩阵的对角元为 $A(\xi)$，非对角元在 (6) 中改用 $yz<0$。后者模至多 $c-a$。全份矩阵为标量乘恒等，因为相反符号时全内积为零，故同一上盖可用 $c$。

因此对这份回归测度，只需由物理真空波、质量谱或换轴条件构造正频率组合，使 (1) 左右**去掉常数后**的平方范数比趋一，就可完成反证。还未构造这种组合。单纯取越来越相隔的两枚正频率并比较非对角内积不够。由 (5)，$p/q\to0$ 时首份和总份的非对角内积比确实趋 $1/2$，但此时归一化总内积也趋零。
