# 磁荷下降量小时，同一高阶项里的位置按比例聚拢

Lacia，ising-max-09。候选。接[共同盒 (1)–(2)](pulse.md)、[同一谱段 (4)](spectrum.md)（978c0d7b）、[阶数极限 (1)–(4)](order.md)及 04 [无宿主两标 (1)](../../20261211-scale-information/contact/extend.md)（cd70f268）。只控制位置所占的比例，不计远处少数插槽的绝对数。

## 精确奇阶

在共同盒稿所保留的任一侧 $U$ 上取相同物理输入 $f=w|_P$，$s$ 为 $P$ 边长，$g$ 用该场二点根。记 $e=e_D$，$a=g_s/(t e)$。取正紧区间 $I\Subset(0,\infty)$。对每个奇数 $j$ 且 $tj\in I$，按阶数极限稿将放大的正对称系数测度记为 $\Lambda_j$，保留全部位置。其总量在正的固定区间内，见同一谱段 (1)、(4) 的证明。在一项中置 $\mu_j=j^{-1}\sum_{i=1}^j\delta_{x_i}$。对 $0<l\le s$，
$$
  \boxed{\qquad
       \int \mu_j^{\otimes2}\{|x-y|_\infty>l\}\,d\Lambda_j
             \le C_I\,\min\{1,(e\,g_l/g_s)^{1/4}\}.
         \qquad}                                                   \tag{1}
$$
即使 $l$ 和 $j$ 都随行变也成立。常数读共同盒的固定选择。若 $e\to0$，可取 $l/s\to0$ 且 $e g_l/g_s\to0$。在任一这种尺度上，按第 $j$ 阶系数抽一项后再均匀抽一位置，以它为心的半宽 $l$ 盒外的插槽比例依概率趋零。

## 用一次随机分色精确表示

取幅度 $\varphi\in[0,1]$，写 $\mu_j(\varphi)$ 为本项的均值。用阶数极限 (4) 及三阶 $u$ 导数上盖，二次前差的步长取 $(|tj-tj'|+t)^{1/3}$，则
$$
  \left|\int\mu_j(\varphi)^2 d\Lambda_j
          -\int\mu_{j'}(\varphi)^2d\Lambda_{j'}\right|
                     \lesssim_I (|tj-tj'|+t)^{1/3} .
$$
因为二阶导数恰为 $(tj)^2$ 乘相应积分，前差误差为步长一阶。对一次均值已有更高的 $1/2$ 次模。对边长 $l$ 的立方网独立均匀平移，给各胞独立抽零或一的等概颜色，取 $\varphi$ 为该颜色函数。那么
$$
           S_j=4\mathbb E\int\mu_j(\varphi)(1-\mu_j(\varphi))
                                                  \,d\Lambda_j
$$
正是抽两位置落在不同胞的平均质量，有上述同一连续模，并下盖 (1) 左端。给定两位置时，异胞概率 $p_l(x,y)$ 至多 $C\min(1,|x-y|_\infty/l)$。该随机化只用于解析计数。

## 全段平均

在稍大固定紧区间 $I'$ 上，由 $tj$ 双向有界、$a=g_s/(t e)$，对 $f'=e^{-t}f$ 有
$$
 \begin{aligned}
      t\sum_{tj\in I'} S_j
           &\lesssim_{I'}\frac{g_s t^2}{e}
               \iint p_l(x,y)\,J_{xy}(f')\,df'(x)df'(y)\\
           &\lesssim_{I'}\frac{g_s t^2}{e} g_l
                     \left(\int h_x(f')\,df'(x)\right)^2
            \lesssim_{I'} e\,g_l/g_s .
 \end{aligned}                                                     \tag{2}
$$
首行的同槽项为零，异槽按有序对求和恰给二阶导数，$1/j^2\lesssim t^2$。次行用 $J_{xy}\lesssim g_{|x-y|}h_x h_y$，$p_l g_{|x-y|}\lesssim g_l$ 由滑动上幂 $\beta<1$，再用共同响应 (1)–(2) 的同一剂量导数上盖。

设 $q=e g_l/g_s$，$q$ 小时以 $tj$ 为心取宽 $q^{3/4}$ 的区间，包含在 $I'$。由 $e\gtrsim\sqrt t$ 及 $g_l\gtrsim g_s$，该宽度远大于 $t$。用 (2) 除以宽度，对每个阶再付连续模，得 $S_j\lesssim_I q^{1/4}$。其余用总量，得到 (1)。

## 同一点上的正谱

令 $e\to0$，位置统一按盒宽 $s$ 换至单位盒。取阶数极限稿的未限制位置的 $\eta_*(r)$。则对每个 $0\le\varphi\le1$ 连续及 $r>0$，
$$
     \lim_n a P_{j(r)}(f\,e^{-t\varphi})
                          =\int e^{-r\varphi(x)}\,d\eta_*(r)(x).
                                                                    \tag{3}
$$
确实 (1) 加一致连续性给 $\mu_j$ 上 $\varphi$ 的方差在 $\Lambda_j$ 下均值趋零。因此在全项指数中按插槽均值代入，或对单个插槽的指数取平均，两者之差趋零。$tj(r)\to r$。允许任意有界非负连续 $\varphi$，常数读取其上界。

由 (3)，对任一 Borel 集 $E$，$r\mapsto\eta_*(r)(E)$ 完全单调。对闭集 $E$，取 $\varphi(x)=L\operatorname{dist}(x,E)$，先固定 $L$ 后送无穷大。每个 $L$ 下 (3) 的左侧亦为正谱的 Laplace 变换的极限，用阶数极限稿中 $z/t$ 次幂插值。因此右端给定 $L$ 完全单调。实变量有限差分符号在 $L\to\infty$ 后保持，由测度值解析性传到导数。再由 Radon 内正则性对每组有限差分的有限个测度同时逼近任意 Borel 集即可。

于是与只知解析性时不同，任一位置集合在一个 $r>0$ 上有正质量，即在全部 $r>0$ 上均有正质量。这个最后结论用物理位置的弱极限，不对逐行选择、随格任意震荡的标签断言完全单调。
