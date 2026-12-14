# 补偿质量的秩一首项与截锥的第二项

## 1　两个不同的门槛

按[质量分辨 (1)–(4)](coneupper.md)全部候选前提及其记号，令
$$
      L=\lim_{R\to\infty}R^{1+\delta}\bar k'(R)
$$
如[磁加权导数 (1)](rgplusmean.md)。下文所有上盖限于该正权概率，不自动覆盖未被它支持的实际切线。

由 03 [角能量和式 (1)][strip]及质量分辨 (3)，
$$
 \begin{split}
  \bar k(\infty)<\infty
    &\ \Longleftrightarrow\ \int_1^\infty t^{-2}B(t)dt<\infty ,\\
  L<\infty
    &\ \Longleftrightarrow\ \int_1^\infty t^{\delta-2} B(t)dt<\infty ,\\
  L&=\frac{2^{-\delta}}{\Gamma(\delta)}
               \left(\mathfrak b+\tfrac12\int_0^\infty t^\delta g(t)dt\right).
 \end{split}                                                        \tag{1}
$$
确实 $t^\delta e^{-t/(2R)}g(t)$ 单调趋于 $t^\delta g(t)$，且 $\mathfrak b$ 总有限。只在第一行用过 03 的已知定理。第二行将辅助全纯向量的临界指数矩识别成真角能量的分数阶矩。

当 $L$ 有限，[质量分辨 (1)](coneupper.md)及支配收敛给全部所取实磁质量窗同一个极限型
$$
 \boxed{\qquad \lim_{s\to\infty}s^{-\nu} E_s(f)
          = 2^\delta\Gamma(\delta)L f(0)^2 .\qquad}                 \tag{2}
$$
这同时确定任意两窗的实极化。由[磁加权导数稿](rgplusmean.md)的选择输入，支撑中只要有非固定切线，$L$ 就严格正。于是有限且非零的整个主项是**质量零处的一维读数**。只看隔开零质量的一切紧窗，均得到严格小阶。若 $L=+\infty$，则每枚 $f(0)\ne0$ 的窗都使 (2) 左边趋正无穷，在 (1) 的积分中限于 $0\le t\le c_f s$ 即可。这里秩一指真质量测试函数上的渐近二次型，未把极限说成物理质量零的本征矢。

## 2　扣掉首项后的上界

下面设 $L<\infty$，记
$$
       D_R=8R^2\bar k'(R)-8L R^\nu,\qquad
       N=\tfrac12\Gamma(\delta).
$$
由 (1) 及质量分辨 (3)，得
$$
  \boxed{\quad
    D_R=3-\frac{(2R)^\nu}{N}
          \int_0^\infty (1-e^{-t/(2R)})t^\delta g(t)dt
                           +O(R^{-\delta}) .
       \quad}                                                       \tag{3}
$$
所以 $D_R\le 3+o(1)$。这是一项真正的上界，未假设余项有界或整锥剩余谱有二阶矩。还可用 (3) 得
$$
 \bar k(aR)-\bar k(R)
       \le L\frac{1-a^{-\delta}}\delta R^{-\delta}
            +\frac{3}{8R}(1-a^{-1})+O(R^{-1-\delta}),\qquad a>1 .
$$

现在加用 02 [次阶角能量 (3)–(5)][second]及其全部候选条件。整锥模伸缩相对几何伸缩的剩余谱律记为 $\rho$，平均 $\mu=\int\lambda\,d\rho=c/2$，方差 $V$ 允许正无穷。则
$$
 \boxed{\quad
      \limsup_{R\to\infty} D_R
       \ \le\ 3-\frac2\nu
             \left(\mu^2+\frac{V^2}{V+\nu^2/4}\right).
       \quad}                                                       \tag{4}
$$
$V=\infty$ 时 $D_R\to-\infty$。若 $L>0$，右边严格小于三，因为此时支撑含非固定场，按 03 [抛物线极限 (2)][par]有 $c>0$。

证明。取 $s=2R$，$t=s e^u$，则 (3) 所减积分连同 $s^\nu$ 等于
$$
     \int_\mathbb R w(u)^2\,\frac{t^2 B(t)}{1+t^2}du,\qquad
        w(u)=e^{-\nu u/2}(1-e^{-e^u})^{1/2}.
$$
$B\ge A[\mathbf m]$，分式中的 $t^2/(1+t^2)$ 在每个内紧窗趋一。将 $w$ 乘光滑紧窗 $0\le\chi\le1$ 后，对归一化的 $\chi w$ 用 02 [次阶稿 (5)][second]。令截断趋一，使 $\chi w\to w$ 于一阶二次空间。分部得
$\|w\|^2=\Gamma(\delta)/\nu$，且
$$
    \left|\frac{w'}w\right|
        =\frac12\left|-\nu+\frac{e^u}{e^{e^u}-1}\right|
        \le\nu/2 .
$$
代入即得 (4)。这里用的是一段对数频率上的角能量模方，没有将两个独立角频的弱极限限制到对角。

## 3　次项的逆推

仍设 $L<\infty$。以下三件事等价。

1. $D_R$ 在所有充分大的 $R$ 上有下界。
2. $\int_0^T B(t)dt=O(T)$。
3. 对某一枚非零、实光滑且支在紧正质量带的 $f$，有 $E_s(f)=O_f(1)$。

而且第三条若成立，对每枚这类 $f$ 都成立。由 (3) 取 $t\in[s,2s]$ 即由第一条推出 $\int_s^{2s}B=O(s)$，相加得第二条。反向沿上述 $u$ 轴单位段求和，第二条给每段 $B(se^u)$ 的统一一次积分界，$w^2$ 两端指数降，故得第一条。第二条经[正质量窗 (2)](coneupper.md)推出第三条。反向取 $v$ 绝对值有正下界的一段，得对应固定倍率段的 $B$ 积分上盖，然后几何求和即可。

还有带**精确系数**的双向结论。对任何有限的 $b_*\ge0$，
$$
 \boxed{\qquad
       D_R\longrightarrow 3-2 b_*/\nu
       \quad\Longleftrightarrow\quad
       \frac1T\int_0^T B(t)dt\longrightarrow b_* .
       \qquad}                                                      \tag{5}
$$
此时在第 2 节的 02 额外条件下
$$
               b_*\ \ge\ \int\lambda^2\,d\rho(\lambda).
$$
确实右侧平均收敛给 $B(se^u)du\to b_*du$ 在内紧窗弱收敛。在 02 角能量下界中取任意实单位光滑紧窗，再将窗按对数变量放宽，使导数平方积分趋零，得此结论。

证明 (5)。两边各自先给上面的第二条。令 $d\zeta_s(y)=B(sy)dy$，则 $\zeta_s([0,a])\le C a$ 对每个 $a>0$ 成立，小端用 $B$ 局部有界。在正半轴取任一弱收敛子列，极限记为 $\zeta$。对每个 $q>0$，(3) 在 $2R=s/q$ 所减积分连同 $(s/q)^\nu$ 的极限等于
$$
       q^{-\nu}\int_0^\infty (1-e^{-qy})y^{-1-\nu}d\zeta(y).
$$
这是令 $t=sy$ 后消掉 $t^2/(1+t^2)$。小端 $y<a$ 的误差为 $O_q(a^{1-\nu})$，大端 $y>A$ 为 $O_q(A^{-\nu})$，皆由上述一次累计界分段相加。若 (5) 右边成立，则 $\zeta=b_*dy$，分部即得左边。

反之若 (5) 左边成立，则对所有 $q>0$，
$$
      \int_0^\infty (1-e^{-qy}) y^{-1-\nu}d\zeta(y)
                    = q^\nu b_* \Gamma(\delta)/\nu .
$$
以 $q$ 求导，由 Laplace 唯一性得 $y^{-\nu}d\zeta=b_* y^{-\nu}dy$。每枚聚点相同，再由零端累计界和一处无原子，得 $\zeta_s([0,1])\to b_*$，证 (5)。

## 4　同时恢复所有磁质量窗的第二项

在 (5) 情形，对第 1 节全部实测试还有
$$
 \begin{split}
 \lim_{s\to\infty}
       [E_s(f)-2^\delta\Gamma(\delta)L s^\nu f(0)^2]
     =\|f'\|^2+\frac{b_*-\nu^2}{2}\!
                   \int_0^\infty\frac{b(y)-b(0)}{y^{1+\nu}}\,dy .
 \end{split}                                                        \tag{6}
$$
的确，从质量分辨 (1) 中扣掉首项只须把角频积分内 $b(t/s)$ 换成 $b(t/s)-b(0)$。在 (5) 的证明中对这个窗同样可去小端和大端，它在零处至少一次消失，且在无穷端有界。加回 $\mathcal R(f)$ 即得 (6)。在紧正质量窗上余量就是 $\|v'\|^2+b_*\|v\|^2$。固定场给 $L=0,b_*=\nu^2$，于是 $D_R\to 1+2\delta$，符合固定场的精确导数。

**对唯一性的局限。** 即使每个紧正质量窗补偿能量都有界，现有推论仍允许 $L>0$。正质量窗未测到 (2) 的首项。欲从这项上界排除被磁权看到的流动，需要控制质量窗靠近零端时的代价或直接将 (1) 的有限部分与正矩相消。判据还没有覆盖只由无穷回归测度看到的流动。

[strip]: ../../20261211-ising-c4-03-even-channel/support/strip.md
[par]: ../../20261211-ising-c4-03-even-channel/support/parabola.md
[second]: ../../20261211-ising-c4-02-entropy/ray/moment.md
