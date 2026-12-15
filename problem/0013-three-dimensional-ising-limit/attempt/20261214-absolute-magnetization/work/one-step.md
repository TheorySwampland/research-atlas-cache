# 分离恰好一格的概率与全场唯一性

采用[分离距离](separation.md)和[单阈值反演](separation-limit.md)的题定模型与候选输入。本篇把距离阈值固定在**一个原始格距**，同时只用保持立方对称和严格对数凹的输入窗。归一因子是已知的几何幂，与未知的磁维数无关。

## 命题

令 $\langle x\rangle=\sqrt{1+|x|^2}$，$P(x)=c\exp(-\langle x\rangle)$，$\int P=1$。固定任意 $0<\epsilon<1/4$。取所有非负、光滑紧支、在坐标置换和逐轴反射下不变的 $h$，限制
$$
    \|h\|_\infty+\|\nabla h\|_\infty+
       \sup_x\langle x\rangle^3\|\nabla^2 h(x)\|_{\rm op}<\epsilon .
$$
置 $f=P(1+h)$，$p_{R,f}(i)=f(i/R)/\sum_j f(j/R)$。因 $\nabla^2\langle x\rangle\succeq\langle x\rangle^{-3}I$，这些窗严格对数凹，特别逐柱对称非增。则
$$
 \boxed{\quad
       \mathrm C\quad\Longleftrightarrow\quad
       \text{对每个上述 } f,\quad
            R^2\,\Pr(L_{p_{R,f}}=1)\ \text{在实 } R\to\infty
                          \text{ 时收敛}.
 \quad}                                                            \tag{1}
$$
只测将同一窗的一半向上平移一格前后的远端响应。充分性不要求各窗的极限相同。每张固定窗的序列非负且有界，但尚未证明其极限存在。下文还给无需指定参考窗的跨任意两格距上盖。

## 一格平移的二阶项

用 $E_X$ 表[位置稿 (9)](pair.md)中的切线熵，$u_R M_R\Rightarrow X$。写 $\partial=\partial_{x_3}$。有
$$
 \boxed{\quad
   8\log2\ \lim_R R^2\Pr(L_{p_{R,f}}=1)
      =-\frac{D^2 E_X(f)[\partial f,\partial f]}{\int f}
      =\frac{D E_X(f)[\partial^2 f]}{\int f}.
 \quad}                                                            \tag{2}
$$
这里的极限只沿给定的切线列。右端在 $[0,\int|\partial f|^2/f\,/(\int f)]$ 内。第二个等号是 $E_X$ 对连续平移不变的二次微分。

先交代传递和微分的依据。写 $v_R(f)_i=R^{-3} f(i/R)$。对固定正光滑窗 $f$，假定 $c_1P\le f\le C_1 P$，方向 $b_j$ 满足 $|b_j|\le C P$ 且采样 Riemann 和收敛。以下只取光滑方向。在原点的小复多圆盘内，
$$
   E_q(v_R(f+\sum z_j b_j))
       -\left(\sum_i v_R(f+\sum z_j b_j)_i\right)\log u_R
          \longrightarrow E_X(f+\sum z_j b_j)                     \tag{3}
$$
局部一致，允许各个固定阶导数。对实参数用[位置稿 (9)](pair.md)的分组证明，尾部从高斯换成指数仍有 $\sum w(1+|\log w|)<\infty$ 的一致支配。对复参数，将左边的积分换成场强 $s=u_R t$ 后，补偿项就是质量乘 $\tanh t$。在正实部小盘中，沿用[竖柱交叉稿的解析性](column.md#从正混合扩到非负密度)。零端用一次消去及 Wick 得 $O(t^3)$，大强度对实中心窗先截到物理半径 $C\log(2+t)$，内部的远端一次范数上盖及外部质量乘 $t$ 给 $O((1+\log(2+t))^{3/2})$。正实部的圆盘估计把它传到复参数。于是有一致局部上盖及实轴收敛，得 (3)。同样的上盖在全部相对有界方向上一致，只须以 $\sup |b_j|/P$ 指定半径。因而在实基点附近，对相对一致小扰动可用带一致余项的 Taylor 公式。

取 $p=p_{R,f}$，$p'=\tau_1p$。定义一维函数 $e_R(s)=E_q(p+s(p'-p))$。由平移不变性，$e_R(0)=e_R(1)$。于是
$$
 \begin{aligned}
   \log2\ \Pr(L_p=1)
        &=e_R(1/2)-\tfrac12[e_R(0)+e_R(1)]\\
        &=-\tfrac18 e_R''(0)+O_f(R^{-3}).
 \end{aligned}                                                     \tag{4}
$$
因为 $p'-p=R^{-1}v_R(-\partial f+O_f(P/R))/\sum_i v_R(f)_i$，一致的相对三阶上盖给最后一项。由[熵的齐次式](entropy.md)及 (3)，$R^2 e_R''(0)$ 趋于 $D^2 E_X(f)[\partial f,\partial f]/\int f$。一次项抵消是 $R^2$ 的来源。由[熵稿 (3)](entropy.md)及平移不变性得其余结论。特别地，有界性甚至可从格上的 Shannon 熵差上盖直接读出，无须复参数。

## 恢复全场

设 (1) 的右侧成立，任取两枚切线 $X,Y$，令 $D=E_X-E_Y$，于是 $D$ 正一次齐次且平移、立方对称不变。由 (2) 和坐标置换，对全部上述 $f$，
$$
                         D'(f)[\Delta f]=0.                       \tag{5}
$$
这里 $D'$ 表泛函 $D$ 的一阶导数。取任一非负光滑紧支、立方对称的 $p$。代入 $P+s p$，充分小正 $s$ 由假设给 (5)，正实轴内的每个紧段都有相对于 $P$ 的共同上下界，故由 (3) 所用的解析性在所有 $s>0$ 上成立。由齐次性，也适用于 $\eta P+p$，$\eta>0$。

令 $p$ 归一到概率，$p_t=p*\gamma_t$。给 $p_t$ 乘扩大中的光滑径向截断，函数及其前两阶导数都在相对于 $P$ 的一致范数中趋于原窗和原导数。故在任意紧正时间段
$$
       2\partial_t D(\eta P+p_t)
          =D'(\eta P+p_t)[\Delta p_t]
          =-\eta D'(\eta P+p_t)[\Delta P].
$$
最后一项绝对值至多 $C_{p,t}\sqrt\eta$。确实，对 $E_X,E_Y$ 分别用[位置稿 (3)](pair.md)及两端边缘，在 $v=\eta P+p_t$ 有
$$
    |D E_X(v)[\Delta P]|
        \le\left(\int|\nabla v|^2/v\right)^{1/2}
              \left(\int|\nabla P|^2/v\right)^{1/2}.
$$
该式不要求质量一，按齐次性直接成立。第一因子由 $p_t$ 和 $P$ 的 Fisher 信息控制，第二因子至多 $C/\sqrt\eta$。在此处也可由极限熵的平移不变性对 $D E_X(v)[\partial_j P]$ 同时平移两窗求导，再用 Shannon 型的 Hessian 上盖。故先在任意紧时间段积分再令 $\eta\downarrow0$，得 $D(p_t)$ 与 $t$ 无关。

送 $t\downarrow0$，有 $D(p_t)\to D(p)$。送 $t\to\infty$，由[位置稿 (6)](pair.md)，$|D(p_t)-D(\gamma_t)|\le\operatorname{Var}(p)/(2t)$。比较任意两个这样的 $p$，得 $D$ 在全部立方对称的光滑紧支概率窗上恒定。

最后去掉立方对称。取任意紧支光滑概率窗 $g$，将它平移到 $L(1,2,3)$，对立方群的全部 $48$ 个像作等权平均。各中心两两相距至少 $L$。这是一张立方对称概率窗。由[分离定律反演](separation-limit.md)中所用的远离渐近可加性，$D$ 在该平均上的值趋于 $D(g)$。所以 $D$ 在全部概率窗上恒定，由[远端熵 (8)](entropy.md)和[三次型反演](remote.md)得两切线同一射线。正向由 (2) 直接得到。

## 有限原格上的误差公式

还有一个完全离散的版本。不需 (3) 的解析性，不用选择任何切线。取格概率表 $p$，令
$$
   T_i p=\tfrac12(p+\tau_{e_i}p),\quad
   P_0=p,\quad P_{j+1}=T_{1+(j\bmod 3)}P_j ,
     \qquad
     b_j(p)=\frac{E_q(P_{j+1})-E_q(P_j)}{\log2}.
$$
若 $p$ 逐轴对称递减，每一步都是当时的窗在下一坐标方向分离一格的概率。因为相邻平均把相应轴的对称中心移半格，仍逐侧非增。镜面恰在格站或键中点，[分离稿 (3)–(4)](separation.md)仍适用。一般格表也可用归一化 Jensen 差 $0\le b_j\le1$。

对任意两张有限二阶矩概率表 $p,r$，定义
$$
            S_n(p,r)=(\log2)\sum_{j=0}^{3n-1}[b_j(r)-b_j(p)].
$$
则
$$
 \boxed{\quad
     |E_q(p)-E_q(r)-S_n(p,r)|
            \le \frac{C}{n}\,[1+\operatorname{Var}(p)+
                                            \operatorname{Var}(r)] .
 \quad}                                                            \tag{6}
$$
这里的方差只指从格表选出的空间位置，按格距离平方计算。

事实上，$P_{3n}=p*B_n$，其中 $B_n$ 在三个轴上都是独立的 $\operatorname{Bin}(n,1/2)$。按熵分解两边的凹性，
$$
  0\le E_q(p*B_n)-E_q(B_n)\le
       \mathcal H(p*B_n)-\mathcal H(B_n)
                   \le C(1+\operatorname{Var}(p))/n.                \tag{7}
$$
前两项先对有限截断表使用再传递，有限二阶矩使尾部 Shannon 熵可控。最后一步，给每个格点加独立的单位小胞均匀位移，微分熵恰等于原离散熵。用高斯最大熵及协方差的迹，
$$
    \mathcal H(p*B_n)\le \tfrac32\log\left(2\pi e
                       [n/4+\operatorname{Var}(p)/3+1/12]\right).
$$
又 $\mathcal H(B_n)=\tfrac32\log(2\pi e n/4)+O(1/n)$。为看出误差阶，一维 $K\sim\operatorname{Bin}(n,1/2)$ 在 $|K-n/2|\le n/4$ 内用 Stirling 展开负对数概率，令 $x=K-n/2$，得到
$$
      \tfrac12\log(\pi n/2)+2x^2/n
                         +O(1/n+x^2/n^2+x^4/n^3).
$$
$E x^2=n/4,\ E x^4=O(n^2)$，补集概率指数小且负对数概率至多 $n\log2$。三坐标相加即得所用公式。对两张表作 (7)，再把起末熵差按每步相加，得 (6)。

例如两张固定窗的格表分别为 $p_R,r_R$。任意 $S\ge R\ge1$、$T\ge1$，在两端独立取 $n_R=\lceil T R^2\rceil$、$n_S=\lceil T S^2\rceil$，就有
$$
 \begin{aligned}
   &\big|[E_q(p_R)-E_q(r_R)]-[E_q(p_S)-E_q(r_S)]\\
   &\hspace{12mm}{}-S_{n_R}(p_R,r_R)+S_{n_S}(p_S,r_S)\big|
                      \le C_{p,r}/T .                              \tag{8}
 \end{aligned}
$$
只需两张窗各自的空间二阶矩为 $O(R^2)$。这是同一格上精确相加后的余项，和 $S/R$ 无关。每个和的长度随自己的半径平方增长，不能据此推断各项误差可以不加权地相加。

取 $p=\delta_0$ 还有
$$
          E_q(B_n)=(\log2)\sum_{j=0}^{3n-1} b_j(\delta_0).
                                                                    \tag{9}
$$
因此在二项窗上，新的磁化单位 $e^{-E_q(B_n)}$ 是由一格分离概率逐步乘出来的。整数宽度 $n$ 对应格半径 $\sqrt n$。若 C 成立，得到该指数的纯幂还需检验
$$
      (\log2)\sum_{j=0}^{3n-1} b_j(\delta_0)
                           -\frac{\Delta}{2}\log n
                          \quad\text{有有限极限}.                  \tag{10}
$$
这是充要条件。确实二项窗在去掉整数平移后，按 $\sqrt n$ 换算的格胞密度趋于协方差 $I_3/4$ 的高斯密度，并有公共高斯上盖。由上述 Stirling 界在中心区域得到此结论，外区用二项尾界并略减指数。照[位置稿 (9)](pair.md)作单位盒截断即可传递 $E_q(B_n)-\log u_{\sqrt n}$。C 下通常单位的正则变化使 $\sqrt n$ 与 $\sqrt{n+1}$ 之间的换算趋于一，故沿这列足以判断全实半径的纯幂振幅。

## 一个真实观察站，不取第二次无穷远极限

上面的 $q$ 用无穷远端。可以把 (1) 改成每个格距只观察一枚实际自旋。预先取任意 $D_R/R\to\infty$ 的正整数 $D_R$，例如 $\lceil R\log(2+R)\rceil$。读 $z_R=(D_R,0,0)$。给格上相距一格、中心在 $\pm e_3/2$ 的两张窗
$$
  p_i^\pm=c_R\,\mathbf1_{\{|i_1|,|i_2|\le D_R/4\}}
                      f\big((i\mp e_3/2)/R\big),\qquad
                \sum_i p_i^\pm=1 .
$$
指示表示两个绝对值都不超过给定界。只截水平方向使两表仍是精确格平移，且 $c_R$ 是确定权重和的倒数。记
$$
    m(s)=\langle\sigma_{z_R}\rangle_{s p^-}
        =\langle\sigma_{z_R}\rangle_{s p^+},\qquad
    n(s)=\left\langle\sigma_{z_R}\right\rangle_{s(p^-+p^+)/2}.
$$
第一个等号由镜面对称。定义
$$
        \boxed{\qquad
         B_R^{\rm obs}(f)=
           \frac{\int_0^\infty [n(s)-m(s)]\,ds/s^2}
                {\int_0^\infty [2m(s/2)-m(s)]\,ds/s^2}\in[0,1].
        \qquad}                                                    \tag{11}
$$
**(1) 中的概率可以直接换为 (11)**。这是一个两次布置、读同一站的真实有场量，无须单独测任何零场二点或弱场导数。给两个磁化读数同时乘同一个正数，或给两张表同时改强度单位，结果都不变。逐强度的上下界 $m(s)\le n(s)\le2m(s/2)$ 来自矩阵 GHS 的凹性及普通 GHS 的次可加性。分母等于 $m'(0)\log2>0$，这里只用于证明。

说明小到 $R^{-2}$ 的差如何从真实单站传递。不能把固定剂量的粗略远端误差直接乘 $R^2$。用 $G_R^*=G(0,z_R)$，置
$$
   q_R(h)=\langle\sigma_{z_R}\rangle_h/G_R^*,\qquad
   \lambda_R(v)=\sum_i \frac{G(i,z_R)}{G_R^*}\,v_i .
$$
在本节截断柱上，$G(i,z_R)/G_R^*\lesssim1$。对任一固定物理紧盒内的站，该比一致趋于一，用[远端逼近 (2)](../../20261211-tangent-uniqueness/transport/charge.md)对单站应用或二点固定小相对位移连续性。故 $\lambda_R(p^\pm)\to1$。以 $\lambda_R(v)\tanh s$ 为减项定义 $E_{q_R}$。则 (11) 的分子除以 $G_R^*$ 恰为该熵的 Jensen 差，分母除以 $G_R^*$ 恰为 $\lambda_R(p^-)\log2$。

断言 (3) 对 $q_R$ 与同一水平截断下的窗及方向同样成立，左侧的对数补偿系数换成 $\lambda_R$。固定物理盒上的实剂量由所引远端逼近给出，外盒用 $\lambda_R$ 上盖及 GHS。零端的复扰动仍用 Wick，保留连到 $z_R$ 的一腿，由上述二点比上盖支付。大剂量把空间按物理单位盒 $Q_j$ 分组。每盒距观察站至少 $D_R/2$，用相对该盒中心的[远端逼近 (2)](../../20261211-tangent-uniqueness/transport/charge.md)和局部一次范数上盖，得
$$
    \frac{q_R(tu_R v\,\mathbf1_{Q_j})}{u_R}
                   \le C\min(1,t e^{-c|j|})
$$
于正实中心窗，$v$ 已含 $R^{-3}$。其中固定上盖用倾斜配分归一化后的随机变量一次范数恰为一，盒中心到观察站的二点不超过 $C G_R^*$。由次可加求和得到 $C(1+\log(2+t))^3$，与 $D_R/R$ 增大得多慢无关。其余同 (3)。

在同一横截面内，$R(p^+-p^-)$ 仍是 $-\partial f$ 对应的归一格表加相对 $O(1/R)$ 的误差，归一质量趋于相应连续值。故可以对真实站的熵沿此方向用 (4) 的**二阶**传递。得到
$$
    \lim_R 8(\log2)\,R^2 B_R^{\rm obs}(f)
        =-\frac{D^2 E_X(f)[\partial f,\partial f]}{\int f}
$$
沿任一给定切线成立。远端逼近只需对有界的导数系数提供趋零误差。由此得 (11) 版的全场判据。

## 单次选窗及有界性

式 (11) 在有限半径有一个直接的上盖。取 $L=\|\nabla\log f\|_\infty$，在水平截断的公共正支撑上 $|\log(p_i^+/p_i^-)|\le L/R$。设
$$
       \psi(x)=\tfrac12[(1+x)\log(1+x)+(1-x)\log(1-x)] .
$$
用[熵分解 (3)](entropy.md)的加权 Shannon 上盖，Jensen 差至多为
$$
     \sum_i\frac{G(i,z_R)}{G_R^*}\,
              \frac{p_i^-+p_i^+}{2}
       \psi\!\left(\frac{p_i^+-p_i^-}{p_i^++p_i^-}\right).
$$
从而 $0\le B_R^{\rm obs}(f)\le\psi(\tanh(L/(2R)))/\log2$。这也适用于理想远端版的一格概率。上盖没有用任何磁指数。

若只想一次选定一个输入窗，还可以沿[单阈值稿的素数曲线](separation-limit.md#只选一次窗)操作。具体地，取逐紧盒稠密的非负、光滑紧支、立方对称函数 $v_j$，$p_j$ 为递增素数。令
$$
        f_s=P+\sum_{j\ge1}\lambda_j p_j^{-s}v_j,\qquad s\ge1.
$$
正数 $\lambda_j$ 预先取到使 $v_j/P$ 的前 $j+2$ 个 Schwartz 半范数以及题设加权二阶范数乘 $\lambda_j$ 均至多 $\epsilon 2^{-3j-10}$。于是允许非紧支但快速衰减的相对扰动，仍满足对称、严格对数凹和一格上盖。在 (3) 中同时代入窗和竖向导数，截到有限项时 $|z_j|\le2^{j+2}$ 的复系数邻域留有实部余量，且 $\partial f_s$ 由 $C P$ 控制。用另一复变量的 Cauchy 公式求 Hessian，得到 (2) 的同一多圆盘绝对系数上盖。若两枚切线之差所有系数都为零，由稠密性与正实轴延拓，在 (5) 的所有光滑紧支方向都会相等，已证明这迫使同一射线。

故若 C 失败，至多有限个 $s\ge1$ 能让 $R^2 B_R^{\rm obs}(f_s)$ 收敛，证明同[单阈值稿](separation-limit.md#只选一次窗)。可以预先从有密度的分布抽一次 $s$ 后固定。仍不能断言任何具体给定的 $s$ 一定避开例外。
