# 固定谱序权的高斯 Ward 恒等式

**状态**　以下有限维恒等式和条件推论有纸面证明。对 [#63](../../problem.md) 的四次系综，末节所需的误差与截断通量控制仍待证。该方法把单态与逐级扩大的谱块比较，直接处理最坏本征态，计算不要求四次扰动在谱块上的协方差可逆。

## 恒等式

在正宇称空间取 $D=2^{N/2-1}$，$M=\binom N4$，$H=H(J)=\sum_{\alpha=1}^M J_\alpha B_\alpha$，$B_\alpha=M^{-1/2}\Gamma_\alpha$ 用[题面约定](source.md)。证明适用于一般 Hermitian 线性族和标准实高斯系数。以下在单谱开集上用递增本征值 $\lambda_p$ 及其正交归一本征基写矩阵元，指标从 $1$ 到 $D$。

固定 Hermitian 收缩 $A$ 和两个**不依赖 $J$** 的谱序概率向量 $f,g$。令 $a_p=A_{pp}$，$u=f-g$，$x=\sum_p u_p a_p$。取实向量场

$$
 K_{pr}=(\lambda_r-\lambda_p)f_pg_r,\qquad
 X_\alpha=\operatorname{Re}\sum_{p,r} A_{rp}(B_\alpha)_{pr}K_{pr}.
$$

该定义与本征向量相位无关，且 $J\cdot X=0$。记

$$
 C_{pqr}=\sum_\alpha (B_\alpha)_{pq}(B_\alpha)_{qr},\qquad
 L_{pqr}=\frac{(\lambda_r-\lambda_q)(f_p-f_q)g_r}{\lambda_p-\lambda_q}
       +\frac{(\lambda_q-\lambda_p)f_p(g_q-g_r)}{\lambda_q-\lambda_r}.
$$

当 $p=q$ 或 $q=r$ 时约定整个 $L_{pqr}=0$。对任意确定的 $s>0$，有

$$
\begin{aligned}
 \operatorname{div}_{\!\gamma} X
   &=s(x+R),\\
 R&=\operatorname{Re}\sum_{p,q,r}
 A_{rp}L_{pqr}( C_{pqr}/s-\mathbf1_{p=r}),\\
 V&=s^{-1}d x[X]
   =\frac1s\sum_{p\ne q}\frac{u_p-u_q}{\lambda_p-\lambda_q}
       A_{qp}H(X)_{pq}.
\end{aligned}
\tag{1}
$$

这里 $\operatorname{div}_{\!\gamma}X=\sum_\alpha\partial_\alpha X_\alpha-J\cdot X$。右边的 $B_\alpha$ 只出现非对角元。$R$ 仍含 $A_{pp}$ 乘以转移权偏差，故单独控制相干项还不够。

**证明**　写 $P_p$ 为秩一本征投影。对 $\sum_{pr}K_{pr}P_p B_\alpha P_r$ 沿 $B_\alpha$ 求导，取与 $A$ 的迹配对再对 $\alpha$ 求和。由

$$
 dP_p[T]=\sum_{q\ne p}\frac{P_q T P_p+P_p T P_q}{\lambda_p-\lambda_q},
 \qquad d\lambda_p[T]=T_{pp}
$$

可知 $A_{rp}C_{pqr}$ 前的系数是

$$
 \frac{K_{pr}-K_{qr}}{\lambda_p-\lambda_q}
 +\frac{K_{pq}-K_{pr}}{\lambda_q-\lambda_r}.
$$

第一项在 $p=q$ 时用 $-f_pg_r$，第二项在 $q=r$ 时用 $f_pg_r$。因此任一相邻重复时两项相消。其余情形展开即 $L_{pqr}$。对 $p=r$ 有 $L_{pqp}=f_pg_q-f_qg_p$，求和给出 $x$。再对 $\sum_p u_p\operatorname{Tr}(AP_p)$ 求导即得 $V$。若权随能量移动，求导会多出项。

## 导数的标量部分

令 $Z_{pq}=(K_{pq}+K_{qp})A_{pq}/2$，则 $X_\alpha=\operatorname{Tr}(ZB_\alpha)$。在 (1) 中写 $H(X)=sZ+(H(X)-sZ)$。前一项对 $V$ 的贡献为

$$
 V_0=-\sum_{p\ne q}(u_p-u_q) f_p g_q |A_{pq}|^2,\qquad
 |V_0|\le \max_{p,q}|u_p-u_q|\min(\|f\|_\infty,\|g\|_\infty).
\tag{2}
$$

不等式用到 $A$ 每一行、列的模平方和至多为一。若 $f$ 集中于单个指标，$g$ 是包含该指标的 $k$ 元块均匀权，则 $|V_0|\le 1/k$。若 $f,g$ 分别均匀分布在嵌套的 $r,2r$ 元块上，则 $|V_0|\le 1/(2r^2)$。这仅剥离一个可计算的部分。四次系综的映射 $Z\mapsto\sum_\alpha B_\alpha\operatorname{Tr}(ZB_\alpha)$ 秩至多 $M$，不能在整个矩阵空间上用 $s$ 倍恒等映射代换。

## 局部化

取单谱开集上紧支撑的 $C^1$ 函数 $0\le\chi\le1$。给定 $e,v\ge0$ 和 $t>0$，用标准高斯期望定义

$$
 G(t)=\mathbb E\left[\chi(|R|-e)_++t\chi(-V-v)_+
                 +s^{-1}|d\chi[X]|\right].
$$

对 $b>e+tv$ 及 $h=b-e-tv$，有

$$
 \mathbb E[\chi\mathbf1_{\{|x|\ge b\}}]
 \le 2\left[\frac{\exp(-th)}{\mathrm e\,t h}+\frac{G(t)}{h}\right].
\tag{3}
$$

**证明**　令 $(y,Y)=(x,X)$ 或 $(-x,-X)$。将 $\chi\phi(y)Y$ 的高斯散度积分，取 $\phi(y)=\exp(t\min(y,b))$，可由光滑逼近得到相同不等式。用 $0\le\phi'\le t\phi$ 及 $d y[Y]=sV$ 得

$$
 \mathbb E\chi\phi(y)(y-e-tv)\le \exp(tb)G(t).
$$

左边的被积函数在 $y\ge b$ 时至少为 $\chi\exp(tb)h$，负部处处至多 $\exp(t(e+tv))/(\mathrm e\,t)$。两种符号相加即得 (3)。若有一列上述截断，左边收敛且右边有统一上界，也可取极限。这一步没有在简并集合上直接分部积分。

## 全带条件推论

固定 $m$，依次取 $A$ 为前 $2m$ 个 Majorana 的非空偶次 Hermitian 单项式。对每个谱序 $i$，取含 $i$ 的确定嵌套连续指标块，大小依次为 $1,k,2k,4k,\ldots$，到第一次达到 $D\exp(-\sqrt N)$ 为止。这里 $k=\lceil N^{1+\eta}\rceil$，$\eta>0$ 固定，仅作块长使用。每一层 $\ell$ 用相邻两块的均匀权 $f,g$。总比较次数为 $O_m(ND)$。

下列条件足以证明 #63。允许各次比较使用不同的 $s,\chi$，取统一的层参数 $e_\ell,v_\ell\ge0$，设 $c>(\log 2)/2$，

$$
 w_\ell=v_\ell+N^{-8},\qquad
 t_\ell=\sqrt{cN/w_\ell},\qquad
 b_\ell=e_\ell+2\sqrt{cNw_\ell}.
$$

* 在概率趋一的共同事件上，对每个 $|\lambda_i|\le1$ 的 $i$ 及其所有比较均有 $\chi\ge1/2$。
* $\sum_\ell b_\ell=o(1)$，且对上述所有比较求和有 $\sum G(t_\ell)/\sqrt{Nw_\ell}=o(1)$。例如各次 $G(t_\ell)\le \exp(-cN)$ 就足够。

**证明**　(3) 中 $t_\ell h\ge cN$。用并集界及共同事件，得到每个中心带 $a_i$ 与其末块均值之差同时为 $o(1)$。末块均值可用[已核对的球面尾界](source.md)处理。对每个固定 $z>0$，全谱满足 $|a_i|>z$ 的指标数期望至多 $2D\exp[-(N-2m+1)z^2/2]$。除以末块大小趋零，故由 Markov 不等式，所有末块的平均绝对值同时至多 $z+o_{\Pr}(1)$。令 $z$ 任意小。由宇称和局部 Clifford 展开，迹范数缺陷的平方至多为这有限组期望值的平方和。

正宇称单谱几乎必然成立。取所有 $Z_aZ_b$ 的线性组合，以互异的三的幂作系数，能量确定所有两两符号积。整体反号因自旋数为奇数而改变宇称，故判别式不恒为零。空带概率也趋零。写 $\tau$ 为正宇称归一化迹，固定 $j=1,2,3$ 时 $\tau H^{2j}\to(2j-1)!!$ 依概率成立。事实上 Wick 配对中不同对的四元组以 $1-O_j(1/N)$ 的比例两两不交，此时各项迹为一；二阶矩的跨迹配对在同一不交条件下每个迹内都留下非空且非满支撑的 Clifford 单项式，迹为零。其余项的绝对值至多一。于是 $\tau[(I-H^2)(I-H^2/6)^2]\to1/3$，空带上该量非正。

## 缺口

单从 (2) 看，首层 $v=O(1/k)$、其余层 $v=O(r^{-2}+N^{-4})$ 都能满足 $\sum_\ell\sqrt{Nv_\ell}=o(1)$。要使用这一尺度，仍须控制 $V-V_0$ 的负向贡献、$R$ 及 $d\chi[X]$。当前没有证明四次系综满足这些条件。尤其是 $L_{pqr}$ 与 $V$ 仍可能含指数小能隙的倒数。在切口两侧权值不同且第三个能级较远时，分子未必随该能隙缩小。单谱、一般的高概率事件或固定指标的平均估计均不足以支付 (3) 汇总后的通量。

## 辅助高斯方向与切口权

可使一类谱切口权在求导时也避开四次扰动的对角元。取独立的 $h\sim\mathcal N(0,I_M)$，写 $B=H(h)$、$U=[H(J),B]$，并在原本征基中记 $Y_{ij}=U_{ij}=(\lambda_i-\lambda_j)B_{ij}$。以下 $\partial_h$ 表示固定 $h$ 后对 $J$ 沿 $h$ 求导。算符 $U$ 沿此方向恒定，但其本征基矩阵元会变。

**单对切口**　沿该方向取平行相位 $\langle i|\partial_h i\rangle=0$。对 $i\ne j$，

$$
 \partial_h Y_{ij}=\sum_{l\ne i,j} B_{il}B_{lj}
 \left(\frac{\lambda_l-\lambda_j}{\lambda_i-\lambda_l}
       +\frac{\lambda_i-\lambda_l}{\lambda_j-\lambda_l}\right),
 \qquad
 \partial_h |Y_{ij}|^2=2\operatorname{Re}(\overline{Y_{ij}}\,\partial_h Y_{ij}).
\tag{4}
$$

事实上 $\partial_h |i\rangle=\sum_{l\ne i}|l\rangle B_{li}/(\lambda_i-\lambda_l)$。对 $\langle i|U|j\rangle$ 求导后，含 $U_{jj}$ 或 $U_{ii}$ 的项消失，余下即 (4)。切口自身的倒能隙消失，第三个能级仍会引入倒能隙。

**整块切口**　对固定谱序集合 $I,L$，令 $P_I=\sum_{i\in I}P_i$，$z_{IL}=\|P_I U P_L\|_{\rm HS}^2$。有

$$
 \partial_h z_{IL}
 =2\operatorname{Re}\sum_{i\in I,j\in L}\overline{Y_{ij}}
 \left(\sum_{l\notin I}\frac{B_{il}Y_{lj}}{\lambda_i-\lambda_l}
       +\sum_{l\notin L}\frac{Y_{il}B_{lj}}{\lambda_j-\lambda_l}\right).
\tag{5}
$$

将 $\partial_h(P_I U P_L)=(\partial_h P_I)U P_L+P_I U(\partial_h P_L)$ 与 $P_I U P_L$ 作 Hilbert–Schmidt 配对即得。此处求导的是模平方和，不能把每个矩阵元的导数分别仅留块外项。两块不交时，块内的倒能隙全部消失，跨切口的倒能隙一般仍有。单对公式是两块均为单点的情形。

**带权恒等式**　取 $w=w(J,h)\in[0,1]$ 为有限个上述模平方量的 $C^1$ 函数，假设其对这些量的一阶偏导有界。令

$$
 T=\mathbb E_h[w\,hh^{\mathsf T}],\qquad
 \bar w=\mathbb E_h w,\qquad
 X_w=TX,\qquad C^w_{pqr}=\mathbb E_h[w B_{pq}B_{qr}].
$$

在单谱开集上有

$$
 \frac{\operatorname{div}_{\!\gamma}X_w}{s}=\bar w x+R_w+Q_w,
 \quad R_w=\operatorname{Re}\sum_{p,q,r}A_{rp} L_{pqr}
 (C^w_{pqr}/s-\bar w\mathbf1_{p=r}),\quad
 Q_w=\frac1s\mathbb E_h[(h\cdot X)\,\partial_h w].
\tag{6}
$$

因 $h\mapsto h+cJ$ 保持 $U$，$w$ 与 $h$ 沿 $J$ 的高斯分量独立，故 $TJ=\bar w J$，径向项为零。对 $\mathbb E_h[h\,w(h\cdot X)]$ 求散度时，导数落到 $h\cdot X$ 的部分正是 (1) 的证明中两处扰动都取 $B$ 再加权平均；落到 $w$ 的部分由 (4)、(5) 及链式法则给出。单谱开集的紧子集上被积函数和导数有关于 $\|h\|$ 的多项式控制，可以交换求导和期望。

令 $V_w=s^{-1}dx[X_w]$。在 (3) 左边以 $\chi\bar w$ 替换 $\chi$，右边以

$$
 G_w(t)=\mathbb E\left[\chi(|R_w+Q_w|-e\bar w)_+
   +t\chi(-V_w-v\bar w)_++s^{-1}|d\chi[X_w]|\right]
$$

替换 $G(t)$，同一证明成立。$(6)$ 与 $V_w$ 都只需非对角扰动；额外的紧支撑截断 $\chi$ 未获这一消去。若 $w$ 在 $|Y_{ij}|$ 低于给定正阈值时为零，则固定 $N$ 下相应能隙趋零会使 $\bar w$ 趋零，因为 $|B_{ij}|\le\|h\|$。因此仍须证明各目标指标有足够的权覆盖，并估计 $Q_w$、加权误差和剩余截断通量。整块模平方有下界也不保证每一对的能隙都有下界。
