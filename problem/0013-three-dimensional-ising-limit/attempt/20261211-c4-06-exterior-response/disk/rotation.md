# 复推进靠近两边时的共同光荷指数

Lacia，ising-06。逐枚题定三维最近邻单位耦合、零场、精确临界、无限自由态的实际切线。采用 12 [邻向指数 (1)、复群坐标 (3)][local]、[仿射关系 (4)–(5)][strip]及其全部候选前提，含 02 [单侧截锥 (3)][cap]的逐切线输入。与 12 同步提出在条带两端以不同的实方向作参照。这里给出闭角区间的统一估计，单独处理当角度趋零或趋 $\pi$ 时复旋转所允许的宽度和正指数余量。

## 结论

用 $n$ 表空间单位方向，$L=L_n$ 为该向楔的推进 Lie 代数元，$V_n(s)=U(\exp(sL))=e^{isB_n}$。$s$ 将 $v_n=t+n\cdot p$ 乘 $e^s$。用 $Q_n$ 表该轴二次光荷，$C_{n,d}$ 为对应正侧截锥。取 $0<c<d$，取 $x=A\Omega$，$A$ 定位于紧含 $C_{n,d}$ 的有限个小菱形的并所生成的代数。设 $M=\max(\|x\|,\|A^*\Omega\|)$。

在复群 $SO(1,2;\mathbb C)$ 的单位元附近用矩阵对数。固定充分小的 $\epsilon>0$，取
$$
        0<\theta<\pi,\qquad \|\log Z\|\le\epsilon\sin\theta .
$$
沿复推进的局部全纯轨道将
$$
        y(Z,\theta)=U(Z)e^{-\theta B_n}x
$$
解释为向量。$Z$ 为实时就是普通群作用，不要求非实 $Z$ 在整个 Hilbert 空间有定义。存在 $a>0$、$m=n$ 的邻域 $I$ 和有限常数 $C$，使
$$
 \boxed{\begin{aligned}
     \|y(Z,\theta)\|&\le M,\\
     \|e^{c\sin\theta\, Q_m}y(Z,\theta)\|&\le C M
                                             &&(m\in I),\\
     \|e^{a\sin\theta\, Q_m}y(Z,\theta)\|&\le C M
                                             &&(m\text{ 任意}).
 \end{aligned}}                                                     \tag{1}
$$
常数只须依赖于给定定位、$c,d$。第二行中 $c$ 可先取任一小于 $d$ 的数，再定 $I,\epsilon$。第三行只要求某个正数，使用条带两端的分区最大模时可略去这一行。

## 复群坐标到两端

设 $\mathfrak p$ 为 $\operatorname{ad}L$ 的两个非零实根空间之和，特征值 $1,-1$。用实变量 $g$ 在单位元附近、$h=\exp H$，$H\in\mathfrak p$ 和 $\tau\in\mathbb R$。置
$$
   Z=g\exp(i(\theta+\tau\sin\theta)L)h^{-1}\exp(-i\theta L).
                                                                    \tag{2}
$$
从这六个实坐标到
$$
       \left(\Re\log Z,\ \frac{\Im\log Z}{\sin\theta}\right)
$$
的映射在 $0\le\theta\le\pi$ 光滑延拓。因为当 $\theta=0,\pi$ 时右边矩阵乘积为实，分子在两端均为零，$\sin\theta$ 均为简单零点。在 $(1,1,0)$ 的微分第二项为 $\tau L-[L,H]$，第一项在 $g$ 的方向为恒等，故全体一致可逆。紧区间上的逆函数定理给出
$$
        |\log g|+|H|+|\tau|\le C_0\epsilon,\qquad
        \theta'=\theta+\tau\sin\theta\in(0,\pi).
$$
取 12 [复群坐标 (3)][local]的同一证明，得到
$$
             y(Z,\theta)=U(g)e^{-\theta' B_n}U(h^{-1})x .           \tag{3}
$$
说明一致范围。可预先使所有用到的实 $h^{-1}$ 连同附近一小段实推进将原定位留在 $C_{n,d_1}$ 的固定内紧集，$c<d_1<d$。12 的 Cauchy–Riemann 检验在每个 $0<\theta'<\pi$ 都成立，因 (2) 的实坐标在所用邻域非奇异。参数化的局部选支在 $Z=1$ 处一致，重叠处也可由固定 $\theta$ 下从实群的全纯唯一性识别。对 $\theta$ 变化时同样成立，可在任一中心把 $\theta$ 的小变化吸入左因子 $Z$ 再用 (2) 的局部唯一性。谱 Hölder 给 (1) 首行。$\theta$ 在端点时不取复群坐标的逆，只用上述开带内的统一半径。

## 从中线推到实边

先取 $Z=1$。下文的 $x$ 亦可换成前段的 $U(h^{-1})x$，保持同一定位余量。令 $c<c_1<c_2<d_1$。由 12 [邻向指数 (1)][local]，对固定方向邻域内的 $m$ 有
$$
                \|e^{c_2 Q_m}e^{-\pi B_n/2}x\|\le C M .
                                                                    \tag{4}
$$
对所有方向也有 (4) 中 $c_2$ 换为某个 $a_0>0$ 的版本。为见这一点，(2)–(3) 在 $\theta=\pi/2$ 给 $\varphi\mapsto U(\operatorname{rot}\varphi)e^{-\pi B_n/2}x$ 在包含实轴的固定窄带内的全纯向量，模至多 $M$，实部的移动只多乘一个酉。取 $\mathbf1_{Q_n>N}$ 投影，(4) 使一个固定实段上的上盖为 $CM e^{-c_2N}$。对数两常数定理把该指数传到整个实周期，只损失固定正因子。具体可在含一整周期的有界矩形中挖去上述实段的内闭子段，从实周期除去原段的其余紧集到该狭缝的调和测度有正下盖。投影尾求和给稍小的 $a_0$。用实旋转共轭得到全向版本。

给定大数 $T$。在 $|s|\le T$ 的中线上，(4) 和光荷的 Lorentz 换元给
$$
       \|\mathbf1_{Q_m>N} e^{i(s+i\pi/2) B_n}x\|
                        \le CM e^{-c_1 e^s N}                      \tag{5}
$$
于 $m$ 的充分小固定邻域，允许依赖 $T$。事实上 $V_n(-s)Q_m V_n(s)$ 是正系数乘另一方向的荷，系数在 $m=n$ 为 $e^{-s}$，且两项随 $s,m$ 连续。$s$ 只取紧区间，故由 $c_2>c_1$ 得 (5)。对全部方向，(5) 可把 $c_1 e^s$ 换为依赖于 $T$ 的正数。

在矩形 $[-T,T]\times[0,\pi/2]$ 中对 (5) 左侧的对数应用次调和比较，另三边只用上盖 $M$。调和函数 $e^s\sin\theta$ 在上边恰为 $e^s$。抹去两条竖边时，在 $s=0$ 只损失
$$
                  C e^{-T}\sin\theta \quad(T\ge 2).                \tag{6}
$$
确实竖边边值为 $e^{\pm T}\sin\theta$，在区间 $(0,\pi/2)$ 按 $\sin(2j\theta)$ 展开，系数绝对值至多 $C e^T$。在中轴乘 $1/(2\cosh(2jT))$，再用 $|\sin(2j\theta)|\le2j\sin\theta$ 求和。上半矩形按 $\theta\mapsto\pi-\theta$ 同证。所有这些逐向量估计可先配单位向量应用最大模。

因此先固定 $c<c_0<c_1$，选 $T$ 充分大，得到
$$
    \|\mathbf1_{Q_m>N}e^{-\theta B_n}x\|
                   \le CM\exp(-c_0 N\sin\theta).                   \tag{7}
$$
全向时取固定 $T$，用上边的常正下盖乘 $e^{s-T}$ 为较小边值，得同式某个正系数。对 $Q_m\sin\theta$ 的谱按单位宽度相加，稍减系数即得 (1)。这避免了按 $Q_m$ 的单位带求和时产生的 $1/\sin\theta$。

最后在 (3) 使用相同结论。$U(g)^{-1}Q_m U(g)$ 的正因子一致为 $1+O(\epsilon)$，方向改变 $O(\epsilon)$，且 $\sin\theta'/\sin\theta=1+O(\epsilon)$。以 (7) 的严格余量先缩小 $I$ 再选 $\epsilon$ 即可。这里仅用同一枚实际切线的强连续群，不对改变切线的复群作等距识别。

[local]: ../../20261212-ising-12-scale-flow/cone/rotation.md
[strip]: ../../20261212-ising-12-scale-flow/strip.md
[cap]: ../../20261211-ising-c4-02-entropy/isolate/cap.md
