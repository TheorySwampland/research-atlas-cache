# 正反热波一次相遇就会锁定全部短距积点

## 1　同一切线上的条件

采用[正反热波 (1)–(5)](fixedcostpair.md)、02 [两端 (1)–(7)][two]、[热传递 (1)–(4)][trans]、[圆盘 (1)–(3)][disk]、[零质量方程 (1)–(4)][eigen]及其候选输入。用题定临界模型的任一实际磁切线 $X$，仍用增广网。下文为纸面候选。

用 02 圆盘的实际热时间 $a$，相当于[正反热波](fixedcostpair.md)的 $t/4$。记
$$
 \begin{gathered}
 H=M^2,\quad Q=\Lambda^2,\quad U(a)=e^{-aH}\Phi,\qquad
 n(a)=\langle\Phi,U(a)\rangle=\|U(a/2)\|^2,\\
 q_a=Q/(4a),\quad V_a=e^{-q_a/2}Z,\quad
 W_a=e^{q_a/2}U(a),\qquad N(a)=\|V_a\|^2,\quad
 d(a)=aN'(a)/N(a).
 \end{gathered}
$$
$Z$ 是真实低质量首项，$\Phi$ 是磁点。$\langle V_a,W_a\rangle=1$。称 $T$ 是一次相遇，指
$$
                 N(T)\|W_T\|^2=1 .                               \tag{1}
$$
只要求普通 Cauchy 等号，不要求圆盘 Jensen 等号或 $V_T$ 为振子本征波。相遇的定义不含磁维数。

**定理。** 若有一次相遇，令
$$
              \delta=-T n'(T)/n(T).
$$
则 $\delta_-\le\delta\le\delta_+<1/4$，存在 $c_X>0$ 使 $a\downarrow0$ 时
$$
 \boxed{\quad
 \begin{aligned}
    n(a)&=c_X a^{-\delta}(1+O(a^\eta)),\\
    N(a)&=c_X^{-1} a^\delta(1+O(a^\eta)),\qquad
            d(a)=\delta+O(a^\eta),\\
    N(a)\|W_a\|^2-1&=O(a^\eta),\qquad D_X(a)=O(a^\eta).
 \end{aligned}\quad}                                               \tag{2}
$$
$\eta>0$ 可取 02 两端稿所用余幂，$D_X$ 为圆盘损失。常数可依赖本次相遇。该条切线沿向短距离换单位所得的**所有**积点均为伸缩固定场，磁维数一律 $1/2+\delta$。特别若本身反向复归，或者反向极限集与固定集不相交，就有单点刚性，前一种情况相遇即固定，后一种情况绝不相遇。一般情形同一条切线上不同的相遇给同一个 $\delta$。

## 2　相遇给出一个普通向量和两份阶数不同的上盖

令 $L_r=\mathbf1_{\Lambda\le r}$。先从 (1) 得
$$
          U(T)=N(T)^{-1}e^{-q_T}Z=n(T)e^{-q_T}Z .                 \tag{3}
$$
第二个等号可用磁点取值，也可将 (3) 首个等号与 $U(a)$ 配对后令 $a\downarrow0$。确实对任意固定非负整数 $k$，
$$
     \int q_a^k\,|d\langle Z,E_{Q} U(a)\rangle|\le C_k .
                                                                    \tag{4}
$$
这里表示标量交叉谱测度的总变差积分。给 $U(a)$ 槽乘 $e^{q_a/2}$，另一槽乘 $q_a^k e^{-q_a/2}$，范数乘积由热传递首项及 $L_rZ$ 的增长一致有界。又 $\langle Z,U(a)\rangle=1$。所以 $\langle e^{-q_T}Z,U(a)\rangle\to1$，得 (3)。

02 [零质量方程 (4)][eigen]中 $H Q Z$ 最初只是在有限长度的质量图上作用的泛函。一次相遇使它在每个有限长度带都有普通向量代表。写
$$
         J=-H Q Z/4,\qquad
           J=q_T Z+\frac T{n(T)} e^{q_T}H U(T).
                                                                    \tag{5}
$$
确实该页 (4) 和 (3) 直接给此式，正指数只在固定有限长度上用。$J$ 的局部代表在重叠带相容，保持整份 $H Q Z$ 的零端条件。于是
$$
      \boxed{\qquad
         \|L_r(J-\delta Z)\|\le C_T r^\eta/h(1/r)
                              \quad (0<r\le1).
           \qquad}                                                 \tag{6}
$$
这里 $h$ 是 02 两端稿的磁幅。用其 (2) 对 $H U(T)$ 按质量分段，主项为 $-n'(T)Z$。例如 $M\le1$ 整段，$2^{k-1}<M\le2^k$ 各段，误差上盖 $C(r2^k)^\eta h(2^k)\|E_{(2^{k-1},2^k]}H U(T)\|/h(1/r)$，Gaussian 尾可和。若 $r2^k>1$ 用该稿同式后的直接界。其余 $O_T(r^2)$ 因子足够。

但与另一枚正热波配对时有更好的次数，
$$
                   \langle J,U(a)\rangle=\delta+O_T(a).          \tag{7}
$$
对很小的 $a$，(5) 右侧在此配对下绝对收敛。首项按 (4) 为 $O_T(a)$。对另一项，不能只把 $e^{q_T}-1$ 放到 $U(a)$ 上估普通范数，这会损失一份磁幅。具体按 $\Lambda\le\sqrt a$ 及 $2^{j-1}\sqrt a<\Lambda\le2^j\sqrt a$ 分带，$H U(T)$ 截至 $r$ 的范数至多 $C_T/h(1/r)$，小 $r$ 用 (6) 的证明，大 $r$ 用普通范数。$U(a)$ 在第 $j$ 带的范数至多 $C e^{-c4^j} h(1/\sqrt a)$。指数差付 $C_T a4^j e^{a4^j/(4T)}$，磁幅比只付 $C2^{j\delta_+}$，可求和。剩下 $-T n'(T+a)/n(T)$ 给 (7)。

## 3　相遇误差向短距传递

写 $B_a=e^{-q_a/2}(J-d(a)Z)$。对 $a$ 充分小，(5) 有指数余量，按 (6) 及相同的长度分带有
$$
 \|e^{-q_a/2}(J-\delta Z)\|\le C_T a^{\eta/2}\sqrt{N(a)} .
$$
而 $\langle V_a,B_a\rangle=0$。证明用 (5) 的定义和 02 [零质量方程 (3)–(4)][eigen]，
$$
 H e^{-q_a}Z=a^{-1}e^{-q_a}(J-q_aZ),\qquad
        \langle Z,H e^{-q_a}Z\rangle=0 .
$$
第一式右边是普通向量，先用有限长度质量图测试，再用稠密性。第二式用 $Z$ 的局部调和及大长度截断，乘子能量式 (3) 对 $Z$ 的截断付多项式，另一端的尾图有指数衰减。故 $d(a)=\langle V_a,e^{-q_a/2}J\rangle/N(a)$，得
$$
 |d(a)-\delta|\le C_T a^{\eta/2},\qquad
             \|B_a\|\le C_T a^{\eta/2}\sqrt{N(a)} .                \tag{8}
$$

定义 $Y(a)=e^{-q_a}Z/N(a)$。在普通图微分或按上式直接代入，有
$$
           (a\partial_a+aH)Y(a)=e^{-q_a/2}B_a/N(a).
$$
用 02 [热传递][trans]的
$\mathcal T(a,b)=e^{q_a/2}e^{-(a-b)H}e^{-q_b/2}$，$a\ge b$。记
$w_a=W_a-V_a/N(a)$。有
$$
       w_a=\mathcal T(a,b)w_b-
                 \int_b^a\mathcal T(a,v)B_v\,\frac{dv}{vN(v)} .
$$
先在 $b>0$ 用普通 Duhamel 公式，再借热传递收缩把正指数放到左端，有限长度测试后稠密延拓。令 $h_v=h(1/(2\sqrt v))$。因 $\langle V_b,w_b\rangle=0$，首项范数至多
$C (b/a)^{\eta/2}(h_a/h_b)\|w_b\|\le C'(b/a)^{\eta/2} h_a$，由热传递的秩一余项。积分内同样有 $\langle V_v,B_v\rangle=0$，$N(v)\asymp h_v^{-2}$，故送 $b\to0$ 得
$$
             \|w_a\|\le C_T h_a a^{\eta/2}.
                                                                    \tag{9}
$$
这个步骤避免了在小端直接积分 $h_v v^{\eta/2}dv/v$ 可能的发散。由正交即得 (2) 的相遇误差。

## 4　两次正交将振幅的误差平方

由 (7)–(9)，
$$
 \delta+O_T(a)=\langle J,U(a)\rangle
             = d(a)+\langle B_a,w_a\rangle
             = d(a)+O_T(a^\eta).
$$
按对数尺度向零积分得 (2) 的 $N$ 部分。还需估计普通热波在**另一**长度权下的交叉项，不能把 (9) 的正交直接搬过去。由
$$
 n(2a)=\|U(a)\|^2,\qquad
               \|Y(a)\|^2=N(a/2)/N(a)^2
$$
和 (9)，只剩证明 $\langle Y(a),U(a)-Y(a)\rangle=O_T(h_a^2 a^\eta)$。

将第 3 节的积分送 $b\to0$ 并撤左端正权，记
$$
      E_v=e^{-(a-v)H}e^{-q_v/2}B_v/N(v),\qquad 0<v<a .
$$
有 $U(a)-Y(a)=-\int_0^a E_v\,dv/v$ 且 $\|E_v\|\le C_T h_a v^{\eta/2}$，同 (9)。与 $E_v$ 配对时先把 $Y(a)$ 换成 $U(a)$，误差至多 $C_T h_a^2 a^{\eta/2}v^{\eta/2}$。移热半群后得
$$
        \langle U(2a-v),e^{-q_v/2}B_v/N(v)\rangle .
$$
在此处把 $U(2a-v)$ 换成 $Y(2a-v)$，误差有相同上盖。确实，把第 3 节的积分从零用到 $2a-v$，按积分时刻 $r$ 分段。当 $r\le(2a-v)/2$，把时间差的一半分配给两槽，二者总热时间都与 $a$ 可比。按秩一余项两槽各有 $C_T h_a r^{\eta/2}$ 和 $C_T h_a v^{\eta/2}$ 上盖。当 $r>(2a-v)/2$，保留 $r$ 槽普通上盖 $C_T h_a a^{\eta/2}$，全部时间差给 $v$ 槽，上盖 $C_T h_{2a-r} v^{\eta/2}$。由
$$
     \int_{(2a-v)/2}^{2a-v} h_{2a-r}\,\frac{dr}r
         \le C h_a\int_0^2 x^{-\delta_+/2}dx
         \le C' h_a
$$
得所需误差。

余下的纯 $Y$ 配对没有未知项。置 $l=v(2a-v)/(2a)$，$q_l=q_v+q_{2a-v}$。由 $J$ 在 $V_l$ 上的投影公式，它恰为
$$
      \frac{N(l)}{N(v)N(2a-v)}[d(l)-d(v)] .
$$
前因子至多 $C h_a^2$，后项至多 $C_T v^\eta$。所有误差及主项按 $dv/v$ 积分后都为 $O_T(h_a^2 a^\eta)$，完成交叉项证明。故 $n(2a)=c_X(2a)^{-\delta}(1+O_T(a^\eta))$，磁滑动界迫使 $\delta\in[\delta_-,\delta_+]$。

## 5　辨认短距极限

由 02 [圆盘 (1)][disk]，
$$
 D_X(a)=\left\langle\log n(a|1-e^{i\theta}|^2)\right\rangle_\theta
                                       -\log\|W_a\|^2 .
$$
$|1-e^{i\theta}|\le2$，其对数平均为零，把 (2) 其余三式代入即得 $D_X(a)=O_T(a^\eta)$。由圆盘连续性和换单位，向短距换单位的任一极限在固定热时间取等，所以整场固定。由 $n(au)/n(a)\to u^{-\delta}$ 恢复该极限磁维数。若 $X$ 自身反向复归，则已固定。

在相遇处还有一个严格的方向。[正反热波 (1)](fixedcostpair.md)的固定预解差 $L$ 和交换子差 $B$ 同时为零。若切线非固定，则此处 $L'=D>0$，故相遇只能孤立地从负侧穿到正侧。下一篇[相遇次数](wavebalancecount.md)将排除整条完整轨道上有无穷多次此类穿越，甚至不要求反向复归。尚未由相遇一次直接证明一般切线固定。

[two]: ../../20261211-ising-c4-02-entropy/glancing/liouville.md
[trans]: ../../20261211-ising-c4-02-entropy/glancing/evolution.md
[disk]: ../../20261211-ising-c4-02-entropy/glancing/disk.md
[eigen]: ../../20261211-ising-c4-02-entropy/glancing/eigen.md

