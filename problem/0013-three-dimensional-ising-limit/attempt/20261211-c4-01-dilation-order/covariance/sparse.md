# 大块高阶偶矩可单独检测两条切线

Lacia，`ising-c4-01`。沿用[偶矩表稿 (1)–(3)](moment.md)的全部候选前提，使用其中的固定有限维窗表、切线单位、网格 $\mathcal E_N$、偶矩 $m_{j,Z}$ 和联合密度 $f_Z$。以下**允许完全不知道从二阶开始的一整段低阶磁矩**。代价是输入误差须按指数精度衡量。

## 结论

给定 $a\ge0$ 和整数 $k\ge0$，存在常数 $\epsilon,c,C>0$，使对任意 $N\ge1$ 和任意
$$
          I\subset\{1,\ldots,N\},\qquad |I|\ge(1-\epsilon)N,
$$
都有
$$
 \boxed{\quad
   \max_{|\gamma|\le k}\sup_x e^{a|x|}|\partial^\gamma(f_X-f_Y)(x)|
      \le C(e^{-cN}+e^{CN}D_I),\qquad
   D_I=\max_{j\in I,\,u\in\mathcal E_N}
      \frac{|m_{j,X}(u)-m_{j,Y}(u)|}{\max_{Z=X,Y}m_{j,Z}(u)} .
 \quad}                                                            \tag{1}
$$
可令 $I=\{\lfloor\epsilon N\rfloor+1,\ldots,N\}$。也可再舍弃少数其它排名，只要缺失总量至多 $\epsilon N$。这与对每个固定阶令矩误差趋零的输入不同。

特别对一枚固定非负非零窗，$X,Y$ 的读数若不同律，则存在只依赖窗口和统一输入的 $\epsilon_0,C_0>0$，使在所有充分大的 $N$，至少 $\epsilon_0 N$ 个 $j\in[\epsilon_0 N,N]$ 满足
$$
            |m_{j,X}-m_{j,Y}|>
                       e^{-C_0N}\max(m_{j,X},m_{j,Y}).              \tag{2}
$$
这里起始 $N$ 可以依赖这两份律。若不然，取 $\epsilon_0<\epsilon/3$、$C_0>C$，把小于 $\epsilon_0 N$ 的阶及 (2) 的全部例外大差项删掉，按 (1) 两律相同。

## 未知系数的控制

设 $1\le m\le n$，$1\le l_1<\cdots<l_m\le n$，$P(t)=\sum_{q=1}^m b_q t^{2l_q}$。则
$$
          \sup_{0\le t\le1}|P(t)|
             \le (C n/m)^m
                   \max_{0\le j<m}|P(e^{-j/(2n)})| .             \tag{3}
$$
事实上后面的值为 $\sum b_q x_q^j$，$x_q=e^{-l_q/n}\in[e^{-1},1]$。用 $x_q$ 上的第 $q$ 枚 Lagrange 多项式的系数乘这些值并求和，恰得 $b_q$。该多项式的系数绝对和至多
$$
          \frac{(2 e n)^{m-1}}{(q-1)!(m-q)!}
$$
因为 $|x_q-x_r|\ge |q-r|/(e n)$。对 $q$ 求和，用阶乘下盖得 (3)。因此 $m\le\delta n$ 时即使未知项散布在全部阶中，损失也至多 $\exp[n\delta\log(C/\delta)]$，可取 $C\ge e$。$m=0$ 直接取零。

## 频率区间

写 $n=\max I$，则 $(1-\epsilon)N\le n\le N$，缺失项数 $m=n-|I|\le\epsilon N$。沿用[偶矩表稿 (2)–(3)](moment.md)的 $L_n,t_{n,Z},M_Z$，先设 $C_1^n D_I\le1/2$，否则调整 (1) 右侧常数即可。因为第 $n$ 项仍在，照同稿有 $L_{n,Z}\ge L_n/2$。取小的固定 $b_0>0$ 及
$$
               T=b_0 n/L_n\ge c b_0 t_{n,Z},\qquad T\le C n.
$$
对每个单位方向 $u$，当 $0\le t\le1$ 时写
$$
       M_X(T t u)-M_Y(T t u)=P(t)+R(t).
$$
只将次数 $2j$、$1\le j\le n,\ j\notin I$ 的 Taylor 项列入 $P$。其余部分 $R$ 由 (3) 所对应的已知矩误差估计及实轴指数的 Taylor 余项给出
$$
              \sup_{0\le t\le1}|R(t)|
                           \le C(e^{-c n}+e^{C n}D_I).
$$
具体地，展开至 $2n-1$ 次，余项至多 $2(e b_0/2)^{2n}$，已知部分逐阶用[偶矩表稿 (3)](moment.md)求和。方向 $u$ 只在此时固定，不要求它非负。

现在 $e^{-1/2}\le t\le1$ 时，两份特征函数本身都已 $\le C e^{-cn}$，由同稿 (2) 对固定正 $b$ 的同宽衰减。于是 $P$ 在 (3) 的全部节点处也有 $C(e^{-cn}+e^{Cn}D_I)$ 上盖。先固定 $b_0$ 所给的 $c>0$，再令 $\epsilon>0$ 充分小，使 $\delta=\epsilon/(1-\epsilon)$ 满足 $\delta\log(C/\delta)<c/2$。由 (3) 吸收损失，得
$$
           \sup_{|\xi|\le T}|M_X(\xi)-M_Y(\xi)|
                     \le C(e^{-c'n}+e^{C'n}D_I).
$$
较大频率、导数和空间权照[偶矩表稿末节](moment.md)传递，使用 $n\asymp N$ 得 (1)。

## 切线选择

在同一方差定标下，若任意两条切线对每枚非负紧支光滑窗有任意大的 $N$ 能违反 (2) 的计数下盖，则它们在所有这些窗上同律，进而由极化与指数矩得场同律。也可只用[变号稿](../gauge/sign.md)原曲线上一列 $u\downarrow0$ 的非负窗，按该稿的互异实幂恢复全部正窗的各阶矩。此时用相同的高斯参考窗或相同的紧支正窗作整体单位。后一处用 (2) 于 Schwartz 正窗时，同宽输入按[排名定价稿末节](../../20261211-tangent-uniqueness/field/zero.md)及[密度稿](../../20261211-tangent-uniqueness/field/density.md)的 Schwartz 版本。只使用函数值的解析恢复，不需沿流消漂。这里是充分条件，还没有证明在临界原格上可在这种精度比较相隔两格距的大块高阶磁矩。

## 原格一列窗，只用趋于无穷的矩阶

取[变号稿](../gauge/sign.md)原曲线或[双副本稿](../gauge/cone.md)的逐轴偶且单调版，$w_N=w_{1/N}$，$N\ge2$。题定无限格上的未定标读数为 $Y_R(f)=\sum_x f(x/R)\sigma_x$，$R$ 取正实数。写
$$
  A_{j,N}(R)=
     \frac{E Y_R(w_N)^{2j}}{(E Y_R(w_N)^{2N})^{j/N}},
       \qquad
  \Omega_{j,N}=1-
         \frac{\liminf_{R\to\infty} A_{j,N}(R)}
              {\limsup_{R\to\infty} A_{j,N}(R)} .
$$
对固定 $N$ 两极限界都严格正，因按固定高斯参考窗定标有切线紧性、指数矩及非退化方差。先取 $R$ 极限界，再取 $N$ 极限界。

**判据。** 在相同的候选输入和[双副本稿的远隔及方差校准](../gauge/cone.md)下，
$$
  \boxed{\quad
    \text{Comparator C}\quad\Longleftrightarrow\quad
       \liminf_{N\to\infty}\frac1N
        \#\{\lceil\sqrt N\rceil\le j\le N:\ \Omega_{j,N}\ge N^{-N}\}=0 .
  \quad}                                                            \tag{4}
$$
若 C 失败，则有 $\epsilon_0,C_0>0$，对全部充分大的 $N$，至少 $\epsilon_0 N$ 个 $j\in[\epsilon_0 N,N]$ 有 $\Omega_{j,N}\ge e^{-C_0 N}$。这只用同一窗内两枚都趋于无穷的偶矩之比。没有实轴磁化、低阶矩、外加探针单位或零点。判据使用跨格距的全振幅，不要求 07 端的消漂或不变测度强版。

**第一步，必有低阶差。** 若 C 成立，任意固定 $j,N$ 的 $A_{j,N}$ 都收敛，故只需证反向。若 C 失败，按[切线紧性与指数矩](../../20261211-critical-magnetic-path/paper/field.tex)取两枚在参考窗单位不同的实际切线 $X,Y$。存在固定 $l\ge2$ 及 $a,s>0$ 使对全部充分小的正 $u$，
$$
   \left|\frac{E X(w_u)^{2l}}{(E X(w_u)^2)^l}
        -\frac{E Y(w_u)^{2l}}{(E Y(w_u)^2)^l}\right|\ge a u^s .    \tag{5}
$$
确实每个固定 $l$ 的差在 $\psi$ 邻域按[互异实幂](../gauge/sign.md)展开，若存在非零项就取首个。如果每个 $l$ 的全部项都为零，则沿每条正线段解析延拓并取稠密极限，在全部非负光滑紧支窗或其逐轴偶子类上得到相同的同窗标准化矩。在逐轴偶情形，取一枚任意非负窗的八份远隔反射副本，先得八份标准化和同律，再在原点取解析八次根，即得单份标准化律相同。继而按[双副本稿末节](../gauge/cone.md)比较远隔 $f+\eta g$ 的标准化四阶累积量在 $\eta^2$ 的系数。因任一正窗的四阶累积量严格负，得所有方差仅差共同倍数，故两条切线只差共同单位，矛盾。上述展开只用固定阶矩，未用沿流微分。

**第二步，在高阶单位下反演。** 对 $Z=X,Y$，重新令
$$
       U_Z=Z(w_N),\qquad H_Z=\|U_Z\|_{2N},\qquad V_Z=U_Z/H_Z .
$$
有 $c\le\|U_Z\|_2\le C$ 和 $c\le H_Z\le C N/t_{N,Z}\le C N$。这里 $t_{N,Z}$ 仍为一枚固定参考窗的第 $N$ 个正根。上述[矩表稿 (2)](moment.md)对这列 $U_Z$ 的常数统一，因为 $w_N\ge\psi$，有共同的正平台和一致的 Schwartz 包络。实指数矩上盖只用共同包络，虚轴衰减只用共同平台上的上下盖。两个单位之间于是只差至多线性于 $N$ 的因子。

给定包含 $N$ 且缺失不超过 $\epsilon N$ 项的 $I\subset\{1,\ldots,N\}$，令 $D$ 为 $V_X,V_Y$ 的 $2j$ 阶矩相对差在 $j\in I$ 中的最大值。重复 (3) 后的证明，用 $n=N$、$T=b_0 N$。因为 $\|V_Z\|_{2N}=1$，实轴 Taylor 余项仍至多 $2(e b_0/2)^{2N}$，已知项总和至多 $D e^{b_0N}$。在 $|t|\ge e^{-1/2}T$ 时原变量频率为 $|t|/H_Z\ge c b_0 t_{N,Z}$，故特征函数及其该段的绝对积分都有统一指数上盖，频率换元只多至多 $C N$ 的因子。仍可用 (3) 恢复全部缺失项，得 $V_X,V_Y$ 的密度一致差至多 $C(e^{-cN}+e^{CN}D)$。

在 $[-N,N]$ 上乘任何固定次幂后积分，只损失固定多项式。外面由 $H_Z\ge c$ 和统一 Wick 上盖直接得高斯尾。所以二阶和 $2l$ 阶矩之差也有同型上盖。又 $E V_Z^2\ge c N^{-2}$，两边各自恢复同窗方差单位只多固定多项式。于是 (5) 在 $u=1/N$ 的左端至多
$$
                         C_l(e^{-c'N}+e^{C'N}D).                    \tag{6}
$$
$D$ 不大于 $\max_{j\in I}\Omega_{j,N}$，因为两枚切线的矩比沿各自原格列传递。若在 $[\epsilon_0 N,N]$ 中大差项不足 $\epsilon_0 N$ 枚，取 $\epsilon_0<\epsilon/3$，删去更小排名和全部大差项组成 $I$。第 $N$ 项恒为一，故仍保留。取 $C_0>C'$，则 (6) 指数小，与 (5) 的 $aN^{-s}$ 下盖矛盾。故所述加强及 (4) 都成立。一样可把 $1/N$ 换成任意 $u_N\downarrow0$ 满足 $\log(1/u_N)=o(N)$。

这里的格距两极限界尚未比较。该判据也不允许预先指定一条任意的同步极限 $R=R(N)$。
