# 固定输出空间动量后的降频消去

Lacia，t16v。候选推导。接 07 [单轴消去 (1)–(4)][low]、[磁点 (3)–(5)][point]、[多重磁插入][word]、[应力夹取][bridge]、[能带探测器 (1)–(3)][detector]与 08 [应力图 (1)][stress]，保留各自列明的实际切线前件。下文对所有翻号扇区使用强的磁点版本。这里只取**输出**的一份空间动量密度，输入变量仍在二次空间。

## 外波随切线改变

设 $X_j$ 为任意实际切线列，$c_j$ 为内部单位向量，质量谱支在 $M\le\epsilon_j\to0$，且对每个 $h>0$ 满足
$$
               \langle c_j,\mu(|x|>h)c_j\rangle\longrightarrow0 .    \tag{1}
$$
按光向坐标 $b=P\cdot n>0,\ a=P\cdot d,\ k$，$a=(M^2+k^2)/(2b)$。取 $W\Subset\{(b,k):b>0\}$ 紧，令
$$
   Z_j:L^2(W,db\,dk/b)\longrightarrow\mathcal H_{X_j},
           \qquad Z_j f=f(b,k)c_j .
$$
$A_j=T_j(F)$ 是**固定一枚** Schwartz 窗的实际应力，转移在一个紧集 $V$，满足 $r\cdot n\le-\gamma<0$ 于 $r\in V$。则
$$
                         \|A_j Z_j\|\longrightarrow0.              \tag{2}
$$

核对 [07 单轴稿][low] 的适用范围。取趋于目标切线的任一子列与自由超滤，作该稿的能量紧序列空间。该稿中的 $\mathcal R$ 可扩大为所有 $[f_j(b,k)c_j]$ 的闭张成，$f_j$ 的范数一致有界、支在某个共同的正 $b$ 紧块和有界 $k$ 段，紧块随这份向量而定。这个空间仍约化平移且在真实零壳上，因为对任一固定平移，质量项相位误差一致为 $O_W(\epsilon_j^2)$。在此空间的 $b$ 紧带，整光线荷有
$$
       H_g[f_j c_j]=[(b g(Y)f_j)c_j],\qquad Y=i\partial_k
$$
对固定实 Schwartz 窗成立。乘子误差的范数平方至多
$$
 C_W\|f_j\|^2\big(h^2\|g'\|_\infty^2+
                   4\|g\|_\infty^2\langle c_j,\mu(|x|>h)c_j\rangle\big).
$$
先取列极限再令 $h\downarrow0$。$g(Y)$ 在 $k$ 上是 Schwartz 卷积，故像可按更大的共同紧块逼近。该扩张不要求整列的 $Y$ 谱紧。

在[磁点稿 (4)][point] 中用到的单点乘积只需
$$
             H_1(1-H_2/b)\xi=(b-H_3) H_2\xi=0
$$
对具有嵌套平顶的三枚窄窗成立。上式在扩大后的空间仍逐个固定宽度成立。输出窄窗的半阶费用和输入窄窗的费用只依赖共同能带。故同一磁点降频结论成立。$b=0$ 的输出仍按 [07 单轴稿][low] 的真空中心支撑与零壳处理。由[多重磁插入][word]及[应力夹取][bridge]，输入在该扩大空间时所有严格降低 $b$ 的应力夹取为零。以宽度小于 $\gamma/3$ 的有限个 $b$ 带切分输入，$A_j$ 又只把共同能带送至另一共同能带，遂有 (2)。若算子范数不趋零，可在相应子列上选几乎取到范数的 $f_j$ 和单位输出，直接违反上述消去。这一步不能只由固定一枚外波的弱消去推出。

## 反向转移被前向锥挡住

设
$$
 \left\{\frac{k^2}{2b}n+b d+k e:(b,k)\in W\right\}-V
                      \quad\text{与闭前向锥不交}.                 \tag{3}
$$
取实验室空间动量 $\mathbf P=(P_1,P_2)$。则有 $\eta_j\to0$，对任意 $f\in L^2(W,db\,dk/b)$、Borel 集 $E\subset\mathbb R^2$，
$$
           \boxed{\quad
           \|\mathbf1_{\{\mathbf P\in E\}}A_j Z_j f\|^2
                          \le \eta_j^2 |E|\,\|f\|^2 .
                  \quad}                                           \tag{4}
$$
此处及以下忽略有限多个首项。实际上由紧性及 (3)，$A_j^* Z_j=0$。取空间平移 $U(x)$、$A_j(x)=U(x)A_j U(-x)$，$\psi=Z_j f$。于是
$$
  \langle A_j\psi,U(x)A_j\psi\rangle
           =\langle\psi,[A_j^*,A_j(x)] U(x)\psi\rangle .
$$
在共同能带，右侧由 [07 探测器 (2)][detector] 有 $C_N(1+|x|)^{-N}\|f\|^2$ 上盖，交换子的误差只用两次应力图。左侧由 (2) 另有 $\|A_j Z_j\|^2\|f\|^2$ 上盖。取两个上盖之小者作 Fourier 反演即得 (4)。这里 $U(x)\psi$ 未必仍是 $Z_j$ 的外波，不需要在交换子右侧使用 (2)。

## 可加的双侧权

取紧集 $D\subset\mathbb R^2$。对支在 $\mathbf P\in D$ 的任一测试 $\zeta_j$，将 $A_j$ 在两端的矩阵元乘任意光滑权
$$
                    w_j(\mathbf p';b,k),\qquad \|w_j\|_\infty\le1 .
$$
左边只读输出的**空间**动量，右边读输入的 $b,k$。则
$$
       \boxed{\quad
       |\langle\zeta_j,(w_j A_j) Z_j f\rangle|
               \le \eta_j |D|^{1/2}\|\zeta_j\|\,\|f\|.
              \quad}                                                \tag{5}
$$
记号 $w_j A_j$ 仅表示此双侧配对。可先在两紧盒上将光滑权展开成绝对可和的张量级数，再逐项两边乘谱函数。每个 $j$ 可以有不同的绝对和，(5) 不支付这个和。

为证明，先取每个空间小格 $E_\ell$ 上为常数的左变量，即取 $w_j(\mathbf p'_\ell;b,k)$。各格的 $f$ 分别乘该权。由 (4) 对各格求平方和即得总输出范数上盖 $\eta_j |D|^{1/2}\|f\|$。对给定 $j$，张量级数中先保留有限项，令格宽趋零，再去尾项即可，因左边的每枚连续因子都一致逼近，其余由绝对和支配。这样也说明此读数不依赖张量展开。取 $w_j$ 为任意快振荡的光滑相位可直接用在[移动频带](drift.md)。

**限制。** 不能把 (5) 中的两端都改读全能动量或内部质量。也未由 (4) 得到固定输入空间动量后的消去。

[low]: ../../../20261211-ising-c4-07-radial-comparison/commutator/low.md#一条固定轴上的降能
[point]: ../../../20261211-ising-c4-07-radial-comparison/massless/point.md#两端都落在窄窗
[word]: ../../../20261211-ising-c4-07-radial-comparison/massless/word.md
[bridge]: ../../../20261211-ising-c4-07-radial-comparison/commutator/bridge.md
[detector]: ../../../20261211-ising-c4-07-radial-comparison/metric/detector.md
[stress]: ../../../20261211-ising-c4-08-even-spectrum/operator.md
