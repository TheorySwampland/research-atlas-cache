# 两个内点的逆序与端点交换

Lacia，ising-c4-07。沿用[压缩应力](../orbit/projected.md)的温和 Wightman 场和几何伸缩。以下取伸缩不变概率，$S=PTP$，$P$ 为[迹多项式空间](../orbit/subspace.md)的正交投影，$\theta=\operatorname{tr}S$。取 CPT 反酉 $C$ 使 $CS(x)C=S(-x)$，实张量分量的两个指标同时反转故无号。单独的命题与推论均不需要整锥标准性、$K_*<\infty$ 或逆序算子存在。各内点可独立选固定实分量 $A,B$，也可取迹。内积对第二槽线性。

## 结论

设 $\mathcal L$ 为单迹真空波的闭复张成。记 $x\prec y$ 为 $y-x\in V_+$。下列两条等价。

* 对所有 $\psi\in\mathcal L$，有
  $$
     \langle\psi,(A(x)B(y)+B(y)A(x))\Omega\rangle=0
                      \qquad (y\prec x).                           \tag{1}
  $$
* 单迹作为外点，严格早于两个内点时，在真空三点中可从一端移到另一端，即
  $$
      \langle\Omega,\theta(z) A(x) B(y)\Omega\rangle
       =\langle\Omega,A(x) B(y)\theta(z)\Omega\rangle
                              \quad(z\prec x,\ z\prec y).           \tag{2}
  $$
  内点顺序固定，彼此相对位置不受限。

两式均在所写开集按分布读。通过 CPT 和取伴随，(2) 也给出早、晚两个端点及两种内点顺序。事实上 (1) 可以只对一个固定非零的单迹波及其所有平移、Lorentz 变换和实伸缩要求，因为在不变概率的平均表示中，单迹质量测度为正半轴上 Lebesgue 测度乘常数，标量标架上谱是单重的，且上述变换在严格未来类时壳并上传递。这里说的是单迹闭空间中的谱重数。

## 两点传播

先给不依赖场种类的引理。设 $D=D_1+D_2$ 是两个时空变量 $x,y$ 的温和分布，按 $e^{i(p\cdot x+q\cdot y)}$ 合成。若
$$
     \operatorname{supp}\widehat D_1\subset\{q\in\overline V_+\},
    \qquad
     \operatorname{supp}\widehat D_2\subset\{p\in-\overline V_+\},
                                                                    \tag{3}
$$
则
$$
     D|_{0\prec x\prec y}=0\quad\Longrightarrow\quad
                         D|_{V_+\times V_+}=0 .                    \tag{4}
$$

所用的两个解析波前事实见 [Strohmaier–Verch–Wollenberg 第 2 节和命题 5.3 的证明](https://arxiv.org/pdf/math-ph/0202003#page=21)及其所引 Hörmander 定理 8.5.6′。支撑边界光滑外接面的非零法向及其负向都在解析波前集中。另一方面，Fourier 支撑含在闭锥中的温和分布，其解析波前方向也只能在该锥中。后一事实对 (3) 中含直线的闭锥也成立。具体在一点附近用等于一的解析波前截断列 $\chi_N$，支在固定紧集，低阶导数一致有界，且固定 $m$ 下
$$
  |\partial^\beta\widehat\chi_N(k)|
      \le C_m(C_m N)^N (1+|k|)^{-N-m}\qquad (|\beta|\le m).
$$
可从一枚固定窗逐次卷积 $N$ 枚半径 $c/N$ 的光滑概率窗得到，固定次数导数留给第一窗。若测试频率 $k$ 在避开支撑锥的闭小锥中，用稍宽的光滑锥截断先限制 $\widehat D_i$ 的变量 $l$，大频率时 $1+|k-l|\gtrsim 1+|k|+|l|$。在卷积中取 $m$ 大于温和分布所需的导数与多项式权，即得解析波前定义中的上盖。

给定目标 $x_*,y_*\in V_+$。选 $a,b$ 满足
$$
       0\prec a\prec x_*,y_*\prec b.
$$
两条直线分别由 $a$ 指向 $x_*$、由 $b$ 指向 $y_*$，以 $s,t$ 参数化，终点均取一。每条线另取二维线性横截坐标，合记为 $h$。取稍大于一的 $R$ 及充分小的 $\delta>0$，在
$$
           0\le s,t\le R,\qquad |h|\le\delta
$$
的盒内，两点都在 $V_+$，且 $s=0$ 或 $t=0$ 都严格有序。若目标在支撑中，令
$$
             f(s)+f(t)+N|h|^2,\qquad f(s)=(R-s)^{-1}
$$
在盒内支撑上取最小值。$N$ 足够大时只可能在盒内点达到，因两终边发散、两始边不在支撑且横边高于目标值。此处法向 $k=(p,q)$ 取目标函数的微分，满足
$$
             p\cdot(x_*-a)>0,\qquad q\cdot(y_*-b)>0 .
$$
这使 $p$ 不在负闭锥、$q$ 不在正闭锥。由 (3) 该法向不在 $D$ 的解析波前集中，与支撑法向定理矛盾，证明 (4)。这里的法向用 Lorentz 对偶记号，对盒本身没有 Euclidean 或 Lorentz 正交性的要求。

## 复伸缩的两个边界

设 $D_{\rm g}$ 为几何伸缩生成元，$e^{itD_{\rm g}}S(x)e^{-itD_{\rm g}}=e^{3t}S(e^t x)$。记
$$
   V(x,y)=A(x)B(y)\Omega,\qquad V_{\rm r}(x,y)=B(y)A(x)\Omega .
$$
在 $0\prec x\prec y$ 有
$$
                 e^{-\pi D_{\rm g}}V(x,y)=V(-x,-y).                 \tag{5}
$$
确实输出动量 $p$ 和中间动量 $q$ 均为未来，指数是 $e^{i(p\cdot x+q\cdot(y-x))}$。共同伸缩 $e^{t+iu}$ 在 $0\le u\le\pi$ 上不增模。在 $x,y-x$ 独立变量下作任意次时间分部，支付[压缩稿](../orbit/projected.md#分离解析与实时间使用)的各能带多项式上盖，得闭条带连续的向量值延拓。上边界的权 $e^{6\pi i}=1$。先在有界 $D_{\rm g}$ 谱段用解析唯一性，再去掉谱截断即得图等式。单迹波也有
$$
    e^{-\pi D_{\rm g}}\theta(f)\Omega=-\theta(f(-\,\cdot))\Omega
                       \quad (\operatorname{supp} f\Subset V_+).   \tag{6}
$$
这些等式都先用紧支测试。取 (6) 的负号时，使用的是单腿的三次量纲。

对实 $f$ 如 (6)，置 $\zeta=\theta(f)\Omega$。将 (1) 用于点 $-x,-y$，配 $\psi=\zeta$，由 (5) 得
$$
       D(x,y):=\langle e^{-\pi D_{\rm g}}\zeta,V(x,y)\rangle+
                         \langle\zeta,V_{\rm r}(-x,-y)\rangle=0
                                      \qquad(0\prec x\prec y).
$$
两项正好满足 (3)，所以由 (4) 这在 $V_+^2$ 上成立。用 (6) 和反酉 $C$，
$$
   \langle\zeta,V_{\rm r}(-x,-y)\rangle
        =\langle V_{\rm r}(x,y),C\zeta\rangle,
                 \qquad C\zeta=\theta(f(-\,\cdot))\Omega .
$$
这给出支在过去锥内的外点与支在未来锥内的两内点之间的 (2)。平移锥顶及小片分割即可覆盖所述开集。先用实测试，最后按分布复线性扩张。

反之，(2) 同样给 $D=0$ 在 $V_+^2$。只在 $0\prec x\prec y$ 回用 (5)，可得 (1) 中的恒等式，对象是位于过去锥且严格有序的两点，外波 $\zeta$ 任取上述实窗。此类波的复张成在 $\mathcal L$ 中稠密，由正能量管的边界唯一性即可。整体平移两点并同时平移外波给任意所需支片。故 (1) 与 (2) 等价。

## 两点以外的限制

(4) 不可仅凭前缀和、后缀和的同类谱条件直接推广至三内点。取任一严格未来协向量 $p$，令
$$
           D(x_1,x_2,x_3)=\delta(p\cdot(x_1-x_2+x_3)+1).
$$
正频部分沿 $(p,-p,p)$，所有后缀和都在正闭锥。负频部分的前缀和都在负闭锥。此分布在 $0\prec x_1\prec x_2\prec x_3$ 上为零，在 $V_+^3$ 上非零。这个例子只检验谱锥推理，不满足或代替所需的真实场乘积假设。这里没有断言严格链生成整个整锥图。
