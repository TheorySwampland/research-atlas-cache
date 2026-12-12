# 有限精度报告在全部二次目标上一致粗化

采用[梯度余量 (1)–(3)](tail.md)、t16x [完整密度][density]和 t16v [实场下的观测漂移][drift]的候选输入。沿用前稿格胞、面窗 $D$、精度 $0\le b\le M$ 及 $c=\sqrt b$ 的记号。写
$$
    T_{R,b} F=E[F\mid Y],\qquad
    T^{[m]}_{R,b}F=E[F\mid Y(c{\bf1}_U),\,U\text{ 为第 }m\text{ 级方格}].
$$
目标可用全部自旋，二次范数按零场原律计算。与 t16v [面报告 (2)][trace]相较，本页不要求目标有界或离开所测方片。**粗坐标必须随精度改变**，其一格信号是 $X_R(b{\bf1}_U)$，噪声方差是 $\int_U b$。若该质量为零，略去这一格。

## 结论

存在只依赖 $D,M$ 的 $1<q<2$ 和 $p>2$，有
$$
 \boxed{\begin{aligned}
       \|T_{R,b}F\|_2&\le\|F\|_q,\qquad
       \|T_{R,b}F\|_p\le\|F\|_2 ,\\
 \lim_{m\to\infty}\limsup_{R\to\infty}
      \sup_{0\le b\le M}\|T_{R,b}-T^{[m]}_{R,b}\|_{2\to2}&=0 .
 \end{aligned}}                                                     \tag{1}
$$
极限只针对第二行。第一行也给原场回平均后的 $T_{R,b}^*T_{R,b}$ 从 $q$ 到 $p$ 的收缩。$q,p$ 可取共轭。

## 在固定的一段加噪时间作超收缩

只需看 $c$ 乘格胞指标张成的有限信号空间。在正交单位坐标上写信号为 $S$，$S_i^2$ 各自确定。令 $Y_s=S+\sqrt s W$，$\mu_s$ 为其律，$1/2\le s\le1$。任一实场倾斜下 $S$ 的协方差算子范数至多 $L=L_{D,M}$，由[上页](tail.md)的实场行和。则
$$
          \operatorname{Ent}_{\mu_s}(g^2)
                         \le2C\int|\nabla g|^2\,d\mu_s,
                    \qquad C=e^{4L}.                              \tag{2}
$$
具体地以 $S/\sqrt s$ 为信号用[观测漂移论证][drift]，在时间一取终点，再乘 $\sqrt s$。漂移 Lipschitz 常数至多 $L/s$，其 Euler 逼近对标准高斯增量表的 Lipschitz 常数至多 $\sqrt s e^{L/s}$，故平方至多 $C$。对每份逼近复合测试函数，应用标准高斯对数 Sobolev 后取极限即得 (2)。这里的高斯式也可直接由 Ornstein–Uhlenbeck 平滑 $U_t$ 核对，对正有界 $h$ 先加正下界后积分熵导数，得
$$
   \operatorname{Ent}_\gamma(h)
    =\int_0^\infty E_\gamma\frac{|\nabla U_t h|^2}{U_t h}\,dt
    \le\int_0^\infty e^{-2t}E_\gamma\frac{|\nabla h|^2}{h}\,dt .
$$
用 $h=g^2$ 及逼近即可。

记 $f_s=E[F\mid Y_s=\cdot]$，先取有正上下界的 $F$。$\mu_s$ 密度和 $f_s\mu_s$ 密度都解扩散系数 $1/2$ 的热方程。对 $r=r(s)>1$，分部积分给
$$
     \frac d{ds}\log\|f_s\|_{r}
      =\frac{r'}{r^2}
          \frac{\operatorname{Ent}_{\mu_s}(f_s^r)}{E_{\mu_s} f_s^r}
        -\frac{r-1}{2}
          \frac{E_{\mu_s} f_s^{r-2}|\nabla f_s|^2}{E_{\mu_s}f_s^r}.
$$
取 $r'=(r-1)/C$，由 (2) 对 $g=f_s^{r/2}$ 知导数非正。令 $r(1)=2$ 或 $r(1/2)=2$，各用起点的条件 Jensen，得 (1) 首行，其中 $q=1+e^{-1/(2C)}$，$p=1+e^{1/(2C)}$。一般输入先用绝对值，再截断和逼近。全场目标先给出有限信号条件，因报告只通过它取值，仍为同一上盖。

## 只在同协方差高斯下去掉细坐标

写 $P,\Gamma$ 为 $Y$ 的真实律与同协方差高斯律，$H=dP/d\Gamma$。对某个 $\eta>0$，有一致的
$$
             E_\Gamma(H^{1+\eta}+H^{-\eta})\le C_{D,M} .           \tag{3}
$$
常精度 $M$ 的式子由[完整密度的幂界][density]。一般精度把常精度报告乘 $c/\sqrt M$，再补独立的标准噪声乘 $\sqrt{1-b/M}$。此操作对参照律恰给新的同协方差高斯律，对密度是一次条件平均，故 Jensen 给 (3)。$M=0$ 平凡。这里没有拿标准白噪声直接作参照。

当 $|F|\le1$，$m_F$ 和 $\|\nabla m_F\|_2$ 均有确定上盖。于是[梯度余量 (2)](tail.md)的右端趋零时，左端改用 $\Gamma$ 也一致趋零，因为 $E_P H^{-1-\eta}=E_\Gamma H^{-\eta}$。在 $\Gamma$ 下给定粗坐标，余下高斯的协方差在正交补上至多 $1+L$，由高斯条件协方差公式。条件 Poincaré 给
$$
     E_\Gamma|m_F-E_\Gamma[m_F\mid P_{m,c}Y]|^2
            \le(1+L) E_\Gamma\|(I-P_{m,c})\nabla m_F\|_2^2 .
$$
左端的差有界，再由 (3) 把左端换回 $P$。真实的条件均值最小化平方误差，得 (1) 次行对全部 $|F|\le1$ 一致。无限白噪声的写法只需在信号坐标与粗坐标的有限维并空间作此论证。

最后对 $\|F\|_2\le1$，删去 $|F|>B$ 的部分。其 $q$ 范数至多 $B^{1-2/q}$，故 (1) 首行使这一步在后验以及粗后验上都一致可略。先在固定 $B$ 用前段，再送 $B\to\infty$ 即得 (1)。固定的有限精度上界不能在这里随 $R$ 增大。

[density]: ../../20261211-ising-kac-fold/report.md
[drift]: ../../20261211-tangent-uniqueness/entropy/density.md#与实际维数无关的密度幂界
[trace]: ../../20261211-tangent-uniqueness/fk/trace.md
