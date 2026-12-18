# 磁振幅只需边际方向的有限阶系数

## 命题

在[题定临界原格](../../../problem.md)上，取一枚非负非零光滑紧支探针 $p$，令
$$
 M_R(f)=R^{-3}\sum_{i\in\mathbb Z^3}f(i/R)\sigma_i,\quad
 Z_R=\|M_R(p)\|_2,\quad A_R=R^\Delta Z_R .
$$
以下均以[前次 C 候选][C]、Ising I 的矩与换单位结论、伸缩固定场 $Q$ 的共形提升及下文的局部解析输入为前件。用 $Q$ 的 $p$ 方差一的单位，$\Delta$ 是磁维数。于是
$$
 \frac{Z_{\lambda R}}{Z_R}\longrightarrow\lambda^{-\Delta}
 \quad\text{在任意正紧倍率段上一致}.                              \tag{1}
$$
这是换测试函数和二阶矩收敛的结论。若 $A_R$ 有正有限极限 $a$，则对每枚非零非负 Schwartz 探针 $h$，$R^\Delta\|M_R(h)\|_2\to a\|Q(h)\|_2>0$，且 $R^\Delta M_R\Rightarrow aQ$，混合矩也收敛。反过来只要一个这样的探针有正有限极限即可。也可取两枚分离正窗的协方差开方，因固定端的相应二点严格正。

令 $E$ 是 $Q$ 中翻号偶、空间反演偶、维数三的标量初级态空间。**不限定它的维数或任何更低标量的个数。** 固定下文的一种充分大整数分块 $B$ 及格宽 $R_j=R_0B^j$。存在 $E$ 上的一个多项式 $P$，$P(0)=0$，使
$$
 \boxed{\displaystyle
       \log A_{R_n}=a_0+\sum_{j<n}P(x_j)+o(1).}                     \tag{2}
$$
$x_j$ 是一份实际条件比状态相对固定点的中心**线性投影**。$P$ 仅由固定点处的有限阶导数给出。若局部势的梯度指数为 $\theta\in[1/2,1)$，可取
$$
                 \deg P\le D=\left\lfloor
                             \frac{2\theta-1}{1-\theta}\right\rfloor .
                                                                        \tag{3}
$$
这里 $D=0$ 指零多项式。本结论给出任意重数的归约，未断言对未知的实际 $x_j$ 已有求和定理。

## 固定同一份图表

在 C 下，只需 [07 的局部图表][fixed]，在实现 $Q$ 的全尾使用同一份报告，无须为全切线集换表或使用非平稳谱。取满足[谱识别][spectrum]、[球面共轭][sphere]和[单磁腿][leg]要求的同一个充分大的 $B$。参考[前次局部磁增益 (10)][gain]，这里用其原先的局部仪器版本。作为输入，具体采用以下性质。

1. 实际条件比偏移 $q_j$ 趋零且 $q_{j+1}=Tq_j$，$T$ 在零附近实解析，$T(0)=0$。$DT(0)$ 模一谱仅有半单的一，谱空间用 $E$ 表示。记中心投影为 $\Pi$，补空间为 $V$，允许有膨胀谱。以 $x_j=\Pi q_j$，
$$
 \begin{aligned}
    &(I-\Pi)(T-I)(x+\psi(x))=0,\qquad \psi(0)=D\psi(0)=0,\\
    &f(x)=\Pi(T-I)(x+\psi(x)),\qquad y_j=q_j-x_j-\psi(x_j).
 \end{aligned}                                                       \tag{4}
$$
$\psi$ 在原点附近解析，由 $DT(0)|_V-I$ 可逆。若需合并步数，先将 $T$ 换为相应的幂，(4) 和下文的函数都对同一大步定义。
2. 取[长度稿 (4)–(6)][length]的局部势 $\mathcal E$ 和相应指数 $\theta$。记 $v_j=|f(x_j)|+\|y_j\|$，$e_j=-\mathcal E(q_j)$。删去有限初段并重编号后
$$
 \begin{gathered}
      e_j\downarrow0,\quad e_j-e_{j+1}\ge c v_j^2,\quad
       e_j^\theta\le C v_j,\qquad
       \|q_{j+1}-q_j\|\le C v_j .
 \end{gathered}                                                       \tag{5}
$$
3. 用[后验算子][posterior]与[单磁腿 (2)、(6)][leg]，$\Gamma(q)$ 为冻结此步后奇读数的首增益对数。即以固定极限左泛函为一，解归一算子的压缩不动点，取原算子在此向量上的分母对数。由[局部磁增益][gain]，每个固定有限阶上它均光滑，$\Gamma(0)=-\Delta\log B$。这里仅需 $D+1$ 阶，另取至少一次连续导数。

## 求和精度

对任意 $2-1/\theta<\rho\le1$，取 $a=1-\theta(2-\rho)>0$。当 $e_j>0$ 时由凹性
$$
       e_j^a-e_{j+1}^a\ge a e_j^{-\theta(2-\rho)}(e_j-e_{j+1})
                          \ge c_a v_j^\rho .                       \tag{6}
$$
$e_j=0$ 则此后恒为不动点零。特别 $\sum_{j\ge n}v_j\le C e_n^{1-\theta}$，故 $\|q_n\|\le C e_n^{1-\theta}$。若 $\theta>1/2$，
$$
 e_n=O((1+n)^{-1/(2\theta-1)}),\qquad
 \|q_n\|=O((1+n)^{-(1-\theta)/(2\theta-1)}).                       \tag{7}
$$
第一式由 $e_{j+1}^{1-2\theta}-e_j^{1-2\theta}\ge c$。$\theta=1/2$ 时改为指数衰减。

实际磁腿和冻结磁腿的差可和，因一步误差至多为前步误差乘固定的 $\gamma<1$ 加 $C\|q_{j+1}-q_j\|$。由[增益式 (10) 及其后对末端的证明][gain]，有
$$
       \log A_{R_n}
          =c_0+\sum_{j<n}[\Gamma(q_j)-\Gamma(0)]+o(1).
$$
所引式中末端是一个有正有限极限的磁单位比。这里只用其对数收敛，未将末端相邻差断为绝对可和。由 (6)，$\sum_j\|y_j\|<\infty$。把 $\Gamma(q_j)-\Gamma(0)$ 换为
$$
                   g(x_j)=\Gamma(x_j+\psi(x_j))-\Gamma(0)
$$
只改动一个有极限的和。取 $P$ 为 $g$ 到 $D$ 次的 Taylor 多项式。(7) 使 $\sum_j |x_j|^{D+1}<\infty$，故得 (2)。因 (1)，(2) 在 $R_n\le R\le BR_n$ 内以 $A_R$ 替代左端仍一致成立。

## 如何删去进一步的项

下列规则允许整项消去，均不改变 (2) 的含义，常数 $a_0$ 随之更换。

* 若某函数 $h$ 满足 $|h(x)|\le C|f(x)|^\rho$，$2-1/\theta<\rho\le1$，由 (6) 可忽略 $h$。特别任一满足 $h=\sum b_i f_i$ 且 $b_i$ 局部有界的组合都可以。只需这些等式在 $D$ 阶内成立，余项 $O(|x|^{D+1})$ 已消去。
* 还可只在锥 $|x|\le C|f(x)|^{(1-\theta)/\theta}$ 中验证上项的界。的确，若 $\|y_j\|\le |f(x_j)|$，则由 (5)–(6) 必在此锥内。在其余点，$|x_j|\le C\|y_j\|^{(1-\theta)/\theta}$，仅凭此式不足以忽略一次项。下一节给出所需的补充估计。
* 若已知某次方向上的系数非零，可以比较实际 $x_j$ 的方向再决定符号。只凭多项式 $P$ 非零不能宣布原格没有纯幂，因还可能沿严格收缩方向进入固定点。


## 双曲方向的逐点跟踪

对某个 $0<\lambda<1$，
$$
               \|y_j\|\le C\big(\lambda^j+|x_j|\,|f(x_j)|\big).
                                                                       \tag{8}
$$
这一步也适用于 $f$ 有非孤立零集的情形。设 $A=DT(0)|_V$，分析 (4) 的坐标变换，一致有
$$
 \begin{aligned}
    x'&=x+f(x)+O((|x|+\|y\|)\|y\|),\\
    y'&=Ay+O(|x|\,|f(x)|+(|x|+\|y\|)\|y\|).
 \end{aligned}                                                       \tag{9}
$$
第一行用 $DT(0)$ 的分块，第二行用 $\psi(x')-\psi(x)$。取足够小尾部，$w_j=|x_j||f(x_j)|$ 满足
$$
     |w_{j+1}-w_j|\le\epsilon(w_j+\|y_j\|)
$$
且 $\|y_{j+1}-Ay_j\|\le C w_j+\epsilon\|y_j\|$，$C$ 在缩小邻域时有界。第一式由 $Df=O(|x|)$、$f=O(|x|^2)$ 和 (9) 得到。

稳定投影向前求和，膨胀投影向后求和，给某个 $\gamma<1$ 和固定 $C_1$，
$$
    \|y_i\|\le C_1\gamma^i+
        C_1\sum_{k\ge0}\gamma^{|k-i|}(w_k+\epsilon\|y_k\|).
$$
取 $\gamma<\lambda<1$，对固定 $j$ 以 $\sup_{i\ge0}\lambda^{|i-j|}$ 乘各项后取上确界，记结果为 $Y,W$。有 $Y\le C_2(\lambda^j+W+\epsilon Y)$。累加 $w$ 的差给 $W\le w_j+C_3\epsilon(W+Y)$。先定 $\lambda$ 再取 $\epsilon$ 小，吸收即为 (8)。

故在 $\|y_j\|>|f(x_j)|$ 的点上 $v_j\le C\lambda^j$，由 (5)–(6) 连 $|x_j|$ 也有指数上盖。这完成锥内判据。另有一个常用推论。将 (8) 代回得
$$
            x_{j+1}=x_j+f(x_j)+O(|x_j|^2|f(x_j)|+\lambda^j).          \tag{10}
$$
取 $\lambda^{1/k}<\mu<1$，$k$ 为任意给定正整数。若从某一步起始终 $|x_j|\le\mu^j$，则已是纯幂。否则充分晚时一旦 $|x_j|>\mu^j$，由 (10) 下一步仍有此性质，且 $\lambda^j=o(|x_j|^k)$。所以在非指数支上可按任意给定有限阶消去 (10) 的指数项。若 $f$ 恒零，(10) 从无穷远倒求即得指数支。

[C]: ../../20261214-absolute-magnetization/work/result.md
[fixed]: ../../20261211-ising-c4-07-radial-comparison/flow/fixed.md
[spectrum]: ../../20261211-ising-c4-07-radial-comparison/spectrum/value.md
[sphere]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[length]: ../../20261211-ising-c4-07-radial-comparison/drift/length.md
[posterior]: ../../20261211-ising-c4-02-entropy/balance/posterior.md
[leg]: ../../20261211-ising-c4-02-entropy/balance/leg.md
[gain]: ../../20261214-absolute-magnetization/work/tracepath.md
