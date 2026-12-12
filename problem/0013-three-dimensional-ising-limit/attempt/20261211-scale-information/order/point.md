# 两类叶的逐点条件均值由同一个连续场给出

ising-04，Lacia。采用 [交换稿](swap.md) 的三维最近邻、单位耦合、精确临界、零场、无限体积自由态原格及候选前提。沿用该稿的 $S\ge R\to\infty$、$H=\lceil e^S\rceil$、$N=n^3$、中心 $p$、胞心 $p_i=p\pm e_1/(4n)$、$i=(p,\lambda)$、实际格磁荷 $d_i$ 和辅助图。$\xi$ 的公平乘积律为 $\gamma_N$，真实表律为 $p_N\gamma_N$。$E_*$ 表整个零场辅助图的真实期望。这里只将叶表作为条件，未把给定叶表之后的有号作用当成正源。

## 从每个中心读一次原格自旋

给定全部叶，令
$$
      M_N(p)=E_*\left[\frac{\sigma_{\lfloor Hp\rfloor}}{c_H}
                                      \,\middle|\,\xi\right].
$$
用分坐标线性插值延至 $\overline B=[0,1]^3$，边上按最近中心面常值延伸。以下先沿联合收敛列
$$
     X_R\Rightarrow Z_1,\qquad X_S\Rightarrow Z_2,\qquad
      X_H\Rightarrow X,\qquad
       b_\lambda|_{B_j}=L_{Z_\lambda}(f_j)
$$
陈述极限。给 $X$ 加两份独立白噪声报告
$$
       Y=(W_1+b_1 X/2,\ W_2+b_2 X/2).
$$
按 [两槽极限](channel.md) 记 $Y$ 相对于公平白噪声对的密度为 $p_*$。则有以下结果。

* $E[X\mid Y]$ 在 $\overline B$ 上有连续版本 $M$，局部读数的意义为对 $B$ 内光滑窗积分后给出相应的条件期望。几乎处处，样本是每个指数 $0<a<3/2-2\beta$ 的 Hölder 函数。$\beta<3/4$ 是 [格上滑动幂](swap.md#单份原格与两类辅助自旋) 中的上指数。
* 在真实表下，$M_N\Rightarrow M$ 于 $C(\overline B)$，与两槽的任意有限组光滑窗读数联合成立。每个 $1\le q<3$ 都有 $\sup_N E_*\|M_N\|_\infty^q<\infty$。对公平表也有相同的收敛，此时右端是以公平白噪声作为输入的同一后验函数，矩的范围改为 $1\le q<2$。
* 在真实表的 $L^q$ 中，$1\le q<3$，有
$$
 \boxed{\qquad
    \max_{p,\lambda}
        \left|\sqrt N\,E_*[\xi_{p,\lambda}\mid
                           \xi_{\text{其余各对}}]
                      -\frac{d_{p,\lambda}}2 M_N(p)\right|
                                      \longrightarrow0 .
       \qquad}                                                      \tag{1}
$$
也可只去掉本叶，保留同对的另一枚叶作为条件。公平表下两式仍对 $1\le q<2$ 成立，条件期望的函数始终按真实表计算。

记 $\delta_j=L_{Z_1}(f_j)-L_{Z_2}(f_j)$。于是给出一枚只问单对条件差的判据，
$$
 \boxed{\quad
 \begin{aligned}
       D_{R,S}&=\sqrt N\ \max_p
        |E_*[\xi_{p,1}-\xi_{p,2}\mid \xi_{\text{其余各对}}]|,\\
      D_{R,S}&\ \Longrightarrow\
          \frac12\sup_j\left(|\delta_j|\sup_{x\in\overline{B_j}}|M(x)|\right),\\
   \text{完整 Comparator C}\quad
      &\Longleftrightarrow\quad
          \lim_{R\to\infty}\sup_{S\ge R^2} E_*D_{R,S}^2=0 .
 \end{aligned}
        \quad}                                                      \tag{2}
$$
中间一行用真实表。可将最后一行的 $S\ge R^2$ 换成 $S\ge R$。这次是**先对单对选最大值**，无须累加所有对的费用。未证明 (2) 最后一行右端。

## 一枚固定点和任意多个自由点

给 $k$ 个互异标号 $i$ 的集合 $I$，在这些 $p_i$ 之外加入一枚指定位置 $x$，与每个 $i\in I$ 的 $p_i$ 距离至少 $1/(4n)$。下文只用 $x=p$，或 $x=p_l$ 且排除标号 $l$。令 $\rho_i,\rho_0$ 为在这一组 $k+1$ 点中的最近距离，上截于一，$0$ 代表指定点。对每个 $0<s<3/2$ 有
$$
       \sum_{|I|=k}N^{-k}\rho_0^{-s}\prod_{i\in I}\rho_i^{-s}
                  \le\frac{C_s^{k+1}}{(k!)^{1-s/3}}.              \tag{3}
$$
$k=0$ 时取 $\rho_0=1$。为证此式，将 $p_i$ 各自摊在半宽 $1/(32n)$ 的互不交叠立方上，体积可比 $N^{-1}$，所有距离只变固定倍。再把包括指定点在内的 $k+1$ 点同时平移一个均匀分布在 $[0,1]^3$ 的向量。被积式不变，平移向量加 $k$ 枚自由点到这 $k+1$ 个坐标的 Jacobian 为一。除以 $k!$ 后使用 [连续最近距离积分](../sewing/comparison.md#不同密度的最近距离)，积分域放大至边长二的固定盒。所得额外的 $(k+1)^{s/3}$ 可并入 $C_s^{k+1}$。

以下令 $s=2\beta$，取 $0<a<3/2-s$。若 $\rho_0\le d\le1$，(3) 左端只计这些项，则右端还可乘 $d^{2a}$，同时将 $s$ 换成 $s+a$。理由是达到 $\rho_0$ 的某个邻点也有 $\rho_i\le\rho_0$。更一般地，被积式乘 $\rho_0^{-2a}$ 仍可按 $s+a$ 计费。

## 只留格磁首项的多项式

设 $s_H(x)=\sigma_{\lfloor Hx\rfloor}/c_H$。对中心 $p$ 令
$$
           U_N(p)=E\left[s_H(p)
                    \prod_i\Big(1+\xi_i\frac{d_i}{2A}s_H(p_i)\Big)\right].
                                                                    \tag{4}
$$
$E$ 只平均未改动的原格，故左边是叶符号上的多项式。对 $x=p_l$ 也用 (4)，去掉因子 $l$，记为 $U_N^{\setminus l}(p_l)$。这些多项式的内部因子不作概率使用。给公平表上的函数定义
$$
          \|F\|_z^2=\sum_I z^{|I|}|\widehat F(I)|^2
                         \qquad (1\le z<\infty).
$$
用 $\|\cdot\|_{L^q}$ 另记通常概率范数。按 [公平表 (4)](fair.md#公平表的正负矩)，任意固定有限 $q$ 的 $L^q(\gamma_N)$ 范数由某个固定 $z$ 的 $\|\cdot\|_z$ 控制。

对每个 $z$ 有共同上盖和增量界
$$
 \begin{aligned}
    \|U_N(p)\|_z &\le C_z,\qquad
    \|U_N(p)-U_N(q)\|_z \le C_{z,a}|p-q|_\infty^a,\\
    \|U_N(p)-U_N^{\setminus l}(p_l)\|_z
               &\le C_{z,a} n^{-a}\qquad(l=(p,\lambda)).
 \end{aligned}                                                      \tag{5}
$$
事实上 (4) 的 $I$ 项平方乘 $z^{|I|}$ 至多
$$
          C_z(C_z/N)^k \rho_0^{-2\beta}
                                  \prod_{i\in I}\rho_i^{-2\beta}.
$$
取关于这 $k+1$ 点的分离缓冲，在外壳给定时用每个条件磁化的上盖 $C c_H\rho_i^{-\beta}$，再用 $d_i$ 一致有界与 $A^2\asymp N$ 即得。由 (3) 可求和。

比较 $p,q$ 时置 $d=|p-q|_\infty$。若 $d$ 超过一个固定小常数，直接用上盖。否则，若有出现标号距任一指定点至多 $32d$，按每个指定点自己的求和分别计费，双方都存在距离至多 $33d$ 的邻点。由 (3) 后的增益得到平方费用 $O(d^{2a})$。在其余项，指定点用同一只半径约 $H\rho_0/8$ 的缓冲，余点仍用分离缓冲。按 [条件磁化一格梯度 (2)](../../20261211-tangent-uniqueness/rigidity/subgaussian.md#条件磁化的一格梯度) 沿格路径望远镜，指定点的上盖多出 $C d/\rho_0$。格心取整只花 $O(1/H)$，小于 $d$。平方后用 $(d/\rho_0)^2\le(d/\rho_0)^{2a}$，由 (3) 后的加权界得到同一费用。比较 $p,p_l$ 时，包含 $l$ 的项只在 $p$ 一边出现，属于近距部分，其余同上。

对 $U_N$ 用与 $M_N$ 相同的插值。(5) 及公平表高矩界给
$$
           \big\|U_N(x)-U_N(y)\big\|_{L^q(\gamma_N)}
                           \le C_{q,a}|x-y|_\infty^a
                         \quad (x,y\in\overline B).
$$
小于网格的距离逐方向在线性段上用 $n^{1-a}$ 的斜率界，大于网格的距离直接用顶点界。故对任意 $a'<a$，$U_N$ 的 $C^{a'}$ 范数有全部固定有限次矩的共同上盖。可在各二幂网格的相邻对上取 $L^q$ 最大值，逐档付 $C_q 2^{3j/q}2^{-ja}$，乘 $2^{ja'}$ 后选 $q$ 足够大再求和。这也给出 $C(\overline B)$ 中的紧性。

## 真实的表密度和一枚叶的差分

以下 $C_i,S_i,Z_0$ 仍如 [交换稿 (4)](swap.md#积掉叶表)。写
$$
  T_i=C_i+\xi_i\theta_{\lambda_i}S_i,\qquad
       \widetilde T_i=1+\xi_i\frac{d_i}{2A}s_H(p_i),\qquad
       p_N=Z_0^{-1}E\prod_i T_i .
$$
令 $\partial_l$ 取多仿射多项式中 $\xi_l$ 的系数，结果依赖其余符号。存在 $\kappa>0$，对任意固定 $z\ge1$ 有
$$
 \boxed{\begin{aligned}
       \|p_N M_N(p)-U_N(p)\|_z &\le C_z n^{-\kappa},\\
       \left\|\sqrt N\,\partial_l p_N
                              -\tfrac12 d_l U_N(p)\right\|_z
                              &\le C_z n^{-\kappa},
                                       \qquad l=(p,\lambda).
 \end{aligned}}                                                     \tag{6}
$$
这里不用 $d_l$ 收敛至极限磁荷的速度。

证明先不除以 $Z_0$。在第一行两多项式内均有同一枚 $s_H(p)$。第二行先比较
$$
   E\left[\sqrt N\theta_{\lambda_l}S_l\prod_{i\ne l}T_i\right],
             \qquad
   E\left[\frac{\sqrt N d_l}{2A}s_H(p_l)
                              \prod_{i\ne l}\widetilde T_i\right].
$$
两种比较的加权内积都由两份独立原格计算。对除指定位置以外的每个标号，在两份真实因子、真实与首项、或两份首项中，统一写两多项式因子为 $C_i^{(u)}+\xi_i J_i^{(u)}$，$u=1,2$。加权内积给
$$
             D_i=C_i^{(1)}C_i^{(2)}+z J_i^{(1)}J_i^{(2)} .
$$
展开 $\prod_i[1+(D_i-1)]$，始终保留前面的指定位置。给定两张图中这 $k+1$ 枚分离缓冲的外部，设 $h_i^{(u)}$ 为未归一的站心条件磁化。由 [交换稿 (5)](swap.md#单接点余量) 的同一奇偶投影，对两种因子都有
$$
 \begin{aligned}
     E[C_i^{(u)}-1\mid{\rm out}]&=
                   O(n^{-\eta}N^{-1}\rho_i^{-2\beta}),\\
     E[J_i^{(u)}\mid{\rm out}]&=
           \frac{d_i}{2A c_H}h_i^{(u)}
                   + O(n^{-\eta}N^{-1/2}\rho_i^{-\beta}) .
 \end{aligned}                                                      \tag{7}
$$
$\eta>0$ 固定。对首项因子两式没有误差。真实因子的原格奇偶投影余量分别花 $\tau^\gamma d_\rho$ 和 $\tau^\gamma d_\rho^2$，其中
$$
     \tau=C S^2 n/H,\qquad
       d_\rho=C S^\beta\rho_i^{-\beta}/\min_\lambda A_\lambda .
$$
用 $A/\min A_\lambda\le C S^\beta$、$N\asymp A^2$ 及 $H\ge e^S$，$\tau^\gamma S^{4\beta}$ 由 $C n^{-\eta}$ 控制，因 $n\lesssim H^{2\beta/3}$。这给 (7)。指定位置若读原站，条件均值绝对值至多 $C\rho_0^{-\beta}$。若读叶的系数，按 (7) 再乘 $\sqrt N$，首项也有该上盖，误差只再乘 $O(n^{-\eta})$。

因此对每个 $I$，两份真实、混合、两份首项的内积项都有共同的首项，差至多
$$
         (k+1)n^{-\eta} C_z(C_z/N)^k
                        \rho_0^{-2\beta}\prod_{i\in I}\rho_i^{-2\beta}.
$$
按 (3) 求和，再将三个内积组合成差的平方，得范数误差 $O_z(n^{-\eta/2})$。同样无指定点的偶投影及 [最近距离求和](swap.md#双份点数与最近距离) 给 $Z_0=1+O(n^{-\eta})$。由 (5)、$\sqrt N/A=1+O(n^{-1})$，减小 $\kappa$ 即得 (6)。

将 $\sqrt N\,\partial_l p_N$ 再对同对另一枚符号作公平平均，(6) 第二式仍成立。确实 $U_N(p)$ 中出现那一标号的部分，其 $\|\cdot\|_z$ 范数按 (3) 后的近距界至多 $C_z n^{-a}$，公平平均是加权正交投影。全部上盖都是逐中心一致的。用 [高矩式 (4)](fair.md#公平表的正负矩)，对 $2N$ 项先在足够高的固定矩上作并界，故 (6) 左边若改成逐样本误差的最大值，仍在任意固定有限次 $L^q(\gamma_N)$ 下趋零。

## 极限是条件磁化的密度

记 $S_{k+1,X}$ 为磁矩核。对 $x\in\overline B$，在两份公平白噪声上令
$$
 \begin{aligned}
      U(x)&=\sum_{k\ge0}\frac{1}{k!}\,I_k(G_{k,x}),\\
      G_{k,x}((y_1,\lambda_1),\ldots,(y_k,\lambda_k))
        &=S_{k+1,X}(x,y_1,\ldots,y_k)
                         \prod_{\ell=1}^k \frac{b_{\lambda_\ell}(y_\ell)}2 .
 \end{aligned}                                                      \tag{8}
$$
$I_k$ 为对 $B\times\{1,2\}$ 上标准白噪声的对称多重积分，二次等距因子为 $k!$。点对角上随意取值。则在公平表下
$$
           (p_N,U_N)\ \Longrightarrow\ (p_*,U)
                           \quad \text{于 }\mathbb R\times C(\overline B)
                                                                    \tag{9}
$$
并可同时取任意固定有限组光滑窗读数。

核对 (8)–(9)。对固定 $k$、$p\to x$，(4) 的次数 $k$ 系数乘 $N^{k/2}$，在所有位置彼此及与 $x$ 分离的区域，逐固定条带一致趋于 (8) 中的核。由 [分离原格核及真实磁荷](swap.md#双份点数与最近距离) 和 $\sqrt N/A\to1$。只需避开固定有限条带的边界，余下尾带在分离区由体积控制。最近点距小于 $\epsilon$ 时，给所有 $\rho_i$ 的指数从 $s=2\beta$ 提到 $s+a$，至少两点各有 $\epsilon^a$ 的增益。由 (3) 对应的平方费用统一趋零，连续核同样可由摊开取极限或连续积分式控制。全部次数尾由 (3) 的阶乘上盖消去。

对每个保留的低阶核，在分离区域可用光滑函数张量的对称化作二次逼近，各个槽的空间支撑彼此分离。具体先切成直径小于分离距离十分之一的小立方，去掉条带边界附近和立方侧面的薄层，在其余部分用连续模和光滑截断。这样同一逼近在离散的系数平方和与极限混沌平方和都有效。每个张量的无重标号项直接是固定组窗的乘积，离散和连续两侧都无对角修正。故由白噪声柱收敛得 (8) 的各点联合极限，也与 [表密度柱逼近 (3)](channel.md#识别两份报告) 的 $p_N$ 联合。配合 (5) 的紧性得到 (9)，并给 $U$ 所称的 Hölder 版本。

对任一光滑实窗 $f$，将 (8) 按 $x$ 与 $f$ 配对。用白噪声指数测试 $\exp(W(g)-\|g\|_2^2/2)$，按多重积分等距得到
$$
        E_\gamma\!\left[U(f)e^{W(g)-\|g\|_2^2/2}\right]
                =E_X\!\left[X(f)
                       e^{X((b_1g_1+b_2g_2)/2)}\right].
$$
$g$ 为两槽光滑窗，磁指数矩给绝对收敛。右边即 $E[X(f)e^{Y(g)-\|g\|_2^2/2}]$。由固定组窗的矩母函数唯一性，$U(f)$ 是 $X(f)$ 加权的报告边际相对于 $\gamma$ 的密度。又 $p_*>0$ 几乎处处，见 [公平表 (2)](fair.md#公平表的正负矩)。因此 $U/p_*$ 给出条件均值 $M$，在报告真律下看此函数。

## 除以表密度并取最大

由 (5)–(6)，$p_N M_N$ 与 $U_N$ 的一致距离在全部有限次公平矩中趋零。由 (9) 除以 $p_N$，得公平表的 $M_N$ 收敛。以 $p_N$ 重权，由二次矩上盖得真实表收敛。对任意随机函数列 $F_N$ 若 $\|F_N\|_\infty$ 有全部有限次公平矩上盖，则
$$
          E_*\left[\left(\frac{\|F_N\|_\infty}{p_N}\right)^q\right]
             = E_{\gamma_N}\big[\|F_N\|_\infty^q p_N^{1-q}\big]
$$
对 $1\le q<3$ 有共同上盖，由 [负二次矩](fair.md#公平表的正负矩) 和 Hölder。若分子在各有限次公平矩趋零，该式也趋零。公平表中相应指数为 $q<2$。这证明所称的 $M_N$ 矩界。

单独去掉一枚叶时，令 $a$ 为 $p_N$ 关于这枚符号的公平平均，令 $b=\partial_l p_N$。去掉同对两枚时，令 $a$ 对该对一起公平平均，令 $b$ 为 $\partial_l p_N$ 关于另一枚符号的公平平均。两种情况下均有
$$
      E_*[\xi_l\mid\text{保留的符号}]=b/a,\qquad a\ge p_N/4 .
$$
由 (6) 有 $\max_l|\sqrt N\,b-d_l U_N(p)/2|\to0$，在全部固定有限次公平矩中成立。再有 $\max_l|p_N-a|\to0$ 也在这些矩成立。确实一次去一枚时 $|p_N-a|=|\partial_l p_N|$，去一对时用两次这样的差与单枚平均后的差。故由 $p_*>0$，$\max_l|p_N/a-1|\to0$ 依概率成立。比例至多四，结合前段除法估计与稍高的一个 $q$，可在所称的矩内把 $\sqrt N\,b/a$ 一致替换成 $d_l U_N(p)/(2p_N)$。再用 (6) 第一式即得 (1)。

最后沿所给联合子列有
$$
       \max_{p,\lambda}|d_{p,\lambda}-b_\lambda(p)|\to0 .
$$
核对无限窗表。由 GHS 及一次项，$0\le L_L(f_j)\le L^{-3}\sum_x f_j(x/L)\le C r_j^{-7}$，同一上盖传给切线，故可先限于 $r_j$ 有界。此时全体窗在固定支撑上有共同的 $C^1$ 范数上盖，在一致范数内全有界。按 GKS、GHS，非负窗上的格磁荷沿任一非负窗增量非减，且增加量由该增量的格质量控制。确实在取远点比之前，倾斜处与远点的协方差逐站介于零和无场二点之间。对有号差可先取逐站最大，再分别减去。故固定支撑上的一致连续模对所有格相同，极限也继承。用有限网和 [逐固定窗传递](../sewing/determinant.md#单胞的真实磁荷) 即得所需一致收敛。截掉 $r_j>S$ 的规则也不影响结论。

对任一固定 $u\in C(\overline B)$，
$$
       \max_p |b_1(p)-b_2(p)|\,|u(p)|
                      \ \longrightarrow\
             \sup_{j\ge1}\left(|\delta_j|
                         \sup_{x\in\overline{B_j}}|u(x)|\right).
$$
上盖直接成立。下盖在每个固定条带上由网格变密得到，再取上确界。两侧均对 $u$ 一致 Lipschitz，故由 (1) 及 $M_N$ 的紧性得到 (2) 的极限，含二阶矩收敛。

若某个 $\delta_j\ne0$，选 $B_j$ 内非零非负光滑窗 $f$，再选某个 $b_\lambda$ 有正下盖的条带内非零非负光滑窗 $g$。有
$$
          E[M(f)Y_\lambda(g)]
            =\frac12\iint f(x)K_X(x-y)b_\lambda(y)g(y)\,dx\,dy>0.
$$
故该最大值的二阶矩严格正。反之所有差为零时其极限必为零。由 [两种半径恢复](swap.md#两点就可判别) 完成 (2)，含题定的全部实格距和归一化量词。

**尚缺的一步。** $M_N$ 的连续性已经可以跨同一小立方的两枚叶使用。两枚叶的实际磁荷因子 $d_{p,1},d_{p,2}$ 是否相同，仍需证明。令第二类模板多乘一个固定系数的 [限制例](leaf.md#接回完整-c) 仍有同一连续后验场，条件差却能在 (2) 的单位留下严格正极限。
