# 漏掉一个平面方向时，整个锥外场的最优预测也有严格幂

本端 ising-c4-03，Lacia。本页在[角度稿](angle.md)及[实幂方差 (1)–(2)](../variance.md)所列输入下作条件证明。固定一条实际磁切线 $X$，$\mathbb P$ 是整场律，$P$ 是给定平面，$y\in P$。令
$$
      W=\frac{b_P(h,H)^q}{E b_P(h,H)^q},\qquad \mathbb P_q=W\mathbb P,
                   \qquad 0<h\ll H .
$$
$b_P$ 为角度稿的两枚正窗之间的给定平面协方差，$q$ 为固定非零实数。$q=2$ 只需角度稿，不另用实幂方差。取 $P$ 内单位向量 $v$ 和 $0<\gamma<\pi/2$。令
$$
     \Omega_y=\{x:(x-y)\cdot v>|x-y|\cos\gamma\},\qquad
     \mathcal B_y=\sigma(X|_{\mathbb R^3\setminus\overline{\Omega_y}}).
$$
锥面上任何可从外侧逼近的资料均可用。$\gamma$ 不随 $h,H$ 改变。

## 结论

存在 $\delta=\delta_{q,\gamma}>0$ 使
$$
 \boxed{\quad
    \|E[\sqrt W\mid\mathcal B_y]\|_2
          =\sup_{V\ge0,\ V\in\mathcal B_y,\ EV=1} E\sqrt{W V}
          \le C(h/H)^\delta .\quad}                                \tag{1}
$$
等号是条件期望的二次对偶性。常数对实际切线、位置及方向一致。$q=2$ 时特别有
$$
 \|E[b_P(h,H)\mid\mathcal B_y]\|_2\le C(h/H)^{3/2+\delta}.
                                                                    \tag{2}
$$
这里允许锥外任意依赖半径的平方可积测试。锥外可以包括同一张 $P$ 的一整个半面。对 $H=1$，将 $b_P(h,1)$ 换为 $|\operatorname{Cov}(A_{P,h}^y,F\mid X_P)|$，任意固定有界正高度紧支 $F$，仍有 (2)，用[点标记 (3)](../mark.md)即可。

若 $\ell$ 是平面 $P$ 上过 $y$ 且垂直于 $v$ 的直线，令 $\mathcal B$ 表所有锥 $\Omega_z$，$z\in\ell$，的并的闭包外的体场资料。取 $q=1,2$，$\nu$ 为 $\ell$ 上[曲线稿](../curve.md)允许的测度。有随机 Borel 集 $S(X)\subset\ell$ 使
$$
 \boxed{\quad
     M_{P,q}^{\nu}(\ell\setminus S)=0,\qquad
              N(S)=0\quad\text{几乎处处}
        \quad}                                                     \tag{3}
$$
对任一 $\mathcal B$ 可测的有限随机测度 $N$ 成立。$S$ 不依赖 $N$，允许各 $N$ 使用各自的零概率例外。因而 $M_{P,q}^\nu$ 与它自己在 $\mathcal B$ 下的条件平均也互奇异。选取足够小的 $\gamma$，任一指定的相交面 $Q$ 都在可读区，交线本身无需另读，故 (3) 同时适用于 $Q$ 可测的随机测度。$N$ 的平均可与弧长奇异，甚至可在从锥外选出的随机点上放原子。

## 一个环内存在被遗漏的局部信息

以下以 $y$ 为原点，长度暂除以中间尺度 $r$，不用 $X$ 在伸缩下不变。使用角度稿的立方开环 $\mathcal A_K$、内外两圈 $C$、中间开环 $D$。取 $h\ll r\ll H$，间隔门槛只依赖下文固定参数。记 $p=E[W\mid\mathcal A_K]$。有 $p\le C_{K,q}$，证明同角度稿。

给定一个整数 $m$，取 $P$ 内 $m$ 条从原点出发的等分射线，使每个扇形张角小于 $\gamma/4$。在满足角度稿 (5) 的见证 $f_0$ 中可以同时避开这有限多条射线的 $\zeta_0$ 邻带，仍有
$$
                         E_q f_0-E f_0\ge1/2 .
$$
取 $0\le f_0\le1$，只读固定环 $\mathcal A_{K_0}$。$q=2$ 时直接在删带步骤用 $m$ 次信息界。对一般 $q$ 说明改动。令 $B=b_P(1/L,L)$，长度仍为 $r$ 单位，$Z=B^q/E B^q$。按角度稿 (4) 的分段及相对表计算，
$$
          E_q[Z^{-1/2}]\le C_q E\sqrt Z .
$$
右侧由[实幂方差 (2)](../variance.md)趋零，倍率为 $L^2$。故可从 $f=1\wedge\sqrt Z$ 出发。固定 $L$ 后 $B$ 有确定的正下界，允许先把 $f$ 对 $B$ 的函数延拓为有界 Lipschitz 函数，再按角度稿做截断和删带。

在 $D$ 内将各射线的开宽 $\zeta$ 细管并记作 $T$，$\zeta\ll\zeta_0$，$\mathcal C$ 为 $C,T$ 的全部体场。按角度稿 (7) 后的估计，先取固定 $K\gg K_0$，再取 $\zeta$ 足够小，有
$$
               E_q |E[f_0\mid \mathcal C]-Ef_0|\le1/4,
          \qquad \|p-E[p\mid\mathcal C]\|_1\ge1/4 .                \tag{4}
$$
$T$ 可用方管。只需未删扇形之间有确定正距和对管的分块数为 $O_{K,m}(1/\zeta)$。

给定 $\mathcal C$ 后，$p$ 只读 $P\cap(D\setminus\overline T)$ 的 $m$ 枚扇形片 $S_i$，由开壳分隔。取三维开锥 $U_i$，轴沿该扇形中线，半角 $\gamma/3$。$S_i$ 在其内，与该锥外有一致正距。令 $\mathcal G_i$ 为 $\mathcal C$ 加上其余各片和 $D$ 内 $U_i$ 以外的体读数。给定 $\mathcal C$ 和其余各片后，用[角度稿的条件比较](angle.md#任意方向可用的条件比较)时须处理混合给定的体域与面片。以下改用全为体域的方式。

对每个 $S_i$ 取固定的薄开邻域 $V_i\subset D\setminus\overline T$，包含该片的相对内部即可。保持邻域两两正距，各自与相应锥外有正距。可用充分小的距离增厚再交 $D\setminus\overline T$，片边缘没有额外记录。改记 $\mathcal G_i$ 为 $\mathcal C$ 加其余各 $V_j$ 的体资料以及 $D$ 内 $U_i$ 以外的体资料，记 $\mathcal C_i$ 为 $\mathcal C$ 加其余各 $V_j$。按开域条件比较，在 $\mathcal C_i$ 下 $V_i$ 与 $D$ 内未给的锥外资料的联合律有相对条件边际乘积的固定正下界。$p$ 在 $\mathcal C_i$ 上再给 $V_i$ 后可测。故和角度稿 (7) 同理，
$$
        \|p-E[p\mid\mathcal C_i]\|_1
                      \le C\|p-E[p\mid\mathcal G_i]\|_1 .
$$
给定 $\mathcal C$ 后，全部 $V_i$ 的联合律与条件边际乘积双向可比，按分离相对表逐片用即可。在乘积律下，对 $p$ 与独立副本之差逐个坐标替换作三角不等式，取每坐标的逼近 $E[p\mid\mathcal C_i]$，得到
$$
   \|p-E[p\mid\mathcal C]\|_1
                   \le C\sum_i\|p-E[p\mid\mathcal C_i]\|_1 .
$$
具体地，左端先由两份条件独立副本的差上盖，将两份的联合律换成乘积坐标律。每次只改第 $i$ 坐标，上述逼近在改前后相同。两份误差分别换回原律，各只花固定倍。

由 (4)，存在 $i$ 使 $\|p-E[p\mid\mathcal G_i]\|_1\ge c>0$。令 $a$ 是括号内差的符号，$J=(a-E[a\mid\mathcal G_i])/2$，则 $|J|\le1$ 且
$$
     E_q J\ge c/2,\qquad E[J\mid\mathcal G_i]=0 .
$$
$J$ 读整个 $\mathcal A_K$。因为 $\mathcal G_i$ 包含内外领圈，给定环外的体场以后第二式仍成立。故它在给定 $D\cap U_i$ 之外的全部体场后均值为零。最后绕法向旋转，使 $U_i$ 的轴到达指定的 $v$。$W$ 用旋转对称的窗，$\mathbb P_q$ 在这种转动下不变。环也跟着转，仍在欧氏半径 $[1/K,2K]$ 间。恢复 $r$ 单位，得到只读该环的 $J_r$ 及
$$
 \begin{split}
   |J_r|&\le1,\qquad E_q J_r\ge c_*>0,\\
   E[J_r\mid X\text{ 在 }(\Omega_y\cap\{r/K<|x-y|<2Kr\})
                     \text{ 的闭包外}]&=0 .
 \end{split}                                                       \tag{5}
$$
若给定的是更少的资料，零均值当然保留。

## 原律条件下和重权下的两个偏差界

按角度稿的环距选择取 $n\ge c\log(H/h)-C$ 个相隔充分远的倍率，令 $S_n=\sum_j J_{r_j}$。在原律下，即使给出 $\mathcal B_y$ 及其余所有环的 $J$，每项条件均值仍为零。逐项用有界中心变量的指数矩上盖 $E e^{u J}\le e^{u^2/2}$，即得
$$
       \mathbb P(S_n\ge c_* n/2\mid\mathcal B_y)\le e^{-c_1 n}.
                                                                    \tag{6}
$$
重权下不要求条件均值有下界。用角度稿的整场重权相对混合，邻环比足够大使
$$
        E_q e^{-u S_n}
           \le (1+\varepsilon)^n\prod_j E_q e^{-u J_{r_j}}
           \le (1+\varepsilon)^n e^{n(-u c_*+u^2/2)} .
$$
先取充分小的 $u>0$，再取 $\varepsilon$ 小，得到
$$
                       \mathbb P_q(S_n<c_* n/2)\le e^{-c_2 n}.      \tag{7}
$$
将 $E\sqrt{W V}$ 按这两个事件拆开，每项作 Cauchy。$V$ 可测于 $\mathcal B_y$ 且均值一时，(6) 控制第一项，(7) 控制第二项，证明 (1)。

## 随机选点

取 $H=1$，先以 $s\downarrow0$ 代替 $h$ 做上述检验。各环的 $J_{r_j}$ 可按平移给出 $\ell$ 上联合可测的版本。对 $z\in\ell$ 的检验，先将每个 $J_{r_j}$ 沿 $\ell$ 以积分一的非负光滑短窗卷积。宽度可随 $s,j$ 取得足够小。均值 $E_{q,z}$ 改变可小于 $c_*/4$，因为每个固定 $s$ 的权有界，整场平移在二次空间强连续，且相对中心的配对不依赖 $z$。每项仍只读该环的两倍扩张，半径比预先留足。对原律给定 $\mathcal B$ 和其余环后均值为零，由卷积前各个中心的 (5) 取条件期望并积分即可。$\mathcal B$ 对所有中心同时在锥外。因此 (6)–(7) 用新的固定正门槛仍成立。卷积后的和除以 $n$ 记作 $Z_s(X,z)$，对 $z$ 有连续版本，且固定 $s$ 有确定 Lipschitz 上界。

取 $0\le a_s(X,z)\le1$ 为 $Z_s$ 的连续分段线性函数，在 $Z_s\le c_*/4$ 时为零，在 $Z_s\ge c_*/2$ 时为一。缩小正指数后，
$$
       E[W_{q,s}(z)(1-a_s(X,z))]\le C s^\delta,\qquad
       E[a_s(X,z)\mid\mathcal B]\le C s^\delta.                    \tag{8}
$$
$W_{q,s}(z)$ 表在该点、该尺度的同一正窗权。第二式可在一份零概率集外对全部 $z$ 同时成立，先对可数稠密点取交，再用给定 $\mathcal B$ 的正规条件律和位置连续性。因此任一 $\mathcal B$ 可测且总质量可积的 $N$ 有 $E\int a_s\,dN\le C s^\delta E N(1)$。

各检验的支撑离 $z$ 至少 $c s$，可在选最内环时要求至少 $2s$，含卷积后余量。按[角度稿 (8)–(9)](angle.md)对整场外部测试的传递，第一式给
$$
                  E\int(1-a_s)\,dM_{P,q}^\nu\le C\nu(1)s^\delta.
$$
具体地，先对 $h\ll s$ 用该稿 (8) 由 $W_{q,h}$ 换成 $W_{q,s}$，再固定 $s$ 按位置小块上的矩形逼近把 $h$ 送零。沿 $s=2^{-j}$ 求和，取 $S=\{z:\lim_j a_{2^{-j}}(X,z)=1\}$ 得 (3)。一般有限随机测度 $N$ 可先除以 $1+N(1)$。

因而即使在锥外场上加任意条件独立的随机数生成 $N$，也不能让它与 $M_{P,q}^\nu$ 有非零共同部分。若对同一锥外场补两份独立锥内资料，得到的同种标记亦几乎必互奇异。上述估计针对条件协方差的振幅及其积分，尚未给出来自一般三次外响应的密度可测于某个锥外的表示。不能用 (1) 直接估计两端都读同一张完整平面的乘积。
