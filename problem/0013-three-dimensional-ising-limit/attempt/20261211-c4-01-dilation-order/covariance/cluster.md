# 顶端成簇时磁标承载的跨块方向

ising-01 · Lacia。候选。接[跨块矩 (1)–(4)][cross]、[双窗单标 (1)–(4)][marker]、t13s [偶融合 (1)][fusion]及[远荷 (2)–(3)][charge]。本稿将矩阵中按模平方相加的耦合，落实到两枚磁标向量之间。误差按簇内宽度与簇外的磁谱尾计价，不要求簇内的根数有上盖，也不要求簇与余根有实际谱隙。未覆盖所有磁谱尾。

## 记号

在任一实际磁切线及其正倍数上取[跨块稿][cross]的两枚正窗 $h,k$ 和中心距 $L$，采用同样的空间方向条件。两窗各自归一至 $F(h)=F(k)=1$。记
$$
    g=g(L),\qquad q_L=g^2,\qquad a=|h|,\quad b=|k|,\qquad
    P_i(h)=[t^{2i+1}]J(th)=\int x^i\,d\pi_h(x).
$$
$\pi_h$ 支在 $[0,1]$，变量是倒根的平方。取远端磁荷作单标，使用[双窗单标稿][marker]中的同一份自伴矩阵与向量
$$
          T=\begin{pmatrix}D&Q\\ Q^*&E\end{pmatrix},
               \qquad b_*=\binom{b_h}{b_k}.
$$
其中 $\|b_h\|^2=a,\ \|b_k\|^2=b$。单标稿原先给光滑窗。对固定非负有界紧支体窗，取正磨光，按该稿的紧性证明连同向量取极限即可，所用谱平方尾由方差收敛与[有界密度的无高斯项][simple]保证。$b_h$ 对 $D$ 的谱测度关于零对称，推到平方变量恰为 $\pi_h$。这是因为 $J(th)=t b_h^*(I-tD)^{-1}b_h$ 为奇函数，全部奇阶矩为零，紧支测度由矩决定。第二窗同理。

对 $0\le d_h,d_k\le1/2$，取
$$
     I_h=[(1-d_h)^2,1],\quad A=\pi_h(I_h),\quad u=A/a,\qquad
     I_k=[(1-d_k)^2,1],\quad B=\pi_k(I_k),\quad v=B/b.
$$
设 $u,v>0$。记 $P_h^\pm$ 为 $\pm D$ 在 $[1-d_h,1]$ 上的谱投影，$P_k^\pm$ 类似。四枚单位向量为
$$
       z_h^\pm=P_h^\pm b_h/\sqrt{A/2},\qquad
       z_k^\pm=P_k^\pm b_k/\sqrt{B/2}.
$$
对整数 $m,n\ge1$ 令
$$
 \begin{aligned}
      &R_*=\max\{(2m+2)^{16}r_h,(2n+2)^{16}r_k\},\\
      &\epsilon=[(2m+2)(2n+2)]^3(R_*/L)^\gamma\\
      &\hspace{15mm}+(2m+2)^{6+16\gamma}(r_h/L)^\gamma
                          +(2n+2)^{6+16\gamma}(r_k/L)^\gamma .
 \end{aligned}
$$
取 $0<\gamma\le1/2$ 同时不大于[跨块稿][cross]和[偶融合][fusion]中的正幂。设 $L\ge C R_*$ 且 $\epsilon\le1$。定义
$$
 \begin{aligned}
       T_i^h&=\frac1a\int_{[0,1]\setminus I_h} x^i\,d\pi_h(x),\\
       W_h^2&=\frac1a\int_{[0,1]} x^{2m+1}(1-x^m)^2\,d\pi_h(x),\\
       \eta_h&=\epsilon+m d_h+
           \frac1m\sum_{i=0}^{4m}\sqrt{T_i^h}
           +\frac{W_h}{m g a}.
 \end{aligned}                                                       \tag{1}
$$
$\eta_k$ 换为 $n,d_k,b,I_k$。两阶可独立选择。可用 $W_h\le 2m d_h+\sqrt{T_{2m+1}^h}$，但 (1) 对簇外紧贴端点的根可以更强。若有真正的外隙，即簇外磁谱支在 $[0,(1-\sigma_h)^2]$，$0<\sigma_h\le1$，则
$$
       \eta_h\lesssim\epsilon+m d_h+(m\sigma_h)^{-1}
                +d_h/(g a)+ e^{-2m\sigma_h}/(m g a) .
$$
真正使用的是 (1)，所以任意靠近簇的额外根只付其实际磁权。

## 结论

写
$$
            \mathcal R=\frac{\eta_h}{u^2 v}
                                    +\frac{\eta_k}{u v^2}.
$$
当 $\mathcal R$ 小于充分小的固定常数，对任意两个符号 $\sigma,\tau\in\{+,-\}$ 有
$$
 \boxed{\begin{aligned}
    \frac{q_L AB}{4}\big(1-O(\mathcal R)\big)
       &\le |\langle z_h^\sigma,Q z_k^\tau\rangle|^2
        \le\|P_h^\sigma Q P_k^\tau\|_{\rm op}^2\\
       &\le\|P_h^\sigma Q P_k^\tau\|_{\rm HS}^2
          \le\frac{q_L AB}{4}\big(1+O(\mathcal R)\big).
 \end{aligned}}                                                       \tag{2}
$$
特别地，在每对符号块中，扣掉所示一对单位向量的矩阵元后，剩余 Hilbert–Schmidt 范数的平方为 $O(\mathcal R q_L AB)$。不主张矩阵元的相位共用同一选取。

若 $0<s,t\le1$ 且 $F(sh+t k_L)<1$，由正端两向量上的 $2\times2$ 压缩必有
$$
 \boxed{\quad
     (1-s+s d_h)(1-t+t d_k)
        \ \ge\ (1-C\mathcal R)\,\frac{st}{4}q_L AB .
 \quad}                                                             \tag{3}
$$
确实把 $T$ 左右同乘 $\operatorname{diag}(\sqrt s,\sqrt t)$ 得新窗的矩阵。正端向量对两对角块的读数分别不低于 $s(1-d_h)$、$t(1-d_k)$，新矩阵从恒等算子中减去后为正定。若把对角块读数算到底，(3) 的两个 $d$ 还可换成各簇的平均距离 $\bar d_h=A^{-1}\int_{I_h}(1-\sqrt x)\,d\pi_h(x)$ 和 $\bar d_k$。另有直接的合窗首根下盖
$$
        F(h+k_L)\ge 1-\tfrac12(d_h+d_k)
                              +(1-C\mathcal R)\,\frac g2\sqrt{AB}.
                                                                    \tag{4}
$$
在两方向上取等模坐标并调相使交叉项为正即可。

## 读出一侧的磁标

以下先用 $h$ 侧，写 $k$ 方向时已包括平移。令
$$
                 c_p=[t^{2p+2}]\,D_{k_L}J(th).
$$
对 $p=m,2m$ 有
$$
          c_p=q_L b\left(\sum_{i=0}^{p}P_i(h)P_{p-i}(h)
                               +O(m a^2\epsilon)\right).
                                                                    \tag{5}
$$
从[跨块稿 (3)–(4)][cross]的原格系数开始。取 $h$ 的壳半径 $2R_h$，$R_h\asymp(2m+2)^{16}r_h$。该稿的 $O_i,B_i$ 是给壳后归一消息的奇偶系数。由配分商求导，
$$
     c_p=\ell(B_p\,\sigma(k_L))+
               \sum_{i=0}^{p}P_i(h) E[O_{p-i}\,\sigma(k_L)] .
$$
这是先在更远站配对再给壳。沿 $k_L$ 对分母求导的贡献为 $J(th)q_{k_L}(th)$，这里 $q_{k_L}=-D_{k_L}\log M$。和式中的二点由[跨块稿 (3)][cross]取第二窗一次项，得各自的主项和相对 $O(\epsilon)$ 误差。

为估首项，将 $B_p$ 投至半径 $L/8$ 的壳，由[偶融合 (1)][fusion]和[跨块稿 (4)][cross]，上确界至多
$$
         C(2m+2)^7(R_h/L)^\gamma q_L a P_p(h).
$$
把 $\sigma(k_L)$ 投至自己半径 $L/8$ 的壳，上确界至多 $C g b$。在读远荷前两次投影可同时进行，两内区由壳分隔且远站在外部。共同宿主的[远荷上盖][charge]付 $C/g$，故首项的绝对值至多 $C(2m+2)^7(R_h/L)^\gamma q_L a^2 b$。这由 $C m\epsilon q_L a^2 b$ 控制，正是 $\epsilon$ 中第二项的用途。将 $P_p(h)$ 上盖为 $a$ 可在传至切线后做。若在格上先做，则对每个固定试验的这有限张表，首根倒数趋于一，充分晚可用 $P_p(h)\le2a$。按[跨块稿][cross]相同的格胞和远荷传递，即得 (5)。

## 比较两阶

由平方磁谱的定义，对 $0\le i\le 4m$，
$$
        |P_i(h)-A|\le a(2i d_h+T_i^h).
$$
因此 (5) 的两阶之差满足
$$
            c_{2m}-c_m=m q_L b\big(A^2+O(a^2\eta_h)\big).
                                                                    \tag{6}
$$
确实每个和式用 $(p+1)A^2$ 替代，误差至多 $C a^2(m^2 d_h+\sum_{i\le2m}T_i^h)$。所有 $T_i^h\le1$。

按[单标矩阵 (4)][marker]，
$$
       D_{k_L}J(th)=\|b_k+tQ^*(I-tD)^{-1}b_h\|^2 .
$$
定义 $Y_j=Q^*D^j b_h$ 和 $U_\pm=Q^*P_h^\pm b_h$。实 Taylor 系数于是为
$$
           c_p=2\Re\langle b_k,Y_{2p+1}\rangle
                            +\sum_{j=0}^{2p}\langle Y_j,Y_{2p-j}\rangle.
                                                                    \tag{7}
$$
由 $\|Q\|_{\rm op}\le\|Q\|_{\rm HS}\lesssim g\sqrt{ab}$ 及磁标的谱分解，有
$$
       \|Y_j\|\le C g a\sqrt b,\qquad
       \|Y_j-U_+-(-1)^jU_-\|
                   \le C g a\sqrt b\,(j d_h+\sqrt{T_j^h}).
$$
簇内用 $1-x^j\le j(1-x)$ 于 $x\in[0,1]$，簇外直接取向量二次范数。又有 $\|(D^{4m+1}-D^{2m+1})b_h\|=\sqrt a\,W_h$，故 (7) 的第一项在两阶相减后至多
$$
           C g a b\,W_h
                   \le C m q_L a^2 b\,\eta_h ,
$$
这里两次都用奇幂，$U_+-U_-$ 正好消掉。若不先相减，该项只有一次 $g$，在大距离会盖住目标项。

对 (7) 的和式把 $Y_j$ 换成 $U_++(-1)^jU_-$，两阶各自的误差均至多
$$
         C q_L a^2 b\left(m^2d_h+\sum_{j=0}^{4m}\sqrt{T_j^h}\right)
                         \le C m q_L a^2 b\,\eta_h .
$$
替换后和式恰为
$$
    (2p+1)(\|U_+\|^2+\|U_-\|^2)+2\Re\langle U_+,U_-\rangle .
$$
比较 $p=2m,m$ 再对照 (6)，得到
$$
 \boxed{\quad
         \|U_+\|^2+\|U_-\|^2
                    =\frac{q_L b A^2}{2}+O(q_L a^2 b\,\eta_h).
 \quad}                                                             \tag{8}
$$
这一式仍然没有用到第二胞的簇。

## 不要求外隙的投影

置
$$
    X_h^\sigma=\tfrac12(I+\sigma D)D^{2m},\qquad
    X_k^\tau=\tfrac12(I+\tau E)E^{2n},
            \qquad \sigma,\tau\in\{-1,1\}.
$$
均为正压缩。令 $Z_h^\sigma$ 是单位向量 $z_h^\sigma$ 上的正交投影，$Z_k^\tau$ 同理。因 $T_i^h$ 非增且至多一，有 $T_m^h\le m^{-1}\sum_{i=0}^{m-1}\sqrt{T_i^h}$，故 $|P_m(h)-A|\le C a\eta_h$。对第二胞也成立。由[跨块矩 (1)–(2)][cross]，
$$
 \begin{aligned}
    \|(X_h^\sigma)^{1/2} Q\|_{\rm HS}^2
                  &=q_L A b/2+O(q_L ab\eta_h),\\
    \|(X_h^\sigma)^{1/2}Q(X_k^\tau)^{1/2}\|_{\rm HS}^2
                  &=q_L AB/4+O(q_L ab(\eta_h+\eta_k)).
 \end{aligned}                                                       \tag{9}
$$
符号矩中的 $\xi_h,\xi_k$ 至多一。第一行将第二胞的幂次取零。$X_h^\sigma$ 在所取符号的实际簇上至少 $(1-Cm d_h)I$，从而
$$
      \|(X_h^\sigma)^{1/2}z_h^\sigma-z_h^\sigma\|\le C m d_h .
$$
当 $\mathcal R$ 足够小时，$X_h^\sigma\ge(1-Cm d_h)P_h^\sigma$ 也可用于估计投影。在第二胞同理。

把 (9) 第一行对两个符号相加。另一方面由 (8)，
$$
     \sum_{\sigma}\|Z_h^\sigma Q\|_{\rm HS}^2
            =\frac2A\big(\|U_+\|^2+\|U_-\|^2\big)
            =q_L A b+O(q_L ab\,\eta_h/u).
$$
若把其中的 $Z_h^\sigma Q$ 改成 $Z_h^\sigma(X_h^\sigma)^{1/2} Q$，每项平方变化至多 $C m d_h\|Q\|_{\rm HS}^2$。因正交投影的亏量逐项非负，故各符号分别满足
$$
   \|(I-Z_h^\sigma)(X_h^\sigma)^{1/2} Q\|_{\rm HS}^2
                             \le C q_L ab\,\eta_h/u.
                                                                    \tag{10}
$$
交换两窗得到另一侧的 $\eta_k/v$ 版本。这一步允许簇外有很多几乎同样大的特征值，(10) 同时约束了它们所能承载的耦合。

在 (9) 第二行的矩阵左乘 $Z_h^\sigma$、右乘 $Z_k^\tau$，由 (10) 及两 $X$ 为压缩，损失的平方至多 $C q_L ab(\eta_h/u+\eta_k/v)$。在留下的单个矩阵元上撤掉两份 $X^{1/2}$，其平方改变至多 $C q_L ab(m d_h+n d_k)$。这给 (2) 的左侧。右侧直接在 (9) 第二行用两份 $X$ 对实际投影的下盖。中间两项的大小关系来自单位向量和范数定义。由此证完 (2)。

## 两枚单胞的首根检验

记
$$
      J_h^{\rm top}(s)=s\int_{I_h}\frac{d\pi_h(x)}{1-s^2x},
             \qquad J_k^{\rm top}(t)=t\int_{I_k}\frac{d\pi_k(x)}{1-t^2x}.
$$
由 (3) 和 $J_h^{\rm top}(s)\le s A/(1-s^2)$，$J_k^{\rm top}$ 同理，当 $s,t<1$ 且合窗在首根前时，
$$
   q_L J_h^{\rm top}(s)J_k^{\rm top}(t)
       \le \frac{4(1+O(\mathcal R))}{(1+s)(1+t)}
              \left(1+\frac{s d_h}{1-s}\right)
              \left(1+\frac{t d_k}{1-t}\right).
                                                                    \tag{11}
$$
若 $\mathcal R\to0$，$s,t\uparrow1$，两宽度分别为 $o(1-s),o(1-t)$，上盖为 $1+o(1)$。若仅有两宽度与对应余量之比有界，仍有常数上盖。特别在两份顶簇各占其终点磁荷固定正比例时，已给出[强分枝稿 (1)][target]所需的排斥，所需常数允许依赖这些固定比例和宽度比。

例如，$u,v$ 有共同正下盖，$m,n\to\infty$，$\epsilon\to0$，两宽度分别为 $o(g a),o(g b)$。若两侧余谱的间隙分别为 $\sigma_h,\sigma_k$，且
$$
   m\sigma_h-\log\frac1{m g a}\to+\infty,\qquad
   n\sigma_k-\log\frac1{n g b}\to+\infty ,
$$
则 (1) 给 $\mathcal R\to0$。这里 $g a\lesssim\sqrt{r_h/L}$，故 $m g a\to0$，第二胞同理。这一例的真实间隙可以直接换成 (1) 的磁谱尾条件。单根取 $d_h=d_k=0$。若实际首根比次根仅早极少，仍可把共同参与的若干根一起当作簇。首根检验只需这两份设定的簇，不用逐根读数。

## 在簇内重新选权

可以在不改变 $m,n$ 的情况下，进一步检验远窄于 $d_h,d_k$ 的谱距。保持合窗在首根前及 (2) 的假设，令 $0<s,t<1$。在 $I_h$ 上写 $d\nu_h=d\pi_h/A$，在 $I_k$ 上用 $d\nu_k=d\pi_k/B$。任选上盖 $l_h,l_k>0$，允许为无穷。置
$$
   p_h(x)=\min\{l_h,(1-s\sqrt x)^{-1}\},\qquad
   M_h=\int p_h\,d\nu_h,\qquad
   C_h=\frac{\int p_h^2\,d\nu_h}{M_h^2} ,
$$
第二胞换成 $t$。有
$$
 \boxed{\quad
       \frac{g\sqrt{stAB M_h M_k}}2
              \big(1-C\sqrt{\mathcal R C_h C_k}\big)_+
                               \le 1 .
 \quad}                                                             \tag{12}
$$
特别地对任意有限上盖，
$$
 \boxed{\qquad
       \sqrt{M_h M_k}\le \frac{2}{g\sqrt{stAB}}
                                   +C\sqrt{\mathcal R\,l_h l_k}.
 \qquad}                                                            \tag{13}
$$
两式允许在任意可测子簇上把对应谱函数改成零，只需所余均值为正。此时仍以整簇概率计价，不另改 $\mathcal R$。

证明。记 $P_h^+ Q P_k^+=c z_h^+(z_k^+)^*+B_0$。由 (2)，
$$
      |c|\ge(1-C\mathcal R)g\sqrt{AB}/2,\qquad
      \|B_0\|_{\rm op}\le C\sqrt{\mathcal R}\,g\sqrt{AB}.
$$
取 $\zeta_h=p_h(D^2) z_h^+$，在簇外把函数补零。则
$$
      \langle z_h^+,\zeta_h\rangle=M_h,\quad
      \|\zeta_h\|=M_h\sqrt{C_h},\qquad
      \langle\zeta_h,(I-sD)\zeta_h\rangle\le M_h ,
$$
末式因 $(1-s\sqrt x)p_h(x)^2\le p_h(x)$。在另一侧同取 $\zeta_k$。正定块矩阵给 $\sqrt{st}|\langle\zeta_h,Q\zeta_k\rangle|\le\sqrt{M_hM_k}$，把矩阵元由主项减误差下盖，且 $C_h,C_k\ge1$，得 (12)。有限上盖时 $C_h\le l_h/M_h$ 和 $C_k\le l_k/M_k$，故得 (13)，即使括号非正也成立。

### 不截断时

取 $l_h=l_k=\infty$，两边均保留整簇。若 $\mathcal R C_h C_k\to0$，则 $q_L st AB M_h M_k\le4+o(1)$。由
$$
    J_h^{\rm top}(s)
       =\tfrac12 sA\left(M_h+\int\frac{d\nu_h(x)}{1+s\sqrt x}\right)
$$
得到 $q_L J_h^{\rm top}(s)J_k^{\rm top}(t)\le4+o(1)$。当 $M_h,M_k\to\infty$ 时右侧改进为 $1+o(1)$。这里允许簇宽远大于终点首根余量。

### 继续截断时

若选 $l_h l_k\le C_0/(\mathcal R q_L st AB)$，则两份截断后的正端磁荷 $sA M_h/2,tB M_k/2$ 的乘积乘 $q_L$ 有共同上盖。特别地，在两边分别取正端谱距 $1-s\sqrt x\le1/l_h$、$1-t\sqrt x\le1/l_k$ 的子簇，(13) 给
$$
     \nu_h\{1-s\sqrt x\le1/l_h\}\,
     \nu_k\{1-t\sqrt x\le1/l_k\}
       \ \le\ C\left(\mathcal R+\frac1{q_L st AB\,l_h l_k}\right).
                                                                    \tag{14}
$$
(14) 本身不限制有限的 $l_h,l_k$。它控制的是两边同时堆入极窄谱距的磁权比例，无根数损失。

## 整个较宽端带至多一枚根显著上移

在 (2) 的假设下，仍取 $F(h)=F(k)=1$，无需合窗在首根前。令
$$
    \Pi_h=\mathbf1_{[1-1/(2m),1]}(D),\quad
    \Pi_k=\mathbf1_{[1-1/(2n),1]}(E),\qquad
    \omega=g\sqrt{AB}.
$$
$\mathcal R$ 充分小时，这两份投影分别包含所选 $P_h^+,P_k^+$。即使该较宽端带中除了所选簇还有任意多枚根，也有
$$
 \boxed{\begin{aligned}
       \|\Pi_h Q\Pi_k-c z_h^+(z_k^+)^*\|_{\rm HS}
                          &\le C\omega\sqrt{\mathcal R},\\
       1+\frac\omega2(1-C\mathcal R)
              -\frac{\bar d_h+\bar d_k}2
                     \ \le\ F(h+k_L)
                          &\le 1+\frac\omega2(1+C\sqrt{\mathcal R}),\\
           \lambda_2(h+k_L)&\le 1+C\omega\sqrt{\mathcal R}.
 \end{aligned}}                                                     \tag{15}
$$
$c$ 是 (12) 证明中的同一矩阵元。误差常数不含两簇的秩，也不含较宽端带的秩。

先证第一式。以 $X=X_h^+$、$Z=Z_h^+$、$\Pi=\Pi_h$ 记第一侧的压缩与投影。$\Pi$ 上 $X\ge c_0 I$，其中 $c_0>0$ 为绝对常数，因 $(1-1/(2m))^{2m}\ge1/4$。置 $Y=X^{-1/2}\Pi$，在 $\Pi$ 外补零。则 $\|Y\|\le C$，且 $\|(Y-I)z_h^+\|\le C m d_h$。由
$$
      (\Pi-Z)Q=(\Pi-Z)Y(I-Z) X^{1/2}Q+
                          (\Pi-Z)(Y-I)Z X^{1/2}Q
$$
及 (10)，得
$$
         \|(\Pi_h-Z_h^+)Q\|_{\rm HS}^2
                            \le C q_L ab\,\eta_h/u .
$$
另一侧同理。分别去掉两正交补即得第一式。

为控制其余实际排名，写 $N=\max(m,n)$，令 $P=\Pi_h\oplus\Pi_k$。在 $I-P$ 上两对角块的上盖均为 $1-1/(2N)$。又有
$$
   \|Q\|_{\rm op}^2\lesssim q_L ab
           \lesssim \frac{\sqrt{r_h r_k}}L
           \lesssim (mn)^{-8}R_*/L ,
$$
故 $L/R_*$ 的固定下限足够大时 $\|Q\|_{\rm op}\le1/(4N)$。$T$ 在 $I-P$ 的压缩上界为 $1-1/(4N)$，而跨越 $P,I-P$ 的算子范数至多 $\|Q\|_{\rm op}$，因对角块保持这两个空间。对交叉项作平方配平，在二次型意义下有
$$
     T\ \le\ \big(PTP+C N q_L ab\,I_P\big)\big|_P
                      \ \oplus\ (1-1/(8N))I_{I-P}.
$$
这里 $I_P,I_{I-P}$ 分别表示相应子空间上的单位算子。在 $P$ 上以单位算子上盖两对角块，再按 (15) 首行换掉跨块。余下的自伴非对角扰动至多一枚正特征值，恰为 $|c|$，另有一枚负特征值 $-|c|$。配平的代价满足
$$
       \frac{N q_L ab}{\omega}
             =\frac{N g\sqrt{ab}}{\sqrt{uv}}
             \lesssim\sqrt{\epsilon/(uv)}
             \le\sqrt{\mathcal R}.
$$
由极小极大式和 (2) 得两条上盖。下盖直接在 (4) 用实际平均距离。

例如 $a/b$ 在固定正紧区间且 $\mathcal R\to0$ 时，(15) 给
$$
     F(h+k_L)=1+(1+o(1))\,g\sqrt{AB}/2,\qquad
     \lambda_2(h+k_L)\le1+o(g\sqrt{AB}).
$$
确实在 $I_h$ 内 $m d_h$ 小，$x^{2m+1}(1-x^m)^2\gtrsim m^2(1-\sqrt x)^2$，故由 (1) 和 Cauchy–Schwarz，
$$
       \bar d_h\lesssim W_h/(m\sqrt u)
                         \le g a\,\eta_h/\sqrt u .
$$
除以 $\omega$ 后至多 $C\sqrt{a/b}\,\eta_h/(u\sqrt v)$。另一侧同理。这个例子可将 $a/b$ 可比改为两份实际平均距离均为 $o(\omega)$。

## 以磁权给出的宽度，允许两侧占比趋零

本节改用 04 端[磁权选距 (1)–(6)][mark]的独立 $K,2K$ 论证，只需其所用的[单标矩阵][marker]及[分离双盒][join]。这里不需本稿的多项式阶数、$\epsilon,\eta_h,\eta_k,\mathcal R$ 等假设。仍保留 $F(h)=F(k)=1$。按 04 端范围先用光滑窗、第一轴距离，记 $r=\max(r_h,r_k)$、$\alpha=gA,\ \beta=gB$，这两个字母在本节只表示磁权给出的宽度。假设 $r/L\to0$，且
$$
 \begin{aligned}
     \frac{d_h}{\alpha}
         +\frac1A\int_{I_h^c}\frac{\alpha}{\alpha+1-\sqrt x}\,
                              d\pi_h(x)&\to0,\\
     \frac{d_k}{\beta}
         +\frac1B\int_{I_k^c}\frac{\beta}{\beta+1-\sqrt x}\,
                              d\pi_k(x)&\to0.
 \end{aligned}                                                       \tag{16}
$$
这里 $\alpha,\beta\to0$，无需 $\alpha/\beta$ 可比，亦无需正簇磁权占比 $u,v$ 有正下盖。

### 两个独立的正参数

对任意固定 $p,q>0$ 令
$$
 \begin{aligned}
   t_p&=(1+p\alpha)^{-1},\qquad s_q=(1+q\beta)^{-1},\\
   U_p&=((1+p\alpha)I-D)^{-1},\qquad
   V_q=((1+q\beta)I-E)^{-1},\\
   S_{p,q}&=U_p^{1/2} Q V_q^{1/2},\qquad
   x_p=\sqrt g\,U_p^{1/2}b_h,\qquad y_q=\sqrt g\,V_q^{1/2}b_k.
 \end{aligned}
$$
以下极限在 $p,q$ 的任意正紧矩形上一致。记 $z_h=z_h^+,z_k=z_k^+$。有
$$
 \boxed{\begin{aligned}
      &\left\|S_{p,q}
            -\langle z_h,S_{p,q}z_k\rangle z_h z_k^*\right\|_{\rm HS}
                                  \longrightarrow0,\\
      &|\langle z_h,S_{p,q}z_k\rangle|
             \longrightarrow\frac1{2\sqrt{pq}},\qquad
        \Re\langle z_h,S_{p,q}z_k\rangle\longrightarrow0 .
 \end{aligned}}                                                       \tag{17}
$$
矩阵元按 $\langle z_h,S z_k\rangle=z_h^* S z_k$ 取。特别地，按同一序列恢复原矩阵后，(2) 在正正块成立，相对误差改成 $o(1)$，见 04 端 (2)。因此本稿 (12)–(14) 在正端也可用，将 $\mathcal R$ 换成一份与试验 $s,t$ 无关的 $o(1)$。可取该项为正正块矩阵元的相对平方误差绝对值加上剩余 Hilbert–Schmidt 范数平方除以 $q_L AB$。

核对 (17)。以下 $O$ 对充分大的固定 $K$ 共同，$o(1)$ 先固定 $K$ 再沿列取。按 04 端 (4)–(5)，$x_K=z_h/\sqrt{2K}+o(1)$，$y_K=z_k/\sqrt{2K}+o(1)$，$\|S_{K,K}\|_{\rm HS}^2=1/(4K^2)+O(K^{-2-\gamma})+o(1)$。记 $S=S_{K,K}$，$A_K$ 为两胞磁荷增量乘 $g$，$B_K=\|S^*x_K\|^2+\|S y_K\|^2$。单标逆矩阵超过二次的尾至多
$$
      \frac{\|S\|_{\rm op}^3}{1-\|S\|_{\rm op}}
                       (\|x_K\|^2+\|y_K\|^2)=O(K^{-4})+o(1).
$$
因此 04 端的 (6) 同时给
$$
 \begin{aligned}
      A_K&=2\Re\langle x_K,S y_K\rangle+B_K+O(K^{-4})+o(1),\\
      B_K&\le 1/(4K^3)+O(K^{-3-\gamma})+o(1).
 \end{aligned}
$$
由 $K$ 到 $2K$，两侧相应的平方根比都在 $[1/\sqrt2,1]$，平方作用在输入 $x_K,y_K$ 上各等于原向量的一半加 $o(1)$。所以一次项变为四分之一加 $o(1)$，且 $B_{2K}\ge B_K/8-o(1)$。由于双盒公式给 $A_K-4A_{2K}=1/(8K^3)+O(K^{-3-\gamma})+o(1)$，得到 $B_K=1/(4K^3)+O(K^{-3-\gamma})+o(1)$。这里可减小 $\gamma$ 到至多一。由两侧亏量及一次项的实部得
$$
   S_{K,K}=c_K z_h z_k^*+E_K,\quad
   \|E_K\|_{\rm HS}=O(K^{-1-\gamma/2})+o(1),\quad
   K|c_K|=\tfrac12+O(K^{-\gamma})+o(1),\quad
   K\Re c_K=O(K^{-1-\gamma})+o(1).
$$
这里 $c_K=\langle z_h,S_{K,K}z_k\rangle$。最后一步用 $2\Re\langle x_K,S y_K\rangle=K^{-1}\Re c_K+o(1)$。

由 $K$ 换到 $p,q$，左右乘的算子分别为 $(U_p U_K^{-1})^{1/2}$ 与 $(V_q V_K^{-1})^{1/2}$，范数各至多 $\sqrt{K/p},\sqrt{K/q}$，只需 $K$ 大于参数上盖。在 $z_h,z_k$ 上这两算子分别与上述标量之差趋零，因 (16) 中的宽度条件。故
$$
       S_{p,q}=\frac{K c_K}{\sqrt{pq}}z_h z_k^*
                        +O_{\rm HS}(K^{-\gamma/2})+o_{\rm HS}(1),
$$
误差常数还允许依赖正紧矩形。先取沿列上下极限，再令 $K\to\infty$ 即得 (17)，没有把 $K$ 与原列极限交换。

### 正端曲线两侧的精确计数

由 (17)，沿上述列，
$$
 \boxed{\begin{aligned}
     \frac{M(t_p h+s_q k_L)}{M(t_p h)M(s_q k)}
            &\longrightarrow 1-\frac1{4pq},\\
     g J(t_p h+s_q k_L)
            &\longrightarrow\frac{1/(2p)+1/(2q)}{1-1/(4pq)}
                                        \qquad(4pq\ne1).
 \end{aligned}}                                                      \tag{18}
$$
第二式在避开 $4pq=1$ 的紧集一致，越根后读磁荷商的解析值。在 $4pq>1$ 的紧集，合窗最终均在首根前。在 $4pq<1$ 的紧集，合窗最终恰有一枚正倒根严格大于一。即使在相交曲线附近的正紧矩形，也至多一枚正倒根达到或超过一。

确实，配分比由 Schur 补给出 $\det(I-S_{p,q}S_{p,q}^*)$，(17) 保证迹范数意义下的秩一逼近。合窗倒根与一的比较由
$$
                \begin{pmatrix} I&-S_{p,q}\\-S_{p,q}^*&I\end{pmatrix}
$$
的惯性给出，亦即与一比较奇异值，第二枚奇异值一致趋零。用 (16) 得 $x_p=z_h/\sqrt{2p}+o(1)$、$y_q=z_k/\sqrt{2q}+o(1)$，代入该矩阵的逆二次型，混合实部由 (17) 消去，得到 (18) 第二式。

### 对任意终点的磁荷上盖

在 (16) 下，任取随列变化的 $0<t,s<1$ 使 $F(th+s k_L)<1$，则
$$
 \boxed{\begin{aligned}
     &\limsup g\min\{J(th),J(sk)\}\le1,\\
     &\liminf g\min\{J(th),J(sk)\}>0
             \quad\Longrightarrow\quad
                    \limsup g^2 J(th)J(sk)\le1 .
 \end{aligned}}                                                      \tag{18a}
$$
确实在任一子列上再取 $g J(th),gJ(sk)$ 的扩展非负极限 $x,y$。若 $x,y>0$ 且 $xy>1$，可取固定 $p,q>0$ 使 $4pq<1$ 及 $1/(2p)<x$、$1/(2q)<y$。由 (16) 的单胞分式，$gJ(t_p h)\to1/(2p)$，第二胞同理。磁荷单调迫使充分晚时 $t>t_p,\ s>s_q$，与 (18) 的越根判别矛盾。此论证允许一份或两份极限无穷。故 (18a) 不另要求终点磁荷集中在所选簇内，也不要求两侧宽度可比。

若再有 $\alpha/\beta$ 在固定正紧区间，则有
$$
 \boxed{\quad
       F(h+k_L)=1+\tfrac12\sqrt{\alpha\beta}\,(1+o(1)),\qquad
       \lambda_2(h+k_L)\le1+o(\sqrt{\alpha\beta}) .
 \quad}                                                             \tag{19}
$$
确实取任意固定 $c>0$，令 $p=c\sqrt{\beta/\alpha}$、$q=c\sqrt{\alpha/\beta}$，两参数留在正紧集且 $t_p=s_q=(1+c\sqrt{\alpha\beta})^{-1}$。以 $c$ 在 $1/2$ 两边夹第一枚，再令 $c\downarrow0$ 夹第二枚。若两宽度不可比，取 $p=q=c$ 后按各排名单调性仍有 $\lambda_2(h+k_L)\le1+o(\max(\alpha,\beta))$。确实共同除以 $1+c\max(\alpha,\beta)$ 后两窗都不超过所试双窗。此处不能直接以趋零或趋无穷的 $p,q$ 代入 (17)–(18)。

本稿没有从单纯的 $J(th),J(sk)$ 很大推出 (1) 的小量或 (16)。特别是当磁荷由许多相差很大的谱距逐层积累、在任一允许的簇内均只占极小比例，或主要由极少磁权在比 (13) 有效范围更窄的谱距产生时，以上各式不排除两边同时发散。

[mark]: ../../20261211-scale-information/gap/mark.md
[join]: ../rank/join.md

[cross]: cross.md
[marker]: ../polar/marker.md
[fusion]: ../../20261211-tangent-uniqueness/fk/fusion.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[simple]: ../terminal/measure.md
[target]: ../terminal/repulsion.md
