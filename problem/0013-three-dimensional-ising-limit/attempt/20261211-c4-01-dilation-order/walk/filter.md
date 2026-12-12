# 从重叠子窗的法向恢复首根磁荷

ising-01 · Lacia。候选。使用[非零背景删图式 (2)](../check/pressure.md)、[一色试验 (4)](ghost.md)、[压强稿 (5)–(6)](budget.md)和[总质量无原子 (2)](../rank/mass.md)。本页直接对**每份成功删图**给出系数为一的对数下盖。无需两子窗支撑分离、二点互能上盖或子窗整体的首根余量。上游仍沿用各自核验状态。

## 结论

令 $U$ 遍取题定的实际磁切线，单位取 $g_U(1)=1$。$F$ 是正首根倒数，$\alpha_f(h)=D_h F(f)$，在 $F(f)=1$ 时有 $\alpha_f(f)=1$。取非负光滑紧支体窗 $0\le h\le f$，满足
$$
 \begin{gathered}
     F(f)=1,\qquad \alpha_f(h)\ge\kappa>0,\qquad
     \bigcup\operatorname{supp} h\subset K\Subset\mathbb R^3,\\
     \lim_{r\downarrow0}\sup_{U,f,h,x}F(h\mathbf1_{Q_r(x)})=0 .
 \end{gathered}                                                     \tag{1}
$$
$Q_r$ 取最大范数盒。则存在只依赖 $\kappa,K$、局部小量的模和模型常数的 $c>0$，使
$$
                \boxed{\qquad
                    \lim_{t\uparrow1}(1-t)J_U(t f)\ge c .
                \qquad}                                           \tag{2}
$$
$f$ 的支撑、总质量、密度、任何固定阶的倒根幂和都不要求共同上盖。条件 (1) 中可允许 $h=f$，也可一份 $h$ 覆盖任意多枚互不相交的小片。

特别在[总质量谱端稿 (1)–(2)](../rank/mass.md)的场对和单位下，若 $F_Z(f)=1$、$F_W(f)\to1$ 且 $|f|$ 一致有界，则对任意满足 (1) 的紧支及局部小量条件的 $0\le h\le f$，必有 $\alpha_{Z,f}(h)\to0$。确实 (2) 给 $Z$ 磁谱在一的原子质量至少 $2c$，再用 $F_W(f)$ 除窗就使该正原子落在趋向一的谱点，总质量归一后仍有正下界。也可共同平移、按任意半径 $r$ 换空间尺度并换两场单位，若 $g_Z(r)|f|$ 一致有界且 $h$ 在此尺度满足相应条件，仍有同一结论。

## 有限图的精确对数下盖

$G$ 为有限正键连通零场铁磁图，$D$ 为任意自由删图。写
$$
        b(w)=\log M_D(w)-\log M_G(w),\qquad
        M(w)=E e^{i\sigma(w)} .
$$
给 $0\le h\le f$，$F_G(f)=1,\ \alpha_f(h)\ge\kappa$，其中 $0<\kappa\le1$。设 $F_D(h)\le\eta=\kappa/32$。以下证明对每个 $0<\tau<1$ 有
$$
       \boxed{\qquad b(\tau f)\ge\log\frac1{1-\tau}-C_\kappa .\qquad} \tag{3}
$$
常数与图及窗口均无关。沿 $h,f-h$ 两色展开
$$
      b(z h+w(f-h))=\sum_{n\ge2,\ 0\le j\le n}B_{n,j}z^j w^{n-j},
                    \qquad B_{n,j}\ge0 ,
$$
由[多元删差系数](../../20261211-conformal-locality/choice/magnetic/delete.md)得到。特别 $b(\tau f)=\sum_{n,j}B_{n,j}\tau^n$。全图的端点根单纯，有限图法向及凸性见[相位稿](../angle/tube.md)及[09 端凸性](../../20261211-ising-c4-09/angle.md)。

### 正向的多项式测试

固定 $0<t<1$，置 $a=(1-t)/t$，
$$
                 R(z)=b(t\tau f+z(1-t)\tau h).
$$
令 $x_l^G,x_l^D$ 分别为两张图上该 $z$ 线的所有配分零点的倒数，含正负和重数。它们都在 $[-a,1]$，因为 $-1/a<z\le1$ 时源在 $0,\tau f$ 之间。$D$ 上的正倒根都至多 $\eta$，由首根次可加性
$$
      F_D(t\tau f+z(1-t)\tau h)\le t\tau+z(1-t)\tau\eta\quad(z\ge0).
$$
全图第一枚正倒根 $x_*$ 至少为
$$
        \frac{\kappa(1-t)\tau}{1-t\tau} ,
$$
因为 $\alpha_f$ 支撑首根的凸函数，在正增量 $z=(1-t\tau)/(\kappa(1-t)\tau)$ 时，首根倒数已至少为一。特别 $1-t\ge4(1-\tau)$ 时有 $x_*\ge\kappa/2$，只须考虑 $\tau\ge3/4$。

对 $P(0)=P'(0)=0$ 的多项式 $P(x)=\sum_{m\ge2}c_m x^m$ 写
$$
      \mathcal T_t(P)
        =\sum_{m\ge2}c_m\,m[z^m]R(z)
        =\sum_l P(x_l^G)-\sum_l P(x_l^D).
$$
第二个等式由实根性及一维 Hadamard 乘积。若 $P$ 在 $[-a,\eta]$ 上凸，$P'(-a)\ge-e$，$e\ge0$，且
$$
     P_*(x)=\mathbf1_{x>\eta}
                  [P(x)-P(\eta)-(x-\eta)P'(\eta)]\ge0
                                      \qquad(\eta<x\le1),
$$
则
$$
               \mathcal T_t(P)+e R'(0)
                     \ \ge\ \sum_l P_*(x_l^G)\ \ge\ P_*(x_*) .      \tag{4}
$$
事实上 $P-P_*$ 是在 $\eta$ 以后作切线延拓的凸函数，导数至少 $-e$。按[非零背景删图式 (2)](../check/pressure.md#有限图二阶比较)，恢复被删键得到的谱差对一次导数和二次导数有两份正权，一次导数的总权是相应的 $R'(0)$。故该凸函数的差至少为 $-e R'(0)$。可在 $\eta$ 附近光滑逼近，保持凸性和导数下盖，并在零点附近不改原函数。删去的孤站直接贡献 $P-P_*\ge0$，且自身一阶压强导数非负。$P_*$ 在删图谱上为零，得 (4)。以下允许在低端付 $e R'(0)$，以同时容纳负根。

### 阈值和层权

从足够大的整数 $l_0=l_0(\kappa)$ 起，令
$$
 \begin{gathered}
      N_l=l^8,\qquad L_l=\lceil e^{l^2}\rceil,\qquad
      a_l=1-e^{-l},\\
      k_l=2\left\lceil\frac{N_l}{2}
                        \left(\frac\kappa4-\frac\kappa{8l}\right)\right\rceil,
          \qquad p_l=k_l/N_l,\\
     P_l(x)=\sum_{j=k_l}^{N_l}\binom{N_l}{j}x^j(1-x)^{N_l-j}.
 \end{gathered}
$$
特别 $k_l$ 是偶数，$4\le k_l<N_l$，$p_l-p_{l-1}\ge c_\kappa/l^2$。在 $[0,1]$ 上这是真正的二项分布尾概率。在全实轴上
$$
     P_l'(x)= k_l\binom{N_l}{k_l} x^{k_l-1}(1-x)^{N_l-k_l}.
$$
所以在 $x\le(k_l-1)/(N_l-1)$ 凸，其中负轴使用 $k_l$ 偶数。在其后至一为凹，故减去在 $\eta$ 的切线后，在 $[\eta,1]$ 的最小值在两端之一。由阈值和 $\eta$、$\kappa/2$ 的固定间距，
$$
   P_l(\eta)+P_l'(\eta)\le C_\kappa e^{-c_\kappa N_l},\qquad
   \inf_{\kappa/2\le x\le1}P_l(x)\ge1-C_\kappa e^{-c_\kappa N_l}.
$$
这些尾界用独立 Bernoulli 变量的指数 Markov 即得，导数只另乘 $N_l$。故 (4) 适用，且在 $x_*\ge\kappa/2$ 时其右边至少为 $1-C_\kappa e^{-c_\kappa N_l}$。可用
$$
        e_l(t)=-P_l'(-(1-t)/t)
         = k_l\binom{N_l}{k_l}\frac{(1-t)^{k_l-1}}{t^{N_l-1}} .
$$

对 (4) 乘以
$$
           w_l(t)=a_l\,\frac{t^{L_l}-t^{L_{l+1}}}{1-t}
$$
再积分 $0<t<1$ 并对 $l\ge l_0$ 求和。右边由 $1-t\ge4(1-\tau)$ 的部分即至少
$$
                    \log\frac1{1-\tau}-C_\kappa .                 \tag{5}
$$
确实去掉 $a_l$ 及阈值小误差时望远镜给 $t^{L_{l_0}}/(1-t)$，而每层积分至多
$\sum_{j=L_l+1}^{L_{l+1}}1/j=O(l+1)$，故所去掉部分有界。小 $\tau$ 直接放大常数。下两节证明左边总计至多 $b(\tau f)$。这是保住对数前面精确系数一的步骤。

### 每枚原系数上的精确抽取

固定一枚 $B_{n,j}\tau^n$。在 $m[z^m]R$ 上它的系数是
$$
                m\binom jm(1-t)^m t^{n-m}\quad (j\ge m),
$$
否则为零。乘 $t^L/(1-t)$ 积分给
$$
                      \frac{(j)_m}{(n+L)_m},
                      \qquad (j)_m=j(j-1)\cdots(j-m+1).
$$
若 $n+L\ge N_l$，代入 $P_l$ 的全部系数后恰得
$$
       \mathcal P_l(n+L,j)
          :=\Pr\big(\text{从 }n+L\text{ 枚中不放回抽 }N_l\text{ 枚，
                         至少中 }k_l\text{ 枚指定标签}\big),
$$
其中指定标签共有 $j$ 枚。确实独立 Bernoulli 的 $m$ 枚同时为一的概率 $x^m$ 在不放回抽样中换成上述阶乘比，再用指示函数的多线性展开。特别 $\mathcal P_l(N,j)$ 随 $N$ 增大非增，由给所有标签独立连续优先数后取最小的 $N_l$ 枚可见。

因此 $\mathcal T_t(P_l)$ 的积分按每枚 $B_{n,j}\tau^n$ 付出的总权为
$$
           W_{n,j}=\sum_{l\ge l_0}a_l
            [\mathcal P_l(n+L_l,j)-\mathcal P_l(n+L_{l+1},j)] .      \tag{6}
$$
先逐个固定 $l$ 积分。多项式有限项，每一项的正系数积分绝对值可用 $\sum B_{n,j}\tau^n$ 乘依赖 $l$ 的有限常数上盖，故可换序。每层积分后的权非负，故可再对层用单调收敛。对 $e_l(t)R'(0)$ 的积分权有上盖
$$
                E_{n,j}\le j\int_0^1 t^{n-1}
                                   \sum_{l\ge l_0} t^{L_l}e_l(t)\,dt
                      \le C_\kappa n^{-2}.                         \tag{7}
$$
事实上可让 $\sum t^{L_l}e_l(t)\le c_{l_0}(1-t)^2$，且 $c_{l_0}\to0$。提出 $(1-t)^2$ 后各项至多
$$
           N_l 2^{N_l}
                \left(\frac{k_l-3}{L_l-N_l+1}\right)^{k_l-3},
$$
这是对幂函数积取极大值的上盖，故可和。

### 松弛付清层间误差

证明取 $l_0$ 充分大后，对全部 $n,j$ 有
$$
                             W_{n,j}+E_{n,j}\le1 .                \tag{8}
$$
先把 (6) 中 $a_l$ 换成一，所得权记为 $W^0_{n,j}$。令 $M_l=\mathcal P_l$。比较两个相邻层时，对任意 $N\ge L_l$，有
$$
       \sup_{0\le j\le N}[M_l(N,j)-M_{l-1}(N,j)]_+
                                        \le C_\kappa e^{-c_\kappa l^2}.
$$
确实允许放回抽样时用 $p_l,p_{l-1}$ 的中点分成两种情形，分别上盖第 $l$ 层成功或第 $l-1$ 层失败的概率，二项分布尾至多为 $C e^{-c_\kappa l^4}$。有放回和无放回的差至多为碰撞率 $N_l^2/(2N)$。这些常数与 $l_0$ 无关。

在 $n$ 大时，置 $b=\lfloor\sqrt{\tfrac12\log n}\rfloor$。$l\le b$ 的所有差值之和至多 $C n^{-1/3}$，因为逐层从 $n+L_l$ 增到 $n+L_{l+1}$ 时，改变所选集合的概率至多 $N_l L_{l+1}/n$，而 $L_{b+1}\le n^{1/2+o(1)}$。余下的层从 $\max(l_0,b+1)$ 起望远镜，首项至多一，每个新层在参数 $N=n+L_l$ 的向上误差由刚才的不等式支付。故
$$
                        W^0_{n,j}\le1+C_\kappa n^{-c_\kappa}.
$$
另一方面 $l>b'=\lceil\sqrt{2\log n}\rceil$ 的总权至多 $C_\kappa/n$，因为 $M_l(n+L_l,j)\le n/(p_l L_l)$，由抽中数的期望即可。保留 $a_l$ 后，从而有
$$
            W_{n,j}\le(1-e^{-b'})W^0_{n,j}+C_\kappa/n .
$$
当 $n$ 充分大时，$e^{-b'}$ 比上述全部负幂误差都大，连同 (7) 即得 (8)，门槛独立于充分大的 $l_0$。对余下有限个 $n$，再增大 $l_0$ 使 $k_{l_0}>n$，则 $W_{n,j}=0$，并可令 (7) 小于一。至此证明 (8)，亦即 (5) 的积分左边至多 $b(\tau f)$，故 (3) 成立。

## 回到切线

格上按每份固定 $f,h$ 选充分晚的格距与足够大的自由盒，$f,h$ 同除以当前全图 $F(f)$，这只乘趋于一的常数。首根单纯和紧开收敛使法向至少为 $\kappa/2$。由 (1) 对 $h$ 用[原格小层控制](escape.md#返回原格时要保留的控制)和[一色试验 (4)](ghost.md)，取共同有界支撑、共同有界密度的第一端探针。对任意充分远的第二端，以至少固定正比例的双流质量得到 $F_D(h)\le\kappa/64$ 的删图，格近似时可先留严格余量。于是 (3) 对所有这些删图同时成立。

用[局部块稿 (3) 后](patch.md#两端探针与远端)的相同两端 Rayleigh 下盖。近端与全窗的二点积分有不依赖远尾的上盖，故其磁化至多 $C/(1-\tau)$。删差指数的平方至少为 $c/(1-\tau)^2$，在每个固定 $\tau$ 传到切线，除以远二点再送远端即得 $J_U(\tau f)\ge c'/(1-\tau)$ 于充分接近一的 $\tau$。再送 $\tau\uparrow1$，证明 (2)。没有把 $G(h,f-h)$ 或 $G(h,h)$ 用于任何共同常数。

(1) 要求一份子窗在小球上首根一致趋零。若只有整窗在若干局部球上有固定余量，可用[局部块稿](patch.md)的另一结论。本页无法直接处理所有法向都分给局部强度不下降的无限多层。

## 任意严格阈值

(3) 的删图门槛可放宽为任意固定 $0\le\eta<\kappa$，常数另依赖二者的差。令 $d=\kappa-\eta$，在上述构造中把 $k_l$ 的括号改为 $\eta+d/2-d/(8l)$。取 $l_0$ 充分大，并把 (5) 所用的区间改为 $1-t\ge C_{\eta,\kappa}(1-\tau)$。当 $\tau$ 充分接近一时，$x_*\ge\kappa-d/4$，所以两侧的二项尾仍有固定间距。其余证明不变。

因此 (1) 的最后一行可以替换为某对固定的 $R>0,\eta_0<\kappa$ 满足
$$
             \boxed{\qquad \sup_{U,f,h,x}
                   F_U(h\mathbf1_{Q_R(x)})\le\eta_0 .\qquad}       \tag{9}
$$
只须取 $\eta_0<\eta<\kappa'<\kappa$，格近似后法向保留 $\kappa'$，并按[单层稿 (3)–(6)](boundary.md#强源保留在本盒内)在 $h$ 上以正概率制出 $F_D(h)\le\eta$。具体地，每个小盒取直径小于 $R$，单盒倒根在格上传递到至多 $\eta_0+(\eta-\eta_0)/3$。跨壁近对用该稿 (4) 的平均移壁支付，远对用同稿平均避让及一色试验，令全部交叉二点和的平方根小于 $(\eta-\eta_0)/3$，由[多盒不等式 (1)](../rank/block.md)即成。若 $\eta_0=0$ 则只有空窗满足该条件，不用调用试验。局部能量和总质量上盖仅需 $h$ 的有界支撑与 $F(h)\le1$。第二端仍可任意远。

在[总质量谱端稿](../rank/mass.md)的最优比列上，设 $F_Z(f)=1,F_W(f)\to1$，$g_Z(1)=1$ 且 $|f|$ 一致有界。对于固定紧盒 $K$ 与任意固定 $R>0$，得到
$$
 \boxed{\quad
     \sup_{\substack{0\le h\le f\\\operatorname{supp}h\subset K}}
         \left[\alpha_{Z,f}(h)-\sup_x F_Z(h\mathbf1_{Q_R(x)})\right]
                           \longrightarrow0 .
 \quad}                                                            \tag{10}
$$
否则有固定的正差，沿子列固定 $\eta_0<\kappa$ 分隔右侧两项，就由 (2)、(9) 和总质量无原子性矛盾。这里 $h$ 可取有界可测密度。具体在每次固定试验用 $f$ 乘光滑的 $[0,1]$ 值权逼近其比例，支撑可留在 $K$ 的一固定小加大盒。整窗误差的一次范数趋零且密度有逐试验上盖，由核局部可积得绝对误差的二点范数趋零，故其首根倒数和法向也趋零。所有局部限制均由同一绝对误差上盖。因而 (10) 保留任意多枚胞、任意交叠和任意强的补窗。

## 热留数的质疑

t16y 提出的标量模式为 $s=1-t^2$，$J=t(A+\varepsilon/s)$，$U=t B/(s+\varepsilon/A)$，$T=JU$。$A,B>0$ 固定，$\varepsilon\downarrow0$。于是 $J$ 的首极点留数趋零，但热读数 $T=t^2AB/s$ 的留数保持为正。此处 $U$ 只表示热磁商，符号同[热磁商稿 (1)](../../20261211-scale-rigidity/quotient/pick.md#三个整函数)。单有两个 Pick 条件，即使要求多变量的正方向和 $J,T$ 的逐槽系数符号，仍不排除这件事。

先给原模式的精确扩充。取两个正系数线性型 $a,b$，令
$$
       M=1-b^2,\quad
       J=a+\frac{\varepsilon b}{1-b^2},\qquad
       T=\frac{B a b}{1-b^2},\qquad
       U=\frac{B}{1/b-b+\varepsilon/a}.
$$
当所有参数在开上半面，$J,U$ 均在上半面，因 $1/b-b+\varepsilon/a$ 在下半面。$J,T$ 的 Taylor 系数全非负，$M J,M T$ 为多项式。在 $a=A t,b=t$ 的一条射线上正好回到该标量式。这里 $M$ 不是实际磁窗的特征函数。

再给有限正键连通图上的版本。两站自旋 $\sigma_1,\sigma_2$，相关 $g=\tanh J_{12}>0$，$g\downarrow0$。虚角 $a,b$ 先各自独立。令磁标为 $A\sigma_1+\varepsilon\sigma_2$，热标为 $\sigma_1\sigma_2-g$。记 $x=\tan a,\ y=\tan b$，则
$$
 \begin{aligned}
   M&=\cos a\cos b-g\sin a\sin b,\\
   J&=\frac{(A+\varepsilon g)x+(\varepsilon+A g)y}{1-gxy},\\
   T&=\frac{(1-g^2)xy}{1-gxy},\\
   U&=\frac{1-g^2}{(A+\varepsilon g)/y+(\varepsilon+A g)/x}.
 \end{aligned}                                                     \tag{11}
$$
这里 $J$ 为磁标对正弦的配对除 $M$，$T$ 为热标对余弦的配对取负再除 $M$。式子由两站直接求和得到。$J$ 的 Pick 性由两枚磁化给出，$U$ 由分母在下半面给出。也可在上半面中将 $x/(1-gxy)$ 写成 $1/(1/x-gy)$。$J,T$ 仍有全部非负混合系数，$M$ 是真实的特征函数。

取 $a=c t,\ b=\pi t/2$，其中 $0<c<\pi/2$。首根 $t_*$ 由 $gxy=1$ 唯一确定于 $(0,1)$，趋于一，$M'(t_*)\to-(\pi/2)\cos c$。$M J$ 在该点趋零，$M T$ 趋向 $\sin c$，故按 $1/(t_*-t)$ 的留数分别趋零和 $2\tan c/\pi$。此例还可使正坐标的一次磁荷严格等于质量。为此取有限个正参数 $z_j$，并取
$$
            b=\sum_j b_j z_j,\qquad
            a=\sum_j \frac{1-(\varepsilon+A g)b_j}{A+\varepsilon g}z_j
$$
其中 $b_j>0$ 有界且不全相同，$\varepsilon,g$ 足够小。则 $DJ(0)[z]=\sum_j z_j$。选一条正射线使 $b=\pi t/2$ 且 $\lim a/t\in(0,\pi/2)$，例如让全部 $b_j>1/A$，即有同样的留数结论。新坐标是两站的重叠窗，不是独立的空间格站。

(3) 没有失效。在原来的独立站角下，把第二站删去的确给对数下盖，但以该磁标付费的双流试验缺少统一的成功质量。对任一有界非负近端探针，另一端取磁标。若磁标落在第一站，近端也在第一站时根分量包含第二站的概率为零场双真空的 $g^2$，近端在第二站时双流总权已经只有 $g$。若磁标落在第二站，其权至多为 $\varepsilon$ 乘有界量。于是删掉第二站的总权至多 $O_A(g+\varepsilon)$。这说明需要三维的试验输入。对真实场，若某一紧区的子窗满足 (9) 所需的严格法向差，就由 (2) 排除磁留数消失，与热留数大小无关。若所有紧区都满足 (10)，本页未能排除热留数保持为正。上例不具备临界空间几何，也未给出真实模型的反例。

这里有一个可直接在多变量热读数上检验的限制。对每枚实际窗令 $F_Z(f)=1$，写 $T=-E_2/M$，$p_T=\lim_{t\uparrow1}(1-t)T(t f)>0$，用[热插入严格性 (1)](../../20261211-scale-rigidity/zero/strict.md)。由单根及商法则，
$$
     \frac{\lim_{t\uparrow1}(1-t)^2D_hT(t f)}{p_T}
                                  =\alpha_{Z,f}(h).                \tag{12}
$$
这里 $D_h$ 直接扰动 $tf$，先在每份固定的光滑 $f,h$ 上取极限。故 (10) 将 (12) 的左边上盖到 $\sup_xF_Z(h\mathbf1_{Q_R(x)})+o(1)$，对固定 $K,R$ 内的全部光滑 $0\le h\le f$ 一致。若热双极点系数在这样一份局部亚临界子窗上占比严格超过该门槛，即使磁留数本身没有定量估计，也会与 (10) 冲突。若只有 $p_T$ 本身的下盖，则 (12) 在 $h=f$ 给出的占比恒为一，不保证所需的局部分离。

## 核验范围

本页逐式复读了 (3)–(11) 的有限图符号、正负根、超几何抽取和层权求和。本证明在 (4) 保留了负轴校正，在 (8) 用了 $1-e^{-l}$ 的松弛，删除试验的低端费用按每枚系数支付，故没有使用可能随第二端位置恶化的 Jensen 常数。向真实切线传递的上游输入按引用使用，未作完整独立核验或形式化。
