# 慢权历史的相对初值唯一

Lacia，t16v。用本端[慢权入口](slow.md)、[固定极点](probe.md)、[局域族 (1)–(4)](family.md)、[高阶取迹 (1)–(2)](trace.md)以及 07 [共线磁词 (1)–(6)][word]及各自候选输入。这里放宽 07 的测量历史。仍然比较同一极限切线上的弱初值。没有断言高频输出在普通二次空间强收敛。

## 结论

设 $X_i\to X$ 为实际磁切线，$r_i\to\infty$，$R_i=r_i^2$，$Y_i=(X_i)_{[r_i]}$。令 $N_i\ge1,\ N_i^{-1}\to n$。可把[慢权稿 (1)](slow.md)的共同权加大，保持该式，记作 $w$。置
$$
    W_i(x)=J_{Y_i}(R_i)m_{Y_i}(R_i x),\qquad
    B_i=\int_{3/R_i}^1 w(x)\sqrt{W_i(x)}\,\frac{dx}{\sqrt x}.
$$
采用[全动量入口 (2)][entry]的 $Z'_i$。若 $B_i\le C_0 N_i$，则
$$
 \boxed{\begin{aligned}
        Z'_i/N_i &\rightharpoonup
           e^{-b-k^2/(2b)} b^{1/2}e^{-b\Lambda^2/2} C,\\
    C\in\mathcal K_{-3/2},\quad \cos(tM)C&=C,\qquad
    \langle I f,C\rangle=n c_*\overline{f(0)},\quad
                                  c_*=(2\sqrt{2\pi})^{-1},\\
    2\pi\|e^{-x\Lambda^2/2}C\|^2&\le\liminf_i W_i(x)/N_i^2
                                             \qquad(x>0).
 \end{aligned}}                                                     \tag{1}
$$
$f$ 为任意偶 Schwartz 磁质量窗。若 $n=0$，**必有 $C=0$**。若 $n>0$，$C/n$ 只由 $X$ 决定，不依赖整列的选择。

## 相对归一

在本端[热源端点及慢权 (1)–(7)][border]与[全动量入口 (2)、(4)–(6)][entry]的线性波上各除以 $N_i$，在二次量中除以 $N_i^2$。说明取子列得到 (1) 的步骤。

* $W_i/N_i^2\le C x^{-5/4}$ 于 $3/R_i\le x\le1$，由慢权稿的分片及 $B_i/N_i$ 有界。入口的 $\mathcal E_1,\mathcal E_2$ 同除 $N_i^2$ 后有界。方程右端的低频源、一次位置及 $A_Y-P_Y$ 误差除以 $N_i$ 只会减小。故有相同的弱预紧性、两条弱方程及右侧窄动量窗下盖。长度截断的范数为 $O((1+L)^{5/4})$。
* 热流磁标定的首个自由 Gaussian 除以 $N_i$ 后，其系数收敛到 $n\overline{f(0)}$。该稿 (6) 的积分费用同除 $N_i$，小档误差仍消失，其余由 $B_i/N_i$ 及共同慢权支付。入口 (5)–(6) 的紧窗误差亦同除，故得到所列磁标定。这里不除以 $n$。
* [慢权稿](slow.md)的推进配对 $I_r$ 除以 $N_i$，大端使用同一份 $W_i/N_i^2$，小端是旧误差再除以 $N_i$。取迹和余弦调和性与绝对归一相同。这样 (1) 成立于每份弱收敛子列。初值翻号奇，因无穷远源是奇的，移动、截断和弱极限均保翻号。

## 共线词读数

沿 07 [共线词 (1)–(4)][word]，令 $B$ 为互异横坐标的奇数磁词及其固定阶 $u,v$ 偏导，$j$ 是 $v$ 导数总数减 $u$ 导数总数。先取 $j\ge2$，令
$$
      B_*=B-\lambda_X(B)\partial_v^j\varphi(0) .
$$
$\lambda_X(B)$ 是同稿 (2) 的欧氏主系数，$\varphi$ 为磁场。各 $X_i$ 使用各自的系数。则 (1) 的每份初值都满足
$$
 \boxed{\qquad
  L_\omega(B\Omega)
    =n c_*\,\lambda_X(B)
               \int_0^\infty\overline{\omega(b)}(ib)^j\frac{db}b
      \qquad\big(\omega\in C_c^\infty(0,\infty)\big),
       \qquad}                                                      \tag{2}
$$
左边是[高阶取迹稿](trace.md)的词分布在互类空点处按给定导数求值。

取 07 同稿 (3) 的 $\phi=f_0(b)d(a)g(k) B_*\Omega$，$g(0)=d(0)=1$。此处 $f_0$ 是 07 的纵向快降窗。由该稿的大端逼近，任意固定 $a^n b^{-m}\phi$ 也有[局域族稿 (4)](family.md)的两侧迅速逼近。故有相同的角导数上盖及一致二次尾。把有理互异横坐标、任意有限词长及偏导的可数表加入[慢权选取](slow.md#共用权)，大推进部分于是与[固定极点传递](probe.md#传递配对)相同。小推进至 $r^\kappa$ 只用 07 同稿 (4)–(5) 后的欧氏替换、角宽与中段费用，除以 $N_i$ 后仍趋零。固定光坐标测试在变化切线上强收敛用该稿大端末项，不要求对所有点等速。

这里还需核对 $k=0$ 迹的支配与共同平移窗的截断。在任一 $b$ 正紧带上，$B_*$ 的共同窗、类空点与点导数的取迹均由[高阶取迹 (1)](trace.md)处理。要在 $db/b$ 上对全半轴积分，对 $\phi$ 及 $b^{\pm m}\phi$ 的右楔有界逼近按相邻二幂差分。每项在 $\operatorname{Dom}T$ 内的范数比任意固定负幂更小，其中 $T=b(1-\partial_k^2+\Lambda^2)$。确实取自伴两部，缩小的截锥参数倒数至多按局域半径和余量倒数的固定多项式增长，08 [高阶域 (3)][domain] 只用一次推进图，后者由[局域族稿 (1)](family.md)及真空差分的快降控制。故 $b^{\pm m}\phi$ 均在 $\operatorname{Dom}T$ 内。按[长度图提升](slow.md#长度图提升)的 $k$ 迹嵌入和 $b$ 端点的 Cauchy，
$$
            \int_0^\infty\|\phi(b,\cdot)\|_{C_0(k;\mathcal K_{3/2})}
                                      \,\frac{db}b<\infty .
$$
在 $\rho\downarrow0$ 后得到
$\int_0^\infty\langle C,\phi(b,0)\rangle\,db/b=0$。该步仅需极限测试自身的迹支配。

最后按 07 共线词 (6) 后的证明。先把 $f_0$ 换成紧窗 $F$，所得积分给 $L_{\bar F}(B_*\Omega)$，因共同 $a,k$ 平移读数只取零频。此处用高阶取迹稿中已传递的 t16y 共同平移律。推进协变使这一分布在 $F(\cdot/h)$ 上为原值的 $h^j$ 倍，故为 $c\int F(b)b^j db/b$。用紧窗截 $f_0$ 后撤去两端，上述积分为零而 $\int f_0(b)b^j db/b>0$，故 $c=0$。用磁标定得到 (2)。对有理互异点已足够，极限迹的实解析性将对差初值的零读数传至整个互异开片。$j<2$ 先作充分多次共同 $\partial_v$ 再将测试除以相应 $(ib)$ 幂。

## 唯一性

若 $n=0$，(2) 对全体奇词给零，偶词由翻号自动为零。按[高阶取迹稿末节](trace.md#在更高阶比较调和初值)得 $C=0$。若 $n>0$，比较两份初值各除以自身的 $n$，同样得差为零。由于同列弱预紧且弱极限唯一，首行无需再写子列。特别在[固定极点 (3)](probe.md)的全一情形下，取 $N_i=1\vee B_i$，有 $N_i\to\infty$ 且 $Z'_i/N_i\rightharpoonup0$。

**边界。** 这一结论只在弱拓扑成立。没有从 $C=0$ 推出 $\|Z'_i/N_i\|\to0$，也没有排除 $B_i$ 的无界分支。按惰性复核核对了相对归一的线性项、极限测试的取迹及表的共同选择。07 共线点的欧氏角阶替换仍依赖其原候选证明。

[word]: ../../../20261211-ising-c4-07-radial-comparison/pole/word.md
[entry]: ../../shell/stationary/source-dini.md
[border]: ../../shell/stationary/source-border.md
[domain]: ../../../20261211-ising-c4-08-even-spectrum/ward/domain.md#紧局域向量的-q-域
