# 两条真质量热轨道的交叉恒等式

接[保楔谱 (1)–(3)](kkfamily.md)。另用 02 [热核 (1)–(2)][heat]、[逐条二阶矩][orbit]及[内部质量型][internal]，采用[相位稿第 2 节](currenttransport.md)的相位公式。全篇在一枚实际切线上，保留全部上游候选前提。下文 $H=M^2,\ Q_0=h=\Lambda^2$ 仅指内部空间，外部 $Q=b(Y^2+Q_0)$。写 $C=i[H,Q_0]$ 为型，故
$$
            e^{icQ_0} H e^{-icQ_0}=H-c C+4c^2 Q_0.
$$

## 1　可观测的内部压缩

对 $t\ge0,\ n>0$ 定义两个收缩
$$
 \begin{aligned}
   X_n^+(t)&=e^{n e^{-t}Q_0}
             \exp[-(e^t-1)H/(4n)]e^{-n Q_0},\\
   X_n^-(t)&=e^{-ne^t Q_0}
             \exp[-(1-e^{-t})H/(4n)]e^{nQ_0}.
 \end{aligned}                                                     \tag{1}
$$
取 02 热核稿 (2) 的有界延拓。两者满足 $X_n^-(t)=X_{ne^t}^+(t)^*$。沿保楔谱稿同一子网取 $0\le\log n\le N$ 的均匀平均 $\mathcal P_N$，则在 $b>0$ 部分
$$
 \boxed{\quad
      L_t=1_{b}\otimes d_{e^{-t}}\otimes T_t,\qquad
      T_{\pm t}=\mathrm{w\!-\!lim}\ \mathcal P_N X_n^\pm(t).
       \quad}                                                      \tag{2}
$$
这里 $d_\lambda f(Y)=\sqrt{\lambda} f(\lambda Y)$，$T_0=1$。特别 $T_t$ 是正定核，且将内部位置概率的横坐标按同一倍率变换。精确地，若 $G_f=\int f(Y+z)\mu(dz)$，则
$$
     T_t\int f(z)\mu(dz)
            =\left(\int f(e^{-t}z)\mu(dz)\right) T_t
                         \qquad(f\in C_b(\mathbb R)).
$$

证明 (2)。对 $t>0$，保楔谱稿 (1) 的 $V_n(t)$ 在 $\log n$ 上有宽 $\pi$ 的上条带收缩延拓，见 02 热核稿 (2) 前。故对任一矩阵元沿 $[0,N]$ 作平均，可以改沿 $[0,N]+i\pi/2$，误差至多 $\pi\|x\|\|y\|/N$。在中线的 $b$ 纤维，横向因子为
$$
         d_\lambda\exp[-\lambda(1-\lambda) k^2/(4nb)],
                            \qquad\lambda=e^{-t},
$$
用 02 热核稿的配方即得。内部因子恰为 $X_{nb/\lambda}^+(t)$。横向热乘子强趋于一，而内部乘子平均中常倍率 $b/\lambda$ 不影响极限。可先取横向及内部乘积向量，$b$ 限在正紧段，此时端点误差一致。这样在 $L_t$ 已有弱极限的同一子网上，任一内部配对也有弱极限，得第一式。负号由伴随及常倍率平移得。用保楔谱稿 (3) 测试外槽取 $d_{e^{-t_j}}^*x$ 的同一单位向量，给 $T_t$ 的正定性。用[变换稿 (2)](kkmarkov.md)先得到 $G_f$ 的交织，再用 $Y$ 的连续性取 $Y=0$。

## 2　两份热参数的精确比较

令 $s=+1,-1$ 对应 (1) 的 $+,-$。固定 $x$，写 $v_n(r)=X_n^s(r)x$。则
$$
 \begin{aligned}
   \mathscr D_n^s(t;x)&:=\|x\|^2-\|v_n(t)\|^2
      =\frac1{2n}\int_0^t e^{sr}\|M v_n(r)\|^2dr ,\\
 \langle v_n(t),v_m(t)\rangle
      &=\|x\|^2-\frac{n^{-1}+m^{-1}}4\int_0^t
                      e^{sr}\langle Mv_n(r),Mv_m(r)\rangle\,dr .
 \end{aligned}                                                     \tag{3}
$$
因而有
$$
 \boxed{
 \begin{aligned}
  \|v_n(t)-v_m(t)\|^2+
       (\sqrt{\mathscr D_n^s(t;x)}-\sqrt{\mathscr D_m^s(t;x)})^2
     &\le 4\sinh^2\!\big(\tfrac14\log(n/m)\big)
                        \sqrt{\mathscr D_n^s(t;x)\mathscr D_m^s(t;x)} .
 \end{aligned}}                                                    \tag{4}
$$
此式比较同一路径上不同强度，非把实际场的尺度换元当作固定场的单位变换。

**域的处理。** 先令 $x$ 有紧长度支撑。对每个 $r>0$，(1) 在真长度紧段上热时间求导、以型测试，给
$$
                v_n'=-\frac{e^{sr}}{4n}H v_n-\frac{si}{4} C v_n .   \tag{5}
$$
例如正号用 $b=ne^{-r}$，共轭后 $e^{bQ_0}H e^{-bQ_0}=H+ib C-4b^2 Q_0$，最后一项与 $b' Q_0$ 相消。此处实指数共轭仅在长度紧段内用，取平尾截断后由二重交换或局部乘子式得到。负号取 $b=ne^r$ 相同。

说明怎样撤去截断。负号在 $r>0$ 的紧段上因输出带负指数，普通范数、$M$ 图、全部长度矩都有界。正号先取 $x$ 的支撑 $\Lambda\le R$。在任意 $0<r_0\le r\le r_1<\infty$ 上，热时间 $d=(e^r-1)/(4n)$，输出指数 $b=ne^{-r}<1/(4d)$ 且有正余量。由热核稿 (1)，$\Lambda>L>R$ 的未乘指数热尾至多 $\|x\|\exp[-(L-R)^2/(4d)]$。故乘上 $e^{bQ_0}$ 后仍有一致 Gaussian 尾。要取热导数可对 $d$ 作局部复化。具体地，[热核稿](../../20261211-ising-c4-02-entropy/heat.md)的实热界蕴含
$$
 \|\mathbf1_{\Lambda>L} e^{-zH}\mathbf1_{\Lambda\le R}\|
       \le\exp[-(L-R)^2\Re(1/z)/4]\quad(\Re z>0).
$$
对任意单位矩阵元，在 $w=1/z$ 变量乘 $e^{(L-R)^2 w/4}$，正实轴及虚轴上模不超过一，象限内增长至多一次指数，由 Phragmén–Lindelöf 得此界。Cauchy 即给热导数尾。用[实热稿 (2)](coneflow.md)的乘子平方公式，对相差的两个长度截断估计 $M$ 图范数，遂得 (5) 在 $[r_0,r_1]$ 可用两条轨道互测。$C$ 的两项因对称精确抵消。向零端延伸时，$v_n(r)\to x$ 由有限长度测试的弱收敛及收缩性。先积分同参数式再用 Cauchy–Schwarz 即可送 $r_0\downarrow0$。一般 $x$ 由紧长度逼近，第一式用于初值之差给带权 $M$ 图下的二次积分收敛，故 (3) 对所有初值成立。最后按第二式展开平方并用 Cauchy–Schwarz 得 (4)。

## 3　非退化和全群的充分条件

只要有一份实际切线、一枚非零内部向量 $x$ 和一个 $s,t$，$t>0$，使
$$
           \int_1^\infty \sqrt{\mathscr D_n^s(t;x)}\,\frac{dn}{n}
                                               <\infty ,            \tag{6}
$$
其 $T_{st}$ 即在 $x$ 上保范，因而相应径向通道不可能只是真空投影。可把 (6) 换成二幂参数上的可和性，或更具体地，只要求对某 $\eta>0$，
$$
        \int_0^t\|M X_{2^j}^s(r)x\|^2dr
                              \le C 2^{j(1-\eta)} .
$$
证明中，(4) 给非零两损失的平方根之比在
$[e^{-|\log(n/m)|/2},e^{|\log(n/m)|/2}]$ 内，若其中一次为零则另一次亦零。因此积分与级数等价。对 $n,m$ 在相邻二幂之间，向量差也至多常数乘左端损失的平方根。又每一损失随终点时间非降，于是 $X_n^s(r)x$ 在整个 $[0,t]$ 上一致强收敛，极限保范。由 (2) 正是 $T_{sr}x$。

若同一个 $t>0$ 在稠密内部向量集上对两个符号均有 (6)，则在整个空间得到强连续酉群 $L_r$，它向双侧实现前篇的全部剖面交织。确实局部强连续来自 (1) 的强连续和上述一致收敛。在 $[-t,t]$ 上 $T_r,T_{-r}=T_r^*$ 都是等距，故 $L_r$ 酉。现在用[保楔谱稿 (4)](kkfamily.md)知扩张中原空间在这些小时间上约化，所以对全部时间约化。

**实际门槛。** 目前 (3) 给出的上盖是 $O(n)$，在每一枚向量和两个符号上成立。若某单向通道在非真空部分全退化，则对该符号每个非零 $x$，上述平方根二幂和都必须发散，连任意小的严格幂增益都不允许。此处尚未由原格取得这个增益。且通道非退化本身仍不推出 C。

[heat]: ../../20261211-ising-c4-02-entropy/heat.md
[orbit]: ../../20261211-ising-c4-02-entropy/review/orbit.md
[internal]: ../../20261211-ising-c4-02-entropy/review/internal.md
