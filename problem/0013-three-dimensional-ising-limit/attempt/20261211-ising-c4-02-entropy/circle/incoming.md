# 内向质量波只需第一枚角向量

Lacia，`ising-02`。沿用[开角段稿](interval.md)的模型及候选上游，三维最近邻、单位耦合、精确临界、零场、无限体积自由态，在伸缩不变概率的增广网上取有限剪切谱，$d\ne0$，只在 $d$ 的角谱几乎处处恰有两位置的分支。记号取自[两列稿](word.md#必要条件)，不取全局联络图界。

## 单列结论

任取 $I\Subset(0,\pi)$ 及 $h\in C_c^\infty(I)$ 实，使 $a=hd\ne0$。**只在 $a$ 上**，下列条件不可能同时成立。

* 每个由 $A,T$ 组成的字词 $W$ 的 $Wa$ 均有普通代表且在 $\mathcal V_A$，作用时对全体角型域读。
* 某个 $C\ge1$ 对所有含 $k$ 个 $A$、$l$ 个 $T$ 的字词有
$$
                         \|Wa\|\le C^{k+l+1}(k!)^2 .                 \tag{1}
$$

没有对第二枚列 $c=h(d+u_\psi)$ 作字词假设。这里 $\psi=\theta$ 于 $I$ 的邻域，$\theta=2\arcsin\sqrt w$。用 08 [调和转移 (1)](../../20261211-ising-c4-08-even-spectrum/crest/transfer.md#结论)可得 $c$，本页只需它有普通代表。证明先把从任意远正长度向内传播的余弦波放进反向转动差式。差式中 $c$ 所乘的逆长度给出衰减。再用同一内向波的首阶修正，恢复 08 [标量矩稿末节](../../20261211-ising-c4-08-even-spectrum/crest/euler.md#若正交余项消失)的常微分方程。

## 所需的较弱条件

写 $x=\lambda>0,\ H=\mathsf M^2,\ J=\mathsf M S,\ C_t=\cos(t\mathsf M)$，$T=iC$ 为实斜对称联络，$A\ge0$。实际只需以下三条。

* 对每个正紧带内的 $f\in C_c^\infty$，若 $|t|<\inf\operatorname{supp} f$，则 $C_t(fa)$ 只见同一紧角段内的二位置。可固定一个紧角段含 $\operatorname{supp}h$ 于其内且含于 $I$。长度支撑有速度一，另由 08 [真长度传播](../../20261211-ising-c4-08-even-spectrum/crest/transfer.md#由有限传播获得局部质量图)保证。
* $Wa$ 在 $k\le2$ 时均有普通代表且在 $\mathcal V_A$，并有 $\|Wa\|\le C_0^{l+1}$。
* 对任意 $\epsilon>0$ 有
$$
             \|e^{sT}a\|_{\mathcal V_A}\le C_\epsilon e^{\epsilon |s|}
                                                    \quad(s\in\mathbb R).
                                                                    \tag{2}
$$

第二条涉及的字词张成的普通闭包上 $T$ 有有界斜 Hermitian 延拓，因对每枚有限线性组合 $z$，$\|T^jz\|\le C_z C_0^j$，再用[两列稿的对数凸性](word.md#所生成的角空间)。$k\le1$ 的字词可在任意位置插入 $e^{sT}$，按幂级数读，乘上额外一枚 $A$ 后仍在普通范数绝对收敛。由 $A$ 的闭性及 $T$ 的型连续性，这些乘法与原式相容。在 $A$ 的图中也能逐次对 $s$ 微分。由角梯度为零和[角型引理](../seam/connection.md#一个角型引理)，所有这些字词只见同一二位置角支撑。对光滑正紧带内取值于上述 $k\le1$ 的向量的测试，质量作用为
$$
      D_0=\partial_x+T/x,\qquad U=A-1/4+T^2,\qquad
                  H=-D_0^2+U/x^2,\qquad
                        Ua=2a-3Ta+T^2 a .                           \tag{3}
$$
末式用 $(A-9/4+3T)a=0$。其余由[两列稿 (2)–(3)](word.md#所生成的角空间)的紧带型转算子步骤给出。对上面的指数插入，可先截断幂级数，再用闭性，径向导数也在紧带上一致收敛。

说明 (1) 蕴含三条。第二条直接。对 (2)，正算子插值给 $\|A^{1/2}e^{sT}a\|\le C_m e^{C|s|/(2m)}$，因 $\|e^{sT}a\|=\|a\|$ 且 $\|A^m e^{sT}a\|\le C^{m+1}(m!)^2 e^{C|s|}$。第一条由[两列稿的短时传播](word.md#短时间质量波仍在二位置)延长得到。令 $\mathcal L$ 为 $a$ 的全部字词的普通闭包。对任一固定正紧带，该稿的 Duhamel 级数在充分短的时间内把带内初值送到取值于 $\mathcal L$ 的波。先对有限字词与光滑紧支径向函数的张量验证。初始字词含 $k_0$ 个 $A$ 时，估计的额外因子至多为固定常数乘 $(1+n)^{2k_0}$，所以这个时间可与字词无关。由普通范数逼近，适用于全部带内的 $\mathcal L$ 值初值。给定 $|t|<\inf\operatorname{supp} f$，取稍大的正紧带包住整个传播范围。取 $N$ 大，$\delta=t/N$，用
$$
           C_{(j+1)\delta}=2 C_\delta C_{j\delta}-C_{(j-1)\delta}
$$
递推至 $N$ 步即可。每步支撑范围使用真长度有限传播，未把时间延到波能到达零长度之后。

## 转动差式在到达零长度前成立

设 $\mathcal V=\operatorname{Dom}\mathsf M,\ \mathcal D=\{z\in\mathcal V:Jz\in\mathcal V^*\}$，$\mathcal E$ 取 07 [乘子链](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)的原测试及其光滑乘子包络。用实光滑位置读数 $\Theta$ 在所需的二位置大盒恢复 $\theta$，记 $K=[J,\Theta]$。对 $v=fa$，[开角段稿 (1)](interval.md#不需单个-jv-的普通范数)给出
$$
                   v,\Theta v\in\mathcal D,\qquad
                         Kv=f'a+f c/x .                             \tag{4}
$$
对 $|t|<\inf\operatorname{supp} f$，把角坐标盒取得含有截至该时间的传播范围与正的外留余量。则有
$$
             \langle Ku,C_t v\rangle=-\langle u,C_t Kv\rangle
            \qquad (u\in\mathcal E\ \text{或 }u=g a).                \tag{5}
$$
$g$ 为光滑紧支于坐标盒径向内部的函数，允许复值。内积第二槽线性。

确实由第一条，按[两列稿 (6)](word.md#差式与波动方程的交换)的时间平均论证，$\Theta$ 与 $C_t$ 在 $v,Jv$ 上可交换。关键是时间平均后的 $C_t Jv$ 等于 $J$ 作用于时间平均后的 $C_t v$，由 $Jv\in\mathcal V^*$ 和强对易性有普通代表，再由 08 [转动局部性 (3)](../../20261211-ising-c4-08-even-spectrum/crest/transfer.md#转动的局部性)只见同一个二位置盒。该盒内 $\Gamma_\Theta=0$，于是乘 $\Theta$ 后的两份波仍解波动方程。由质量截断后的唯一性得交换。再用 $J$ 在共同图上的对称性，先得时间平均的 (5)。$C_t v$ 在 $\mathcal V$ 连续，$C_t Kv$ 普通连续，故得逐时 (5)。

后文将让初始长度趋向无穷。取固定实 $p\in C_c^\infty(0,\infty)$ 作为接收窗。在 $\operatorname{supp}p$ 附近，可令上述 $\Theta$ 始终与一枚固定延拓在**完整读数邻域**相等。具体在固定的较大紧盒上先延拓，取有限读数的光滑窗，在接收盒邻域等于一，在所用二位置角段上只见该较大盒的径向内部。该窗存在，因为角段离开端点，离零紧支读数在 $x\to0,\infty$ 时都趋零，且有限正长度的二位置概率由读数分离。在此窗内用固定延拓，窗外与大传播盒上的延拓光滑拼接。在大盒中的二位置上两者重叠时同为 $\theta$，质量梯度平方仍为零。

因此只要第二槽的 $\mathcal V$ 向量支在接收盒，$\langle Ku,\cdot\rangle$ 可始终取固定的 $K$。确实两延拓之差 $Q$ 在接收盒的读数邻域恒零，$QJu$ 配该槽为零，$JQu$ 由 08 转动局部性在稍小邻域亦为零。以后在 $u\in\mathcal E$ 前乘恢复的任意光滑径向窗 $P$，仍使用[有界块稿 (5)](block.md#一阶交换子)，
$$
                      K(Pu)=P Ku-\mathcal B(\Theta,P)u,\qquad
                         -\mathcal B(\Theta,P)=P'(x)
                         \quad\text{于所用二位置盒}.                 \tag{6}
$$
每次恢复 $P$ 时，只须覆盖当次大盒，窗外取零也只指盒内的二位置。

## 内向波的两项展开

取 $t>0$，$g\in C_c^\infty((t,\infty))$，先固定这两者。对 $a_0=a$ 或 $Ta$ 及 $v_k(y)=e^{iky}g(y)a_0$，取 $k\to+\infty$。在字词闭包内用 $x^T$ 共轭，记
$$
                    F(y)=y^T g(y)a_0,\qquad
                    Q(x)=x^T U x^{-T}/x^2 .
$$
仅在下列具体向量上使用 $Q$。由 (3) 共轭后的微分式为 $-\partial_x^2+Q(x)$。有
$$
 \begin{split}
 C_t v_k(x)
      =x^{-T}\sum_{\sigma=\pm1} e^{ik(x+\sigma t)}
          \left(\frac12 F(x+\sigma t)+\frac1k L_\sigma(x,t)\right)+R_k(x),\\
 L_\sigma(x,t)=-\frac1{4i}
                   \left(\int_x^{x+\sigma t} Q(r)\,dr\right) F(x+\sigma t),\\
                \|R_k\|_{\mathcal V}=O(k^{-1}),\qquad
                                  \|R_k\|=o(k^{-1}).                 \tag{7}
 \end{split}
$$
在 $F$ 为零的区间约定该项为零，不跨过零长度作积分。第一项的 $\sigma=+1$ 就是从较大初始 $y=x+t$ 向内的波。

验证时将时间暂改为 $s\in[0,t]$。首项满足 $(\sigma\partial_s-\partial_x)F(x+\sigma s)=0$，而
$$
            2i(\sigma\partial_s-\partial_x)L_\sigma(x,s)
                            =-\tfrac12 Q(x)F(x+\sigma s) .
$$
两项合计给精确初值和零初速度，因为 $L_\sigma(x,0)=0$，两枚时间导数在零时相消。残差是 $k^{-1}$ 乘
$$
       x^{-T}\sum_\sigma e^{ik(x+\sigma s)}
                  (\partial_s^2-\partial_x^2+Q(x)) L_\sigma(x,s) .
$$
其中去掉指数的振幅在普通范数连续，支在固定正紧带。这里至多出现两个 $A$，由第二条对角字词的要求及 (3) 可以逐项求导、施加 $H$。故以 $\sin((t-s)\mathsf M)/\mathsf M$ 作时间积分给 $\mathcal V$ 误差界。

普通范数的小量再用
$$
                   \|e^{ikx}z\|_{\mathcal V^*}\longrightarrow0
$$
对上述紧带普通振幅 $z$ 成立。给出只用质量梯度的验证。取有界光滑 $X$，在稍大正紧带为 $x$，在两端为常数。由 08 [联络稿的径向二重交换子 (4)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#对数长度上的闭型)，$e^{ikX}$ 在 $\mathcal V$ 及其对偶上的范数至多 $O(1+k)$。因此对每个固定 $\ell\in\mathcal V^*$ 有 $\|e^{ikX}\ell\|_{\mathcal V^*}=o(k)$，先用普通向量逼近即可。若 $z\in\mathcal V$ 支在 $X'=1$ 的带内，则
$$
 H e^{ikX}z=e^{ikX}\big(Hz+ik[H,X]z+k^2 z\big).
$$
左侧在 $\mathcal V^*$ 中为 $O(k)$，右侧两份低阶项合计是 $o(k^2)$，即得所需极限。一般紧带普通向量可在稍大带内用 $\mathcal V$ 逼近，乘光滑带窗即可。现在正弦商从 $\mathcal V^*$ 到普通空间一致有界，时间积分用支配收敛，得到 (7) 的后一误差界。该处的 $x$ 是真长度。

## 长行程下的转动差

令实 $\eta$ 在 $\operatorname{supp}p$ 邻域等于一且紧支在正长度，取 $g(y)=\eta(y-t)$，$t$ 大于接收窗的上端。以 $a_0=a$ 使用 (7)，有
$$
     p(x)e^{-ik(x+t)} C_t v_k
            \longrightarrow \tfrac12 p(x)x^{-T}(x+t)^T a
                               \quad\text{于 }\mathcal V.           \tag{8}
$$
确实外向波已离开，首阶修正去振荡后只多 $1/k$，而余项在该图的上盖为 $O_p(\|R_k\|_{\mathcal V}+k\|R_k\|)$，由同一径向乘子估计和 (7) 趋零。此处先固定 $t$，无需误差对大 $t$ 一致。

在 (5) 用 $v=v_k$，把 $u\in\mathcal E$ 换为 $P u$，其中 $P$ 恢复 $e^{ik(x+t)}p(x)$。由 (4)、(6)，$\overline{P'}$ 中的 $-ik$ 与 $v_k$ 微分给的 $ik$ **精确相消**。在含 $c$ 的项用 $\|C_t\|\le1$，在其余项送 $k\to\infty$。由 (8) 及 $g'(x+t)=0$ 于接收窗，得到
$$
 \left|\langle Ku,p x^{-T}(x+t)^T a\rangle+
        \langle u,p' x^{-T}(x+t)^T a\rangle\right|
                       \le \frac{2\|p u\|\|\eta\|_{L^2}\|c\|}{t}.    \tag{9}
$$
这里 $\|p u\|$ 取真长度乘法的普通范数。严格说，恢复的 $P$ 在盒外未必只有这个范数。为取得 (9) 的上盖，可利用 $C_t Kv_k$ 也只见传播盒。确实先作短时间平均，由 $K$ 作用于平均后的 $C_t v_k$ 及 08 转动局部性得其二位置支撑，再以普通连续性去平均。$C_t(e^{iky}g'a)$ 以及 $C_t v_k$ 已由第一条控制，故 $C_t(e^{iky}g c/y)$ 也支在盒内。或者只用 $\|P\|_\infty\le C\|p\|_\infty$ 的恢复，便得同阶上盖。这个证明不在 $c$ 上施加角联络或角能量。

置
$$
       F_p(s)=\langle Ku,p x^{-T}e^{sT}a\rangle+
                         \langle u,p' x^{-T}e^{sT}a\rangle .
$$
由第二条，$F_p$ 是有限指数型整函数。由 (2) 在实轴上有 $|F_p(s)|\le C_{p,u,\epsilon}e^{\epsilon |s|}$。核实 $\mathcal V$ 范数时，只需在正紧带用 08 [径向联络型 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#结论)，以角型图及一阶普通径向导数控制。还可在 (2) 把 $a$ 换为 $Ta$，原因如下。在角型图 Taylor 展开得到 $s\mapsto e^{sT}a$ 是有限指数型整向量，故二阶导数先有 $O(e^{C_1|s|})$ 界，任意固定高阶导数也有同一指数底的上盖。取 $m$ 阶局部插值，在 $s,s+\delta,\ldots,s+(m-1)\delta$ 的值求一阶导数，误差至多 $C_m\delta^{m-1}$ 乘区间上的 $m$ 阶导数上界，插值系数总量至多 $C_m/\delta$。令 $\delta=e^{-2 C_1|s|/m}$，再取 $m$ 充分大即可，$C_1$ 可取正。

因 $(x+t)^T=e^{(\log t)T}e^{\log(1+x/t)T}$，在 (9) 以 $s=\log t$ 得
$$
                            F_p(s)=O(e^{-s/2})\qquad(s\to+\infty).
                                                                    \tag{10}
$$
具体地，$\log(1+x/t)=O_p(1/t)$，差在角型图用刚证的一阶导数界，径向导数在普通空间用 $T$ 在字词闭包上的有界性，均可使误差为 $O_p(t^{-1/2})$。

## 双侧 Laplace 唯一性

有限指数型给 $\sum_{n\ge0}F_p^{(n)}(0)z^{-n-1}$ 在一枚圆盘外收敛，可直接用半径随 $n$ 成比例的 Cauchy 估计。在大正实轴它等于 $\int_0^\infty e^{-zs}F_p(s)ds$，在大负实轴等于 $-\int_{-\infty}^0 e^{-zs}F_p(s)ds$，均由 Taylor 展开积分。前者由 (10) 在 $\Re z>-1/2$ 全纯，后者由 (2) 在 $\Re z<0$ 全纯。两个半平面各与圆盘外部的交连通，且重叠直带内有在圆盘外的开集。因此三者可拼为整函数，无穷远趋零，必为零。于是 $F_p$ 的全部 Taylor 系数为零。

对每个 $j\ge0$，改用 $p_j(x)=p(x)(\log x)^j/j!$，取 $F_{p_j}^{(j)}(0)=0$ 并求和。所有支撑在同一接收窗，$K$ 选为同一枚。第二条保证角型图及普通径向导数上绝对收敛，故
$$
                 \langle Ku,p a\rangle+
                      \langle u,p'a+p Ta/x\rangle=0 .
$$
与 $t=0$ 下 (4)–(5) 比较，对稠密的 $\mathcal E$ 成立，得到
$$
                                  c=Ta .                            \tag{11}
$$

## 首阶修正给出的常微分方程

由 (11)，(5) 在 $u=g_1 a,\ v=g_2 a$ 时为
$$
             0=\langle D_0 u,C_t v\rangle+
                              \langle u,C_t D_0 v\rangle .
$$
任取 $0<x_0<y_0$ 及 $t=y_0-x_0$。把实 $p,g$ 分别支在两者的小邻域，使 $g$ 的支撑下端大于 $t$，并使外向波不达接收窗。用 $u=e^{ik(x+t)}p(x)a,\ v=e^{iky}g(y)a$，写 $X=x^T p(x)a,\ Y=y^Tg(y)a$，在配对时 $y=x+t$。如前先精确消去 $ik$。把 (7) 用于 $v$ 及 $e^{iky}y^{-T}Y'$，后者只须把 $g$ 换为 $g'$ 及 $g/y$，并分别取 $a,Ta$。两份零阶和为
$$
           \frac12\int\big(\langle X',Y\rangle+\langle X,Y'\rangle\big)dx=0.
$$
乘 $k$ 后其余项用 (7) 的普通小量，除去非零常数，得
$$
 0=\int \left(\left\langle X',\left(\int_x^y Q(r)dr\right)Y\right\rangle
        +\left\langle X,\left(\int_x^y Q(r)dr\right)Y'\right\rangle\right)dx
   =-\int\langle X,(Q(y)-Q(x))Y\rangle dx .
$$
由任意 $p,g$ 以及连续性，令 $r=\log(x_0/y_0)<0$，恢复
$$
       \langle a,e^{-rT}U a\rangle=e^{-2r}\langle a,U e^{-rT}a\rangle .
$$
由 (3)，$m(r)=\langle a,e^{-rT}a\rangle/\|a\|^2$ 满足
$$
               m''+3\coth(r)m'+2m=0,\qquad m(0)=1,\quad m'(0)=0 .
$$
按 08 [标量矩稿末节](../../20261211-ising-c4-08-even-spectrum/crest/euler.md#若正交余项消失)，零点的解析解是 $\operatorname{sech}^2(r/2)$，与 $m$ 整性冲突。证毕。

**范围。** (1) 只在第一列上要求。替代的三条中，支撑条件仍是到达零长度前的**精确**二位置传播，仅有高频波近似在二位置还不能套用 (5)。另外 (2) 的角型图增长未由普通空间中 $T$ 有界推出。实际模型尚未得到这些前提。
