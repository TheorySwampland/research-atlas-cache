# 无限长线压强与有限原格的桥

沿用[线能量 (1)–(4)](energy.md)的记号与候选输入。给定一枚实际切线 $X$，设 $K_X(r)=g_X(r)^2$。场的单位可用固定探针或距一的二点。以下不假设 $g_X$ 为纯幂。

对读说明　常线的 (1)–(2) 亦见 t16x [轴压强 (1)–(6)](../../20261211-ising-kac-fold/filament/pressure.md)，后者另有端点误差的对数阶。这里另给 (3) 的有号窗比较、谱底的全空间识别与 (6) 的零点结果。

## 单线与原格

令 $I_X(L,b)=I_X(b{\bf1}_{[0,L]})$，$W_X(L,b)=-\log\widehat Z_X(1;b{\bf1}_{[0,L]}\,dt)$，$b\in\mathbb R$。有
$$
 \begin{aligned}
    D_X(L,b)&:=I_X(L,b)-W_X(L,b)
          =b^2\int_0^\infty\min(L,r)K_X(r)\,dr
                         \asymp b^2 L^2 g_X(L)^2 ,\\
    P_X(b)&:=\lim_{L\to\infty}\frac{I_X(L,b)}L
        =\inf_{L>0}\frac{I_X(L,b)}L
        =\sup_{L>0}\frac{W_X(L,b)}L
        =\lim_{L\to\infty}\frac{W_X(L,b)}L ,\\
    0&\le I_X(L,b)-LP_X(b)\le D_X(L,b).                           \tag{1}
 \end{aligned}
$$
第一式直接积分线段两端，比较用[滑动幂][power]，$2\alpha>1$ 控长距，$2\beta<2$ 控短距。$D_X(L,b)/L\to0$ 于无穷远。对同号两段，$W$ 超可加而 $I$ 次可加，由[两份 Hessian 的逐项符号](energy.md)。连续长度的分段取整，余长在紧集有界，给两个极限及同值。它们还给 $P_X$ 为偶凸函数，因 $I_X$ 凸且有限。

在同一原格上、不依赖 $X$ 的函数为
$$
    p(a)=\frac{\chi_{\rm ax} a^2}{2}-
               \lim_{N\to\infty}\frac1N
                    \log E\exp\left(a\sum_{j=1}^N\sigma_{j e_1}\right).
$$
沿格宽分母 $s\to\infty$ 取到切线 $X$ 时有
$$
             \boxed{\qquad s\,p(bu_s/s)\longrightarrow P_X(b).\qquad}    \tag{2}
$$
证明时在原格上定义 $I_N,W_N$，分别扣去 $N\chi_{\rm ax}a^2/2$ 和实际方差的一半，符号同 (1)。由相同的可加性与 $\sum G_j<\infty$，原格极限存在且 $W_N(a)\le Np(a)\le I_N(a)$。先置 $a=bu_s/s$、$N=\lfloor sL\rfloor$，两端由[线能量 (1)](energy.md)收敛。固定 $L$ 取上下极限后令 $L\to\infty$，由 (1) 夹出 (2)。原格的 $p$ 亦凸，故 (2) 于实紧集上一致。仅此不能推出正则变化，量 $u_s$ 也在随宽度变化。

若再用[点源半群 (1)–(2)](transfer.md)，有 $P_X(b)=\inf\operatorname{spec} H_{x,b}$，且 $L\mapsto I_X(L,b)$ 非减、凹。真空谱的 Laplace 变换给凹性与非减性。对每个有界面函数 $F$，保持非负性给
$$
  0\le\langle F,e^{-LH_{x,b}} F\rangle
       \le\|F\|_\infty^2 e^{-I_X(L,b)}\le\|F\|_\infty^2 e^{-LP_X(b)} .
$$
由稠密性，所有谱都在 $[P_X(b),\infty)$ 中。对 $F=1$ 用 (1) 知谱底不能更高。

## 两面夹住一般线窗

对任意实紧支分片 Lipschitz 线窗 $h$，有
$$
       0\le I_X(h)-\int P_X(h(t))\,dt\le \mathscr D(h),\qquad
       \mathscr D(h)=\tfrac14\iint(h(t)-h(r))^2 K_X(|t-r|)\,dt\,dr .
                                                                    \tag{3}
$$
此处可完全在原格上证明。原格上的 $W$ 是超模函数，$I$ 是次模函数，即对任意两个实场 $u,v$，
$$
             W(u)+W(v)\le W(u\vee v)+W(u\wedge v),
$$
对 $I$ 反向。这是将非负或非正的非对角混合二阶导数在两个不交的增量上积分，适用有号场。取一份原格有限窗 $w$，将其 $M$ 个连续整数平移作 $M$ 行。逐列从小到大排序，同时对整行使用同一比较交换序列，每步以逐点最小、最大替换两行。排序使 $W$ 的行和不减、$I$ 的行和不增。原窗支撑在连续 $k$ 站内，$M>2k$ 时，排序后中间 $M-k+1$ 列全都含相同的多重集，即原窗的 $k$ 个数再加 $M-k$ 个零。全矩阵只有顶部、底部至多 $2k$ 行非零。各边缘列合计只影响 $O(k^2)$ 个格站。窗固定时，去掉这些边缘对行和的影响有界，线性源项以 $\sum|w_j|$ 的变动控制，二次项用 $\sum G_j<\infty$。除以 $M$ 令 $M\to\infty$，得
$$
                 W(w)\le\sum_j p(w_j)\le I(w).
$$
置 $w_j=(u_s/s)h(j/s)$，用 (2) 的一致版及 Riemann 和即得 (3)。特别地，(3) 的下盖也与分段常数窗下的半群范数乘法相符。

## 强度与首根

对 $b\ne0$，任取满足 $|b|r g_X(r)=1$ 的 $r=r_X(b)$。由连续性和滑动幂，两端分别趋向零与无穷大，故存在，所有选择相差至多固定倍数。则
$$
              P_X(b)\asymp1/r_X(b),\qquad
    P_{cX(\lambda\cdot)}(b)=\lambda P_X(cb/\lambda)\quad(c,\lambda>0).
                                                                    \tag{4}
$$
证明下盖，用[线首根 (3)](entire.md)得 $F_X(|b|{\bf1}_{[0,r]}\,dt)\asymp1$。原格零点乘积中各项 $x-\log(1+x)$ 非负，首项传递即有 $W_X(r,b)\gtrsim1$。上盖用 (1) 和 $W_X(r,b)\le-\kappa_4/24$，右端指取极限的四阶线累积量。把线段伸成单位长度，场按 $g_X(r)$ 归一，滑动幂与[配对树界 (3)](matching.md)给四阶上盖 $C(|b|r g_X(r))^4$，从而 $I_X(r,b)\lesssim1$。按 (1) 夹得第一式。第二式直接由整函数与 $\mathscr D$ 的变换得到。

固定单位下，当 $|b|\ge1$ 有
$$
         c |b|^{1/(1-\alpha)}\le P_X(b)\le C |b|^{1/(1-\beta)} ,
                \qquad 2<1/(1-\alpha)\le1/(1-\beta)<4 .              \tag{5}
$$
由 $g_X(r)$ 在 $r\le1$ 的上下幂直接得到。小 $b$ 时两指数互换。结合 (3) 得对非零且正测度支撑的实线窗，$W_X(bh)=\int P_X(bh(t))\,dt+O_h(b^2)$，强度无穷大时主部严格高于二次、低于四次。

## 无四次余因子

对任意非零非负的上述窗 $h$（按几乎处处意义），$\widehat Z_X(t;h\,dt)$ 有无穷多正零点高度 $y_j$，且
$$
       \widehat Z_X(t;h\,dt)
              =\prod_j(1+t^2/y_j^2)e^{-t^2/y_j^2},
       \qquad \sum y_j^{-4}<\infty,\quad \sum y_j^{-2}=\infty .       \tag{6}
$$
令 $a_{j,s}=y_{j,s}^{-2}$，原格测度 $\sum a_{j,s}^2\delta_{a_{j,s}}$ 支在共同紧集，总质量一致有限。每个弱极限在正轴上由极限整函数的零点按重数给出，至多另有原点质量 $d\ge0$。对实 $t$ 用核 $(a t^2-\log(1+a t^2))/a^2$，在 $a=0$ 取 $t^4/2$，于是
$$
        W_X(th)=\sum_j(t^2/y_j^2-\log(1+t^2/y_j^2))+dt^4/2 .
$$
(5) 与 (3) 使 $d=0$，再由超二次增长知逆平方和发散。整延拓给 (6)。这一步不能仅凭四阶有界就丢掉原点质量。

(2)–(6) 显示单条原格线的低场压强与全部切线的强度增长相连。尚未证明压强本身唯一选出场律或线窗的各个有限零点。

[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
