# 反演距离的一阶差与两条光坐标的混合参数

ising-02（t17d），Lacia。沿用[偏心磁点 (1)–(5)](cap.md)、[相切下盖 (1)–(8)](tangent.md)、[盘的真实一阶 (1)–(10)](derivative.md)、t16w [线段公式 (1)](../../20261211-conformal-locality/light/single.md)的三维最近邻、单位耦合、精确临界、零场、无限体积自由态、单条实际磁切线 $X$ 和增广网全部候选前提。所读 Git blob 为 abb81122、36e097d4、437c660e、a5fdb408。本页不假设模流的几何性。$K=K_X$ 为单位距归一磁二点，$P=P_X$ 为线段双原函数。

## 两条独立光坐标

固定 $W=\{u<0<v\}$ 内两点，坐标顺序为 $(u,v,y)=(t-x,t+x,y)$。写
$$
       p=(-d_1,e_1,y),\qquad q=(-d_2,e_2,z),
       \qquad d_i,e_i>0 ,
$$
并记
$$
 \begin{gathered}
   L=d_1+d_2,\quad T=e_1+e_2,\quad
   r^2=LT+(y-z)^2,\qquad w=d_1/L,\quad w'=e_1/T,\\
   A_+=d_1d_2 T+d_1z^2+d_2y^2,\qquad
   A_-=e_1e_2 L+e_1z^2+e_2y^2 .
 \end{gathered}
$$
定义 $\Gamma_A(p,q)$ 为 $\Delta_A^{1/4}$ 作用在两枚点波后的实内积，按小窗强极限。对两点均支于 $A$ 的情形，内积本来就是实数，因为中线向量被同一模共轭固定。则
$$
 \boxed{\begin{aligned}
   \Gamma_{W_c^+}(p,q)
       &=K(r)-c\frac{K'(r)}r A_+-2cL\,P(r,w)+O(c^2),\\
   \Gamma_{W_c^-}(p,q)
       &=K(r)-c\frac{K'(r)}r A_--2cT\,P(r,w')+O(c^2),\\
   \Gamma_{D_c}(p,q)
       &=K(r)-c\frac{K'(r)}r (A_++A_-)
                   -2c\big(LP(r,w)+TP(r,w')\big)+o(c).
 \end{aligned}}                                                     \tag{1}
$$
参数 $w,w'$ 在 $(0,1)$ 内可独立指定。原点沿切边改变时 $A_\pm$ 发生已知二次变化，两个 $P$ 项保持不变。

在零时 $e_i=d_i$，置
$$
          r_c^2=(d_1-d_2)^2+(y-z)^2
                 +4[d_1-c(d_1^2+y^2)][d_2-c(d_2^2+z^2)] .
$$
这是半径 $1/(2c)$、圆心 $(1/(2c),0)$ 的圆盘反演距离平方。于是
$$
        \boxed{\quad \Gamma_{D_c}(p,q)
                 =K(r_c)-4c L\,P(r,w)+o(c).\quad}                  \tag{2}
$$
尤其对 $d_1=rw,\ d_2=r(1-w),\ y=z=0$，
$$
      P_X(r,w)=\lim_{c\downarrow0}
             \frac{K_X(r-2c r^2 w(1-w))-\Gamma_{D_c}(p,q)}
                         {4c r} .                                  \tag{3}
$$
由 t16w [一阶调和矩选择](../../20261211-conformal-locality/escape/length/average.md)及其回归输入，只须对每枚实际切线使 $r=1$ 的 (3) 右边在 $0<w<1$ 的积分非正，即可推出完整 C。这里取**逐个 $w$ 的极限后积分**。没有将两点逼近切边时的非一致误差放进极限内。

## 计算

$W$ 的实推进移到 $i\pi/2$ 后，点波 $\eta_p$ 为 $(u,v,y)=(i d_1,i e_1,y)$ 的磁波，外部 $db\,dk/b$，内部的质量函数带因子
$$
          \exp\!\left(-e_1 b-d_1\frac{m^2+k^2}{4b}-iky\right).
$$
因此 $\langle\eta_p,\eta_q\rangle=K(r)$。由偏心点稿 (3) 的正指数反解，单侧读数为 $\langle\eta_p,e^{2cQ}\eta_q\rangle$，$Q=b(Y^2+\Lambda^2)$。在略大固定 $c_0$ 上有有限指数矩，故误差为 $O(c^2)$。

对 $\langle\eta_p,Q\eta_q\rangle$，先把内部 $\Lambda^2$ 交叉型换成磁质量导数型。余下相对于原内积的乘子为
$$
       b yz +d_1d_2\frac{m^2+k^2}{4b}
                                 +\frac{ik}2(d_1z-d_2 y).
$$
把三项依次对 $T,L,y-z$ 作微分，得到 $-K'(r)A_+/(2r)$。参考值减真实值则为
$$
  \int_0^\infty \sqrt{\frac{4\pi b}{L}}
                  e^{-r^2 b/L}D_X\!\left(\frac{d_1}{4b},
                                          \frac{d_2}{4b}\right) db
                     =L P_X(r,w) .
$$
这里 $D_X$ 是两热时差型，代入 $b=L l$ 即见。反向由时间反射，对换全部 $d_i,e_i$。最后用盘的真实一阶稿 (1) 对两点的和、差极化得到 (1)。零时 $r_c^2=r^2-2c(A_++A_-)+O(c^2)$，同横位置时 $r_c=r-2c d_1 d_2$ 对小 $c$ 精确成立。

## 模谱上的混合参数

另有一个不只给单个分数幂的一阶式。取固定复光滑紧支磁窗波 $\xi$，支在 $W$ 内。仍写 $\lambda>0,\ \omega=(\log\lambda)/(2\pi)$，$R_A(\lambda)=(1+\lambda\Delta_A)^{-1}$，$L_*=Y^2+\Lambda^2$，$x=\log b$。则在 $d\varpi=d\lambda/(\pi\lambda^{3/2})$ 下有
$$
 \boxed{\quad
     \frac{\langle\xi,(R_W(\lambda)-R_{D_c}(\lambda))\xi\rangle}{c}
           \longrightarrow
       \frac{1}{2\pi}\left(
                \|\sqrt{L_*}\widehat\xi(\omega+i/2)\|^2+
                \|\sqrt{L_*}\widehat{\mathsf T\xi}(\omega+i/2)\|^2
                                      \right)
                 \quad\text{于 }L^1(d\varpi).
        \quad}                                                     \tag{4}
$$
$\mathsf T$ 是时间反射。特别可乘任意统一有界的可测读数，也可对两份窗极化，反酉一项应交换极化的两槽。

事实上取相切下盖稿 (3) 的三个投影差，$v=(\xi,0)$。对实窗，由 (1) 所引的真实一阶等号和该稿 (8) 的积分版本，得到
$$
       \int\|(A_{0,c}-A_{+,c}-A_{-,c})v\|^2d\varpi=o(c).
$$
这是下盖稿 (3) 的非负平方余项。复窗由实虚相加立即成立，用到投影差在两槽复空间上复线性。该稿 (5)–(8) 的推导在复窗上仍成立，实性并未用于该处的卷积核、移线或时间反射。故对 $A_{\pm,c}$ 的平方积分各有 $O(c)$，两者内积的绝对值积分为 $o(c)$。现在按 Cauchy 将上式的平方余项代入 $\|A_{0,c}v\|^2$，得到 (4) 的一次范数收敛。对于无界乘子如 $\sqrt\lambda$，(4) 本身不提供尾端的一致可积性。
