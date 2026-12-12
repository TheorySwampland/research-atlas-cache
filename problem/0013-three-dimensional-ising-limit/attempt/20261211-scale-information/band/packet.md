# 窄平板磁窗的各阶累积量

ising-04，Lacia。采用 [奇前缀估计 (1)](odd.md) 与其中的题定模型和上游。固定预先给定的 $h>0$ 和有界非空开圆盘 $U\subset\mathbb R^2$，任意小均可。令 $\varphi\in C_c^\infty((-1,1))$ 实偶，$\|\varphi\|_{L^2(ds/(2\pi))}=1$，$\psi$ 为其逆 Fourier 变换。

## 窗与规范

取固定有限枚横向频率窗 $a_j\in C_c^\infty(U;\mathbb C)$，满足 [Gevrey 二阶界](odd.md#时间差可积性)。以下以实内积
$$
            (a_j,a_k)=2\Re\int_{\mathbb R^2}
                           a_j(q)\overline{a_k(q)}\frac{dq}{(2\pi)^2}
$$
正交归一，$j=1,\ldots,d$。记 $a_j^+(q)=a_j(q),\ a_j^-(q)=\overline{a_j(-q)}$。对每条实际切线 $Z$ 以本层二点谱白化，
$$
 \widehat F_{j,\epsilon}^Z(q,s)=
      \frac{1}{\sqrt{\epsilon k_Z(q,s)}}\sum_{\sigma=\pm1}
                    a_j^\sigma(q)\,\varphi((s-\sigma h)/\epsilon),
 \qquad
       Y_{Z,\epsilon,j}= Z(F_{j,\epsilon}^Z).
                                                                    \tag{1}
$$
$0<\epsilon<h/4$，实向量 $Y_{Z,\epsilon}$ 的协方差恰为 $I_d$。每个单位投影有一致次高斯界，可由 [实际方差下的次高斯](../../20261211-tangent-uniqueness/rigidity/subgaussian.md) 得到。也可在原实窗取绝对值后用 Wick，因为时间包络为 $\sqrt\epsilon(1+|\epsilon t|)^{-N}$，横向为统一 Schwartz 包络，且 $2a>1$ 使远处的时间二点可积。

## 估计

固定 $1<\theta<4a-1$。对任意偶数 $n\ge4$、任意重复指标 $i_j\in\{1,\ldots,d\}$，有
$$
 \boxed{\qquad
    \kappa(Y_{Z,\epsilon,i_1},\ldots,Y_{Z,\epsilon,i_n})
      =\epsilon^{n/2-1}
          \big[\mathcal T_Z^{(n)}(a_{i_1},\ldots,a_{i_n})
                        +O((Cn)^{Cn}\epsilon^\theta)\big],
            \qquad n\epsilon\le h/8 .
        \qquad}                                                     \tag{2}
$$
系数绝对值至多 $(Cn)^{Cn}$，对切线连续。无需横向窗分离。定义 $\mathcal T_Z^{(n)}$ 时正交归一条件可去掉，所得为实对称多线性型。奇数阶均为零。在固定 $n$ 时，可用任意光滑紧支横向窗，常数依赖其有限组半范数。

为免双下标混淆，余下证明把第 $j$ 槽的输入直接记为 $a_j$，允许它们彼此相等。对每个指定符号表 $\sigma$，在 [奇前缀稿](odd.md) 中选 $\widehat f_j=a_j^{\sigma_j}$，相应的 $V_j,C_{Z,n}$ 另标上 $\sigma$。则
$$
 \begin{aligned}
     \mathcal T_Z^{(n)}(a_1,\ldots,a_n)
      &=c_n\sum_{\sigma:\sum_j \sigma_j=0}
            \int_{\mathbb R^{n-1}}
                  e^{ih\sum_j \sigma_j t_j}
                       C_{Z,n}^{\,\sigma}(\mathbf t)\,dt_2\cdots dt_n,
            \qquad t_1=0,\\
     c_n&=\int_{\mathbb R} \psi(u)^n du>0 .                          \tag{3}
 \end{aligned}
$$
若 $a_j^{\sigma_j}$ 的支撑组分离，则该符号表的时间积分恰为
$$
        (2\pi)^{n-1}
           \int H_Z^{(n)}\big((q_j,\sigma_j h)_{j=1}^n\big)
                       \prod_{j=1}^n a_j^{\sigma_j}(q_j)
                                      \prod_{j<n}dq_j .             \tag{4}
$$
未要求在横向真子组和为零处有普通连续的全动量密度。对这类支撑，(3) 用的是时间差可积的连通矩本身。

## 证明

因 $n\epsilon\le h/8$，(1) 的各时间频率窗嵌在奇前缀稿的截断恒一处，故每槽精确写作
$$
               \sqrt\epsilon\sum_{\sigma_j=\pm1}
                    \int e^{i\sigma_j h t}\psi(\epsilon t)
                                         V_j^{\sigma_j}(t)\,dt.
$$
对固定 $\epsilon,n$ 由快速尾和固定矩上盖可将积分放入累积量。总符号不平衡的项为零，因为各时间动量的可能和避开零。其余各项用共同平移将第一枚时间移到零，在该平移变量中改用 $u=\epsilon t$，得到 $\epsilon^{n/2-1}$ 乘 (3) 的积分，但将 $c_n$ 换成
$$
             \int_{\mathbb R}\prod_{j=1}^n \psi(u+\epsilon t_j)\,du .
$$
在零位移的一阶导数全为零，因 $\int \psi^{n-1}\psi'=0$。在任意位移，各一、二阶偏导及函数本身由 $C^n$ 上盖，保留一槽用一次范数即可。因此新因子与 $c_n$ 之差至多 $C^n n^2(\epsilon\max|t_j|)^\theta$，用了 $1<\theta<2$。由 [奇前缀 (1)](odd.md) 得 (2) 和系数界。

若指定符号的横向支撑分离，任何真子组矩因横向总和非零而消失，故累积量就是矩。按 [时间截面 (1)](merge.md) 的反演，时间频率取到 $\sigma_j h$ 处，截断为一，得到 (4)。最后，切线变化时 $k_Z$ 在紧频区随各固定阶导数连续，由分布收敛、正下界及 [奇前缀稿的统一符号界](odd.md#窗的高阶尾)。所以每枚固定阶截断窗在 Schwartz 拓扑连续，时间差矩逐点连续。按该稿 (3)–(4) 的共同可积上盖，(3) 随切线连续。

## 单窗系数识别

对任意两条同探针归一切线 $X,Y$，有
$$
 \boxed{\quad
 \mathcal T_X^{(n)}(a,\ldots,a)=\mathcal T_Y^{(n)}(a,\ldots,a)
       \ \text{对每个实单位方向 }a\text{ 和每个偶数 }n\ge4
       \quad\Longrightarrow\quad X,Y\text{ 同律}.
       \quad}                                                       \tag{5}
$$
这里实方向指上述复值 $a$ 按实线性空间看待，给出的 (1) 始终为实窗。采用 [固定频率平面判别 (2)](plane.md) 的额外前提。先以齐次性与实极化得到全部多线性型。各槽另独立乘相位 $e^{i\alpha_j}$，仍是允许的实方向；(3) 对每个符号表乘 $e^{i\sum_j\sigma_j\alpha_j}$，故可以分别取出各表。对分离横向小窗用 (4)，各槽可取任意小的 Gevrey 概率核乘常数，故在平面判别的全部 (1) 中密度相等。应用该判别即得 (5)。只使用 $n=4$ 已足以认出 $k_X=k_Y$。

成对比较的常数、充分小的 $\epsilon$ 可依赖窗组。此处逐个偶数阶确定系数，未用高斯近似本身作跨网格等律的证明。
