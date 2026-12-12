# 长段热传递的对数一次项

沿用[两步与三步比较](contact.md)的 $Q,\lambda,B,L,k_Q$。记
$$
       t_j=t_0+jL,\qquad r_j=e^{t_j},\qquad j=0,\ldots,n .
$$
各时刻及其两侧各长 $20\delta^{-1/8}$ 的区间有 $b\le\delta$。$P_{t_j}$ 为同一实际切线 $X$ 的双窗单位轨道。取 $p_X(r_i,r_j)$ 为[磁矩一次项 (5)](../variation.md)所用的热窗协方差，近径取一也允许。则
$$
 \boxed{\quad
    \log p_X(r_0,r_n)+\lambda nL
              =4\pi L\sum_{j=0}^{n-1} k_Q(z(t_j))+O(1)+n\,o(\delta).
       \quad}                                                       \tag{1}
$$
常数与 $n$ 无关，$o(\delta)$ 也对一切这样的 $n$ 和轨道统一。只断言整个区间的带端点误差公式，不能逐步累加 $O(1)$。沿给出该实际轨道的任一原格逼近，左侧也可用格上热两臂 $P$ 的对数加相同线性项，因在每个固定区间上传递到极限时只差统一常数。

## 两端不会失去热投影

同一段内各壳都取[一次式](response.md)规定的同一 $K$，用[端点稿](contact.md)的报告 $Y_j$ 和测试 $U,V$，写
$$
                 C_{ij}=\operatorname{Cov}(U(Y_i),V(Y_j)).
$$
在 $\delta$ 足够小时有
$$
                  C_{ij}\asymp p_X(r_i,r_j)\qquad(i\le j),           \tag{2}
$$
比较含正下界。给出细节，因为仅由各固定步数下的收敛不足以在任意长段除以这些数。

取 $H_j$ 为本壳中一枚非负光滑固定窗的磁读数平方减均值，按立方群平均，每次用本壳双窗单位。窗在开壳中有正缓冲。记 $p_{ij}=E[H_iH_j]$，$i<j$。由[两端热窗比较](../heat.md)，$p_{ij}\asymp p_X(r_i,r_j)$ 且准乘。这里所用两端固定窗可以换形，例如每端从平方中只留两枚不交小盒，采用[热双臂 (1)](../../../20261211-tangent-uniqueness/thermal/product.md)给下界，上界用热混合。固定少量相邻比径亦然。每端加入各自独立噪声不改远距上盖。

令 $m$ 充分大固定。若 $j-i\ge2m$，则
$$
 \left| \frac{C_{ij}}{p_{ij}}
    -\frac{\operatorname{Cov}(U(Y_i),H_{i+m})}{p_{i,i+m}}\,
       \frac{\operatorname{Cov}(H_{j-m},V(Y_j))}{p_{j-m,j}}
           \right|\le C B^{-m\gamma}.                              \tag{3}
$$
先在 $i$ 和 $i+m,j$ 间用[热行列式 (4)](../heat.md)，原内端取 $U,H_i$，外端取 $H_{i+m},V$。可在所有读数中心化后使用，误差除以两个对应的 $p$ 仍为 $O(B^{-m\gamma})$。余下的 $\operatorname{Cov}(H_i,V)/p_{ij}$ 再换成最后一个近外端的比。此时将 $H_i$ 投到 $j-m$ 壳紧内侧的球外，所得读数只需一枚内侧薄壳，范数至多 $C p_{i,j-m}$，由偶热混合及开壳分隔。以它和 $H_{j-m}$ 作内端、$H_j,V$ 作外端再用同一行列式。误差中的 $p_{i,j-m}$ 由准乘抵消，得到 (3)。若不使用薄球面，可在 $j-m$ 壳内侧用固定正厚度的开壳，先给出全部该壳后内外即条件独立。

在 $Q$ 上有 $p_{i,i+m}\asymp q^m$。上界来自[最低热能量](../../../20261211-tangent-uniqueness/shell/spectrum.md)，下界用两枚保范热态在固定倍径薄壳上的配对 $q^m$ 及相对热混合。因最低态单纯有正谱隙，$H$ 的内、外球面投影在该能级的系数之积严格正，且向远端传递后主项分别由它们给出。故 (3) 两个局部比在 $Q$ 上的乘积极限为严格正的常数。这里先送 $K\to\infty$ 以用[端点稿](contact.md)的热态替代，再送 $m\to\infty$。对足够大的固定 $m$，乘积有统一正下盖且右端可任意小。再取 $\delta$ 充分小使这一结论传递至实际轨道。确实每项只用固定隔距比较，[报告一次式 (1)](response.md)给高报告的总变差趋零，$H$ 可用同壳的固定低报告平方减去已知噪声方差，再以四阶以上矩作截断。若同时读同一壳的两个函数则取同一高报告，此处只需在不同壳配 $H$ 和一个高报告函数。各个 $j-i<2m$ 的 $C_{ij}$ 在 $Q$ 上直接趋于 $e^{-\lambda}q^{j-i}$，$i=j$ 时由[球壳 (2)](../../choice/spectrum/ring.md)得出。由同一高报告比较传到实际律，证得 (2)。

## 共同空间中的收缩

仍沿用[变精度传递](../transport.md)的平方根密度等距，改记单壳等距为 $J_j$，$Q$ 的为 $J_*$。在 $L^2(\Gamma_A)$ 中写
$$
     a_j=J_j(V-\pi_j^P V),\qquad d_j=J_j(U-\pi_j^P U),
        \qquad a=J_* V,\quad d=J_* U,\quad c=e^{-\lambda}.
$$
将从 $j+1$ 壳条件到 $j$ 壳的算子按两端等距换元，减去两端常值向量的外积，记为 $T_j$；$Q$ 中相同的算子为 $T$。工作在翻号偶、立方不变空间。设 $\eta=\delta^{9/10}$。由[报告一次式 (1)](response.md)及[算子比较 (5)](../transport.md)，
$$
       \|a_j-a\|+\|d_j-d\|+\|T_j-T\|\le C\eta .
$$
$Q$ 的高报告球壳分解还给
$$
 \begin{aligned}
      |\langle d,a\rangle-c|+\|Ta-q a\|+\|T^* d-q d\|
                                    &\le C_N K^{-N},\\
      \|q^{-m} T^m-a\otimes d/c\|
                                    &\le C_Q e^{-\kappa m}+C_{m,N}K^{-N}
                                          \quad(m\ge1\text{ 固定}).
 \end{aligned}                                                       \tag{4}
$$
第一行直接用[端点投影](contact.md)。第二行在[球壳 (2)](../../choice/spectrum/ring.md)中写 $T=\mathcal A\mathcal B$，球面中去掉真空，$\mathcal B\mathcal A$ 与 $S_L$ 的差任意高幂小。将 $T^m$ 中间的 $m-1$ 步换成 $S_L^{m-1}$，热方向后为严格谱隙。两端 $\mathcal A\varepsilon=e^{-(L-1)\lambda/2} a$ 及 $\mathcal B^*\varepsilon=e^{-(L-1)\lambda/2} d$ 给 $1/c$。这里 $a\otimes d$ 作用于 $z$ 的值是 $a\langle d,z\rangle$。

## 把远端的前史换成两步

对 $i\le j$ 记
$$
  g_{ij}=\frac{J_j E[U(Y_i)-E U(Y_i)\mid Y_j]}{C_{ij}},
        \qquad R_{ij}=C_{i,j+1}/C_{ij}\quad(j<n).
$$
有 $\langle g_{ij},a_j\rangle=1$，$\|g_{ij}\|\le C$，且 $R_{ij}$ 在固定正紧区间内。后两项分别用偶热混合、(2) 和准乘，$i=j$ 直接用有界性。按[传递稿 (4)](../transport.md)的高报告壳屏蔽，
$$
              \|R_{ij} g_{i,j+1}-T_j^*g_{ij}\|
                                          \le C_N K^{-N}.          \tag{5}
$$
$i=j$ 时等式没有误差。$i<j$ 时，先将中心化的 $U(Y_i)$ 投到 $j$ 壳内有固定缓冲的开壳上，取在 $j-1$ 与 $j$ 壳之间。与 $Y_j,Y_{j+1}$ 的联合配对都不变，且预测上确界至多 $C p_{ij}$。故屏蔽误差带有同一因子，可用 (2) 除去。所有层的观测长度 $1/K$ 上的磁振幅与 $Q$ 一致可比，因 $\log K\ll\delta^{-1/8}$ 及窗口的倍率上盖。

现在有
$$
                        \|g_{ij}-d/c\|\le C\eta
                                               \qquad(i\le j).      \tag{6}
$$
取充分大固定 $m$，沿 (5) 连乘 $m$ 步，先不作归一，再按 $\langle\cdot,a_{j+m}\rangle$ 归一。固定步数下，可将乘积及端点换成 $Q$ 的，误差 $O_m(\eta)$。由 (4)，
$$
          q^{-m}(T^*)^m g_{ij}
             =d/c+O_m(\eta)
                      +O\big(C_Q e^{-\kappa m}\|g_{ij}-d/c\|\big).
$$
这里对 $d/c$ 自身用第一行，对余差用第二行及 $\langle g_{ij}-d/c,a\rangle=O(\eta)$。因 $\|g_{ij}\|\le C$，取 $m$ 大使右侧对 $a_{j+m}$ 的配对至少 $1/2$，且归一后的余差系数小于 $1/2$。初始 $g_{ii}=d/c+O(\eta)$。以固定 $m$ 步迭代，末段不足 $m$ 步只付固定常数，得 (6)。

由 (4) 有 $\|T_j a_{j+1}-q a_j\|\le C\eta$。所以按 (5)–(6)，无论 $i,i'\le j$，
$$
       R_{ij}-R_{i'j}
          =\langle g_{ij}-g_{i'j},T_j a_{j+1}-q a_j\rangle
                            +O_N(K^{-N})=O(\eta^2).
$$
取 $i=0,\ i'=j-2$，$j\ge2$，右端对应两段局部协方差的比恰为[端点稿 (1)](contact.md)的 $C_3^P/C_2^P$。沿 $j=2,\ldots,n-1$ 对数求和，再以 (2) 将 $C_{0n}$ 换到 $p_X$，只在首尾支付固定常数。指标最初从 $j-2$ 起，改求和终点至 $n-1$ 仅多两项 $O(\delta)$。这就证明 (1)。
