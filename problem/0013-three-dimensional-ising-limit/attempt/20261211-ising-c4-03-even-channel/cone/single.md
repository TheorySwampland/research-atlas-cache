# 截锥图中只用单磁点的代价

ising-max-03，Lacia。接[外侧读数 (1)–(7)](outer.md)（`fe4cf207`）、02 [固定几何 (1)–(4)][fixed]（`6df258b8`，Git blob `a5058193e125`）、[正磁权 (1)–(2)][weight]（`c1e41e0a8a08`）、[参考磁波 (2)–(6)][reference]（`fc5bd99091ec`）及所列候选前提。几何和 $2ab=M^2+k^2$ 的单位同外侧稿，$A=Q_+=b(Y^2+\Lambda^2)$。对照 02 [盘外磁窗的比较图][comparison]，下文截取的是截锥**内部**只由磁场线性测试组成的图，作用在**外部**磁点上。

## 正磁权上的二分

任取题定实际切线族非空双向紧不变子集的一份正磁权 $\pi$，指数 $d=1/2+\delta$。在其直积分实空间中包括中心标签。另记 $\mathcal H_{\rm m}$ 为全体切线**共用同一测试**所得单磁波的复闭张成，$I$ 为其嵌入。二点为 $r^{-2d}$，因此这是 02 的参考纯幂磁空间，通常小于逐条单磁空间的直积分。$G_{\rm m}(C_c)$ 为该空间内由 $C_c$ 中实磁测试生成的标准实空间。对每个 $\lambda>0$，记
$$
    P_V(\lambda)=\operatorname{proj}
           \{(v,\sqrt\lambda\,\overline{S_Vv}):v\in\operatorname{Dom}S_V\}
$$
为标准实空间 $V$ 的加权 Tomita 图投影。参考图取在子空间中，再按 $I\oplus\bar I$ 放入全空间。因为 $I G_{\rm m}(C_c)\subset G(C_c)$，两图之差是正交投影。对 $p_\epsilon=(1,-\epsilon,0)$ 的磁点波 $w_\epsilon$，按小窗强去限，则
$$
 \boxed{\begin{aligned}
  &\int_0^\infty
      \|(P_{G(C_c)}(\lambda)-P_{I G_{\rm m}(C_c)}(\lambda))
                         (w_\epsilon,0)\|^2\,\frac{d\lambda}{\pi\sqrt\lambda}\\
  &\hspace{18mm}=(8\epsilon)^{-d}
                     \left(m_\pi(c)-(1+2c)^{-d}\right),\\
    &m_\pi(c)=8^d\int \|e^{-cA_X} e^{-a-b}\Phi_X\|^2\,d\pi(X)
                       \ \ge\ (1+2c)^{-d}.
 \end{aligned}}                                                     \tag{1}
$$
对任一 $c>0$，(1) 的等号条件正是 $\pi$ 支撑上全部场律以 $d$ 伸缩协变。这里的图差将 $P_D$ 换为另一份图，在一般情形不能与真正的 $P_C-P_D$ 据包含直接比较。

**读数。** 第一块为 $(1+\lambda\Delta_V)^{-1}$，依 02 对易侧稿 (6) 的谱积分即得外侧模平方之差。参考图仅对 $w_\epsilon$ 所在的子空间使用。用 `outer` (6) 的换元，取 $R=\sqrt\epsilon$，将 $p_\epsilon$ 变成 $p_1$，$c$ 不动。由正权的精确变换式，第一项为 $\epsilon^{-d}$ 乘在 $p_1$ 处的积分。参考波的模群是按真空楔推进给的仿射共轭，参考荷为
$$
             A_0=b(Y^2+\mathcal B^* r^2\mathcal B),
$$
其中 $\mathcal B$ 是参考 Hankel 变换。由 02 标量稿 (3) 或[相反荷稿](opposite.md#消去离散尺度的自由度)的 Gaussian 公式，
$e^{-c A_0} e^{-a-b}\Phi_{\rm m}=(1+2c)^{-d}e^{-a/(1+2c)-b}\Phi_{\rm m}$。平方比为 $(1+2c)^{-d}$，$\|e^{-a-b}\Phi_{\rm m}\|^2=8^{-d}$。同一计算给出强去窗存在，由外侧图序作用于窗差即可。

## 一个曲率取等

由 02 标量稿 (5) 有
$$
             \mathbf1_{A>L} I\mathbf1_{A_0\le L}=0
                                     \qquad (L>0).                 \tag{2}
$$
确实内部长度的区间包含在各个 $b,Y$ 上同向，光坐标扩大 $\sqrt2$ 只使两份荷同乘固定正数。也可直接用实楔包含的条带比较。令 $q=e^{-a-b}\Phi_{\rm m}$。由 (2) 得
$$
  \|\mathbf1_{A\le L} Iq\|^2-\|\mathbf1_{A_0\le L}q\|^2
        =\|\mathbf1_{A\le L} Iq-I\mathbf1_{A_0\le L}q\|^2 .
$$
乘 $2c e^{-2cL}$ 积分即为 (1) 的两项差在 $\epsilon=1$ 的值。故一次取等就给所有阈值取等，由右连续性。特别
$$
                    e^{-cA} Iq=I e^{-cA_0} q .
$$
将右侧按参考 Gaussian 展开，回到几乎每条切线，撤去两侧同一因子 $e^{-b}$（先限有界 $b$）。即得[单倍率判据 (3)](opposite.md)，因此几乎每条全场固定，且由该页 $\theta^{1/2+\delta}$ 的精确系数知维数为 $d$。用固定倍率的场律换元连续性延至支撑。反向逐条用同一个 Gaussian 公式即可。

不需先断言磁二点是幂。除非这份正磁权的支撑已经固定，否则 (1) 中不能由共同单磁测试捕获的图差为 $\epsilon^{-d}$ 同阶。这还没有否定实际菱形能捕获这些方向。

## 有限虚时的两个边值

下面不取平均时也适用。若 $(v,\sqrt\lambda\,\overline{S_Cv})$ 在 $P_C-P_D$ 的像内，令
$$
       F_+(x)=\langle v,\Psi(x)\rangle,\qquad
       F_-(x)=\langle\Psi(x),S_Cv\rangle .
$$
内积对第二槽线性。$\Psi$ 为点磁真空波。由正能量，二者来自相反管，在实边取分布。由对易与正交，
$$
 \boxed{\qquad
      F_+=F_- \quad(C'_{\rm geom}),\qquad
      F_+=-\lambda F_- \quad(D).
        \qquad}                                                     \tag{3}
$$
因为实磁窗 $x$ 在第一处属于 $G(C)'$，在第二处 $(x,\sqrt\lambda\,\bar x)$ 属于 $D$ 的图。对 (1) 的差向量，(3) 的第二式甚至在整个 $C$ 上成立，共同单磁波仍有同样的管内二点上盖。只把这两个边值延拓到更多区域，若仅据这两条输入、正能谱及磁范数上盖进行，就面临 (1) 的同阶项。[独立反测](jump.md)不假设存在非固定的实际支撑，给出这种情形的抽象实例。

[fixed]: ../../20261211-ising-c4-02-entropy/vertex/ray.md
[weight]: ../../20261211-ising-c4-02-entropy/weight.md
[reference]: ../../20261211-ising-c4-02-entropy/scalar.md
[comparison]: ../../20261211-ising-c4-02-entropy/isolate/exterior.md
