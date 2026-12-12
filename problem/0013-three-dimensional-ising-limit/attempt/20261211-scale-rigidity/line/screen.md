# 一份平面硬段与其镜像的正谱

采用 t16x [段表展开 (4)][stack]及其 t16v [硬钉外律 (1)–(4)][hard]、[单面重建][plane]等候选输入。此页保留平面内所有目标位置，只用一组原格事件的镜像范数。与[同半径圆环组](select.md)相比，这里不必先构造孤立闭曲线的自费用。

## 数据

令 $D$ 为水平面内有限非空的等长水平线段并，长度、中心坐标均可取有理，要求不同线段在两个面坐标上的投影均互离。令 $D_t$ 为沿面法向移到高度 $t>0$ 的整份表。对实际切线 $X$，记
$$
     H_X(D,t)=\lim_{R\to X}
           \log\frac{\Pr(+D^{(R)},+D_t^{(R)})}
                    {\Pr(+D^{(R)})\Pr(+D_t^{(R)})},
           \qquad M_X(D,t)=e^{H_X(D,t)}-1 .                         \tag{1}
$$
$R\to X$ 表沿任意取到 $X$ 的宽度列，$D^{(R)}$ 按原格取整，两份完全相同只作层数平移，$n/R\to t$。由[硬钉外律][hard]或者[常线软硬 (4)][pair]，两份互离小段及一整份表的各边际相互作用均有唯一极限。故 (1) 存在且对 $X$ 连续，与磁单位无关。记 $T_s$ 为[圆环判据](select.md)的对数伸缩流，则
$$
                H_{T_s X}(D,t)=H_X(e^s D,e^s t).
$$

存在非零正测度 $\mu_{X,D}$ 支在 $(0,\infty)$ 使
$$
 \begin{aligned}
       M_X(D,t)&=\int_0^\infty e^{-tp}\,d\mu_{X,D}(p),\\
       M_X(D,t)&=C_X(D)^2 K_X(t)\,[1+O_D(t^{-\eta})]
                                      \qquad(t\to\infty),           \tag{2}\\
       -t\partial_t H_X(D,t)
           &=\frac{\int t p e^{-tp}\,d\mu_{X,D}(p)}
                            {1+\int e^{-tp}\,d\mu_{X,D}(p)}>0 .
 \end{aligned}
$$
$C_X(D)$ 为硬钉磁荷。证明时在原格将 $+D^{(R)}$ 的指标除以概率再减一，所得层函数的正时间自相关恰为 (1) 的未取对数之比减一。层转移为正谱收缩，见[重复截面][strip]。在正乘子上用 $p=-R\log\xi$ 换元，原点乘子对正间隔没有贡献。在每个正间距 $t$ 有一致上盖，由 t16v [分块比较][mix]；在 $t/2$ 的上盖给乘上 $e^{-tp}$ 后的紧尾，实际取整误差由夹逼消去。任一子极限都由全部正间距的 Laplace 变换确定。

第二式由[有号首项 (1)–(2)][rank]在两端先投至围住整张表的固定比例盒壁，再用尺度 $t$ 上的两层缓冲。具体地，单端归一权减一的磁系数是 $C_X(D)$，减同磁系数的中心磁腿后余项有零磁荷。在距离 $t/4$ 的壁上，该余项的上确界至多 $C_D g_X(t)t^{-\eta}$，中心磁腿本身至多 $C g_X(t)$。可在原格用真实单端系数精确消去，再取切线极限。对两壁作乘积得到第二式，正荷下界可用表中的任一段。[有号首项][rank]的上确界在此用其对任意壁事件的相对误差。故无原点谱原子，且正谱非零，导数公式成立。

## 镜像资料分离场律

若两条归一切线 $X,Y$ 对每个 $D$ 和每个 $t>0$ 都有相同 (1)，则 $X=Y$。此处甚至只需 $t$ 在任一有内点的固定区间上，由 (2) 的解析性。证明取 $k\ge2$ 偶数、互异有理中心 $x_i$，两坐标分别两两不同。取足够小的共同正有理长度 $\delta$，各中心放一段。对子表 $I$ 记其并为 $D_I$，空表 $H=0$，则
$$
 \begin{aligned}
  &\sum_{I\subset[k]}(-1)^{k-|I|}H_X(D_I,t)\\
  &\qquad=q_X(\delta)^k
       \left[\sum_{\emptyset\ne J\subsetneq[k]}
           \kappa_{k,X}\big((x_i,t{\bf1}_{i\in J})_{i=1}^k\big)
                                     +O_{\mathbf x,t}(\delta^\epsilon)\right].
                                                                    \tag{3}
 \end{aligned}
$$
$q_X(\delta)$ 是单段磁荷。使用[段表证明 (4)][stack]的同一小多圆盘，把各段及镜像共 $2k$ 份归一因子同时展开。参数的交错和要求每对镜像标签至少出现一次。单面边际除法又去掉只出现在一侧的项，故最低阶恰以每对只选一枚且两侧非空的方式求和。其余项只多同样的正幂误差。盒间分离在固定 $t>0$ 上使用，允许三维分离点，完全不必先把两个位置送到同一面。

先取 $k=2$ 固定一个点距及 $t>0$，由核严格正知 $q_X(\delta)/q_Y(\delta)$ 有正极限。再变动点距和 $t$ 得全部二点成比例，探针单位使比例为一。各个 $k$ 先送 $\delta\to0$，再送 $t\downarrow0$，于是 $(2^k-2)$ 倍的平面累积量相同。分离连续性、面上 Wick 可积性和[单面重建][plane]给出全律。

## 两份非负的间距费用

对每个固定 $a>1$，改变间距的费用有严格正的谱式
$$
        V_X(D,t;a)=H_X(D,t)-H_X(D,a t)
             =\int_t^{at}
                  \frac{\int p e^{-s p}\,d\mu_{X,D}(p)}
                            {1+\int e^{-s p}\,d\mu_{X,D}(p)}\,ds .
$$
写 $U_X(D,t;a)=H_X(aD,a t)-H_X(D,a t)$，则整体伸缩增量为 $U_X-V_X$。$U_X$ 未必由集合包含给出非负；对非嵌套表，只需取 $D^*=D\cup aD$，将 $U_X$ 写成
$$
      [H_X(D^*,a t)-H_X(D,a t)]
            -[H_X(D^*,a t)-H_X(aD,a t)] .                           \tag{4}
$$
两项都非负，由 FKG 逐站加正钉并比较另一侧有无正场时的磁化。并表有交叠时按区间并处理，极限由硬钉传递。

按[圆环判据的游走论证](select.md)，在相同的 c4-10 [首次退出][exit]及其上游输入下，完整 C 等价于对每个 $D$ 与 $a=2,3$ 分别存在一个符号 $\epsilon_{D,a}$ 使
$$
        \boxed{\quad
           \epsilon_{D,a}[U_X(D,1;a)-V_X(D,1;a)]\ge0
                                  \qquad(X\in\mathcal K) .\quad}      \tag{5}
$$
理由是只看 $H_X(D,1)$ 沿整条尺度流的值，已经能以有理的 $t$ 和 $D/t$ 复原所有 (3)。正轴连续性补任意 $t$。同两倍率的有界单调与严格分离完全照搬。所缺估计是 (5)。在单张表上两边都有限，(4) 的逐项非负没有给出该方向。

[stack]: ../../20261211-ising-kac-fold/filament/stack.md
[hard]: ../../20261211-tangent-uniqueness/field/cube/hausdorff.md
[plane]: ../../20261211-tangent-uniqueness/fk/single.md
[pair]: ../../20261211-ising-kac-fold/filament/pair.md
[strip]: ../../20261211-tangent-uniqueness/field/cube/strip.md
[mix]: ../../20261211-tangent-uniqueness/box/posterior.md
[rank]: ../../20261211-tangent-uniqueness/higher/signed.md
[exit]: ../../20261211-ising-c4-10-replica-coupling/hinge/exit.md
