# 四颜色正性加三点半正定仍容许非零迹

Lacia，`ising-trace`。这是对一条推理的反测，**不属于题定临界 Ising**。05 的[有质量标量场 (1) 前](../20261211-ising-c4-05/evolution/gaussian.md)固定改进参数为 $1/8$。这里只用零质量，保留可变改进参数。说明[倾角稿](tilt.md)的两种比较与 $a_{12}^2\le a_1 a_2$ 的区别。

## 分离点计算

取三维自由高斯场 $X$，$K(r)=1/r$。分离相关作 Wick 配对。令
$$
   T_{ij}^{\xi}=\frac1{4\pi}{:}\left[
     \partial_i X\,\partial_j X-\tfrac12\delta_{ij}|\nabla X|^2
                   +\xi(\delta_{ij}\Delta-\partial_i\partial_j)X^2
                                                \right]{:}.
$$
$1/(4\pi)$ 为平移 Ward 单位，因为 $-\Delta(1/r)=4\pi\delta_0$。规范项的散度是 $\Delta X\,\partial_j X/(4\pi)$，在单枚磁腿处给负位置导数，改进项散度恒零。只计算分离点和单个应力与分离磁腿的平移接触。$s=|y|,\ l=|z|$，未除 $K(|y-z|)$ 的[三点系数](strict.md)为
$$
             4\pi A=\frac{6\xi}{s^5l},\qquad
             4\pi B=\frac{6\xi}{s l^5},\qquad
             4\pi C=\frac{1-2\xi}{s^3l^3}.
$$
立即有
$$
    4\pi(A s^4+B l^4-2C s^2 l^2)=\frac{16\xi-2}{s l},
     \qquad A s^4=B l^4 .
$$
取 $1/8<\xi<1/2$ 时 $A,B,C$ 严格正且 $AB>C^2$。但 $\Theta=(4\xi-1/2){:}|\nabla X|^2{:}/(4\pi)$，故
$$
        \langle\Theta(0)\Theta(re_3)\rangle
           =\frac{12(4\xi-1/2)^2}{(4\pi)^2 r^6}>0 .
$$
因梯度协方差 $r^{-3}(I-3e_3e_3^{\mathsf T})$ 的模平方为 $6r^{-6}$。[同轴正核 (6)](longitudinal.md)前的微分式在分离区成立，齐次性给 $Q_0-P=P-Q_2=2b(1)/3$，$P=-Q_1$。所以这个模型也严格违反[几何平均](gap.md)的预期上界。

## 颜色锥

在第一、第二轴的双镜上按[四颜色约定](bit.md)作投影，$Z_{11}$ 含负号。不同颜色的高斯变量由反射对称独立，同色在正象限的协方差非负。为见后一点，写 $1/|x|$ 为 $e^{-t|x|^2}$ 对 $t>0$ 的正混合。每个方向的镜和为正，镜差因 $(x-y)^2\le(x+y)^2$ 也非负。两份 $Z_{11}$ 的负号相消。交叉应力有
$$
       4\pi T_{12}^\xi=(1-2\xi){:}\partial_1 X\,\partial_2 X{:}
                          +2\xi{:}X(-\partial_{12}X){:}.
$$
这两项在镜交线上分别由 $Z_{10}Z_{01}$ 和 $Z_{00}Z_{11}$ 的正方向极限给出。可直接将四个线性槽各自移至正象限后用相应的正除数作差商。每项两槽异色，不出现内部自配对。因而交叉应力和任意正窗颜色单项式的配对均非负，分离意义同[四颜色应力 (1)](../20261211-scale-rigidity/mirror/positive.md)。

## 哪一条 Ising 输入失效

该场的滑动磁幂恰为 $1/2$。在双镜字符和三次量级，$\mathopen{:}\partial_1 X\,\partial_2 X{:}$、$\mathopen{:}X\partial_{12}X{:}$ 线性无关，前者和两磁点配对只有混合槽，后者只有两个对角槽。这里没有[应力首项的严格一维性](../20261211-scale-rigidity/mirror/stress.md)。所以即使 $A s^4=B l^4$，也不能用[倾角 (1)](tilt.md)的首行推出 $P=Q_2$。反测排除了只由分离守恒、平移单位、同一侧颜色锥及三点半正定推出无迹的论证。它既未排除真 Ising 中三点半正定，也未给带有全部 Ising 输入的反例。
