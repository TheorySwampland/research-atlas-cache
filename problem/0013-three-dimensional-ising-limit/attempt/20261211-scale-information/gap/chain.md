# 正剂量余项的有序壁差

ising-04，Lacia。有限图候选。使用 09 [有序路径与接线鬼点 (3)–(5)][wire] 的拆法，改成在正剂量一处估计往零的 Taylor 余项。关键在于平方剂量显式出现一次后，所需余项只读低一阶系数。另用[双流删图 (2) 与完全单调性][del]、01 [磁化的增键导数 (7)][mag]。

## 权

对在零与一附近解析的实函数定义
$$
      [F]_j=[x^j]F(1-x),\qquad
      R_j F=F(0)-\sum_{k<j}[F]_k \quad(j\ge0).
$$
故 $R_0F=F(0)$，$R_j(sF)=-[F]_{j-1}$ 于 $j\ge1$，其中 $s$ 是自变量。完全单调且零端连续的解析函数满足 $0\le[F]_j\le R_j F$，由 Taylor 余项符号即可。

固定 $1\le d\le n$，$N=n+1$。令 $w_0,\ldots,w_n$ 为非增、正、对数凸的数列，$\lambda=w_1/w_0$。对实值函数或带上确界的读数，记
$$
         \|F\|=\max_{j<d}\frac{\|[F]_j\|_\infty}{w_j},
          \qquad p=N w_0 .
$$
同样可用沿任一固定有序路径的上确界加总变差，或对这些路径取上确界。由 $w_i w_j\le w_0w_{i+j}$ 及 $w_{j-1}\le w_j/\lambda$，
$$
       \|F H\|\le p\|F\|\,\|H\|,\qquad
       \|sF\|\le 2\|F\|/\lambda,\qquad
       |R_d(sF)|\le w_d\|F\|/\lambda .                              \tag{1}
$$
总变差版使用乘积差分。下文 $A\ge1$ 是上盖参数，假设 $p^2 A^2/\lambda$ 小于充分小的绝对常数。记 $\mathcal E=p^2 A^3/\lambda$。

## 壁的鬼点

$D$ 为有限零场铁磁图，$h,b\ge0$。对每个自由诱导子图 $L$ 及 $0\le u\le1$，用一枚自由鬼点 $a$ 以键 $b$ 接到 $L$，施场 $\sqrt s\, u h$ 而鬼点不加场。写
$$
        T_{L,u}(s)=\frac{E_{L+a,\sqrt s\,u h}\sigma_a}{\sqrt s}.
$$
各场在删图取限制。不施场的外部另加任意铁磁图、增键及增加 $b$，$T$ 的新旧差均完全单调。确实对每键求导，等于两点矩对鬼点场的导数再除 $\sqrt s$，按[增键稿 (7)][mag]的双流计算是完全单调函数。补站可先补孤站，后接键。接线极限可先对固定阶有限差分取极限。$T$ 本身亦完全单调，从孤立鬼点开始即可。假定
$$
          R_j T_{D,u}\le A w_j\qquad (0\le u\le1,\ j<d).             \tag{2}
$$
因此对任意 $L$、任意更小的壁强度都可用同一上盖。

给定外壁图样 $\xi$ 使 $D$ 中产生实场 $\eta^\xi$，随图样逐坐标非减，$\eta^+=b,\ \eta^-=-b,\ \eta^{-\xi}=-\eta^\xi$。例如原图中把外壁固定，内部只有 $D$ 通向壁。令
$$
    H_L(\eta,z;u)=\log\frac{Z_L(\eta+z u h)}{Z_L(\eta)Z_L(z u h)},
    \qquad
    A_\xi(z)=\frac{\exp H_D(\eta^\xi,z;u)}
        {E_{\xi'}\exp H_D(\eta^{\xi'},z;u)} .
$$
$Z_L$ 是零场矩母函数，$\xi'$ 用任一翻号对称的壁律。$z=\sqrt s$。在 $z$ 的正负实轴用实对数，只需零点和 $\pm1$ 附近的解析性。取奇偶部
$$
  A_\xi(z)=1+z f_\xi(s)+s e_\xi(s),\qquad
  H_L(\eta,z;u)= z Y_L(\eta,s;u)+s V_L(\eta,s;u).
$$
$A_\xi$ 的奇偶部也对应壁翻号。称有序链上的负变差为沿 $\xi_0\le\cdots\le\xi_m$ 的所有向下跌幅之和。

在 (2) 下，对全部 $u$ 同时有
$$
 \boxed{\begin{aligned}
     &\|f\|\le C A,\qquad \|e\|\le C p A^2,\\
     &\text{任一有序链上 }R_d f\text{ 的负变差}\le C\mathcal E w_d,\\
     &\|R_d f\|_\infty\le C(R_d T_{D,u}+\mathcal E w_d).
 \end{aligned}}                                                      \tag{3}
$$
这里前两项可用上确界加沿图样链总变差。另若 $b=\sum_{\alpha=1}^m b^\alpha$ 分成任意非负壁片，记 $T^\alpha$ 为相同 $D$ 在壁强度 $b^\alpha$ 时的读数，则
$$
 \boxed{\quad R_d T_{D,u}\le
          \sum_{\alpha=1}^m R_d T^\alpha_{D,u}
                     +C(m+1)\mathcal E w_d .\quad}                 \tag{4}
$$

## 沿路径的主项

令 $\chi$ 是从 $-b$ 至 $b$ 的逐坐标非减分段光滑路径，删图中作限制。允许取其中任何一段。以 $B=L-K$ 表双流删根后的诱导图，定义非负核
$$
  P_{L,u,\chi}(s)=\int_{\chi}\sum_{i,j}\int_0^u
    h_i\,G^L_{ij} E_K^{ij,\varnothing}
     \left[\left(\frac{Z_B(\eta)}{Z_L(\eta)}\right)^2
           \left(\frac{Z_B(zt h)}{Z_L(zt h)}\right)^2\right]
                                  dt\,d\eta_j .                     \tag{5}
$$
$G^L$ 为零场二点。被积核对 $s$ 完全单调。因此其 $[\,\cdot\,]_j$ 和 $R_j$ 均非负，子段不超过全段。真实的 $H_L$ 沿此段增量，正是给 (5) 乘 $z$ 并在期望内另乘
$$
             \exp(2H_B(\eta,z;t)-2H_L(\eta,z;t)).
$$
这是对壁场求导，再沿 $th$ 记录内剂量，使用[双流公式][del]。$\eta$ 可带号，实配分比不丢弃。

全路径上的奇增量除 $z$ 也恰为
$$
        \frac{2\operatorname{artanh}(z T_{L,u}(s))}{z}.
$$
这是固定鬼点正负后的配分比。在 (2) 下，整个表达式减 $2T_{L,u}$ 是 $s$ 乘一个范数至多 $C p^2 A^3$ 的函数，按 (1) 对 $\operatorname{artanh}$ 级数逐次乘即可。级数在一附近收敛，因为 $T_{L,u}(1)\le A w_0$。零点处只用显式因子 $s$。

## 同阶系数的闭合

具体证明
$$
 \begin{aligned}
    \|P_{L,u,\chi}\|&\le C A,\qquad
    \|Y_L\|\le C A,\qquad \|V_L\|\le C p A^2,\\
    Y_L(\eta_{\rm end})-Y_L(\eta_{\rm start})
           &=P_{L,u,\chi}+s\,B_{L,u,\chi},\qquad
     \sum_{\text{相邻段}}|[B_{L,u,\chi}]_j|
                           \le C p^2 A^3 w_j\quad (j<d).
 \end{aligned}                                                       \tag{6}
$$
第二行最后是对一条路径的任意分割。对 $Y,V$ 取所有壁场的上确界。先设至某个内剂量 $u$ 的所有 $L,t,\eta$ 上，
$$
               \|Y_L\|\le 100 A,\qquad
               \|V_L\|\le C_0 p A^2 ,
$$
其中 $C_0$ 是待取的大绝对常数。这在起点附近成立。把额外指数的指数函数写成 $e^{s v}(\cosh(z y)+\sinh(z y))$，其中 $y=2(Y_B-Y_L),v=2(V_B-V_L)$。由 (1)，奇部除 $z$ 范数至多 $C_1 A$，偶部减一再除 $s$ 范数至多 $C_2 p A^2$。具体第一项从 $y$ 开始，余项的乘法比例由 $C(p\|v\|+p^2\|y\|^2)/\lambda$ 控制。第二项从 $v+y^2/2$ 开始。故可先取 $C_1$ 为不依赖 $C_0$ 的常数，$C_2$ 可依赖 $C_0$，再令 $p^2 A^2/\lambda$ 充分小。

乘回 (5) 的核。因每阶系数非负，可先沿路径累加其全部质量，额外因子在每阶取一致上盖。置 $X=\|P_{L,u,\chi}\|$ 为全路径上盖。则将 $Y$ 增量减去 (5) 后除 $s$，相邻段第 $j$ 阶绝对值之和至多 $C_2 p^2 A^2 X w_j$；$V$ 增量的对应和至多 $C_1 p A X w_j$。用于全路径并用 $\operatorname{artanh}$ 式得到
$$
        X\le 2A+C p^2 A^3/\lambda+C_2' p^2 A^2 X/\lambda .
$$
因此 $X\le3A$。沿任意全路径的 $Y$ 总变差在第 $j$ 阶至多 $4A w_j$。从零到任意壁场可先到共同最小值，再向上走，两段分别嵌入一条全路径。故 $\|Y_L\|\le8A$、$\|V_L\|\le 6C_1 p A^2$。取 $C_0>12C_1$ 再取小量阈值，连续性在全部删图、紧壁场盒及有限阶系数上同时给 (6)，不需要对所有路径作紧性假设。上述论证也给 $Y,V$ 沿路径的范数版本。

## 恢复条件密度与分壁

把 $H_D$ 取指数，仍用 (1) 展开。其奇部除 $z$ 是 $Y_D+s B$，$\|B\|\le C p^2 A^3$。偶部是 $1+s U$，$\|U\|\le C p A^2$。两项按上确界加总变差成立。图样平均后分母为 $1+s E U$，取倒数仍是 $1+s\widetilde U$ 且 $\|\widetilde U\|\le C p A^2$，用 (1) 的几何级数。因而
$$
         f=Y_D+s B',\quad \|B'\|\le C p^2 A^3,\qquad
                     \|e\|\le C p A^2 .
$$
有序图样链可用线段连接成全路径的一部分。对 (6) 取 $R_d$，每段 $P$ 给非负值，余项用 (1) 只需第 $d-1$ 阶，全部绝对值之和至多 $C\mathcal E w_d$。$s B'$ 同样。这给负变差结论。全路径的 $R_d P$ 又与 $2R_d T_{D,u}$ 相差至多 $C\mathcal E w_d$。因 $f$ 在壁翻号下为奇，便得 (3)。

取从零到 $b$ 的路径，逐片加入 $b^\alpha$。在每段中把已加入的其它正壁场删掉，(5) 的 $R_d$ 只增不减。确实只有 $Z_B(\eta)/Z_L(\eta)$ 变动，它在 $\eta\ge0$ 逐坐标非增，由 GKS 比较两图磁化，另一因子的 $R_d$ 非负。原路径从零到 $b$ 的奇增量除 $z$ 为 $\operatorname{artanh}(zT_{D,u})/z$，单片也是同一式用 $T^\alpha_{D,u}$。分别用 (6) 及 $\operatorname{artanh}$ 估计，得到 (4)。此步只在非负壁场上使用 GKS。

[del]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[mag]: ../../20261211-c4-01-dilation-order/gauge/magnetic.md#一条远腿的完全单调性
[wire]: ../../20261211-ising-c4-09/rank/wire.md#把实背景沿有序路径走完
