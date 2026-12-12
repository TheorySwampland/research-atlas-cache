# 真实 Laplace 磁波的二阶位置矩

本端 ising-c4-07，Lacia。采用 05 [单侧磁波 (1)](../../20261211-ising-c4-05/energy/half.md)、[纵向加强 (2)](../../20261211-ising-c4-05/energy/radial.md)、[单磁粗界 (3)](../../20261211-ising-c4-05/energy/packet.md)、[正则因子](../../20261211-ising-c4-05/energy/holomorphic.md)和 t16w [磁波图连续性](../../20261211-conformal-locality/light/scalar.md)及其候选前提。对共同的正实 Laplace 演化，在一个复变量中同时旋转两个时间。只要求磁波在一根零坐标上可以分侧，旋转后留一枚正则因子。

## 结论

固定一条实际切线。沿用[推进坐标](channel.md)的 $a,b,k,U_\epsilon$，$2ab=m^2+k^2$ 于磁质量 $m$ 上。$x$ 为真面上的纵向坐标，$y$ 为横向坐标，$D$ 为物理梯度。记
$$
    Q^{x}_\epsilon[\psi]=\sqrt2\epsilon\|x D U_\epsilon^*\psi\|^2,
    \qquad Q^{y}_\epsilon[\psi]=\sqrt2\epsilon\|y D U_\epsilon^*\psi\|^2,
            \qquad \mathcal Q=b(-\partial_k^2+\Lambda^2).
$$
内积第二槽线性。$d$ 为 05 正则因子，即在两半面各有全纯迅降延拓，在非负实轴附近一致，直至各自实边界有光滑迅降界。取 $h\in C_c^\infty((0,\infty)\times\mathbb R)$，$s(b,k)$ 在支撑邻域光滑且取正实值。允许用零时间 $s\equiv 0$。设
$$
      \psi[h,d,s](b,k,m)
                   =h(b,k)d(m^2)\exp(-s(b,k)a) .
$$
则任意两枚这样的磁波满足
$$
 \boxed{\quad
      Q_\epsilon^x(\psi_1,\psi_2)\longrightarrow0,\qquad
      Q_\epsilon^y(\psi_1,\psi_2)\longrightarrow\mathcal Q(\psi_1,\psi_2).
       \quad}                                                       \tag{1}
$$
例如取 $s(b,k)=2b t$，$h(b,k)=h_1(b,k)e^{t k^2}$ 得真实的
$h_1(b,k)d(m^2)e^{-t m^2}$，$t>0$。可在两端各自乘 $a,b,k$ 的任意固定多项式，或对固定正 $t$ 作有限次微分。位置平方的统一上盖只用所列函数的有限半范数，$h$ 保持固定的紧支撑，$s$ 保持非负且各固定导数有共同上盖。上盖可在实际切线间一致取，极限逐切线。

## 同时旋转两份时间

取 $\Re z\ge0$，令 $\psi_i(z)=\psi[h_i,d_i,zs_i]$，在正能量壳上定义。对 $\ell=x,y$ 考虑
$$
      F_\epsilon^\ell(z)=Q_\epsilon^\ell(\psi_1(\bar z),\psi_2(z)).
$$
每个固定 $\epsilon>0$ 时，全纯于开右半面、连续到闭半面，且
$$
             |F_\epsilon^\ell(z)|\le C\epsilon^{-2}(1+|z|)^N .
                                                                    \tag{2}
$$
确实在 $a,b,k$ 频率变量上取 $h_i(b,k)d_i(2ab-k^2)e^{-z s_i a}$ 的光滑延拓。为控制 $a<0$，乘一枚在 $a\ge0$ 为一、在 $a\le-(1+\Re z)^{-1}$ 为零的光滑窗。$a$ 的实边值用 $d_i$ 的任一半面版本。因 $b$ 在正紧段，固定阶 Schwartz 半范数只多付 $(1+|z|)$ 的有限次幂，故 (2) 由 05 粗界得出。全纯性在开半面每个紧段统一固定截断位置即可，物理谱上的表达不依赖延拓。

令 $z=i\tau$，$\tau>0$。第二槽先用 $d_2$ 在下半面的边值。因 $e^{-i\tau s_2 a}$ 在下半面模至多一，对 $a$ 的逆变换支在 $u\le0$，其中 $u$ 是与光动量 $a$ 对偶的坐标。$s_2$ 依赖 $b,k$ 不改这个支撑。第一槽用上半面的边值和 $e^{i\tau s_1 a}$，故支在 $u\ge0$。实边界的所有所需 Schwartz 半范数至多 $C(1+|\tau|)^N$，无需加入上节的负频开关。$\tau<0$ 时交换两侧，$\tau=0$ 按任一次序。于是 05 单侧式及纵向加强给出
$$
 \boxed{\quad
      |F_\epsilon^\ell(i\tau)|\le C(1+|\tau|)^N,\qquad
      F_\epsilon^\ell(i\tau)\longrightarrow
          \mathbf1_{\ell=y}\mathcal Q(\psi_1(-i\tau),\psi_2(i\tau)).
       \quad}                                                       \tag{3}
$$
指数可取与 (2) 中较大者相同。这里的两槽按相反的相位作了配对，未给出单一非零相位的真面平方上盖。

固定 $z_0$ 于开右半面，$\epsilon$ 固定。以 $(1+z)^{N+2}$ 除去增长，在右半圆边界用 Cauchy 公式，(2) 足以使大半圆项消失。故有
$$
      F_\epsilon^\ell(z_0)=
       \frac{(1+z_0)^{N+2}}{2\pi}
           \int_{\mathbb R}
             \frac{F_\epsilon^\ell(i\tau)}
                  {(1+i\tau)^{N+2}(z_0-i\tau)}\,d\tau .
$$
(3) 给可积支配。把 $\mathcal Q$ 代替 $Q_\epsilon^\ell$ 所得的函数也满足不含 $\epsilon^{-2}$ 的 (2)，因为外部 $k$ 微分与内部长度都只付有限 Schwartz 半范数。对它作相同的 Cauchy 公式即识别极限，取 $z_0=1$ 得 (1)。参数导数的结论也可用 (3) 直接重新配对，不把 $z$ 导数当成单槽导数。

## 不指定单个热时间时

以下另给一项不需 $d$ 的结论。取任意 $H\in C_c^\infty((0,\infty)^2\times\mathbb R)$，其变量为 $s,b,k$。定义
$$
         \Psi_H(b,k,m)=\int_0^\infty H(s,b,k)e^{-s a}\,ds .
$$
对任意两枚 $\Psi_H$，(1) 成立，且可与上一节的波混合。因而把 $a$ 换成 $m^2$，同时把 $s,b,k$ 的紧支光滑系数作相应修改，也有同样结论。

仍对共同 $z$ 作旋转。对 $z\ne0$，引入代换
$\Psi_H(z)=\int H(s,b,k)e^{-z s a}ds$。在物理壳沿 $s$ 分部给任意阶 $(1+|z|a)^{-1}$ 衰减。为延至 $a<0$ 可乘在 $a\le-(1+|z|)^{-1}$ 为零的开关。因此 (2) 换成 $C\epsilon^{-2}(1+|z|+|z|^{-1})^N$。在 $z=i\tau\ne0$ 的实频率轴上不乘开关即可直接取 Schwartz 测试，逆变换的 $u$ 支撑是 $-\tau\operatorname{supp}_s H$ 的子集。故 (3) 也改为相同的有限幂。用 $z^{N+1}/(1+z)^{2N+3}$ 乘函数后作 Cauchy 公式，零附近另去掉小半圆，其代价按此上盖趋零。其余证明不变。因此固定的平滑时间平均在真面二阶图可直接使用。

## 不能从相同估计直接去掉的量

(1) 在 $d=1$ 且未作时间平均时尚未由此证明。一个需防止的误用是在 $a$ 上以 $(a+q)^{-n}$ 作 Bromwich 反演，$q=c+iT$、$c>0$ 固定，再将两槽的参数同时转到虚轴。比如 $z=i\tau$、$\tau>0$，物理实半轴上 $a+\bar q z$ 在 $T>0$ 有 $a+T\tau$ 的实部。但半空间估计要控制整根 $a\in\mathbb R$ 的 Schwartz 半范数，在 $a=-T\tau$ 处分母只有 $c\tau$。因此不能据正半轴额外省 $T^{-n}$。这一限制不影响 (1)、(3) 和平滑时间平均。
