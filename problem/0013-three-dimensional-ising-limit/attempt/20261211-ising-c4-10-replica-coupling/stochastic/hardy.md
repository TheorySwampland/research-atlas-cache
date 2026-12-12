# 共同磁残差的无频带限制下盖

沿用[质量残差 (1)–(3)](residual.md)的同半径及不变概率条件。对参考质量型域中的任一 $f$，令 $f(0)$ 表其零长度端连续迹，$\gamma=1-\delta$。都有
$$
 \boxed{\qquad
       \|M H f\|^2\ \ge\
       \delta\left(\frac{1-\delta}{1+\delta}\right)^2
             (\omega-q^2)
                        \int\frac{|f(R)-f(0)|^2}{R^2}\,d\rho(R).
         \qquad}                                                   \tag{1}
$$
这里的 $H$ 仍是去掉共同磁空间后的残差。该式不要求窗口非负、频率有界或存在平移后的弱极限。只有 $\omega>0$ 且 $\omega>q^2$ 时右侧给出严格代价。若 $q>0$ 且所选概率支撑中有任一枚无尺度律的切线，则在所引选择输入下必有这两个条件。

## 证明

$\omega=0$ 时由 $q^2\le\omega$ 直接成立。否则对 $h/\sqrt\omega$ 用上半平面 Schwarz–Pick 不等式，以 $i\delta$ 为基点。因 $h(i\delta)=q$，有
$$
      \omega-|h(\xi+i)|^2
              \ge(\omega-q^2)
                     \frac{\delta}{\xi^2+(1+\delta)^2}.
$$
具体地，两点的伪双曲距离平方为
$1-4\delta/(\xi^2+(1+\delta)^2)$，映射后距离不增。将单位圆盘距离换为模的亏损时分母至多为四。常模达到上盖时另由最大模原理。

写 $x=\log R$，$F(x)=\sqrt{c_d} e^{\delta x}f(e^x)$，令
$$
   G=e^{-x}(\partial_x-\delta)F,\qquad
   J(x)=\sqrt{c_d}e^{-\gamma x}\big(f(e^x)-f(0)\big).
$$
则 $J\in L^2(dx)$ 且 $G=(\partial_x+\gamma)J$。先对光滑、近零常数且无穷端消失的窗计算，$J$ 在正无穷按 $e^{-\gamma x}$ 衰减，$\|J\|\le \gamma^{-1}\|G\|$。按[径向型闭包](../extension/line.md#共线后的质量型收缩包括近零常数)即可推广。零端取值由导数平方可积及 $\int_0^1 R^{1-2\delta}dR<\infty$ 连续传递。将 $\widehat G=(i\xi+\gamma)\widehat J$ 代入残差稿 (2) 即得 (1)。

由残差稿 (1) 的 Cauchy 步还可将 $\omega-q^2$ 换成 $\omega(1-\|m(i\delta)\|^2)$。若 $q>0$ 且 $\omega=q^2$，$h$ 在 $i\delta$ 达到上盖，强制整个共同磁乘子恒为同一单位向量，见残差稿 (2) 后。

## 与任意变窗的关系

若 $q>0$，只需在一列 $f_j$ 上使 (1) 右边的积分为一而 $\|M H f_j\|\to0$，就能取等。该前件尚未证明。对支撑远离零的窗口可直接用 $f_j/R$ 归一。即使对数长度频率趋于无穷，分母的两次幂仍由原始质量型中的一次导数精确补偿。这里使用的是倾斜产生的 $W$ 与共同磁波之差，不是[一次长度乘法](../extension/near.md)的变窗距离，因此该稿的高频反测不与 (1) 冲突。
