# 缺陷自身的局部能量和解析估计

Lacia，ising-max-02。接[单磁二阶方程 (1)–(6)](jet.md)（Git blob 9cc0e3f154b8）的单枚实际切线及其候选前提。以下控制常数不随余量大小而变。在接入回归前不用伸缩不变性。

## 一阶图

令 $\|u\|_1^2=\|u\|^2+\|Mu\|^2$，$I$ 为正轴内紧的非退化闭区间，$I'\Subset I^\circ$。使用前稿的标量 $E\ge0$ 与向量 $W$，取
$$
          \mathcal A_I=\left(\int_I E(z)\,dz\right)^{1/2},\qquad
          z_*\in I,\quad c=\delta(z_*),\quad g(z)=G_{\delta(z)}(z).
$$
对任意整数 $k\ge0$ 有
$$
 \boxed{\begin{aligned}
 \sup_{z\in I'}\big(
      &\|G_c^{(k)}(z)\|_1+\|\Lambda G_c^{(k)}(z)\|_1
          +\|g^{(k)}(z)\|_1+\|\Lambda g^{(k)}(z)\|_1\\
      &+\|W^{(k)}(z)\|+|(\delta-c)^{(k)}(z)|+|e^{(k)}(z)|\big)
                           \le C^{k+1} k!\,\mathcal A_I ,\\
 \sup_{z\in I'} |E^{(k)}(z)| &\le C^{k+1}k!\,\mathcal A_I^2 .
 \end{aligned}}                                                     \tag{1}
$$
导数均为普通 $z$ 导数，$C$ 只依赖区间和共同候选界。在长度作用后仍保留质量一阶图。特别余量非常小时，向量及其导数只按同一个局部二次平均支付。

## 固定参数的算子估计

先固定任意 $0\le c\le3$，写 $b=2-c$，$F_k=\partial_z^k G_c$，$F_{-1}=0$。按二阶方程对 $z$ 微分，得
$$
 \begin{aligned}
    4z L F_k''+4[(b+k)L+(k+4)z]F_k'
          +4(k+2)(k+b+1)F_k
          +(LQ-2QL)F_k=kQ F_{k-1}.                               \tag{2}
 \end{aligned}
$$
$L=H+z,\ Q=\Lambda^2$。特别右端只涉及少一次导数的长度平方。取实窗 $\chi$ 支在 $I^\circ$，测试 $\chi^2 F_k$，积分取实部。由 (3) 的径向型公式，
$$
        \Re\langle F_k,(LQ-2QL)F_k\rangle
          =-\|L^{1/2}\Lambda F_k\|^2+\|F_k\|^2 .
$$
此处先截长度再去窗。前稿给每个固定导数和所需的长度幂的一阶图，特别 $Q\chi_R(\Lambda)F_k$ 在该图中收敛；奇次幂亦用同样热分片和 (3)，$r$ 直接在闭半轴光滑延伸。右端的交叉项只用 $\langle\Lambda F_k,\Lambda F_{k-1}\rangle$。

第一项分部给 $-4\int z\chi^2\|L^{1/2}F_k'\|^2$ 及导到 $zL$、$\chi^2$ 的项。$z\in I$ 时 $L$ 的图与所选图共同等价。由两次 Cauchy 留主项固定半份，得
$$
 \boxed{\quad
   \int\chi^2(\|F_{k+1}\|_1^2+\|\Lambda F_k\|_1^2)
       \le C_I\int\left[
         (|\chi'|^2+(k+1)^2\chi^2)\|F_k\|_1^2
                        + k^2\chi^2\|\Lambda F_{k-1}\|^2\right].
        \quad}                                                     \tag{3}
$$
这里 $\langle\cdot,\cdot\rangle$ 在需要时为一阶图与对偶的配对。

将 $I$ 到 $I'$ 分成 $n+3$ 级嵌套区间，各级间距至少 $c_I/(n+3)$，常数也依赖 $I'$。在 (3) 用导数上盖 $C(n+3)$ 的窗，依次取 $k=0,\ldots,n+1$。每次一阶图的二次积分开根增加至多因子 $C(n+3)$，上一步同时给所需的长度项。最后用一维一次 Sobolev 估计得
$$
 \sup_{I'}(\|F_n\|_1+\|\Lambda F_n\|_1)
          \le C^{n+1} n!\left(\int_I \|G_c\|_1^2\,dz\right)^{1/2}.
                                                                    \tag{4}
$$
固定多出的 $(n+3)$ 的幂并入 $C^{n+1}$。这一步只对指数参数求导，没有假设角向联络保留质量图。

## 变动的磁谱斜率

用[质量范数稿 (1)](../front/variance.md)，记 $\xi=L^{-1/2}U,\ T=L^{1/2}Y/4$。此处 $T$ 是向量。精确有
$$
  \partial\delta=3(E-e-2\partial A)
         =3\Re\langle W+\xi-2T,W\rangle/N_3,\qquad
              \partial=z\,d/dz .                                   \tag{5}
$$
在 $I$ 上 $\xi,T,W$ 一致有界，$N_3$ 一致离零。故 $c=\delta(z_*)$ 时
$\sup_I|\delta-c|\le C_I\mathcal A_I$。由
$$
       G_c=g+4(\delta-c)U_2,\qquad
       W=L^{1/2}G_c/4-(\delta-c)\xi
$$
得到 $\int_I\|G_c\|_1^2\le C_I\mathcal A_I^2$。故 (4) 给 (1) 最初两项，可用稍大的内区间。

补足任意阶时，先记录 $\xi,T,W,N_3^{\pm1},\delta,U_2,\Lambda U_2$ 均有固定复邻域内的一致解析上盖，各向量按 (1) 所用范数，有 $L^{1/2}$ 者用普通范数。这来自前稿热积分的一阶图，$L^{1/2}$ 在复邻域为从图到普通空间的全纯有界族，$N_3$ 实轴离零可用一阶上盖保持。内积按实轴上的实双线性式复化，例如用反射变量 $\bar z$ 进入共轭槽。由 (4)，$L^{1/2}G_c/4$ 在稍小固定复邻域内模至多 $C\mathcal A_I$。将 (5) 右槽 $W$ 换成上一式，其余向量视为已知的有界全纯系数，得到 $\delta-c$ 的一阶标量方程，强迫项模至多 $C\mathcal A_I$。沿短竖线积分并用实轴上盖得同一复邻域内 $|\delta-c|\le C\mathcal A_I$。于是 $g,\Lambda g,W$ 分别按所需范数有相同上盖，$e=-\Re\langle\xi,W\rangle/N_3$ 同理，而 $E$ 用两次 $W$。用 Cauchy 即得 (1)。

## 定量的零点替代

例如对所有实际切线有
$$
        E(1)+|\partial E(1)|+|\partial^2 E(1)|
            \le C\int_{1/2}^2 E(z)\,\frac{dz}{z}.                  \tag{6}
$$
另一方面，若某个序列的右侧趋零，则在内紧带上 $E$ 及全部固定阶导数一致趋零。按 06 [磁远尾 (2)][far]、02 [有界位置窗 (1)][operator]和 t16w [原函数稿的长度传递][pair]，$E_X(z)$ 关于 $X$ 连续。具体 $Y=Q U$ 在此只须用于 $\|\Lambda U\|^2$，后者可由截断 $y^2$ 的有界读数逼近，远横位置二阶尾一致。$z$ 的连续性及各阶导数用上述一致解析界与实轴收敛。从而取极限切线后用[单磁二阶方程 (6)](jet.md#只用长度的一次型)，该极限全律必固定。在任意不含固定点的紧集，$\int_{1/2}^2 E(z)dz/z$ 有统一正下盖。尚无全实际切线上的零值。

[far]: ../../20261211-c4-06-exterior-response/recovery/far.md
[operator]: ../infinite/operator.md
[pair]: ../../20261211-conformal-locality/horizon/pair.md#一个有界的原函数
