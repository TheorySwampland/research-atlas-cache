# 整数环面的过剩压与一张周期截面的熵

考虑三维最近邻临界零场，所有方向周期。$Z(a,b,c)$ 用未归一的自旋求和，$p_\infty$ 为无穷格每站对数配分。取 $a,b,c\ge4$，记
$$
 F(a,b,c)=\log Z(a,b,c)-abc\,p_\infty,\qquad F_L=F(L,L,L).
$$
将原格自旋先验统一改成公平概率不影响 $F$。采用[圆柱传递谱 (1)–(4a)](../harnack/transfer.md)及其全宽输入。以下先证明
$$
           F(a,b,c)\asymp \frac{abc}{\min(a,b,c)^3}.               \tag{1}
$$
特别地 $0<c_*\le F_L\le C_*$。设 $T_L$ 为原模型横截面 $C_L\times C_L$ 的对称传递矩阵除以 Perron 根。令
$$
        \rho_L=T_L^L/\operatorname{Tr}T_L^L,\qquad
        S_L=-\operatorname{Tr}(\rho_L\log\rho_L).
$$
这里不采用连续时间的导数假设。沿实际整数格宽有
$$
 \begin{aligned}
   F_{L+1}-F_L&=\frac3L(F_L-S_L)+O(L^{-3/2}),\\
   F_L&=3 L^3\sum_{k\ge L}\frac{S_k}{k^4}+O(L^{-1/2}).
 \end{aligned}                                                     \tag{2}
$$
因此 $F_L$ 收敛当且仅当 $S_L$ 收敛，若有极限则相同。把 $S_L$ 中每枚奇偶本征态都保留是重要的。这里不主张已证二者收敛。

## 在最短方向加倍

对任意周期截面 $C_a\times C_b$，以 $T_{a,b}$ 表相应归一传递矩阵，$h_{a,b}(t)=\log\operatorname{Tr}T_{a,b}^{t}$，$t>0$。这是实非增、凸、趋零的函数。记 $\lambda_{a,b}$ 为未归一矩阵的 Perron 根，则
$$
 F(a,b,c)=c(\log\lambda_{a,b}-ab p_\infty)+h_{a,b}(c).
$$
于是沿该方向的二重覆盖差为
$$
 \mathcal D_c=2F(a,b,c)-F(a,b,2c)
             =2h_{a,b}(c)-h_{a,b}(2c)\in[h_{a,b}(c),2h_{a,b}(c)].  \tag{3}
$$
这抵消了全部基态贡献。可将它看成[两重覆盖公式 (1)][cover]的周期截面形式，即两份无源电流的并图没有奇绕圈分量的概率的负对数。下文直接使用迹等式。

每次把一个最短方向加倍，记第 $j$ 步前的最短边为 $m_j$、体积 $V_j=2^j V_0$。由[传递谱 (4a)](../harnack/transfer.md)，$\mathcal D_j\le C V_j/m_j^3$。接着 $m_{j+3}\ge2m_j$，而最短边趋于无穷时每站对数配分趋于 $p_\infty$，后一点对任意长宽比可由自由边与周期边的表面误差加上固定大盒平铺得到。望远镜给
$$
              F(a,b,c)/V_0=\sum_{j\ge0}\mathcal D_j/(2V_j),         \tag{4}
$$
从而有 (1) 上界和非负性。任一方向加倍只使每站过剩压降低。为证下界，保留初始最短边 $m_0$，先将其它两边都加倍到至少 $m_0/c_0$，其中 $c_0$ 是传递谱 (4a) 的常数。然后只用 (4) 的第一项和对应热迹的下界，得原来每站过剩压至少为 $c/m_0^3$。这证明 (1)。

## 薄膜与横向有限宽度

固定厚度 $n$，令
$$
        g(n)=\lim_{a,b\to\infty}F(a,b,n)/(ab).
$$
由横向的热力学极限，$g(n)$ 存在。对 $a,b\ge n$ 有
$$
    c/n^2\le g(n)\le C/n^2,\qquad
    0\le F(a,b,n)/(ab)-g(n)\le\frac Cn\left(\frac1a+\frac1b\right). \tag{5}
$$
第一式直接用 (1)。第二式只对两条横轴交替加倍，对长为 $a$ 的方向由 (3) 和热迹单调性，
$\mathcal D_a\le2h_{b,n}(n)\le C b/n$。对另一轴对调 $a,b$，相加几何级数即得。另有 $g$ 非增且离散凸。事实上
$$
 \frac{h_{a,b}(n)}{ab}=\frac{F(a,b,n)}{ab}
                          -n\big(\log\lambda_{a,b}/(ab)-p_\infty\big).
$$
先把 $n$ 送到无穷，由 (1) 得括号大小至多 $C/\min(a,b)^3$，因此固定 $n$ 下右边随 $a,b\to\infty$ 趋向 $g(n)$。迹的两项性质保留到极限。由 (5) 的双侧界及远近两条割线，有 $g(n)-g(n+1)\asymp n^{-3}$。这并不直接给出 $n^2g(n)$ 的极限。

## 从实时间导数回到整数立方

对固定整数横截面，令 $F(a,b,t)=t(\log\lambda_{a,b}-abp_\infty)+h_{a,b}(t)$ 作为单变量延拓。对 $a,b,t\in[L/2,2L]$，
$$
 |F(a,b,t)|+L|\partial_t F(a,b,t)|+
                    L^2|\partial_t^2 F(a,b,t)|\le C.              \tag{6}
$$
基态项由 (5) 后的括号上界控制。谱项用 $\operatorname{Tr}T_{a,b}^{t/2}\le C$，逐本征值令 $E=-\log\lambda(T_{a,b})\ge0$，则 $(LE)^j e^{-tE}\le C_j e^{-tE/2}$。分母 $\operatorname{Tr}T_{a,b}^t\ge1$。

在整数横截面中将一条边变动 $d$，$1\le d\le L/8$，由坐标置换和 (6)，固定整数 $t$ 时 $F$ 的变化为 $O(d/L)$。对 $t$ 轴用长为 $k=\lfloor\sqrt{d L}\rfloor$ 的整数割线逼近导数，乘回 $L$ 后两份导数的差至多 $C(k/L+d/k)$。在 $L$ 的固定小相对邻域内，允许只改变横截面或同时改变三个整数长度，因而
$$
 |F_{L+d}-F_L|\le C d/L,\quad
 |S_{L+d}-S_L|\le C\sqrt{d/L}.                                     \tag{7}
$$
这里用了任意正实 $t$ 上的恒等式
$$
 F(a,b,t)-t\partial_tF(a,b,t)
   =h_{a,b}(t)-t h_{a,b}'(t)
   =-\operatorname{Tr}\rho(a,b,t)\log\rho(a,b,t),\quad
 \rho(a,b,t)=T_{a,b}^{t}/\operatorname{Tr}T_{a,b}^{t}.
$$
三次逐边伸长一格，分别套用 (6) 和 $d=1$ 的导数变化上盖，得 (2) 首式。于是
$$
 \frac{F_{L+1}}{(L+1)^3}-\frac{F_L}{L^3}
              =-\frac{3 S_L}{L^4}+O(L^{-9/2}).
$$
从 $L$ 求和到无穷，得到 (2) 第二式。特别地，$S_L$ 收敛给 $F_L$ 收敛到同一个值。反过来，若 $F_L$ 收敛但 $|F_L-S_L|\ge\varepsilon$ 沿某列成立，由 (7)，对某个 $\theta_\varepsilon>0$，整个区间 $[L,(1+\theta_\varepsilon)L]$ 上差值同号且绝对值至少 $\varepsilon/2$。在区间内求和 (2) 首式与 $F_L$ 收敛矛盾。

另外，只需 $\sum_L (F_L-S_L)_+/L<\infty$ 或将正部换成负部，即可推出 $F_L$ 有有限总变差。这是因 (2) 的误差可和且 $F_L$ 自身有界。此处的可和性仍需单独证明。

[cover]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/film-pressure-bound.md

## 薄膜谱隙带来的指数余量

进一步采用[薄膜证明](film.md)及[长时间热迹 (1a)](spectrum.md)。对于 $a,b\ge n$，(5) 可加强为
$$
      0\le F(a,b,n)/(ab)-g(n)\le
       \frac Cn\left(\frac{e^{-c a/n}}a+\frac{e^{-c b/n}}b\right).    \tag{8}
$$
仍然只对两条横轴交替加倍，此时 $\mathcal D_a\le2h_{b,n}(a)\le C(b/n)e^{-c a/n}$，另一方向相同。正项之和按每单位面积计算，直接给上界。下界也可加强，
$$
        F(a,b,n)/(ab)-g(n)\ge
       \frac {c'}n\left(\frac{e^{-C' a/n}}a+\frac{e^{-C' b/n}}b\right).
$$
确实，先只加倍 $a$，第一项即有[热迹下盖 (1)](spectrum.md)，再交换两轴，取两个界的平均。取固定厚度 $n$ 的正场版本，令 $g_h(n)=\lim_{a,b\to\infty} F(a,b,n;h)/(ab)$。若 $h v_r$ 在固定正紧区间，$v_r=r^3\sqrt{q(r)}$，则同样两式对 $d=\min(n,r)$ 成立，即右边的 $n$ 均换成 $d$。证明只在 (3) 中对同一实场使用正定传递矩阵。
