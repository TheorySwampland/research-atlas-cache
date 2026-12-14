# 全部低场耦合的临界压力，放大后只留下一个真实热变量

## 1　从两处得到的压力相同

采用[热轴图](scattergraph.md)、[体压力](scatterbulk.md)、[低场压力](tracebalanceconvex.md)、[面积余项 (6)](entropyjumppressure.md)及其候选输入。固定实际点 $v$ 和相应实际律 $X$。这里可包括 $Q$。沿用[割线稿](scattertangent.md)的基元、$\ell_v$ 与 $k(L)=\sqrt{K_X(Le_1)}$。记
$$
 \begin{gathered}
   B_v(u)=P(v+u)-P(v)-\nabla P(v)\cdot u,\qquad
   D(X)=\int w(z)K_X(z)\,dz,\\
            F_X(t)=\Psi_X(t/3,0)+t^2 D(X)/2 .
 \end{gathered}
$$
$w$ 用[尺度关系 (1)](scatterchange.md)的单位块交叠权。$P$ 是固定端全部低场上的体压力，$\Psi_X$ 由真正最近邻格改变均匀温度测得。下式为纸面候选，对所有实 $s$ 有
$$
   \boxed{\quad B_v(s e_1)=F_X(a_Xs),\qquad
             F_X(t)=L^{-3}F_{X_L}(\tau_X(L)t).\quad}               \tag{1}
$$
第二式由[尺度关系](scatterchange.md)换元，第一式在下节证明。这里 $X_L$ 的磁单位可重新选择，热单位与之同步。三分之一来自原格三个正方向。$D(X)$ 有限由[热轴图 (1)](scattergraph.md)，不要求实现格列没有额外的微观接触噪声。

若基点另满足[割线稿长距条件 (2)](scattertangent.md)，则存在 $\epsilon>0$，令 $\delta_L=1/\tau_X(L)\asymp 1/(L^3 k(L))$，在每个固定紧集 $|u|\le M$ 上一致有
$$
 \boxed{\quad
        L^3 B_v(\delta_L u)= F_{X_L}(\ell_v(u))+O_M(L^{-\epsilon}).
          \quad}                                                   \tag{2}
$$
右端即使在临界轨道上随 $L$ 变，也只读一个线性坐标。它满足
$$
            c_M t^2\le F_{X_L}(t)\le C_M\quad (|t|\le M,\ L\ge1).
                                                                    \tag{3}
$$
这不只给出消热方向上的上盖。不同方向只要热荷相同，在此尺度的**整条非线性压力**有同一首项。

## 2　体积极限的对接

令 $H_u(B)=u\cdot\mathcal O(\mathbf1_B)$，在 $X$ 下中心化记为 $\overline H_u(B)$。对半径 $R$ 的球有
$$
               \lim_{R\to\infty}|B_R|^{-1}
                \log E_X e^{\overline H_u(B_R)}=B_v(u).            \tag{4}
$$
确实在 $B_R$ 上，
$\log(dX/dQ)=H_v(B_R)-P(v)|B_R|+J_R$，其中对每个固定 $p$ 有
$\log E_X e^{p|J_R|}=O_p(R^2)$，用[球面似然](entropyjumppressure.md)。而 $\nabla P(v)$ 是 $X$ 下单位体积的均值。故 $\overline H_u-J_R$ 的对数矩母函数在剂量一按体积除后趋于 $B_v(u)$。对 $q>1$，先对 $\overline H_u=(\overline H_u-J_R/q)+J_R/q$ 应用 Hölder，得上极限至多 $B_v(qu)/q$。对 $\overline H_{u/q}-J_R$ 同样分离 $-J_R$，得下极限至少 $q B_v(u/q)$。用 $P$ 连续送 $q\downarrow1$。

另一方面对每一有限立方 $D$，t1 [局部能量末式][density]和[体压力 (6)](scatterbulk.md)给出
$$
 \log E_X e^{t\mathcal E_X(\mathbf1_D)}
     =A_{X,D}(t/3,0)+|D|t^2 D(X)/2
$$
当 $D$ 是整数单位块的并时同样成立，$A_{X,D}$ 按该稿 (6) 取相应并集。左侧在大球中的单位体积极限亦为 $F_X(t)$。详言之，先对大球内整块并集按 (5) 的切分估计排边长 $N$ 的整立方，单位体积损失 $O_t(1/N+N/R)$。余下不整的边缘块数量 $O(R^2)$，按[局部改动 (2)](scatterbulk.md)逐块删去。对其块内加回的半方差项，连续核已局部可积，故每块费用 $O_t(1)$。对这种部分块，先在有限 $R$ 物理球中按 t1 和跨块壳估计传格距极限，故未将发散的格方差单独取极限。先送 $R$ 再送 $N$ 即得。将[热轴图 (1)](scattergraph.md)代入 (4)，证得 (1)。

## 3　消热方向在体压力中也严格降阶

在额外长距条件下，$D(X_L)$ 一致有界。确实 $K_{X_L}(z)=\kappa_X(L)^2 K_X(Lz)$。$|z|\le 1/L$ 的积分为 $O(1/(L^3 k(L)^2))$，余下到固定半径按 $C|z|^{-2b_*}$ 控制。由[体压力上盖 (4)](scatterbulk.md)及 (1) 有 (3) 上界。下界在小 $t$ 时用[温度首项 (3)](scatterheat.md)取一个单位块并加回 $t^2D(X_L)/2$，得
$$
       F_{X_L}(t)\ge t^2 D(X_L)/2-C|t|^3 .
$$
$D(X_L)$ 在固定分离小环上有统一正下盖。任意较大固定紧段用凸性及 $F_{X_L}(0)=0$。

令 $h$ 为任意单位消热方向。由[割线稿 (4)](scattertangent.md)有
$$
          0\le B_v(z h)\le
            C\left(z^2 L^{3-2\eta} k(L)^2
                      +|z|k(L)L^{-\eta}\right) \qquad(L\ge2).      \tag{5}
$$
说明整体求和。将 (4) 中的大球分成边长约 $L$ 的立方，整立方按固定种颜色分开，使同色立方的三倍外盒互离。每只立方的总读数在给定三倍盒外后，条件均值由每个单位元消热传递至多 $C L^{3-\eta}k(L)$。减去条件均值，条件次高斯尺度仍为 $C L^{3-\eta} k(L)$，因为[割线稿 (4)](scattertangent.md)给无条件次高斯，而固定缓冲赔率将指数平方矩上盖传给条件律。逐个同色立方条件化，再按固定颜色数用 Hölder。边缘单元在固定 $L$ 下为面积阶，单格次高斯和相同分色足够。除大球体积即 (5)。

在 $\ell_v(h)=0$ 和 $|h|\le C_M$ 下，(5) 给
$$
          L^3 B_v(\delta_L h)\le C_M L^{-\eta}.
$$
为处理混合项，取 $u=u_0+h$，$u_0=(\ell_v(u)/a_X)e_1$，设 $J(u)=L^3 B_v(\delta_L u)$。在轴上 $J(u_0)=F_{X_L}(\ell_v(u))$，且 $J$ 一致有界于任意固定紧集，由凸性拆成二倍轴向与二倍消热向。故内紧集有统一 Lipschitz 界。取 $q=L^{-\eta/2}$，有
$$
 J(u_0+h)\le(1-q)J(u_0/(1-q))+qJ(h/q).
$$
第二项由 (5) 至多 $C_M(q^{-1}L^{-2\eta}+L^{-\eta})$。反向将 $u_0$ 写为 $(1-q)u+q(u-h/q)$，最后一项再拆轴向和消热向。故 (2) 成立。用的是有限维压力凸性，无需有限体积三阶余项的一致性。

## 4　解析性在何处必定丧失

在 (2) 的条件下，$P$ 在 $v$ 沿每条 $\ell_v(u)\ne0$ 的直线上均不可能有有限二阶 Taylor 展开。确实
$$
       \frac{B_v(\delta_L u)}{\delta_L^2}
                   \gtrsim_u L^3 k(L)^2\gtrsim L^{3-2b_*}\to\infty .
$$
所以不能从有限盒内非零磁场的解析 EFT 直接对零场体压应用解析隐函数定理。反之，若临界图 $j$ 在原点附近有一个 $C^2$ 延拓，且其一次项在 $D$ 的线性张成上为零，则 $j$ 在整个 $D$ 上恒零。因为对固定 $\xi\in D$，
$$
      s^{3-e}|j(\xi)|=|j(\delta_s\xi)|
                      \le C_\xi s^{2\min_{a>1}p_a}
                     \qquad(0<s\ll1),
$$
而 $2\min p_a>3$。一次项条件也可以去掉。把延拓的线性项按各个不同的 $p_a$ 合并，右端 Taylor 式变成有限和 $\sum_p s^p L_p(\xi)+O_\xi(s^{2\min p_a})$。每个非热 $p<3-e$，从最小幂依次比较即强制 $L_p(\xi)=0$。这条结论仍允许位于纯非热平面中的实际轨道。没有证明该延拓存在。

## 5　还留下哪种运动

对任一 $L_j\to\infty$ 使 $X_{L_j}\to Y$，长距条件保证 $D(X_{L_j})\to D(Y)$，用第 3 节的同一积分尾上盖。因而 (2) 的左侧趋于单变量函数 $F_Y\circ\ell_v$，没有其余方向的残留。对有两个不同长距积点的轨道，这给出同一凸函数在同一点的两份各向同性放大极限，二者法方向相同。凸性保证一阶导数，却不保证这种高于一次低于二次的放大极限唯一。这正是从压力出发还需控制的尺度自由度。

[density]: ../../20261212-ising-cft-independent/density.md
