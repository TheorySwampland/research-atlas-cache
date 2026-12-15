# 鬼边端点去掉质心和半径以后

沿用[端点稿 (1)–(9)](endpoint.md)的平均端点数坐标。此处先取居中的物理正高斯 $p(x)=e^{-|x|^2/2}$。两个结论用到不同的信息。

* 对任意给定的无界偶数集合 $\mathcal N\subset\{4,6,\ldots\}$，分别条件于端点总数 $n\in\mathcal N$，只看端点之间的位置形状。给定总数后的形状律若在全实格距收敛，就有 C。只须在一个任意小的、事先给定的两团形状邻域内作此检验。没有问总数的概率、剂量、端点质心或半径的分布。
* 在总平均数固定的变分压强中，质心对尺度二阶导数的贡献精确抵消。余项分成各阶相对半径的离散程度和条件平均数的非负平方余项。这一分解可在原格用连续平移平均精确实现。

采用[绝对磁化稿的紧性、矩界和 FKG](absolute.md)与[滑动红外界 (6) 和 MMS](noise.md#对角和混合的伸缩序)。下文不需共形性、正场质量隙或高阶解析延拓。

## 相对位置读数

取任意 $u_R>0$，零场原格在指数中加上
$$
            u_R\, R^{-3}\sum_z p(z/R)\sigma_z .
$$
如[端点稿](endpoint.md)展开通向同一鬼点的电流。条件于总端点数 $N=n$，对 $n$ 枚端点随机等可能编号，允许同站重复。其位置 $x_i=z_i/R$ 的概率正比于
$$
        \left(\prod_i p(x_i)\right)
                   E_0\prod_i\sigma_{z_i} .                         \tag{1}
$$
由此可见 $u_R$ 完全消失。令
$$
 \bar x=n^{-1}\sum_i x_i,\quad y_i=x_i-\bar x,\quad
 J=\sum_i|y_i|^2,\quad \omega=y/\sqrt J,\qquad
 \mathbb S_n=\{y:\sum_i y_i=0,\ \sum_i |y_i|^2=1\}.
$$
$J=0$ 时不读。固定单位向量 $e$，取 $\omega_*$ 为前 $k=n-2$ 个点都在零、后两点都在 $e$ 的形状。对每个 $n$ 任取非负连续权 $\psi_n$，只要求 $\psi_n(\omega_*)>0$。支撑可预先缩到 $\omega_*$ 的任意小邻域。记
$$
  L_{R,n}(\varphi)=
     \frac{E^\star[1_{\{J>0\}}\psi_n(\omega)\varphi(\omega)\mid N=n]}
          {E^\star[1_{\{J>0\}}\psi_n(\omega)\mid N=n]} .
$$

**形状定理。**
$$
 \boxed{\quad \mathrm C \quad\Longleftrightarrow\quad
    \forall n\in\mathcal N,\quad L_{R,n}\ \text{在 }\mathbb S_n
                           \text{ 上有弱极限} .\quad}                \tag{2}
$$
对单个固定 $n\ge4$，右端已迫使 $n-2$ 阶磁矩在所有方差切线上相同。物理空间的三个坐标轴保留，未除去旋转。

## 从格点表到极限角分布

只在证明中用 $p$ 窗方差单位。任一切线 $X$ 的偶矩张量记为非负测度 $S_j^X$。事实上格点矩测度由 GKS 非负，Wick 上盖给在各固定盒的质量界以及乘任意足够快降权后的尾界，光滑分离测试的极限便给测度收敛，包括高斯权下的弱收敛。进一步，
$$
 \prod_{\{i,l\}\in\pi} S_2^X(dx_i,dx_l)
 \ \le\ S_j^X\ \le\
 \sum_{\pi'}\prod_{\{i,l\}\in\pi'} S_2^X(dx_i,dx_l)                 \tag{3}
$$
对任一配对 $\pi$ 成立，右侧求和取全部配对。左侧用 GKS，右侧用 Wick，先在格点再传极限。允许二点有接触部分。平移不变性使每一对的质心带 Lebesgue 测度，故 $j\ge4$ 时右边每个乘积都不充总对角 $J=0$。因而 (1) 的角读数沿此列收敛到用 $\prod p\,dS_n^X$ 计算的读数。分母在极限严格正。确实在零和 $e$ 周围各取一个充分小的球，在两组内分别配对并用 (3)，任意非零非负光滑小窗的方差由探针比较严格为正。

在 $\mathcal V_j=\{y:\sum y_i=0\}$ 上写 $dS_j^X=d\bar x\,dK_j^X(y)$。平移不变性保证这一分解，约定 $d\bar x$ 是三维 Lebesgue 测度，坐标 Jacobian 吸入 $K_j^X$。给定 $n$，若 (2) 右端成立，沿同一条实现列把实半径 $R$ 换成 $sR$，$s>0$ 任意。用原来的位置单位，(1) 中的权变成 $\prod_i p(x_i/s)$，形状完全不变。积分掉质心，得到对每个 $s>0$，
$$
 \frac{\int \psi_n(\omega)\varphi(\omega)e^{-J/(2s^2)}\,dK_n^X}
      {\int \psi_n(\omega)e^{-J/(2s^2)}\,dK_n^X}
                     =L_n(\varphi).
$$
右边与 $s,X$ 都无关。因此按 $(r,\omega)=(\sqrt J,y/\sqrt J)$ 的推前有
$$
              \psi_n(\omega)\,dK_n^X=d\rho_X(r)\,dL_n(\omega).      \tag{4}
$$
对每个 $\varphi$ 比较 $r^2$ 的 Laplace 变换即可，乘一份高斯权后为有限测度。径向因子 $\rho_X$ 允许依赖整个切线。下节只用它在比值中消掉。

## 在薄远壳上消去未知径向因子

把 $n=k+2$ 枚标记分为两组。令 $u\in\mathcal V_k,v\in\mathcal V_2$ 是各组内减去本组质心的位置，$z\in\mathbb R^3$ 是第二组质心减第一组质心。于是
$$
                r^2=|u|^2+|v|^2+\alpha |z|^2,\qquad
                \alpha=2k/n .
$$
在 $K_n^X$ 中可用 $(u,v,z)$ 作坐标。两组质心换成总质心与 $z$ 的行列式模为一。选球面光滑非负 $\xi$，积分为正，支撑充分靠近 $e$。对非负光滑紧支 $F$、$G$ 分别在 $\mathcal V_k,\mathcal V_2$ 上，取固定 $0<\epsilon<1$。下面会用到
$$
 \begin{aligned}
 &\lim_{L\to\infty}\frac{1}{c_\epsilon L^3}
  \int_{L\le r\le(1+\epsilon)L}
      F(u)G(v)\xi(z/|z|)\,dK_n^X
       =K_k^X(F)K_2^X(G),\\
 &\hspace{12mm} c_\epsilon=\alpha^{-3/2}
          \frac{(1+\epsilon)^3-1}{3}\int_{S^2}\xi(\theta)\,d\theta .
 \end{aligned}                                                       \tag{5}
$$

**证明 (5)。** 两固定紧支正窗互隔 $D$ 时，任一切线的二点至多 $O(1/D)$。原格上用 MMS 及 $\chi_{DR}\lesssim D^2\chi_R$，每个跨窗配对的 $G$ 至多 $C\chi_R/(DR^3)$；格上归一分母的平方可比于 $R^3\chi_R$（使用未除体积的格点和）。据[正关联估计 (6)](absolute.md#由-fkg-得到独立性)，两组固定局部窗在一组远移时渐近独立，方向一致。固定矩一致可积，故矩也有此聚类。一般连续紧支的多点局部测试由有限个张量积一致逼近。两组各在固定直径盒内时其矩测度总质量与平移距离无关地有界，可直接用光滑正包络与 Hölder。

取一个紧支光滑概率密度 $\eta$。对第一组使用 $F(u)\eta(\bar x_1)$，第二组使用 $G(v)\eta(\bar x_2-w)$。这里 $\bar x_i$ 指组质心。对两组联用聚类，$|w|\to\infty$ 时积分趋于 $K_k^X(F) K_2^X(G)$。以 $L\le\sqrt\alpha |w|\le(1+\epsilon)L$ 及方向权 $\xi(w/|w|)$ 积分 $dw$，得 (5) 右端乘 $c_\epsilon L^3$ 及 $o_\epsilon(L^3)$。积分掉总质心后，左端给 (5) 的壳权在 $z$ 上卷积了一枚固定紧支概率密度，径向变量为 $\sqrt\alpha |z|$。在 $u,v$ 的固定支撑盒上，$|r-\sqrt\alpha|z||=O(1/L)$ 于该壳附近。去卷积和换回 $r$ 只影响有界厚度边带及 $O(1/L)$ 的方向权误差。前者有 $O(L^2)$ 个单位盒，后者有 $O(L^3)$ 个。每个 $z$ 单位盒的质量统一有界，乘一枚总质心单位盒再用前述局部质量界即可。故两项误差均为 $O(L^2)$。这证明 (5)。

现在对大 $L$ 定义纯方向函数
$$
 \varphi_{L,F}(\omega)
    =\frac{F(Lu/r)G(Lv/r)\xi(z/|z|)}{\psi_n(\omega)} .
$$
非零区域的 $u/r,v/r$ 为 $O(1/L)$，方向靠近 $e$，可令其余处为零使之连续。选择只在 $\psi_n$ 有正下界的邻域内进行。根据 (4)，
$$
 \rho_X([L,(1+\epsilon)L])\,L_n(\varphi_{L,F})
 =
 \int_{L\le r\le(1+\epsilon)L}
   F(Lu/r)G(Lv/r)\xi(z/|z|)\,dK_n^X.
$$
先除 $c_\epsilon L^3$，用 (5)，所得为
$$
                 K_k^X(F)K_2^X(G)+O(\epsilon)+o_\epsilon(1).         \tag{6}
$$
这里 $O(\epsilon)$ 与小 $\epsilon$ 无关地控制误差。确实把两个 $L/r$ 换成一，点态误差被 $C\epsilon$ 乘固定扩大支撑的正光滑包络控制，对这个包络本身用 (5)。

取同样的 $G$ 和另一枚 $F_0$，令 $G,F_0$ 在各自原点附近严格正。由 (3)，$K_k^X(F_0),K_2^X(G)$ 对每枚切线均严格正。用 (6) 的两式相除，固定 $\epsilon$ 足够小后 $L$ 充分大，得到
$$
    \frac{L_n(\varphi_{L,F})}{L_n(\varphi_{L,F_0})}
         =\frac{K_k^X(F)}{K_k^X(F_0)}+O_X(\epsilon)+o_{X,\epsilon}(1).
$$
左端与 $X$ 无关。比较任意两枚切线，先送 $L$ 再送 $\epsilon$，就得 $K_k^X$ 只差正常数，亦即 $S_k^X$ 只差正常数。

这个常数也已固定。$k=2$ 用方差一。$k>2$ 在第 $k$ 阶张量的 $k/2$ 对位置上放相同的正高斯 $p$，各对之间互相远移，聚类给每一条切线上同一个极限一；高斯尾可先截断。于是 $S_k^X$ 完全相同。若 $n$ 取无界集合，将多余槽成对同样送远，则得到每个固定偶数阶张量相同。翻号和矩确定性恢复全场律。单用固定 $n$ 也得到所有不超过 $n-2$ 的阶。反向 C 由 (1) 传极限即得 (2) 的右端。

这个论证的形状信息可以进一步缩小。只需比较上述 $\varphi_{L,F}$ 相对于 $\varphi_{L,F_0}$ 的权比，$L$ 只须沿任意固定无界数列取值。不过在这一说法中，(4) 只给**逐个固定 $L$** 的两个径向测度成比例；并不要求不同 $L$ 的径向因子先验相同。对每个足够大的固定 $L$，分母的极限严格正，由原点附近的 $F_0,G$ 和 (3) 中把两群分别配对得到，再对这对径向测度作 Laplace 反演和上述壳比较即可。

## 随机平移后的精确质心分解

取 $t=\log R$，把格原点再平移一个胞内的向量 $b\in[0,1)^3$，即 $x_i=(z_i+b)/R$。先按均匀 $db$ 和原自旋联合取期望，记
$$
 \mathcal Z(t,a)
    = \int_{[0,1)^3} E_0\exp\left(e^a R^{-3}\sum_z p((z+b)/R)\sigma_z\right)\,db
    =\sum_{n\ {\rm even}} e^{na} c_n(t).
$$
条件于端点及 $b$ 的联合权用此配分一次归一。换言之，平移量的后验密度正比于各自配分。$c_n$ 为 (1) 的总权再乘 $R^{-3n}/n!$ 后对 $b$ 积分。任意 $\lambda>0$ 取
$$
 H_\lambda(t)=\inf_a\{\log\mathcal Z(t,a)-\lambda a\}.
$$
目标对 $a$ 严格凸，唯一极小点满足 $EN=\lambda$。端点均值从零增到无穷，由任意高偶阶系数严格正得。$\lambda=1$ 对应[端点稿 (1)–(9)](endpoint.md)的归一，区别只在先作一次平移平均。本文不把平移混合当作铁磁 Gibbs 态使用。

对固定 $n>0$ 先固定所有格差 $z_i-z_n$，再对 $z_n,b$ 求和积分，质心遍历 $\mathbb R^3$。因原自旋矩只依赖格差，
$$
  \sqrt n\,\bar x\ \mid\ (n,y)\ \sim {\cal N}(0,I_3),\qquad
        \sum_i |x_i|^2=J+n|\bar x|^2 .                              \tag{7}
$$
所以质心部分是与相对位置独立的 $\chi_3^2$。$n=0$ 时约定 $J=0$。令 $E_n,\operatorname{Var}_n$ 表给定 $N=n$ 的矩，$\pi_n=\Pr(N=n)$，引入
$$
 \begin{aligned}
   \ell_n &= E_n J+3\,1_{\{n>0\}}-3n,\\
   r_n &= \operatorname{Var}_n J-2 E_n J .
 \end{aligned}
$$
固定格点和偏移时 $\partial_t\log(R^{-3n}\prod_i p(x_i))=\sum_i|x_i|^2-3n$，第二导数为 $-2\sum_i|x_i|^2$。由 (7) 质心方差六与二倍均值精确抵消。故
$$
               (\log c_n)'=\ell_n,\qquad
               (\log c_n)''=r_n.                                    \tag{8}
$$
微分仅对给定的高斯权，允许 $n=0$。相应的活动度变分公式为
$$
 \boxed{\begin{aligned}
 H'_\lambda(t)&=E\ell_N,\\
 H''_\lambda(t)&=\sum_n\pi_n r_n+
                   \min_c\operatorname{Var}(\ell_N-cN)\\
   &=\min_c\operatorname{Var}(J+3\,1_{\{N>0\}}-cN)-2EJ .
 \end{aligned}}                                                     \tag{9}
$$
这是对 $(t,a)$ 两坐标的 Hessian 取消 $a$ 方向的 Schur 补，因混合项为 $\operatorname{Cov}(\ell_N,N)$，$a$ 的二阶导数为 $\operatorname{Var}N>0$。所有原格微分都可在参数紧集上一项项进行，由高斯尾、固定格点自旋有界和阶乘分母支配。

(7) 的 $J,\omega$ 只含格点差，平移平均也不影响 (2)。确切地，若不作平移平均，每个固定 $n>0$、给定所有相对格差时，补回的相对权因子为
$$
  \sum_{k\in\mathbb Z^3}
          e^{-2\pi^2 R^2 |k|^2/n}\,e^{2\pi i k\cdot\bar z},
           \qquad \bar z=n^{-1}\sum_i(z_i-z_n).
$$
这是格上高斯和的 Fourier 级数，和一的差连同任意固定阶对数尺度导数都为 $O_{n,j}(e^{-c_nR^2})$。总数不截断时也可直接在切线取 (7)–(9) 的极限。对固定 $\lambda$，最优剂量与原格方差倒数可比，因在每个 $b$ 上方差统一可比，正窗 Wick 上盖控制小剂量的平均数，$\log\mathcal Z$ 的二阶矩下盖和凸性控制大剂量。用高斯窗及它的导数作统一指数矩控制，格移 $b/R$ 对测试窗只造成 $O(R^{-1})$ 的 Schwartz 半范数误差。故压强、两阶导数和最优剂量的极限不依赖平移处理。此处对剂量的收敛是先以零场标准差换单位再说。

## 活动度混合保留的平方

把 $\pi_n=e^{na}c_n/\mathcal Z$ 代入 (9)。以下 $i,j,k$ 都在含零的偶数上求和。对任意剂量 $a$，取 $\lambda=EN$，则
$$
 \begin{aligned}
 \mathcal Z^3\operatorname{Var}(N)\, H''_\lambda
   &= \Big(\sum_i e^{ia}c_i r_i\Big)
      \sum_{j<k} e^{(j+k)a} c_j c_k(k-j)^2\\
   &\quad+\sum_{i<j<k}e^{(i+j+k)a}c_i c_j c_k
     \big[(j-i)(\ell_k-\ell_i)-(k-i)(\ell_j-\ell_i)\big]^2 .
 \end{aligned}                                                      \tag{10}
$$
右侧 $i$ 是非负整数。第二项是 $1,N,\ell_N$ 的 Gram 行列式乘 $\mathcal Z^3$，按三行子式展开即可。若每阶 $r_n\ge0$，则所有强度同时有 $H''_\lambda\ge0$。若同一尺度有任意一个正强度取等，则每阶 $r_n=0$ 且 $\ell_n/n$ 对所有正偶数相同。这是各阶径向行为的约束，未直接确定角分布。

在一枚实际切线上，若这两项取等在一个开尺度区间成立，(8) 给该区间每个 $c_n(t)$ 精确按 $e^{-n\Delta t}$ 伸缩，$\Delta$ 同阶无关。于是 $N=n>0$ 时，$J$ 的 Laplace 变换为
$$
 E_n e^{-s J}=(1+2s)^{-((3-\Delta)n-3)/2},\qquad s\ge0 .              \tag{11}
$$
确实加 $e^{-sJ}$ 后相对位置的高斯尺度从 $e^t$ 变为 $e^t/\sqrt{1+2s}$，积分掉质心的显式系数为常数乘 $e^{-3(n-1)t}$。先取区间内的 $t$ 和小 $s$ 再由解析性延拓。形状和 $J$ 的独立性还需角向输入；(11) 单独不提供。

## 可以直接检验的缺口

在 (8) 中对固定 $n$ 加任何非负的角权 $w(\omega)$，在总对角置零，记所得系数 $c_{n,w}$。设 $w$ 支在 $\psi_n>0$ 的区域，且 $0\le w\le\psi_n$。只要 $w\not\equiv0$，充分细格上分母严格正，因最近邻正键让任一偶数格标的磁矩严格正，格点形状稠密。写 $D_t=E_{n,w}J-E_{n,\psi_n}J$，条件分布由相应的权再归一。则在平移平均后的真实格表上
$$
 \begin{aligned}
 \partial_t\log(c_{n,w}/c_{n,\psi_n})&=D_t,\\
 \partial_t(e^{2t}D_t)
    &=e^{2t}(\operatorname{Var}_{n,w}J-\operatorname{Var}_{n,\psi_n}J).
 \end{aligned}                                                      \tag{12}
$$
所以只要在 (2) 的每一个角向比较中，相对半径平方的**条件方差差**最终保持一个方向，角权比就收敛。方向可逐权选择。确实由 (12) 导数最终至多再变号一次，系数比在 $[0,1]$ 内。去掉平移平均的相对误差随尺度指数下降。这一充分条件不要求先选磁尺度指数，也没有要求每个 $r_n$ 各自同号。

反过来若 C 失败，某个固定 $n$ 和固定 $w$ 的条件方差差必须无限次出现严格正值和严格负值。更定量地，写 $\tau=\log R$，$V(\tau)=\operatorname{Var}_{n,w}J-\operatorname{Var}_{n,\psi_n}J$，则可选 $w$ 介于两个固定正常数倍的 $\psi_n$ 之间，使
$$
           \int^\infty V(\tau)_+\,d\tau=
           \int^\infty V(\tau)_-\,d\tau=\infty .                     \tag{13}
$$
此时 $w$ 可以从任一不收敛的 $L_{R,n}(\varphi)$ 取 $\psi_n(1/2+\epsilon\varphi)$，$\epsilon$ 充分小。若任一积分有限，由 $D'+2D=V$ 的指数核公式，$D$ 相同符号的一侧也可积。又其原函数有界，于是另一侧可积，原函数收敛，与所选角读数振荡矛盾。当前尚未在原格上排除 (13)。


## 更强的单列识别

还可完全去掉在 (4) 中改变实现半径的步骤。以下固定 $n=k+2\ge6$，取任意两枚实际切线 $X,Y$，都按 $p$ 方差定标。**若它们在一个且同一个高斯宽度下的加权角律相同，就有 $S_k^X=S_k^Y$。** 这里不要求角律在任一条切线自己的其他尺度也相同。因此对任一给定半径列，只要 (2) 的读数沿这列收敛，便有这列上的场律与全部混合矩收敛。没有据此把一条几何列的收敛当作 C。

证明的要点是让最后两个位置靠得很近，但在取格距极限时仍有固定物理宽度。先在零场原格上取源集 $A=(x_1,\ldots,x_k)$ 和两枚标记 $a,b$。GKS 和电流切换给
$$
 0\le E[\sigma_A\sigma_a\sigma_b]-E\sigma_A\,G(a-b)
 \le\sum_{i\ne j}G(a-x_i)G(b-x_j)E\sigma_{A\setminus\{i,j\}} .       \tag{14}
$$
左边是 $A\triangle\{a,b\}$ 与空源双流中 $a,b$ 不通的权。此时 $a$ 所在分量含至少一枚 $x_i$，切换 $a,x_i$ 并放去所有事件约束，上盖为 $\sum_i G(a-x_i) E[\sigma_{A\setminus i}\sigma_b]$。再对 $b$ 使用一次零场配对递推即可。可用有限自由耗尽，重标记按奇偶处理。传极限得相同的测度不等式。

在 $\mathcal V_2$ 选光滑 $0\le w\le1$，在单位球等于一，支在两倍球。写
$$
       b_X(s)=\int w(v/s)\,dK_2^X(v),\qquad s>0 .
$$
由滑动红外上界及固定倍数比较，任意 $s,t>0$，
$$
 c\min(1,t^2)\le b_X(st)/b_X(s)\le C\max(1,t^2),\qquad
                         |s b_X'(s)|\le C b_X(s).                  \tag{15}
$$
确实球内质量可由实宽 $sR$ 的格点行和除以 $\chi_R$ 作双边常数比较。上下各用平滑内外权，中心坐标另乘固定积分一的紧支光滑权。对每个固定 $s$，平移整数格求和对中心权给统一的 Riemann 近似，故比较常数与 $s$ 无关。导数的权绝对值由两倍球指标上盖。特别地 $b_X(\epsilon)\gtrsim\epsilon^2$。同一比较与 MMS 给二点位移测度在 $|z|\asymp r>0$ 处的密度上盖 $C r^{-3}\max(1,r^2)$，不排除零点质量。

记 $s=|u|$，这次 $u$ 为前 $k$ 枚的居中向量。以任意 $t>0$ 以及小 $\epsilon>0$ 取
$$
     \Phi_{\epsilon,t}
       =\varphi(u/s)\,\xi(z/s)\,w\big(v/(\epsilon t s)\big).         \tag{16}
$$
$\varphi$ 连续，$\xi$ 光滑紧支在 $\mathbb R^3$ 内某个固定开球，该球的中心在 $L e$ 且 $L$ 充分大。$\Phi_{\epsilon,t}$ 只读方向。因 $z/s$ 受限，$v/s$ 小，令 $s=0$ 时取零给连续函数。在其支撑上 $\psi_n$ 有正下界，可在角律中测试 $\Phi_{\epsilon,t}/\psi_n$。令
$$
 I_X(\epsilon,t)=\int e^{-r^2/2}\Phi_{\epsilon,t}\,dK_n^X .
$$
由 (14) 得
$$
 \begin{aligned}
 \frac{I_X(\epsilon,t)}{b_X(\epsilon)}
 &=\int s^3 \varphi(u/s)
       \int \xi(a)e^{-(1+\alpha|a|^2)s^2/2}\,da\
          \frac{b_X(\epsilon t s)}{b_X(\epsilon)}
                           \,dK_k^X(u)+o(1).                         \tag{17}
 \end{aligned}
$$
主项把最后一对独立出来，令 $z=sa$。去掉 $e^{-|v|^2/2}$ 的误差在除后为 $O_t(\epsilon^2)$，由 (15) 及高斯尾即得。对 (14) 右边，在 $d\le s\le2d$ 的二幂壳，两个跨团二点各至多 $C d^{-3}\max(1,d^2)$。各固定自由位置的积分只在大小 $O(d)$ 的盒中。具体地，先让第一组质心在边长 $d$ 的盒中积分再除以 $d^3$；两枚被抽走的组内位置共给 $O(d^6)$，最后两枚的体积为 $O_t(\epsilon^3 d^6)$，其余 $k-2$ 槽按 (3) 给 $C[d^3\max(1,d^2)]^{(k-2)/2}$。故整个壳上交叉误差至多
$$
 C_t\epsilon^3 d^{3k/2}\max(1,d^2)^{(k+2)/2}\,e^{-d^2/2}.
$$
总和为 $O_t(\epsilon^3)$，除以 $b_X(\epsilon)$ 仍趋零。$k\ge4$ 保证 $K_k^X$ 在 $s=0$ 没有原子。

沿任意 $\epsilon\downarrow0$ 再抽共同子列，使 $b_X(\epsilon z)/b_X(\epsilon)$、$b_Y(\epsilon z)/b_Y(\epsilon)$ 在正紧区间一致趋于 $a_X(z),a_Y(z)$。由 (15) 它们严格正且在一处取一。固定 $\varphi=1,t=1$ 和一枚非零正 $\xi$，(17) 两边的极限有限严格正。由于两枚加权角律相同，所有 $I_X,I_Y$ 都只差一个与 $\epsilon,t,\varphi,\xi$ 无关的正倍数，故除以各自 $b(\epsilon)$ 后，极限也只差同一个正倍数 $c$。

现在改变 $\xi$，由连续性可在 (17) 中把 $a$ 固定在该开球的任一点。因而 $(1+\alpha |a|^2)/2$ 遍历一开区间。对 $s^2$ 作 Laplace 唯一性，并使用所有 $\varphi$，得到
$$
            a_X(t|u|)\,dK_k^X(u)=c\,a_Y(t|u|)\,dK_k^Y(u)
                    \qquad(t>0).                                    \tag{18}
$$
用可数个正有理 $t$ 后再由连续性延拓。对几乎处处的 $u\ne0$，可取 $t=1/|u|$，两项未知的短距因子恰好同时为一。故 $K_k^X=cK_k^Y$。用前述远对聚类得到 $c=1$。

这一证明也允许在 (16) 的记录中只比较不同 $\varphi,\xi,t$ 对一枚固定参照 $(1,\xi_0,1)$ 的比值。作为场唯一性的充分条件，可先取两格距趋零的差值上极限，再令 $\epsilon\downarrow0$ 要求该上极限为零。必要性只需在每个固定 $\epsilon$ 看 (16) 的极限。这里的探测区域随 $\epsilon$ 变窄，并没有把格距极限同缩小团内距离的极限交换。

## 一侧半径涨落与单条切线的固定性

这一步把[三尺度弦差稿中把两个缩本合在一起的办法](chord.md#两个远隔的尺度共用一张窗)用到角读数。仍取任意无界的偶数集 $\mathcal N$，只看 $n\ge6$。对每个 $n$ 只在 $\omega_*$ 附近一枚预定开邻域中取非负连续角权 $w$，支撑紧含于此邻域。条件于 $N=n$ 后再用 $w$ 重权。令 $w$ 在 $J=0$ 时为零。则
$$
 \boxed{\quad
 \begin{gathered}
 \text{对所有这些 }n,w\not\equiv0,\quad
 \limsup_{R\to\infty}
   [\operatorname{Var}_{n,w}(J)-2 E_{n,w}J]\le0
 \end{gathered}
 \quad\Longleftrightarrow\quad
 \begin{gathered}
 \text{每枚切线各自有全倍率尺度律，}\\
 \text{指数可先依赖切线。}
 \end{gathered}\quad}                                              \tag{19}
$$
对必要性，取固定切线。幂律使加权 $c_{n,w}(t)$ 的对数仿射，故 (8) 等号给出零。须保证条件分母不消失。若采用所有非零连续权，可以直接用同一组 [MMS 和滑动红外界](noise.md#对角和混合的伸缩序) 另加[滑动严格下幂](../../20261211-critical-magnetic-path/paper/scale.tex) 的 $q(R)\asymp\chi_R/R^3$，使每个切线二点在固定远离零的环带有严格正的密度下盖，(3) 即足够。若只用本篇原有输入，可把 (19) 的角权限定为下文实际用到的两份非负权的正和，且每份 $\varphi$ 在整个角球上严格为正，$\xi$ 在一枚开球中为正。此时 (3) 在两群内分别配对，$k\ge4$ 可使第一组内部半径处于一正紧段，第二对接触或近合均被接纳。具体地，二点在任意原点邻域有正质量，且第一组内至少有两对可由质心平移拉开；群间中心再独立安放即可。这个限制版不增加输入。两种版本在各自前提下都可用原格固定中心或平移平均的读数。

为证充分性，在一枚切线 $X$ 上变动对数宽度 $\tau$。由 (8) 与固定阶在各宽度上传极限，对每个允许的角权，
$$
 F_w(\tau)=\int w(\omega)\exp[-r^2 e^{-2\tau}/2]\,dK_n^X
$$
对数凹，因为略去的因子是常数乘 $\exp[-3(n-1)\tau]$。对任意两份允许的单项权，任意正系数的和也有这个性质。

在 (16) 中把近对宽度参数改记为 $b>0$，令 $\epsilon\downarrow0$。只取一次使 (15) 的剖面趋于 $a_X$ 的子列。由 (17) 的同一证明，在每个固定 $\tau$ 上有
$$
 \frac{F_{\Phi_{\epsilon,b}}(\tau)}{b_X(\epsilon)}
 \longrightarrow
   \int \xi(A)\,G_{\varphi,b}\left(\tau-\tfrac12\log(1+\alpha |A|^2)\right)\,dA,
 \qquad
 G_{\varphi,b}(t)=
  \int s^3\varphi(u/s)a_X(bs)e^{-s^2 e^{-2t}/2}\,dK_k^X(u).          \tag{20}
$$
这里 $\varphi>0$ 连续，$\xi\ge0$ 支在任意充分远、方向近 $e$ 的一枚小开球。每组参数先固定再令 $\epsilon\to0$，所以不要求原格的上极限对缩角速度一致。再令两份 $\xi$ 各自逼近点质量，正函数的对数凹性在逐点极限下保留。于是对任意 $A_1,A_2>0$、任意两份 $\varphi_i,b_i$ 和任意实数 $t_1,t_2$，
$$
         A_1 G_{\varphi_1,b_1}(\tau+t_1)
         + A_2 G_{\varphi_2,b_2}(\tau+t_2)
              \quad\text{关于 }\tau\text{ 对数凹}.                   \tag{21}
$$
确实 (20) 中允许的时间平移包含一整条左半轴，再把两项共同平移即可。

每个 $\log G$ 的斜率非负且非增，两端有有限极限。左端有限由 (15)、(3) 的球质量下幂给出，下面写明一种下界。在 $0<r\le1$ 的相对位置区域，使第一组的 $k/2$ 对的位移均小于 $c r$，各对质心相隔量级 $r$，整体质心除去。位置体积给 $c' r^{3(k/2-1)}$，每对由 (15) 给至少 $c''r^2$。其上 $s\asymp r$，故 $G_{\varphi,b}(\log r)$ 至少是 $r$ 的一个固定幂乘正常数。右端有限直接由单调性。若同一函数的两端极限为 $d_->d_+$，取 (21) 的两份为同一函数，$A_i=1/G(t_i)$，将 $t_1,t_2$ 分别趋向负、正无穷。得到 $e^{d_-\tau}+e^{d_+\tau}$ 对数凹，矛盾。故所有函数都是单指数；再混合两份不同函数，指数也必须相同，记 $d$。

由 $G(t)\to0$ 于 $t\to-\infty$ 得 $d>0$。对 $s^2$ 反演 Laplace 变换，(20) 表明每个 $b>0$ 都使
$$
             s^3 a_X(bs)\,dK_k^X(u)
                    =s^{d-1}\,ds\,d\mu_b(u/s) .                    \tag{22}
$$
因正 $\varphi$ 任意，等式对全部角测试成立。比较 $b$ 与一，得到 $a_X(bs)/a_X(s)$ 与 $s$ 无关，先对几乎处处再由连续性补齐。$a_X(1)=1$，故 $a_X(s)=s^\gamma$。这就证明 $K_k^X$ 齐次。若 $D_l f(x)=l^{-3}f(x/l)$，则 $E X(D_l f)^k=l^{-k\Delta_{X,k}} E X(f)^k$。

最后用 Wick 和正窗矩下界，$E X(D_l p)^k$ 与 $[E X(D_l p)^2]^{k/2}$ 在所有 $l>0$ 上一致可比，因此所有已测 $k$ 的指数必须相同，记 $\Delta_X$。每个测得的 $k$ 阶全张量在伸缩并乘回 $l^{\Delta_X}$ 后不变。用 (6) 后的远对拆分，先由任一 $k$ 恢复相同的二点单位，再逐阶恢复不超过 $k$ 的全张量。$k$ 无界给出全场尺度律。式 (19) 没有排除不同固定切线之间的慢漂移。
