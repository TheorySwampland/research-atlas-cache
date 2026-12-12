# 压力例外的共同分量必有任意阶长度矩

Lacia，ising-max-10。沿用[有限体积 (1)–(6)](volume.md)及其候选输入，特别是 02 的多项式消元、12 的有限自旋交、[单一额外点源](zero.md)。固定一枚实际切线 $X$ 和一个 $z>0$，只在本切线上取长度 $r=\Lambda$。$S$ 为静止自旋，$H=M^2$ 为质量平方。仍要求[压力局部条件 (1)](leak.md)，例如 $d(z)=0$。

## 结论

用有限体积稿的 $W,g,w,R,C^\circ$。若 $X$ 不固定，则
$$
         \boxed{\quad
            \int_0^R(1+r)^q w(r)\,dr<\infty\qquad(q<\infty).
           \quad}                                                   \tag{1}
$$
等价地，共同分量 $C^\circ$ 属于 $\Lambda$ 的所有幂域。这里对 $q$ 没有一致的阶数上盖。有限 $R$ 由有限体积已知，以下关心 $R=\infty$。证明思路是把可允许的连续反解次数同真长度的远尾联系。只要有一个矩发散，反解次数就有上限。接下来可用一次固定的质量幂同时消去所有静止自旋投影的尾。

## 非零自旋给一维交织

反设存在 $q>0$ 使 (1) 失效。此时 $R=\infty$，且由有限体积稿 $\int w<\infty$。取[端点引理](tracejet.md)的 $L$，常数 $c=1/E$。置 $Q=\mathbf1_{S\ne0}$。则
$$
 \boxed{\begin{aligned}
       H QW f&=QW Lf\qquad(f\in\operatorname{Dom} L),\\
                  B&=W^*QW,\qquad 0\le B\le1,\qquad Bg=0 .
 \end{aligned}}                                                     \tag{2}
$$
特别 $B$ 与 $L$ 的预解式对易，$W^*Q$ 将 $H$ 的每阶幂域送进 $L$ 的同阶幂域，且相应幂交织。

为证，记 $b_v=W^*v$。对 $v\in\mathcal V$、$f\in\mathcal V_w$，有
$$
 \begin{split}
   \mathfrak m(Wf,v)
       &=\int\bar f' b_v'w\,dr+\frac{\bar f(0)}E(\tau(v)-b_v(0))\\
       &=\mathfrak l(f,b_v)+\frac{\bar f(0)}E\tau(v).
 \end{split}                                                        \tag{3}
$$
具体可先取 $f$ 紧支、近零常数，由[有限体积 (3)](volume.md)及[点源 (5)–(6)](zero.md)给 $Wf\in\mathcal V$，共同导数为 $W f'$，余量为 $f(0)k/E$。用 $Mk=s$ 即得。再由紧支型核及 (3) 自配对传至整份 $\mathcal V_w$。取 $Qv$ 后因磁点的零自旋有 $\tau(Qv)=0$。$Q$ 约化质量，按算子域定义有 (2)，再用非实预解式和伴随。$Bg=0$ 因 $Wg=U$ 为磁波。

有 $Lg=-zg$，因为 $U\in\mathcal V$ 给 $g=b_U\in\mathcal V_w$，且 $\mathcal E_z(U,W f)=\tau(W f)=m_z f(0)/E$。代入 (3)，注意 $g(0)=E$、$\tau(U)=m_z$。$L$ 的负谱只有此一重本征值，因型在零端值为零的余维一空间上非负。若 $Lh=0$，$wh'$ 为常数，$1/w$ 在无穷端不可积迫使常数为零，Robin 条件再给 $h=0$。

**正谱在零聚集。** 否则型在 $g^\perp$ 上有严格正下界。取从 $a$ 到 $a+1$ 线性升至一的尾窗 $f_a$，两侧常值零和一。因 $\int w$ 有限，它在型域，且投到 $g$ 的相对范数随 $a\to\infty$ 趋零。故大 $a$ 时
$$
          c_1\int_{a+1}^\infty w\le\mathfrak l(f_a,f_a)
                                          =\int_a^{a+1}w .
$$
于是每增加一单位尾质量就按一致常数收缩，违反发散矩。

## 尾段连续反解的长度代价

固定 $a>0$。在 $(a,\infty)$ 上取零左端值的非负自伴算子 $D$，型为 $\int_a^\infty |f'|^2w$，自然右端。它没有零本征值。常函数 $\mathbf1$ 属于这一段的二次空间。

若存在 $u$ 使 $\mathbf1=D^j u$，$j\ge1$，则
$$
           \boxed{\quad
                 \int_{a+t}^\infty w\le C_j t^{-4j}\|u\|^2
                                      \qquad(t>0).
                  \quad}                                           \tag{4}
$$
取 $\varphi$ 偶 Schwartz，$\varphi(0)=1$，逆 Fourier 支撑在 $[-1,1]$。一维波速一给 $\varphi(t\sqrt D)\mathbf1=1$ 于 $r>a+t$。事实上对支在该区间内紧集的普通测试 $h$，取一个紧支、属于 $D$ 算子域、在扩宽 $t$ 后的区间上恒一的窗 $v$。可在两端过渡段使 $wv'$ 为光滑紧支函数，归一原函数。因 $Dv$ 在扩宽段为零，$\langle v,\cos(l\sqrt D)h\rangle$ 在 $|l|\le t$ 二阶导数为零，且等于以 $\mathbf1$ 代 $v$ 的配对。取窗平均即得。再用 $\|\varphi(t\sqrt D)D^j u\|\le C_j t^{-2j}\|u\|$ 即为 (4)。

这里波速一对可测权仍成立。对算子域初位移、零初速度，设波为 $v(l,r)$。在流动上尾以非负光滑递增窗 $\chi(r-b-l)$ 测能量 $\tfrac12\int\chi(|v_l|^2+|v_r|^2)w$。按型分部，其时间导数为 $-\tfrac12\int\chi'|v_l+v_r|^2 w\le0$。低段对称。乘子保零端型域，恒零的速度及初位移使外部波保持为零。任意普通紧带初值可在略宽带用这种算子域向量二次逼近，先取紧支光滑函数，再将其导数以 $\psi/w$ 在 $L^2_w$ 逼近，$\psi$ 光滑内紧且 $\int\psi/w=0$，用 $1/w$ 局部可积修正积分。于是由余弦收缩及支撑闭性得所用的传播。

选定 $N\ge1$ 使 $4N>q$。在任一尾段都不可能 $\mathbf1\in\operatorname{Ran}D^N$，否则 (4) 的二幂和给有限 $q$ 次矩。现设 $h$ 属于 $L$ 的所有幂域，某一 $L^n h$ 在 $(a,\infty)$ 上消失。则
$$
                     L^N h=0\quad\text{于 }(a,\infty) .             \tag{5}
$$
若有最高的非零尾 $h_i=(L^i h)|_{(a,\infty)}$，解 $(wh_i')'=0$ 及有限导数能量给 $h_i$ 是非零常数。对 $0\le b<i$，
$$
                       D(h_b-h_b(a))=h_{b+1}.
$$
这是零左端值的型等式，先测左端零的紧支测试，再按稠密性得到算子式。常数可减因尾体积有限。于是若 $i\ge N$，连续反解给 $\mathbf1\in\operatorname{Ran}D^N$。具体从 $h_{i-1}-h_{i-1}(a)$ 开始，逐步得到 $h_{i-j}$ 为 $\mathbf1,D^{-1}\mathbf1,\dots,D^{-j}\mathbf1$ 的组合，最高项系数为 $h_i$；下次将已知可反解的低次项逐个减掉即可。这给 (5)。无非零尾时或 $n\le N$ 时 (5) 直接由局部算子式成立。

## 统一次数后再取稠密极限

取 $v$ 同时在有限自旋、长度 $\le a$ 及所有质量幂域。用[有限体积稿 (6) 前](volume.md#去掉自旋消元的质量幂)的有限多项式，有某个 $n$ 使 $H^n Qv$ 也在长度 $\le a$。由 (2) 得 $h=W^*Qv$ 属于全部幂域，$L^n h$ 在尾部消失，故由 (5)
$$
                     \mathbf1_{(a,\infty)}L^N W^*Qv=0 .            \tag{6}
$$
若 $f\in\operatorname{Dom}L^{N+1}$ 在 $(0,a)$ 上为零，则
$$
               \langle v,Q W L^N f\rangle
                         =\langle L^N W^*Qv,f\rangle=0.
$$
此时左端已无作用在输入 $v$ 上的无界乘子。用 12 [有限静止自旋交 (1)](../../20261212-ising-12-scale-flow/finite.md)及余弦磨光，在任何严格小于 $a$ 的长度带上逼近任意普通向量。得到 $B L^N f$ 在 $(0,a)$ 为零，零端连续代表也为零。

这正是[端点引理 (1)](tracejet.md)。由正谱在零聚集且没有零本征值，$B$ 是标量。再用 $Bg=0$，得 $B=0$，即 $QW=0$。同有限体积稿末段，额外点源 $s$ 只有零自旋，故消失，$X$ 固定，与反设矛盾。

## 边界

[有限体积](volume.md) Git blob 为 fa619269768a，点源稿 005d8a6983c8。本文及端点引理是自查候选，未独立复核上游链或作 Lean 核验。一般情形还应证明单次局部条件，或走其它路线。若共同分量有全部有限矩，上面没有理由预先指定一个能支付每个自旋带的共同次数，尚不能用 (6)。
