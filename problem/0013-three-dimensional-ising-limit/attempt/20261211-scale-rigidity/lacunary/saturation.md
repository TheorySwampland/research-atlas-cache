# 自由变分取等即为尺度固定

在同一增广网，采用[单磁约化 (1)–(2)](reduce.md)、[形状独立 (1)–(3)](shape.md)、[剪切留隙的正则性 (1)–(5)](regularity.md)、[出射波 (1)–(6)](outgoing.md)，以及 02 [截锥模酉平均 (2)][chord]、[整锥真空支撑与乘积归纳][axis]、[整锥单磁约化 (1)–(3)][rigid]在[增广网的适用说明][graph]和各自的候选输入。这里去掉 $w$ 为幂、整锥标准或磁谱绝对连续的先设。没有证明任一未知切线真的取等。

## 判据

固定题定模型的任一实际切线 $X$。采用[零质量截断](ims.md)中的全重数局部调和初值条件及磁标定 $\kappa>0$，但不限定初值须从某个有界历史列得到。令 $d\|C_{\le S}\|^2=w(S)dS$，记
$$
      n_X(t)=\int\frac{t^2}{m^2+t^2}d\rho_X(m),\qquad
      D_w(t)=\min_{\mathcal D_w\ni g,\ g(0)=1}
                     \int_0^\infty (|g'|^2+t^2|g|^2)w\,dS .
$$
则
$$
 \boxed{\begin{gathered}
         X\text{ 的整场尺度固定}\\
         \Updownarrow\\
         \exists\,C\text{ 满足上述条件},\quad
         \exists\, t>0,\qquad n_X(t)D_w(t)=\kappa^2 t^2 .
        \end{gathered}}                                             \tag{1}
$$
对每一份使右侧成立的 $C$，必有 $K_X(s)=s^{-1-2\delta}$ 和
$$
       w(S)dS=\left(\frac{\kappa}{c_d}\right)^2d\rho_d(S),
                \qquad d=1+2\delta,\quad
        \delta\in[\alpha-1/2,\beta-1/2],
                                                                    \tag{2}
$$
使用[Bessel 试探 (2)](bessel.md)的 $c_d,\rho_d$。故对非固定 $X$，任一份在该切线上满足输入的 $C$ 和每个 $t>0$ 都有严格正差。此处还没有与所有此类 $C$ 共同的严格下界。

## 在一个变动的长度标架读整锥

设右侧成立。$\mathcal K_1=\operatorname{Ran}I=\operatorname{Ran}W$ 约化 $M,\Lambda$。把内部质量 $M$ 和长度 $\Lambda$ 的两个实参数群写作
$$
           U_r=e^{irM^2}e^{i\Lambda^2/(4r)},\qquad r>0.
$$
记 $E$ 为未来整锥的标准部分在内部空间上的投影，$D_m$ 是在标准正质量部分剥掉外部伸缩后的模生成元，照 02 [两参数平均 (2)][chord]。该式从截锥模生成元出发，不先设 $E=1$。令 $a(x)$ 为支在正紧段的概率密度。对任一 $h=If\in\mathcal K_1$，
$$
     \lim_{T\to\infty}\left\|\int a(x)U_{Tx}^* h\,dx\right\|^2
                  =\left\|\int a(x)e^{-i\log(x)D_m}E h\,dx\right\|^2 .
                                                                    \tag{3}
$$
这正是在双参数式的左右槽取同一输入，权为 $a(x)a(y)$。单磁谱本身不含零质量。

在 (3) 左边的积分外施以酉变换 $\mathcal D_T\sqrt w\, W^*$，采用[出射波稿](outgoing.md)的符号。因每份 $U_{Tx}^*h$ 仍在 $\mathcal K_1$，对每个 $x>0$ 该变换后的向量在 $L^2(dp)$ 中强趋于
$$
               x^{-1/2}G_f(p/x),\qquad
           G_f(p)=\sqrt{2\pi}e^{-i\pi/4} A(p)b(p) f(p) .
$$
这是该稿 (2) 取 $t=Tx$ 后再作相对倍率 $1/x$ 的伸缩。$\|G_f\|=\|h\|$，在 $x$ 上可用常范数支配。于是 (3) 右边等于
$$
                 \left\|\int a(x)x^{-1/2}G_f(\cdot/x)\,dx\right\|^2 .
$$
取 $a$ 集中到一，由两边的强连续性得 $\|Eh\|=\|h\|$。因此整条 $\mathcal K_1$ 都属于标准部分。

再用双参数平均，给任意紧支于正象限的可积权 $A_0(x,y)$，
$$
           \int A_0(x,y)e^{i\log(x/y)D_m}h\,dx\,dy
                                           \ \in\ \mathcal K_1 .
$$
确实在极限前每个 $U_{Tx}U_{Ty}^*$ 保持此空间。将权集中到任意 $(e^s,1)$，得 $e^{isD_m}\mathcal K_1=\mathcal K_1$。刚才仅在极限后使用普通模参数的强连续性。

还原外部 $b,k$ 坐标，全部实时间单磁真空波的复闭张成属于整锥标准部分。由 02 [真空支撑与乘积归纳][axis]及[增广网说明][graph]，真空对未来整锥分离。外部伸缩因子独立于内部标签，因而整锥模群约化整个单磁空间。由 02 [整锥单磁约化 (1)][rigid]得实际 $X$ 的全场尺度固定。此处不把磁场网的截锥模算子与增广网的截锥模算子认同。

## 密度的恢复与反向

现已知 $X$ 固定，滑动幂给某个上述 $\delta$。先仍用原来使右侧成立的 $C$。由[正密度 (4)](density.md)和[单磁约化](reduce.md)，
$$
       Wg_t=\kappa V_t/n_X(t),\qquad
       0\le1-g_t(S)\le D_w(t)\int_0^S w^{-1}.
$$
$t\downarrow0$ 时 $D_w(t)=\kappa^2t^2/n_X(t)\to0$，故 $g_t\to1$ 在各长度紧段一致。这给
$$
          \nu([0,S])=\lim_{t\downarrow0}
               \frac{\kappa^2}{n_X(t)^2}
                 \|\mathbf1_{\Lambda\le S}V_t\|^2 .
$$
在固定切线中，改长度单位 $1/t$ 保持同一模型，$V_t$ 的长度分布改成 $V_1$ 的分布乘 $t^{2\delta}$，新长度是 $t\Lambda$。又 $n_X(t)=t^{2\delta}n_X(1)$，故把 $tS$ 代为新参数得 $\nu([0,S])=S^{2\delta}\nu([0,1])$。由[单磁约化末段](reduce.md#零端的谱唯一性)，Bessel 试探正是自由极小元，故由[Bessel 试探 (2)](bessel.md)得 (2) 及精确交织。

反过来，仅设 $X$ 为整场固定点。用 t16w [固定切线的双向长度交织][fixed]及主端[参考长度变换](../sphere/average.md#一次-cauchy-及其取等)。写 $\mathcal B_d$ 为 $L^2(d\rho_d)$ 中参考质量到参考长度的酉 Hankel 变换，核为 $c_d^{-1}{}_0F_1(\delta;-m^2 S^2/4)$。定义
$$
           C_L=\frac{\kappa}{c_d}\, I\mathcal B_d^*
                                        \mathbf1_{[0,L]} .
$$
这些长度截断相容且范数按 $L^\delta$ 增长。对偶 Schwartz 窗 $\phi$，由 Hankel 反演在零点取值给 $\langle I\phi,C\rangle=\kappa\overline{\phi(0)}$。例如先对 $e^{-a m^2}$ 用参考 Gaussian 公式，再对 $a$ 求任意阶导数，偶 Hermite 展开在偶 Schwartz 拓扑稠密。配对的连续性可由余弦原像单位段分片、[单磁长度支撑][scalar]及 $C_L$ 的多项式上盖得到。

对紧长度向量 $v$，其磁投影也有同样的紧长度支撑，磁正交补在任何 $\phi(M)$ 下仍与全部 $C_L$ 正交。在磁部分 $I^*v$ 是紧长度函数的逆 Hankel 变换，光滑偶且在实轴上各阶导数至多多项式增长。确实对核求导后用 $\;{}_0F_1(\delta+j;-u^2/4)$ 的有界余弦平均表示于 $j\ge1$，$j=0$ 从一阶积分即可。因此 $\phi\,I^*v$ 为偶 Schwartz 窗，零点值相乘，得[全重数调和条件](ims.md)。其径向 $W=(\kappa/c_d) I\mathcal B_d^*$，由参考 Gaussian 公式对热时作 Laplace 积分，
$$
        \mathcal B_d r_t=(n_X(t)/c_d) f_t
$$
使用[Bessel 试探](bessel.md)的 $r_t,f_t$。故 $W f_t=\kappa V_t/n_X(t)$，由[最小能量 (5)](ims.md)得右侧。

## 范围

若对每枚实际切线能构造一份上面的初值取等，结合[固定点选择][select]，即得题面 C 的全正实格距、全部混合矩与任意其它正确定单位的非零弱极限唯一至正常数。反向只需同一原格量词归约和本页的固定点构造。该等价不要求指定纯幂归一。仍缺一般切线上的取等。若只对某一份历史极限检测，正差仅在那一份初值上读，不能用固定切线上存在取等初值来断言所有历史极限都取等。

用于整锥的 02 两参数稿、增广网说明和约化稿的 Git blob 分别为 9cc28c17e673、07e420050e44、b9716f93e2a7。正则性稿的 t16w 留隙、两预解式及零转移稿依次为 6e0140255ca6、a1ba39143291、3962ff5e5761。均为候选依赖。

[chord]: ../../20261211-ising-c4-02-entropy/ray/chord.md
[axis]: ../../20261211-ising-c4-02-entropy/axis.md#由单场波得到真空分离
[rigid]: ../../20261211-ising-c4-02-entropy/glide/reduce.md
[graph]: ../../20261211-ising-c4-02-entropy/ray/graph.md#网的选择
[fixed]: ../../20261211-conformal-locality/light/fixed.md#双向长度交织
[scalar]: ../../20261211-conformal-locality/light/scalar.md
[select]: ../../20261211-conformal-locality/light/selection.md#回到全部正实格距
