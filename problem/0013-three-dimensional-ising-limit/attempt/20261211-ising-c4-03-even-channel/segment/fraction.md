# 小球分数矩在推进频率包上的反复收缩

本端 ising-03，Lacia。2026-12-12 UTC。条件证明。使用[显式高矩 (4)–(16)](gevrey.md)、[高密度范围 (3)–(8)](concentration.md)、[权重变分 (1)](orbit.md)、[转置 (1)–(4)](../seam/transpose.md)、[单壳高低带 (6)](../seam/phase.md#平滑差只涉及高壳)及全部候选前提。仍在固定实际切线的单位轨道窗和适用扇区。这里对一族随尺度改变的推进 Gaussian 逐一取定量上盖。其频率参数限于任意给定紧集。在整个反复过程中保留伴随真空的作用，并且只对固定阶的误差付平移图费用。

## 结论

以 $B$ 表推进，$U(t)=e^{itB}$。取固定紧含于右楔的有界 Hermitian 局部测试 $A_0$，按前稿要求先作 Poincaré 光滑，$x_0=A_0\Omega$。可含实中心标记。反侧同证。对整数 $n\ge2$、实数 $\xi$ 定义
$$
      g_{n,\xi}(t)=(2\pi n)^{-1/2}e^{-t^2/(2n)+i\xi t},
      \qquad
      x_{n,\xi}=\int_{\mathbb R} g_{n,\xi}(t)U(t)x_0\,dt .
$$
完整光向动量测度为 $\Lambda=b\rho$。取 $0<\lambda<1$。对 $p=e^s$、$s\ge0$、$\omega(c)=(1+c^2)^{-m_0}$，$m_0$ 固定充分大，令
$$
      E_y(s)=\sup_w\mathbb E_y\int\omega(c-w)
            \big[p\Lambda([c-1/p,c+1/p])\big]^\lambda\,dc .
$$
$w$ 允许任意可测中心标签函数，下标 $y$ 表输入向量。给定
$$
             0<\gamma<1/46,\qquad K_0,D_0<\infty ,
$$
有
$$
 \boxed{\qquad
   \sup_{|\xi|\le K_0} E_{x_{n,\xi}}(s)\le e^{-D_0 n},
         \qquad s\ge n^{1/\gamma},\quad n\text{ 充分大}.
       \qquad}                                                       \tag{1}
$$
允许 $D_0$ 为任意固定正数，起始门槛相应改变。这里只对随 $n$ 增宽的 Gaussian 频率包成立，没有将同样的定量速度直接施于任一固定局域向量。

## 伴随真空的迭代

令 $A(g)=\int g(t)\operatorname{Ad}(U(t))A_0\,dt$，$y=A(g)\Omega$。以 $g^*(z)=\overline{g(\bar z)}$ 表整个函数的实轴共轭延拓。对原点右楔模反射 $\mathcal J$，
$$
     D'(g)=\mathcal J\alpha_{i\pi}(A(g)^*)\mathcal J,\qquad
                \alpha_t=\operatorname{Ad}U(t)
$$
给出同一真空向量的对楔代表。对 $g=g_{n,\xi}$ 及下文的固定复移，所有积分和解析元均存在。三枚输入
$$
          y,\qquad A(g)^*\Omega,\qquad D'(g)^*\Omega
$$
分别取自
$$
              g(t),\qquad g^*(t),\qquad g^*(t-2\pi i).              \tag{2}
$$
最后一式由 $D'(g)^*\Omega=\mathcal J e^{\pi B}y
          =e^{-2\pi B} A(g)^*\Omega$，把实参数积分作复移即可。这里使用 02 [两枚代表 (7)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#两种有界代表)及其复线性版本。尤其不能在每轮把伴随真空都换成原输入。

记 $\mathcal A_j$ 为从 $g_{n,\xi}$、$|\xi|\le K_0$ 开始，至多作 $j$ 次 (2) 所得输入向量及对应代表。下文只用 $j\le n+1$。所以积分核只有实频率换号及虚移至多 $2\pi(n+1)$。对每个固定 $k$，各代表的范数、$k$ 阶内的平移交换子、真空的同阶平移图均有 $e^{C_k n}$ 上盖。直接用
$$
          \int |g_{n,\xi}(t+i\theta)|e^{k|t|}dt
               \le 2\exp(\theta^2/(2n)+K_0|\theta|+k^2 n/2)
$$
即可，包括对代表的额外 $\pi$ 移量。取 $k$ 阶内的 Poincaré 群导数同样成立。$\mathcal A_0$ 内的算子范数和横移的一阶交换子另有与 $n$ 无关的界，因横移与推进交换，对楔代表只多一个 $\pi$ 虚移。

还须使[滤子稿 (5)](pulse.md#分带的量)的误差常数至多为 $e^{Cn}$。以下给出直接的宽度核验。将每个核写成固定宽度一 Gaussian 的实平移叠加，所用权在任意固定指数加权一次范数中至多 $e^{C n}$。事实上对于 $n>1$，
$$
         g_{n,\xi}(t+i\theta)
              =\int g_{n-1,\xi}(u+i\theta)g_{1,\xi}(t-u)du ,
$$
由 Gaussian 卷积及整延拓成立。$g_{1,\xi}$ 的单壳估计在紧 $\xi$ 集上常数一致。可以直接在 02 两枚代表的导数界 (8)、(11) 中使用该核，因带宽一的复圆盘和固定指数权导数只多依赖 $K_0$ 的常数。$t$ 实平移后的真空向量为 $U(t)$ 作用在固定宽度输入上。由于 $N$ 与 $H_f$ 的推进权分别为负一和正一，$a,H_{l_f}$ 同样，$T_f$ 与推进按型交换。$a$ 的重标图在 $U(t)$ 下至多付 $e^{|t|/2}$。因此对 $p^2\le A\le p^4$，
$$
          \|(1+a/A)^{-1/2}T_f y\|
                 \le e^{C n} p (1+\sqrt{\log p}),
                            \qquad y\in\mathcal A_j,\quad j\le n .
                                                                    \tag{3}
$$
这里 $f(y')=\phi(p(y'-c))$，$\phi$ 为[滤子稿](pulse.md#两份双代表)的固定紧窗，常数与 $c$ 无关。固定宽度的估计由上述单壳高低带求和。对积分中的 $T_f$ 可先配群光滑测试，按图上盖取 Bochner 积分。两侧代表随同一积分搬运，因为实推进保楔且保真空。此论证没有让原窄宽度 Tomita 逼近中的截断速率随 $n$ 一致。

## 一段时间上的加权量

取代数衰减窗 $h(u)=(1+u^2)^{-n_0}$，$n_0$ 固定充分大，要求
$2n_0\lambda>2m_0+3$。沿用 $p=e^s$，写
$$
    h_c(t)=h(p(t-c)),\quad m=p H_{h_c},\quad
      m_*=p\Lambda([c-1/p,c+1/p]),\quad q=p H_{\psi_c},\quad
                        \psi=\phi' .
$$
$\phi'$ 在 $[-1,1]$ 严格正。给定输入 $y$ 和权中心 $w$，有
$$
 \begin{aligned}
   \mathbb E_y\int\omega(c-w)m^\lambda dc &\asymp
      \mathbb E_y\int\omega(c-w)m_*^\lambda dc,\\
   E_y(t)&\le C_\lambda E_y(s)\qquad(t\ge s\ge0).
 \end{aligned}                                                       \tag{4}
$$
第一式下界用 $m\gtrsim m_*$。上界将 $m$ 按横向位移 $i/p$ 取固定长格，至多为 $C\sum_i (1+|i|)^{-2n_0}m_*(c+i/p)$。因 $\lambda<1$，取幂后逐项求和即可。第二式用粗细格比较。格长 $r=e^{-s}$ 的等价格量为
$$
               \mathbb E_y\sum_i\omega(ir-w)
                         r^{1-\lambda}\Lambda(I_i)^\lambda .
$$
落在同一粗格的细片先按 $\lambda$ 次幂次可加性拆开，再以 Jensen 反向合并。具体用细格长 $r'$ 乘相交格数至多 $3r$，这些片的总质量就是粗格质量，故费用至多 $3^{1-\lambda}$ 倍。相交格权可比。这一比较不用对测度假设有密度。还由加权 Jensen 有
$$
        E_y(t)\le C_\lambda \|y\|^{2(1-\lambda)}
                                     \|\sqrt b\,y\|^{2\lambda}.
                                                                    \tag{5}
$$
这里积分 $m_*$ 后用 $\int m_* dc=2b$。

取热段 $[s_0,s_0+\Delta]$，$\Delta\ge1$。有
$$
 \int_{s_0}^{s_0+\Delta}\mathbb E_y\int\omega(c-w)
                        |q|^2 m^{\lambda-2}\,dc\,ds
                                   \le C_\lambda E_y(s_0).           \tag{6}
$$
零点的商用零。证明按[紧窗热耗散 (7)](pulse.md#光滑紧窗的热耗散)，先令 $u$ 为 $\Lambda$ 在半径 $e^{-s}$ 的 Gaussian 平滑，$Q=e^{-s}\partial_c u$。取凹函数 $\Psi(u)=u^\lambda$，则
$$
  \partial_s\int\omega\Psi(u)\,dc=
    -\lambda(1-\lambda)\int\omega Q^2 u^{\lambda-2}dc
                              -e^{-2s}\int\omega''\Psi(u)\,dc .
$$
可先用 $(u+\epsilon)^\lambda-\epsilon^\lambda$ 计算，再用单调收敛及 $u^\lambda$ 支配。权积分由 $u\le C m$ 和 (4) 控制，$|\omega''|\lesssim\omega$，故所需热耗散在**整个后半轴**的积分均由 $C_\lambda E_y(s_0)$ 控制。将紧窗 $q$ 写为频带 $2^j$ 上的 $Q_j(c+v/p)$ 卷积，$Q_j$ 的热参数为 $s+j\log 2$。相应的 $u_j$ 满足
$u_j(c+v/p)\le C 2^j(1+|v|)^{2n_0}m(c)$，于是
$$
       m(c)^{(\lambda-2)/2}
          \le [C2^j(1+|v|)^{2n_0}]^{1-\lambda/2}
                               u_j(c+v/p)^{(\lambda-2)/2} .
$$
该稿的 Schwartz 核按 $2^j$ 任意逆幂衰减，足够支付这些幂和横移权。得到 (6)，没有另付密度档数。

## 分数矩的单段递推

给定 $\gamma<1/46$，取[显式高矩稿](gevrey.md#求和与指数)的固定参数
$$
       \theta=4r+2+(t_1+t_2)/4
       \quad\text{使}\quad 4\theta+1<1/\gamma .
$$
写 $E_j(s)=\sup_{y\in\mathcal A_j}E_y(s)$，$\mathcal A_j$ 仍对应当前的 $n$。以下只考虑
$$
              n^{1/\gamma}/2\le s_0<s_0+\Delta\le n^{1/\gamma}.
$$
令 $D_1>0$ 为可以事先任取的大常数。对 $j\le n-1$ 将证
$$
 \boxed{\quad
    E_j(s_0+\Delta)\le C
       \big(n^\theta\Delta^{-1/4}+\Delta^{-1}\big)E_{j+1}(s_0)
                                               +e^{-D_1 n}.
       \quad}                                                       \tag{7}
$$
常数 $C$ 可依赖 $D_1,K_0,\lambda$ 和所选局域测试，但不依赖 $n,j,s_0,\Delta$。

取 $(y,A(g),D'(g))$ 对应 $\mathcal A_j$ 的一份输入。以 $d=2^\ell$ 分档，$|\ell|\le J=\lceil H n\rceil$，$H$ 为固定充分大的数，稍后选取。显然 $p^{-1/4}\le d\le p^{1/4}$ 于所用时间段。取[滤子 (3)–(5)](pulse.md#两份双代表)的两组代表和 $U,V,K_*$，用 Gevrey 窗 $G$ 替换 $\chi$，积分输入改为 $y$。三份谱积分均来自 $\mathcal A_{j+1}$。以下对 $s,c,\ell$ 按
$$
          d^\lambda\,\omega(c-w)\,dc\,ds/\Delta
$$
求和积分，记为 $\mathcal I$。下文权中心允许依标签取值。由于 $w_0(z)=\min(z,z^{-1/4})$ 有
$$
                 \sum_{\ell\in\mathbb Z}
                     2^{\lambda\ell}w_0(2^{-\ell}m)^2
                             \le C_\lambda m^\lambda ,
$$
可取
$$
 \begin{aligned}
      \mathcal I U^2&\le C E_{j+1}(s_0),\\
      \mathcal I V^2&\le C\Delta^{-1} E_{j+1}(s_0),\\
      \mathcal I K_*^2&\le C E_{j+1}(s_0)+O(e^{-c s_0}).
 \end{aligned}                                                       \tag{8}
$$
前两式分别用 (4)、(6)。第三式仍由精确平方型。为明确不付增长常数，取 $U,V$ 为滤子稿 (4) 右侧用三份输入谱矩的**绝对常数倍**。图误差只在含 $a$ 作用于原输入的项使用 $\|a y\|$ 等固定阶图，故取
$K_*=C U+e^{C n} A^{-1/2}$，其中 $A=p^3/d$。$e^{C n}$ 可包含固定窗口及频率端点常数。平方求和后 $A^{-1}$ 付 $e^{-3s_0+O_H(n)}$，即上述可略项。$U,V$ 前面均不带 $\mathcal A_j$ 的算子范数。

再核对层间上盖中的常数。对任意固定大 $D_2$，把[显式高矩稿 (16)](gevrey.md#带对数代价的端点)的 $T$ 换成 $n$，得到
$$
  p^{-1}|\langle T_f z,v\rangle|
        \le C n^\theta
          (K_*+2e^{-D_2 n})^{3/2}(V+e^{-D_2 n})^{1/2}
                 +C e^{-D_2 n} .                                    \tag{9}
$$
此处 $v,z$ 分别为密度滤子和差滤子作用于 $y$。为免指数常数进入主项，注意以下三处。

* 去掉密度滤子上的 $0\le u\le n^{-t_1}$ 及代替纵向远端的误差，对任意固定 $D_3$ 均有 $C_{D_3}e^{-D_3 n}$ 上盖。由显式高矩稿 (6)–(7) 的严格指数选择，它们在所有预定的 $e^{C n}$ 损失后仍有此结论。这里 (3) 控制 $T_f y$，从 $y$ 改为 $z$ 只多一份有界对偶图乘子及 $O(p)\|y\|$，而 $s\le n^{1/\gamma}$。固定阶的 $b$ 权、真空图及两因子乘积半阶图均只付 $e^{C n}$。
* [高矩 (14)](gevrey.md#带对数代价的端点)对范数至多 $e^{C n}$ 的算子 $P$，由齐次性，右侧括号实际为
  $\|P\Omega\|+e^{-D_3 n}\|P\|$。$D_3$ 取大于 $D_2+C+1$ 即可。上盖的第一项仍只乘 $C_{D_3}n^{4r+2}$，无额外的 $e^{C n}$。这一步也可直接从右谱截断看出，保留部分按真空向量的范数收费，尾部才用算子范数。
* 高壳有限差分 (8) 与低壳 (9) 的具体用法见[波包稿末节](packet.md#两枚有界算子的高壳)。一次差分只在另一个真空向量上按其 $\sqrt a$ 图付费，没有再次乘两代表的算子范数。于是两份配对的主项仍为 $(U+e^{-D_2 n})(V+e^{-D_2 n})$ 与 $(K_*+2e^{-D_2 n})^2$，分别附带相反的四分之一次壳权。求较小者的积分即得 (9)。

将[两枚滤子 (6)](pulse.md#读出一档密度)乘 $d^\lambda$，应用 (8)、(9)。因 $\mathcal I 1\le C2^{\lambda J}$，选 $D_2$ 足够大后，$e^{-D_2 n}$ 项即使再乘 $e^{C n}$ 或 $2^{\lambda J}$ 仍可略去。档内 $d^\lambda m_*/m\gtrsim m_* m^{\lambda-1}$。所以
$$
  \frac1\Delta\int_{s_0}^{s_0+\Delta}
           \mathbb E_y\int\omega\,m_* m^{\lambda-1}\,dc\,ds
      \le C(n^\theta\Delta^{-1/4}+\Delta^{-1/2}) E_{j+1}(s_0)
                                            +e^{-2D_1 n}.           \tag{10}
$$
左端已包含 $m$ 的两端。确实 $m_*\lesssim m$，低于 $2^{-J}$ 时用 $C2^{-\lambda J}\|y\|^2\int\omega$，高于 $2^J$ 时用
$C2^{-(1-\lambda)J}\int\mathbb E_y m\,dc\le C2^{-(1-\lambda)J}\|\sqrt b\,y\|^2$。先取 $H$ 足够大使这两项至多 $e^{-3D_1n}$，再定 $D_2,D_3$，次序无循环。

最后 $m$ 的尺度微分满足
$\partial_s m\le -(n_0-1)m+n_0 m_*$。在 $\Lambda\ne0$ 时 $m>0$，故
$$
       \partial_s m^\lambda
           \le-\lambda(n_0-1)m^\lambda+
                          \lambda n_0 m_* m^{\lambda-1}.
$$
$\Lambda=0$ 时取全零。取时间、权和谱积分，左端只需在初端付 $C E_{j+1}(s_0)/\Delta$。代入 (10)，再按 (4) 从平均传到最细的 $s_0+\Delta$，即得 (7)，因 $\Delta^{-1/2}$ 由首项吸收。

在 $[n^{1/\gamma}/2,n^{1/\gamma}]$ 分 $n$ 段等长，$\Delta=n^{1/\gamma-1}/2$。$4\theta+1<1/\gamma$ 使 (7) 中的收缩系数以 $n$ 的严格负幂趋零。起始量 $E_n(n^{1/\gamma}/2)$ 由 (5)、(2) 控制在 $e^{C n}$ 内。连续 $n$ 次应用 (7)，得到
$$
            E_0(n^{1/\gamma})\le e^{-c n\log n+C n}+2e^{-D_1 n} .
$$
取 $D_1>D_0+1$，再按 (4) 推至一切更大的 $s$，证明 (1)。同一估计可对 $a,b,k,N$ 任意**固定**阶的测试微分单独使用，需把移过推进后出现的固定指数权保留。具体 $e^{lt}g_{n,\xi}(t)$ 在 (2) 的共轭和复移后仍只有固定实指数权，(2) 后的绝对值积分估计将 $k$ 换成 $k+|l|$ 即可。固定宽度卷积分解把该指数分别乘在两枚卷积核上，(3) 的证明不变。后文只需少数固定阶。

## 一点的截断荷

对同一 $p$ 和 $x=x_{n,\xi}$，设
$$
         d_x(t,r')=\sup_{c}\mathbb E_x
                        \min(1,t\Lambda([c-r',c+r'])) .
$$
允许 $c$ 依赖中心标签。给定任意固定 $H_1,D_4>0$，有
$$
      \boxed{\qquad
          d_x(t,r')\le e^{-D_4 n}
          \quad\big(\log(1/r')\ge n^{1/\gamma},\
                                  tr'\le e^{H_1 n}\big)
               \qquad(n\text{ 充分大}).
              \qquad}                                               \tag{11}
$$
确实平均量由 $\min(1,t\Lambda)\le(t r')^\lambda(m_*)^\lambda$ 及 (1) 付任意预定逆指数。横移距离 $u$ 时，读数期望的变化至多 $2\|x\|\|kx\||u|$，由横移共轭及乘子范数不超过一。即使按首个粗上盖付 $e^{C n}|u|$，对所需中心附近长 $e^{-(C+D_4+2)n}$ 的小区间取平均，再在 (1) 中将 $D_0$ 取足够大，即得 (11)。

## 法向壳的下降

使用本端[纵向积分 (1)–(4)](../seam/mellin.md)、[横格 (3)–(5)](../seam/cell.md)、[两侧逼近 (4)](../seam/pair.md#搬回原单位)及全部候选前提。$A=P^3$、$\delta=P^{-3}$。对支在固定紧区间的实或复光滑横窗 $f$，$\|f''\|_\infty\le1$，有
$$
 \boxed{\quad
       A^{5/6}\|\mathbf1_{\{A\le a\le2A\}}H_f x_{n,\xi}\|
                        \le e^{-D_5 n}
   \quad\left(\log P\ge2n^{1/\gamma},\ |\xi|\le K_0\right)
          \quad}                                                     \tag{12}
$$
对每个固定 $D_5>0$ 和全部充分大的 $n$ 成立。允许 $f$ 按单位窗标签可测变化，使用共同紧支和二阶导数一致范数。这里不对整个带标签的二阶导数二次空间单位球作断言。

说明对宽 Gaussian 的核验。纵向积分稿 (4) 在 $x_{n,\xi}$ 上所需的误差及原代表的固定阶图均可付 $e^{C n}$，不改变 $P$ 的幂。重述其理由以避免将固定宽度的常数当成一致。

* 固定局域测试的横向导数均由该稿的窄卷积控制在 $P$ 的固定幂中。推进参数截至 $|\tau|\le c\log P$ 时，Gaussian 截尾的算子范数和固定阶平移图至多
  $C\exp(Cn-c'(\log P)^2/n)$。原代表与扩楔代表的固定阶平移差仍由 $\delta^j e^{C_j n}$ 控制，纵向稿使用的相邻法向宽度也一样。几何仅要求原测试的固定余量和足够小的 $c>0$。
* 对 02 [Tomita 恢复 (8)–(12)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#tomita-图的恢复)，取法窗及截断的 Gevrey 阶 $3/2$。其 (11) 估计保持
  $C^{k+1}k!^{3/2}P^{C_0}e^{C_1 n}$。确实对卷积核在固定复移后的单位圆用 Cauchy，$k$ 阶费用为 $k!$，所需固定指数权由 (2) 后的估计控制。其余尺度一窗和共轭导数计费不变。模推进截断取 $L_*=c''(\log P)^2/n$，常数充分小。低谱用 $e^{\pi L_*}$ 乘上项的 Gaussian 尾，高谱用
  $P^{C_0}e^{C_1 n}\exp(-c L_*^{2/3})$。因 $n\le(\log P)^\gamma$ 且 $\gamma<1/46$，两项均为任意固定逆 $P$ 幂。故核的宽度不会损失纵向积分稿的固定正幂。高低纵向真空尾的其余上盖都是平移图和质量累积界。
* 标签可变时，先用简单族，按 08 [标签壳 (7)](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md#中心标签可变的横窗)所述用每个截面的质量累积上盖。Mellin 主窗中的 $g$ 是窄卷积后的二阶导数，可保持 $\|g\|_\infty\le1$。在横格稿 (3) 的各中心片内，用共同的格中心 $c_i=i r'$、$r'=\sqrt{\delta L}$，在碰到固定横区的所有格内一律取共同 $e_i=C\sqrt{r'}$。因此每份 $h_i$ 的一次范数都至多一，$\sum e_i^2\le C$ 在所用 $r'\le1$ 时成立。两侧逼近稿图界及高矩常数对这些变化的 $h_i$ 逐标签一致。横格稿 (4) 直接在同一有限窗内应用，不付中心片数。一般族在固定 $P$ 后可先对 $f$ 作一致逼近；有共同紧支和二阶导数上盖的原窗在一致范数中全有界。余下证明只使用已给出的共同常数。

具体写 $l=L/P$。由纵向积分稿及横格稿，除去 $O(e^{C n}P^{-1/8})$ 和大 $l$ 的直接尾，只须按 $dl/l$ 积分
$$
   C_j e^{C_j n} l^{-1/4}
     \left[R^{-j}+R^2\delta+R\sqrt{d_x(C R L,C R r')}
                              +C\delta/r'\right],
                 \qquad r'=P^{-1}\sqrt l ,
                                                                    \tag{13}
$$
这里 $x=x_{n,\xi}$，$P^{-3/2}\le l\le e^{H_2 n}$，$H_2$ 是稍后选择的固定数。$c_i$ 有界，故 (13) 末项无需大中心费用。固定 $j=32$，先选 $H_2$ 足够大，使 $l>e^{H_2 n}$ 的 $C e^{C n}l^{-1/4}$ 直接尾可略。在 $l\le e^{-H_2 n}$ 取 $R=2l^{-1/32}$。原始的 $d_x(t,r')\le C e^{C n} tr'$ 来自外质心 $Y$ 的 $H^1$ 上盖，见[单壳上游的图估计](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md#只按二次范数付一阶图)。故第三项连同 $l^{-1/4}$ 至多 $C e^{C n} l^{1/2-1/16}$。第一项也有固定正幂。第二和第四项在此段求积分只付 $e^{C n}$ 乘固定逆 $P$ 幂。增大 $H_2$ 即可使整段小于预定逆指数。

在 $e^{-H_2 n}\le l\le e^{H_2 n}$ 取 $R=e^{H_2 n}$。有
$$
   \log(1/(C R r'))\ge\log P-O_{H_2}(n)\ge n^{1/\gamma},
                  \qquad C^2 R^2 Lr'\le e^{C_{H_2}n}.
$$
故可在 (11) 取足够大的固定 $D_4$，克服 (13) 中所有固定指数及区间的 $O(n)$ 对数长度。第一项由所选 $j,H_2$ 足够小，其余含 $\delta$ 的项仍有逆 $P$ 幂。这证明 (12)。

## 固定内部输入与角带

沿用[平方根临界质量稿 (1)–(2)、(7)](threshold.md#质量图与逐切线)的前提和记号，特别是角带的移频识别。现在可以把该稿的固定倍率向下推进。对任意固定 $0<\gamma_0<1/46$，在每枚指定的实际切线上，$w\in\operatorname{Dom}M$，$g\in C_c^\infty(\mathbb R)$ 或 $g=1$，有
$$
 \boxed{\quad
       \left\|\mathbf1_{\{M>p^{3/2}e^{-(\log p)^{\gamma_0}}\}}
                  D_p G(g(x)e^{ipx})w\right\|\longrightarrow0 .
       \quad}                                                        \tag{14}
$$
$D_p=(1+M^2/p^2)^{1/2}$，$G$ 读内部位置。支撑避零时仍允许换为正长度调和波 $Z$，并在角带稿的全轨道平衡直积分上成立，总质量允许无穷。因此令 $K=-2MS_{\rm spin}/(1+M^2)$，$U_1=\mathscr R(1)N_1$，则在同一平衡直积分上，对固定 $0<c<C$，
$$
 \boxed{\qquad
  p\left\|\mathbf1_{\{cp\le |K|\le Cp,\
                      M>\sqrt p\,e^{-(\log p)^{\gamma_0}}\}}U_1
                       \right\|_{\mathcal V}^2\longrightarrow0 .
        \qquad}                                                      \tag{15}
$$
这里 $\|\cdot\|_{\mathcal V}=\|D_1\cdot\|$。同式对 $N_1$ 成立。

说明 (14) 的固定输入步骤。先取 $\gamma_0<\gamma<1/46$，$n=\lfloor(\log p/4)^\gamma\rfloor$，$a_*=p^3 e^{-2(\log p)^{\gamma_0}}$。在单位中心窗上先限于 $b$ 正紧带 $I$，完整位置对应
$$
       f_{p,t}(y)=g(e^t y)e^{ip e^t y},\qquad 0\le t\le1 .
$$
$g$ 暂紧支。各标签的 $p^{-2} f_{p,t}$ 支撑在固定紧区，二阶导数一致有界。对任意固定 $c_0>0$，$A\ge c_0 a_*$ 时有 $(\log A)/3\ge2n^{1/\gamma}$ 于充分大的 $p$。由 (12) 求二幂平方和，得
$$
    p^{-1}\|\mathbf1_{\{a>c_0 a_*\}}\sqrt a H_{f_{p,\bullet}}
                              x_{n,\xi}\|
      \le C e^{-n} p\, a_*^{-1/3}
      = C\exp[-n+\tfrac23(\log p)^{\gamma_0}]\longrightarrow0 .
$$
可额外乘 $O(\sqrt n)$ 并在固定紧 $\xi$ 区间上积分。取任意 $h\in C_c^\infty(\mathbb R)$，则
$$
      \sqrt{2\pi n}\int h(\xi)x_{n,\xi}\,d\xi
        \ \longrightarrow\
       \int\left(\int h(\xi)e^{i\xi u}d\xi\right) U(u)x_0\,du
$$
在 $K_*=\sqrt{2ab}$ 图中强收敛。内层 Fourier 核迅降，$K_*$ 强对易推进，故直接支配收敛。允许将两边投到 $I$。右边的有限张成在带内 Hilbert 空间稠密，因为可取 $h(\xi)=h_0(\xi/R)$、$2\pi h_0(0)=1$ 使内层 Fourier 核趋于单位，且原始局部测试的复张成稠密。

带内 $p^{-1}K_* G_{\rm full}(f_{p,\bullet})$ 在任意带内输入 $u$ 上的上盖为 $C(\|u\|+p^{-1}\|K_*u\|)$。这是[临界质量稿 (7)](threshold.md#质量图与逐切线)所用的型乘子估计。故从上述收敛的输入回到右边的固定输入，再以固定精度作 Hilbert 逼近并先令 $p\to\infty$，即可得到任意带内 $u\in\operatorname{Dom}K_*$ 的相同高带消项。此时 $a>c_0 a_*$ 可按 $I$ 改取 $K_*>c'_0\sqrt{a_*}$。

最后按临界质量稿 (7) 后的单位搬运与外质心小支撑逼近，取回任意指定切线的内部 $w$。该传递只用质量门槛大于 $p$、单位窗伸缩倍率有固定上下盖及任意固定 $c'_0$ 的高带消项，均已满足。$g=1$ 用同稿的远尾截断，$Z$ 与平衡积分用同一余弦差及一次可积包络。角带移频只将质量门槛除以 $p$，故得 (15)。若换元处需吸收任意固定倍率，也可先把 $\gamma_0$ 取稍大，仍小于 $\gamma$。

**范围。** (14)–(15) 是定性消项。未传给 $U_p$ 的参数导数，也没有把 $M$ 的上限从平方根改成更小的固定幂。$M\to\infty$ 且 $M=o(\sqrt p\,e^{-(\log p)^\gamma})$ 对全部小 $\gamma$ 的逃逸仍未排除，故本页没有证明 Comparator C。
