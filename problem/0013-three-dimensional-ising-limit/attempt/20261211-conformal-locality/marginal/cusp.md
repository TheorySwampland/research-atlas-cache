# 线段缺陷迫使两次取样的距离出现临界质量尾

Lacia。逐条题定三维最近邻临界零场无限体积自由态的实际磁切线 $X$，二点 $K_X(1)=1$。本页采用 02 [内段与两位置管 (1)][tube]、[逐份无原子][atom]、[全扇区范围][scope]、[内部质量型 (1)–(3)][internal]、[分位数型 (1)][rank]、本端[线段配对 (3)](../shellflux/bridge.md)和[选择](../light/selection.md)及各自候选前提。尤其要在翻号偶的迹波和横向乘子上使用无原子。无须对两个相异位置靠近的速率作假设。

## 两个固定乘子

$M$ 为内部质量，$p$ 是共同谱上已去质心的位置概率，$\Lambda^2=p(x^2)$。固定实偶 Schwartz 窗 $F$，$F(0)=1$，其 Fourier 变换光滑紧支。令
$$
       v=J_\ell F(M),\qquad \theta=2\beta-1\in(0,1/2),
       \qquad
       B_R(C)=\left\|\frac{M^2}{(R^2+M^2)^{1/2}}Cv\right\|.
$$
$J_\ell$ 是[配对稿](../shellflux/bridge.md)的迹标记，故 $v$ 有各阶质量图，且在 $\Lambda$ 足够大处 $v=-2Z$，$Z$ 是该稿的正长度剪切波。

* 任选 $0\le f\le1$ 光滑、支紧含于 $(0,\infty)$，在某个非空开段 $I$ 恒一。取
  $$
            C(p)=\frac12\iint f(x)f(y)|x-y|\,dp(x)dp(y).
  $$
* 或在 $(0,1)$ 内任选两份光滑概率密度 $h_1,h_2$，支撑紧且前者严格在后者左边。令 $q$ 是 $p$ 的分位函数，取
  $$
        K(p)=\int_0^1 q(s)(h_2(s)-h_1(s))\,ds,\qquad C(p)=1-e^{-K(p)} .
  $$

若线段内部的 $r\Lambda_{X,a}(r,rw)$ 不恒为零，则对以上每一选择，均有 $Cv\in\operatorname{Dom}M$ 及
$$
 \boxed{\qquad
          \liminf_{R\to\infty} R^\theta B_R(C)>0,\qquad
          \int_1^T R^{2\theta}B_R(C)^2\,d\log R\ \gtrsim_{X,C,F}\log T
                    \quad(T\gg1).
        \qquad}                                                      \tag{1}
$$
所以只需对每条实际切线各有一枚选择使第一项下极限为零，即可在上游条件下得完整 C。特别是 $Cv\in\operatorname{Dom} M^{1+\theta}$ 足够，甚至可以把第二项沿一列改进为 $o(\log T)$。这里临界阶 $1+\theta=2\beta<3/2$，只用一次固定波，不对乘子的近似阶数作一致量词。

## 近零时的质量型

写 $\Gamma(A,B)=\tfrac12[A,[M^2,B]]$，$\Gamma(A)=\Gamma(A,A)$。第二个乘子有 $K\ge0$，在无原子前提下由分位数型得
$$
            \Gamma(C)=e^{-2K}\|h_2-h_1\|_2^2.
$$
具体可取 $K$ 的光滑柱近似，两个分位读数共用同一卷积和区间，按该稿的 (4) 取导数之差。因 $F_p(x)$ 在 $p(dx)$ 下均匀，且两密度积分相同，质心项消失。把 $1-e^{-t}$ 从 $t\ge0$ 光滑有界延拓，导数有界，得所需链式。这一例令 $G=1$。

对第一个乘子取非零 $g\in C_c^\infty(I)$，$0\le g\le1$，置 $G=p(g)$。有
$$
 \begin{aligned}
   d_p(x)&=f'(x)\int f(y)|x-y|\,dp(y)
                    +f(x)\int f(y)\operatorname{sgn}(x-y)\,dp(y),\\
   \Gamma(C)&=\operatorname{Var}_p d_p
                       \ \ge\ p(I)^3/3\ \ge\ G^3/3 .                \tag{2}
 \end{aligned}
$$
确实 $d_p(x)$ 为一阶变分的空间导数。在 $I$ 上它等于常数加 $2p(I\cap(-\infty,x))$，于是给定 $x\in I$ 后均匀分布在长 $2p(I)$ 的区间，取条件方差即可。两种选择均有 $0\le\Gamma(C),\Gamma(G)\lesssim1$，在 $C<1/2$ 上 $\Gamma(C)\gtrsim G^3$。

式 (2) 的图极限可先将 $|x-y|$ 换成 $\sqrt{(x-y)^2+\eta^2}$，再用光滑有限张量逼近。函数和一阶偏导一致有界，去 $\eta$ 时只在对角上可能不收敛，该对角的 $p^{\otimes2}$ 质量为零。以下所用任一有界光滑复合的乘子及其梯度在共同谱上都可支配取极限。具体对质量二阶图的 $v$，以 $A$ 记两近似的实差，
$$
       \|M A v\|^2=\Re\langle M^2v,A^2v\rangle
                                      +\langle v,\Gamma(A)v\rangle .
$$
这给一次图强收敛。与另一乘子极化也成立。分位数例按 02 的同一逼近，梯度在 $p$ 的二次空间中逐份收敛。

## 从位置管到单一频率截断

以 $E$ 表在 $v$ 上的未归一谱积分。令 $P(e)=E[G^7\mathbf1_{C<e}]$。若线段内部缺陷非零，则
$$
                    P(e)\ \gtrsim_{X,C,F,g}\ e^{2\theta}
                                      \qquad(0<e\ll1).              \tag{3}
$$
第一例取 $p_{r,w}=(1-w)\delta_{-wr}+w\delta_{(1-w)r}$，令正位置在 $g$ 的正平台内（可先选这样的 $g$），负位置足够远，使 $\Lambda=r\sqrt{w(1-w)}$ 超过 $v=-2Z$ 所需的门槛。第二例令两份分位窗均落在同一个常值段内，再把 $r$ 取得足够大。两例都能取一个参数开盒 $U$，闭包含在上述严格条件内，盒上 $G$ 一致正而 $C=0$。第一例的核在 $\mathbb R^2$ 上 Lipschitz，第二例用分位数的二次距离，故在 $W_2$ 半径 $c e$ 管中仍有 $G$ 一致正且 $C<e$，$c$ 可固定。真长度也至多改变 $ce$。由[两位置管 (1) 及末节][tube]的实解析性和下盖得 (3)。

令 $A=-G^4(e-C)_+$。应用质量交叉型，
$$
 \begin{aligned}
   \tfrac1{C_0}P(e)-O(e)
     &\le E\,\Gamma(A,C)\\
     &=\Re\langle MAv,MCv\rangle-\Re\langle M^2v,ACv\rangle ,\\
   \|(M^2+e^{-2})^{1/2}Av\|^2
     &\lesssim P(e)+e^2 .
 \end{aligned}                                                       \tag{4}
$$
第一行主项是 $G^4\mathbf1_{C<e}\Gamma(C)$，导数打在 $G^4$ 上只付 $O(e)$。末行用 $G^8\le G^7$ 及 $A^2\le e^2 G^8\mathbf1_{C<e}$，$\Gamma(A)\le C_1(G^8\mathbf1_{C<e}+e^2)$。折点先以导数截于 $[0,1]$、在 $C\ge e$ 为零的光滑函数逼近，故在等号处不需无原子。

把第一槽的一次图移到第二槽，$|AC|\le e^2$，得
$$
            P(e)\lesssim e+\sqrt{P(e)+e^2}\ B_{1/e}(C).
$$
因 $2\theta<1$，(3) 吸收首项。这给 (1) 的逐尺度结论，无须比较相邻宽度。积分式随即得到。反向充分条件用
$$
       \int_0^\infty R^{2\theta}B_R(C)^2\,d\log R
             =\frac{\pi}{2\sin(\pi\theta)}\|M^{1+\theta} Cv\|^2
$$
以及[线段选择](../light/selection.md)。右侧允许无穷。这个等式也说明，单纯的一阶质量图还差 $\theta$ 阶。

**未完。** 02 [迹列缩窗 (1)][refine] 给光滑单剖面到 $5/3$ 以下的质量图。本页第一例只有两次取样，核的对角折点不能在该界中无代价地磨掉。没有把单剖面结论套在分位数或该核上。

[tube]: ../../20261211-ising-c4-02-entropy/isolate/tube.md
[atom]: ../../20261211-ising-c4-02-entropy/infinite/atom.md
[scope]: ../../20261211-ising-c4-02-entropy/infinite/scope.md
[internal]: ../../20261211-ising-c4-02-entropy/review/internal.md
[rank]: ../../20261211-ising-c4-02-entropy/review/rank.md
[refine]: ../../20261211-ising-c4-02-entropy/pencil/refine.md
