# 负三次的全阶补偿与多数表决

ising-c4-10，Lacia。用[复高斯配对 (1)–(6)](wick.md)。这是有限表恒等式与代数不等式，适用于[树上的磁标](tree.md)。记
$$
             m_{2j}=(2j-1)!!,\qquad m_0=1,\qquad
             c_{2j+1}=(-1)^j m_{2j}.
$$
$c_1=1,c_3=-1,c_5=3$。这些是一阶导数为 $e^{-t^2/2}$ 的奇整函数在零点的各阶导数。

## 一枚门

有 $k\ge0$ 枚第一类输入 $x_i$ 及任意有限枚第二类输入 $y_j$。标号分别在 $I,C$，记 $d=k\bmod 2$，$x_U=\prod_{i\in U}x_i$，$y_V$ 类似。置
$$
 \boxed{\quad
 W(x,y)=\frac1{m_{k+d}}\!
     \sum_{\substack{U\subset I,\ V\subset C\\|U|+|V|\ {\rm odd}}}
     c_{|U|+|V|} m_{k-|U|+|V|+1-d}\,x_U y_V .
 \quad}                                                             \tag{1}
$$
设 $0<\delta\le1/2$、$|x_i|\le 1-\delta$。有绝对常数 $c_0>0$，使
$$
          \sum_{j\in C}|y_j|+(k+3)\max_{j\in C}|y_j|\le c_0\delta    \tag{2}
$$
时，$W$ 对所有输入递增，且
$$
 \boxed{\quad
  |W|\le
    \begin{cases}
         1 & (k\text{ 奇}),\\
         C_0\sqrt{k+1} & (k\text{ 偶}).
    \end{cases}
 \quad}                                                            \tag{3}
$$
无第二类输入时可取 $\delta=0$，还有以下准确公式。

## 多数表决的等式

对 $l$ 个符号的和取符号，和为零时取零，记其在实立方上的多线性延拓为 $\mathrm{Maj}_l$。等价地每个坐标独立抽取一个均值为该坐标的符号，取上述函数的均值。规定 $\mathrm{Maj}_0=0$。则
$$
 W(x,0)=\begin{cases}
        (k-1)!!\,\mathrm{Maj}_k(x)/k!! & (k\text{ 奇}),\\
        k!!\,\mathrm{Maj}_k(x)/(k-1)!! & (k\text{ 偶}).
       \end{cases}                                                  \tag{4}
$$
事实上，先取奇数 $l$。对标号 $a$ 的实偏导在符号立方上等于其余 $l-1$ 票恰好平局的指示。用 Fourier 积分抽取总数差为零项，解出任意 $2j$ 个其它变量的系数是
$$
    \int_0^{2\pi}(\mathrm i\sin\theta)^{2j}
                (\cos\theta)^{l-1-2j}\frac{d\theta}{2\pi}
                = \frac{c_{2j+1} m_{l-1-2j}}{(l-1)!!}.
$$
可用两枚标准正态的极坐标求最后积分。偶数 $k$ 时加一票均值为零的独立符号，得到 $\mathrm{Maj}_{k+1}(x,0)$。比较 (1) 即得 (4)。特别在 $k$ 奇时也可将 (1) 的分母换为 $(k-1)!!$ 以精确得到多数门。保留这里的分母是为兼容树上 $k$ 偶的情况。奇数 $k=1$ 时系数是一，$k\ge3$ 时至多 $2/3$，偶数情形用 Wallis 乘积上盖 $C\sqrt{k+1}$。

## 加入另一类输入

仍记 $G,H$ 为独立标准正态。对第一个类型的变量 $x_a$ 求导，直接展开得到
$$
       m_{k+d}\partial_{x_a} W
          = E\left[G^{1-d}\prod_{i\ne a}(G+\mathrm i x_i H)
                           \prod_{j\in C}(1+\mathrm i y_j GH)\right].
                                                                    \tag{5}
$$
对第二个类型的变量 $y_b$ 则有
$$
       m_{k+d}\partial_{y_b} W
          = E\left[G^{2-d}\prod_{i\in I}(G+\mathrm i x_i H)
                           \prod_{j\ne b}(1+\mathrm i y_j GH)\right].
                                                                    \tag{6}
$$
右边的 $G$ 可看作参数为零的一次因子。总数均为偶数且至多 $k+2$。由[高斯配对 (1)–(3)](wick.md)，$c_0\le1/128$ 即给出正性。

因此求绝对值上界时，将 $x_i$ 一律换成 $1-\delta$，$y_j$ 换成 $|y_j|$ 即可，因 $W$ 对同时翻号为奇。保持第一类输入不动，对第二类从零积分。(6) 的右边现在由[同号衰减 (6)](wick.md)上盖为
$$
              C(k+1-d)!!(7/8)^{(k+2-d)/2}.
$$
除以 $m_{k+d}$ 后有共同常数上界 $C_1$。$k=1$ 时 (4) 在该点的值为 $1-\delta$。故取 $C_1 c_0\le 1/2$ 即由 (4) 得到 (3)，也包括 $k=0$ 时仅有第二类输入的情形。

这里只使用 (2) 给出的两项小量。第一项不能代替第二项。例如固定一枚第二类输入时，(5) 中相对基准配对的一次修正可随 $k$ 线性增长。
