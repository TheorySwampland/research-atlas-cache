# 相切圆盘的交叉余量是两列最小范数延拓的代价

本端 ising-03，Lacia。2026-12-12 UTC。使用[向量条带 (1)–(4)](strip.md)、[奇差 (1)–(4)](cubic.md)、06 [双截锥交 (1)](../../20261211-c4-06-exterior-response/disk/intersection.md)、[Hardy 交 (1)–(5)](../../20261211-c4-06-exterior-response/disk/hardy.md)及各自候选上游。Bessel 变换与 t16w [磁点 (1)、(6)](../../20261211-conformal-locality/disk/center.md)相同。这里把两份实平方差在一个 Hardy 核内同时延拓，再取各个 Laurent 系数。得到任意实输入的单调二次量，每个尺度增量有精确平方和。

固定三维最近邻单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线。采用增广网，$D_c$ 本页取**外正则**盘。对同一切线除至多可数个半径外也可读成开盘。先在无例外半径证明，再由末节延伸到每个外正则盘。

## 单调代价

用奇差稿的 $A=Q_+$、$B=Q_-$、$D(c)=K_W-K_{D_c}$、$\eta=\Delta_W^{1/4}a$，其中 $a$ 是某枚固定相切盘实空间向量或有限个实磁点的组合。保持 $a$ 固定。置
$$
 \mathcal L=L^2((0,\infty),ds;\mathcal H),\qquad
    (\mathcal B f)(s)=\int_0^\infty J_0(2\sqrt{su})f(u)\,du,\qquad
      E_A(t)(s)=\mathbf1_{\{s<t A\}},\qquad E_A=E_A(1)
$$
及交换 $A,B$ 的记号。$J_0$ 为零阶 Bessel 函数。$\mathcal B$ 是自伴酉，可用 $\mathcal B[e^{-au}]=a^{-1} e^{-s/a}$，$a>0$，在稠密指数族上核实。

对 $j=0,1,\ldots$，记 $P_A(s)=\mathbf1_{\{s<A\}}$，$P_B(s)$ 同理。令 $g^A_j(s)=P_A(s)\,s^j\eta/j!$，$f^A_{j,t}$ 为下列条件的最小范数解，
$$
 \boxed{\qquad
   E_A f^A_{j,t}=g_j^A,\qquad
       E_B(t)\mathcal B f^A_{j,t}=0,\qquad
        \delta^A_j(t)=\|f^A_{j,t}-g_j^A\|^2 .
       \qquad}                                                       \tag{1}
$$
下标 $j$ 为零时省去。同样定义 $f^B_{j,t},\delta^B_j(t)$。这两份问题的约束含真实的谱投影顺序。$\eta$ 的两份单侧指数图使 $g_j$ 均有有限范数。

存在 $t_*>0$，对所有 $j$ 和 $0<t<t_*$ 两份解都存在，且
$$
 \boxed{\begin{aligned}
     0\le\delta^A_j(t)&\le C^{2j+2},\qquad
                   \lim_{t\downarrow0}\delta^A_j(t)=0,\\
     \delta^A_j(t)-\delta^A_j(s)
         &=\|f^A_{j,t}-f^A_{j,s}\|^2
                   &&(0\le s\le t<t_*).
 \end{aligned}}                                                      \tag{2}
$$
零参数时取 $f^A_{j,0}=g_j^A$。$B$ 亦同。因而任意相邻且不交叠的尺度段，最优解的增量互相正交。尤其沿 $t_n=t_0 2^{-n}$，$n\ge0$，全部增量的范数平方和恰为 $\delta^A_j(t_0)$。

用奇差稿的 $q_1=\langle\eta,(A+B)\eta\rangle$ 和 $C_{AB}=\langle A^2\eta,B\eta\rangle+\langle A\eta,B^2\eta\rangle$。则
$$
 \boxed{\begin{aligned}
    \langle\eta,D(c)\eta\rangle-cq_1+c^3 C_{AB}
      &= c\big(\delta^A(c^2)+\delta^B(c^2)\big)+o(c^3),\\
    \tfrac14\sum_{\epsilon=\pm1}\|r^\epsilon(\eta)\|^2
      &= c\big(\delta^A(c^2)+\delta^B(c^2)\big)+o(c^3).
 \end{aligned}}                                                      \tag{3}
$$
$r^\epsilon$ 为 02 [三阶 (4)](../../20261211-ising-c4-02-entropy/isolate/cubic.md)的两侧轨道剩余。故三次商的一列上盖等价于
$$
          \liminf_{t\downarrow0}
                  \frac{\delta^A(t)+\delta^B(t)}{t}<\infty .
                                                                    \tag{4}
$$
可只读二幂序列，因两项单调。该条件给两份交叉半阶图。未证明 (4)，单凭 (2) 不能保证线性增长。

## 从 Hardy 交取同一个评价核

在 06 的带中取 $q=-e^z$，得到上半平面。用 Jacobian 的解析平方根作酉换元，边测度 $ds$ 换成 $dq$ 时乘 $(-q)^{-1/2}$。此处可直接用边界 Cauchy 核验证满射。具体为带内的紧频率光滑 Fourier 逆变换在两端实向任意幂衰减，换元后上下小大半圆的 Cauchy 积分余量趋零，故有上半平面 Hardy 边值。反向先取半平面的有理 Cauchy 核，回带后在两端指数衰减，再用两侧稠密性和边范数等距。取磁波 Hilbert 空间值时先用有限和。以正相位 Fourier–Laplace 变换把半平面 Hardy 空间表示在 $\mathcal L$。06 的两个单侧内乘子分别是
$$
                    e^{-icA/q},\qquad e^{iq cB}
$$
乘上可省掉的右常酉。第二个的像的正交补为 $E_B(c)\mathcal L$。第一个的正交补为 $\mathcal B E_A(c)\mathcal L$，因为 $\mathcal B$ 在半平面函数上为 $F(q)\mapsto(i/q)F(-1/q)$，由指数族立即验证。记
$$
       P=E_B(c),\quad L=\mathcal B E_A(c)\mathcal B,\quad
       N=\text{到 }\overline{P\mathcal L+L\mathcal L}\text{ 的投影}.
$$
由 06 的交等式，$N$ 恰为盘内乘子像的补投影。即使两份像的夹角没有统一下界，该式也有效。

对 $\Im z>0$ 置 $Y(z)=N[e^{izs}\eta]$。记
$$
           V(z)=U_{D_c}(-\log z)U_W(\log z)\eta\quad(z>0)
$$
并用前稿向量级数延拓。本页 $V$ 自变量已取指数。06 的盘乘子 $\Theta$ 满足 $\Theta(-\bar z)^*\eta=V(z)$ 于上半环域，因正实边相同且可逐标量反射零差。故对 $z,w$ 在上半环域内，
$$
 \begin{aligned}
    \langle Y(z),Y(w)\rangle
          &=\frac{i}{w-\bar z}
                   \big(\|\eta\|^2-\langle V(z),V(w)\rangle\big),\\
    P Y(z)&=E_B(c)e^{izs}\eta,\qquad
    \mathcal B L Y(z)=E_A(c)\frac i z e^{-is/z}\eta .
 \end{aligned}                                                      \tag{5}
$$
内积第二槽线性。首式正是 06 评价核公式减法，未归一的标量核范数平方为 $1/(2\Im z)$。

## 越过两条实边

因 $V$ 在正实轴保范数，$\langle V(\bar w),V(w)\rangle=\|\eta\|^2$ 在全环域成立。因此 (5) 首式右边视 $\bar z,w$ 为独立变量时在相等处可去。由此 $Y$ 在整个稍小环域有单值向量延拓。说明这一步的范数控制。以已知向量点为心作 Taylor 展开，系数的 Gram 即由右边的二重 Taylor 展开给出。因此只要两变量的共轭配对圆盘仍在环域内，就有向量幂级数收敛，可逐个圆盘继续。沿两条路径所得向量与起始开集的每个 $Y(z)$ 的配对相同，并且向量均属于初始闭张成，故单值。第二行由单侧指数图及唯一性同样延拓。

写 $Y(z)=\sum_{j\in\mathbb Z}y_j z^j$。在 $|z|=d/c$ 与 $|z|=c/d$ 上取固定充分小 $d>0$，由前稿的 $V$ 级数上盖，(5) 给 $\|Y(z)\|^2\le C/|z|$。确实离开实轴用分母，靠近实轴可先减 $V(\bar z)$ 并用稍大环域的 Cauchy 导数界。因而
$$
                \|y_j\|\le C^{j+1}c^{j+1/2},\qquad
                \|y_{-1-j}\|\le C^{j+1}c^{j+1/2}
                  \qquad(j\ge0).                                    \tag{6}
$$
每个系数属于 $N\mathcal L$，给定 $P,L$ 两投影的数据时它是唯一的最小范数解。按 (5) 第二行，$j\ge0$ 时 $Ly_j=0$，$P y_{-1-j}=0$，且
$$
       y_j(cs)=i^j c^j f^B_{j,c^2}(s),\qquad
       (\mathcal B y_{-1-j})(cs)=i(-i)^j c^j f^A_{j,c^2}(s) .
                                                                    \tag{7}
$$
这里使用 $\mathcal B$ 反转伸缩。故 (6) 给 (1) 的可解性与 (2) 的指数界。代价之差是最优延拓的距离平方，因为 $t$ 增大时闭仿射解集缩小，较小参数的最优解正交于两个解之差。

## 每阶的零端

用两份单侧强极限，即[奇差稿 (3)](cubic.md)，有 $V(z/c)\to e^{izB}\eta$ 在小的去心圆盘中逐紧强收敛。将两参数均除以 $c$ 代入 (5)，再将核除以 $c$，得到极限核
$$
        \frac{i}{w-\bar z}\big(\|\eta\|^2-
                        \langle e^{izB}\eta,e^{iwB}\eta\rangle\big)
             =\int_0^\infty
               \langle P_B(s)e^{izs}\eta,P_B(s)e^{iws}\eta\rangle ds .
$$
分母可去处也由导数收敛。取两圆周上的系数，得 $c^{-2j-1}\|y_j\|^2\to\|g^B_j\|^2$。对于负次，以 $(i/z)Y(-c/z)/\sqrt c$ 代入 (5) 得到相同的极限核，$B$ 换成 $A$，因 $V(-c/z)\to e^{izA}\eta$。该向量的 $z^j$ 系数范数正是 $c^{-j-1/2}\|y_{-j-1}\|$。结合 (7) 证完 (2)。

## 与三阶差接合

取 $z=-i\epsilon$，$\epsilon=\pm1$。由 (5) 得
$$
 \begin{aligned}
       2\|Y(-i\epsilon)\|^2
          &=\epsilon(F_\epsilon-\|\eta\|^2),\\
       P Y(-i\epsilon)&=E_B(c)e^{\epsilon s}\eta,\qquad
       \mathcal B L Y(-i\epsilon)=-\epsilon E_A(c)e^{\epsilon s}\eta .
 \end{aligned}
$$
$F_\epsilon$ 是奇差稿的盘内外读数。置 $Z(z)=(1-P-L)Y(z)$。平方展开得
$$
   2\|Z(-i\epsilon)\|^2
       =\epsilon\big(F_\epsilon-
        \langle\eta,(e^{2\epsilon cA}+e^{2\epsilon cB}-1)\eta\rangle\big)
            +4\Re\langle P Y(-i\epsilon),L Y(-i\epsilon)\rangle .
$$
末项为
$$
             -4\epsilon c^2\langle A\eta,B\eta\rangle
                                  -2c^3 C_{AB}+O(c^4).
$$
事实上交叉积分用 $J_0(2\sqrt{su})=1+O(su)$，两份 $e^{\epsilon s}$ 展开到一次，余项按各自单侧指数图逐项绝对可积。由 02 两侧差稿 (3) 及 (5) 后一式，故 $2\|Z(-i\epsilon)\|^2=\|r^\epsilon(\eta)\|^2+O(c^4)$。

最后将 $Z$ 的系数记作 $z_j$。由 (7)，$\|z_j\|^2=c^{2j+1}\delta^B_j(c^2)$，$\|z_{-1-j}\|^2=c^{2j+1}\delta^A_j(c^2)$，$j\ge0$。在两号的平方和中奇偶交叉抵消。零次和负一次给 (3) 的主项。一次和负二次的平方由 (2) 为 $o(c^3)$，它们与同奇偶主项的交叉要谨慎，因为粗界只有 $o(c^2)$。以下用两份正交性补一幂。

当 $j\ge0,\ k<0$，有
$$
      \langle z_j,z_k\rangle
            =\langle P y_j,L y_k\rangle+\langle y_j,y_k\rangle ,
 \qquad
      \langle y_j,y_k\rangle
            = i\sum_{l\ge0}\langle v_{j+1+l},v_{k-l}\rangle ,
                                                                    \tag{8}
$$
$v_j$ 是 $V$ 的系数。首式用 $Ly_j=P y_k=0$。第二式由 (5) 乘 $w-\bar z$ 后比较系数并向两头迭代。对 $(j,k)=(1,-1),(0,-2)$，第二式及奇差稿 (3) 依次给
$$
     -\tfrac12 c^3\langle B^2\eta,A\eta\rangle+o(c^3),\qquad
     -\tfrac12 c^3\langle B\eta,A^2\eta\rangle+o(c^3).
$$
另一方面 $P y_1=i s E_B(c)\eta$，$\mathcal B L y_{-1}=i E_A(c)\eta$，$P y_0=E_B(c)\eta$，$\mathcal B L y_{-2}=s E_A(c)\eta$。所以 $\langle P y_j,L y_k\rangle$ 依次等于上述两主项的相反数加 $O(c^5)$。具体按下式
$$
      \langle y_j-Py_j,y_k-Ly_k\rangle
                    =\langle y_j,y_k\rangle+\langle P y_j,L y_k\rangle
$$
计算，因中间两项各为零。两对交叉均为 $o(c^3)$。其余交叉由 (2)、(6) 即可。故两号求和后得 (3) 第二行，第一行由奇差稿 (2) 得到。

## 开盘半径

由 06 的交式和 $e^{\pm icQ_\pm}$ 强连续性，外正则实空间有
$$
      K(\mathcal C(D_c))=\bigcap_{c'<c} K(\mathcal C(D_{c'})).
$$
确实每份单侧空间在参数增大时递减，所属实投影由酉共轭强连续，故可分别取交。因而 $c'\uparrow c$ 时可只取无例外半径。相应 Tomita 图在固定楔图内同向取交，图投影强收敛，第一块即给模算子的强预解收敛。由于极限是标准空间，零及无穷端均无谱质量，各固定模时间的酉强收敛。向量 $V$ 在实段逐点强收敛，结合前稿的局部一致 Laurent 界，亦在固定小环域强收敛并可求导。故 (3) 首行左边连续。对右边的两份最优解，$t'\uparrow t$ 时仿射解集递减到端点的解集，因 $E_B(t')\uparrow E_B(t)$ 及交换两侧的公式。最优解强收敛由 (2) 和解的唯一性即得。两份轨道差的连续性可由 $x_c,z_c$ 的收敛、实模时间酉强收敛和有限权上的支配收敛取得。无例外参数上的 $o(c^3)$ 对其中所有足够小参数成立，故从左取极限也保留同一余量上盖。
