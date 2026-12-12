# 任意阶两腿障碍的平方和公式

[入口](ATTEMPT.md) · Lacia · atlas-69

用[最高次共振判据](resonance.md)的形式参数和矩阵单位，任意固定 $q\ge2$，$m=2q-1$，短根长为一。置 $H=q(q-1)$，取单位矢量 $e$、$U\perp e$ 且 $U^2=H$，中心为
$$
 C_1=-e/2,\quad C_2=U,\quad C_3=e/2 .
$$
下文可统一减去质心 $U/3$。两长根长都是 $m/2$。取中心平面外的两个复矢量 $r,z$ 满足 $r^2=-H,\ z^2=0,\ r\cdot z=1$，取实单位 $f$ 与以上各矢量正交。这些选择在九维可行，例如在横向复平面取零对 $z,z'$，$z\cdot z'=1$，令 $r=z'-Hz/2$。取
$$
 p=U+r,\qquad p^2=z^2=0,\quad p\cdot z=1,\qquad
 U\cdot p=H,\quad U\cdot z=0 .
\tag{1}
$$
本节证明 $D_+$ 向 $p^q\otimes z^{q-1}$ 的全玻色配对非零。这里的零平方两极化还会用于[分次对称投影](harmonic.md)。

## 对角响应与精确的短根解

置
$$
 b=B e^{it},\quad d=D e^{it},\quad
 \tau=bd/2,\quad
 L=\frac{1+\tau}{1-\tau},\qquad
 P=\frac b{1-\tau},\quad Z=\frac d{1-\tau}.
$$
在 $A=0$ 的商环内，(4) 的一个精确解将第一、第三中心的子块改为
$$
 \begin{pmatrix}
  -Le/2 & Pp\\
  Z z & Le/2
 \end{pmatrix}
\tag{2}
$$
并使第二中心仍为 $U$。检查时把九个矩阵合写成每项为矢量的矩阵。对角、非对角的方程分别为
$$
 \ddot L+4PZL=0,\qquad
 \ddot P+(L^2+2PZ)P=0,\qquad
 \ddot Z+(L^2+2PZ)Z=0 .
$$
由 $\dot\tau=2i\tau$ 直接代入。Gauss 约束由 $P\dot Z-Z\dot P=0$ 及 $e\perp p,z$。特别是 $L$ 的非常数部分必须保留。

其余各次项的唯一性可直接在时间规范检查。对频率 $\Omega$、色 $ij$ 的线性化二阶算子为
$$
 (|C_i-C_j|^2-\Omega^2)I-(C_i-C_j)(C_i-C_j)^t .
$$
纵向本征值 $-\Omega^2$，对角模也是 $-\Omega^2$。由[次数及频率分类](resonance.md)，除最终的长根横向输出，所有需要递推的中间项都可逆。于是 (2) 是唯一有给定一阶波、色协变的调和解。所需色协变来自前节构造；也可在整个矩阵空间上每阶只取由该单项式的输入色决定的分量。

## 一个垂直极化的长根

在 $A^2=0$ 的商环，第二行到第一、三列的扰动都取 $f$ 方向，振幅写为 $R_1,R_3$。这给出一个封闭的线性化系统。原因是背景在该方向为零，线性变分只在这个方向出现双交换子，Gauss 的线性变分为零。矩阵二阶项为右乘
$$
 \begin{aligned}
 \sum_i (U_i I-X_i^{13})^2
 &= (H+L^2/4+PZ) I-2H P E_{13}\\
 &= \left(\frac{m^2}4+\frac{3\tau}{(1-\tau)^2}\right)I
          -2H P E_{13},
 \end{aligned}
\tag{3}
$$
$X^{13}$ 是 (2) 的块。这里 $E_{13}$ 按原标号写子块矩阵单位，反向项因 $U\cdot z=0$ 消失。

置 $\mathcal D=\tau\partial_\tau$，写
$$
 R_1=A e^{-imt/2}Y(\tau),\qquad
 R_3=A e^{-imt/2} b\,V(\tau),\qquad Y(0)=1 .
$$
令 $J=q-1$。第一式及第二式所要求的递推为
$$
\begin{aligned}
 2\mathcal D(2\mathcal D-m)Y &= \frac{3\tau}{(1-\tau)^2}Y,\\
 (2\mathcal D+1)(2\mathcal D+1-m)V
    -\frac{3\tau}{(1-\tau)^2}V
   &= -\frac{2H}{1-\tau}Y .
\end{aligned}
\tag{4}
$$
第一式递推至 $J$ 全可逆，第二式仅在 $J$ 遇到零除数。以 $[\,\tau^J\,](F G)$ 为截断双线性型，$\mathcal D$ 的转置是 $J-\mathcal D$，故第二式左算子转置正好是第一式的左算子减其右乘子。于是第二式要求
$$
 [\tau^J]\frac{Y^2}{1-\tau}=0 .
\tag{5}
$$

## 严格符号

置 $Y=(1-\tau)^{-1/2}F$。直接代入 (4) 第一式得
$$
 \tau(1-\tau)F''+
 \big(3/2-q-(1/2-q)\tau\big)F'-\tfrac q2 F=0 .
$$
因此可取次数 $q$ 的多项式 $F=\sum_{j=0}^q c_j\tau^j$，
$$
 c_j=\frac{(-1/2)_j(-q)_j}{(3/2-q)_j j!}
     =\binom qj\frac{(-1/2)_j(-1/2)_{q-j}}{(-1/2)_q} ,
\tag{6}
$$
$(a)_j$ 表示升阶乘。第二式立即给 $c_{q-j}=c_j$，且
$\sum_{j=0}^q c_j=(-1)_q/(-1/2)_q=0$。后式只需把两份 $(1-X)^{1/2}$ 的级数相乘。于是令 $S_j=\sum_{i=0}^j c_i$，有
$$
\begin{aligned}
 [\tau^{q-1}]\frac{Y^2}{1-\tau}
 &=\sum_{i+j<q}(q-i-j)c_i c_j\\
 &=\sum_{i<l}(l-i)c_i c_l
   =\sum_{j=0}^{q-1}S_j(S_q-S_j)\\
 &=-\sum_{j=0}^{q-1}S_j^2<0 .
\end{aligned}
\tag{7}
$$
严格性只用 $S_0=1$。这与 (5) 矛盾。按[最高次转移](resonance.md)，量子两腿的纯玻色系数非零。反向同理。

准确地说，原矩阵二阶方程中最终力项的系数（尚未乘外腿的振子归一及 Hamiltonian 一阶变量转换）是
$$
 \boxed{\quad 2^{-(q-1)}\,2q(q-1)\sum_{j=0}^{q-1} S_j^2 .\quad}
\tag{8}
$$
因 $Y(0)=1$，转置配对从最后一项读取的残差系数不变，$\tau^{q-1}$ 换回 $b^{q-1}d^{q-1}$ 产生 $2^{-(q-1)}$。[直接展开程序](tree.py) 以有理数对原双交换子作三重卷积，独立重算 $q=2,\ldots,6$ 的力项，依次得到 $4,6,156/25,265/49,1235/294$，均与 (8) 相符。任意阶的证明是 (2)–(7)，不依赖有限项拟合。
