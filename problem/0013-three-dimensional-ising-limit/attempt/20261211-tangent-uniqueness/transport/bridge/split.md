# 相邻两路合并时的方差估计

与[反射随机游走](walk.md)配套。采用[变基数表 (3)–(5)](../skeleton/history.md)及[规则中心版本](../skeleton/fisher.md#同一规则表上的历史分解)的工作输入。目标是在 $\delta$ 很小时，把一次磁荷辨认的偏差保持在 $\delta^m$ 量级，并允许连续做 $\asymp\delta^{-2m}$ 次。为此在同一张表上同时保存有限多份递增读数，先从各路送出两支，再把相邻两路送来的量相加。平均时的平方差正好可以支付非线性项的变化。

## 复制一张固定旧表

固定倍率 $k$ 及一条共同聚点列
$$
        X_R\Rightarrow X,\qquad X_{kR}\Rightarrow Y,\qquad
             b_{kR}/b_R\longrightarrow\lambda\in(0,\infty),
                           \qquad b_R=1/u_R.
$$
假定两切线 $X,Y$ 不同，采用各自独立的样本。取[有限探针 (5)](../skeleton/history.md)所需的固定大立方，按仿射映射拉回 $D=(0,1)^3$。为简洁，下文仍把拉回场记作 $X,Y$，其磁泛函记作 $\mathcal L_X,\mathcal L_Y$。用规则中心和体积均匀概率，每个选定的 $w$ 为 $D$ 内非负光滑有界函数，归一为 $\int_D w=1$，另用常数权 $1$。窗口、坐标平移和立方大小固定后，所有常数允许依赖这些选择。

旧表实读数 $V$ 仅用逐站和 $\sigma_i+\tau_{ki}$，同时翻号为奇。对两层的原格磁系数分别记 $\ell_X,\ell_Y$，先平均掉另一层。记
$$
       a(V)=\ell_X(V),\quad b(V)=\lambda\ell_Y(V),\quad
       P_X V=V-E[V\mid\tau],\qquad P_Y V=V-E[V\mid\sigma].
$$
固定旧单位 $s>0$。在新半径 $R$ 选 $n^3$ 枚规则中心，平移旧表，$n^3 b_R^2\to q s^2$。$W_V(w)$ 表用 $w$ 乘权、除以 $n^3$ 的旧表读数和。中心间隔可远大于旧表直径。给定任意有限多张旧读数和权，按上述规则中心结论，
$$
 \frac{W_V(w)}{b_R}\ \Rightarrow\
 L_V(w)=a(V)X(w)+b(V)Y(w)+G_V(w),\qquad
 E[G_V(w)G_U(w')]=\frac{E[V U]}{q s^2}\int_D w w'.              \tag{1}
$$
$G$ 为独立于两切线的联合中心高斯，所有固定阶矩一并传递。对 $P_X V$ 等额外固定读数也用同一公式。记 $L^X_V(w)=L_{P_X V}(w)$，其信号部分为 $a(V)X(w)$，高斯部分写 $G^X_V(w)$。它与所有 $L_U-L^X_U$ 独立，由 $P_X$ 的正交性。$X$、$Y$ 对调有同样结论。$L_V^X$ 与 $L_V^Y$ 之间不要求独立。

对 (1) 中读数的固定连续线性增长函数，乘回 $b_R$ 作为真实新表读数，$a,b$ 两系数传到相应的 $\mathcal L_X,\mathcal L_Y$。第二层这里用 $\lambda b_R/b_{kR}\to1$。详见[远端传递](../skeleton/history.md#固定旧表的抽样极限)。全部极限都先固定旧表和本步参数，未要求对于变化的整张历史有共同收敛速度。

## 一步需要保持的量

给定 $0<\delta\le\delta_0$、$1\le q\le2$。$m\ge1$ 为下节的有限辨认阶，$N=\lceil\delta^{-m}\rceil$。用 $N$ 路旧读数 $V_r$，$1\le r\le N$，写 $a_r=a(V_r), b_r=b(V_r)$，取两个固定参考量 $A,B>0$，$H=A+B$。要求
$$
 \begin{gathered}
     A/2\le a_r\le2A,\quad B/2\le b_r\le2B,\\
     |a_r-a_{r'}|/A+|b_r-b_{r'}|/B\le C_2/N
                           \qquad (|r-r'|\le2),\\
      E_r=\frac{\|P_XV_r\|_2^2}{s^2 A^2}
                +\frac{\|P_YV_r\|_2^2}{s^2 B^2}\le K/\delta .
 \end{gathered}                                                     \tag{2}
$$
$C_2$ 固定，例如 $20$。每张 $V_r$ 递增。$A/B$ 无须有界。

**结论。** 预先给出 $0\le\psi_r\le1$，相邻两项之差绝对值至多 $8/N$。有 $C_0$ 与 $K$ 无关，对任一足够大的固定 $K$，取常数 $\xi>0$ 充分小并写 $\zeta_r=\xi\psi_r/N$。在充分大的任一新半径上，每路可把 $W_{V_r}(1)$ 拆为奇递增的两支 $U_{r,+},U_{r,-}$，和不变，且
$$
 \boxed{\qquad
     a(U_{r,\pm})=(1/2\pm\zeta_r)a_r,\qquad
     b(U_{r,\pm})=(1/2\mp\zeta_r)b_r .
 \qquad}                                                           \tag{3}
$$
任意 $|r-r'|\le2$ 的两支 $V'=U_{r,+}+U_{r',-}$，以新单位 $b_R$ 计算满足
$$
 \boxed{\quad
    \frac{\|P_X V'\|_2^2}{b_R^2 A^2}
        +\frac{\|P_Y V'\|_2^2}{b_R^2 B^2}
                 \le \frac{E_r+E_{r'}}{2q}+C_0 .
 \quad}                                                             \tag{4}
$$
在 $\psi_r=0$ 的位置取 $U_{r,+}=U_{r,-}=W_{V_r}(1)/2$。因此在两端点令 $\psi$ 为零即可处理反射，例如最右一路的正支反射后与其左邻的正支相加，可将端点的正支换成负支再用 (4)。

## 固定偏差，连续选系数

简记 $L_r=L_{V_r}$，$u=a_r/H$，$v=b_r/H$，计算第 $r$ 路时 $\zeta=\zeta_r$。参数位于 $0\le u,v\le2$、$1/2\le u+v\le2$ 的紧集。对每张 $w$ 写
$$
 \begin{aligned}
     Q_X(\omega;u,v,w)
       &=\frac{\mathcal L_X(\sin(\omega u X(w)))}{\omega u}
                                  E\cos(\omega vY(w)),\\
     Q_Y(\omega;u,v,w)
       &=\frac{\mathcal L_Y(\sin(\omega v Y(w)))}{\omega v}
                                  E\cos(\omega uX(w)).
 \end{aligned}
$$
零分母取极限。由[有限探针 (5)](../skeleton/history.md)的论证，可先选 $m$ 及有限个 $w$，使 $Q_X-Q_Y$ 的 $\omega^{2h}$ 系数，$1\le h\le m$，在全部 $w,h$ 上的平方和有统一正下界。若二点已不同，可取 $m=1$。这里的紧集与该稿的最大权一只差共同的有界正因子。

置 $\omega_l=l\sqrt\delta$，$1\le l\le m$。取固定矩阵 $c_{hl}$ 满足 $\sum_l c_{hl}l^{2j}={\bf1}_{h=j}$，$1\le j\le m$。记
$$
   D_{wh}(u,v)=\delta^{-h}\sum_l c_{hl}
                           (Q_X-Q_Y)(\omega_l;u,v,w).
$$
由偶 Taylor 展开，连同 $u,v$ 的一阶导数，$D_{wh}$ 与上述对应系数相差 $O(\delta)$，因更低阶项被精确消去。所有界可由 Wick 和远端泛函的一次范数界逐项得到。故 $\sum D_{wh}^2\ge c$，并且
$$
       c_{wl}^*(u,v)
          =\frac{2\zeta}{\delta^m}
             \frac{\sum_h D_{wh}(u,v)\delta^{m-h} c_{hl}}
                  {\sum_{w',h}D_{w'h}(u,v)^2}
$$
的绝对值和关于 $u,v,\psi_r$ 的 Lipschitz 常数都至多 $C\xi$。特别有
$$
        \tfrac12\sum_{w,l} c_{wl}^*(Q_X-Q_Y)(\omega_l;u,v,w)
                                   =\zeta .                        \tag{5}
$$
这一步避免在两路之间反复切换最大探针。即使某些低阶系数在个别权比为零，也没有除以它们。

记 $\sigma_{r,w}^2=E G_{V_r}(w)^2$，
$$
 \begin{split}
   d_{r,wl}&=\tfrac12(Q_X+Q_Y)(\omega_l;u,v,w),\qquad
   e_{r,wl}=\exp[\omega_l^2\sigma_{r,w}^2/(2H^2)],\\
   \phi_{r,wl}(x)&=e_{r,wl}\,\frac H{\omega_l}\sin(\omega_l x/H)
                               -d_{r,wl}\,x,\\
   F_r&=\sum_{w,l} c_{wl}^*(u,v)\phi_{r,wl}(L_r(w)).
 \end{split}                                                       \tag{6}
$$
用 $\|V_r\|_2^2\le\|P_XV_r\|_2^2+\|P_YV_r\|_2^2$，有 $1\le e_{r,wl}\le C_K$。在磁系数中，高斯平均精确消去 $e_{r,wl}$。故 $\mathcal L_X(F_r)/a_r=\zeta$，$\mathcal L_Y(F_r)/b_r=-\zeta$。各标量函数乘系数后的导数至多 $C_K\xi$，二阶导数至多 $C_K\xi\sqrt\delta/H$，均指绝对值。取 $\xi$ 足够小，$L_r(1)/2\pm F_r$ 按各旧副本的输入量的导数均在基准平均的 $[1/3,2/3]$ 倍内。这里用 $w$ 有界及其数目固定。

## 一次交叉项

对任意两路 $r,r'$，有
$$
         |E[L_{r'}^X(1)F_r]|\le C_K\xi A^2,\qquad
         |E[L_{r'}^Y(1)F_r]|\le C_K\xi B^2.                        \tag{7}
$$
只证第一式。信号项 $a_{r'}X(1)$ 先从 (6) 的输入中删去 $a_r X(w)$，这个替换后的读数与 $X(1)$ 独立。用一阶导数上盖付 $C_K\xi A^2$。对高斯项分部积分，
$$
        E[G_{V_{r'}}^X(1)\phi_{r,wl}(L_r(w))]
          =E[G_{V_{r'}}^X(1)G_{V_r}^X(w)]\,
                                E\phi_{r,wl}'(L_r(w)).
$$
协方差绝对值至多 $C K A^2/\delta$。导数均值恰为
$$
        E\cos(\omega_l u X(w))E\cos(\omega_l vY(w))-d_{r,wl}
                                        =O(\delta),
$$
最后一步用 $\int w=1$ 及 $\omega_l^2\le m^2\delta$。乘系数即得 (7)。因此合并时线性项只用一个常数，不用 $1/\delta$。

## 两路非线性之差

对 $|r-r'|\le2$ 写
$$
 \mathscr D^2=
      \frac{\|L_r^X(1)-L_{r'}^X(1)\|_2^2}{A^2}
        +\frac{\|L_r^Y(1)-L_{r'}^Y(1)\|_2^2}{B^2}.
$$
记 $F_r^{\perp X}$ 为把 (6) 中各 $L_r$ 都换成 $L_r-L_r^X$ 的函数，系数不变。它是有限格上只读第二层的相应替代读数的极限。令 $I_r^X=F_r-F_r^{\perp X}$。有
$$
      \frac{\|I_r^X-I_{r'}^X\|_2}{A}
          +\frac{\|I_r^Y-I_{r'}^Y\|_2}{B}
                   \le C_K\xi(1+\mathscr D).                        \tag{8}
$$

先列出对 $w$ 的四阶界。由 (1)、(2)、正交投影及信号四阶矩，
$$
 \begin{aligned}
      \|L_r^X(w)\|_4&\le C_K A/\sqrt\delta,\\
      \|L_r^X(w)-L_{r'}^X(w)\|_4&\le C A(\mathscr D+1/N),\\
      \|L_r(w)-L_{r'}(w)\|_4&\le C H(\mathscr D+1/N).
 \end{aligned}
$$
信号部分由两路权差给出 $1/N$，高斯部分由常权的差乘 $\|w\|_2$ 控制。$L_r-L_r^X$ 也有最后一式的界。另有
$$
       |e_{r,wl}-e_{r',wl}|\le C_K\sqrt\delta\,\mathscr D ,
$$
由两个高斯标准差之差至多 $C H\mathscr D$ 与标准差之和至多 $C_K H/\sqrt\delta$。$d_{r,wl}$ 的变化至多 $C/N$，$c_{wl}^*$ 的变化至多 $C\xi/N$。所以比较同一个自变量上的两个含系数一阶导数，其差至多
$$
                 C_K\xi(1/N+\sqrt\delta\,\mathscr D).
$$
对 $I_r^X$ 的每一项，从 $L_r-L_r^X$ 到 $L_r$ 沿线段积分一阶导数。两路比较时，改变线段增量 $L_r^X$ 付 $C_K\xi A(\mathscr D+1/N)$。改变导数系数付 $C_K\xi A(1/(N\sqrt\delta)+\mathscr D)$。改变导数自变量用二阶导数界及两枚四阶矩，付 $C_K\xi A(\mathscr D+1/N)$。由 $N\sqrt\delta\ge1$ 得第一层结论，第二层同理。此处各层按自己的磁荷定单位，所以允许 $A/B$ 很大或很小。

## 平方差支付及有限表修正

先按 (1) 的极限计算。(4) 的主线性项是 $(L_r(1)+L_{r'}(1))/2$，其两份投影平方按 $A^2,B^2$ 除后相加为
$$
     \tfrac12\sum_{j\in(r,r')}
          \left(\frac{\|L_j^X(1)\|_2^2}{A^2}
                        +\frac{\|L_j^Y(1)\|_2^2}{B^2}\right)
                                -\tfrac14\mathscr D^2 .
$$
求和按两项计，即使两标相同。括号内各项的和由 (1) 至多为 $E_j/q+C$，$C$ 不依赖 $K$。在有限表展开交叉项，第二因子中的投影可去掉，传给 (7)。非线性差的投影平方用投影到只读另一层子空间的距离上盖，具体减去 $F_r^{\perp X}-F_{r'}^{\perp X}$ 的有限格版本后传给 (8)，另一层亦然。总上盖为
$$
          \frac{E_r+E_{r'}}{2q}+C+C_K\xi+C_K\xi^2
                      +(-1/4+C_K\xi^2)\mathscr D^2 .
$$
故可先选 $C_0>C+2$，随后给定任意足够大的 $K$ 再定 $\xi$ 充分小，得到 (4) 且有严格余量。

最后在实际表上以 $W_{V_r}/b_R$ 代替各 $L_r$ 代入 (6)，把结果乘回 $b_R$，记作 $\widehat F_r$。若 $\zeta=0$ 则取 $F_r^*=0$。若 $\zeta>0$，令 $x=a(\widehat F_r)/a_r$，$y=b(\widehat F_r)/b_r$，它们分别趋于 $\zeta,-\zeta$。实际用
$$
       F_r^*=\frac{2\zeta}{x-y}
                \left(\widehat F_r-\tfrac12(x+y)W_{V_r}(1)\right),
             \qquad U_{r,\pm}=\tfrac12 W_{V_r}(1)\pm F_r^* .
$$
因为常权平均的两磁荷精确保留，(3) 在实际表上精确成立。固定本步所有参数再取 $R$ 充分大，修正后各导数仍在平均的 $[1/4,3/4]$ 倍内，且 (4) 的严格余量足够。可同时处理任意有限个这样的操作。
