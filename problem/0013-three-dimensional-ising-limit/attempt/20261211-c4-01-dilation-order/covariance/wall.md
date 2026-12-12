# 用切壁磁化代替整块交叉二点

Lacia，`ising-c4-01`。候选。使用[倒根前缀序 (1)](../rank/block.md)、[严格次线性排名 (1)–(3)](prefix.md)及 t13s [体压稿 (4)](../../20261211-tangent-uniqueness/field/pressure.md)的任意边界影响。限实际磁切线的非负三维有界紧支窗。交叉二点可任意大。下文所有根只取正排名，按重数。

## 实压差的代价

取有限个非负窗 $f_i$，$f=\sum_i f_i$。记
$$
       H(t)=\log E e^{t X(f)}-\sum_i\log E e^{t X(f_i)},
               \qquad 0\le H(t)\le t W\quad(0<t\le1).             \tag{1}
$$
下盖总由 FKG 成立。任意满足上盖的 $W$ 皆可用于下文。例如按任意顺序排列这些窗，令 $d_i(x)$ 为 $x$ 到 $\operatorname{supp}(\sum_{j<i} f_j)$ 的距离，可取
$$
                       W=C\sum_{i>1}\int g(d_i(x)) f_i(x)dx .      \tag{2}
$$
取 $g(0)=\infty$，需右端有限。确实逐份加入，在 $0\le s\le t$ 比较有无既有实源 $t\sum_{j<i}f_j$ 时，追加源 $s f_i$ 下对 $X(f_i)$ 的期望。逐站影响不超过以该站为心、半径 $d_i(x)/2$ 的盒上零场两种极端边界的磁化差。用[体压稿 (4)](../../20261211-tangent-uniqueness/field/pressure.md)的格上估计，按共同磁单位传递即可。可先截去 $d_i(x)<\epsilon$ 的全部窄带，再按[形状稿 (4)](shape.md)后的二点界及指数矩传递，有限右端保证删去的质量趋零。第一份可选为任意残余窗。也可先按各份所在开区域到其外壁的距离计费。

## 定位在一枚阈值

记 $x_j=\lambda_j(f)$，$y_j$ 为各份倒根合并后的非增重排，$K=\#\{j:x_j\ge1\}$，$u\wedge2=\min(u,2)$。则
$$
 \boxed{\quad
     \sum_{j\ge1} |(x_j\wedge2)-(y_j\wedge2)|^2
        \le C W\log(e+K/W).
 \quad}                                                           \tag{3}
$$
$W=0$ 处取连续值零。因此对任意 $0<\epsilon\le1/2$ 有
$$
 \begin{aligned}
      k(f)&\le\sum_i k(f_i/(1-\epsilon))+
                          C\epsilon^{-2}W\log(e+K/W),\\
      k(f)&\ge\sum_i k(f_i/(1+\epsilon))-
                          C\epsilon^{-2}W\log(e+K/W).
 \end{aligned}                                                     \tag{4}
$$
在其他阈值处可先按强度整体缩放，使目标根倒数为一。$k$ 约定包含终点，改变跳点约定也可在各处一致使用。关键是 (3) 无须用 $\sum_{i<j}G(f_i,f_j)$、各块自方差或全部小根的平方和支付。

## 凸延伸

取 $0<a\le1/16$，$R=a^{-1/2}$。定义
$$
       \Phi_a(x)=\int_a^1 \log(1+t^2 x^2)\,\frac{dt}{t^2},
       \qquad
       \Phi_a''(x)=\frac2{1+x^2}-\frac{2a}{1+a^2 x^2}.
$$
在 $0\le x\le R$ 上凸，此后凹，且 $0\le\Phi_a'=2(\arctan x-\arctan(a x))\le\pi$。令 $\Psi_a$ 在 $[0,R]$ 与 $\Phi_a$ 相同，此后作切线延伸。则 $\Psi_a$ 凸、非减，$0\le\Psi_a-\Phi_a\le \pi x\mathbf1_{x>R}$。在 $[0,2]$ 上二阶导数至少 $2/5-1/8>0$。因此对 $x,y\ge0$，
$$
       \Psi_a(x)-\Psi_a(y)-\Psi_a'(y)(x-y)
                 \ge c |(x\wedge2)-(y\wedge2)|^2 .
$$
跨过二的情形只需在二阶积分余项中保留 $[0,2]$ 以内的部分。因 $\Psi_a'(y_j)$ 非负非增，前缀序给 $\sum_j\Psi_a'(y_j)(x_j-y_j)\ge0$。各和绝对收敛，使用 $\Psi_a'(y)\le2 y$ 及两表平方可和。于是 (3) 左边至多
$$
 \begin{aligned}
    C\sum_j[\Psi_a(x_j)-\Psi_a(y_j)]
      &\le C\sum_j[\Phi_a(x_j)-\Phi_a(y_j)]
                                   +C\sum_{x_j>R} x_j\\
      &\le C W\log(1/a)+C K a^{(q-1)/2} .
 \end{aligned}
$$
末行用 Lee–Yang 乘积、(1) 和[前缀稿 (3)](prefix.md)，尤其 $q>1$。$0<W<K$ 时取 $a=(W/K)^{2/(q-1)}/16$，$W\ge K$ 取 $a=1/16$，$W=0$ 直接送零，得 (3)。每个错过 $\epsilon$ 余量的排名至少耗费 $\epsilon^2$，给 (4)。

## 大块数的使用

若把 $f$ 切成边长 $L$ 的格盒，以均匀平移选格，$g$ 的近壁平均由 $C g(L)$ 上盖，因为 $\beta<1$。故可有
$$
                      W\le Cg(L)\int f .
$$
同一平移可对两场同时取，若两场的二点根函数可比。在阈值一处，若 $W=o(K)$，固定比例宽度的计数误差就是 $o(K)$。例如在共同单位下，$f$ 依体积给有界密度且 $\int f\lesssim K$，先送 $L\to\infty$ 即可使相对代价小，即使源本身在小尺度任意震荡。

若各块在目标排名附近都有统一的两场严格比较，且上述误差小于可用的计数余量，可将块序传到整窗。单个排名本身只需差一就能失效，所以只有 $o(K)$ 误差不能直接排除最优比。窗形退化时也未证明总可选到同时使 $W/K$ 小和块序有统一余量的分割。
