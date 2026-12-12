# 短长度波的一枚磁点降频

采用 t16w [零面磁点的型与共轭 (1)–(5)][point]、[单磁余弦支撑 (1)–(3)][scalar]、02 [质量二次型 (1)–(3)][form]及其候选上游。参考 07 [窄格 (3)–(5)][thin]及[单点的降频消去 (3)–(5)][old]。这里输入波可以有随 $R$ 增长的质量和范数，结论在每枚实际切线上，保留严格正的输出纵频。没有在共同零长度空间上取向量。

## 估计

写 $2ab=M^2+k^2=:D^2$，$Y=i\partial_k$，$\phi_y(v)=\phi(0,v,y)$，完整位置概率取 $p(g)=\int g(Y+x)\,\mu(dx)$，$H_g=b p(g)$。取 $Y$ 的固定光滑紧支窗 $f$、正紧 $b$ 带上的二次可积窗 $h$，内部向量 $c$。取常数
$$
   0<b_0\le b_1<b_2\le b_3<\infty,\qquad
     \operatorname{supp} h\subset[b_2,b_3],\qquad
     \xi=\mathbf1_{[b_0,b_1]}(b)\xi\in\operatorname{Dom}(1+D).
$$
以下内积第二槽线性，窗 $h$ 对应 $db/b$。若
$\mathbf1_{\Lambda\le r}c=c$，$c\in\operatorname{Dom}M$，$0<r\le1$，则
$$
 \boxed{\quad
  |\langle \xi,\phi_y(v)\,(h(b) f(Y)c)\rangle|
     \le C r^{1-\beta}\|h\|_2
           \big(\|c\|+r\|M c\|\big)\|(1+D)\xi\| .
 \quad}                                                            \tag{1}
$$
此处 $\beta<3/4$ 为滑动磁上幂，常数依四个带端及 $f$ 的上确界和一阶导数界，不依赖 $v,y$。$c$ 在一般的内部空间即可，不要求自旋零。

于是对[两种调制 (1)、(7)](trade.md)中的
$$
     j_R=J[F(N^2/R^2)],\qquad m_R=R^{-1/2} g_X(1/R),
            \qquad R\ge2
$$
以及以下任一内部波，
$$
        c_R=j_R,\qquad
        c_R= R^2\Lambda^2 j_R,\qquad
        c_R=\frac{R^2}{K^2}(1-\mu(\cos Kx))j_R\quad(K>0),
$$
有
$$
 \boxed{\quad
     |\langle\xi,\phi_y(v)\,(h(b) f(Y)c_R)\rangle|
        \le C R^{\beta-1}m_R\|h\|_2\|(1+D)\xi\|
        \le C' R^{2\beta-3/2}\|h\|_2\|(1+D)\xi\| .
       \quad}                                                       \tag{2}
$$
后一幂严格为负，频率 $K$ 任意，无须 $K/R$ 的下界。$F'$ 取代 $F$ 时亦同。带端固定时，横窗和 $h$ 可作绝对可和的张量叠加。特别 (2) 同时适用于[实法向响应 (3)](real.md)的主部和 t16w [调制响应 (2)][beat]主部。这里检验的是这些波向非真空作一次严格降频，不包含配到真空的矩阵元。

## 两窄窗

只须考虑充分小的 $r$。取 $l=C_* r<1$，常数 $C_*$ 只依四个带端。以 $\chi_i$ 表两份以 $y$ 为心的光滑紧支位置窗，由固定窗按 $l$ 缩放而来，取值在 $[0,1]$，第一份在 $|z-y|\le l$ 上为一、$|z-y|\ge2l$ 时为零，第二份取半径 $4l$ 的平顶窗。记
$$
             P_i=b-H_{\chi_i}.
$$
因 $\chi_i(y)=1$，$P_i$ 的酉群在型上与 $\phi_y(v)$ 交换。共同 $b$ 紧带上，酉群在 $D$ 的图界有至多线性的参数增长，故任何实光滑紧支函数 $S(P_i)$ 可在两槽相移，按 Fourier 反演即可。其对 $D$ 的图上盖至多 $C_S(\|D u\|+l^{-1}\|u\|)$，因剖面的导数上盖 $O(1/l)$。共同带上不使用 $D$ 与 $P_i$ 的对易。

令 $S_1$ 在 $[0,b_1]$ 恒一、在 $[(b_1+b_2)/2,\infty)$ 恒零。将 $S_1(P_1)$ 从 $\xi$ 移至 $z=h f c$，写 $z_1=S_1(P_1)z$。在此波的共同谱支撑中，$p(\chi_1)\ge (b_2-b_1)/(2b_3)$，而位置标准差 $\Lambda\le r$。故 $|Y-y|\le 3l$，否则由 Chebyshev 上盖 $p(\chi_1)\le r^2/l^2$，取 $C_*$ 充分大即矛盾。又在 $|Y-y|\le3l$ 时，$P_2\le b_3 r^2/l^2<b_0/4$。取 $S_2$ 在 $[0,b_0/4]$ 为一、在 $[b_0/2,\infty)$ 为零。于是
$$
           \langle\xi,\phi_y(v)z\rangle
                          =\langle S_2(P_2)\xi,\phi_y(v)z_1\rangle .
                                                                    \tag{3}
$$
这两步只使用型对易，支撑的推断是交换谱上的标量计算。

对 $z_1$，在乘 $S_1$ 前可给 $f(Y)$ 乘以支在 $|Y-y|\le4l$ 的平顶窗。故按图上盖和一阶横向导数，
$$
        \|z_1\|+l\|D z_1\|
          \le C\sqrt l\,\|h\|_2(\|c\|+l\|M c\|).
$$
对 $\xi_2=S_2(P_2)\xi$，可在乘 $S_2$ 前先乘 $U(p(\chi_2))$，其中 $U$ 在 $[1/2,1]$ 为一、在 $[0,1/4]$ 为零，因为 $b\ge b_0$。此乘子有
$$
    \|U(p(\chi_2))\xi\|+l\|D U(p(\chi_2))\xi\|
                     \le C\sqrt l\ \|(1+D)\xi\| .                  \tag{4}
$$
为说明 (4) 在仅有一阶 $D$ 图下仍成立，先用 $|U(p)|\le C p$，以[窄格稿 (3)][thin]中横向 Sobolev 的同一计算得普通范数上盖。另外
$$
  \|D e^{itp(\chi_2)}\xi\|\le
                 \|D\xi\|+|t|\|\sqrt{p(|\chi_2'|^2)}\,\xi\| ,
$$
按完整质量型的非负二次式。后一范数至多 $C l^{-1/2}\|(1+D)\xi\|$，仍先在 $Y$ 上用一维 Sobolev，再对内部谱积分。对 $U$ 用紧支光滑延拓作 Fourier 反演即得 (4)。再乘 $S_2(P_2)$ 仍有同一上盖。故 (3) 两槽皆有 $\sqrt l$ 因子。

将 $D\le l^{-1}$ 作首段，以上按 $D\asymp 2^n/l$ 划分。每槽范数至多所示上盖乘 $C2^{-n}$。由[点型 (3)][point]在共同 $b$ 带上，两端磁点费用至多 $C l^{-\beta} 2^{\beta\max(n,n')}$。因 $\beta<1$ 双和有限，得 (1)。对 $C_*r\ge1$ 直接用两槽的普通一阶图，常数可依带端。

## 真空波分片

对 $F(N^2/R^2)$ 在 $N$ 的余弦原像，采用无关常数的表示
$$
        R\int \chi(d)d^{-1/2} e^{-\sqrt d R|t|}\,dd .
$$
用平顶窗分为 $|t|\le 2/R$ 的中央片和 $|t|\asymp 2^j/R$ 的各外环，所得 $J$ 像记 $u_j$，中央片标 $j=0$。由[单磁支撑 (2)][scalar]与质量上盖，
$$
  \mathbf1_{\Lambda\le r_j}u_j=u_j,\quad r_j=C 2^j/R,\qquad
  \|u_j\|+R^{-1}\|M u_j\|\le C e^{-c2^j} m_R .                     \tag{5}
$$
外环如[二阶矩稿 (7)](trade.md)的余弦证明，反变换及任一固定次多项式权后都有同一指数下降。中央片在 $t=0$ 可能有导数跳跃。其反变换只需 $C(1+N/R)^{-2}$，由两次分部积分得出，足以计算 $M$ 的一阶图，因 $2\beta-1<1/2$。用实偶近似单位卷积中央片后再取极限，支撑只须稍扩大，反变换可乘统一有界的因子，所以同一长度支撑仍成立。

写 $W=\Lambda^2$ 或 $W=K^{-2}(1-\mu(\cos Kx))$。任一 $u$ 在 $M$ 图中且支在 $\Lambda\le r_*$ 时，有
$$
            \|Wu\|+r_*\|M Wu\|
                \le C r_*^2(\|u\|+r_*\|Mu\|).                      \tag{6}
$$
确实 $0\le W\le\Lambda^2$，且按[质量型 (1)–(3)][form]，
$\|M e^{itW}u\|\le\|Mu\|+2|t|\|\Lambda u\|$。第二种 $W$ 用 $|\sin(Kx)|/K\le |x|$，与 $K$ 无关。取实光滑紧支窗 $V$ 在 $[0,1]$ 邻域等于恒等函数，使用 $Wu=r_*^2 V(W/r_*^2)u$ 及 Fourier 反演得 (6)。所有乘子保持长度谱带。

故 $R^2 W u_j$ 具有 (5) 的同类上盖，只新增 $2^j$ 的固定幂。对 $r_j\le1$ 用 (1) 并求和，对 $r_j>1$ 用两槽一阶图及指数尾，得 (2)。

## 可直接插入的零式

固定 $0<c<B$ 并设 $\xi$ 支于 $b\in[c,B]$，$h$ 也支在这个区间。允许两带重合。对[负转移稿][negative]的零面磁窗 $T_\ell$，若其纵向转移支在 $[-L,-d]$ 且 $d>0$，则
$$
       |\langle\xi,T_\ell(h(b)f(Y)c_R)\rangle|
           \le C_{\ell,c,B,d}\, R^{2\beta-3/2}
                          \|h\|_2\|(1+D)\xi\|.
                                                                    \tag{7}
$$
将输入输出 $b$ 带各划成宽小于 $d/4$ 的有限段，非零项带隙至少 $d/2$，积分 (2) 即可。此处输入原磁点测试的时空位置在 $u=0$。沿 $u$ 平移固定非零量可能打破短长度支撑，不能由 (7) 直接对整个时空磁场乘积推出降频消去。

[point]: ../../20261211-conformal-locality/shellflux/point.md
[scalar]: ../../20261211-conformal-locality/light/scalar.md
[form]: ../../20261211-ising-c4-02-entropy/review/internal.md
[thin]: ../../20261211-ising-c4-07-radial-comparison/chart/boundary.md
[old]: ../../20261211-ising-c4-07-radial-comparison/massless/point.md
[negative]: ../../20261211-conformal-locality/marginal/negative.md
