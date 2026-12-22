# 多质量高斯流的统一谱渐近

[题面](../../../problem.md)固定体理论，比较同一归一化下的两个端点。这里处理有限个实自由标量的齐次、无导数二次边界耦合。允许不同质量、不同量子化和额外的局域三维共形标量。结论有两层。

* 对任意有限个正半定系数矩阵，端点常数由两组秩决定。大球极限中的余项在完整谱和内趋零，包括权重简并、矩阵降秩和局域对数共振。末节另对一个具体圆墙实现核对两次短程极限。
* 对两种动能幂的混合，以及最高、最低幂矩阵均正定且中间幂足够弱的任意混合，给出从 UV 到任意尺度的单侧界。后者包括不能同时合同对角化的例子。一般多幂的单侧界仍待证明。

单场与混合例的物理背景见 [Hartman–Rastelli](https://arxiv.org/abs/hep-th/0602106)、[Giombi–Klebanov，第 3 节](https://arxiv.org/pdf/1409.1937#page=12)、[Bashmakov 等，附录 A](https://arxiv.org/pdf/1603.00387#page=13)、[Scardino，第 VI.1 节](https://arxiv.org/html/2608.02447v3#S6.SS1)。这里保留保证欧氏高斯稳定的符号。已有的[多质量秩论证](https://github.com/TheorySwampland/ads-boundary-flow/blob/b38f4039355b664e14c8ad4c2687880e6c3a895c/research/ads4-boundary-f-inequality/work/gaussian-route.md)识别了正质量矩阵的逐模主项。下文补上大半径与谱求和的交换问题，并允许标准量子化的混合。

## 物理核与范围

取 $n=\ell+1=1,2,\ldots$，简并度为 $n^2$。记

$$
k_q(n)=\frac{\Gamma(n+(1+q)/2)}{\Gamma(n+(1-q)/2)},\qquad
0\le q\le2,\qquad k_0=1,\quad k_2=n^2-\frac14 .
$$

考虑 $r$ 个实积分变量组成的列 $X$，在球面半径 $R$ 上的二次型为

$$
M_n(R)=\sum_{q\in\mathcal Q} R^{-q}k_q(n)B_q,
\qquad B_q=B_q^T\succeq0,\qquad \sum_q B_q\succ0 ,
\tag{1}
$$

其中 $\mathcal Q\subset[0,2]$ 有限，矩阵与 $n,R$ 均无关。可把矩阵写成 $B_q=V_q^TV_q$，理解成把直和上的各个标量核拉回同一个变量空间。所有量纲数值使用同一固定单位。这里只对符合题面物理条件的实现声称端点结论。谱渐近本身则对 (1) 的全部矩阵成立。

具体实现如下。

* $0<q=2\nu<2$ 的一行 $v$ 表示一个自由体标量，$m_{\rm eff}^2L^2=\nu^2-9/4$。令其领先边界值为 $vX$。积分掉给定边界值的体内部后，作用量贡献 $R^{-q}k_q(n)|vX|^2/2$，正归一化已吸收入 $v$。其符号可由平面正则解的次领先系数比 $2^{-2\nu}\Gamma(-\nu)|p|^{2\nu}/\Gamma(\nu)$ 与作用量因子 $-\nu$ 核验。固定边界值的体行列式不依赖 $X$，同一体理论中相对消去。
* UV 备用量子化的积分变量本身给出一行。标准量子化的算符 $\widehat O_+$ 与已有变量线性耦合时，相应领先值被设为该线性组合，故再加一个正半定行贡献。若 $X_i$ 的 UV 动能幂为 $q_i$，则 $\dim X_i=(3-q_i)/2$，$\dim\widehat O_+=(3+q)/2$。严格相关的 $X_i\widehat O_+$ 要求 $q_i>q$。由此产生的局域质量接触项纳入实际指定的质量矩阵。
* $q=2$ 表示额外局域三维共形标量。$q=0$ 描述任意正半定质量矩阵，亦即变量之间的非负二次势。对 $q_i,q_j>0$，$X_iX_j$ 都严格相关。标准与标准的乘积不属于此类严格相关扰动。无动能且只以 $q=0$ 出现的辅助方向可先高斯消去。
* 平面上 (1) 的符号为 $\sum_q (p^2)^{q/2}B_q$。负质量方向会在 $p\to0$ 时破坏正定性。对于 (1)，任一非零实动量上它正定。在复 $p^2=z$ 上半平面，每个非恒定幂虚部为正，故矩阵符号可逆，其逆的虚部半负。由此可以检查边界高斯协方差的正谱性质。这个检查不代替对联合体边界系统的物理条件。

计算中不对两个端点分别重置积分测度。相同正矩阵合同变换只带来逐模常数，其实球面有限部为零。固定点处的等权旋转可视作在具有相同核的一组场内固定一次基底，不能把端点的角态单独归一到一。未涵盖独立线性源、与动能无关的流上曲率形变、带导数的物理二次耦合或非高斯作用。

## 端点秩公式

把所有 $V_q$ 的行合并为一个满列秩矩阵 $V$。对 $I\subseteq\mathcal Q$，记 $r(I)$ 为对应行的张成维数，也等于 $\operatorname{rank}\sum_{q\in I} B_q$。定义

$$
m_q^+=r([q,2])-r((q,2]),\qquad
m_q^-=r([0,q])-r([0,q)).
\tag{2}
$$

区间均与 $\mathcal Q$ 取交。两列重数各自之和为 $r$。上标 $+$ 表示最大权基底即 UV，$-$ 表示最小权基底即 IR，与单场标准或备用量子化的常用正负号无关。设

$$
A(\nu)=\frac\pi{24}\int_0^\nu y(1-4y^2)\tan(\pi y)\,dy ,
\qquad 0\le\nu\le1 .
$$

在 $y=1/2$ 连续延拓。对 (1) 的相对行列式有

$$
\boxed{\displaystyle
\Delta F=\sum_{q\in\mathcal Q}(m_q^+-m_q^-)A(q/2)\ge0 .}
\tag{3}
$$

证明分为代数、求和和标量归一化三步。

### 极端基底

Cauchy–Binet 给出精确的有限和

$$
\det M_n(R)=\sum_{J} d_J R^{-Q_J}\prod_{i\in J}k_{q_i}(n),\qquad
Q_J=\sum_{i\in J}q_i,\quad d_J=(\det V_J)^2>0 .
\tag{4}
$$

$J$ 只遍历 $r$ 个独立行构成的基底。每个基底中权重大于等于 $q$ 的行数至多 $r([q,2])$。按权重从大到小选取增加秩的行，能同时实现所有上界。权重总和是这些截尾计数对阈值的积分，所以每个最大权基底都同时实现这些上界，重数恰为 $m_q^+$。反序得到 $m_q^-$。因此并列的极端基底具有完全相同的动能乘积，即使不同非极端基底可能有相同总权而不同的单个权重。

这也说明物理上的端点分解。按降序处理 $V_q$，在该权重的行空间中对更高权行张成空间取商。在等权的场内做正交旋转，使只有 $m_q^+$ 行在该商中独立并张成像，其余行都属于更高权张成空间。选中的行构成变量的可逆坐标。其余非零行只混合更高权变量，耦合严格相关。按升序做同一处理，就得到低能端独立坐标与只含更低权变量的行。将每个独立坐标按其动能幂在单位球上缩放后，后一类行的系数在 $R\to\infty$ 时以正次幂衰减。权重零的独立方向只留局域无传播高斯积分。这个逐模陈述还不能代替下面的行列式估计。

对每个阈值，最大权基底的截尾计数不少于最小权基底。$A(0)=0$，$A$ 在 $[0,1]$ 上严格递增，因此 (3) 右边非负。等号当且仅当两组重数一致，此时每个基底的权重多重集都相同，(4) 中只有一个动能乘积。若 (1) 来自实际的耦合流，仍不据此对其他理论的等号作结论。

## 统一大半径渐近

记 $Q_\pm=\sum_q q m_q^\pm$，$D_\pm=\sum_{Q_J=Q_\pm}d_J$，并取最大权主项

$$
M^+_{\det,n}(R)=D_+R^{-Q_+}\prod_q k_q(n)^{m_q^+},\qquad
L_n(R)=\log\frac{\det M_n(R)}{M^+_{\det,n}(R)}.
$$

用共同解析权重规定谱有限部

$$
W_{\rm rel}(R)=\frac12\operatorname{FP}_{s=0}
(\mu R)^s\sum_{n\ge1} n^{2-s}L_n(R),\qquad \mu>0 .
\tag{5}
$$

这是流减 UV 的 $-\log Z$。若所有基底同权，则 $L_n=0$，以下只讨论 $Q_+>Q_-$。令

$$
\delta_- = \min_{Q_J>Q_-}(Q_J-Q_-),\qquad
\delta_+ = \min_{Q_J<Q_+}(Q_+-Q_J).
$$

对任意固定 $0<\delta<\min(1,\delta_-)$，有

$$
W_{\rm rel}(R)=C_3R^3+C_1R+
\sum_q(m_q^--m_q^+) A(q/2)+O(R^{-\delta}).
\tag{6}
$$

删去前面两个局域幂即可读出 (3)。误差在任意固定次数 $D=R\partial_R$ 作用后仍满足同一界。常数可以依赖给定的数据，未要求当耦合退化或质量趋于简并时误差常数统一。

### 分出两项高频符号

由 [Gamma 比的 Stirling 展开](https://dlmf.nist.gov/5.11#iii)，

$$
\psi_q(n):=\log k_q(n)-q\log n
=\frac{c_q}{n^2}+O(n^{-4}),\qquad
c_q=\frac{q(1-q^2)}{24}.
$$

两个 Gamma 参数之和为一，故对数中 $n^{-1},n^{-3}$ 项为零。置 $x=n/R$，

$$
Z(x)=\sum_J d_J x^{Q_J},\quad
w_J(x)=d_Jx^{Q_J}/Z(x),\quad
c_J=\sum_{i\in J}c_{q_i},\quad
c_\pm=\sum_q m_q^\pm c_q.
$$

由 (4) 有

$$
\begin{aligned}
L_n(R)&=H(x)+n^{-2}G(x)+E_n(x),\\
H(x)&=\log Z(x)-\log D_+-Q_+\log x,\\
G(x)&=\sum_J w_J(x)c_J-c_+,\\
E_n(x)&=\log\sum_J w_J(x)\exp\left(\sum_{i\in J}\psi_{q_i}(n)\right)
-\sum_qm_q^+\psi_q(n)-n^{-2}G(x).
\end{aligned}
\tag{7}
$$

正权重 $w_J$ 落在紧单纯形上。对 $\log\sum w_J e^{z_J}$ 在 $z_J=0$ 处作一次 Taylor 展开，二阶余项为 $O(\|z\|^2)$，对单纯形的任意固定阶切向导数亦然，因为在紧集上各偏导有界。有限多个小 $n$ 可增大常数吸收。由 $(x\partial_x)w_J=w_J(Q_J-\sum_K w_K Q_K)$，因此

$$
\sup_{x>0}|(x\partial_x)^j E_n(x)|\le C_j n^{-4}.
$$

在 $x\downarrow0$，$w_J$ 以 $O(x^{\delta_-})$ 趋于最小权各行列式的归一权重，正阶对数导数也以同样速度消失。故

$$
E_n(0)=\sum_q(m_q^--m_q^+)\big(\psi_q(n)-c_q/n^2\big),\qquad
|E_n(x)-E_n(0)|\le C n^{-4}\min(1,x^{\delta_-}).
$$

这就给出 $\sum n^2 E_n(n/R)=\sum n^2 E_n(0)+O(R^{-\delta})$，因为 $\sum n^{-2+\delta}<\infty$。同样可对余项求固定次对数导数。这里的 $n^{-4}$ 控制同时包含 $n\ll R$、$n\asymp R$ 与 $n\gg R$。

### 两项 Mellin 求和

写 $H_2=H,H_0=G$，$\widehat H_j(z)=\int_0^\infty H_j(x)x^{z-1}dx$。二者在无穷远为 $O(x^{-\delta_+})$。原点展开为

$$
H_2(x)=a\log x+b+O(x^{\delta_-}),\quad
H_0(x)=c+O(x^{\delta_-}),\quad
a=Q_--Q_+,\quad b=\log(D_-/D_+),\quad c=c_--c_+.
$$

这些估计适用于各固定阶对数导数。两端均由有限个实幂比的几何级数与对数级数展开，正幂差的有限生成加法半群在有界区间只有有限个值。故 Mellin 变换在 $0<\operatorname{Re}z<\delta_+$ 收敛，并可亚纯延拓至所需的任意有限条带。在原点的主部分别为 $-a/z^2+b/z$ 与 $c/z$。在竖直方向上沿避开极点的固定条带快速衰减。具体可给两端的有限渐近项乘光滑截断后减去，对余项用 $x\partial_x$ 分部积分。被减去的幂或幂乘对数在作用适当的 $x\partial_x-\alpha$ 若干次后仅剩紧支撑函数，故也有同样的竖直衰减。

取 $0<\eta<\min(1,\delta_+)$。在 $\operatorname{Re}s>j+1-\eta$ 时，Mellin 反演给出

$$
\sum_{n\ge1} n^{j-s}H_j(n/R)
=\int_{\operatorname{Re}z=\eta}
\widehat H_j(z)R^z\zeta(z+s-j)\frac{dz}{2\pi i}.
$$

继续到 $s=0$ 附近，$\zeta$ 的极点 $z=j+1-s$ 从积分线左侧移向右侧。在原线上积分之外要加 $R^{j+1-s}\widehat H_j(j+1-s)$。符号可通过先将积分线右移一个足够小的距离，使移动极点落在两线之间，再移回原线来核对。之后该等式按亚纯延拓成立，即使移动极点和 $\widehat H_j$ 的正实极点相遇。乘上 $(\mu R)^s$ 后，这一项贡献

$$
R^{j+1}\operatorname{FP}_{s=0}\mu^s\widehat H_j(j+1-s).
\tag{8}
$$

它没有 $R^0$ 或 $R^{j+1}\log R$ 余项。现在将原积分线左移至 $\operatorname{Re}z=-\delta$，只跨过原点。由竖直衰减，剩余积分为 $O(R^{-\delta})$，乘任意固定多项式 $z^k$ 后仍然如此。两项在原点给出的留数为

$$
\begin{aligned}
j=2:&\quad (b-a\log R)\zeta(-2)-a\zeta'(-2)=-a\zeta'(-2),\\
j=0:&\quad c\zeta(0).
\end{aligned}
$$

加上 (7) 的绝对可和余项并乘 $1/2$，常数正好是 $\sum_q(m_q^--m_q^+)\mathcal A_q$，其中

$$
2\mathcal A_q=-q\zeta'(-2)+c_q\zeta(0)
+\sum_{n\ge1}n^2\big(\psi_q(n)-c_q/n^2\big).
\tag{9}
$$

并列极端基底的系数 $D_\pm$ 不进入常数。这里使用 $\zeta(-2)=0$ 的位置是在统一估计之后。

### 同一调节中的标量常数

为排除谱有限部与单场公式归一化不同，直接验证 (9)。按 $q=2y$ 写 $a=1/2+y,b=1/2-y$，以下 $\Psi$ 为 digamma 函数。式 (9) 对 $y$ 可逐项求导，$2\mathcal A_{2y}$ 的导数等于

$$
\operatorname{FP}_{N+1/2\to\infty}
\sum_{n=1}^N n^2\big[\Psi(n+a)+\Psi(n+b)\big].
$$

这里有限部取变量 $T=N+1/2$ 展开中的常数。两种有限部一致是因为被求和项为 $2n^2\log n+\partial_y c_{2y}+O(n^{-2})$，前两项的中点 Euler–Maclaurin 常数分别为 $-2\zeta'(-2)$ 和 $(\partial_y c_{2y})\zeta(0)$。也可在 $s=0$ 附近对 $\sum_{n\le N}n^{2-s}$ 的中点展开求导，非恒定项次幂为 $3-s-2j$，在 $s=0$ 不出现零次幂。

写 $P_n=n(n+1)(2n+1)/6$。分部求和给

$$
\sum_{n=1}^N n^2\Psi(n+a)=P_N\Psi(N+1+a)-\sum_{j=1}^N\frac{P_j}{j+a}.
$$

把 $a,b$ 两式相加。右边第一项用 $P_N=(T^3-T/4)/3$ 和

$$
\Psi(T+1+y)+\Psi(T+1-y)
=2\log T+T^{-1}-(y^2+1/6)T^{-2}+y^2T^{-3}+O(T^{-4})
$$

得到常数 $(y^2-1/4)/3$。第二项的被求和式分解为

$$
\frac{P_j}{j+a}+\frac{P_j}{j+b}
=\frac23(j^2+j+y^2)
+\frac{y(1/4-y^2)}3\left(\frac1{j+a}-\frac1{j+b}\right).
$$

前一部分的常数为 $-1/12-y^2/3$，后一部分的括号求和为 $\Psi(1+b)-\Psi(1+a)=-\pi\tan(\pi y)+2y/(1/4-y^2)$。相减即得

$$
\frac{d}{dy}(2\mathcal A_{2y})=\frac\pi{12}y(1-4y^2)\tan(\pi y).
$$

在 $y=1/2$ 取可去奇点的极限。因 $k_0(n)=1$，$\mathcal A_0=0$，故 $\mathcal A_q=A(q/2)$。这也验证了 (6) 的符号与系数。

### 局域含义与共振

式 (5) 选用半径 $R$ 上的正二阶算子 $-\nabla^2+\mathcal R/6$ 的逆复幂作为公共谱权重，其本征值为 $n^2/R^2$。在此可以直接核验与光滑热截断的差异。给和式乘 $\exp[-(n/(\Lambda R))^2]$ 后，Mellin 反演的被积函数为

$$
\tfrac12\Gamma(s/2)(\Lambda R)^s
\sum_{n\ge1} n^{2-s} L_n(R),
$$

此处未计实标量行列式外面的 $1/2$。对固定 $R$，(7) 在 $n\to\infty$ 的前两项分别由 $x^{-\alpha}$ 和 $n^{-2}x^{-\alpha}$ 组成，$\alpha>0$ 来自权重差的有限和。相应极点在 $s=3-\alpha$ 和 $s=1-\alpha$。正极点只产生 $R^3$ 与 $R$ 乘截止的幂。$\alpha=3,1$ 分别对应这两项的对数共振。若 $\sum n^{2-s}L_n=h_{-1}/s+h_0+O(s)$，热截断的零极点贡献为

$$
h_0+h_{-1}\big[\log(\Lambda R)-\gamma_{\rm E}/2\big].
$$

式 (5) 使用 $h_0+h_{-1}\log(\mu R)$，两者之差仍只含 $R^3,R$。有限多个权重差在同一指数相遇时系数相加，固定 $R$ 的符号中没有 $\log n$，不会生成更高重的共振。特别不能在固定 $R$ 时把 $h_{-1}\log R$ 单独丢弃。在大 $R$ 极限，(8) 已把其与其他部分配对。

同一论证表明 $W_{\rm rel}\to0$ 于 UV。在 (4) 提出最大权主项后，剩下 $1+\sum_J a_J(n)R^{Q_+-Q_J}$，非零幂差至少为 $\delta_+$，$a_J(n)=O(n^{-(Q_+-Q_J)})$。对小 $R$ 一致展开对数到 $(k+1)\delta_+>3$，余项绝对可和，有限项只给严格正幂的 $R$ 或该幂乘 $\log(\mu R)$。所有这些项均趋零。

这里采用同一高斯测度上的逐模行列式比，没有把若干独立正则化的算子行列式相乘。应用到原题时，先在固定墙去掉常规体 UV 调节，再去径向墙，最后才取大 $R$。末节核对了一个具体圆墙实现与 (5) 的相容性。若实现采用其他物理边界项，必须确认其重整化核确为 (1)。本计算不把改变该核的边界项视为方案自由。也可直接在两端正交分解后，对独立体场用标准与备用量子化的相对实行列式，对保留的局域场用三维共形标量行列式。两端的直接结果与 (6) 完全相同。在题设的局域规范下，纯几何实项不能再改变这两个端点的常数。

### 包含三种非零幂的例子

取 $0<a<c<2$ 和向量 $e_1,e_2$。用 $B_2=e_1e_1^T$ 表示局域标量 $\chi$，$B_c=e_2e_2^T$ 表示备用量子化的体场边界值 $Y$，$B_a=vv^T$，$v=(g,h)^T$，表示与标准量子化体场耦合的 $g\chi+hY$。再取质量矩阵 $B_0=ww^T$，$w\ne0$。若 $g h\ne0$，前面三个二次型不能用同一次可逆合同变换对角化，因为三个不同的一维行方向不可能同时落在两条坐标轴上。UV 重数为 $2,c$ 各一次。

* 若 $w$ 与 $v$ 独立，IR 重数为 $0,a$ 各一次，$\Delta F=A(1)+A(c/2)-A(a/2)$。
* 若 $w$ 与 $v$ 平行，IR 重数为 $0,c$ 各一次，$\Delta F=A(1)$。

两种情形的渐近估计均由 (6) 给出。调节参数固定后再取大球极限，秩跳变附近不主张对混合角一致收敛。

## 两种幂混合的单侧界

设 (1) 只有 $0\le p<q\le2$ 两种幂。先用 $B_p+B_q$ 化为单位阵，再正交对角化 $B_q$，此时 $B_p$ 自动对角。去掉只含单一幂的方向后，每个方向均给出

$$
F(x)=\frac12\sum_{n\ge1}^{\rm ren} n^2
\log\left(1+x\frac{k_p(n)}{k_q(n)}\right),
\qquad d=q-p,\quad s=pq,\quad x=\lambda R^d,\quad \lambda>0.
\tag{10}
$$

这里 $s$ 单指两幂之积，谱调节另记 $z$。令 $D=R\partial_R$，$P=(1-D)(1-D/3)$。以下证明

$$
\boxed{PF(x)<0\quad(x>0).}
\tag{11}
$$

因此两种幂的矩阵流满足 $PW\le F_{\rm UV}$，只要至少有一个实际混合方向便严格。$p=0$ 的论证见[单幂正双迹流](sphere.md#正双迹流的全尺度单侧界)。以下关键是 $p>0$ 时新出现的相邻模一次差，它补偿了二次差估计的损失。

### 相邻模恒等式

记

$$
A_n=n(n+1),\quad M_n=2n+1,\quad t_n=\frac{dM_n}{M_n^2-s},
\qquad u_n=\frac{xk_p(n)}{k_q(n)+xk_p(n)},\qquad \delta_n=u_n-u_{n+1}.
$$

有 $0<d\le2$，$0\le s\le4-2d$，并且 $0<t_n\le2/M_n$。Gamma 递推给出

$$
\left(M_n-\frac{s}{M_n}\right)\delta_n
=d\,(u_n+u_{n+1}-2u_nu_{n+1}).
$$

先取 $3/2<d<2$。乘上 $A_n$ 并求和，取 (5) 的同一有限部，

$$
(3-d)\sum^{\rm ren} n^2u_n
=-d\sum A_nu_nu_{n+1}+\frac{s}2\sum\frac{A_n}{M_n}\delta_n .
$$

这里右边绝对收敛。分部求和若在 $n=N$ 截断，需保留上端的 $O(N^3 u_{N+1})$ 项。因 $u_n=x n^{-d}+O(n^{-2d}+n^{-d-2})$，该项的非衰减部分只有 $N^{3-d},N^{2-d}$，无常数。左边的有限部与解析调节一致，可直接对首项 $n^{2-d}$ 用 Euler–Maclaurin 展开。此区间也无局域对数共振，因而

$$
J=(3D-D^2)F=\frac d4\sum_{n\ge1} A_n\left(d\delta_n^2+\frac{s}{M_n}\delta_n\right).
$$

令 $I_{j,n}(x)=\int_0^x\delta_n(y)^j\,dy/y$，$j=1,2$。由 UV 初值与 $D[(1-D/3)F]=J/3$，

$$
-12PF=\sum_n A_n\left[d(d\delta_n^2-I_{2,n})
+\frac{s}{M_n}(d\delta_n-I_{1,n})\right].
\tag{12}
$$

### 两个望远镜余项

记 $a_{2,n}=A_n$，$a_{1,n}=A_n/M_n$，$g_2(v)=3v^2-2v^3$，$g_1(v)=v$，

$$
c_{j,n}=a_{j,n} I_{j,n}(\infty),\qquad
b_{j,n}=\sum_{i<n} c_{j,i},\qquad
T_{j,n}=a_{j,n}(d\delta_n^j-I_{j,n})
+b_{j,n+1}g_j(u_{n+1})-b_{j,n}g_j(u_n).
$$

因 $b_{j,n}=O(n)$，在当前收敛区间有 $-12PF=\sum_n(dT_{2,n}+sT_{1,n})$。以下对每个 $n$ 证明这个组合为正，允许 $T_{2,n}$ 单独为负。

固定 $n$，简写 $M=M_n,A=A_n,t=t_n,u=u_n,v=u_{n+1},\delta=u-v$。由 $h=2t/(1-t)$ 有 $u=(1+h)v/(1+hv)$，$\delta=hv(1-v)/(1+hv)$，于是

$$
I_{j,n}=\int_0^v\frac{h^j w^{j-1}(1-w)^{j-1}}{(1+hw)^j}\,dw ,
\quad I_{1,*}=2\operatorname{arctanh}t,\quad
I_{2,*}=2(\operatorname{arctanh}(t)/t-1)
$$

其中星号表示上限取一。设

$$
B_1=\frac{1+t}{t}\operatorname{arctanh}t-1,\qquad
B_2=\frac{3(1+t)^2 I_{2,*}}{4t^2}-\frac12 .
$$

则 $I_{j,n}-I_{j,*}g_j(v)\le B_j\delta^j$。$j=2$ 是 [sphere.md](sphere.md) 的式 (6)，只用 $0<t<1$。$j=1$ 时令 $H(v)=B_1\delta-\log(1+hv)+I_{1,*}v$，两端为零。$H'$ 乘 $(1+hv)^2$ 后为

$$
B_1h(1-2v-hv^2)-h(1+hv)+I_{1,*}(1+hv)^2.
$$

在 $v=1$ 取零，在 $v=0$ 等于 $(2+h)I_{1,*}-2h>0$。除以 $1-v$ 后为一次式，故 $H$ 在两端之间非负。用 $g_2(u)-g_2(v)=\delta^2(3/t-2\delta)$ 得

$$
\frac{T_{1,n}}{(A/M)\delta}\ge D_1:=d-B_1-\frac{M b_{1,n}}{A},\qquad
\frac{T_{2,n}}{A\delta^2}\ge D_2:=d-B_2-\frac{3b_{2,n}}{At}.
\tag{13}
$$

### 系数界

记

$$
W_n=\sum_{i<n}\frac1{M_i^2-4}
=\frac{(2M-1)(M-3)}{6M(M-2)} .
$$

由 $\operatorname{arctanh}t=\operatorname{arctanh}(q/M)-\operatorname{arctanh}(p/M)$ 得

$$
c_{1,n}=\frac12\int_p^q\frac{M^2-1}{M^2-z^2}\,dz .
$$

$[p,q]$ 上 $(z^2-1)_+$ 的平均至多为 $[2-d,2]$ 上相同函数的平均。后者为 $3-2d+d^2/3$ 当 $d\le1$，为 $4/(3d)$ 当 $d\ge1$，均不超过 $3-7d/6$。所以

$$
b_{1,n}\le\frac d2\left(n-1+(3-7d/6)W_n\right).
\tag{14}
$$

对二次差，$3I_{2,*}/(2t^2)\le1+3t^2/[5(1-t^2)]$。利用 $d\le2-s/2$ 与 $M\ge3$ 得 $t^2\le(4-s)/M^2$，因为 $1-s/4\le(1-s/M^2)^2$。因此

$$
\frac{6c_{2,n}}{d^2}\le
\frac{1-M^{-2}}{(1-s/M^2)^2}
\left(1+\frac{3(4-s)}{5(M^2-4)}\right).
$$

右边对 $s\in[0,4]$ 为凸函数，去掉正因子的二阶导数分子是 $18M^2-48-6s$。在 $s=0,4$ 的值分别不超过 $1+(8/5)/(M^2-4)$ 与 $1+(47/5)/(M^2-4)$。以弦为上界得

$$
b_{2,n}\le\frac{d^2}6\left(n-1+(8/5+39s/20)W_n\right).
\tag{15}
$$

### 逐模正性

再用正项级数，

$$
B_1\le t+\frac{t^2}{3(1-t)},\qquad
B_2\le t+t^2\left(\frac12+\frac3{10}\frac{1+t}{1-t}\right).
$$

$M=3$ 时两者均不超过 $t+2t^2$，且 $t\le3d/(5+2d)$，从而 $t+2t^2<d$。此时两项 $b_{j,n}$ 为零，结论成立。以下令 $M\ge5$。

由 $M^2-s-dM=(M-q)(M+p)\ge M(M-2)$ 得

$$
\frac{M B_1}d\le
\frac{M^2}{M^2-4+2d}\left(1+\frac d{3(M-2)}\right)
\le\frac{M^2}{M^2-4}\left(1+\frac{(M-4)d}{3(M^2-4)}\right).
$$

另有 $B_2\le t+6t^2/5$，因此

$$
\frac{M B_2}d\le
\frac{M^2}{M^2-s}+\frac{6(2-s/2)M^3}{5(M^2-s)^2}
\le1+\frac{12}{5M}.
$$

最后一步用中项随 $s$ 递减。其导数除以正因子后为 $1-3M/5+(12/5)(2-s/2)M/(M^2-s)\le1-3M/5+24/(5M)<0$。

将这些界与 (14)、(15) 代入 (13)，得到

$$
\frac{M D_1}d\ge\frac{2d}3,\qquad
\frac{M D_2}d\ge\frac34-\frac{13s}{10}.
\tag{16}
$$

给出代数核验以便检查接近两端的系数。第一式左边的下界为

$$
\frac{2M}{M^2-4}
+d\left(\frac{7M(2M-1)(M-3)}{18(M^2-1)(M-2)}
-\frac{M^2(M-4)}{3(M^2-4)^2}\right).
$$

关于 $d$ 仿射，故只验 $d=0,2$。在 $d=2$ 时减去 $4/3$ 后乘 $9(M^2-4)^2(M^2-1)$，写 $z=M-5\ge0$，得到

$$
7362+11889z+7976z^2+2772z^3+524z^4+51z^5+2z^6>0 .
$$

第二式先用 $M^2-s\le M^2$，再用 $M^2W_n/(M^2-1)<1/3$，其下界为

$$
\frac2{M-2}-\frac{12}{5M}
+\frac{7M(2M-1)(M-3)}{15(M^2-1)(M-2)}
-\frac{13s}{10}.
$$

前三项减去 $3/4$ 后乘 $60M(M^2-1)(M-2)$，得到 $432-146z+117z^2+90z^3+11z^4>0$，前三项组成的二次式判别式为负。

若 $D_2\ge0$，则由 (13)、(16) 与 $s>0$ 已得正性。若 $D_2<0$，对 $v\in[0,1]$ 最大化 $\delta$ 得

$$
M\delta\le\frac{Mt}{1+\sqrt{1-t^2}}
\le\frac{25d}{21(1+\sqrt{21}/5)}<\frac{5d}{8}.
$$

由此 $dT_{2,n}+sT_{1,n}$ 除以正因子 $A\delta d/M^2$ 后，下界严格大于

$$
\frac{2sd}3+\frac{5d^2}8\left(\frac34-\frac{13s}{10}\right)>0 .
$$

末一步由 $d\le2-s/2$ 及

$$
\frac58(2-s/2)\left(\frac{13}{10}-\frac{3}{4s}\right)
=\frac58\left(\frac{119}{40}-\frac{13s}{20}-\frac3{2s}\right)
\le\frac58\left(\frac{119}{40}-2\sqrt{39/40}\right)<\frac23
$$

给出。若 $s=0$，则 (16) 直接保证二次差严格为正。

### 延拓至所有正幂差

对固定 $x>0$，重排后的 (12) 右侧在 $0<p<q<2$ 实解析。对实参数的充分小复邻域，$u_n,v=O(n^{-\operatorname{Re}d})$，$\delta=O(tv)$，$t=O(n^{-1})$。由积分式，

$$
I_{j,n}-I_{j,*}g_j(v)=O(t^{j+1}v^j),\qquad
b_{1,n}=d(n-1)/2+O(1),\qquad b_{2,n}=d^2(n-1)/6+O(1).
$$

于是 $T_{j,n}=O(n^{-1-j\operatorname{Re}d})$，局部一致绝对可和。左侧对 $n$ 足够大时展开对数，系数为 $n^{2-kd}(1+b_k/n^2+O(n^{-4}))$ 乘 $x^k$ 和对数的展开常数。解析调节 $z$ 下可能的极点为 $\zeta(z+kd-2)$、$\zeta(z+kd)$ 的极点，$P(kd)$ 在 $kd=3,1$ 的零点保证滤过值实解析。在共振处保留 (5) 的 $(\mu R)^z$ 后，$P$ 作用于 $x^k\log(\mu R)$ 正好给 $P'(kd)x^k$，与可去奇点的值一致。故恒等式从 $3/2<d<2$ 延拓至整个连通区间，并连续到 $p=0$ 或 $q=2$ 且 $d>0$。逐模正性即证 (11)。

这一节实际覆盖可按固定合同基底拆成至多两种动能幂的独立单方向的矩阵。三个以上不可同时合同对角化的矩阵仍有 (3) 与 (6)，上述相邻模论证没有直接给出它们在中间尺度的单侧界。

## 不可同时合同对角化的混合

### 全尺度成立的开集

取固定 $0\le p<q\le2$，$B_p,B_q\succ0$。还允许固定有限多个幂 $p<r_j<q$，对应 $B_{r_j}\succeq0$。则存在 $\varepsilon>0$，使得只要 $\sum_j\|B_{r_j}\|<\varepsilon$，所有 $R>0$ 都有

$$
P W_{\rm rel}(R)<0.
\tag{17}
$$

不需矩阵对易。例子是 $B_2=I_2$，$B_0=\operatorname{diag}(a,b)$，$a,b>0$ 且不相等，$B_r=\eta vv^T$，$v_1v_2\ne0$，$0<\eta$ 足够小。若能同时合同对角化，归一化 $B_2$ 后就是正交对角化，与 $B_0,B_r$ 不对易矛盾。

证明时以固定合同变换使 $B_q=I$。先将所有中间幂矩阵限制在一个有界闭集内。

**红外。** 两个极端系数为 $D_+=1,D_-=\det B_p>0$，最小可能正权重差有与矩阵无关的正下界，因为候选权重多重集有限。故 (7) 的两端估计和 Mellin 余项在此闭集上一致。由 (6) 及其导数估计，$P W_{\rm rel}$ 一致趋于 $r[A(p/2)-A(q/2)]<0$。这里 $r$ 是矩阵维数。

**紫外。** 令 $Y_p=R^{q-p}B_p$，$Y_j=R^{q-r_j}B_{r_j}$。在这些变量的零点附近，$PW_{\rm rel}$ 是实解析函数。事实上，逐模对 $\log\det(I+\sum_i (k_i/k_q)Y_i)$ 作有限次迹幂展开，次数足够高后余项绝对一致可和。各有限项按总幂差 $\alpha$ 乘 $P(\alpha)$，对数共振另给 $P'(\alpha)$，没有剩余的 $\log R$。由 (10)–(13)，关于每个新变量的一次项为 $-c_j\operatorname{tr}Y_j$ 且 $c_j>0$。严格性可直接从 $n=1$ 看出。此时两幂之积 $r_j q>0$，$T_{1,1}$ 被严格正的常数乘 $\delta_1$ 从下控制，$\delta_1/x$ 在 $x\downarrow0$ 有正极限，其余组合逐模非负。于是相对仅有 $p,q$ 的基准流，

$$
P W_{\rm rel}-P W_{\rm base}
=-\sum_j c_j\operatorname{tr}Y_j+
O\left[\left(\|Y_p\|+\sum_j\|Y_j\|\right)\sum_j\|Y_j\|\right].
$$

由 $Y_j\succeq0$，对充分小的 $R$ 该增量非正，且小半径区间可统一选取。基准流由 (11) 严格为负。

**中间尺度。** 剩下的半径区间紧致。由 (7) 及固定 $R$ 的有限次谱减除，$PW_{\rm rel}$ 关于半径和矩阵连续。基准流在紧区间上的最大值严格为负，故充分小的中间耦合保持严格负号。

此证明给出的邻域允许任意有限维的非对易扰动，但不包含下端或上端正定性丧失时的统一界。

### 任意强度的可和表示

下面给出一般多幂下的精确重排。它可将中间尺度的问题转成有限矩阵的逐模不等式，但本重排的每个余项不总是正。

记 $Q=\operatorname{diag}(q_i)$ 作用在 (4) 的全部行组成的空间上，$Q_{\rm u}$ 为按 $m_q^+$ 排列的 $r\times r$ 对角矩阵。令 $\mathscr V_n$ 为 $\operatorname{diag}(R^{-q_i/2}k_{q_i}(n)^{1/2})V$ 的列空间，$m=2n+1$。相邻模有共同的中间子空间 $\mathscr V$ 满足

$$
\mathscr V_n=(I-Q/m)^{1/2}\mathscr V,\qquad
\mathscr V_{n+1}=(I+Q/m)^{1/2}\mathscr V.
$$

这是 $k_q$ 递推的矩阵写法。对任意这样的子空间，按子空间及其正交补分块

$$
Q=\begin{pmatrix}A&B^T\\ B&H\end{pmatrix},\qquad
C=B^TB,\qquad L=B^THB .
$$

定义只依赖子空间的标量

$$
\begin{aligned}
h_m(z)&=2m\operatorname{arctanh}(z/m)-2z,\qquad
T_m(z)=h'_m(z)/z=\frac{2z}{m^2-z^2},\\
I_n(\mathscr V)&=\operatorname{tr}\big[h_m(Q_{\rm u})-h_m(A)-T_m(A)C\big],\\
\Phi(\mathscr V)&=\operatorname{tr}\big[Q_{\rm u}^3-A^3-3AC\big],\qquad
G_n(\mathscr V)=\frac{n-1}{6}\Phi(\mathscr V).
\end{aligned}
$$

对随 $R$ 移动的中间子空间，令 $J_n=D I_n$。则

$$
\begin{aligned}
J_n&=\operatorname{tr}\left[T_m(A)L+
\mathrm dT_m(A)[C]C\right]\ge0,\\
-12P W_{\rm rel}
&=\sum_{n\ge1}\left[
n(n+1)(J_n-I_n)
+G_{n+1}(\mathscr V_{n+1})-G_n(\mathscr V_n)\right].
\end{aligned}
\tag{18}
$$

$I_n,J_n$ 在中间子空间取值。最后一行括号整体为 $O(n^{-1-\delta_+})$，其中 $\delta_+$ 同 (6) 前的定义。若只有一种基底权重，直接取零。这个表达式对任意给定正半定系数成立，无须先把它们对角化。

**微分恒等式。** 取 $\mathscr V$ 的正交标架 $U$，沿 $D$ 方向无内部旋转地输运。因行按 $R^{-Q/2}$ 缩放，$DU=-(1-UU^T)QU/2$。于是 $A=U^TQU$，$C=U^TQ^2U-A^2$ 满足

$$
DA=-C,\qquad DC=(AC+CA)/2-L.
$$

代入定义，利用 $h_m'(A)=AT_m(A)$，得 (18) 第一行与 $D\Phi=3\operatorname{tr}(C^2+AL)$。这里 $T_m(A)=(m-A)^{-1}-(m+A)^{-1}$，故 $\mathrm dT_m(A)[C]$ 为两个正半定矩阵 $(m\pm A)^{-1}C(m\pm A)^{-1}$ 的和。迹的非负性不要求任何矩阵相互对易。

**相邻模代数。** 令 $U_n=D L_n(R)$，$V_n=D U_n$，其中 $L_n(R)$ 是 (5) 前的对数比。把相邻列空间的基底写成 $(I\pm Q/m)^{1/2}U$，直接计算 Gram 行列式与其压缩矩阵，得到

$$
\begin{aligned}
m(L_n-L_{n+1})
&=\operatorname{tr}\left[2m\operatorname{arctanh}(Q_{\rm u}/m)
-2m\operatorname{arctanh}(A/m)\right],\\
U_n+U_{n+1}
&=2\operatorname{tr}(Q_{\rm u}-A)+\operatorname{tr}(T_m(A)C).
\end{aligned}
$$

例如两压缩矩阵的迹为 $\operatorname{tr}A\pm\operatorname{tr}(m\pm A)^{-1}C$，符号 $-$ 对应第 $n$ 模。故 $I_n=m(L_n-L_{n+1})-U_n-U_{n+1}$。置 $W_N=\tfrac12\sum_{n=1}^N n^2 L_n$，有限求和即得

$$
\begin{aligned}
-12P W_N={}&\sum_{n=1}^N n(n+1)(J_n-I_n)\\
&+N(N+1)\left[(2N+1)(U_{N+1}-L_{N+1})
+V_{N+1}-U_{N+1}\right].
\end{aligned}
\tag{19}
$$

**绝对可和性。** 在按降序选定的行坐标下，$\mathscr V_n$ 是图子空间 $\{(x,Z_n x):x\in\mathbb R^r\}$。等权的从属行分量已用正交旋转消去。每个非零下块矩阵元都含 $[R^{q_i-q_j}k_{q_j}(n)/k_{q_i}(n)]^{1/2}$，且 $q_i-q_j\ge\delta_+$，因为用该行替换一个选中行即得另一基底。因此 $Z_n=O(n^{-\delta_+/2})$。共同中间子空间及 $\mathscr V(v)=(1+v Q)^{1/2}\mathscr V$ 在 $|v|\le1/m$ 下也满足此估计。压缩迹可用图坐标的收敛幂级数计算，对 $Z_n\mapsto-Z_n$ 不变，故减去极限后的各个迹为 $O(n^{-\delta_+})$，固定阶 $v$ 导数也如此。

写 $J_* =\operatorname{tr}(C^2+AL)$。从 $h_m,T_m$ 的幂级数得

$$
n(n+1)I_n=\Phi(\mathscr V)/6+O(m^{-2}n^{-\delta_+}),\qquad
n(n+1)J_n=J_*/2+O(m^{-2}n^{-\delta_+}).
$$

$\mathscr V(v)$ 在 $v=0$ 处的导数与 $D$ 方向相反，故 $\Phi(\mathscr V(v))=\Phi(\mathscr V)-3vJ_*+O(v^2n^{-\delta_+})$。取 $v=\pm1/m$ 即有

$$
G_{n+1}(\mathscr V_{n+1})-G_n(\mathscr V_n)
=\Phi(\mathscr V)/6-J_*/2+O(m^{-1}n^{-\delta_+}).
$$

这证明了组合的绝对可和性。

**截尾有限部。** 同时把所有权重改成 $\theta q_i$，$0<\theta\le1$，保持矩阵固定。先取一般的 $\theta$，使有限个正权重差及其半和所生成的正指数乘 $\theta$ 后避开 $1,2,3$。具体只须避开可数集。在 (19) 中加减 $G_{N+1}(\mathscr V_{N+1})$，其与第二行的截尾项均由 $N$ 的整数幂乘至少一个衰减因子构成。由 (7) 或上述图展开，衰减因子的渐近指数是正权重差的非负半整数线性组合再加非负整数。故所有截尾项均无常数。对一般的 $\theta$，$W_N$ 截尾有限部与 (5) 一致，直接将 (7) 展开至绝对可和的余项，再对有限个非共振幂使用 Euler–Maclaurin 即可。因此 (18) 成立。

在每个实 $0<\theta\le1$ 的充分小复邻域中，图展开使用转置及相应的解析 Gram 逆矩阵。由前述估计，(18) 右边仍局部一致绝对收敛，只需将 $\delta_+$ 换为 $\operatorname{Re}\theta\,\delta_+$。左边由与 (12) 相同的局域对数共振处理实解析。因此连续延拓到 $\theta=1$ 即得原式。

**符号边界。** $J_n\ge0$ 本身不足以推出 (17)。例如一个方向由 $1<p<q\le2$ 的两种幂混合，固定 $n$ 再取 $R\to\infty$，(18) 的单个括号趋于

$$
\left[\frac{z^3}{6}-n(n+1)h_m(z)\right]_{z=p}^{z=q}<0.
$$

这是因为方括号内函数的导数为 $z^2(1-z^2)/(2(m^2-z^2))$。两幂情形须用 (12) 的另一种分配才能逐模得正。本节未证明一般强度、不可约多幂的全尺度单侧界。其端点排序已经由 (3) 与 (6) 给出。

## 有限径向墙与球面谱的比较

本节补充 (5) 的物理减除核验。前述大球估计是在已经重整化的球面算子上进行的。这里选取一套具体局域圆墙实现，在固定 $R$ 先重整化墙上的相对高斯行列式，再送墙到无穷远。要控制的是 $n\epsilon/R$ 不小时的径向核，逐模极限不够。结论为在以下实现中，与 (5) 的差只含体积和一次曲率上的局域项。对固定点单行的相同检验给出 (9)，无额外实常数。

### 圆柱坐标与边界值

取单位 $L=1$。以 $h_R=R^2d\Omega_3^2$ 为边界代表，令

$$
ds^2=\frac{d\rho^2+d\Omega_3^2}{\sinh^2\rho},\qquad
z=2R\tanh(\rho/2),\qquad
\rho_c=2\operatorname{arctanh}(\epsilon/(2R)).
$$

下文 $\rho$ 未带自变量时表示 $\rho_c$。题设的圆墙取 $R=1$。对 $0<q=2\nu<2$，记 $b=1/2-\nu$，$a_\nu=-2\nu\,2^{-q}\Gamma(-\nu)/\Gamma(\nu)>0$。将体场分解为 $\phi(\rho')=\sinh\rho'\,w(\rho')$ 乘球谐。正则解满足

$$
w''=\left[n^2+\frac{\nu^2-1/4}{\sinh^2\rho'}\right]w,
\qquad w(\rho')\sim e^{-n\rho'}\quad(\rho'\to\infty).
\tag{20}
$$

取墙面二次系数 $\Delta_-\cosh\rho$，其中 $\cosh\rho$ 是外曲率迹的三分之一，$\Delta_-=3/2-\nu$。将墙值写成 $(R\sinh\rho)^{\Delta_-}\alpha/\sqrt{a_\nu}$。在固定墙值的体场中作高斯配方，外法向为 $-\sinh\rho\,\partial_{\rho'}$，于是相对 $h_R$ 的墙值核为 $R^{-q}k_q^\rho(n)$，

$$
k_q^\rho(n)=\frac{(\sinh\rho)^{1-q}}{a_\nu}
\left[-\frac{w'(\rho)}{w(\rho)}+b\coth\rho\right].
\tag{21}
$$

固定 Dirichlet 涨落相同并在比值中消去。Dirichlet 径向算子的正性也可直接由半直线 Hardy 不等式和 $\nu^2-1/4>-1/4$ 检验。局域三维标量及质量项取 $k_2^\rho=k_2,k_0^\rho=1$，即在墙上以其常数共形因子换回 $h_R$ 的变量。原来的 $vX$ 关系施加在这些归一化的边界值上。变量与墙值之间的幂因子是局域源的尺度换算，不能用其任意重定端点振幅。$R\sinh\rho=\epsilon/(1-\epsilon^2/(4R^2))$，相较于用 $\epsilon$ 换算只多一个有偶幂展开的几何因子。

这是一种共同的高斯缝合约定。有限多个边界变量上的配方是普通 Schur 补，所余迹在墙上用正二阶算子 $-\nabla_{\rm wall}^2+\mathcal R_{\rm wall}/6$ 的热权重 $\exp[-a^2 n^2\sinh^2\rho]$。普通短程调节 $a$ 在固定 $\rho$ 去掉。和 (5) 后的热截断计算一样，其有限部可用公共复权重 $(\mu_{\rm w}/\sinh\rho)^s n^{-s}$ 计算，保留相同的局域对数减除。共同 Dirichlet 体振幅不参与这个权重选择。若用另一局域协变实现，需满足题设的同一物理边界条件和局域方案约束。下文只比较这个具体墙核及其相对谱迹。

### 两个一致展开

在 $t=n\rho\le1$ 与 $t\ge1$ 分别有

$$
\begin{aligned}
 k_q^\rho(n)/n^q&= F_q(t)+n^{-2}G_q(t)+O(n^{-4}),\\
 \rho^q k_q^\rho(n)&=\mathcal K_q(t,\rho^2).
\end{aligned}
\tag{22}
$$

这里的 $F_q,G_q$ 仅表示墙核的展开系数。$F_q(0)=1,G_q(0)=c_q$，且 $F_q>0$。在原点，两系数减去极限后以某个正幂趋零，任意固定次 $t\partial_t$ 作用后仍如此。第二行的 $\mathcal K_q$ 对 $\xi=\rho^2$ 从右光滑，$t\ge1$ 时为阶一正符号。即其关于 $t$ 有从 $t^1$ 开始的整数逆幂展开，截断余项连同固定次 $t\partial_t$ 以及固定次 $\xi$ 导数一致满足对应的幂界。$q=0,2$ 的例外分别为 $\mathcal K_0=1$ 与 $\mathcal K_2=t^2-\xi/4$，阶数分别为零与二。同一个 $F_q,G_q$ 在 $t>0$ 上的表达是

$$
 F_q(t)=t^{-q}\mathcal K_q(t,0),\qquad
 G_q(t)=t^{2-q}\partial_\xi\mathcal K_q(t,0).
\tag{23}
$$

证明分两步。

**低频与过渡区。** 令 $x=e^{-2\rho'}$，$d=1/2+\nu$。代入 (20) 可得正则解 $x^{n/2}(1-x)^d\,{}_2F_1(d,n+d;n+1;x)$。在 $x=1$ 的两个 Frobenius 支的系数比，即 $\rho'^{1/2+\nu}$ 项系数除以 $\rho'^{1/2-\nu}$ 项系数，为

$$
 2^q\frac{\Gamma(-q)\Gamma(d)\Gamma(n+d)}
 {\Gamma(q)\Gamma(1-d)\Gamma(n+1-d)}
 =-\frac{a_\nu}{q}k_q(n).
$$

这里先用[超几何连接公式](https://dlmf.nist.gov/15.8.E4)再用 Gamma 倍角公式。$q=1$ 直接由 $w=e^{-n\rho'}$ 得到。

令 $v=n\rho'$，$h=n^{-2}$。方程中的势变为 $1+(\nu^2-1/4)h/\sinh^2(\sqrt h\,v)$。除逆平方项外，在 $v=0$ 附近为 $v^2,h$ 的解析函数。把正则解除以归一常数写成

$$
v^b\left[f_-(v^2,h)-\frac{a_\nu}{q}\frac{k_q(n)}{n^q}v^q f_+(v^2,h)\right],\qquad f_\pm(0,h)=1 .
$$

两个偶级数递推的非零分母为 $2j(2j\pm q)$，$j\ge1$，故在 $h=0$ 附近系数对参数解析，并在 $0\le v\le1$ 上一致。等价地，在原点附近作 Frobenius 展开，在远离零的紧区间用常微分方程参数连续依赖。取 $h=0,k_q(n)/n^q=1$ 后的解正比于 $\sqrt v K_\nu(v)$，在 $v>0$ 严格正。代入 (21)，$b/v$ 相消，其余项除 $(v^q)'$ 项外至少含 $v^{2-q}$ 或更高正幂。归一化的对数导数因此是 $h$ 和 $k_q(n)/n^q$ 的一致光滑函数，在 $t=0$ 正好取后一个变量的值。由 $k_q(n)/n^q=1+c_q/n^2+O(n^{-4})$ 得第一行。有限多个较小 $n$ 可用逐模收敛及放大常数处理。正性由

$$
 F_q(t)=\frac{t^{1-q} K_{1-\nu}(t)}{a_\nu K_\nu(t)}
$$

给出，$K_\nu$ 为修正 Bessel 函数。所用关系见 [Bessel 连接公式](https://dlmf.nist.gov/10.27.E2)及[导数公式](https://dlmf.nist.gov/10.29)。第一行的证明对任意预先固定的 $t$ 上界成立。

**高频区。** 写 $y=\rho'/\rho\ge1$，$V(y,\xi)=(\nu^2-1/4)\xi/\sinh^2(\sqrt\xi\,y)$。令 $-\partial_y\log w=t+z(y)$，则

$$
z(y)=\int_0^\infty e^{-2tr}\big[V(y+r,\xi)-z(y+r)^2\big]dr .
\tag{24}
$$

由于 $\|V\|_\infty\le3/4$，$t\ge1$ 时右边在 $\|z\|_\infty\le1/2$ 的球上自映，压缩常数至多 $1/2$。解趋于零于 $y\to\infty$，对应 (20) 的衰减支。因而

$$
\mathcal K_q(t,\xi)=\frac{(\sinh\sqrt\xi/\sqrt\xi)^{1-q}}{a_\nu}
\left[t+z(1)+b\sqrt\xi\coth\sqrt\xi\right].
$$

给出 (24) 的一致导数估计细节。写 $V=(\nu^2-1/4)y^{-2}\mathcal V(\xi y^2)$，$\mathcal V(z)=z/\sinh^2\sqrt z$。该函数在零点可解析延拓，正半轴上与各阶导数在无穷远快速下降。因此 $j$ 阶 $\xi$ 导数及任意固定次 $y$ 导数可由 $C_j(1+y)^{2j}$ 控制。对 $\xi$ 求导时，最高阶未知量的积分算子是 (24) 的线性化。用权重 $(H+y)^{2j}$，其范数至多 $(2t-2j/H)^{-1}$，取足够大的固定 $H$ 即统一小于一。其余低阶导数的乘积按阶数相加受同一权重控制。由差商和压缩估计归纳得 $z$ 各有限阶导数存在，在 $y=1$ 有 $\partial_t^k\partial_\xi^j z=O(t^{-1-k})$，$\xi=0$ 取右极限。要在差商中取参数极限，可把目标权重再增大两次幂以控制大 $y$ 尾部，固定有界区间上直接用光滑性。$t$ 导数的额外衰减由核上 $r^k$ 的积分给出。对有限次 Picard 迭代反复在核积分中作 $r=0$ 的 Taylor 展开，即得整数逆幂渐近。每次迭代误差由 $O(t^{-1})$ 的压缩界再改善一阶，导数版用同一加权估计，所以可得到任意固定阶。最后固定 $t$ 令 $\rho=t/n\to0$，两区展开的唯一性给出 (23)。这也保证足够小的墙位置上 (21) 对所有 $n$ 为正。

### 带墙的单项求和

在 (4) 的比值中，将各 $k_q$ 换为 $k_q^\rho$。对数内部除一以外的每一项为

$$
a_J R^{\Delta_J} n^{-\Delta_J} U_{J,n}^\rho,
\qquad \Delta_J=Q_+-Q_J>0,\qquad
U_{J,n}^\rho=
\frac{\prod_{i\in J}(k_{q_i}^\rho/n^{q_i})}
{\prod_q(k_q^\rho/n^q)^{m_q^+}} .
$$

$a_J=d_J/D_+$。在 $t\ge1$ 时，$U_{J,n}^\rho=t^{\Delta_J}V_J(t,\rho^2)$，其中 $V_J$ 是至多零阶的符号。理由是 $q$ 对应的高频阶数依次为 $0,1,2$，是 $q$ 的非降函数，故最大权基底也使这些阶数之和最大。该论证适用于任意有限项的乘积，把总权重差记为 $\Delta>0$，乘积记为 $U_n^\rho$。由 (22)–(23) 可统一写成

$$
U_n^\rho=F(t)+n^{-2}G(t)+E_n^\rho .
$$

$F(0)=1$，$G(0)$ 为相应的 $c_q$ 之差求和。$t\le1$ 时 $E_n^\rho=O(n^{-4})$。在 $t\ge1$ 时 $F,G$ 的阶数至多为 $\Delta,\Delta+2$，而 $E_n^\rho=t^\Delta\rho^4$ 乘一致零阶符号。用关于 $t$ 的光滑分割拼接两区。低频余项按控制收敛给出 $\sum n^{2-\Delta} E_n^0$，高频余项的墙面有限部为 $O(\rho^{\Delta+1})$，估计见下。

具体地，对 $j=2,0$ 分别取 $f=F,G$，记 $b(\rho)=\mu_{\rm w}\rho/\sinh\rho$。有

$$
\begin{aligned}
&\operatorname{FP}_{s=0}(b(\rho)/\rho)^s
\sum_{n\ge1}n^{j-\Delta-s} f(n\rho)\\
&\quad=\rho^{\Delta-j-1}\operatorname{FP}_{s=0} b(\rho)^s
\int_0^\infty t^{j-\Delta-s}f(t)\,dt
+ f(0)\operatorname{FP}_{s=0}(b(\rho)/\rho)^s\zeta(s+\Delta-j)+o(1).
\end{aligned}
\tag{25}
$$

两端积分分别作亚纯延拓。当 $\Delta>j+1$ 时第一项衰减，可直接省略。证明时对近零的光滑截断部分作 Mellin 反演，把积分线移过 $j+1-\Delta-s$ 与零，分别得右边两项。若 $\Delta>j+1$，只需移过零。两极点相撞时先保留 $s$，最后合取有限部。对远离零部分，在 $\operatorname{Re}s$ 足够大时对 $t=n\rho$ 使用 Euler–Maclaurin，所有低端边界项为零。取六阶余项，其界是 $O(\rho^6)$ 乘六阶导数的 $L^1$ 范数，这里和式已乘步长 $\rho$。因 $t^{j-\Delta}f(t)$ 在无穷远至多二阶，六阶导数的积分在 $s=0$ 邻域绝对一致收敛，故余项可解析延拓到该邻域，恢复尺度因子后仍为 $o(1)$。积分本身由高频逆幂展开延拓。相同估计表明远离零的一致零阶符号乘 $n^2$ 的有限部为 $O(\rho^{-3})$，即使有对数共振也是如此，因为权重是 $(b(\rho)/(n\rho))^s$。这证明高频余项的界。

式 (25) 的第二项和 (5) 的光滑球面谱值相比，只在 $\Delta=j+1$ 时多出 $f(0)\log[b(\rho)/(\mu R\rho)]$。乘回 $R^\Delta$ 后这是局域对数，因为 $R\rho=\epsilon(1+O(\epsilon^2/R^2))$。第一项乘回 $R^\Delta$ 后是 $R^{j+1}\epsilon^{\Delta-j-1}$ 乘 $\epsilon/R$ 的偶幂级数，故不衰减部分只含 $R^3$ 或 $R$。在最大权行坐标下，每个相应的耦合单项式都有尺度维数 $\Delta$。这些幂正是墙上源的局域单项式乘体积或一次曲率的尺度行为，不需要引入独立的定义函数幂。这解释了为何物理长度的两种减除尺度不会留下 $R^0$ 的常数。

### 不限阶的对数与固定点行

上述单项结论足以处理完整对数。固定 $R$，先丢开有限多个小 $n$，对它们直接取逐模极限。对充分大的 $n$ 和充分小的 $\rho$，对数中除一以外的有限和在 $t\le1$ 为 $O_R(n^{-\delta_+})$，在 $t\ge1$ 为 $O_R(\rho^{\delta_+})$ 的一致零阶符号。将对数 Taylor 展开至 $(k+1)\delta_+>3$。低频尾项由 $\sum n^{2-(k+1)\delta_+}$ 支配，高频尾项的有限部为 $O_R(\rho^{(k+1)\delta_+-3})$。后者使用与 (25) 相同的估计，零阶符号在无穷远的展开与余项控制由对数在一附近的解析性保留。故尾项也传到无墙的共同谱值。所有非衰减的方案差均由有限多个单项产生。

固定点的单行比较只需对 $\log(k_q^\rho(n)/n^q)$ 用 (22)。此时 $\Delta=0$，低频前两系数为 $\log F_q(t)$ 与 $G_q(t)/F_q(t)$，零点值为 $0,c_q$，而高频首项允许多一个 $(1-q)\log t$。六阶导数估计与积分亚纯延拓仍成立。恢复 $q\log n$ 后，常数正是 (9)。归一化场的逐模常数及逐模 $\log R$ 因子乘 $\zeta(-2)=0$。因此在上述具体圆墙上，先去常规短程调节再去径向墙，既没有高频混合角常数，也不改变对 (6) 的端点识别。沿流选择不同的局域体积或一次曲率减除不影响 $P$；固定端点则按题面的实 Weyl 约定比较。
