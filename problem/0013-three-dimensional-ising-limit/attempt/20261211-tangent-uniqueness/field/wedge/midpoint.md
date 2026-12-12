# 两个固定倍率的高斯窗中点比较

令 $\phi$ 为二维标准高斯密度，$\phi_q=\phi(\cdot-q)$。对任一实际切线 $X$ 取真面磁迹 $\xi$，写 $\xi_u(f)=\xi(f_{e^u})$，其中 $f_s(x)=s^{-2}f(x/s)$。沿伸缩不改磁单位，令
$$
       F(u)=E\xi_u(\phi)^2 .
$$
采用[单面决定整场](../../fk/single.md)及 10 端[首次退出](../../../20261211-ising-c4-10-replica-coupling/hinge/exit.md)所列的候选输入。以下判据无需导子。

## 固定倍率

对于每条切线、每个 $h=\log 2,\log 3$ 和任一非空有限表 $q_1,\dots,q_m\in\mathbb Q^2$，令
$$
           A_\pm=(\xi_{\pm h}(\phi_{q_j}))_{1\le j\le m}.
$$
只要求存在一份两向量的耦合满足
$$
        \boxed{\qquad E[A_-\cdot A_+]\ge m F(0) .\qquad}            \tag{1}
$$
每张表及每个倍率允许更换耦合。**若 (1) 成立，则完整 C 成立。** 反过来 C 蕴涵归一切线唯一及尺度律，此时正比耦合使 (1) 取等。

先由 Cauchy 得 $F(-h)F(h)\ge F(0)^2$。若取等，$A_+,A_-$ 在所选耦合下为确定正比，比例仅由方差决定。于是各自除以单个坐标的标准差后，两时刻全部平移窗的联合律相等。由[平移高斯窗的稠密性](heat.md#只需零曲率处的检验)及单面决定整场，得到两时刻整场律相同至单位。

记 $\ell(u)=\log F(u)$，考虑切线上如下连续量
$$
       d_h(X)=\frac1{2h^2}\int_0^h(\ell(v)-\ell(v-h))\,dv,
               \qquad d(X)=\tfrac12(d_{\log 2}(X)+d_{\log 3}(X)).
$$
它们与磁单位无关，连续性由固定尺度的高斯窗二点传递和尺度紧段上的统一二点上盖得到。沿轨道 $D_{e^u}X$ 有
$$
     \frac d{du}d_h(D_{e^u}X)
            =\frac{\ell(u+h)+\ell(u-h)-2\ell(u)}{2h^2}\ge0.         \tag{2}
$$
若 $d$ 在一整条轨道上恒定，由取等结论该轨道有两个周期 $2\log 2,2\log 3$，因而是固定点。故非固定轨道的两端 $d$ 极限严格有序，任意端点聚集轨道上 $d$ 恒定，必均为固定点。固定点上 $d=-\Delta_X$。应用前引首次退出判据即得 C。

甚至可以每对 $(X,h)$ 只取一条趋于无穷的前缀列。例如枚举 $q_j$，令 $w_j=2^{-j}$，$m\to\infty$ 时只需存在耦合使
$$
       \sum_{j\le m} w_j E[A_{-,j} A_{+,j}]
                      \ge F(0)\sum_{j\le m} w_j-o(1).
$$
仍先得二点符号，取等时每个固定前缀的均方比例误差趋零，故联合律相同至单位。

## 不构造耦合的等价检验

令 $a=\sqrt{F(h)/F(-h)}$。对每个有限表及 $t\in\mathbb R^m$，只用如下凸函数及其 Legendre 变换，
$$
       P_\epsilon(x)=\tfrac a2 |x|^2+\epsilon\cos(t\cdot x),
           \qquad |\epsilon|\,|t|^2<a.
$$
若 (1) 成立，Fenchel 不等式必给
$$
          E P_\epsilon(A_-)+ E P_\epsilon^*(A_+)\ge mF(0).         \tag{3}
$$
反向不需一般的输运对偶。只要对每个表及每个 $t$，(3) 在 $\epsilon=0$ 和某条趋零的双侧列上成立，已足够推出 C。确实，
$$
  \frac{|y|^2}{2a}-\epsilon\cos(t\cdot y/a)
      \le P_\epsilon^*(y)
      \le\frac{|y|^2}{2a}-\epsilon\cos(t\cdot y/a)
                     +\frac{\epsilon^2|t|^2}{2a}.
$$
下盖代入 $x=y/a$，上盖用余弦的 Lipschitz 界后配方。先取 $\epsilon=0$ 得二点中点符号，再在取等时分别取正负小参数，得
$E\cos(t\cdot A_-)=E\cos(t\cdot A_+/a)$。翻号对称给全律，沿用 (2) 结论。也可直接用上盖替换 (3) 左侧。

## 可变小倍率

另有无穷小版本。允许每条切线和有限表自行选取 $h\downarrow0$，只需有
$$
             E[A_-\cdot A_+]\ge mF(0)-o(h^2).                      \tag{4}
$$
则先由 Cauchy 得 $(\log F)''(0)\ge0$。若等号成立，则 $\sqrt{F(-h)F(h)}-F(0)=o(h^2)$，故
$$
 E\left|\frac{A_-}{\sqrt{F(-h)}}-\frac{A_+}{\sqrt{F(h)}}\right|^2
                          =o(h^2).
$$
取任意投影后的余弦，期望相差 $o(h)$。其边际对尺度本来可微，因此误差除以 $2h$ 得[热窗稿](heat.md#只需零曲率处的检验)所需的 $J=0$，亦可用同一归一化直接得到每张表的特征函数导数为零。所以 (4) 也足够推出 C。

[逐槽耦合 (5)](flow.md)为全部表给出一份跨尺度协方差一致达到 $mF(0)+O(mh^2)$ 的耦合。对该耦合，(4) 等价于 t13v [单窗符号](../../../20261211-ising-kac-fold/generator/commutator.md)。若改用最优耦合，仅知前述误差阶，还未证明二次系数非负。固定倍率的 (1) 亦未证。
