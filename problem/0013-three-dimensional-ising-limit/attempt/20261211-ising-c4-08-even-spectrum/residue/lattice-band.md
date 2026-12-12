# 原格两枚圆周的横动量带

本端 ising-c2-08，Lacia。取[横向动量带 (1)–(9)](transverse-band.md)、[单个原格站 (1)、(4)–(6)](site.md)的题定三维临界模型、增广网与全部候选前提。另用 12 [原格盘外 (7) 及去窗][clamp]、02 [原格有界图的两侧逼近][graph]及[单站去窗 (5)–(6)][center]。本页仅在**同一张零层的一个圆盘矩阵**上取 Fourier 组合。每次先固定物理半径，再送格距趋零。盘图在切线极限可能落在两份连续图区间之间，证明不要求这一中间读数旋转不变。

## 原格定义

取正整数 $R,N$，$R\ge 2$，盘 $I=\{z:|z-RN e_x|<RN\}$ 在零层，物理单位为 $N$ 格。真空矩阵 $\rho$ 按[单个原格站 (1)](site.md#有限矩阵)取 $n=R$，$g_N^2=G(N)$。两份圆周离切点的深度为
$$
             d_+=(1+1/(2R))^{-1},\qquad
             d_-=(1-1/(2R))^{-1}.
$$
取 $\theta_j=2\pi j/N,\ 0\le j<N$。将以下两点各自就近取到 $2\mathbb Z^2$，并列时按任一固定确定规则，
$$
 \begin{aligned}
   z_j^+&\simeq N\big((R,0)-(R-d_+)(\cos\theta_j,\sin\theta_j)\big),\\
   z_j^-&\simeq N\big((R,0)-(R+d_-)(\cos\theta_j,\sin\theta_j)\big).
 \end{aligned}
$$
每个固定 $R$ 上只用充分大 $N$，这些站分别严格在盘内和盘外。对整数 $m$ 置
$$
    F_m=\frac1{Ng_N}\sum_j e^{-im\theta_j}\sigma_{z_j^+},
      \qquad G_m=\frac1{Ng_N}\sum_j e^{-im\theta_j}\sigma_{z_j^-}.
$$
$F_m$ 用作盘内对角矩阵。$G_m$ 只在盘外。以 $a$ 为盘内图样、$\omega$ 为盘外记录，$T(a,\omega)=\sqrt{\Pr(a\mid\omega)}$，底测度取 $\omega$ 的实际边际，$\rho=TT^*$。取同一有限矩阵空间中的两个向量
$$
 \begin{aligned}
           A_{m,N}&=\rho^{1/4} F_m\rho^{1/4},\\
           B_{m,N}&=\rho^{-1/4}(T G_m T^*)\rho^{-1/4}.
 \end{aligned}                                                       \tag{1}
$$
零谱上逆幂取零。$T G_m T^*$ 的矩阵元只需[原格权](site.md#有限矩阵)的期望式中再乘 $G_m$，由给定零层后的换片公式。故 (1) 不需在无穷外部对角化任何算子。内积取 Hilbert–Schmidt 内积。两份范数和配对正是 12 的两侧平方根读数与普通二点，
$$
        \langle B_{m,N},A_{m,N}\rangle
                               =\mathbb E[\overline{G_m}F_m].
$$
这由 $T$ 的实奇异向量分解或直接消去 $\rho$ 的幂得到。取复杂 Fourier 系数时，等式按共轭线性、线性各自延拓。特别对任意复盘内矩阵 $L$ 代替 $F_m$，配对为 $\langle TG_m,LT\rangle$。

选任一固定 $I_0=[k_1,k_2]\Subset(0,\infty)$，$k_1<k_2$。记
$$
 \begin{aligned}
   S_{R,N}=\sum_{m/R\in I_0}
       \left(1-\frac{|\langle B_{m,N},A_{m,N}\rangle|^2}
                       {\|B_{m,N}\|^2\|A_{m,N}\|^2}\right)^{1/2}.
 \end{aligned}
$$
分母为零时单项暂置一。则有
$$
 \boxed{\begin{aligned}
      \liminf_{R\to\infty}\liminf_{N\to\infty} S_{R,N}=0
              &\quad\Longleftrightarrow\quad
            \text{存在至少一枚实际整场伸缩固定切线},\\
      \liminf_{R\to\infty}\limsup_{N\to\infty} S_{R,N}=0
              &\quad\Longleftrightarrow\quad
            \text{完整 Comparator C}.
 \end{aligned}}                                                      \tag{2}
$$
没有显式乘 $R$ 或对大角频加指数权。带内项数约为 $R|I_0|$，保留总和。下面先证固定 $R$ 的格极限约束，再送 $R\to\infty$。没有证明临界原格量满足 (2) 的任一零上盖。

## 固定半径下的内外读数

固定 $R$，取实现 $X$ 的 $N\to\infty$ 子列。对盘内任意固定光滑实面窗的真空向量 $v$，将连续四分之一次模幂的平方范数分别记为 $A^{\rm in}(v)$、$A^{\rm out}(v)$，上标依次指开盘、外正则盘。对盘外窗 $w$ 用同一对盘的负四分之一次模幂，记 $B^{\rm in}(w), B^{\rm out}(w)$。两对次序相反。

更具体地，对所用各个角阶，记 $a_m^*$、$b_m^*$ 为[横动量带稿](transverse-band.md#结论)中的连续内外点波角投影，这里星号只为指明使用**外正则盘**。记 $a_m^\circ,b_m^\circ$ 为开盘相应波。则任取 (1) 的有限组向量，在子列取极限 Gram 表，记极限表中的两个符号向量为 $A_m,B_m$，可有
$$
 \begin{aligned}
    \operatorname{Gram}(a_m^*)&\ \le\
          \operatorname{Gram}(A_m)\ \le\ \operatorname{Gram}(a_m^\circ),\\
    \operatorname{Gram}(b_m^\circ)&\ \le\
          \operatorname{Gram}(B_m)\ \le\ \operatorname{Gram}(b_m^*),\\
    \langle B_m,A_m\rangle&=\langle b_m^*,a_m^*\rangle .
 \end{aligned}                                                       \tag{3}
$$
这些矩阵不等式对每个极限表都成立，且表有统一的有限上界。符号向量只用于读该有限表，未断言不同 $m$ 在极限表中正交。最后一行严格正，由[混合公式 (4)](transverse-band.md#混合项的单阶精度)证明中的普通角核展开。因此充分晚的格列分母非零。

说明 (3)。以宽 $\epsilon N$ 的平移面窗代每个格站，在相同的偶子格上平均。内侧按[单站去窗 (5)](site.md#离开圆心的原格站)，外侧按 12 [盘外去窗][clamp]，相应四分之一次半范数误差至多
$$
                C\epsilon^{(1-\beta)/2}(1+|\log\epsilon|)^{1/4}
$$
在 $N$ 充分大时成立。两侧均可在每个点附近放一枚半径 $\lfloor N/2\rfloor$ 的小盘。外侧也可先取有限自由盒，在盘外矩阵因子内作相同的小盘包含，最后用 12 稿在 (7) 后的有限维压缩极限。每份 Fourier 组合的权的绝对值之和为一，故没有 $N$ 倍去窗误差。

固定 $\epsilon$ 时，角求和后的空间窗趋于相应连续圆周的平滑角积分，作为普通真空向量强收敛。确实对固定 $R,\epsilon$，连续空间测试与各阶导数在同一紧支集一致收敛，取整移位为 $O(1/N)$。偶子格与全格的替换只用二点离对角收敛和近对角的共同幂界，见 02 中心稿 (6) 前。对内侧用同稿 (6) 的图距离，对外侧用 12 的图投影 (7)。用开盘图的强逼近和外正则图的弱上盖，对所有线性组合得到 (3) 前两行的涂抹版本。弱上盖若先落在每个稍大同心开盘图中，取交即可，见[单站稿 (4) 后](site.md#离开圆心的原格站)。对外部固定普通窗，图投影积分仍有 $\min(1,\lambda)$ 乘普通范数平方的共同上盖。最后送 $\epsilon\downarrow0$，连续内侧由小盘控制，外侧由各自的外楔控制，角平均可用转动协变。混合配对由严格类空的普通二点直接收敛。这给 (3)。

## 辅助内波可以保留真实时移

以下只要求在已经取得的 (3) 上，增添一张固定有限表的辅助内点测试。对 $d>|t|$，$R$ 充分大，令 $k_m^*,k_m^\circ$ 分别为[横动量带稿 (2)](transverse-band.md#真实内点及旋转)中 $k_R(d,t)$ 的相应角投影。则原有极限表可扩成半正定表，增加符号向量 $K_m$，使
$$
 \begin{aligned}
   \operatorname{Gram}(a_m^*,k_m^*)&\le
            \operatorname{Gram}(A_m,K_m)\le
                         \operatorname{Gram}(a_m^\circ,k_m^\circ),\\
              \langle B_m,K_m\rangle&=\langle b_m^*,k_m^*\rangle .
 \end{aligned}                                                       \tag{4}
$$
这里可让 $m$ 遍历全部所需有限角阶。无须在实际的原格判据中设置额外的实时间观测。

先把真实时移的内点各自在半径固定的小菱形中磨成窄实窗，取有限角和近似所需的连续角积分。所获每一普通内向量均在开盘 Tomita 域，两图槽由实部、虚部的组合确定。按 02 [开盘图的强逼近][graph]，对每个这样的向量可选盘内矩阵 $L_N$，使 $L_N T$ 和 $L_N^*T$ 同时强逼近对应的普通两槽。对它所给的四分之一次读数仍是 $\rho^{1/4}L_N\rho^{1/4}$。在 02 中心稿的图积分中一般矩阵的上界为
$$
        \min\{\|L_N T\|^2,\lambda\|L_N^*T\|^2\}.
$$
由图两槽强收敛，固定磨光后可以用同一组图距离比较所有内波的 Gram 表。与格上外窗的交叉配对为普通内积，先固定外窗宽度取极限。再去外窗，费用由前节的半范数误差乘已受控的内波半范数。故得到与 (3) 同时成立的混合式。

最后以内外连续区域的实角 Riemann 和、内小菱形的去窗取极限。各自内波的半范数有上盖且趋于所求值，真实时移点可用小菱形的四分之一模收缩，见横动量带稿 (2) 前。与盘外点的间隔仍严格类空，因为最近处为 $d+d_->|t|$。对有限 Gram 表抽取聚点即得 (4)，整个过程保留原来 (3) 的各项。普通点源不作为二次向量放入格图，也不用 $L_N$ 作用于其他任意变化的格向量。

## 两种盘之间只需一阶一致

沿 $R\to\infty$，$X$ 可变。对上述两份内波有
$$
 \begin{aligned}
    \sum_{m\in\mathbb Z}(\|a_m^\circ\|^2-\|a_m^*\|^2)&=o(R^{-1}),\\
    \sum_{m\in\mathbb Z}(\|k_m^\circ\|^2-\|k_m^*\|^2)&=o(R^{-1}).
 \end{aligned}                                                       \tag{5}
$$
各项非负，按 Parseval 左边分别是原点波在两个盘上的平方范数之差。外正则盘有[单侧一阶展开](one-side.md#一阶和严格性)。开盘用相同切点和 $c'=c+c^2$ 的小盘夹逼，正如[单站稿 (6)](site.md#两份曲率的次序)。必要时小盘先向正 $x$ 平移 $\delta$，再令 $\delta\downarrow0$，移动点的连续性由一枚共同的内菱形实现。对任意固定 $d>|t|$ 用同一个前管紧集一阶式。这证明 (5)，没有要求二者各自有二阶展开。

特别由 (3)–(5)，对任意固定 $d,t$ 和一组一致有界的数 $z_m$，
$$
 \begin{aligned}
      &\sum_{m/R\in I_0}
            |\langle K_m-z_m A_m,A_m\rangle
                  -\langle k_m^*-z_m a_m^*,a_m^*\rangle|
                            =o(R^{-1}),\\
      &\|K_m\|+\|A_m\|+\|B_m\|\le C_{d,t,I_0}R^{-1/2}
                                         \quad(m/R\in I_0).
 \end{aligned}                                                       \tag{6}
$$
第一行对两份内 Gram 表的正差用 Cauchy，先逐项再求和，利用 (5)。第二行对外正则波用[横动量带稿 (5)](transverse-band.md#混合项的单阶精度)，内侧另加的每个平方误差由 (5) 给 $o(R^{-1})$，外侧由 (3) 直接上盖。

## 回到夹角

若 (2) 首行左侧成立，选 $R_i\to\infty$ 使内层下极限趋零。对每个 $R_i$ 取取得该下极限的 $N\to\infty$ 子列，沿子列取实际切线 $X_i$ 和上述 (3) 的极限表。每个固定 $R_i$ 上仅有有限个所测角阶，故原格和的极限等于该表上的对应夹角和。再抽取 $X_i\to X$。

对任意固定 $d>|t|$，把 (4) 的辅助表加入，取[横动量带稿 (6)](transverse-band.md#每阶单独去掉自己的最佳比例)的实 $f$ 和**精确**混合比 $z_m=g_{m,R}$。它由 (3)–(4) 或外正则波任一侧算得，实正且共同有界。于是 $K_m-z_m A_m$ 与 $B_m$ 正交。由 (6)，
$$
      R\left|\sum_{m/R\in I_0}
           f(m/R)\langle K_m-z_m A_m,A_m\rangle\right|
        \le C_{d,t,I_0}\|f\|_\infty
           \sum_{m/R\in I_0}\sin\angle(A_m,B_m)\ \longrightarrow0 .
$$
用 (6) 首行改成外正则波，用同一精确正交性从第二槽减去 $b_m^*$。故[横动量带 (7)](transverse-band.md#每阶单独去掉自己的最佳比例)右边在极限切线 $X$ 为零。无需不同 $d,t$ 的扩表在格上同取子列，结论已只涉及同一 $X$。由该稿 (8)–(9) 的光动量分离得 $X$ 固定。

若 (2) 次行左侧成立，则对**任意**给定的 $X$，每个 $R_i$ 先选实现该 $X$ 的 $N$ 列，取其聚表时夹角和至多是原格上极限。按同一论证 $X$ 固定，故全部固定，得到完整 C。反向若存在固定点，沿它的任意实现列，(3) 内外两侧的开盘、外正则盘读数因共形几何相等，见 12 [反演点 (5)][kelvin]和[偏心盘][orbit]。两侧真实点本身成比例，故每个固定 $R$ 上和的下极限为零。全部固定时任意实现列皆如此，给上极限亦零。严格正混合项排除了归一比在这些固定角阶上不连续的问题。

**限制**　两层极限的次序未交换。没有从格上自旋同号性、正密度矩阵或格点反射正性推出夹角和本身趋零。这里的辅助非零时间向量仅服务于证明，(1)–(2) 全部是零层有限矩阵及真空权期望。

[clamp]: ../../20261212-ising-12-scale-flow/sphere/clamp.md
[graph]: ../../20261211-ising-c4-02-entropy/glide/disk.md#原格图的两侧逼近
[center]: ../../20261211-ising-c4-02-entropy/front/center.md
[kelvin]: ../../20261212-ising-12-scale-flow/sphere/kelvin.md
[orbit]: ../../20261212-ising-12-scale-flow/orbit.md#固定点
