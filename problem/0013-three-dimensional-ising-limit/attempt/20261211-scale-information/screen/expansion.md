# 固定次数的格边多项式逼近整份似然

ising-c4-04，Lacia。采用 [三边组集中 (1)](cluster.md)、[有限盒似然 (1)–(2)](likelihood.md) 和其余候选输入，单位、报告域不变。以下给出只读有限阶格边矩和实际报告的逼近。取极限时先固定多项式次数。没有在有限 $R$ 时对无穷级数作收敛假设。

## 读数

写 $U=Y_s/\sqrt s$，$A=K_2,K=K_4$ 为格边信号的累积量。对任意向量 $y$ 令 $\mathcal W_n(y)$ 为下式在 $z=0$ 的 $n$ 阶导数，
$$
           \exp\big\{z\cdot y-\tfrac12 z\cdot(I+sA)z
                                       -\tfrac{s^2}{24}K[z^{\otimes4}]\big\}.
$$
这是逐阶定义。$E_{\mathbb P_s}\mathcal W_n(U)=s^{n/2}T_n$，$T_n$ 见 [三边组稿](cluster.md#张量与结论)。令
$$
         G_{R,M}=\sum_{n=0}^{3M}\frac{s^{n/2}}{n!}\,
                                      T_n[\mathcal W_n(U)] .
$$
在 $D$ 上令 $p=d\mathcal L(Z)/d\gamma$，$Z=\sqrt t\,X+W$，$t=I_3u$。写
$$
       p^{(M)}(z)=\sum_{m=0}^{M}
               \frac{t^{m/2}}{m!}\mu_m^X[:z^m:_I],
$$
其中每一项为标准白噪声下的多重 Wiener 积分。在实际报告律下也有定义，因为 $p$ 相对白噪声绝对连续。$p^{(M)}\to p$ 在 $L^2(\gamma)$ 中成立，见 [有限盒白报告](../posterior.md#盒内逐站报告)。

对每个固定的 $M$，有
$$
 \begin{array}{rll}
  \mathbb P_s:\quad&
       (Z_R,\log(d\mathbb P_s/d\mathbb Q_s),G_{R,M})
            \ \Longrightarrow\ (Z,\log p(Z),p^{(M)}(Z)),\\
  \mathbb Q_s:\quad&
       (Z_R,\log(d\mathbb P_s/d\mathbb Q_s),G_{R,M})
            \ \Longrightarrow\ (W,\log p(W),p^{(M)}(W)).
 \end{array}                                                        \tag{1}
$$
两律、$Z_R$ 如 [似然稿 (1)–(2)](likelihood.md)。令 $\mathrm{clip}_B(g)=\min(B,\max(g,0))$。则
$$
 \boxed{\quad
    \lim_{B\to\infty}\limsup_{M\to\infty}\limsup_{R\to\infty}
       E_{\mathbb Q_s}
             \left|\frac{d\mathbb P_s}{d\mathbb Q_s}
                                 -\mathrm{clip}_B(G_{R,M})\right|=0 .
    \quad}                                                          \tag{2}
$$
(2) 不需预知所取切线，$s^3\ell_R$ 在任一紧正区间内都可使用。将读数和显式参考律相乘，由 (2) 可在总变差下逼近整份实际格边报告。

## 多项式的均方上盖

每个固定 $n$，对任意确定表 $B$，
$$
              \|B[\mathcal W_n(U)]\|_{L^2(\mathbb P_s)}
                            \le C_n\|B\|_{\rm HS}.                  \tag{3}
$$
将两个生成函数相乘再取期望，按累积量展开。跨越两份指标的每块展平矩阵算子范数有界，二元块为 $I+sA$，四元块为 $s^2 K$，$j\ge6$ 元块为 $s^{j/2} K_j$，用 [反向稿 (3)–(4)](reverse.md#静态高阶矩)。未跨越两份的块只可能有 $j\ge6$ 枚标号，它的 Hilbert–Schmidt 范数同样有界。把这种块视为一个方向维数为一的矩阵，仍可对每份分拆取矩阵张量积得到 (3)。

同理对固定 $m$ 和对称的连续场核 $F\in L^2(D^m)$，
$$
              \| F[:Z^m:_I]\|_{L^2(\mathcal L(Z))}
                                    \le C_m\|F\|_2.                 \tag{4}
$$
在白噪声上用 $p\in L^2(\gamma)$ 和 Cauchy，再用该固定次 Wiener 积分的四次上盖。后者可从两份积分乘积按跨配对数展开得到，每份收缩表的二次范数至多 $\|F\|_2^2$，再用各阶正交与等距公式。

## 用互相分离的窗作计算

采用 [三元组映射](cluster.md) $\mathcal J_{m,R}$。先证在实际报告律下，对任意对称 $F\in L^2(D^m)$，
$$
      \frac{(\mathcal J_{m,R} F)[\mathcal W_{3m}(U)]}{(3m)!}
                   \ \Longrightarrow\
                   \frac{I_3^{m/2}}{m!} F[:Z^m:_I] .                \tag{5}
$$
收敛可与 [似然稿 (2)](likelihood.md) 的实际律结论联合取。由该映射的有界性和 (3)–(4)，只须取 $F$ 为 $f_1\otimes\cdots\otimes f_m$ 的对称化，$f_i$ 光滑紧支，且支撑两两相隔正距。确实先以边长趋零的网格近似，舍弃至少两槽落在同格的集合，其二次质量由近对角绝对连续性控制。剩余各格胞取紧内容易得到这种逼近。

把每组三边的磁荷表截在直径 $J$，由 [三边组 (3)](cluster.md#三元组映射的范数) 前的误差界和 (3)，代价对 $R$ 一致趋零。对固定 $J$，每组只读相应支撑的 $O_J(1)$ 格距邻域。在 $\mathcal W_{3m}$ 中可逐组取 $\mathcal W_3$ 再相乘，误差以均方根计趋零。理由如下。

由生成函数相除，差的每一项至少含一份跨组二槽或四槽收缩，其他槽保留多项式。若用剩余槽上的共同 $\mathcal W$ 表示乘积，这些收缩表为 $I+sA$ 或 $s^2 K$，只取跨组指标。两组间至少有 $cR$ 的格距。故跨组表的 Hilbert–Schmidt 范数分别至多
$$
        C s R^{3/2} B_R/R^2\lesssim g_R^{4/3}\to0,\qquad
        C s^2 R^{3/2} B_R/R\lesssim g_R^{2/3}\to0 .
$$
第一式因单行 $A$ 尾部上盖，第二式用 [静态四阶 (1)](tree.md)。固定分拆和窗的确定三边组表有一致 Hilbert–Schmidt 上盖。沿各个互不重复的槽用这些小范数表收缩，再对剩余多项式用 (3)，得到所述均方误差。

写 $\mathsf A_J$ 为截断表。对每个单窗，$1/6$ 乘该组三槽读数，即
$$
       \frac{1}{6R^{3/2}} C_R(f,\mathsf A_J)[\mathcal W_3(U)],
$$
其中 $C_R$ 如 [反向热方程 (9)](reverse.md#在四次势下看三次统计量)，用逐格胞平均或点值的误差由 (3) 趋零。该读数等于 [似然稿 (13)](likelihood.md#读出白噪声) 中 $H_s(f,\mathsf A_J)$ 除以 $(s^3\ell_R)^{1/2}$。由该式，先送 $R\to\infty$ 后送 $J\to\infty$，单窗读数联合趋于 $\sqrt{I_3}\,Z(f)$。与似然及 $Z_R$ 的联合辨认可先在每个固定 $J$ 加入这些窗，再用共同表空间噪声下的二次收敛。等价地，取充分慢的对角截断时同时纳入所用的固定表与窗。

所有分拆数为 $(3m)!/(6^m m!)$，前述单窗已含因子 $1/6$。因此分组相乘后留下 $1/m!$。各窗分离，所以白噪声 Wick 乘积在这组窗上等于普通乘积。得到 (5)。

## 由固定次数到全报告

对 $G_{R,M}$ 的每一项用 (3) 及 [三边组 (1)](cluster.md)。除常数项外，非零极限只可能来自 $n=3m$ 且 $m\ge2$ 为偶数。把 $s^{3m/2}T_{3m}$ 换成 $u^{m/2}\mathcal J_{m,R}\mu_m^X$，再用 (5) 即得 (1) 第一行。按 [似然稿 (11)–(15)](likelihood.md#唯一确定余下的似然)，实际律下 $d\mathbb Q_s/d\mathbb P_s$ 一致可积且联合趋于 $p(Z)^{-1}$，故换测度得 (1) 第二行。

参考律下似然比是非负量，在 (1) 中的极限是 $p(W)$，两者均值均为一，故该比值一致可积。固定 $B,M$，(2) 中期望的极限正是 $E_\gamma|p(W)-\mathrm{clip}_B(p^{(M)}(W))|$。先送 $M\to\infty$ 用 $L^2(\gamma)$ 收敛，再令 $B\to\infty$ 即得 (2)。若 $s^3\ell_R$ 仅在紧正区间内，先抽出场切线和强度极限。上述有限阶的白噪声尾部在极限族上一致，因为取强度上端两倍时固定盒的密度二次上盖一致，所以截至 $M$ 的平方误差有 $C 2^{-M}$ 上盖。$p$ 截在 $B$ 的一次尾部也由共同二次上盖控制。故仍有 (2)。

(2) 的截断只用来控制参考律下过大的多项式值。这里未证明有限 $R$ 上直接求和到无穷次是正确步骤，也没有从固定阶极限推出跨格距唯一性。
