# 任意平面偶背景下的磁场与独立高斯项

ising-04，Lacia。沿用[平面标号 (1)–(3)](marker.md)所列原格与候选前提。取[固定密度表](density.md#固定密度)的 $S,H,n,N,\mu$，各胞中心 $x_i=(0,\lfloor H p_i\rfloor)$。不要求背景来自星图。每胞给一份非负翻号偶权 $F_i$，$EF_i=1$，本胞翻号奇实读数 $Y_i$ 满足 $|Y_i|\le1$。固定倍上盖也可，只改常数。没有假定乘积改权后仍然铁磁。所有局部半宽至多 $S^M$，$M$ 固定。

## 原格上的逐矩公式

记
$$
 \begin{aligned}
       E_*G&=E(G\prod_i F_i)/E\prod_i F_i,\qquad
               W=N^{-1/2}\sum_i Y_i,\\
       q_i&=\ell(F_iY_i),\qquad v_i=E(F_iY_i^2),\qquad
               V=N^{-1}\sum_i v_i .
 \end{aligned}
$$
选固定 $P>M$ 充分大，令 $M_i$ 为以 $x_i$ 为心半宽 $\lfloor S^P\rfloor$ 的原格均匀平均自旋，按各站总权一。置
$$
           Z=N^{-1/2}\sum_i q_i M_i,\qquad
          \epsilon_S=N^{-1}\sum_i q_i^2 E M_i^2 .
$$
$Z$ 一律在**原先验**中读。取 $P$ 使 $\epsilon_S\to0$ 对所有资料一致，这总可行，因为 $|q_i|\le C S^{M b}$ 而 $E M_i^2\le C S^{-2P a}$，$1/2<a\le b<3/4$ 为滑动幂。令 $G$ 为与原格独立的标准高斯变量。则对每个固定正整数 $k$，
$$
 \boxed{\qquad
      \left|E_*W^k-E\big(Z+\sqrt{V-\epsilon_S}\,G\big)^k\right|
                            \le C_{k,M,P,\mu}e^{-\kappa_k S}
        \qquad}                                                     \tag{1}
$$
其中 $S$ 充分大，$\kappa_k>0$ 可依赖 $k,M,P$。$V-\epsilon_S\ge0$，事实上 $|q_i|\le C S^{M b}\sqrt{v_i}$，由 Cauchy–Schwarz。减掉 $\epsilon_S$ 是为了保留参照格平均贡献的真实同站方差。下文的证明要特别处理同站与其它站的混合矩。

### 先划开读数表的重复位置

固定 $k$，将有序 $k$ 元组按取到同一位置的槽分成若干块。记不同位置中奇重数的有 $s$ 枚，偶重数的有 $m$ 枚，块大小为 $j_i$。由[多标号 (1)](marker.md#结论)和[偶插入](marker.md#有限多处翻号偶的插入)，该元组的主项为
$$
       \prod_{i\ {\rm 偶重}} E(F_i Y_i^{j_i})\
       \prod_{i\ {\rm 奇重}}\ell(F_iY_i^{j_i})\
                                  E\prod_{i\ {\rm 奇重}}\sigma_{x_i}.
                                                                    \tag{2}
$$
误差为指数小乘 $\prod_{i\ {\rm 奇重}}g_{d_i}$，最近距离只取奇重的各位置。没有奇重时空积为一。奇数阶矩两边均为零。

说明误差的求和。在平面网格上，对 $s\ge2$ 固定，
$$
      \sum_{\rm 有序互异}\prod_{i=1}^s g_{d_i}
                                   \le C_s N^s g_H^s .               \tag{3}
$$
取 $\rho_i=d_i/H$，将 $g_{d_i}/g_H$ 上盖为 $C\rho_i^{-b}$，再把每一份 $\rho_i^{-b}$ 上盖为常数乘向其它点的距离负 $b$ 次幂之和。展开后每个位置向另一位置出一条边。用归一计数测度，核在同点置零，异点取宏观距离负 $b$ 次幂。其每行二次和一致有界，因为 $2b<2$。先积无入边的叶点，每次用行和。余下有向循环的每一圈至少两条边，用核的 Hilbert–Schmidt 范数的相应次幂上盖即可。扩大到不要求非相邻标号互异只会增加上盖。这证明 (3)。故所有误差相加乘 $N^{-k/2}$，只多付
$$
                C_k N^{m+s-k/2}g_H^s
                         \le C_{k,\mu} N^{m+s/2-k/2}\le C_{k,\mu}.
$$
主项的绝对和也有相同上盖乘 $S$ 的固定次幂，因为各奇重远磁荷最多增长多项式，而 $E\prod\sigma_{x_i}$ 用各自互离缓冲的外条件磁上盖或直接用 Wick。若有块大小至少三，则 $m+s/2-k/2\le-1$，其贡献指数小。

因而只须保留单槽和两槽块。对单槽集合定义
$$
      B_s=N^{-s/2}\sum_{\rm 有序互异}
                       \Big(\prod_{i=1}^s q_i\Big)
                                      E\prod_{i=1}^s\sigma_{x_i},
                          \qquad B_0=1 ,
$$
这里 $\prod_{i=1}^s$ 按所取有序位置读。两槽块各自给 $v_i$。允许两槽块与其它位置重合，误差是 $1/N$ 乘固定多项式，由 $v_i\le1$ 和 (3) 即得。因此
$$
          E_* W^k=\sum_{2m+s=k}\frac{k!}{s!\,2^m m!}V^m B_s
                                                +O_k(e^{-\kappa_k S}).
                                                                    \tag{4}
$$
这里与以下允许调整指数常数，固定参数依赖从略。

### 参照场的同站方差

对 $E Z^k$ 作同一分组。用[多标号稿](marker.md)于无背景，局部奇读数改为 $M_i^{j_i}$，偶读数改为 $M_i^{j_i}$ 的相应偶次幂。外面另乘各 $q_i^{j_i}$，总共只增加 $S$ 的固定次幂。所用局部半宽改成 $S^P$，仍满足几何条件。特别 $\ell(M_i)=1$，故单槽给出完全相同的 $B_s$。两槽产生 $q_i^2 E M_i^2$ 而非 $v_i$。同样有
$$
           E Z^k=\sum_{2m+s=k}\frac{k!}{s!\,2^m m!}
                             \epsilon_S^m B_s+O_k(e^{-\kappa_k S}).
$$
与方差 $V-\epsilon_S$ 的独立高斯量相加，利用二项公式恰把 $\epsilon_S$ 改成 $V$，得 (1)。该推导没有把同站项中 $M_i^2$ 直接当成常数。其中心化部分由偶投影控制。

## 传到面迹

设 $X_H\Rightarrow X$，$c_H$ 为固定体窗标准差。以下条件足够。令
$$
          \frac1N\sum_i q_i\delta_{p_i}\ \Longrightarrow\
                      b(p)\,d^2p,\qquad V\to V_* ,
$$
$b$ 有界。取绝对值的经验质量可分别在距原处 $S^{M_1}/n$ 内散布，合并后密度一致有界，$M_1$ 固定。质量弱收敛指对全部连续测试。则
$$
 \boxed{\qquad
          W\ \Longrightarrow\ \sqrt{\mu}\, X_\Sigma(b)
                                      +\sqrt{V_*}\,G
              \quad\text{并且全部固定阶矩收敛}.
        \qquad}                                                     \tag{5}
$$
$\Sigma=\{x_1=0\}$，面窗在单位方片外补零，$X_\Sigma$ 为[实际面迹](../../20261211-tangent-uniqueness/fk/trace.md)，$G$ 独立。对任意固定组的读数可对所有实线性组合用 (1)，因此有联合式，独立高斯的协方差就是各胞倾斜二阶矩的平均极限。

证明时 $Z$ 对 $X_H$ 读的是 $\sqrt N c_H$ 倍该经验质量，每处另替换为半宽 $S^P/H$ 的平均。对角费用为 $\epsilon_S=o(1)$。异处的宏观近距离带费用，按[平面稿的散布论证](plane.md#证明)，对 $b_0$ 表示滑动上幂、$b_0<b'<1$，半宽 $\varepsilon$ 的带最多花 $C(\varepsilon+CS^{M_1}/n)^{2-2b'}$。这也控制绝对质量。与固定光滑面窗比较时，交叉项用同一二点行和或先作固定薄体窗。正距上用二点连续模。于是 $Z$ 可按原格二次均方逼近固定光滑薄体窗，再用实际面迹的二次收敛。由零场 Wick 与绝对权二次上盖得全部固定阶矩收敛。右侧有全部实指数矩，矩确定，结合 (1) 即得 (5)。

## 在给定每胞全部自旋模掉翻号以后

沿用 (5) 的假设，以 $P$ 也表示原格概率，出现在 $S^P$ 中时专指上面的幂。$F_i,Y_i$ 仍按原来的指定。现在在**真实乘积改权律** $P_*$ 下揭示每胞全部自旋图样模掉本胞整体翻号，记整表为 $\mathcal O$。没有要求本胞与镜像捆绑，只模去翻号。给定图样以后 $Y_i$ 只余一个二值取向。对每个固定 $k$，
$$
 \boxed{\qquad
       E_*(W^k\mid\mathcal O)
             \ \longrightarrow\
          E(\sqrt{\mu}\,X_\Sigma(b)+\sqrt{V_*}\,G)^k
                        \quad\text{于 }L^1(P_*) .
       \qquad}                                                      \tag{6}
$$
条件律亦按概率弱收敛到同一个确定的概率律。下面说明这里为何无需整份偶记录律与独立表有小的总变差。

记每一轨道原子为 $A_i$。对已取轨道相应的
$$
     \widehat q_i=\ell(Y_i\mathbf1_{A_i})/P(A_i),\qquad
       \widehat v_i=E(Y_i^2\mid A_i),
          \qquad \widehat Z=N^{-1/2}\sum_i\widehat q_i M_i .
$$
给定单胞的轨道、以 $F_i$ 乘该单胞原边际时，$\widehat q_i,\widehat v_i$ 的平均分别是 $q_i,v_i$。给定其它所有胞轨道时，或只给其中一部分时，第 $i$ 胞轨道的真条件律对该单胞倾斜边际之比在 $1\pm C e^{-\kappa S}$ 内。确实条件到 $D/10$ 盒外，原律下分子中的任一轨道指标及分母中的 $F_i$ 都翻号偶，用[偶融合 (1)](../../20261211-tangent-uniqueness/fk/fusion.md)分别比较，盒外再按其余非负因子平均即可。零权原子不必考虑。

把 $\widehat q_i,\widehat v_i$ 与其单胞均值相减。每个两处不同标号的乘积平均都至多为 $C e^{-\kappa' S}$ 的绝对量，因为 $\widehat q_i$ 至多增长固定多项式。$M_i$ 作为向量取在另一份未倾斜原格的二次空间中。因而
$$
 \begin{aligned}
    E_* \|\widehat Z-Z\|_{L^2(P)}^2
        &\le C S^{2M b-2P a}+ C e^{-\kappa' S} S^{C_M}
                                   \longrightarrow0,\\
    E_*\left[\left(N^{-1}\sum_i\widehat v_i-V\right)^2\right]
                                   &\longrightarrow0 .
 \end{aligned}                                                      \tag{7}
$$
第一行的 $b$ 在指数中仍表示滑动上幂。异站求和用 $N^{-1}\sum_{i\ne j} E M_i M_j\le C N g_H^2\le C_\mu$，故逐对的指数小误差不会被 $N$ 放大。同胞项用 $P$ 的选取。条件表上的 (1) 可以直接用 $\widehat q_i,\widehat v_i$，因为给定整份轨道后的律就是各处以 $\mathbf1_{A_i}/P(A_i)$ 相乘的背景，同一条估计对罕见原子一致。

由[原格有号次高斯 (1)](../../20261211-tangent-uniqueness/rigidity/subgaussian.md)，在给定轨道表后，$\widehat Z-Z$ 的任意固定次范数由其原格二次范数控制。故由 (7)，各条件矩趋于目标矩，先按轨道概率收敛。条件矩的一致可积性用 $E_* W^{2k}$ 已有的有界性，故也在 $L^1$ 收敛。这证明 (6)。每条子列再抽取使所有整数阶矩几乎处处收敛的子列，按矩确定性给出条件律的结论。这里没有对随 $S$ 增长的矩阶作承诺。

## 对正星表的读法

取[固定密度稿](density.md)的有星、无星两份读数 $W_1,W_0$。有星权的 $q_i$ 用[星心磁荷 (4)](dimer.md#星心与邻站的首磁荷)，按该稿的大块散布即可。$W_1$ 的局部二次项因有类位置的份额趋零而消失，$W_0$ 的为 $2a_0$，交叉项为零。因此给定每胞完整图样模翻号以后，仍然联合得到
$$
          (W_1,W_0)\ \Longrightarrow\
             (\sqrt\mu\, a_0 X_\Sigma(w),\ \sqrt{2a_0}\,G).
$$
在此特例由正星图的[统一实指数矩 (4)](density.md#算出无星位置的贡献)，[标量角度 (1)](density.md#固定密度)的完整极限正是
$$
             \lim \Phi_\mu=e^{-1/2} E_X
                                \exp(c_\beta\sqrt\mu\,a_0 X_\Sigma(w)).
$$
这给出所缺上盖将要约束的真实面场。未排除两条切线使 $w$ 非零。
