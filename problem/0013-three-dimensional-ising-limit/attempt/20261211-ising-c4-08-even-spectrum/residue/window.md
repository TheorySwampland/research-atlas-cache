# 角中心短窗内的单侧必要增长

后续可直接读取[角波的夹角](witness.md)和[有限步长的判据](step.md)。三页共同使用的半阶角图前提可由[算子线条件](domain.md)替代。

Lacia，ising-c2-08。采用[同楔乘积](../charge/product.md)、[联络的底空间上盖](../charge/decay.md)、[单侧角上盖](../charge/side.md)及[双簇回归稿](return.md)所列的物理候选上游。本页加强回归稿 (3)，去掉它的全局交换子界，改用一侧局部估计，允许底空间项中再带联络。核心是整份压力的一个一阶配对和先分割后磨光的中心权。

## 结论

取非固定切线集 $S$ 上的伸缩不变 Radon 测度 $m$，允许总量无穷。假设迹积分有限且非零，并采用上述上游在不变片上的版本。用[真长度联络](../ward/connection.md)的 $A,C$，令 $\mathcal V=\operatorname{Dom}\sqrt{1+A}$。仅加一项整体假设
$$
       C:\mathcal V\longrightarrow\mathcal N
                       \text{ 有连续的算子代表} .                   \tag{1}
$$
不预设自伴实现。用角中心表示 $\beta$，写
$$
           K[u]=2\Re\langle Au,i C u\rangle ,
                               \qquad u\in\operatorname{Dom} A.
$$
对正整数 $n$ 和 $Y\in S$，定义 $d_n(Y)$ 为下列常数 $d\ge0$ 的下确界，空集为无穷。要求有含 $\sigma_{[-n,n]}Y$ 的中心开集 $G\subset S$，使
$$
 \boxed{\quad
      K[u]\ \ge\ -n^{-1} A[u]-d(\|u\|^2+\|Cu\|^2)
       \qquad (u\in\operatorname{Dom} A,\ \beta(\mathbf1_G)u=u).
       \quad}                                                       \tag{2}
$$
谱投影按连续中心函数的角表示取。则对 $m$ 几乎处处的 $X$，
$$
 \boxed{\qquad
     \exists n,\ c>0,\ s_0<\infty,\qquad
                 d_n(\sigma_sX)\ge c e^{2s}\quad(s\ge s_0).
       \qquad}                                                     \tag{3}
$$
即使角差没有全局的相对型界，也能使用本页末节从局部的有限角差推出 $d_n$ 上盖。特别在局部底空间角差有界且角参数半径固定时，这份差的上盖本身必须达到 $e^{2s}$ 级。与[回归稿末式](return.md#局部角共轭差及两个端点)相比，那里只得到 $e^s$ 级。

## 整条长度轴上的一阶配对

使用[联络上盖 (2)](../charge/decay.md)的测试
$$
         y_R=(\partial_b X_1)\tau_R(\partial_b X_2)\Omega,\qquad
                     z_R=b\,y_R,\qquad H=2ab-k^2 .
$$
允许同一右楔的有限和。第一簇紧局域并光滑，第二簇还作推进高斯卷积，二者均在尺度上磨光。中心支撑紧，沿尺度光滑。令 $z=h z_R$，其中 $h$ 为有界实紧支中心函数，沿流光滑，沿流各阶导数有界。用 $Q=b(Y^2+\kappa),\ G=bY,\ \Lambda=\sqrt\kappa$ 的物理记号。$C_{\rm phys}=i[a,Q]/2+D_{\rm geom}$ 取[同楔乘积稿 (2)](../charge/product.md)，$D_{\rm geom}$ 为伸缩除去推进后的生成元。则有
$$
     \mathcal J(z,z)=8\mathcal P(z,bz)
                    =-8\Re\langle H z,i C_{\rm phys}z\rangle .      \tag{4}
$$
这里包括 $\Lambda=0$。没有断言该谱子空间约化 $H$。

先在两槽配对。$H$ 与 $a,b,k$ 强对易。由 $[k,Q]=-2iG,\ [a,G]=-ik$，
$$
 \begin{aligned}
     [k^2,[a,Q]]&=[a,-2i(kG+Gk)]=-4k^2,\\
      i[H,C_{\rm phys}]
        &=-\tfrac12[H,[a,Q]]+i[H,D_{\rm geom}]\\
        &=-b[a,[a,Q]]-2k^2-2H=-2b\mathcal P .
 \end{aligned}
$$
第二行到第三行用几何伸缩将 $H$ 乘 $e^{2s}$，推进不改 $H$。这些等式只需伴随配对。具体每一槽的平移多项式均有 $Q$ 域和几何导数，$C_{\rm phys}$ 的底空间代表及与 $C$ 的正长度识别见[联络上盖 (8)–(10)](../charge/decay.md#检查零长度端)。$[k,Q]$ 可在外变量分布中按 $Y=i\partial_k$ 展开，右边 $G$ 的像在底空间，故由图逼近给所用的配对。求几何导数亦可先对两槽平移多项式的酉群换元求导。$C_{\rm phys}$ 在这些测试之间对称，故左边等于 $2\Re\langle H z,i C_{\rm phys}z\rangle$。最后由[光面迹 (7)](../charge/flux.md#压力的图延拓)得到 (4)。

可以取一枚与整数 $j\ge1$ 无关的非负函数 $f\in L^2(m)$，使 $R=e^j$ 时
$$
 \begin{aligned}
    \|C_{\rm phys} z\|
       &\le \|h f\|_m+C_0\|\dot h\|_m,\\
    \|H z\|+\|z\|&\le C_0\|h\|_m,\qquad
    \|\mathbf1_{\{\Lambda>0\}}D_\lambda z\|
       \le C_0(R\|h\|_m+\|\dot h\|_m),
                \qquad D_\lambda=\lambda\partial_\lambda .
 \end{aligned}                                                      \tag{5}
$$
$\|\cdot\|_m$ 表示中心的二次范数。为见首式，把[精确乘积公式 (2)](../charge/product.md#几何伸缩与联络)施于 $z_R$ 的有限个平移导数项。每个单簇的 $C_{\rm phys}$ 像由联络上盖稿给出整份直积分中的二次向量。取这些像的逐中心范数乘对应的算子范数上盖再相加，即得 $f$。推进高斯的对楔代表有统一范数界，横移逐纤维等距。再用 $[C_{\rm phys},h]=-i\dot h$。这避免从整份角图的估计推断每枚中心上的同一图估计。末行用[逆长度稿的微分展开](../cluster/rate.md#伸缩微分)，其中逐簇的各普通范数有共同上盖，分离距离只引入一次 $R$。为简记置
$$
        B(h)=\|h\|_m^2+\|\dot h\|_m^2+\|h f\|_m^2 .
$$

## 中长度截断

取 $0<\delta<1/4$ 和 $N>4$。令 $0\le\eta\le1$ 为 $\lambda/R$ 的光滑窗，在 $[\delta,N]$ 上一，支在 $[\delta/2,2N]$。由[回归稿 (4)](return.md#带中心权的双簇)，逐中心
$$
       \|(1-\eta^2)H z_R\|\le C(\delta+R^{-1}+N^{-1}) .
$$
确实 $H z_R$ 可展开为有限个 $b u_R$，低端用 $(1+\Lambda)^{-1}$，高端用 $\Lambda$。低端包含零谱。因此 (4) 的右端把 $H z$ 换成 $\eta^2 H z$，误差至多 $C(\delta+R^{-1}+N^{-1})B(h)$。

置 $w=\eta z$。由[联络上盖 (7)](../charge/decay.md#检查零长度端)，
$$
       H w=\eta H z-\eta'' z
                    -2(\eta'/\lambda)(D_\lambda+i C)z ,
                 \qquad Cw=\eta C_{\rm phys}z .
$$
撇号对真实 $\lambda$ 微分。此处 (1) 使角导数有底空间代表。由 (5)
$$
       \|H w-\eta H z\|\le C_{\delta,N}R^{-1}\sqrt{B(h)} .
$$
于是
$$
   \big|\mathcal J(z,z)+8\Re\langle H w,i Cw\rangle\big|
     \le \big(C(\delta+N^{-1})+C_{\delta,N}R^{-1}\big)B(h) .        \tag{6}
$$
$C$ 在误差的首项中表示常数，独立于 $\delta,N$。这一步不需要用 $K$ 控制任何长度尾。

令 $x=\log\lambda,\ v(x)=\lambda^{-1/2}w(\lambda)$。有
$$
 \begin{aligned}
       \int(\|v\|^2+\|C v\|^2)\,dx
            &\le C_{\delta,N} R^{-2}B(h),\\
       \int A[v]\,dx&\le C_{\delta,N} B(h).
 \end{aligned}                                                      \tag{7}
$$
首式是 (5) 与 $\lambda\ge\delta R/2$。次式用[角图界 (5)](../charge/decay.md#不带逆长度的角图)，其中 $\|\mathsf M w\|^2\le\|H w\|\|w\|$，而 $\|\Lambda^{-1}D_\lambda w\|$ 由 (5) 控制。

## 一侧局部角界的用法

设 $n$ 大到 $[\log(\delta/2)-1,\log(2N)+1]\subset[-n,n]$。设 (2) 在某个 $G$ 成立，$d\le R^2/n$，且
$$
                   \sigma_{j+[-n,n]}X\subset G
                                 \qquad(h(X)\ne0),\qquad j=\log R .
$$
则
$$
    \boxed{\quad
      \mathcal J(h z_R,h z_R)
        \le \big(C(\delta+N^{-1})+
                    C_{\delta,N}(n^{-1}+e^{-j})\big) B(h).
          \quad}                                                    \tag{8}
$$
为避免对角图上的 $K$ 作未获准的延拓，记 $\mathfrak Q$ 为[对数长度闭型](../ward/connection.md#对数长度上的闭型)的自伴算子，$p=-i\partial_x$。按[角型稿 (3)](commutator.md#压力的-fourier-表示)的局部分布计算，$w\in\operatorname{Dom} H$ 和 $H w$ 的紧正长度支撑给
$$
         \mathfrak Q v=\lambda^{3/2}H w\in L^2(dx),\qquad
          \langle H w,i C w\rangle=\langle\mathfrak Q v,i C v\rangle .
$$
用支在 $(-\varepsilon,\varepsilon)$ 的光滑近似单位在 $x$ 卷积，$\varepsilon<1$，得 $v_\varepsilon$。它在 $\mathfrak Q$ 的算子图和 $L^2(dx;\mathcal V)$ 中同时逼近 $v$，因为 $\mathfrak Q$ 与平移对易。且
$$
       A v_\varepsilon=\mathfrak Q v_\varepsilon
                              -2C p v_\varepsilon-p^2 v_\varepsilon
                                     \in L^2(dx;\mathcal N),
$$
由 (1) 及卷积的光滑性。故 $v_\varepsilon(x)$ 几乎处处在 $\operatorname{Dom} A$，并由 Plancherel 有
$$
        2\Re\langle\mathfrak Qv_\varepsilon,i C v_\varepsilon\rangle
                          =\int K[v_\varepsilon(x)]\,dx .
$$
在 Fourier 坐标上，$2\xi C+\xi^2$ 与 $i C$ 的同向配对实部为零。这里没有用 $C^2$ 的算子域。

物理中心 $h$ 在角空间的作用为 $\beta(h\circ\sigma_{-x})$。有界 Borel 的 $h$ 由连续函数按单调类延拓，按 $x$ 几乎处处读。因此 $v(x)$ 的角中心支在 $G$，同一固定投影也保持卷积后的向量。将 (2) 积分应用于 $v_\varepsilon$，再令 $\varepsilon\downarrow0$，由 (7) 得
$$
                2\Re\langle H w,i Cw\rangle
                         \ge -C_{\delta,N}B(h)/n .
$$
带外部重数时逐个外部变量使用，或对可数正交基求和。代入 (6) 得 (8)。

## 先选时刻再磨光

置
$$
       E=\bigcap_{n\ge1}
        \{X:\liminf_{s\to\infty}e^{-2s}d_n(\sigma_s X)=0\}.
$$
$d_n$ 上半连续，故下极限可按有理时间取，$E$ 为流不变 Borel 集。固定前述 $n$ 及整数 $j_0$。对每个 $j\ge j_0$，将
$$
       O_j=\{Y:d_{n+1}(Y)<e^{2j}/n\}
$$
用可数开片 $U_{j,l}$ 覆盖，各有见证开集 $G_{j,l}$ 使 $\sigma_{[-n-1,n+1]}U_{j,l}\subset G_{j,l}$，(2) 在其上有 $d<e^{2j}/n$。这里利用参数段紧性和可数拓扑基。

每个 $X\in E$ 都有整数 $j\ge j_0$ 使 $\sigma_j X\in O_j$。取任意迟的实 $s$ 满足 $d_{n+2}(\sigma_s X)<e^{2s-2}/n$，取最近整数 $j$，同一见证有效。给 $X$ 选择首个这样的 $j$，再选择首个相应的 $l$，得到 $E$ 的可数不交 Borel 分割 $P_{j,l}$。现在才沿流卷积。取 $\varphi$ 为支在 $(-1,1)$ 的实光滑窗的平方，积分一。令 $g$ 实连续、紧支、沿流光滑，写
$$
       a_{j,l}(X)=\int\varphi(t)\mathbf1_{P_{j,l}}(\sigma_t X)\,dt,
                            \qquad h_{j,l}=g\sqrt{a_{j,l}} .
$$
$a_{j,l}>0$ 时，$\sigma_{j+[-n,n]}X\subset G_{j,l}$，因为卷积只用去一单位余量。逐点有
$$
  \sum_{j,l}|h_{j,l}|^2=g^2\mathbf1_E,\qquad
  \sum_{j,l}|\dot h_{j,l}|^2
           \le 2|\dot g|^2+\tfrac12 |g|^2
                        \int_{\{\varphi>0\}}|\varphi'|^2/\varphi .
                                                                    \tag{9}
$$
后一式对导数 $\dot a_{j,l}$ 按各片上的时间积分用 Cauchy，再用**所有**时刻和片组成不交分割。直接对 (8) 可先用 $g(\sqrt{a_{j,l}+\varepsilon}-\sqrt\varepsilon)$，保持支撑，逐项去掉 $\varepsilon$，导数在零集取零，由同一上盖支配。故
$$
                  \sum_{j,l} B(h_{j,l})\le C_\varphi B(g).
$$
这里重要的是导数前没有随时刻衰减的系数。若先分别磨光每个时刻的事件再按首次命中分配权，逐时刻导数上盖不足以支付这个和。

## 得到压力的符号

记 $F_R(X)=8\mathcal P_X(y_R,b^3y_R)$。由[精确乘积及两端相加 (1)、(7)](../charge/product.md)，$F_{e^j}$ 在共同紧中心窗上一致有界并逐纤维趋于 $F_\infty$。有界性也可直接由该稿 (3) 和此处单簇的统一 $Q$ 图界，对 $b^3$ 先用 Leibniz 展开。由 (4)，(8) 左端就是 $\int|h|^2 F_R\,dm$。逐个 $h_{j,l}$ 应用 (8) 再求和。用 (9) 及
$$
    \int_E g^2\sup_{j\ge j_0}|F_{e^j}-F_\infty|\,dm\longrightarrow0
$$
令 $j_0\to\infty$，得到
$$
         \int_E g^2 F_\infty\,dm
            \le C_\varphi\big(C(\delta+N^{-1})
                               +C_{\delta,N}n^{-1}\big)B(g).
$$
固定 $\delta,N$ 先送 $n\to\infty$，再送 $\delta\to0,\ N\to\infty$。故 $F_\infty\le0$ 在 $E$ 上几乎处处。连续紧支测试可由沿流磨光在固定扩大紧集上一致逼近，再用 Radon 性即可。该号对任意有限和的原始双簇成立，因而保留了[单侧角上盖稿 (6)](../charge/side.md#从总光向导数取回单簇)所需的全部同楔交叉项。

若 $m(E)>0$，在不变片 $E$ 上按单侧角上盖稿撤去高斯及尺度磨光，取回单簇，得到 $\mathcal P\le0$，再得 $K\ge0$。片上的测试可按零延到原直积分，片的投影约化 $A,C$ 两型，见[中心缩减](center.md#有限不变片)。[一侧交换子排除](../pencil/sign.md#无穷测度的使用)给这片的迹余项为零。另一方面由逐纤维非固定点的某个半径余项非零、右连续性和伸缩不变性，这片的半径一余项积分严格正。这里不要求片仍有原格给出的端点平衡。故 $m(E)=0$，得 (3)。

## 有限角共轭的推论

设 (1) 中的 $C$ 有自伴实现，群 $V_t=e^{it C}$ 保持 $\mathcal V$ 且在该图强连续。记 $\Delta_t[u]=A[V_tu]-A[u]$。对 $Y\in S$ 和给定 $n$，若存在包含 $\sigma_{[-n-2,n+2]}Y$ 的开集 $G$，有
$$
        |\Delta_t[u]|\le M_Y\|u\|^2
            \quad (|t|<\tau_Y\le1,\ u\in\mathcal V,\
                                      \beta(\mathbf1_G)u=u),
$$
则
$$
                         d_n(Y)\le C_1 M_Y/\tau_Y .                 \tag{10}
$$
取含 $\sigma_{[-n,n]}Y$ 的小开集 $U$，使 $\sigma_{[-1,1]}U\subset G$。由[角共轭稿的中心协变](transport.md#中心局部化)，支在 $U$ 的 $u$ 满足 $V_su$ 支在 $G$，$|s|<1$。以实非负平滑概率窗 $\chi$ 支于 $(-\tau_Y,\tau_Y)$，$\|\chi'\|_1\le C_2/\tau_Y$，令 $B=\int\chi(t)\Delta_t\,dt$。对支在 $U$ 的 $u\in\operatorname{Dom} A$，
$$
 \begin{aligned}
     |B[V_su]-B[u]|&\le2M_Y\|u\|\|(V_s-I)u\|,\\
   \left|\left.\partial_s(A+B)[V_su]\right|_{s=0}\right|
                           &\le M_Y\|\chi'\|_1\|u\|^2 .
 \end{aligned}
$$
前者由支在 $G$ 的型极化，后者由移动时间窗。用 $A[V_su]-A[u]\ge2\Re\langle Au,(V_s-I)u\rangle$ 在正负两侧相除，得
$$
       |K[u]|\le M_Y\|\chi'\|_1\|u\|^2+2M_Y\|u\|\|Cu\|.
$$
故 (10) 成立。此处没有假设 $K$ 在 $\mathcal V$ 上有连续型延拓。

还可只给两份角平均的上盖。在支在 $G$ 的 $\mathcal V$ 向量上假设 $B$ 有底空间代表，且
$$
     \|B u\|\le M_Y(\|u\|+\|Cu\|),\qquad
      -\int\chi'(t)\Delta_t[u]\,dt
                       \ge -M_Y(\|u\|^2+\|Cu\|^2).
$$
则 $d_n(Y)\le C_3 M_Y$。确实因 $\|CV_su\|=\|Cu\|$，首式控制 $B[V_su]-B[u]$ 的绝对值到 $2M_Y(\|u\|+\|Cu\|)\|(V_s-I)u\|$。上段只需对 $s<0$ 除以 $s$，次式给所需一侧。这里允许第一份平均差对于 $C$ 是一阶算子。

因此若对每个角中心紧集均有上述局部有限差条件，则几乎处处轨道的两端各自趋向某个固定点，证明同[回归稿末节](return.md#局部角共轭差及两个端点)。若另有固定正参数半径且在每条固定长窗上可沿任意晚的子列取 $M_{\sigma_s X}=o(e^{2s})$，则这样的 $X$ 只能组成零集。尚未在实际网证明 (1) 或这种慢增长条件。
