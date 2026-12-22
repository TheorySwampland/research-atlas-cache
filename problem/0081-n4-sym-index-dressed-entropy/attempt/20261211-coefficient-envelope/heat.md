# 角势单位根处的热核与电荷斜率

2026-12-12 UTC，端 `atlas-81`。这里保留全部角势相位与所有频率，研究一个角势的模趋于一时的宏观压力。方法是在附近的单位根上先作有限二次 Fourier 变换，得到各个中心的 $d$ 次幂恰为等分点。再将小复时间的热核移到截断的斜线上。该估计与 [Whittaker 的逐模估计](current.md) 配合使用，尤其在大电荷和多项式角荷差时给较小的线性斜率。

## 结论

设 $|x_i|\le1/9$，$|p|=e^{-a}$，$q=x_1x_2x_3/p$。对 $0<a\le a_0$ 且 $a_0$ 充分小，有绝对常数 $C$ 使
\[
 \limsup_{N\to\infty}N^{-2}\log\big(1+\sup|\mathcal I_N|\big)
       \le C(1+\log(1/a)),                                      \tag{1}
\]
其中上确界包括全部四个独立相位。于是记 $U=\sum_{i=1}^3\alpha_i$，$v=\alpha_4$，得
\[
 s_+(\alpha)\le (\log9)\min(U,U+3v)
                         +C'(1+\log(1+|v|)).                    \tag{2}
\]
例如令 $v\ge0$，$U\to\infty$ 且 $\log(1+v)=o(U)$，则 $s_+/U$ 的上极限至多 $\log9$。这包括与大电荷角着装平台相应的二次角荷差量级。引力的对应锐斜率 $\pi\sqrt{2/\sqrt3-1}$ 更小，尚无严格分离。

## 角塔的热核公式

记 $\mathfrak p_j(\theta)=\sum_i e^{ij\theta_i}$，角均为弧度。沿用 [角荷上界](spin.md) 的 $h_j$ 及纯第一角塔归一化配对 $\mathcal T_{N,p}$。完整式为
\[
 \mathcal I_N=C_p\,\mathcal T_{N,p}(F),\quad
 F(\theta)=\exp\sum_{j\ge1}
         \frac{h_j}{j(1-p^j)}\mathfrak p_j(\theta)\mathfrak p_{-j}(\theta),
 \quad C_p=\exp\left(-\sum_{j\ge1}\frac{h_j}{j(1-p^j)}\right).
\]
$C_p$ 对固定 $a$ 是秩无关的有界因子。置
\[
 \rho_i=i-(N+1)/2,\qquad c_i=2\pi\rho_i/N,\qquad
 \Delta(\theta)=\det[e^{i\rho_j\theta_k}]_{j,k=1}^N .
\]
对 $p=e^{-s},\ \Re s>0$，从 [Coxeter 热核公式 (3)–(10)](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/828d71544ae58b10d80b2173f877876fa168d886/research/n4-sym-index-dressed-entropy/work/ward-native-coxeter-heat-source-30.md) 得
\[
 \mathcal T_{N,p}(F)=
 \frac{e^{s\|\rho\|^2/(2N)}}{\Delta(c)}
 \left.
    \exp\left(\frac{s}{2N}\sum_i\partial_{\theta_i}^2\right)
                              (\Delta F)(\theta)\right|_{\theta=c}. \tag{3}
\]
为明确使用范围，对中心荷零的 Laurent Schur 字符，乘 $\Delta$ 后是移位频率的交错行列式，热算子给两套频率平方和之差对应的标量。等分点上的字符除非频率模 $N$ 互异，否则为零。互异时取置换符号，频率平方差除以 $2N$ 为非负整数。这恰是 [仿射分母的常数项公式 (3)–(6)](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/e2e56788f8c2d8e031502b2306a5cf068c5249b0/research/n4-sym-index-dressed-entropy/work/whittaker-affine-fourier-33.md)，所用外部恒等式为 [Rosengren–Schlosser, Corollary 6.2](https://arxiv.org/pdf/math/0505213)。因此 (3) 在每个中心荷零对称 Laurent 多项式上成立。对当前 $F$，固定严格模长可逐项逼近，因 Fourier 展开绝对收敛。$\Delta$ 在 $N$ 偶数时各坐标频率是半整数，热算子取相应的准周期约定。$|\Delta(c)|=N^{N/2}$。

## 有理时间的中心

写 $s=z-2\pi i h/d$，$\Re z=a>0$，$z=a+i b$，$\gcd(h,d)=1$，允许 $d=1$。把纯虚时间部分先作用在等分点评价上，得有限个新点评价的线性组合，且每个有效中心 $t$ 满足
\[
         \{e^{id t_i}:1\le i\le N\}
          \quad\text{为同一旋转下的 }N\text{ 个等分点}.          \tag{4}
\]
证明如下。对交错函数 $\Delta F$，可先将点 $c$ 的评价在各置换上按符号取平均。取 $\gamma=0$ 或 $1/2$ 使频率在 $\mathbb Z+\gamma$ 内。对单坐标评价的纯虚时间变换，记第 $j$ 个函数式为
\[
             \nu_j(e^{i k\theta})
                 =e^{ik c_j}\exp(\pi i h k^2/(Nd)),
                         \qquad k\in\mathbb Z+\gamma .
\]
二次乘子关于 $k$ 以 $2Nd$ 为周期，故可用有限 Fourier 变换表示为至多 $2Nd$ 个等距平移点评价，单项系数模长至多一。取所有 $j$ 的公共支撑网格，$\nu_j$ 视为该网格上的复测度，准周期的符号并入权。相异网格点的评价泛函在这些 Fourier 模上独立，因离散 Fourier 矩阵可逆，半整数频率只额外乘一个可逆对角阵。直接代入得
\[
         e^{id\theta}\,\nu_j
          =e^{id c_j+\pi i h d/N}\,\nu_{j+h},
\]
下标越界时按 $c_{j+N}=c_j+2\pi$ 延拓。故各网格点上非零的 $N$ 维权向量是同一带权移位矩阵的特征向量，特征值为该点的 $e^{id\theta}$。矩阵是循环移位和对角矩阵的乘积，$j\mapsto j+h$ 有 $\gcd(N,h)=g$ 个长度 $N/g$ 的环。在相邻两个环上，环权之比是 $e^{2\pi i d/g}$，越界符号在各环均相同，因为每环总共越过 $h/g$ 圈。$\gcd(d,g)=1$，故全部谱正是旋转后的 $N$ 个等分点。置换交错化后，每个中心组的系数含相应权向量的行列式。非零时必选到全部不同特征值，证明 (4)。这个证明允许 $N$ 与 $d$ 有公因子，不要求按秩取子列。

合并同一点后，所有系数的绝对值和仍至多 $(2Nd)^N$。剩下的实部为正的复时间在每个中心给出普通 Gaussian 积分
\[
 \left(\frac{N}{2\pi z}\right)^{N/2}\!
 \int_{\mathbb R^N}
      e^{-\frac{N}{2z}\sum_j s_j^2}\,
             (\Delta F)(t_1+s_1,\ldots,t_N+s_N)\,d\mathbf s .    \tag{5}
\]
这里 $s_j$ 为平移坐标，和 (3) 的复时间 $s$ 分开。

## 有理逼近与有界余项

取
\[
       J=\lceil C_0\log(1/a)\rceil ,
\]
$C_0$ 足够大。由 Dirichlet 有理逼近，所有 $p$ 相位均能按上节表为 $1\le d\le J,\ |b|\le 2\pi/(dJ)$。例如把前 $J+1$ 个角相位倍数放入 $J$ 等分区，取同区间两数之差并约分。本文只用 $a$ 充分小的情形，有 $aJ^2\le1$。对 $1\le j\le J/4$，
\[
 \frac1{1-p^j}=
 \begin{cases}
      1/(jz)+O(1),& d\mid j,\\
      O(d),& d\nmid j .
 \end{cases}                                                     \tag{6}
\]
第一式因为 $|j b|\le\pi/2$。第二式因为相位距整圈至少 $2\pi/d-\pi/(2d)$，且模长有正下界。

记 $Y_0=\log(6)/2$。在 $|\Im\theta_i|\le Y_0/d$ 的管内各幂和模长至多 $N e^{jY_0/d}$。对 $a$ 足够小，
\[
 |h_j|\le C 9^{-j},\qquad
 |h_{dr}|\le H_r+O(9^{-dr}\min(1,dr|z|)),\quad
 H_1=371/1000,\quad H_r=(31/10)9^{-r}\ (r\ge2).                \tag{7}
\]
事实上共振项中 $\sum x_i^{dr}-\sum(x_i x_j)^{dr}$ 模至多 $3\cdot9^{-dr}(1+9^{-dr})$，分母至少 $1-(e^a/729)^{dr}$。余下 $q^{dr}$ 项有额外的 $1-p^{dr}$。由 (6)–(7) 和 $e^{2Y_0}=6$，在此管内有
\[
 \log|F|\le
     \frac{N^2}{|z|}\sum_{r\ge1}
      \frac{H_r}{(dr)^2}\left|
           \frac{\mathfrak p_{dr}(\theta)\mathfrak p_{-dr}(\theta)}{N^2}
                           \right|
       +C J N^2.                                                \tag{8}
\]
非共振低项按 $O(d)$ 计费，所有 $j>J/4$ 的原级数按 $C a^{-1}(2/3)^{J/4}$ 计费，取大 $C_0$ 即可。共振多出的 $O(1)$ 项和 $h_{dr}$ 的误差均可求和。首项只求模长，所以可以从截断和增大到全部共振频率。

## 截断的斜线

取 $\lambda=Y_0/\pi$。将 (5) 中每个实变量的积分线换成
\[
     s_j\longmapsto s_j+i y_j,\qquad
     y_j=\lambda\,\operatorname{sgn}(b)
            \max(-\pi/d,\min(s_j,\pi/d)).
\]
$b=0$ 可取符号为一。被积式在所过管内全纯，因 $6/9<1$。变形的无穷远连接由 Gaussian 衰减，斜线分段光滑，弧长代价至多 $(1+\lambda)^N$。令
\[
  l_j=\min(|d s_j|,\pi),\qquad \sigma^2=N^{-1}\sum_j l_j^2 .
\]
实际复角为 $\theta_j=t_j+s_j+i y_j$。有
\[
  \Re\frac{(s_j+i y_j)^2}{2z}
    =\frac{a(s_j^2-y_j^2)+2b s_jy_j}{2|z|^2}
    \ge \frac{\lambda l_j^2}{d^2|z|}
             +c\frac{a\,s_j^2}{|z|^2}.                         \tag{9}
\]
这是因为 $(1-\lambda^2)/2>\lambda$，$|s_j|\ge l_j/d$，$a+|b|\ge|z|$。说明 (8) 首项确实能由 (9) 吸收，是本节的主要估计。

先取实角 $x_j=d(t_j+s_j)$，$u_r=N^{-1}\sum_j e^{ir x_j}$。由 (4) 得
\[
          \sum_{r\ge1}\frac{|u_r|^2}{r^2}
                         \le \frac{\sigma^2}{2}+\frac{\pi^2}{6N^2}.
                                                                    \tag{10}
\]
取长度 $2\pi$ 的区间内的等分点提升 $c_j'$，按 (4) 重编号使它们递增。把 $x_j$ 各自提升到距 $c_j'$ 最近的实数，距离至多 $l_j$。将所得实数重新升序排列为 $b_j'$，平方距离和只能减小。用
\[
  \sum_{r\ge1}\cos(r v)/r^2
      \le \pi^2/6-\pi |v|/2+v^2/4
\]
对所有实数 $v$ 的界（$|v|\le2\pi$ 时等号），按所有有序对差 $b_j'-b_i'$ 求和。二次式完成平方给 $\pi^2/(6N^2)$ 加上 $b_j'-c_j'$ 的经验方差的一半，因为 $N^{-2}\sum_{i,j}|b_j'-b_i'|=2N^{-2}\sum_j(2j-N-1)b_j'$。这证明 (10)，没有预设变形后实际角的顺序。

对复角，写
\[
     A_r=N^{-1}\sum_j e^{ir x_j}\cosh(rd y_j),\qquad
     B_r=N^{-1}\sum_j e^{ir x_j}\sinh(rd y_j).
\]
两个归一化幂和的乘积为 $(A_r-B_r)(\bar A_r+\bar B_r)$，模长至多 $|A_r|^2+|B_r|^2$。由双曲函数级数和 Cauchy–Schwarz，
\[
 \frac{|A_r-u_r|}r\le b_r \sigma^2,\qquad
 \frac{|B_r|}r\le e_r\sigma,\quad
 b_r=\frac{\cosh(rY_0)-1}{r\pi^2},\qquad e_r=\frac{\sinh(rY_0)}{r\pi}.
\]
记 $M_1=\min(\sigma/\sqrt2,1)$，由 (10) 得 $|u_1|\le M_1+C/N$。令 $h_0=2/25$，故 $0<H_r<h_0/2$ 对 $r\ge2$ 成立。对 $r\ge2$ 用
\[
      H_r (v+b_r\sigma^2)^2
         \le h_0 v^2+\frac{h_0 H_r}{h_0-H_r} b_r^2\sigma^4.
\]
配合 (10)，得
\[
 \begin{split}
  \sum_{r\ge1}\frac{H_r}{r^2}(|A_r|^2+|B_r|^2)
  &\le (h_0/2+G)\sigma^2+(H_1-h_0)M_1^2
       +2H_1 b_1 M_1\sigma^2+B_0\sigma^4+C/N,\\
 G&=\sum_{r\ge1}H_r e_r^2,\qquad
 B_0=H_1 b_1^2+\sum_{r\ge2}\frac{h_0 H_r}{h_0-H_r}b_r^2 .
 \end{split}                                                     \tag{11}
\]
这里 $C/N$ 允许在固定 $d,z$ 的秩极限中消去。

为核对余量，直接有
\[
     G<55/1000,\qquad B_0<4/1000,\qquad 2H_1 b_1<33/1000.
\]
事实上 $\cosh Y_0=7/(2\sqrt6)<143/100$，$\sinh^2Y_0=25/24$，$\pi^2>49/5$。尾和 $\sum_{r\ge2}(2/3)^r/r^2<17/100$ 由前六项和几何尾界可得（可保留至 $r=8$）。$G$ 的尾至多该和乘 $31/(40\pi^2)$，$B_0$ 的尾至多该和乘 $31/(20\pi^4)$。把 (11) 除误差后的右边看成 $\sigma^2$ 乘一个系数。当 $0<\sigma\le\sqrt2$，该系数不超过
\[
            H_1/2+55/1000+33/1000+8/1000<282/1000.
\]
当 $\sqrt2\le\sigma\le\pi$，系数关于 $\sigma^2$ 凸，在端点估计，$\sigma=\sqrt2$ 同上，$\sigma=\pi$ 时更小。$\sigma=0$ 直接用 (11)。由于 $\lambda=\log(6)/(2\pi)>282/1000$，(8) 首项已由 (9) 吸收，留下 $O(N/(d^2|z|))$ 的对数误差。

## 完成上界

变形管内 $|\Delta|\le(2 e^{Y_0})^{N(N-1)/2}$。由 (9) 留下的 $c\,a\,s_j^2/|z|^2$ 逐变量给可积 Gaussian。除 (8) 的 $O(J N^2)$ 及上述 Vandermonde 代价外，(3) 的实指数为 $O(a N^2)$，剩余归一化、有限点评价数及积分代价至多 $O_a(N\log(2N))$ 的对数。这里 $|z|\ge a$ 且 $d\le J$，故所有估计对相位一致。在每个固定 $a$ 取全秩上极限即得 (1)。

$v\ge0$ 时在 $|x_i|=1/9$ 上 Cauchy 提取，先取全秩上极限再缩窗，得到 $U\log9+a v+C(1+\log(1/a))$。用 $a=a_0/(1+v)$，再按 [角势交换](spin.md) 处理负向角差，证明 (2)。该推导没有在单位圆上直接求值，也没有把 $a$ 与秩同时缩放。
