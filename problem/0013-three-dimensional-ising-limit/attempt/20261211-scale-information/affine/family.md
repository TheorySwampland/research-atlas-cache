# 任意有限组实际切线的后验磁化在每个频率线性独立

ising-04，Lacia。沿用 [单窗稿](window.md)、[强偏置稿](bias.md) 和 [动量判据](spectrum.md) 的原模型、白报告及其候选前提。另用 t13s 的 [中心化平方 (3)](../../20261211-tangent-uniqueness/rigidity/square.md) 和 [体积区分 (3)](../../20261211-tangent-uniqueness/entropy/separation.md)。全篇在不同模型中输入**同一份**纯白噪声。没有假设两条切线的短程行为相同。

## 陈述

固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。取 $n$ 条实际磁切线，允许逐条乘正常数，所得 $X_1,\ldots,X_n$ 的场律两两不同。以 $m_i(x),C_i(x,y)$ 表按先验 $X_i$ 计算、输入纯白噪声 $W$ 的全空间后验信号均值和协方差。各 $m_i$ 有连续版本。令 $f$ 为非零实紧支 $L^2$ 窗，设
$$
        \Sigma_{ij}(k)=\int e^{ik\cdot z}
                   E[m_i(f)m_j(\tau_z f)]\,dz .
$$
则 $\Sigma(k)$ 为实对称矩阵，且
$$
                \boxed{\qquad
       \widehat f(k)\ne0\quad\Longrightarrow\quad \Sigma(k)\succ0 .
                         \qquad}                                    \tag{1}
$$
特别允许 $k=0$，$f$ 取任一正体积有界立方的指标。更强的局部结论为，对每个固定的 $x$，随机变量 $m_1(x),\ldots,m_n(x)$ 线性独立。

这里的正定性是对任意**固定**的一组不同场律，不声称任意逼近的模型对之间有统一缺口。若给来自实际格距的任意两条同一探针方差规范切线，都能在一个这样的频率使二阶矩阵奇异，便即得完整 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)，见[量词转换](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)。这项前件仍待证，不再需要所有切线先有尺度律。

## 规则和局部梯度

先对单个模型略去下标。$m$ 在同一份白噪坐标上沿任一紧支实方向 $v$ 的导数为 $Cv$。在有界域中这是条件矩母函数的微分。在全空间，对任意有界区域按局部平方范数取极限，使用 [06 端的均值界 (3)–(4)](../../20261211-c4-06-exterior-response/information/input.md)、[条件核 (3)–(4)](../../20261211-c4-06-exterior-response/information/kernel.md)，紧支平移可用 Gaussian 换测度。这些界对纯噪输入、确定有界偏置以及 [单窗稿 (2)](window.md) 的掩膜输入都可用。真报告下每个固定域的估计传给纯噪输入时只用局部条件密度和 [错配屏蔽 (2)–(3)](../../20261211-tangent-uniqueness/box/mismatch.md)。由于 $0\le C(x,y)\le K(x-y)$，在任何紧集上 $m$ 关于每一固定紧支方向的导数有确定的一致上盖。于是沿这些方向的平移导数也适用于 $m_i(x)$ 所组成向量的任一多项式，按局部空间和概率的任意有限次范数使用。这里 $K$ 是相应先验的二点核。

先取支在固定位置的实紧支 $g$。$m(g;W)$ 沿紧支仪器方向有实解析版本。若该方向为 $v$，有限模型中在 $u+i w$ 处的值等于按实偏置 $u v$ 计算的后验中
$$
           \frac{E[X(g)e^{i w X(v)}\mid\mathrm{报告}]}
                {E[e^{i w X(v)}\mid\mathrm{报告}]} .
$$
由 [单窗稿的复平移](window.md#复平移的多项式界)，或直接由二点上盖，分母在一条与测量域大小无关的窄条带内模至少 $1/2$。分子模至多实偏置下的 $|m(g)|$ 加 $C_g$，后者用条件方差上盖。实偏置下的 $|m(g)|$ 至多零偏置值加 $C_{g,v}|u|$。沿二幂大盒，在可数有理实偏置上几乎处处收敛，因而在条带上由全纯正规族和唯一性得到解析版本。正态坐标线及尾部论证同 [单窗稿](window.md#绝对连续性的二择)。特别地，若两个模型的 $m_i(g)$ 与 $m_j(g)$ 以正概率相同，则二者几乎处处相同。

## 空间连续性

取单个模型，写 $\beta<3/4$ 为滑动幂上指数。给定半宽 $\delta\le1$ 的小立方 $Q$，先在有限测量盒内撤去 $Q$ 中报告，记均值为 $m^0$，再按纯白噪声布朗坐标将其加回，时间从零到一。格上保持外报告不变，内报告的模型强度随时间增加，实际输入不带信号。由格上信号平方确定，得到 [小盒稿分母一节](../../20261211-conformal-locality/field/density.md#分母) 中的公式
$$
     dm_t(x)=\int_Q C_t(x,y)\,dW_t(y)
                       -\int_Q C_t(x,y)m_t(y)\,dy\,dt .
$$
同 [偏置稿磁化估计](bias.md#任意有界偏置下的磁化)，任意掩膜下 $m_t(y)$ 有所有固定阶矩界。第一项的括号由 $\int_Q K(x-y)^2dy\le C\delta^{3-4\beta}$ 上盖，漂移用 $K$ 本身。固定 $\delta$ 取格极限，有
$$
                     \|m(x)-m^0(x)\|_p
                              \le C_p\delta^{3/2-2\beta}.           \tag{2}
$$
这里 $m$ 先指有限测量盒版本。固定盒传递对撤去小立方的均值也成立，见 [测量展开 (5)](../../20261211-conformal-locality/field/base.md)，用同一背景白噪，并按局部 $dx$ 积分或几乎处处解释。外域大小不进常数。

在 $Q$ 的同心半盒，$m^0$ 对空间有 Lipschitz 常数 $C\delta^{-1-\beta}$。确实在格上该处无实场，故可用 [中心差分 (4)](../../20261211-conformal-locality/field/base.md) 的统一上盖。在固定盒极限，对紧支于半盒的光滑测试作格上分部求和即得分布导数有此上盖，无需把中心差分改为单步差分。这里和下文用 [无尺度律的约定](../../20261211-conformal-locality/stress/local.md)，未调用该基本稿的纯幂式 (2)。

取可数有理小盒和 (2)，在距为 $s\le1$ 的两点处选
$\delta\asymp s^{(5/2-\beta)^{-1}}$，得到
$$
             \|m(x)-m(y)\|_p\le C_p s^{(3/2-2\beta)/(5/2-\beta)} .
$$
先在空间几乎处处成立，再取大域极限。可在满测点集上按 $L^p$ 连续性延拓到每个位置，或先取局部平均再传。选 $p$ 任意大，用 Kolmogorov 连续性判据得到局部连续版本。此版本与其它模型共用相同噪声，联合平移不变。

## 对角附近的随机测度

取光滑紧支非负偶概率窗 $\rho$，$\rho_\epsilon(x)=\epsilon^{-3}\rho(x/\epsilon)$，$\eta_\epsilon=\rho_\epsilon*\rho_\epsilon$。定义
$$
 \begin{aligned}
     k_i^\epsilon&=\int\eta_\epsilon(z)K_i(z)\,dz,\\
     U_i^\epsilon(x)&=\int \eta_\epsilon(x-y)
                             [K_i(x-y)-C_i(x,y)]\,dy\ \ge0 .
 \end{aligned}
$$
则 $k_i^\epsilon\to\infty$，并且对任一可依赖整份 $W$ 的连续函数 $B$，只要支在固定紧集内，就有
$$
       \boxed{\quad
         \int B(x)U_i^\epsilon(x)\,dx
            \ \longrightarrow\ \int B(x)m_i(x)^2\,dx
                                   \quad\text{依概率} .\quad}       \tag{3}
$$
这里不要求 $B$ 本身是报告乘子，亦不对 $B$ 求梯度。

第一项的发散由短距二点下盖。先对固定光滑紧支 $b$，设
$$
       Q_{i,\epsilon}=\int b(z)
          \left[X_i(\rho_\epsilon(z-\cdot))^2-k_i^\epsilon\right]dz .
$$
由 [中心化平方 (3)](../../20261211-tangent-uniqueness/rigidity/square.md)，其先验二次范数趋零。给定任意大盒内的报告后求 $Q_{i,\epsilon}$ 的模型条件均值，再对纯白噪输入取一次范数，仍一致趋零。具体地，固定稍大盒 $B_0$ 包住全部信号支撑并留正间隔。给出 $B_0$ 内报告以后，支撑与 $B_0$ 外信号的条件相对密度有确定上盖，由 [任意实场赔率 (3)](../../20261211-tangent-uniqueness/box/posterior.md) 及其后固定分块论证。因此整个报告域上的条件均值的绝对值至多为
$$
          C E_i[|Q_{i,\epsilon}|\mid Y|_{B_0}] .
$$
此不等式在格上成立，先固定每个 $\epsilon$ 和外测量域，用固定盒密度和磁插入收敛或有界函数逼近传给连续场。外报告的高斯核只给非负权。对纯噪声输入取平均后，右端由
$C\|Q_{i,\epsilon}\|_{2,\mathrm{prior}}(E_\gamma p_{X_i,B_0}^{-1})^{1/2}$
上盖。最后一项有限，且盒子固定。此处不能直接对整个扩大域支付逆密度。

于是先去掉测量域外壁，再令 $\epsilon\downarrow0$，得到
$$
 \iiint b(z)\rho_\epsilon(z-x)\rho_\epsilon(z-y)
                 [K_i(x-y)-C_i(x,y)]\,dx\,dy\,dz
                        \ \longrightarrow\ \int b(z)m_i(z)^2dz
                                                               \tag{4}
$$
依概率成立。左侧的方括号非负，选在稍大紧区间上为一的非负 $b$，即可上盖 $\int_{\mathrm{原紧集}} U_i^\epsilon$，所以后者依概率有界。将 (4) 中的 $b(z)$ 换成 $b(x)$，误差由 $O(\epsilon)$ 乘该紧集质量上盖，故得到 (3) 的确定性版本。再以有限分片连续插值一致逼近随机连续 $B$，在每个固定分片上先用有限组确定性测试的依概率收敛，余项由一致误差乘上述紧集质量支付，即得 (3)。

## 从一条线性关系推出全部幂关系

写 $m(x)=(m_i(x))_{i=1}^n$。设 $\mathcal I$ 为在这组向量上几乎必然恒零的实多项式理想。可要求只在一个固定位置为零，由平稳性和空间连续性即得同时在全部位置为零。对 $P\in\mathcal I$，沿紧支仪器平移微分。高斯平移等价性以及前述局部梯度给出
$$
         \sum_i \partial_i P(m(x))\,C_i(x,y)=0
                                  \quad \text{几乎处处 }(W,x,y).
$$
先对可数稠密组方向求导再用局部二点上盖即可。与 $\eta_\epsilon(x-y)$ 相乘后对 $y$ 积分，用 (3) 得
$$
  \sum_i k_i^\epsilon\,\partial_i P(m(x))
       \ \longrightarrow\ \sum_i m_i(x)^2\,\partial_i P(m(x))
             \quad\text{对紧支光滑空间测试依概率成立}.           \tag{5}
$$

若有非平凡实线性关系，先选标号数最少的子族并重新编号，记关系为 $\sum_i a_i m_i=0$。每个 $a_i\ne0$，线性关系空间恰为一维。先将 (5) 用于 $P(z)=\sum_i a_i z_i$，得到
$$
               \sum_i a_i m_i(x)^2=D,\qquad
                            \sum_i a_i k_i^\epsilon\to D
$$
其中 $D$ 为确定常数。具体地，(5) 左侧的确定数列按任一积分为一的检验依概率收敛，决定同一个实极限，随即对其余空间检验也成立。再把 $\sum_i a_i z_i^2-D$ 代入 (5)，得到
$$
            \sum_{i\ge2} a_i(k_i^\epsilon-k_1^\epsilon)m_i(x)
                        \ \longrightarrow\ \sum_i a_i m_i(x)^3 .
$$
右侧按 (5) 的收敛方式理解。故每个 $k_i^\epsilon-k_1^\epsilon$ 收敛到某个实数 $d_i$，设 $d_1=0$。确实，若系数沿某列无界，除以最大绝对值并再抽取系数收敛子列，便在 $m_2,\ldots,m_n$ 上得到非平凡线性关系。若有两个不同聚点，作差得到同一矛盾。所有必要检验可取可数稠密组。只有一个标号时更早的 $k_1^\epsilon\to\infty$ 已排除关系。

现在对 (5) 中的任一 $P\in\mathcal I$，先除以 $k_1^\epsilon$，再删去共同项取极限。可知下列两种微分算子均保持 $\mathcal I$，
$$
         T=\sum_i\partial_i,\qquad
         V=\sum_i(d_i-z_i^2)\partial_i .
$$
因此 $[T,V]=-2\sum_i z_i\partial_i=-2E$ 及 $[E,V]=-\sum_i(d_i+z_i^2)\partial_i$ 也保持 $\mathcal I$。取线性组合，得到
$$
                \boxed{\qquad
           \left(\sum_i z_i^2\partial_i\right)\mathcal I
                                           \subseteq\mathcal I .\qquad} \tag{6}
$$
对原线性关系反复用 (6) 及一次 $T$，得 $\sum_i a_i m_i(x)^k=0$，对所有整数 $k\ge0$ 同时成立。由 Vandermonde 行列式，几乎每份样本的每个位置必有某两个分量相等。

## 相等的两个分量

对每个满足上一结论的连续样本，各个相等集合 $\{x:m_i(x)=m_j(x)\}$ 为闭集。有限个闭集覆盖一枚开球，至少一个有内点。因此存在固定一对 $i\ne j$ 及固定有理小球，使这对均值在该球内处处相等的概率为正。对球内一枚固定非零光滑紧支窗 $g$，所测均值在正概率上相等。由前述实解析性和输入的高斯尾平凡，遂几乎处处相等。平移 $g$ 并与任意紧支白噪声柱测试配对。如 [单窗稿的噪声配对](window.md#通过噪声配对恢复所有方向)，所得核在全空间平方可积，因为任意幂局部化及纯噪声的远处独立性。故
$$
                     m_i(v;W)=m_j(v;W)
                          \quad\text{对每个紧支实窗 }v.           \tag{7}
$$

下面核对 (7) 蕴涵 $X_i,X_j$ 同律。有限域内写 $L_D=\log p_{X_i,D}-\log p_{X_j,D}$。对一枚小立方 $V$，在输入中将 $V$ 换成独立纯噪。若输入全是纯噪，则 Gaussian Poincaré 在 $V$ 的坐标上给
$$
       E|L_D(W)-L_D(W')|^2
                         \le 2 E\int_V|m_{i,D}-m_{j,D}|^2 dx .
$$
由 (7) 和局部均值收敛，右端在 $D$ 穷尽时趋零。

同一结论以一次范数成立于下述两类输入。任选 $i,j$ 中一层为实际信号，掩膜内给真报告，其余给纯噪，掩膜可随 $D$ 改变。只要 $V$ 距测量域边界至少 $M$，当 $M\to\infty$ 时替换差的一次范数一致趋零，在外壁处亦有常数上盖。给出细节。对任一固定掩膜输入，替换差有大域极限，截到以 $V$ 为心半宽 $M$ 的盒的误差为任意 $O_N(M^{-N})$，且上盖对掩膜一致。这是 [06 端局部对数 (2) 及完整壳估计](../../20261211-c4-06-exterior-response/information/input.md)，将替换差写成给定其余资料时同一条件对数似然在两份内读数上的差，错配模型用 [错配后验的局部估计](../../20261211-c4-06-exterior-response/information/mismatch.md#所需局部比较)。只要实际和计算强度在各自固定单位，不用该稿对全尺度积分所加的二点比值假设。对任一有界掩膜，其输入与纯白噪声等价，所以替换差极限为零。欲对任意掩膜应用，把它截到含 $V$ 的同心半宽 $M$ 盒。截后输入在局部计算中的分布不变，有限掩膜上已有零极限，统一截断界即得结论。外壁处仅用单小盒对数矩上盖。

在大立方内沿固定小格逐个换入真实报告，起点全用纯噪，以两种真输入分别计算。按上述一次范数界，
$$
 \frac{D_{\rm KL}(P_{i,D}\Vert P_{j,D})+
       D_{\rm KL}(P_{j,D}\Vert P_{i,D})}{|D|}
     =\frac{E_{P_{i,D}}L_D-E_{P_{j,D}}L_D}{|D|}
                         \ \longrightarrow\ 0 .
$$
先对距边界至少 $M$ 的格取统一界，送盒宽后再送 $M$。起点的纯噪平均抵消。若两律不同，这与 [体积区分 (3)](../../20261211-tangent-uniqueness/entropy/separation.md) 矛盾。故不存在原先的线性关系，局部分量独立得证。

## 在每个动量检验

对相同实窗的交叉协方差，平稳性、正交不变性及翻号对称使它为实偶函数。具体地先取 $E[m_i(x)m_j(y)]$ 的径向核，再与窗的偶自相关卷积即可。纯噪局部化给任意幂衰减，谱矩阵因而实对称非负定。

若在 $\widehat f(k)\ne0$ 处奇异，取实零向量 $a\ne0$，令 $B=\sum_i a_i m_i$。将 [动量稿 (2)–(4)](spectrum.md) 中的 $G$ 换成 $B$，结论仍成立。这里混合导数对称正是 $C_i(x,y)=C_i(y,x)$，远尾按 [偏置稿 (11)](bias.md) 的固定偏置版本。对 $h(x)=\cos(k\cdot x)$ 于是有
$$
                    B(g;W+\lambda h)=B(g;W)
$$
对任一紧支光滑 $g$ 成立。取 $g$ 支在 $h>1/2$ 的小球内。由 [偏置稿 (4)](bias.md)，左侧方差趋零，而右侧中心化，所以各个这样的 $g$ 上 $B(g;W)=0$。按连续性 $B(0;W)=0$，与局部分量线性独立矛盾。这里不用计算仿射导数，强偏置稿中的 $\lambda$ 倍第一空间矩也可省。至此得到 (1)。
