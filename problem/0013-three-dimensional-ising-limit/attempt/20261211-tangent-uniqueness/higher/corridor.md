# 完整环带中任意两侧铁磁图的磁投影

令 $Q_s=Q_s(o)$ 为最大范数格盒，$q_s=G(se_1)$，$h_z=G(o,z)$。本页用[全尺度平方泡界](bootstrap.md)及其正臂推论。常数不依赖环带内外的有限图、边强或源点。全格极限和硬接线取在有限图估计之后。

## 结果

在 $r<|z-o|_\infty<R$ 的每个站，要求其全部关联键恰为原三维临界最近邻键，含连接到 $\partial Q_r,\partial Q_R$ 的键。两侧分别可接任意有限零场铁磁图，允许改变边界层内的键，两侧之间不得走环带以外的捷径。称总图为 $T$，写 $Q=G_T$。以下 $a,c$ 在内侧，$b,d$ 在外侧，包括各侧边界层。假设 $R/r$ 大于固定常数。

**分离。** 对 $ab,cd$ 两份有源电流，在两对源都可达时，
$$
 \Pr_T^{ab,cd}(\text{两根分离})\le C(r/R)^\gamma                     \tag{1}
$$
其中 $\gamma>0$ 一致。重合源端的分离概率为零。

**相对秩一。** 对全部端点，
$$
 |Q(a,b)Q(c,d)-Q(a,d)Q(c,b)|
       \le C(r/R)^\gamma Q(a,b)Q(c,d).                              \tag{2}
$$
若其中一对不可达，两边乘积同时为零，因为中间环带连通。条件于任一可达端点，另一侧的二点轮廓因此在一致相对误差内与具体取点无关。

**两侧可分开的系数。** $T^0$ 表示保留外侧、将内侧换回原格完整盒的图。$T^\infty$ 表示保留内侧、将外侧换回原无限自由格的图。记
$$
 H_b=G_{T^0}(o,b),\qquad
 \lambda_a=\lim_{|y-o|_\infty\to\infty} \frac{G_{T^\infty}(a,y)}{G(o,y)} .
$$
极限存在。可达时 $\lambda_a>0$，且缩小同一个 $\gamma>0$ 后，
$$
 \boxed{\qquad Q(a,b)=\lambda_a H_b\,[1+O((r/R)^\gamma)] .\qquad}     \tag{3}
$$
任意幅度的内、外非负场分别连到单独的鬼点，就是这种图的例子。两侧系数各自由本侧图和齐次填充决定。以下先证明长磁腿的粗比较和稀疏壳下尾，再说明[幂融合](power-fusion.md)中需要更换的估计。

## 环带内的比较

下文使用[内点 Harnack](../harnack/local.md)及其[任意外部延拓](../harnack/extension.md)，包括[完整内盒的一致连续模](../harnack/modulus.md)。在 $T^0$ 中，对 $W=Q_r$ 记 $m_W^0$ 为钉正 $W$ 后的磁化。取充分大的通用常数 $M$，$Mr\le s\le R/M$，称 $s\le |z-o|_\infty\le2s$ 为 $s$ 壳。由延拓稿 (5) 证明中的单盒接线比较及 (2)，
$$
 m_W^0(z)\le C q_s/\sqrt{q_r},\qquad
 |G_{T^0}(z,w)-G(z,w)|\le C q_R \quad (z,w\in Q_{R/2}).             \tag{4}
$$
其中第一式只用于 $z$ 在 $s$ 壳。第二式的范围为整个所示内盒。

另有 $m_W^0(b)\le C H_b/\sqrt{q_r}$。事实上，取充分大的固定 $\Lambda$ 和 $F=\partial Q_{\Lambda r}$，令 $M$ 充分大容下此壳及完整缓冲。由 (4) 有 $\max_F m_W^0\le C q_{\Lambda r}/\sqrt{q_r}$，$\min_{F\times F}G_{T^0}\ge c q_{\Lambda r}$。在 $W$ 接线后的图中，$i\in F$ 到 $b$ 的二点至多为 $G_{T^0}(i,b)+m_W^0(i)m_W^0(b)$，由 GHS，且首项由内点 Harnack 至多为 $C H_b$。代入[分隔式 (5)](../core/barrier.md) 得
$$
       m_W^0(b)\le C H_b/\sqrt{q_r}
                    + C(q_{\Lambda r}/q_r)m_W^0(b) .
$$
选 $\Lambda$ 使末项可吸收，常数均与 $\Lambda$ 无关。

对 $W$ 外的两站 $z,w$（允许 $w=b$），$Q(z,w)$ 与 $G_{T^0}(z,w)$ 都介于完全删去 $W$ 及将 $\partial Q_r$ 全接线所得的二点之间。这两个极值的差至多为 $m_W^0(z)m_W^0(w)$，因为接线后的偶矩也等于钉正后的偶矩，补图上的截断二点由 GHS 上盖于无场补图。故取 $s\le t$、$z,w$ 分别在 $s,t$ 壳，有
$$
 \begin{aligned}
 |Q(z,w)-G(z,w)|&\le C\left(q_R+q_s q_t/q_r\right),\\
 |Q(z,b)-G_{T^0}(z,b)|&\le C(q_s/q_r)H_b .                          \tag{5}
 \end{aligned}
$$
第一式在同壳给出全壳二点下界 $c q_s$、行和上界 $C s^3 q_s$ 和平方行和上界 $C s^3q_s^2$，末项用到了全尺度平方泡界。若 $s\ge Dr$、$t\le R/D$、$t\ge Ds$ 且 $D$ 充分大，则原格[相对梯度](fusion.md)和 $q_t/q_s\lesssim s/t$ 给出
$$
              Q(z,w)=h_w(1+O(D^{-1})).
$$
第二式与完整内盒的一致连续模给
$$
        Q(z,b)=H_b(1+o_D(1))\qquad (Dr\le s\le R/D),               \tag{6}
$$
其中 $o_D(1)\to0$ 对全部图和半径一致。只要 $M$ 充分大，原来 $M$ 范围内有常数比较。

对 $a$ 到 $z$ 的腿，利用有限个相交的完整小盒绕 $s$ 壳作 Harnack 链，得 $\max Q(a,z)\le C\min Q(a,z)$。具体可取小盒半径 $\lfloor s/(20L)\rfloor$，$L$ 为内点 Harnack 的放大倍数，$M$ 取大到使这些盒以及放大盒容于完整环带，沿壳面的格路径以固定小于盒半径的步长相接，所需盒数有通用上界。于是由 $\partial Q_s$ 的[分隔式 (5)](../core/barrier.md)，$g=Q(a,b)\le C Q(a,z)H_b/q_s$。反向在[二访式 (4)](../harnack/local.md) 中取两端 $a,b$、权为 $s$ 壳指标。用同壳行和与两腿的 Harnack 比较，得 $Q(a,z)H_b\le C q_s g$。可达情形置 $F=g/H_b$，即有
$$
                         Q(a,z)\asymp F h_z.                        \tag{7}
$$

## 稀疏壳上的访问

取各 $s$ 壳上任意单站质量至多 $C_0/s^3$ 的概率 $\nu_s$，在 $ab,0$ 电流中令 $K$ 为源的完整分量，$X_s=\sum_z \nu_s(z)\mathbf1_{\{z\in K\}}/h_z$。对任意 $\epsilon\in(0,1)$ 存在 $D_0,c_\epsilon>0$，对 $D\ge D_0$ 和
$$
 s_1\le R/D,\qquad s_{i+1}\le s_i/D,\qquad s_k\ge Dr
$$
有
$$
              \Pr_T^{ab,0}\!\left(\sum_i X_{s_i}<(1-\epsilon)k\right)
                          \le e^{-c_\epsilon k}.                    \tag{8}
$$
这里 $C_0$ 固定。本节给出与[完整内盒稿](../harnack/modulus.md)的衔接，特别处理内侧不再齐次后产生的比例 $F$。

### 粗下尾

按半径从大到小取 Poisson 标点，均值为 $u\nu_s(z)/h_z$，$0<u\le1$。在普通双无源试验中删尽已触标分量，第 $i$ 次后余图为 $T_i$，$T_0=T$。记
$$
     g_i=G_{T_i}(a,b),\qquad p_i=E g_i/g=E^{ab,0}_T e^{-u\sum_{j\le i} X_{s_j}} .
$$
删去端点时二点补零。等号由[完整删簇式](../../20261211-critical-magnetic-path/paper/reflection.tex)直接给出。

取固定大 $B$。若早先删除没有碰到内侧或半径 $B s_i$ 内的格点，$T_{i-1}$ 仍有从 $r$ 到 $B s_i$ 的完整环带。对任一早先步骤 $j<i$ 的标点，无论前面有何删除，其普通双无源分量碰到这个目标的条件概率至多为
$$
                         C_B q_{s_j}^2 /q_{s_i}.
$$
由[接线平方比较](../core/hit.md)先接线再恢复原图，内侧全部顶点和 $B s_i$ 以内的格点一经接线，恰等于 $T^0$ 上的完整盒接线，故可用 (4) 的第一式并取 $D$ 足够大。该步标点的均数至多 $C u/q_{s_j}$。用 $g_{i-1}\le g_{j-1}$，若已知前面 $p_j\ge\lambda p_{j-1}$，则第 $i$ 步开始时坏余图的加权质量至多
$$
      E[(g_{i-1}/g)\mathbf1_{\rm bad}]
            \le C_B u p_{i-1}\sum_{l\ge1}(\lambda D)^{-l}.            \tag{9}
$$
在好余图且 $g_{i-1}>0$ 时，由 (5)–(7) 对该图的一访、二访式得 $c\le E X_{s_i}\le C$ 与 $E X_{s_i}^2\le C$。此处 $B,D$ 只须先大于通用常数，因而 $c,C$ 可一致选取。取 $\lambda=e^{-C}/2$，再增大 $D$ 使 (9) 至多 $u p_{i-1}/2$。Jensen 给 $p_i\ge\lambda p_{i-1}$，闭合归纳。取固定小 $u>0$，由 $e^{-ux}\le1-ux+u^2x^2/2$ 还得 $p_i\le(1-cu/4)p_{i-1}$。所以有固定 $\alpha,c'>0$ 使 $\Pr(\sum_iX_{s_i}<\alpha k)\le e^{-c' k}$。任何子列均可使用。

### 把壳均值推到一

对每个所选半径定义
$$
                A_s=\sum_z \nu_s(z)\frac{Q(a,z)}{F h_z}\asymp1 .
$$
若 $s<t<v$ 是三个选中的半径，(5)–(7) 和一访、二访、三访给
$$
 \begin{aligned}
 E X_s&=A_s+o_D(1),& E X_s^2&\le C,\\
 E X_s X_t&=A_s+o_D(1),&
 E X_s X_t X_v&\le A_s+o_D(1).                                    \tag{10}
 \end{aligned}
$$
二访的未归一权介于 $Q(a,z)Q(z,w)Q(w,b)$ 和该项加反序项之间，$z,w$ 分属 $s,t$ 壳。这是从一访积中扣去删 $w$ 簇之后的同一乘积期望，再只保留第二因子的下降，详见[完整内盒稿的二访下盖](../harnack/modulus.md)。反序项相对 $g h_z h_w$ 至多 $C q_t/q_s$。三访时再取 $i$ 在 $v$ 壳，将四标 $b,z,w,i$ 换色，丢去全访要求后，未归一上界是两个四点的乘积。Wick 给这两个因子至多
$$
 \begin{aligned}
   &Q(a,z)h_i(1+C/D),\\
   &h_w H_b(1+o_D(1)).
 \end{aligned}
$$
首项其余配对用 $Q(a,w)\lesssim F q_t,\ Q(a,i)\lesssim F q_v$，比 $F h_z h_i$ 各省 $O(D^{-1})$。第二项其余配对各含一枚 $O(q_v)$ 的壳间腿。故 (10) 成立，主项由三个半径中最小者决定。

由粗下尾及 (10)，每个固定 $\delta>0$ 都有 $D_\delta,n_\delta$，使 $D\ge D_\delta$ 的任意所选序列中，$|A_s-1|\ge\delta$ 的壳数至多 $n_\delta$。这里有全尺度平方泡界，可以直接用同壳三阶矩。事实上对同壳三标 $z,w,i$，前段换源给的两个四点由 Wick 分别上盖到
$$
 C F q_s [Q(z,w)+Q(w,i)+Q(i,z)],\qquad
 C H_b [Q(z,w)+Q(w,i)+Q(i,z)] .
$$
重合标签也适用，配对中保留重复标签的出现次数。除以 $g h_z h_w h_i$ 并平均，平方行和给 $E X_s^3\le C$，从而含重复壳的三次项由 Hölder 一致控制。将 $A_s$ 的固定有界范围分为宽至多 $\tau$ 的小区间。若同一小区间含 $m$ 个所选壳，令 $Y$ 为它们的 $X_s$ 的算术均值，$A_*$ 为其中任一 $A_s$，$\xi=\tau+1/m+|o_D(1)|$（最后取 (10) 的共同误差上界）。由 (10)
$$
 EY=A_*+O(\xi),\qquad EY^2=A_*+O(\xi),\qquad EY^3\le A_*+C\xi.
$$
故 $E[Y(1-Y)^2]\le C\xi$。由粗下尾且 $0<\alpha<1$，有 $E(1-Y)^2\le C\xi/\alpha+e^{-c'm}$。取 $\tau$ 足够小并使 $m,D_\delta$ 足够大，得 $|A_*-1|<\delta$。这证明了偏移壳数上界。

还须把稀疏壳上的结果变成对每一枚深壳的控制，才能在删过早先标簇的余图上使用。取任意 $z$ 于 $s$ 壳，$s/r,R/s$ 均趋于无穷，并把 $z$ 当作**新的外端点**。在 $Dr\le l\le s/D$ 选足够多公比 $D$ 的壳，顶端可再让出一圈使新外半径取为 $s$。对于 $a,b$ 与 $a,z$ 分别应用偏移壳数上界，使用相同的 $\nu_l$。可取到一个共同的好壳，故
$$
 \frac{Q(a,b)}{G_{T^0}(o,b)}=(1+O(\delta))
                       \frac{Q(a,z)}{G_{T^0}(o,z)} .
$$
两个分式对应的分子均按原图 $T$ 计算，补内侧时也都是相同的 $T^0$。由 (4)，$G_{T^0}(o,z)=h_z[1+O(q_R/q_s)]$。得到一致的
$$
              Q(a,z)=F h_z\,(1+o_D(1))\qquad(Dr\le s\le R/D).      \tag{11}
$$
重做粗下尾证明，先把 $B$ 和 $D$ 取得充分大，使每个好余图由 (6)、(11) 得 $E X_{s_i}\ge1-\epsilon/4$。再令 $u$ 充分小、(9) 至多 $(\epsilon/4)u p_{i-1}$，于是 $p_i\le e^{-u(1-3\epsilon/4)}p_{i-1}$。指数 Markov 不等式证明 (8)。

## 从访问下尾到幂分离

在[幂融合稿](power-fusion.md)的装置里将壳心换为 $o$，选出的最小半径大于 $Dr$，最大半径小于 $R/D$，各相邻比至少 $D$。其余带数、标点抽样和二次换源不变。逐项核对如下。

* 在原图 $T$ 及任一删图 $T'$，分母磁腿使用 $Q$。单段估计 (3) 的三种带对有 $Q(z,w)=h_w(1+O(D^{-1}))$，中壳有 (5) 的平方行和。故定端反泡下界照用，单段损失可选同一正数。这里的定端式只用有限图上的换源，从不要求 $T'$ 有完整环带。
* 对各段标点本身的有序 Wick 估计只用较外端值 $h_w$ 和半径比，因此[幂融合稿 (4)、(5)](power-fusion.md)对原图 $T$ 及各次删图不变。含 $a,b$ 两端的估计 (8) 只需在右边增加一个固定因子 $C$。具体地，在有序序列开头给 $a$ 指定高度 $q_r$，最后给 $b$ 指定高度 $q_R$。按较外端高度支付每条边，另对含 $a$ 的边乘 $F$，含 $b$ 的边乘 $H_b/q_R$，这两条边各允许乘一个常数，分别用 (7)、(6)。若 $a,b$ 互配，两个因子仍正好给 $g$。因此任一配对的修正因子乘积相同，至多两个端点费用不随段数累积。对 $c,d$ 同理。所有中间高度的相邻比仍至多 $C/D$。
* [幂融合稿 (6)、(7)](power-fusion.md)的全访换源及按段反向披露都是有限图恒等式或上界，与环带无关。加权式 (9) 的右边因而只增加一个固定因子。在该稿最后的失败带并界中以 (8) 代替单臂下尾，允许取壳测度 $C_0$ 固定的相同光滑形状。标点密度的分母可直接用 $h_z$。选固定 $D,L$ 后，完整段数至少为 $c\log(R/r)-C$，因为所有二幂都满足统一泡界。于是得到 (1)。

在四源总图里，所有标记同簇的质量对两种配对相同，均记作 $U$。于是 $U=Q(a,b)Q(c,d)(1-\Pr_T^{ab,cd}(\mathrm{sep}))$，另一种配对同理。取 $R/r$ 足够大使两个分离率均小于 $1/2$，证明 (2)。

## 分开两侧并取极限

先在 $T^\infty$ 取任意 $y,b$，距 $o$ 均至少 $t\gg r$，另取 $x$ 距 $o$ 为 $s=\lfloor\sqrt{rt}\rfloor$。将 $a,x$ 视为内端、$y,b$ 视为外端，在 $[s,t]$ 用 (2)。任一 $v\in\{y,b\}$ 由 (5) 在自由耗尽后给出
$$
       G_{T^\infty}(x,v)=h_v[1+O(s/t+r/s)] .
$$
于是 $G_{T^\infty}(a,y)/h_y$ 和 $G_{T^\infty}(a,b)/h_b$ 之比为 $1+O((r/t)^{\gamma_1})$，其中 $\gamma_1>0$。这是一致的相对 Cauchy 界，证明 $\lambda_a$ 的存在、可达时的正性及同样的相对逼近速度。

回到 $T$，取 $s,t$ 依次为 $r^{2/3}R^{1/3},r^{1/3}R^{2/3}$ 的整数部分，$x,y$ 距 $o$ 各为 $s,t$。用 (2) 于 $[s,t]$，得
$$
             Q(a,b)=\frac{Q(a,y)Q(x,b)}{Q(x,y)}
                                   [1+O((s/t)^\gamma)] .
$$
由 (5) 有 $Q(x,y)=h_y[1+O(r/s+s/t+t/R)]$。在 $T^0$ 也用 (2)，取端点 $o,x$ 与 $y,b$，由 (4) 及全格相对梯度，得
$$
  G_{T^0}(x,b)/H_b=[1+O((s/t)^\gamma+s/t+t/R)] .
$$
故用 (5) 从 $T^0$ 换回 $T$ 时，$Q(x,b)/H_b$ 的误差仅另加 $O(r/s)$。

最后比较 $Q(a,y)$ 和 $G_{T^\infty}(a,y)$。记 $m$ 为把 $\partial Q_R$ 全部钉正后的内侧磁化。与 (5) 同样的删去和接线夹逼给
$$
             |Q(a,y)-G_{T^\infty}(a,y)|\le m(a)m(y).
$$
$t$ 壳上任一 $z$ 都有 $m(z)\le C\sqrt{q_R}$。可在不含内侧异常图的情况下先看齐次填充再分摊到内壁，但若直接在 $z$ 内接盒，只能得 $C\sqrt{q_t}$。为给出所需的 $R$ 尺度，先将内侧全部接成一个自由点 $u$，外侧 $\partial Q_R$ 接成自由点 $v$，这会增加外壁单独钉正的磁化。依照[两接线比较 (4)](../core/hit.md)，
$$
          m(z)\le m_2(z)+d\,m_1(z),\qquad d=G_{\rm wire}(u,v),
$$
其中 $m_1,m_2$ 是原齐次格上单独钉正内盒、外壁的磁化。由[分离两区 (2)](../fk/mixing.md)和[全尺度接线臂](bootstrap.md)，$d\lesssim\sqrt{q_R/q_r}$，$m_2(z)\lesssim\sqrt{q_R}$，$m_1(z)\lesssim q_t/\sqrt{q_r}$，得到声称的上界。以上比较允许在外壁外接上原格，因为外壁符号固定后，内侧不再受外部影响。

在仅外壁接线、保留原内侧图的模型中，$a$ 到 $z$ 的二点至多为 $G_{T^\infty}(a,z)+m(a)m(z)$，由 GHS。在 $t$ 壳用[分隔式 (5)](../core/barrier.md)及该壳的 Harnack 比较，得
$$
    m(a)\le C\frac{\sqrt{q_R}}{q_t}
               [G_{T^\infty}(a,y)+m(a)\sqrt{q_R}] .
$$
其中壳二点下界由 (5) 在 $T^\infty$ 上得到。因 $q_R/q_t\lesssim t/R$，末项可吸收。故 $Q(a,y)=G_{T^\infty}(a,y)[1+O(t/R)]$。代回并取三等分幂，得到 (3)。

## 两组任意幅度的正场

在原格上分别令 $h,k$ 为支撑于内盒、外侧的有限非负场，强度任意。记 $Y_h=\sum h_i\sigma_i$，$P_h=E e^{Y_h}$，$m_k(o)=E[\sigma_o e^{Y_k}]/P_k$。定义
$$
 \lambda_h=\lim_{|y-o|_\infty\to\infty}
                 \frac{E[\sigma_y e^{Y_h}]}{P_h G(o,y)} .
$$
将两组正场分别接到自由鬼点 $a,b$。零场下两个鬼点的二点正是
$$
             Q(a,b)=\frac{E[\sinh Y_h\,\sinh Y_k]}
                             {E[\cosh Y_h\,\cosh Y_k]} .
$$
两侧分别去掉另一鬼点后的系数为 $\lambda_h,m_k(o)$。在原格上 $Q(a,b)\le C\sqrt{q_R/q_r}$，因为把两侧全部接线只会增加二点，由[分离两区 (2)](../fk/mixing.md)。记 $Z_\pm=E e^{Y_h\pm Y_k}$。由[有号场比较 (4)](../core/surface.md)沿 $h$ 积分，
$$
 Z_+ Z_-\le P_h^2 P_k^2,\qquad
 1\le\frac{E[\cosh Y_h\,\cosh Y_k]}{P_hP_k}
                   \le (1-Q(a,b)^2)^{-1/2} .
$$
末行左界用 GKS。因此再缩小 $\gamma$ 后，
$$
 \boxed{\quad \frac{E[\sinh Y_h\,\sinh Y_k]}{P_hP_k}
         =\lambda_h m_k(o)[1+O((r/R)^\gamma)] .\quad}                \tag{12}
$$
对 $\sinh$ 的正线性组合可逐项积分，误差常数不变。对任意实线性组合，绝对误差由同一幂乘各自绝对系数的正包络给出。该式也可将正场强度送到无穷大，使整组钉正。此处尚未给出任意微观有号图样的同一相对误差界。
