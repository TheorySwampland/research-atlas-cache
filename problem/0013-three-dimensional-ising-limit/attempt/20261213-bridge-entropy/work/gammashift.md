# 迹的平均质量谱与任意多个偏移的共同预算

## 1　适用范围与结论

本页在[反射残差稿 (1)–(5)](masscontrast.md)的假设上工作，使用[热混合稿 (7)](drift.md)的真实正矩阵质量谱。由[曲面制备 (4)](bentpatch.md)，若原格热正交商满足[不可见稿 (1)](invisible.md)而 C 失败，则相应非固定极值集自动有这些性质。**原格商上界仍未证。** 以下也是纸面候选。

在该紧集上取连续伸缩不变概率，以横线记平均。固定物理单位，$t=\log r$，取热方向使 $f>0$。写
$$
 \begin{gathered}
 V=b-f^2/K=C r^{-6},\qquad c=f/K,\qquad w=f^2/(KV),\\
 z=-(\log c)',\quad u=wz/2,\quad p=-(\log(rK))',\quad a=2zu,\\
 d=\bar u=3-\bar z=(1+\bar p)/2,\qquad H=\overline{b/V}=1+\bar w .
 \end{gathered}
$$
$C>0$ 可以依轨道，平均总取无量纲量。$1<d<2$ 由热滑动幂。$H$ 是迹相对扣热残差的平均强度，**与最大最小之比不同**。结论为
$$
 \begin{array}{c|cccc}
 d\text{ 的上界}&2&1.8&1.5&1.2\\\hline
 H\text{ 的严格下界}&6.93&8.07&11.62&19.84
 \end{array}                                                       \tag{1}
$$
第 3 节的主不等式可同时投入任意多个、两个方向的偏移，保留不同偏移间的交叉项。第 4 节只用三个测试得到 (1)，不需要假定给定热指数或对数周期。

## 2　一个随尺度移动的正交对

在热混合稿 (7) 的矩阵测度里用 $e_\Theta,e_\epsilon$ 记两行，配对含权 $e^{-x}$，$x=rm$。为简便把 $1/(rV)$ 放入内积，记为 $[\ ,\ ]_t$。在这个内积中设
$$
 Y=e_\Theta,\qquad F=e_\Theta-c e_\epsilon,\qquad
 D=F'=z(Y-F).
$$
于是
$$
 [F,F]=[F,Y]=1,\quad [F,D]=0,\quad [D,D]=a,\quad
 [Y,Y]=1+w,\quad [D,Y]=2u .                                       \tag{2}
$$
由反射残差稿 (3)、(5)，
$$
 z'=z(z+u-3),\qquad D'=(u-3)D,\qquad
     \bar a\le\bar p=2d-1 .                                      \tag{3}
$$

**平均谱。** 对任意定义于正半轴的非负 Borel 函数 $P$，
$$
              \overline{[Y,P(x)Y]}=H\int P\,d\gamma_5,\qquad
            d\gamma_5(x)=x^4e^{-x}dx/24.                          \tag{4}
$$
确实对 $P=e^{-(q-1)x}$，$q>0$，左边是
$q^{-5}\overline{1+w(t+\log q)}=q^{-5}H$。再用 Laplace 唯一性。平均谱只涉及归一后的迹。可测性由正轴上可数个 Laplace 值唯一确定有限加权测度得到，或先对 $e^{-x}$ 的多项式再作单调类扩张。

## 3　联合偏移

记 $P_s(x)=\exp(-(e^s-1)x)$，允许 $s>-\log 2$。在每条轨道上写
$$
 U_t(s)=\exp\left(-\int_0^s u(t+v)\,dv\right),\qquad
 J_t(s)=\int_0^s e^{-3v}\frac{U_t(s)}{U_t(v)}\,dv.
$$
则两行读数为
$$
 \begin{aligned}
 A_s&=[F,P_sY]=e^{-5s}-2e^{-2s}u(t+s)J_t(s),\\
 B_s&=[D,P_sY]=2e^{-2s}u(t+s) U_t(s).
 \end{aligned}                                                     \tag{5}
$$
证明可先把配对传至 $t+s$，支付 $e^{-5s}$。由 (3)，$D(t)=e^{3s}U_t(s)D(t+s)$，再积分 $F'=D$ 得 $F(t)=F(t+s)-e^{3s}J_t(s)D(t+s)$。两式代入 (2) 即得。特别 $B_s$ 处处严格正，虽然未假设混合质量谱本身为正。

对任意有限个 $s_i>-\log 2$ 有矩阵序
$$
 \boxed{\qquad
 H\big((e^{s_i}+e^{s_j}-1)^{-5}\big)_{ij}
   \ \succeq\ 
  \left(\overline{A_{s_i}A_{s_j}+ B_{s_i}B_{s_j}/a}\right)_{ij}.
 \qquad}                                                          \tag{6}
$$
这是在每个起始点把各 $P_{s_i}Y$ 投影到 $F,D$ 再平均，由 (4) 读取左边。尤其两偏移差也必须支付对应差值的平方。内积核和右边都无待定的混合测度。

更一般，对 $P\in L^2(\gamma_5)$ 记 $A_P=[F,PY]$、$B_P=[D,PY]$，由 (4) 在几乎处处有定义，得到
$$
 H\int P^2\,d\gamma_5
 \ge\overline{A_P^2+B_P^2/a}
 \ge (\overline{A_P})^2+(\overline{B_P})^2/\bar a .               \tag{7}
$$
后一式只为给出简单常数才采用。$P_s$ 的有限线性组合在这里稠密，因已包含 $e^{-x}$ 的全部非负整数幂。

还有一条单侧约束。取 $2\le k<5/2$，则
$$
 \overline{B_{x^{-k}}}\ge
                  2d\,\Gamma(d+2-k)/\Gamma(d+2).
$$
用 $x^{-k}$ 的 Gamma 积分表示，换元 $v=e^s-1$ 后，左边是
$$
 \frac2{\Gamma(k)}\int_0^\infty
      (e^s-1)^{k-1}e^{-s}(-\partial_s\overline{U_t(s)})\,ds.
$$
可先在有限正区间积分，再由 (7) 传 $L^2(\gamma_5)$ 极限，且 (5) 给被积项非负。$\overline{U_t(s)}$ 从一降到零，由 $u$ 一致正下盖及 Jensen 有 $\overline{U_t(s)}\ge e^{-ds}$。该积分的权函数单调递增，故下界为换入 $e^{-ds}$ 所得的 Beta 积分。

## 4　三维测试与常数

取 $N=3/x+3/x^2$。热混合稿 (5) 正是 $[F,(1+N)Y]=0$，因为乘 $N$ 等价于加上该稿 $\mathcal L-I$ 的尾积分。又 $\mathcal L b-b$ 除以 $V$ 等于 $6/z-1$，由反射残差稿 (3) 前的 $6V=3zc\,r^{-3}\int_r^\infty s^2 f(s)ds$ 即得。故
$$
 [F,NY]=-1,\qquad [D,NY]=6 .
$$
令 $L=\overline{((\log z)')^2}$。联合读数为
$$
 \begin{array}{c|ccc}
 P & 1 & x-5 & N-1\\\hline
 \overline{A_P}&1& 2d&-2\\
 \overline{B_P}&2d& 2L-\bar a&6-2d
 \end{array}
 \qquad
 G=\begin{pmatrix}
  1&0&0\\0&5&-5/4\\0&-5/4&7/8
 \end{pmatrix}.                                                   \tag{8}
$$
$G$ 是 $\gamma_5$ 的 Gram 矩阵。中间一列由 $[F,Y]'=0$、$[D,Y]'=2u'$ 计算，内积本身的求导乘 $5-x$。于是 $[F,(x-5)Y]=2u$，$[D,(x-5)Y]=2u(u-3)-2u'$。因 $\overline{z(z+u-3)}=0$ 和 $\overline{z+u-3}=0$，有 $\overline{u(u-3)}=L-\bar a/2$。

在 (7) 取 $P=\lambda+j(x-5)+N-1$。只要 $j\ge0$ 且 $2\lambda d-j(2d-1)+6-2d>0$，即有
$$
 H\ge\frac{
  (\lambda+2jd-2)^2+
  (2\lambda d-j(2d-1)+6-2d+2jL)^2/(2d-1)}
  {\lambda^2+5j^2-5j/2+7/8}.                                    \tag{9}
$$
依次取 $(\lambda,j)=(1.1,0),(0.634,0.02),(0.41,0.12),(0.28,0.18)$，舍去 $L$，代入 (1) 相应上界即得所列严格数值。确实各行第一项括号为负且非减，第二项的正括号除以 $\sqrt{2d-1}$ 后递减，直接求导即可。保留 (8) 中的 $L$ 可对热倾斜的变化速度收费。

这些下界还允许 $H$ 很大。比如当 $z$ 很小，$w$ 可按 $1/z$ 的量级增大。未能证明当 (6) 对所有偏移共同成立时会与热滑动幂矛盾，也未由三维测试推出 C。
