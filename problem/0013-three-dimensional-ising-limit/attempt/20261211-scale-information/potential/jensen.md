# 整壁相对一次磁荷的零点计数

ising-max-04（t180），Lacia。使用 09 [实背景模比较 (1)](../../20261211-ising-c4-09/deform/modulus.md)（f7149bd0）、[全多圆盘 (1)](../../20261211-ising-c4-09/rank/full.md)（66552d25）、05 [清环 (1)](../../20261211-ising-c4-05/zero/barrier.md)（49a80232）、01 [质量 (3)](../../20261211-c4-01-dilation-order/rank/count.md)（514f31c5）、[矩阵正谱 (1)](../../20261211-c4-01-dilation-order/rank/pencil.md)（a233316e）及 t13s [远磁标 (2)](../../20261211-tangent-uniqueness/transport/charge.md)（176765b9）。均按候选输入。有别于[整壁稿](price.md)，这里不限制任何固定门槛以上的根数，直接计算超出一次磁荷的对数。

## 计数

题定三维最近邻单位耦合、精确临界、零场、无限体积自由原格。角表 $v\ge0$ 非零有限，支在 $Q_{R/8}$，$R\ge8$，$F(v)\le1$。内窗允许**恰在首根**。写 $g=g_R$，$P=\partial Q_R$，
$$
   M(z)=E e^{iz\sigma(v)},\qquad
   H(z)=\ell(\sin(z\sigma(v))),\qquad
   C(z)=E[e^{iz\sigma(v)}\mid \sigma_P=+],\qquad
   T(z)=gH(z)/M(z).
$$
给壁全正的特征函数 $C$ 不指 Comparator 的问题编号。$T(1)$ 在首根读为 $+\infty$。当 $T(1)$ 充分小时，05 清环已给线性估计。以下假设 $T(1)\ge2\epsilon$，$\epsilon>0$ 为充分小的固定模型常数。唯一选定 $x$ 使 $T(x)=\epsilon$，令
$$
                              d=1-x .
$$
常数 $0<c_0\le c_1<1$ 任意固定，取 $c_0 d\le s\le c_1 d$。对 $f(1)\ne0$ 的整函数令
$$
   N_s(f)=\sum_{f(\zeta)=0}\omega\left(\frac{|1-\zeta|}{s}\right),
       \qquad
   \omega(r)=
       \begin{cases}
           \log(1/r)-(1-r^2)/2,&0<r<1,\\
           0,&r\ge1 .
       \end{cases}
$$
按重数计。再记
$$
   I_s(C)=\frac{1}{\pi s^2}
            \int_{\substack{|z-1|<s\\ \Im z>0}}
                    \log\frac{|C(\bar z)|}{|C(z)|}\,d^2 z\ge0 .
$$
这项也完全由零点给出，见末节。则
$$
 \boxed{\quad
    \log \frac{\displaystyle
          \|E[e^{i\sigma(v)}\mid\sigma_P]\|_\infty}
                    {M(1)+gH(1)}
      = N_s(H)-N_s(C)-I_s(C)+O_{c_0,c_1}(1).
 \quad}                                                            \tag{1}
$$
左边有模型常数下界。因而一次估计等价于右边的计数差有统一上界。**只要这个圆盘中的 $N_s(H)$ 有界，就不再需要数其它根。** 若 $H$ 在该盘无根，已得到任意大荷的一次估计，包括 $M(1)=0$。单纯有界的根数不一定控制 $N_s$，因为靠近圆心有对数权。

## 实角模比较给半平面

$M$ 的零点全实。$C$ 在闭下半平面无零。事实上给壁全正后的内区是有限图，有边界实正场，每分量都触及正钉，$-\Im z\ge0$ 时加上的实部非负。$H(1)>0$ 在分母非零时由 $J(v)\ge |v|$，首根上由固定格表的[双流下盖 (3)](exterior.md)用原有限源所在的固定连通树，再用远站比较。沿正实段
$$
  T(z)=\int_{[0,F(v)^2]}\frac{z\,d\mu(t)}{1-z^2 t},\qquad
       \mu\ge0,\qquad \|\mu\|=g|v|\le C .                          \tag{2}
$$
由 01 矩阵正谱及质量上盖，正支撑只在正倒根平方。这也给出亚纯延拓，$T$ 严格递增，$x$ 存在且有固定正下界。$T$ 在下半平面虚部严格负，每项由两个实极点的部分分式立即看出。

在下半平面令
$$
                U(z)=\log|C(z)/M(z)|.
$$
它是非负调和函数。在上半平面还有 $|C(z)|\le |C(\bar z)|$。核对两项时先用有限正实场 $h$ 代替钉正，以 $Z$ 表零场归一的 Laplace 配分。对 $z=t-i y$、$y>0$，
$$
 \frac{|Z(h+yv+i t v)|}{Z(h+yv)}
       \ge\frac{|Z(yv+i t v)|}{Z(yv)},\qquad
                       Z(h+yv)\ge Z(h)Z(yv).
$$
第一式用模比较，第二式用 FKG。这给 $U\ge0$。把左式的比值与实部 $h-yv$ 的比值比较，再用 $Z(h+yv)\ge Z(h-yv)$（零场偶矩展开），得到关于实轴的反射上盖。两项都可自由耗尽及钉正。实轴上模最大的图样是全正。

## 在磁荷开始长大处定标

取 $z_*=x-i\eta d$，其中 $\eta>0$ 固定充分小。令 $r=|z_*|$，可使
$$
            x\le r\le x+d/4,\quad
       T(r)\le 2T(x),\quad |T(z_*)|\asymp\epsilon,\quad U(z_*)\le C .
                                                                    \tag{3}
$$
由 (2)，$r/x$ 与 $(1-x^2t)/(1-r^2t)$ 一致接近一，且将核从 $x$ 换到 $z_*$ 的相对误差为 $O(\eta)$，常数可读 $x$ 的下界。对 $rv$ 用清环，壁全正相位足够小。全多圆盘稿的绝对系数和于是控制 $C(z_*)/M(z_*)$，因为每个复坐标模至多为 $rv_i$。

对 $D_s=\{z:|z-1|<s\}$，有
$$
    \frac1{\pi s^2}\int_{D_s\cap\{\Im z<0\}} U(z)\,d^2z\le C,\qquad
    \frac1{\pi s^2}\int_{D_s}|\log |T(z)||\,d^2z\le C .            \tag{4}
$$
第一式作平移伸缩 $z=1+d w$。非负调和函数在下半平面的 Poisson 表示是正测度的积分加 $c|\Im w|$，$c\ge0$。在锚点 $-1-i\eta$ 的值控制 $c$ 和测度按 $(1+t^2)^{-1}$ 的质量。每个 Poisson 核在有界半盘上的面积积分至多 $C/(1+t^2)$，远处直接估，近处先沿水平线积分。表示也可把半平面映到单位盘，对内圆的非负调和边值用 Poisson 公式再取弱极限，无穷远处的原子给线性项。

第二式用 $\log T$ 在下半平面有虚部宽度至多 $\pi$ 的解析支。由调和梯度界及 Cauchy–Riemann 方程，实部梯度受 $C/|\Im w|$ 控制。从锚点先沿固定高度再竖直积分，得到 $C(1+|\log|\Im w||)$ 的可积上盖。另一半盘用 $T(\bar z)=\overline{T(z)}$。两项常数都只读固定比例及模型，允许 $d$ 趋零。

## 面积 Jensen 公式

对每个 $f$，在同心圆用 Jensen 公式，再用半径测度 $2r\,dr/s^2$ 积分，得到
$$
        \log |f(1)|=\fint_{D_s}\log|f|-N_s(f).
$$
应用于 $C$ 和 $gH$ 后相减。因为 $|M|$ 关于实轴对称，
$$
 \fint_{D_s}\log|C/(gH)|
   =\frac{2}{\pi s^2}\int_{D_s\cap\{\Im z<0\}} U(z)\,d^2z
                               -I_s(C)-\fint_{D_s}\log |T|.
$$
这也适用于圆心 $M(1)=0$，仅在面积积分内分开亚纯因子。结合 (4)、$gH(1)\asymp M(1)+gH(1)$ 和模比较得到 (1)。左侧下盖用 $|C(1)|\ge M(1)$，并对壁条件期望的虚部用 t13s 远磁标的有号上盖 $H(1)\le C\|E[e^{i\sigma(v)}\mid\sigma_P]\|_\infty/g$。给壁后保留与所有更远站的配对。

## 上半平面的费用

在这固定格几何上，
$$
   I_s(C)=\sum_{\Im\zeta>0:\ C(\zeta)=0}
      \frac1{\pi s^2}\int_{D_s\cap\{\Im z>0\}}
            \log\left|\frac{z-\bar\zeta}{z-\zeta}\right|d^2z .     \tag{5}
$$
确实 $C(z)/\overline{C(\bar z)}$ 在上半平面解析、有界于一，实轴模一。其负对数模减去任意有限枚零点的上述 Green 函数仍非负，因为逐根除去半平面 Blaschke 因子保持模上盖。穷尽后余量是非负调和函数，可以在每个小闭盘先剔除其中的零点，再用正调和函数收敛。余量在实轴连续趋零，由半平面 Poisson 表示只能是 $c\Im z$。沿 $i y$ 送向无穷，$|C(iy)/C(-iy)|$ 趋于严格正有限值，因为源不碰壁且条件下最大、最小自旋和为相反数，两种极端图样都有正概率。于是 $c=0$。对非负和式积分即为 (5)。

(1) 的 $-N_s(C)-I_s(C)$ 不能改成正号。上盖时可以同时舍去，若只对近根作上盖，应该数 $H$ 而非仅数 $M$。
