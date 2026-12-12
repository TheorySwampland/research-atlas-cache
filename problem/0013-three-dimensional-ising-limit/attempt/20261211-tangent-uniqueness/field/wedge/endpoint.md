# 临界角同向磁荷的五次包络

在[六点稿 (1)](six.md)的原格与实际磁切线条件下，令 $Q$ 为远端磁荷。使用 09 端的[首根上盖](../../../20261211-ising-c4-09/radius.md)、[容量对偶 (1)](../../../20261211-scale-rigidity/capacity/dual.md)和本端的[切割式 (3)](../sector/cut.md)。下文只处理全部站**同向**旋转。混合相位一般还保留三阶项。

## 结论

对非负源 $f$ 写 $L(f)=\int f$，$E_5(f)$ 见[六点稿](six.md)。取 $\alpha=\pi/6$，
$$
 \begin{aligned}
   M(f)&=\frac{\Re Q(e^{\mathrm i\alpha} f)}{\cos\alpha},\qquad
   H(f)=Q(f)-DQ(f)[f],\\
   T(f)&=Q(f)+H(f)/2,\qquad H_5(f)=T(f)-DT(f)[f].
 \end{aligned}
$$
对原格有限支撑或连续有界紧支体窗，存在统一模型常数 $c,C>0$ 使
$$
 \boxed{\quad
 \sup_{0\le w\le f}\{L(w)-C E_5(w)\}
        \le M(f)\le T(f)
        \le\sup_{0\le w\le f}\{L(w)-c E_5(w)\}-c H_5(f).
       \quad}                                                       \tag{1}
$$
而且上盖的同一份 $w$ 满足 $L(w)\ge T(f)+c H_5(f)+c E_5(w)$。若两枚切线按任意正单位取 $K_X(r)\le\epsilon K_Y(r)$ 对每个 $r>0$ 成立，则
$$
            M_X(f)\ge M_Y(f)+c H_{5,Y}(f)
          \qquad(C\epsilon^2\le c).                                \tag{2}
$$
这是所有强度、所有形状共用的单位条件。换回磁源实部 $h$ 时两侧取 $f=h/\cos\alpha$ 再乘 $\cos\alpha$ 即可。比较对象均可改作复共轭。未证明 $\epsilon=1$ 或同单位比较。

## 射线核

按[正实部表示](../../../20261211-conformal-locality/choice/magnetic/odd.md)写
$$
      Q(t f)=\int\frac{t}{1+x t^2}\,d\rho_f(x),\qquad
      \rho_f([0,\infty))=L(f),\qquad \operatorname{supp}\rho_f
                           \subset[0,F(f)^2].
$$
$F(f)$ 为该窗的首个 Lee–Yang 零点倒数，见[首根与磁荷](../../../20261211-scale-rigidity/capacity/dual.md)。记 $D_5=L-T$。直接代入得
$$
 \begin{aligned}
 L(f)-M(f)&=\int\frac{x^2}{1+x+x^2}\,d\rho_f,\\
 D_5(f)&=\int\frac{x^2}{(1+x)^2}\,d\rho_f,\qquad
 H_5(f)=4\int\frac{x^2}{(1+x)^3}\,d\rho_f.
 \end{aligned}                                                       \tag{3}
$$
故 $T(\sqrt2 f)/\sqrt2\le M(f)\le T(f)$，第一步只用 $(x+1/2)^2\le1+x+x^2$。由[六点稿 (1)](six.md)，
$$
      \frac{c E_5(f)}{(1+F(f)^2)^2}\le D_5(f)\le C E_5(f).
                                                                    \tag{4}
$$
实际上中间量由 $\int x^2\,d\rho_f=[t^5]Q(tf)$ 给出双侧估计。由 FKG 及 GHS，$Q\le T\le3 Q/2$。非零非负窗的 $H_5$ 严格正，因为 (1) 所用六点下盖给 $\int x^2\,d\rho_f>0$。

## 去掉三次项后的 GHS

以下先在有限图上取 $Q$ 为任一站磁化或它们的非负线性组合，$L=DQ(0)$，其余符号照旧。对 $f,a,b\ge0$ 有
$$
             0\le DT(f)[a]\le L(a),\qquad
                         D^2T(f)[a,b]\le0.                         \tag{5}
$$
第一项的非负性由 $DT(f)[a]=DQ(f)[a]-D^2Q(f)[f,a]/2$。为得第二项，考察
$$
                 t\longmapsto-\frac{D^2 Q(t f)[a,b]}{t},
                 \qquad t>0.
$$
它非负且非增。确实对单站 $Q=m_o$ 及 $a=e_i,b=e_j$，由[删图式 (2)](../../../20261211-conformal-locality/choice/magnetic/delete.md)它等于
$$
      2G(o,i)\,E_D\left[
          e^{-2 A_{G,D}(tf)}
          \frac{m_j^G(t f)-m_j^D(t f)}{t}\right] .
$$
这里 $D$ 为双流删根后的余图，$A_{G,D}=\log Z_G-\log Z_D$。指数因子随 $t$ 非增，由 GKS。差商亦非负非增。先补回被删孤站，该站贡献 $\tanh(t f_j)/t$。再逐条补回键 $uv$，每条键的被积量是 $\partial_j E_{t f}[\sigma_u\sigma_v]/t$。按同一删图式的次式，它是正权下 $e^{-2A_{G',D'}(tf)}m_\ell^{D'}(tf)/t$ 的平均之和，$G'$ 为当前图。余图磁化除以 $t$ 非增，由 GHS。以上和与积分均保序。

在 $t=1$ 对非增函数取导数，得 $D^2 Q(f)[a,b]-D^3Q(f)[f,a,b]\le0$，即 $2D^2 T(f)[a,b]\le0$。第一项的上盖随之从原点得到。沿自由耗尽和远站极限传递 (5) 即可。这里未断言 $T$ 在任意有号方向上凹。

由 (5)，$T$ 逐项非减且次可加，$D_5$ 逐项非减且导数逐项至多 $L$。所以对任意 $0\le w\le f$，
$$
      M(f)\ge T(\sqrt2 w)/\sqrt2
                           \ge L(w)-C E_5(w),
$$
即 (1) 下盖。

## 为上盖选同一份权

在原格上令 $I$ 为 $f$ 的支撑，取 $B\subset I$ 最小化 $2Q(f_B)+L(f_{I\setminus B})$，$A=I\setminus B$。由[切割式 (3)](../sector/cut.md#一次集合最小化)的有限集论证，有 $0\le w\le f$ 满足
$$
           w_A=f_A,\quad L(w_B)=2Q(f_B),\quad
          L(w_S)\le2Q(f_S)\quad(S\subset I).
$$
所用集合函数是 $2Q(f_S)$，其单调性和次模性由 FKG 与 GHS。于是 $L(w_S)\le2 Q(+\infty\,\mathbf1_S)$，由[容量对偶原格版 (1)](../../../20261211-scale-rigidity/capacity/dual.md#原格版本与待证项)及[首根上盖 (2)](../../../20261211-ising-c4-09/radius.md)，$F(w)\le C$。后一步先用有限自由盒，二点上盖统一，再对固定窗用整函数收敛和零点连续性。

令 $U=D_5(f_A)+Q(f_B)$。由 (4)–(5) 和 $T\le3Q/2$，
$$
 \begin{aligned}
 T(f)&\le T(f_A)+T(f_B)
            \le L(w)-D_5(f_A)-Q(f_B)/2,\\
 E_5(w)&\le C D_5(w)
            \le C\big(D_5(f_A)+L(w_B)\big)\le C' U .
 \end{aligned}                                                       \tag{6}
$$
第二行将混合项全部交给 $D_5$ 的逐坐标导数上盖，无需把 $E_5$ 拆成互不相交的部分。另由 (3)，
$$
 \begin{aligned}
 \frac{15}{64} H_5(f)
       &\le 2T(f/2)-T(f)\\
       &\le 2 T(f_B/2)+L(f_A)-T(f_A)
           \le 3Q(f_B)+D_5(f_A) .
 \end{aligned}                                                       \tag{7}
$$
第一步用 $(1+x)^{-2}-(4+x)^{-2}\ge(15/16)(1+x)^{-3}$。合并 (6)–(7)，取 $c>0$ 充分小得到 (1) 上盖及所需可行权。

## 连续比较

沿切线列传递 (1)，下盖可给每个固定 $w$ 取格胞质量，上盖可行权取弱收敛子列。相应五次积分见[六点稿的传递](six.md#连续传递)。$Q$ 及实轴导数由[远端读数](../../transport/charge.md)传递，同向复源还可直接使用 (3) 或[配分模下盖 (4)](README.md)。场单位改变后 (1) 的常数不变，因为 $E_{5,dX}(w)=d^{-1}E_{5,X}(d w)$。

在 (1) 中取 $Y$ 的上盖可行权用于 $X$ 的下盖，由 $E_{5,X}(w)\le\epsilon^2 E_{5,Y}(w)$ 即得 (2)。本稿的输入只在题定模型及其实际切线上使用。有限图部分 (5) 与射线核公式则适用于任意有限零场铁磁图。
