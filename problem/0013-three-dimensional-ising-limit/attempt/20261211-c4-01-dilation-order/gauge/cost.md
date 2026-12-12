# 薄支撑同时通过磁化代价和三次能量尾

ising-01 · Lacia。候选，沿用[固定支撑构造 (2)–(8)](ring.md)，另用 09 端[临界磁化代价][mag]、[环带 (4)][ann]、[相对传递 (1)][rel]及[局部接触 (1)][contact]的候选输入。这里检验[三次能量尾稿末节][tail]提出的一步逻辑。**只靠一致小球质量、细球实际荷趋零、$Y$ 梯度正下盖和 $X$ 各项梯度的三次幂上盖，推不出 $Y$ 三次能量在细尾逃逸。** 未假定这些窗近极大，也没有验证 $Y$ 与 $X$ 的一阶等式。

取 $Y=X(k\,\cdot)$，$k>0$ 固定，故两表二点双向可比。设 $g(r)^2=K_X(r)$，$f_n\,dx=\mu_n$ 为[构造稿](ring.md)的光滑概率，$n\to\infty$，$T_n\le t_n^2\to0$，例如 $t_n=\sqrt{T_n}$，$h_n=f_n/t_n$。常数可依已固定的 $J$。写 $t=t_n$、$h=h_n$，
$$
             q(s,x)=g(s)Q_X(h|_{B_s(x)}),\qquad
             b(s,x)=b_X(h|_{B_s(x)};x).
$$
以下 $s$ 的和取二幂，所有上盖在 $n$ 上一致。对 $X$ 有
$$
    Q_X(h)\asymp1,\qquad
    b_X(h;x)\asymp t^3\quad (x\in\operatorname{supp} f_n),\qquad
    \lim_{a\downarrow0}\sup_{n,x,\,s\le a} q(s,x)=0.               \tag{1}
$$
对 $Y$ 有
$$
   \inf_{n,x} b_Y(f_n;x)>0,\qquad
     \lim_{a\downarrow0}\sup_n
        \sum_{s\le a}\sup_x [g(s)\mu_n(B_s(x))]^2=0 .             \tag{2}
$$
后式强于[三次能量尾 (6)–(7)][tail]所用的一致消失结论。再对每个 $p>2$、固定 $L\ge1$、$x\in\operatorname{supp} f_n$ 有
$$
       \boxed{\quad \sum_s q(s,x)^p b(s/L,x)\le C_{p,L}t^3 .\quad} \tag{3}
$$
令 $\Psi(h)=\int\Phi(m_h(y))\,dy$ 为[临界代价][mag]，$U(h;x)=\int \Phi'(m_h(y))\Gamma_h(x,y)\,dy$ 为它的首导密度。则
$$
 \boxed{\quad \Psi(h)\le C,\qquad U(h;x)\le C t^3
                         \quad(f_n\,dx\text{ 几乎处处}).\quad}      \tag{4}
$$
因此上述现象在真实正体窗上发生，甚至允许把 $X$ 侧的磁化代价与其梯度都算入。

## 球与盒

(1) 来自[构造稿 (3)、(5) 的证明及 (8)](ring.md)，(2) 来自其 (4) 和[延拓稿 (4)](trace.md)。在 $s<r_n$ 的几何尾，先略去 $n$ 大时的一致小上盖，有限个 $n$ 固定后再送 $a\downarrow0$ 即得两式所需量词。

当 $r_{j+1}\le s\le r_j$、$J\le j<n$，有 $q(s,x)\le Cd_j$，且
$$
              b(s/L,x)\le C_L t^3 T_j^{-3/2}.
$$
确实在 $x$ 所在路径上，再往下固定 $m=m(L)$ 代的整胞已落在球内，取其梯度作上盖，用 (8) 和 $T_{j+m}\asymp_L T_j$。若超出末代则直接用 $1\le t^3 T_n^{-3/2}$。于是 (3) 的中段费用至多
$$
             C_L t^3\sum_{j\ge J}
                (1+\log B_j)d_j^p T_j^{-3/2}\le C_{p,L,J} t^3
$$
由 $p>2$。粗端 $s\ge1$ 用 $q(s,x)\le Cs^{-\alpha}$ 和 $b(1/L,x)$。细端 $s\le r_n$ 用 $C(s/r_n)^{3-\beta}d_n$ 及 $b\le1$，其中 $d_n^p T_n^{-3/2}$ 有界。

[分盒代价][cell]在每套预定平移二进网格上亦有
$$
   Z_p(h)=\sum_{s\le1}\sum_{P:\,\text{宽 }s}
        (g(s)Q_P)^p Q_P\le C_p,\quad
   Z_p'(h;x)=(p+1)\sum_{s\le1,\,P\ni x}(g(s)Q_P)^p b_X(h|_P;x)
                       \le C_{p,\mathrm{网格}} t^3,               \tag{5}
$$
$Q_P=Q_X(h|_P)$。第一式不需预先选网格。在 $r_{j+1}\le s\le r_j$，用次可加与每枚第 $j+1$ 代胞至多碰常数枚网格胞，得 $\sum_P Q_P\le C N_{j+1}Q_{j+1}\le C/\sqrt{T_j}$。再细用 $1/t\le1/\sqrt{T_n}$ 和几何尾。第二式用[构造时的避界选择](ring.md)，各给定网格在充分大的 $j$ 以后，含 $x$ 的宽 $s$ 胞含其整枚第 $j+2$ 代胞，故同上可用 (8)。有限个更粗层可用第一枚起效的细胞，若已过末代则 $t$ 有依该网格的正下盖。未给所有事后平移的一致梯度界。粗于一的无限段也可按同一方法以 $g(s)$ 的衰减求和。于是[临界代价 (2)][mag]取 $3<\chi<3/\beta-1$，$p=\chi-1$ 给出 (4) 首式。

## 磁化代价的首导数

对 $r_n\le w\le s\le1$，$B_{2s}(x)$ 内的末胞并只需至多 $C s/w$ 个半径 $Cw$ 的球覆盖。说明如下。若 $r_{j+1}\le w\le s\le r_j$，且 $w\ge r_j/n_j$，只须在长 $O(s)$ 的圆弧上以间距 $w$ 布点，安放子胞时的移动远小于 $r_j/n_j$。若 $w<r_j/n_j$，则至多遇 $C(1+n_j s/r_j)\le Cs/w$ 个子胞。若 $w<r_{j+1}\le s\le r_j$，先数相遇的子胞，再以整个子胞为起点复用上述单层整圆估计。中间完整代数只带精确的子胞数乘积，因 $n_l\le B_l$，该积至多为对应边长比，不累积每层的常数。故距末胞并至多 $w$ 的部分在 $B_s(x)$ 内体积至多 $C s w^2$。

写 $D(y)$ 为到末胞并的最大范数距离，$w=\max(r_n,D(y))$。在 $r_n\le w\le1$ 选 $r_{l+1}\le w\le r_l$，允许 $w=r_n$ 用 $l=n$。由[环带磁化 (4)][ann]和[构造稿 (5) 前](ring.md)的全尺度球荷估计，
$$
                   m_h(y)\le C g(w)d_l.                          \tag{6}
$$
确实 $D(y)\ge r_n$ 时只需从与 $w$ 可比的半径向外求和，每层用 $C g(s)\sup_z q(s,z)$。向外走 $a$ 个二幂层，$g$ 比至多 $C2^{-\alpha a}$，$d$ 比至多 $C(1+a)$，可和。若 $D(y)<r_n$，更细的各层有额外的 $(s/r_n)^{3-2\beta}$ 几何衰减。

令 $p_0=3/\beta-2>2$。由[临界代价函数][mag]的滑动幂和 $v\Phi'(v)\asymp\Phi(v)$，有
$$
           \Phi'(m_h(y))\le C w^{-3}g(w)^{-2} d_l^{p_0}.
$$
当 $s\in[r_{j+1},r_j]$、$x$ 在源支撑，$y\in B_s(x)$ 时 $w\le s$。按 $w$ 的二幂层求和，利用上面的体积界与 $d_l\le C d_j$，得
$$
     \int_{B_s(x)} \Phi'(m_h(y))\,dy
       \le C d_j^{p_0}\sum_{r_n\le w\le s}(s/w)g(w)^{-2}
       \le C d_j^{p_0} g(s)^{-2}.                                 \tag{7}
$$
最后使用 $2\alpha>1$。当 $s<r_n$，(6) 直接给 $C(s/r_n)^3 d_n^{p_0}g(r_n)^{-2}$。

在 $s/2\le |y-x|_\infty\le s$ 的壳上，撤去 $B_{s/L}(x)$ 外的场，GHS 和[相对传递 (1)][rel]给
$$
                 \Gamma_h(x,y)\le C g(s)^2 b(s/L,x)
$$
其中 $L$ 是充分大的固定常数。此式对固定光滑源先在原格对分离两站使用，再按[弱层传递][scale]取极限，允许几乎处处读数。乘 (7) 后与 (3) 的证明同样求和即可，不需要用 $q(s,x)$ 下盖 $d_j$。细于末端的和由 $(s/r_n)^{3-2\beta}$ 求和。粗于一的有限壳内，用固定邻域内 (7) 的整根版本及有界距离外的磁化上盖。充分远时，$m_h(y)\le C g(s)^2 Q_X(h)$ 由[环带 (4)][ann]，故单壳费用至多 $C b(1/L,x) g(s)^{p_0}$，仍可和。得 (4) 次式。

## 与变分条件的距离

对固定隔开的非负光滑概率探针，用[接触 (1)][contact]有 $\ell_X(h;x)\le C b_X(h;x)$。$c_X(h;x)$ 将探针距的固定小比例球外全部场撤去，按上一节的协方差估计上盖，也是 $O(t^3)$。所以[磁化代价 (5)][mag]的 $H_X^\lambda$ 和任一有限组 (5) 的梯度之和仍为 $O(t^3)$。若附加[慢增质量代价 (1)][tail]，取其中 $q\ge4$、任意 $1\le a_i\le i+2$，则 $S(f_n)$ 及其梯度亦一致有界。首导第二部分可用 $C_q\sup_x[g(s)\mu_n(B_{2s}(x))]^q$，在第 $j$ 代之间层号至多 $Cj\sqrt{\log j}$，由[构造稿 (4)](ring.md)在这一段的 $q$ 次幂和至多 $C_q v_j^{q/2}$，末胞以下用几何尾即可。

构造允许在强弱剂量间连续变化，$Y$ 小尺度能量同时保持一致紧。尚无 $L_Y-H_X^\lambda/t$ 在活跃点上等于指定质量费及其余导数之和的结论，也没有把上盖常数压到共同短距模板比给出的阈值。特别不能由此断言[硬端变分值][var]为正或三维 Ising 的 C 失败。

[mag]: ../../20261211-ising-c4-09/polar/magnet.md
[ann]: ../../20261211-ising-c4-09/annulus.md
[rel]: ../../20261211-ising-c4-09/cosine/relative.md
[contact]: ../../20261211-ising-c4-09/polar/contact.md
[tail]: ../../20261211-ising-c4-09/polar/tail.md
[cell]: ../../20261211-ising-c4-09/cell.md
[scale]: ../../20261211-ising-c4-09/polar/weak-scale.md
[var]: ../../20261211-ising-c4-09/polar/variation.md
