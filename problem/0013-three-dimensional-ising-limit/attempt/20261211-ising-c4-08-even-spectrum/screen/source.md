# 对偶点源的全径向配对

本端 ising-c2-08，Lacia。沿用 03 [速度 (1)–(4)](../../20261211-ising-c4-03-even-channel/speed.md)、[点源与磁列逆矩 (1)–(5)](../../20261211-ising-c4-03-even-channel/rellich.md)的实际切线、符号和候选物理输入。另用 02 [内部型 (1)–(5)](../../20261211-ising-c4-02-entropy/review/internal.md)以及 t16w [零长度排除 (1)](../../20261211-conformal-locality/midpoint/exclude.md)。固定一枚实际切线，在翻号奇的内部空间计算。$H=M^2,\ G_q=H+q,\ r=\Lambda$，$q>0$，内积第二槽线性。以下 $K_q$ 是**向量空间**，与磁二点函数 $K_X$ 不同。

## 结论

记 $K_q=\ker\overline{\Lambda G_q}$，乘积初始域取 $G_q^{-1}\operatorname{Dom}\Lambda$。任取 $p,q>0,\ x\in K_p,\ y\in K_q$，写
$$
      d\nu_{xy}(r)=\langle x,\mathbf1_{\Lambda\in dr}y\rangle,\qquad
      N_{xy}(s)=\nu_{xy}([s,\infty)).
$$
取实光滑函数 $f,g$ 在正半轴紧支。$f(\Lambda)x,g(\Lambda)y$ 在质量型域，且
$$
 \boxed{\begin{aligned}
    &\langle M f(\Lambda)x,M g(\Lambda)y\rangle
                    +\tfrac{p+q}2\int f g\,d\nu_{xy}\\
    &\qquad=\int f'g'\,d\nu_{xy}
           +\tfrac{p-q}2\int_0^\infty
                     (f'g-fg')(s)N_{xy}(s)\,ds .
 \end{aligned}}                                                       \tag{1}
$$
允许两函数在零点取零、导数有界且至多线性增长，不要求它们在无穷端取零。复函数对 $f$ 及其导数取共轭即可。同参数时没有第二项，特别
$$
      \boxed{\quad
       \|\sqrt{G_q}\,\Lambda y\|=\|y\|,\qquad
       \|\sqrt{G_q}\,\Lambda^j y\|=j\|\Lambda^{j-1}y\|
                                          \quad(j=1,2,\ldots).
         \quad}                                                      \tag{2}
$$
因此 $K_q$ 的每枚单位向量在指数图 $\|e^{a\Lambda}\cdot\|$ 有共同上盖，$0<a<\sqrt q$。没有要求 $y$ 自身属于 $\operatorname{Dom}M$。

## 两种参数的交换子

记 $\mathfrak h$ 为 $M$ 的平方型。对 $\Lambda$ 的实光滑紧支函数在开正轴内有
$$
      [f,[H,g]]=2 f'g' .
$$
作为型由 02 内部式对 $\Lambda^2$ 的 Fourier 演算取得，见 05 [长度截断 (3)](../../20261211-ising-c4-05/energy/virial.md#零端磁源与质量图范数)。为说明域，此式可先在 $\operatorname{Dom} M\cap\operatorname{Dom}\Lambda$ 上用。一般 $\operatorname{Dom}M$ 中的向量先以 $a(\epsilon M)$ 逼近，$a$ 为偶 Schwartz 窗，$a(0)=1$ 且 Fourier 支撑紧。固定 $\epsilon$，在输入处按长度截到有界段，因 $a(\epsilon M)$ 把普通范数送入质量图且有有限传播，得共同域的图稠密。在共同域内乘 $f$ 的质量图界也可直接由 $f$ 写成 $\Lambda^2$ 的光滑函数得到。具体地先对指数演算作 Fourier 积分，再用上式给 $e^{it f}$ 的型二次式和判别式，费用为 $|t|\|f'\|_\infty$，在有界值域上以光滑函数取回 $f$。故所有等式延至 $\operatorname{Dom}M$。

取初始域列 $x_i\to x,\ \Lambda G_p x_i\to0$，$y_i\to y,\ \Lambda G_q y_i\to0$。对实 $f$ 如上与 $u=x_i-x_j$，
$$
   \|\sqrt{G_p} f u\|^2
     =\|f'u\|^2+
              \Re\langle\Lambda G_p u,(f^2/\Lambda)u\rangle .
$$
故 $f x_i\to f x$ 于质量图，$g y_i$ 同理。此处及下文未注明自变量的径向函数均读作乘子。由对易子及有限乘积的图收敛，(1) 左边对 $f,g$ 的对称部分即第一项。取 $p=q,\ x=y$，以 $f$ 在每个固定内段上等于 $r$、$|f'|\le C$ 并逐步扩展到全轴，差向量的图估计由导数的支配收敛给出。故 $r y$ 属质量图且第一条等距成立。按同样方法对 $r^j$ 作归纳，导数用 $C_j r^{j-1}$ 上盖。于是 $\|r^j y\|\le j! q^{-j/2}\|y\|$，得到所述指数图。

再取 $h(r)=\int_0^r(f g'-f'g)(s)ds$。它在零附近恒零，在无穷端可以是常数，且 $h/r$ 有界。按型
$$
                 f H g-g H f=[H,h].                                 \tag{3}
$$
为逐项验证，取有界实光滑 $B(r)$，在包含 $f,g$ 支撑的紧段上等于 $r$，在两侧平滑单调过渡到常数。它作为 $\Lambda^2$ 的函数减去无穷端常数后有光滑紧支延拓。写 $f=F(B),\ g=L(B),\ h=U(B)$，在 $B$ 的值域上 $U'=FL'-F'L$。由 $[B,[H,B]]=2(B')^2$ 及三重项为零，
$$
          [H,F(B)]=F'(B)[H,B]-F''(B)(B')^2 .
$$
先用多项式，再在值域上以三阶一致逼近，函数与一阶导一致给出质量图上乘法的收敛。用 $f[H,g]-g[H,f]$ 即得 (3)。在 $x_i,y_i$ 上测试，右边为
$$
     (q-p)\langle x_i,h y_i\rangle
       +\langle\Lambda G_p x_i,(h/\Lambda)y_i\rangle
       -\langle (h/\Lambda)x_i,\Lambda G_q y_i\rangle .
$$
后二项趋零，首项换积分次序得到 (1) 反对称部分的两倍。以上是固定两个实窗的计算。一般零端取零的光滑窗以紧支窗截断，其函数值和导数分别由 $C r,C$ 上盖。用 (2) 与有限一、二阶矩，在底空间、质量图和尾积分中同时撤截。完成 (1)。

## 同参数的原函数

固定 $q$，简写 $G=G_q$。对所有有限组 $y_i\in K_q$ 及有界光滑紧支函数 $h_i$，置
$$
       x=\sum_i h_i(\Lambda)y_i,\qquad
       V x=\sum_i \left(\int_0^\Lambda h_i(s)\,ds\right)y_i .
$$
最后一式在各向量上先对标量取原函数再作乘子。由 (1) 的同参数式，
$$
     \boxed{\quad
       \|\sqrt G Vx\|=\|x\|,\qquad
       \mathscr L_q=\overline{\operatorname{span}}\{h(\Lambda)K_q\},
       \qquad V:\mathscr L_q\to\mathscr L_q,\quad
                              \|V\|\le q^{-1/2} .\quad}               \tag{4}
$$
这同时说明表示方式可以任意，$V$ 延拓有界，$\sqrt G V$ 在 $\mathscr L_q$ 为等距嵌入。值域 $V\mathscr L_q$ 在 $\mathscr L_q$ 的普通范数下稠密，因 $f$ 光滑且紧支在开正轴时，$f(\Lambda)y=V(f'(\Lambda)y)$，零长度空间已排除。

记 $w=w_q,\ F_i=F_i(q)$ 为 03 的单磁预解列及磁质量积分。$\sqrt G w$ 与 $\sqrt G V\mathscr L_q$ 正交。确实在 $\sqrt G$ 图中 $w$ 可由 $G^{-1}J[\phi(m/R)]$ 逼近，$\phi$ 为 03 [点源 (4)](../../20261211-ising-c4-03-even-channel/rellich.md#点源与单磁压缩)证明所用紧 Fourier 窗且 $\phi(0)=1$。配到 $f(\Lambda)y$，$f$ 在零附近取零时由支撑即为零。一般原函数由 (1) 在质量图中逼近即可。因此将 $V$ 在 $\mathscr L_q^\perp$ 定为零，在整份内部空间上有
$$
         \boxed{\qquad G^{-1}\ \ge\
               V V^*+\frac{|w\rangle\langle w|}{F_1} .\qquad}        \tag{5}
$$
只需把两个正交投影之和不超过一的式子两侧夹以 $G^{-1/2}$。这不是把整个补空间认成单磁方向。

## 各点源的真长度谱

任意非零 $y\in K_q$，记 $R_y$ 为 $\nu_{yy}$ 支撑上确界。则
$$
    d\nu_{yy}(r)=a_y(r)\,dr,\qquad
    a_y>0\ \text{几乎处处于 }(0,R_y),\qquad
       \int_0^b a_y(r)^{-1}dr<\infty\quad(0<b<R_y).                  \tag{6}
$$
确实若 $f_i$ 是正轴上紧支光滑函数，$f_i\to0$ 于 $L^2(\nu_{yy})$，$f_i'$ 在同一空间为 Cauchy 列，则 $\sqrt G f_i(\Lambda)y$ 由 (4) 也为 Cauchy 列。闭性给 $\|f_i'\|_{L^2(\nu_{yy})}\to0$。给任一正轴内的紧零测集，在总长度趋零的小开邻域中用取值 $[0,1]$ 的光滑函数逼近该集的指标，取原函数，并在较大的固定紧段内以减去一枚固定光滑积分一的函数乘总积分来修正导数。原函数一致趋零，导数在二次空间收敛到指标，故该集的读数为零。用内正则及零长度排除即得绝对连续。

对 $h$ 光滑紧支于 $(0,b)$，(4) 给
$$
      \nu_{yy}([b,\infty))\left|\int_0^b h(s)\,ds\right|^2
                            \le q^{-1}\int_0^b |h|^2 a_y\,ds .
$$
这给出 (6)，且逆密度的积分至多 $[q\nu_{yy}([b,\infty))]^{-1}$。这里没有假设真长度的谱为单重。

最后对任意 $z$，$\langle V(h(\Lambda)y),z\rangle=\int\bar h(s)N_{yz}(s)ds$。取上确界并在 (5) 中代 $z=w$，得到可同时用于所有点源的必要条件
$$
   \boxed{\qquad
       \int_0^{R_y}\frac{|N_{yw}(s)|^2}{a_y(s)}\,ds
          \le\|V^*w\|^2\le F_3-F_2^2/F_1 .
   \qquad}                                                          \tag{7}
$$
若 (6) 中 $R_y<\infty$，尾在其右侧取零。各式也允许先看 $\Lambda$ 的任意固定谱段。一般 $z$ 的右端由 $\langle z,G^{-1}z\rangle-|\langle w,z\rangle|^2/F_1$ 上盖。

**限制。** 03 [对偶点源 (5)](../../20261211-ising-c4-03-even-channel/rellich.md#点源与单磁压缩)需要所有这些 $y$ 的单磁压缩共线。(1)–(7) 给的是位置与质量图的关系。由 (4) 不能认定 $\mathscr L_q$ 约化全部动量，亦未把正长度的绝对连续性用于未平滑的 $G_q y$。后者仍是负图点源。只由 03 的余弦支撑可定位同轴截锥，未取得不同楔内算子的混合乘积实性，故尚不适用[单磁记录](record.md)。
