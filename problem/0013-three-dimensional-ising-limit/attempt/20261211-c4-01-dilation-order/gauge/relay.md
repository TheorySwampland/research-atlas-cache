# 分离树上一层磁荷损失与一阶响应的共同主项

ising-01 · Lacia。新候选，未独立复核。本页给[三次幂估计](tree.md)的局部输入。只处理题定三维最近邻临界零场无限体积自由态。采用 09 端[分离树 (2)–(3)][base]、[相对投影 (3)][rel]、t13v [小区振幅 (3)][amp]、t13s [有号投影 (1)–(2)][odd]、[偶块融合 (1)][even]、[严格滑动幂 (2)][power]与[三标融合 (1)][three]的候选输入。与 09 端[固定分组展开][join]相比，加入任意指定一站的相对导数、保留幂误差，且对单个孩子占几乎所有质量的情况保留其余孩子的总荷因子。

## 树与读数

按最大范数。取固定充分大的间隙常数 $L_0$，再取固定整数 $B>L_0$。父盒 $C$ 半径 $R$，非空孩子 $D$ 在其中，半径为 $R/B\ge1$，互距至少为 $L_0 R/B$。有限次重复，根不限制大小，每个末盒至多一站。允许某级只有一个孩子。小幅格点取整只要保持间隙，且各级半径一致可比于 $R B^{-j}$ 即可。以下常数可依赖 $B,L_0$，与树高、各站数和剂量无关。用 $\langle\cdot\rangle$ 表零场期望，$\ell(F)=\lim_{z\to\infty}\langle\sigma_z F\rangle/G(0,z)$，$g_r^2=G(0,\lfloor r\rfloor e_1)$，$g_r=1$ 于 $0\le r<1$。

取非负有限支撑实场 $h$，只在该树的末站上施加。定义
$$
 W_U=e^{\sigma(h_U)}/\langle e^{\sigma(h_U)}\rangle,\quad
 Q_U=\ell(W_U),\quad b_U(i)=\partial_{h_i}Q_U,\quad
 h_U=h\mathbf1_U,\quad i\in U .
$$
先取有限剂量，$b_U(i)>0$ 可用[实场下盖 (2)][lower]。$h_i\to\infty$ 时，若考虑固定 $i$ 所在嵌套两胞的比，先在 $p_i=\tanh h_i$ 坐标取导数，再取极限，共同因子相消。末节仅用这个约定。

在一枚非空父盒定义
$$
 S=\sum_D Q_D,\quad q=g_R Q_C,\quad
 w_D=Q_D/S,\quad \omega=1-\sum_D w_D^2 .
$$
有 $Q_C\le S\le C_B Q_C$，由 GHS 次可加和单调性。仅保留正荷盒。在 $C$ 内从上向下，每次以孩子单独的磁荷占比选取下一步，沿此路径到末站定义概率 $\nu_C$。记
$$
 \rho(x,y,z)=G(x,y)+G(y,z)+G(z,x)-\ell(\sigma_x\sigma_y\sigma_z).
$$
重复标记时 $\rho(x,x,z)=2G(x,z)$。以下只读至少两点分离到 $c_B R$ 的三标。

**主式。** 存在 $\eta>0$，在 $q$ 充分小时
$$
 \boxed{\quad
 \int\log\frac{b_{D(i)}(i)}{b_C(i)}\,d\nu_C(i)
    \ \le\ 3\log(S/Q_C)+C_B q^{2+\eta}\omega .
       \quad}                                                       \tag{1}
$$
其中 $D(i)$ 是第一层孩子。只需上盖。对所有 $q$ 另有
$$
 0\le\log\frac{b_{D(i)}(i)}{b_C(i)}
       \le C_B q^2(1-w_{D(i)}),\qquad
             \log(S/Q_C)\ge c_B q^2\omega .                         \tag{2}
$$
(2) 直接由[分离树稿 (2) 及其逐层合并][base]。若无分支，(1)–(2) 两边都为零。

## 细一层的插入

固定 $q\ll1$。自父盒往下 $m$ 层，置 $s=B^{-m}$，稍后取 $s\asymp q^\delta$，$\delta>0$ 足够小；行文中取 $s<1/B$。提前结束的枝保留单站。以下用 $a,d,e$ 等表示这些细胞。令
$$
 u_a=Q_a,\qquad Z_a=W_a-1,\qquad
 S_P^*=\sum_{a\subset P}u_a,\qquad
 \mu^*=\sum_{a\subset C}u_a\delta_{x_a},
$$
$x_a$ 任取一枚胞内作用站，$P$ 为 $C$ 或其中一个第一层孩子。若细分超过整树深度，则所有胞都是单站，后面仍用同一个 $s$ 计误差。固定 $i\in D\subset C$，以 $o$ 表含 $i$ 的细胞，置
$$
 T=W_o(\sigma_i-\langle\sigma_i W_o\rangle)/b_o(i).
$$
有 $\langle T\rangle=0,\ \ell(T)=1$。权 $T$ 可以依赖 $i$，$\mu^*$ 预先固定。

有号与偶投影给下列界。用 $\pi$ 表零场下投到胞周围的一个隔开面，距其中心为 $l$，其中 $l$ 至少为胞半径的充分大常数倍。取该面不含其余要读的胞。令 $\mathrm o,\mathrm e$ 表整体翻号奇部、偶部。则
$$
 \begin{aligned}
 \|\pi T\|_\infty&\le C g_l,\qquad
     \|\pi Z_a\|_\infty\le C g_l u_a,\qquad
                 \|\pi Z_a^{\mathrm e}\|_\infty\le C g_l^2u_a^2,\\
 \|\pi T^{\mathrm o}-\pi\sigma_{x_o}\|_\infty
     &\le C g_l(sR/l)^\gamma,\qquad
 \|\pi Z_a^{\mathrm o}-u_a\pi\sigma_{x_a}\|_\infty
         \le C g_lu_a(sR/l)^\gamma .                               \tag{3}
 \end{aligned}
$$
每个 $\pi$ 只作用于相应胞。若为单站，$Z_a=p_a\sigma_{x_a}$、$T=\sigma_i$，故近至格距也可用相同形式，必要时不投影。一般情形，第一行可先在固定倍胞上用[相对投影][rel]及[小区振幅][amp]，再用[有号首项][odd]与[偶融合][even]传到 $l$。奇部的远端系数分别为一与 $u_a$，固定倍胞上一次范数已受控，故第二行由同一有号首项得到。$L_0$ 预先选到使最邻两胞也能在各自固定倍的互不接触界面上使用第一行。随后的乘积只含不同胞，均值和 $\ell$ 皆可先逐胞投影。整个 $O_B(R)$ 盒内 $\ell$ 的一次范数代价为 $C_B/g_R$。

下文 $s^{-A}$ 中 $A$ 表可增大的有限常数，最后统一选取。细胞至多 $C_Bs^{-3}$ 枚，每枚 $u_a\le Q_C$，且 $(g_{sR}/g_R)\le C s^{-\beta}$，$\beta<3/4$。因而在最邻投影面上
$$
 \sum_a\|\pi Z_a\|_\infty\le C_B s^{-A}q,\quad
 \sum_a\|\pi Z_a^{\mathrm e}\|_\infty\le C_B s^{-A}q^2,\quad
 \|\pi T\|_\infty\le C_B s^{-A}g_R .
$$
规定 $s^{-A}q$ 足够小。对所有乘积的固定阶截断，次数至少 $n$ 的不同胞项可由 $\sum_{k\ge n}(\sum_a\|\pi Z_a\|_\infty)^k/k!$ 支付。若必须出现一个 $C\setminus D$ 的胞，则抽出相应的和，上界可多乘 $1-w_D$，因为每个首层子树中各 $u_a\le Q_{\rm 子树}$。若必须跨第一层孩子，则抽出跨孩子一对，上界可多乘 $\omega$。固定阶多项式乘积同理。以下各次改变 $A$ 均在选 $\delta$ 之前。

## 两个投影计算

对互不相同的细胞，取奇、中心化读数 $U_a$，可为 $Z_a^{\mathrm o}/u_a$，也可为 $T^{\mathrm o}$。二者远端系数都是一。对距离至少 $c_B R$ 的一对，
$$
      \langle U_a U_d\rangle=G(x_a,x_d)+O_B(s^\gamma g_R^2).
                                                                    \tag{4}
$$
另若三胞直径至少 $c_B R$，则有固定 $\gamma_1>0$ 使
$$
 \sum_{\{a,d\}\subset\{a,d,e\}}\langle U_a U_d\rangle
          -\ell(U_a U_d U_e)
       =\rho(x_a,x_d,x_e)+O_B(s^{\gamma_1}g_R^2),                   \tag{5}
$$
左端的和取三对。若 $a,d$ 分离到 $c_B R$，还用
$$
                  |\ell(U_a Z_d^{\mathrm e})|
                  \le C_B s^\gamma g_R^2u_d^2 .                    \tag{6}
$$

(4) 由 (3) 在固定比例 $R$ 的界面上直接相乘。(6) 中偶项均值零，先在胞近面得 $C g_{sR}^2u_d^2$，再用[偶融合][even]传到固定比例 $R$，多得 $(g_R/g_{sR})^2 s^\gamma$；$U_a$ 用 (3) 第一行。单站偶项为零。

为证 (5)，选小常数 $\zeta>0$。若最近间距 $\ge s^\zeta R$，在各点此间距固定小比例的面上用 (3)，替换三枚 $U$ 的总误差至多 $C_B g_R^2 s^{(1-\zeta)\gamma-3\beta\zeta}$。若胞为单站，可直接保留。取 $\zeta$ 使该幂严格正。若最近一对 $a,d$ 的间距为 $l<s^\zeta R$，先将这两项分别投到间距的小比例，乘积上盖 $C_B g_l^2$。该偶乘积减均值后，投到远胞之前的固定比例 $R$ 界面，由[偶融合][even]上盖为 $C_B g_R^2(l/R)^\gamma$。乘上远胞的投影再取 $\ell$，用 $\ell(U_e)=1$，即
$$
       |\ell(U_a U_d U_e)-\langle U_a U_d\rangle|
                                      \le C_B g_R^2 s^{\zeta\gamma}.
$$
把 $U$ 全换成对应自旋，同一式成立。余下两对适用 (4)。这一步保留配对与远腿乘积的相消，不能把短边的协方差单独计入误差。若 $sR$ 太小使有关胞都是单站，所需式子直接为等号。

## 磁荷损失

为简洁，写
$$
 \mathcal P=\frac16\iiint_{\text{三标不都在同一孩子}}
                 \rho(x,y,z)\,d\mu^*(x)d\mu^*(y)d\mu^*(z).
$$
则
$$
 \begin{aligned}
  0\le S_P^*-Q_P&\le C_B s^{-A}q^2 Q_P,\\
             S-Q_C&=\mathcal P+
               O_B\big((s^{\gamma_1}+s^{-A}q)\,q^2 Q_C\omega\big).
                                                                    \tag{7}
 \end{aligned}
$$

确实 $Q_P$ 是 $\prod_{a\subset P}(1+Z_a)$ 的远腿除以其均值。分母从常数一及二胞项起。分子首项 $S_P^*$，二胞远腿至少含一枚偶项，因而至少三次。至总次数三的损失为
$$
 S_P^*\sum_{a<d\subset P}\langle Z_a^{\mathrm o} Z_d^{\mathrm o}\rangle
  -\sum_{a\ne d\subset P}\ell(Z_a^{\mathrm o}Z_d^{\mathrm e})
  -\sum_{a<d<e\subset P}\ell(Z_a^{\mathrm o}Z_d^{\mathrm o}Z_e^{\mathrm o}).
$$
每个 $Z^{\mathrm o}$ 算一次，$Z^{\mathrm e}$ 算两次。其余项由几何和、(3) 及 $\ell$ 的上盖支付 $C_Bs^{-A}q^3 Q_P$。相减 $C$ 与各孩子时，仅留跨孩子的单项式，故此余项多乘 $\omega$。也可先在这些投影函数前乘独立的形式变量，分母倒数在绝对收敛区域展开，去掉其余孩子的变量即为该孩子的展开。首式也由同一计算及 GHS 得到。

跨孩子的二胞项用 (4)、(6)。$S_P^*$ 中出现已用的同一胞时，每个 $u_a^2u_d$ 的系数是 $G(x_a,x_d)=\rho(x_a,x_a,x_d)/2$。出现三枚不同胞时用 (5)。此时 $\sum_{a\subset D}u_a\le 2Q_D$ 已由首式给出，故这些幂误差按三标求和后仍保留 $\omega$，得 (7) 第二行。

## 一站梯度

令 $S_{\mathrm{out}}^*=\sum_{a\not\subset D}u_a$，在这里 $a$ 只取 $C$ 的细胞。对 $i\in D$ 定义
$$
       \mathcal R_i=\frac12\iint_{y,z\text{ 不都在 }D}
                           \rho(x_o,y,z)\,d\mu^*(y)d\mu^*(z).
$$
则
$$
 \boxed{\quad
  \log\frac{b_D(i)}{b_C(i)}
      \le \mathcal R_i+
              C_B(s^{\gamma_1}+s^{-A}q)q^2(1-w_D).
       \quad}                                                      \tag{8}
$$
不要求胞内梯度有固定正下界。令 $P=D,C$，写 $H_P=\prod_{a\subset P,\ a\ne o}(1+Z_a)$，$N_P=\langle (1+Z_o)H_P\rangle$。精确地
$$
   \frac{b_P(i)}{b_o(i)}
      =\frac{\ell(T H_P)-\langle T H_P\rangle Q_P}{N_P}.            \tag{9}
$$
在两处的 $1-b_P(i)/b_o(i)$ 相减，按 (3) 截到二次。凡未出现 $D$ 外的胞，一概相消。用 (7) 第一行将 $Q_P$ 换成 $S_P^*$，此操作的差也按同一绝对收敛级数扣除纯 $D$ 项。结果为
$$
\begin{aligned}
 &\sum_{a<d}^{*}\langle Z_a^{\mathrm o}Z_d^{\mathrm o}\rangle
       +S_C^*\sum_{a\text{ 外}}\langle T^{\mathrm o} Z_a^{\mathrm o}\rangle
       +S_{\mathrm{out}}^*\sum_{a\subset D,\ a\ne o}
                                  \langle T^{\mathrm o} Z_a^{\mathrm o}\rangle\\
 &\quad-\sum_{a\text{ 外}}\ell(T Z_a)
       -\sum_{\substack{a<d\\a,d\ne o}}^{*}
                           \ell(T^{\mathrm o} Z_a^{\mathrm o} Z_d^{\mathrm o})
       +O_B(s^{-A}q^3(1-w_D)),                                     \tag{10}
\end{aligned}
$$
其中星号要求至少一个细胞在 $D$ 外。$T$ 的两个翻号部分都按零次计，$\langle T^{\mathrm e}Z_a^{\mathrm e}\rangle Q_P$ 已在三次余项内。

关键为 $\ell(T Z_a^{\mathrm o})\ge0$。在远站 $z$ 送远前，$Z_a^{\mathrm o}$ 展开成非负系数的奇自旋积之和，各项乘 $\sigma_z$ 后在 $h_o$ 下沿 $i$ 的导数非负，由 GKS。故 (10) 中这些带负号的项可直接丢掉。其余单胞远腿 $\ell(T^{\mathrm o} Z_a^{\mathrm e})$ 用 (6)。这里没有断言 $T^{\mathrm e}$ 比 $T^{\mathrm o}$ 再小一阶。

取 $a,d\ne o$ 的不同两胞，至少一枚在外。第一行相应的三份配对与第二行的三胞远腿按 (5) 合为 $\rho(x_o,x_a,x_d)u_a u_d$ 及幂误差。若 $a$ 在外且 $d=o$，第一行给 $2G(x_o,x_a)u_o u_a$ 及幂误差。若 $a$ 在外且 $d=a$，有 $G(x_o,x_a)u_a^2$ 及幂误差。这三类正是 $\mathcal R_i$，总误差保留外荷因子。

(10) 左侧实际是 $(b_D-b_C)/b_o$。由 (9) 与 (3) 有 $b_D/b_o=1+O_B(s^{-A}q)$。先在 (10) 丢掉有利项后再除，利用 $\mathcal R_i\le C_B q^2(1-w_D)$，并将 $1-b_C/b_D$ 换成负对数，得到 (8)。这样不会把未计量级的有利项乘误差后当作二次小量。

## 按下行路径平均

对每个细胞有 $\nu_C(a)\le u_a/Q_C$，因为沿路单独荷之和总不小于父荷。$\mathcal R_i$ 在同一细胞内恒定非负，故
$$
       \int\mathcal R_i\,d\nu_C(i)
                       \le 3\mathcal P/Q_C .
$$
其中三恰是三个可标记的槽数。对 (8) 误差取平均用 $\nu_C(D)=w_D$。由 (7)，$(S-Q_C)/Q_C=O_B(q^2\omega)$，所以可将其换成 $\log(S/Q_C)$，只损失 $O_B(q^4\omega)$。最后统一 $A$ 的选择，取 $\delta>0$ 充分小使 $\delta A<1/2$，选整数 $m$ 使 $s\asymp q^\delta$，可取 $0<\eta\le\min(1/2,\delta\gamma_1)$。于是得到 (1)。不同的父盒按各自的 $q$ 取 $m$，不需要固定树高或各胞相同的近似精度。

[base]: ../../20261211-ising-c4-09/audit/tree.md
[rel]: ../../20261211-ising-c4-09/cosine/relative.md
[amp]: ../../20261211-ising-kac-fold/amplitude.md
[odd]: ../../20261211-tangent-uniqueness/higher/signed.md
[even]: ../../20261211-tangent-uniqueness/fk/fusion.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[three]: ../../20261211-tangent-uniqueness/rigidity/vertex.md
[lower]: ../../20261211-ising-kac-fold/weak.md
