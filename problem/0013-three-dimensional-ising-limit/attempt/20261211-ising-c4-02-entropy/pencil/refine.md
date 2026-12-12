# 迹列的三分之一负权与两位置截面

Lacia，ising-02。模型为三维最近邻、单位耦合、精确临界、零场、无限体积自由态，$X$ 为轴距一二点归一的任一实际磁切线。沿用[迹列缩窗](trace.md)、[横向环带](../isolate/ring.md)、[远横迭代](feedback.md)、[内部型](../review/internal.md)及其候选前提，所读版本依次为 8a66aea2、871784f3、1f6ff1fa、117ab71c。以下用偶扇区的迹列 $J_\ell$，$G_f=\mu(f)$ 为居中位置概率乘子，$\mathcal J=MS$ 为质量与静止自旋之积，$D_L=(1+M^2/L^2)^{1/2}$，$D=D_1$。常数对切线一致。

## 结论

设 $1/3<r<1$，$j\ge4$ 为整数，$u_R=J_\ell[(1+M^2/R^2)^{-j}]$。对 Schwartz 函数 $f$ 有
$$
  \boxed{\quad
    \|D^{-r}\mathcal J G_f u_R\|+\|D^{2-r}G_f u_R\|
                    \le C_{f,r,j} R^5,\qquad R\ge1 .
  \quad}                                                            \tag{1}
$$
允许加常数剖面。令 $w_j=J_\ell[M^2/(1+M^2)^{j+1}]$，$g_\lambda(x)=g(\lambda x)$，其中 $g$ 为 Fourier 支在固定紧段的 Schwartz 函数。存在 $\eta_r>0$，使 $v=w_j$ 或 $u_1$ 时
$$
 \boxed{\begin{aligned}
  \|D_L^{-r}\mathcal J G_{g_L}v\|
             &\le C L^{3/2-\eta_r},\\
  \|D_L^{2-r}G_{g_L}v\|
             &\le C L^{1/2-\eta_r},&&L\ge1,\\
  \|D^{-r}\mathcal J G_{g_{1/W}}v\|+\|D^{2-r}G_{g_{1/W}}v\|
             &\le C_\epsilon W^{5/2+\epsilon},&& W\ge1 .
 \end{aligned}}                                                     \tag{2}
$$
这里 $\epsilon>0$ 任意，第一行也可把 $D_L^{-r}$ 换成 $D^{-r}$。所需的 Schwartz 半范数均为固定有限阶。由此[长度与权重 (1)–(2)](../front/graph.md)的联合密度平方根有所有 $s<2/3$ 的非负阶 $H^s$ 上盖，每个 Borel 权重图的两位置 $d$ 管有 $O(d^2)$ 上盖，详见末节。

## 有限中心窗上的壳

按[迹列缩窗稿 (3)–(4)](trace.md#外横频积分)取 $X_t=\sigma_t X,\ 0<t<1$，$w_\omega=J_\ell[M^2 f_\omega(M)]$，$f_\omega(M)=\int\omega(c)(M^2+c)^{-1}dc$。$\omega$ 光滑，支在固定正紧段，有充分多消矩，所需固定阶半范数先归一。置 $L,W\ge1$，其中至少一个为一，$f=g_{L/W}$。设 $A=L^2 d$，$d,T\ge1$ 为二幂，$P_A$ 在 $d=1$ 限 $1+M^2<2L^2$，其余限 $A\le1+M^2<2A$。$P_T$ 限 $T\le1+|\mathcal J|<2T$。令
$$
        z=P_A P_T G_f w_\omega,\qquad t_*=\max(1,TL/A).
$$
下式的范数保留中心积分。对任意 $\delta>0$ 有
$$
 \boxed{\begin{aligned}
       \|z\| &\le C d^{-1/2},\\
       \|z\| &\le C_\delta(2ATLW)^\delta W^{5/2}
                                     A^{-3/4}L^2 t_*^{-2},\\
       \|z\| &\le C_\delta(2ATLW)^\delta W^{5/2}
                         A^{-5/6}L^2 t_*^{-1},&& d>L .
 \end{aligned}}                                                     \tag{3}
$$
令 $T=1$ 并去掉 $P_T$ 时三行仍成立。第一行由[内部型 (1)](../review/internal.md#有界剖面)的质量图恒等式得 $\|D G_f w_\omega\|\le C L$，因 $\|M^2 w_\omega\|+\|w_\omega\|\le C$ 且 $\|f'\|_\infty\le C L$。复剖面分实虚部。$d=1$ 只用有界性。

沿用迹列缩窗稿的
$$
   x=\chi(k) B_+(b) w_\omega,\qquad
   H_f=b\int f(Y+x')\mu(dx'),\qquad G_f w_\omega=\mathcal L H_f x ,
$$
其中 $2ab=M^2+k^2$，$\mathcal L$ 是在 $Y=0$ 的外横频积分和 $1<b<2$ 的平滑平均，含 $k/L$ 的固定平台。令 $P$ 是 $P_A$ 再限稍宽的外带 $b\asymp1,\ |k|\le C L$。由该稿 (3)，对任意波 $y$ 及 $q=0,2$ 有
$$
 \|P_T P_A\mathcal L y\|
   \le C\sqrt L\, T^{-q}\sum_{i=0}^q(A/L)^{q-i}\|P N^i y\| .        \tag{4}
$$
$T=1$ 时只用 $q=0$。取 $X_0=2ATLW,\ n=X_0^\nu$，$\nu>0$ 最后取小。按该稿有界迹近似，$D_n$ 表两侧卷积之差，$\ell_0=c_*/n$ 为阶跃下端的宽度。至多两次反向零旋转 $N$ 及固定阶平移在 $D_n$ 上只付 $C n^C$，指数与 $\nu$ 及为误差选取的高阶无关。下文省略的误差可在投影后的普通范数取 $O(X_0^{-20})$。所有 $N$ 导数只作用于保留项。

## 保留二阶零点

当 $d=1$ 或 $A<n^8$，直接用迹列缩窗稿 (4) 第三项的原波计算，保留零次与两次导数，得到
$$
            \|z\|\le C n^C W^{5/2} A^{1/4} t_*^{-2}.
$$
宽窗时 $\widehat f$ 的 $i$ 阶导数至多 $C W^{1+i}$，在原稿对 $N^i j(f)$ 的平方积分中保留 $|k|\le C/W$ 多得 $W^{-1/2}$ 的范数因子。近 $b=0$ 仍按 $M\le\sqrt{2ab}$ 积分。这里 $A^{1/4}/(A^{-3/4}L^2)=d$ 可由 $n^C$ 吸收，若 $d>L$ 则额外的 $A^{1/12}$ 亦可吸收。

现设 $d\ge2,\ A\ge n^8$。在 $P$ 上 $a\asymp A$。用[横向环带稿 (3)](../isolate/ring.md#未移频波的两次转动)的两次守恒分部，直接取 $\theta(v/\ell_0)$，将 $a_{\rm out}^2H_f x$ 化为 $D_n$ 及其至多两次平移导数分别作用于三份波 $v_i(f)$。按 $i=0,1,2$，各波在保持 $a$ 的标架上写作
$$
   v_i(f)=\zeta(a/A)a^{1-i} h_i(k) Q_i,\qquad
   h_i(k)=\widehat{f^{(2-i)}}(k),\qquad
   Q_i=m_{\ell_0}(b)\frac{p_{2+i}(m,k)}{m^2+k^2}.                   \tag{5}
$$
这里 $m$ 是输入质量，$b=(m^2+k^2)/(2a)$，$p_{2+i}$ 是有界偏振系数的齐次多项式。$\zeta$ 是稍宽的光滑壳。用[远横迭代 (4)](feedback.md#两次法向分部)的平移转移截断及迹列缩窗稿的小半径楔边余量，去掉下端导数和 $a$ 壳外的输入。只用 $D_n$ 的有界算子范数，不需窄带探测器。下端余量不限制横向支撑。

对 $j'=0,1,2$ 有
$$
   \|N^{j'} v_i(f)\|
       \le C n^C W^{j'+1/2} A^{5/4-i/2}L^{3/2-i}(A/L)^{j'} .       \tag{6}
$$
确实 $N=ia\partial_k$。令 $\rho=(m^2+k^2)^{1/2}$。有
$$
 \begin{aligned}
    |\partial_k^q Q_i|&\le C_K\rho^{i-q}(1+\ell_0 b)^{-K},\\
    |\partial_k^l h_i|&\le C W^{1+l}L^{1-i-l}
             \min(1,(|k|/L)^{(2-i-l)_+})\mathbf1_{|k|\le C L/W}.
 \end{aligned}
$$
若 $q+l=j'\le2$ 且 $q>i$，余下零点至少 $q-i$ 阶，抵去 $\rho^{i-q}$ 后的费用 $L^{i-q}\le A^{i/2}L^{-q}$。若 $q\le i$，由纵窗衰减同样可付 $C n^C A^{i/2}L^{-q}$，因为 $\sqrt A\ge L$。积分测度以 $da\,dk\,dm/a$ 上盖，留出的纵窗衰减使有效体积至多 $C n^C L\sqrt A/W$。这给 (6)。可先在 $m$ 正紧段取导数，再用同一界穷尽。乘上输出的 $a^{-2}$ 只付 $C A^{-2}$，因 $N$ 保持 $a$。代入 (4) 并用乘积法则，得到 (3) 第二行。

## 精确移频

设 $d>L$，并继续要求 $A\ge n^8$。取
$$
      C_0 L\le p\le\sqrt A,\qquad
      \widehat f_+(k)=-k^{-2}h_0(k-p) .
$$
$C_0$ 大于横频支撑常数的两倍。$f_+$ 是 Schwartz 函数，$f_+''=e^{ipy}f''$ 精确成立。故不需 $p/L$ 有任何正幂余量。所用 $f_+$ 的各固定阶半范数只付 $X_0$ 的固定幂，且 $\|f_+\|_1$ 有固定多项式上盖，例如由 $\widehat f_+$ 和一次导数的二次范数。楔边截断仍可用相同的 $\ell_0$。

先证
$$
                \|\sqrt a H_{f_+}x\|\le C L^{3/2}/p .               \tag{7}
$$
由 Plancherel，$\|f_+^{(i)}\|_2\le C p^{i-2}(L/W)^{3/2}$，$i=0,1$。对 $x$ 和 $ax$，在 $Y$ 表示下都有固定有限项 $\xi(Y)B(b)v$ 的展开，其中 $\xi$ 有界，$v$ 是 $w_\omega$ 或 $M^2 w_\omega$，$B$ 的所需 $b$ 权可积。对任一此类项，用
$$
   \int |\xi(Y)|^2\|\mu(F(Y+\cdot))v\|^2 dY
     \le \int |\xi(Y)|^2\langle v,\mu(|F(Y+\cdot)|^2)v\rangle dY
     \le \|\xi\|_\infty^2\|F\|_2^2\|v\|^2 .
$$
对 $f_+$ 的实虚两部 $F$ 用[远横迭代 (3)](feedback.md#移频后剖面的半阶质量图)的恒等式
$$
   \|\sqrt a H_F x\|^2=\Re\langle H_F ax,H_F x\rangle
                       +\tfrac12\langle x,b G_{(F')^2}(Y)x\rangle ,
$$
其中 $G_{(F')^2}(Y)=\mu((F'(Y+\cdot))^2)$。这给 (7)。横坐标积分保留了窄窗的二次范数，正好抵去 (4) 的 $\sqrt L$ 损失。

在 (5) 的标架用 $Z=N/a$ 和 $U_p=e^{ip Z}$。$U_p$ 把 $k$ 移至 $k+p$，保持 $a,m$ 并与 $N$ 强对易。$a=0$ 时将 $Z$ 补零。对 $0\le q\le p$，$U_q P U_{-q}$ 上有 $a\asymp A,\ |k|\le C L+p,\ b\asymp1$。所以 (5) 的表示也适用于 $H_{f_+}x$ 在 $U_p P U_{-p}$ 上的输出，取同一 $\zeta$。注意移回后才作 (4) 的外积分。令
$$
                 \Delta v=v_0(f_+)-U_p v_0(f).
$$
对 $j'=0,1,2$ 有
$$
        \|N^{j'}\Delta v\|
           \le C n^C W^{j'+1/2} A L^{3/2}\sqrt p\,(A/L)^{j'} .      \tag{8}
$$
当 $k$ 导数全落在 $h_0(k-p)$ 上，用 $|Q_0(k)-Q_0(k-p)|\le C\min(1,p/m)$，其平方在 $dm$ 下积分至多 $C p$。横频因子由 (6) 前的上盖给 $\|\partial_k^{j'}h_0\|_2\le C W^{j'+1/2} L^{3/2-j'}$。若 $q=1,2$ 次导数落到 $Q_0$，则两波分开估计。以 $s=k-p$，$l=j'-q$，质量积分给 $C|s|^{1-2q}$ 或 $C|s+p|^{1-2q}$。前者乘以 $\min(1,(|s|/L)^{2-l})^2$ 后至多 $C L^{1-2q}$，因 $5-2j'\ge1$。后者在 $|s|\le C L/W$ 上直接满足同一界。故横频与质量的平方积分至多
$$
       C W^{2l+1} L^{4-2j'}\le C W^{2j'+1} L^{3-2j'}p .
$$
这就证明 (8)，没有把缺少零点的移频余项单独放进图域。

## 交换误差和移频选择

对 $i=1,2$，由 $|\widehat{f_+^{(2-i)}}(k)|\le C p^{-i}|h_0(k-p)|$，(6) 的 $j'=0$ 版对 $v_i(f_+)$ 仍成立。按[远横迭代 (8)](feedback.md#与有界代表的换位)用
$$
       [Z,D_n]=a^{-1}\big([N,D_n]-[a,D_n]Z\big)
$$
在 $P U_{-q}D_n U_q v_0(f)$ 上积分。由 (6) 的零次和一次界及 $a\asymp A$，得到
$$
  \|P(U_{-p}D_n U_p-D_n)v_0(f)\|
              \le C n^C W^{3/2} A^{1/4}L^{3/2}p .
$$
可在两端先加 $a$ 的正紧带，$N$ 和 $U_q$ 保持这些带。$a^{-1}$ 只出现在输出，故无低带逆元问题。

从 $P H_f x$ 的 (5) 表示去掉 $i=1,2$，再以 $U_{-p}D_n U_p$ 代 $D_n$，将 $U_p v_0(f)$ 换成 $v_0(f_+)$，最后按同一守恒系数还原 $P U_{-p}H_{f_+}x$。只有差波项 $a^{-2} U_{-p} D_n\Delta v$ 使用 (4) 的两次导数，由 $[N,U_{-p}]=0$ 和 (8) 控制。其余用 (4) 零次。移频后的整波用 (7)，在移过的带上 $\sqrt a\asymp\sqrt A$。于是
$$
 \|z\|\le C n^C W^{5/2}L^2
       \left(\frac{A^{-1/2}}p+A^{-1}\sqrt p\,t_*^{-2}
                         +A^{-5/4}+A^{-7/4}p\right)
                          +O(X_0^{-20}).                            \tag{9}
$$
确实 $i=1,2$ 项除回 $a^2$ 并乘 $\sqrt L$ 后仅需 $C n^C W^{1/2}(A^{-5/4}L+A^{-7/4})$。对换位误差未取额外的 $N$ 导数。

取 $p=C_0 A^{1/3} t_*^{4/3}$。由 $d>L$ 有 $p\ge C_0 L$。若 $p\le\sqrt A$，(9) 括号前两项至多 $C A^{-5/6} t_*^{-4/3}$，后两项至多 $C A^{-5/4}$。后者与 (3) 第二行的 $A^{-3/4}t_*^{-2}$ 取较小值，至多 $C A^{-1} t_*^{-1}$。若 $p>\sqrt A$，则 $t_*\ge c A^{1/8}$，(3) 第二行直接给第三行，因为 $A^{1/12}/t_*\le C$。最后取 $\nu$ 充分小即得 (3)。

## 求和与解去质量平方

以 $T$ 乘 (3) 求和。$d\le L$ 用前两行的几何平均并代入 $t_*^{-1}\le A/(LT)$。$d>L$ 用第三行。先到 $T=(2ALW)^{12}$，以上用第二行的两阶衰减。取 $\delta$ 足够小吸收对数，得任意 $\epsilon'>0$ 下
$$
 \|\mathcal J P_A G_f w_\omega\|
   \le C_{\epsilon'}(2ALW)^{\epsilon'}W^{5/2}
      \begin{cases}
          L^{5/4}d^{3/8},&d\le L,\\
          L^{4/3}d^{1/6},&d>L .
      \end{cases}                                                  \tag{10}
$$
乘 $D_L^{-r}$ 再付 $C d^{-r/2}$。在 $d\le L$ 求和的 $L$ 幂除任意小损失外至多 $5/4+(3/8-r/2)_+<3/2$，在 $d>L$ 用 $1/6-r/2<0$。同样用 (3) 去掉 $P_T$ 的版本，
$$
 \|D_L^{2-r}P_A G_f w_\omega\|
   \le C_{\epsilon'}(2ALW)^{\epsilon'}W^{5/2}
      \begin{cases}
          d^{(1-r)/2},&d\le L,\\
          L^{1/3}d^{1/6-r/2},&d>L .
      \end{cases}                                                  \tag{11}
$$
两段在 $d=L$ 处的幂均为 $L^{(1-r)/2}$。这些严格余量给出 (2) 对 $w_\omega$ 的有限中心窗版。

按[迹列缩窗稿的逐切线还原](trace.md#求和与单条切线)将 $\omega$ 换为 $e^{-2t}\omega(e^{-2t}\cdot)$，$f$ 换为 $f(e^t\cdot)$，分别展开中心 Fourier 级数。归一横窗的 Fourier 支只放宽固定倍，上面所需的固定阶半范数对每一枚系数有任意幂衰减。$M_t=e^t M,\ \mathcal J_t=e^t\mathcal J$，还原输入为 $e^{t/2} w_\omega$，所求壳只放宽固定倍。可直接用稍宽的 $P_A,P_T$ 重做 (3)，$d$ 在固定倍的一附近时按首壳处理。故 (3) 可在单条切线上使用。

对 $w_j$ 在 $z=1$ 用[参数补偿](magnetic.md#消去参数平均和矩条件)的 $\partial_z^j(R_z-f_{\Theta_z})$，$R_z(m)=(m^2+z)^{-1}$，乘 $M^2$ 以及 $(-1)^j/j!$。在 (3) 求和前用宽 $X_0^{-\gamma}$ 的高阶近似单位，先取 $\gamma>0$ 足够小以吸收半范数损失，再取足够高的消矩阶数。近似误差在普通范数可取 $O(X_0^{-20})$，因为 $\rho_{\ell,X}([0,m])\le C m$ 且 $j\ge1$，所有所需的 $M^2\partial_z^{j+i}R_z$ 有共同的二次上盖。此步第一行的壳界允许多付 $X_0$ 的任意小幂，(10)–(11) 的求和不变。

对余下补偿的相邻差，在新单位 $X^{[B]}=\sigma_{-\log B}X$，$B=2^i$，按[迹列缩窗稿末节](trace.md#补矩和解去质量平方)输入付 $B^{1/2-2j}$，$\mathcal J$ 多付 $B$。窄窗变为 $g_{L/B}$，$D_L$ 变成 $D_{L/B}$。若 $B>L$，负权上盖用 $D^{-r}$，正权用 $(B/L)^{2-r}D^{2-r}$。原宽窗则变为 $g_{1/(WB)}$，正权至多付 $B^{2-r}$，负权只减小。由 (10)–(11) 求和所得的 $w_\omega$ 结论，各段额外费用至多 $C B^2 B^{5/2+\epsilon}$，可设 $\epsilon<1/4$。故 $j\ge4$ 时绝对可和，尾在普通范数趋零。至此有 (2) 的 $w_j$ 版。

用[迹列缩窗稿 (7)](trace.md#补矩和解去质量平方)，在正质量上
$$
          (1+m^2)^{-j}=\int_0^1 j v^{j-1}
                              \frac{m^2}{(m^2+v)^{j+1}}\,dv .
$$
置 $v=l^2$，在 $X^{[l]}$ 上输入变成 $2j\sqrt l\,w_j\,dl/l$，$\mathcal J$ 多乘 $l$。窄窗时 $g_L$ 变成 $g_{L/l}$，$D_L$ 变成 $D_{L/l}$。两种图乘 $dl/l$ 之前依次付
$$
              C l^{3/2}(L/l)^{3/2-\eta_r},\qquad
              C l^{1/2}(L/l)^{1/2-\eta_r}.
$$
均可积。宽窗时 $g_{1/W}$ 变成 $g_{1/(Wl)}$，$D$ 变成 $D_{1/l}$。$l\ge1/W$ 时用 $D_{1/l}^{-r}\le l^{-r}D^{-r}$ 和 $D_{1/l}^{2-r}\le D^{2-r}$，两项相加由 $C(l^{3/2-r}+l^{1/2})(Wl)^{5/2+\epsilon}$ 上盖。$l<1/W$ 时用
$$
      D_{1/l}^{-r}\le W^r D_{1/(Wl)}^{-r},\qquad
      D_{1/l}^{2-r}\le D_{1/(Wl)}^{2-r}.
$$
该段积分至多 $C(W^{r-3/2}+W^{-1/2})$。闭性给 (2) 的 $u_1$ 版，零质量不贡献。

最后在 $X^{[R]}$ 上 $u_R$ 变成 $\sqrt R\,u_1$，横窗变成 $f(x/R)$。负权转动图额外付 $R$，正质量图额外付 $R^{2-r}$。对 $f$ 的横频作光滑二幂分解，每枚写成 $g_H$，$H\ge1$，归一半范数对 $H$ 任意幂快降。$H\le R$ 的宽窗费用至多 $C R^{5/2+\epsilon}$ 乘此衰减，$H>R$ 用 (2) 窄窗式及 $D^{2-r}\le(H/R)^{2-r}D_{H/R}^{2-r}$。取 $\epsilon<r$ 得 (1)。常数剖面由 $\mathcal J u_R=0$ 及输入本身的质量图处理。

## 联合密度

沿用[长度与权重稿 (1)–(7)](../front/graph.md)和[平方根密度 (A)、(1)、(3)](../front/fisher.md)，所读版本为 64c6cc37、0dd7e9c5，保留两稿的全部候选前提。$d\tau$ 是正长度上剪切波的谱质量，$\Lambda=\sqrt{\mu(x^2)}$，在紧长度段 $I\Subset(0,\infty)$、紧权重段 $U\Subset(0,1)$ 取同一正位置平台读数 $W=\mu(\theta)$ 和柱截断 $a$。以 (1) 代替长度与权重稿 (4) 中的负权上盖。该稿 (7) 仍给 $D$ 图，插值给 $D^r$ 对偶，故可对任意 $1/3<r<1$ 使用平方根密度 (A)。从 $\Lambda^2$ 换回 $\Lambda$ 有
$$
 \boxed{\qquad
    (\Lambda,W)_*(a^2d\tau)=f_X^2\,d\lambda\,dw,\qquad
      \|f_X\|_{H^s(\mathbb R^2)}\le C_s,\quad 0\le s<2/3 .
 \qquad}                                                            \tag{12}
$$
取 $1/2<s<2/3$，则 $\int\|f_X(\lambda,\cdot)\|_\infty^2 d\lambda\le C_s$。若 $B\subset I\times U$ 为 Borel 集，各截面 $B_\lambda$ 的 $C_0d^2$ 邻域对几乎处处 $\lambda$ 长度至多 $\tau_0$，按该稿平台的运送估计
$$
   \tau\{\Lambda\in I,\ \exists t\in B_\Lambda:
                W_2(\widehat\mu,\rho_t)<d\}\le C\tau_0,\quad
        0<d\le d_0 .                                                \tag{13}
$$
这里 $\widehat\mu$ 为各谱点的居中位置概率按 $\Lambda$ 归一，$\rho_t$ 为均值零、方差一、正点权为 $t$ 的两点概率。确实所测事件上 $a=1$ 且 $|W-t|\le C_0 d^2$，故逐截面积分即得 (13)。尤其 $t=t(\Lambda)$ 可取任意 Borel 函数，右侧为 $C d^2$。这一估计对填满权重区间的整管未给出衰减，未取 $r=1/3$ 端点，也未得完整 C。
