# 任意薄的外层与两项展开

本页核验[外层恢复](tail.md)中截断半径变化的部分，并将它加强到任意外层增量，包括单个格层。沿用该稿输入，另用 t13v [有序边界的相对投影 (1)–(2)](../../20261211-ising-kac-fold/extremal/order.md)。不采用任何热指数数值。下文 $s$ 表基准外域的半径。记
$$
       p_X(D,s)=\frac{d_s[m_X(D\cup E_s)-M_X(s)]}{\rho_X(ds)},
                         \qquad \rho_X=-dM_X .
$$
按[正传输 (1)](transfer.md)取 $0\le p_X\le1$。对于 $0<s_1<s_2$、$M_X(s_1)>M_X(s_2)$，用 $p_X(D;[s_1,s_2])$ 表该区间以 $\rho_X$ 加权的平均。以下差商在分母为零的区间可按两边同时乘分母解释。

## 相对于基准外域磁化下降量

取一份非空有限正钉图样 $A$，仍是有限枚闭立方之并，距根有正距。对 $s_2>s_1\gg_A1$，有
$$
        p_X(A;[s_1,s_2])=f_X(A)+O_A(s_1^{-\delta}) .
 \tag{1}
$$
其中 $f_X(A)=1-\lim_{P\to X}b_{P,A}$ 是[外层恢复 (2)](tail.md)的同一量。误差不除以相对层厚。$A$ 若先按正紧区间内的倍率伸缩，常数一致。

以下所有带 $P$ 的量先在原格计算。以 $E_j$ 表外域 $P E_{s_j}$ 正硬钉后的期望，$M_j=E_j\sigma_0$，$\Delta M=M_1-M_2$，对任一 $F$ 写 $\Delta F=E_1 F-E_2 F$。若 $F$ 支于以原点为心半径 $l\le c P s_1$ 的盒内，$c$ 足够小，则
$$
 \begin{aligned}
     |\Delta F-\ell(F)\Delta M|
          &\le C(l/(P s_1))^\delta \frac{E|F|}{g_l}\Delta M,\\
     |\Delta F|
          &\le C(l/(P s_1))^\delta
                    \frac{g_{P s_1}}{g_l^2}E|F|\Delta M
                               \qquad (F\text{ 翻号偶}).
 \end{aligned}
 \tag{2}
$$
首式来自有序边界相对投影。在半径 $P s_1/2$ 的共同界面上用 FKG 耦合两张记录，使第一张逐站不低于第二张。给定记录后，内盒完全相同，逐对采用该相对投影再平均。第二式先减去无场均值。按同稿 (2) 的总变差控制，固定比例小内盒的记录律之差在 TV 下至多 $C\Delta M/g_{P s_1}$。先把中心化偶量投到这个小内盒的边界。由[偶融合 (1)](../../20261211-tangent-uniqueness/fk/fusion.md)，其上确界至多
$$
             C(l/(P s_1))^\delta (g_{P s_1}/g_l)^2 E|F| .
$$
可按模整体翻号的各类图样展开有号偶函数。相乘即得第二式。这一步比只因 $\ell(F)=0$ 而用首式多得 $g_{P s_1}/g_l$。

用 $W$ 表 $P A$ 的归一全正权，$m=E[\sigma_0 W]$，$D_j=E_j W$，$N_j=E_j[(\sigma_0-m)W]$。取 $l\asymp_A P$，如[外层恢复](tail.md)先将原点自旋投到小外壳。由 (2) 和相对混合，
$$
 \begin{aligned}
      N_1-N_2&=[b_{P,A}+O_A(s_1^{-\delta})]\Delta M,
                &D_1-D_2&=O_A(\Delta M/g_P),\\
            D_j&=1+O_A(g_{P s_j}/g_P),
                &0\le N_j/D_j&\le M_j .
 \end{aligned}
$$
末项由 FKG、GHS。求商的差得到
$$
       N_1/D_1-N_2/D_2=[b_{P,A}+O_A(s_1^{-\delta'})]\Delta M.
$$
左端即有内钉时根磁化的下降量。送格距极限给 (1)，也得到 $\rho_X$ 几乎处处同样的点值误差。

## 把内盒移到远处

固定非空有限立方并 $A$，置 $A_n=A+n e_1$，$c_X=\mathcal C_X(A)$ 为单独图样的磁荷。存在 $\eta>0$，对任意 $s_2>s_1\ge C_* n$ 和充分大的 $n$，
$$
 \boxed{\quad
     p_X(A_n;[s_1,s_2])
       =\Big[c_X(M_X(s_1)+M_X(s_2))+c_X^2K_X(n e_1)\Big]
           \Big[1+O_A\big((n/s_1)^\eta+n^{-\eta}\big)\Big] .
       \quad}
 \tag{3}
$$
$K_X$ 是无场二点。误差一致于给定图样的全部实际切线。取薄层即得
$$
      p_X(A_n,s)
        =\big[2c_X M_X(s)+c_X^2K_X(n e_1)\big]
                     \big[1+O_A((n/s)^\eta+n^{-\eta})\big]
                     \quad(\rho_X\text{ 几乎处处},\ s\ge C_* n).
 \tag{4}
$$
若将 $A$ 与 $n$ 同时乘一枚固定正紧区间内的 $r$，两式仍成立。$c_X$ 要换成 $\mathcal C_X(rA)$，核的距离也要换成 $rn$。

### 两次投影与误差

回到原格。为简写设
$$
      d_n=g_{Pn}/g_P,\qquad d_j'=g_{P s_j}/g_P,\qquad
      q=\ell(W),
$$
$W$ 现为 $P A_n$ 的归一全正权，$m=E[\sigma_0 W]$。沿用 $D_j$，但这一节改记 $N_j=E_j[\sigma_0 W]$，不预先中心化。全部计算只需沿 $P\to X$ 的充分后段。由[硬钉磁荷](../../20261211-ising-kac-fold/extremal/capacity.md#硬钉磁荷)与[外层恢复 (6) 后的单腿估计](tail.md#把有限图样整体送远)，
$$
         q\asymp_A 1/g_P,\qquad
         m=qG(0,x)+O_A(g_{Pn}^2 n^{-\delta}/g_P),
             \qquad x=\lfloor Pn\rfloor e_1 .
 \tag{5}
$$
故 $m q\asymp_A d_n^2$。$W$ 的翻号偶部、奇部分别写成 $W_{\rm e},W_{\rm o}$。把它们投到图样周围半径 $Pn/8$ 的界面。由相对混合与偶融合，
$$
   \|\widehat W_{\rm o}\|_\infty\lesssim_A d_n,\qquad
   \|\widehat W_{\rm e}-1\|_\infty\lesssim_A d_n^2 n^{-\delta}.
 \tag{6}
$$
帽子表此条件预测。再把原点自旋投到同样半径的另一张界面，其上确界至多 $C g_{Pn}$。两小盒内部条件独立，故外域读数和磁荷中的乘积都可作此替换。两张界面均在半径 $l\asymp Pn$ 的共同盒内，取 $C_*$ 足够大就可使用 (2)。

先处理分母。对 $\widehat W-1$ 用 (2) 首行，由 (6) 得
$$
          D_1-D_2=[q+O_A((n/s_1)^\delta/g_P)]\Delta M.
 \tag{7}
$$
送 $s_2$ 到无穷，得到 $D_j=1+[q+O_A((n/s_j)^\delta/g_P)]M_j$。这里固定原格的有限图样，在外域退到无穷时回到未钉边界的原态。

分子精确拆为
$$
      \sigma_0 + \sigma_0(W_{\rm e}-1)+\sigma_0 W_{\rm o}.
$$
第二项在两份预测后的一次范数至多为 $C_A g_{Pn} d_n^2 n^{-\delta}$。用 (2) 首行及该盒上的磁荷局部上盖 $C/g_{Pn}$，其差至多为 $C_A d_n^2 n^{-\delta}\Delta M$。第三项是偶量，投影后的一次范数至多 $C_A g_{Pn}d_n$。用 (2) 第二行，得到
$$
       N_1-N_2=\Big[1+O_A\big(d_n^2 n^{-\delta}
                       +d_1'(n/s_1)^\delta\big)\Big]\Delta M.
 \tag{8}
$$
送远另一端还得 $N_j=m+M_j[1+O_A(d_n^2 n^{-\delta}+d_j'(n/s_j)^\delta)]$。

### 求商

对 $\Delta M>0$ 作恒等变形
$$
  1-\frac{N_1/D_1-N_2/D_2}{\Delta M}
      =\frac{D_1-(N_1-N_2)/\Delta M}{D_1}
            +\frac{N_2}{D_1D_2}\frac{D_1-D_2}{\Delta M}.
$$
第一项主部为 $qM_1$，第二项为 $q(m+M_2)$。总绝对误差由 (7)–(8) 至多
$$
          C_A(d_n^2+d_1')\big[n^{-\eta}+(n/s_1)^\eta\big]
$$
其中 $\eta>0$ 可缩小，利用 $d_1'\lesssim n^{-a}$。两项主部之和与 $d_n^2+d_1'$ 可比，故为相对误差。分母为零的区间保留乘回 $\Delta M$ 的式子。按 (5) 以 $qG(0,x)$ 代替 $m$ 后，沿 $P\to X$ 取极限，$q/u_P\to c_X$，$u_P^2G(0,x)\to K_X(n e_1)$。这证明 (3)，再由正测度的区间界给 (4)。

## 能定号和不能定号的方向

以 $L$ 充分大固定，$s_1=Ln$，$s_2=JLn$，$J>1$ 取充分大的固定倍数，滑动幂使 $\rho_X([s_1,s_2])>0$。当 $n\to\infty$ 时，(3) 的第一项远大于第二项，因为 $M_X(Ln)\asymp_L\sqrt{K_X(n e_1)}$。对固定的大 $n$ 再把外域送向无穷，(1) 与[外层恢复 (5)](tail.md)给出的量级则只有 $K_X(n e_1)$。还有 $s<n/2$ 时 $p_X(A_n,s)=0$，并且该区间有正 $\rho_X$ 质量。

所以对这组**固定位置**的远移内盒，$s\mapsto p_X(A_n,s)$ 既没有非减版本也没有非增版本。这是真实切线在上述候选输入下的结论。[协方差判据](transfer.md#结论)的读数将内盒半径与 $s$ 一起变动，因而没有被这个现象排除。
