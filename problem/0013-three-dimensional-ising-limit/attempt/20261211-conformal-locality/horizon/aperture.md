# 各法向的真面正性与变宽横窗

Lacia。取题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任意实际磁切线，容许随列改变或作共同直积分。用 05 [真面法向式 (3)][limit]、[势的型界 (1)][potential]和 08 [实时间应力][stress]及它们的候选前提。下文只在任意一个固定普通时间能量带 $E\le B$ 的两槽间估算，所有常数可依赖 $B$。不要求静止自旋、纵位置或横位置的紧性。

## 缩放

用 $x=ud+vn+ye$，$d\cdot n=1$，$d^2=n^2=0$，$e^2=-1$，$e$ 与两根光向正交。写
$$
 \eta=D/N,\qquad U=D^2/N,\qquad
 \omega=N^{-1/2}+\eta,\qquad 1\le D\le N .
$$
这里 $D$ 是横窗宽度。设 $X=rd+\xi n+ze$，
$S_\eta d=\eta d,\ S_\eta n=\eta^{-1}n,\ S_\eta e=e$，则 $x=D S_\eta X$ 的三个坐标为 $(Ur,N\xi,Dz)$。以如下归一读取实时间应力
$$
     t_{ij}(X)=D^2\eta\, T_{S_\eta i,S_\eta j}(D S_\eta X),
                   \qquad i,j\in\{d,n,e\}.
$$
特别 $t_{nn}=ND\,T_{vv}(Ur,N\xi,Dz)$。对任意 Schwartz 测试 $F$，存在固定 $\gamma>0$，使带间算子范数满足
$$
 \boxed{\begin{aligned}
       \|t_{nn}(F)\| &\le C_F ,\\
       \|(\partial_r t_{nn})(F)\|
           +\sum_{(i,j)\ne(n,n)}\|t_{ij}(F)\|
                         &\le C_F\,\omega^\gamma ,\\
       t_{nn}(F)&\ge-C_F\,\omega^\gamma I \qquad (F\ge0).
 \end{aligned}}                                                       \tag{1}
$$
常数由有限个 Schwartz 半范数控制。在固定紧支上只要有限阶光滑上盖，平移整个测试不改变上盖。$U$ 可趋零、有限或无穷。特别沿 $\omega\to0$ 的列，只有纵向分量可能保留，而且在新法向 $r$ 上为常数。

## 法向的统一估计

先取一枚共同带中单位向量的对角元。在新坐标选未来类时方向
$$
     q=n+\sigma d+p e,\qquad
     m=\sqrt{2\sigma-p^2}\ge1,\qquad
     h=q\cdot X=r+\sigma\xi-pz .
$$
以下 $C$ 或多项式上盖与原向量无关。考察非负紧支测试 $f$。每张 $h$ 常数面在物理坐标的单位法向为 $S_\eta q/m$，面测度记 $dA$。$dX=dh\,dA/(m D^2)$，故 $t(q,q)(f)$ 是逐面法向应力配物理窗的 $dh$ 积分乘 $\eta m$。用 05 真面法向式，将应力换为非负的梯度型。逐面梯度型乘 $\eta m$ 后的总质量为
$$
  \eta\langle P\cdot S_\eta q\rangle
      =\langle b+\eta^2\sigma a-\eta p k\rangle
      \le C_B(1+\eta^2\sigma+\eta |p|) ,
                                                                    \tag{2}
$$
其中 $P=an+bd+ke$。平移面并换法向不改能带上的此式，所用的是法向能量的期望。

若 $f$ 在某个边长 $H\ge1$ 的方块内，至二阶导数及值至多 $H$，且 $\sigma+|p|\le H$，则真面物理窗的二阶导数一次、二次范数分别至多 $C H^C$、$C H^C/D$。确实在 $X$ 坐标选由法向 $q/m$ 决定的正交惯性标架，其所有系数由 $H$ 的固定多项式控制，$m\ge1$。从该标架到物理标架的面长度再乘 $D$。按势的型界取
$$
                     \delta=D/\sqrt N .
$$
面上法向能量期望由 (2) 至多 $CH^C/\eta$。故势项乘 $\eta m$ 后的绝对值至多
$$
       CH^C\left(\frac{\eta}{\delta}+\frac{\delta}{D}
                          +\frac{\sqrt{\eta\delta}}D\right)
                       \le C'H^{C'}N^{-1/2}.
$$
最后一项实际为 $N^{-3/4}$。$h$ 所跨长度仍由固定多项式控制。得到
$$
 \boxed{\quad
  -C H^C\omega
       \le t(q,q)(f)
       \le C_B\|f\|_\infty\,|\operatorname{span}_h f|+C H^C\omega .
       \quad}                                                       \tag{3}
$$
$|\operatorname{span}_h f|$ 是支撑在 $h$ 轴上最小覆盖区间的长度。特别上式不随平移改变。误差中 $H$ 的指数是固定有限数，因仅用了线性换元、至二阶导数、面积和上述有限次乘法。在 (3) 没有要求某一法向的完整应力密度非负。

## 逐个分量

令 $K$ 为固定单位邻域中的光滑非负核，至三阶导数及值至多一。记 $s_{ij}=K*t_{ij}$，对同一单位向量读取。用有限个固定类时 $q$，由 (3) 得全部 $s_{ij}$ 的绝对值有共同常数上盖。确实 $q=(1,\sigma,p)$ 所定的二次式在 $(\sigma,p)$ 的开集上的值确定全部六个系数。下文的微分估计用同一结论对导核。任一这样的带符号导核可写为两份固定大小的非负核之差，取固定稍大支撑的光滑包络即可。

取 $L\ge2$，以下只用 $|\sigma|+|p|\le 4L^{80}$、边长至多 $10 L^{12}$ 的方块以及这些方块内与固定核的卷积。由 (3) 可令
$$
       L=\omega^{-\varepsilon}
$$
且 $\varepsilon>0$ 充分小，使 (3) 的全部误差不超过 $C_B L^{-100}$。只需讨论 $\omega$ 充分小时。用 $\sigma=L^{80}$、$p=0$，由 $|s(q,q)|\le C_B(1+\sigma+|p|)$ 得 $|s_{dd}|\le C_B L^{-80}$。再用 $p=\pm L^{40}$ 的两式之差，得 $|s_{de}|\le C_B L^{-40}$。从应力守恒，导核上的相同估计给
$$
    \partial_r s_{dn}=\partial_z s_{de}-\partial_\xi s_{dd}
                              =O_B(L^{-40}).                       \tag{4}
$$
现取 $R=L^{12}$，$\sigma=R^2,\ p=0$。在任意固定 $(\xi,z)$ 对长 $2R$ 的 $r$ 段积分。核与该段的卷积上确界一致有界，在 $h$ 上所跨长度至多 $C(R+\sigma)$。由 (3)，
$$
     \left|\int_{-R}^{R} s(q,q)(r_0+r,\xi,z)\,dr\right|
                                   \le C_B (R+\sigma).
$$
扣去 $s_{nn}$ 与 $\sigma^2s_{dd}$ 后除以 $4R\sigma$，得 $s_{dn}$ 的平均绝对值上盖，即其区间平均的模至多 $C_B L^{-12}$。用 (4) 将平均换为中点，故
$$
       |s_{dn}|\le C_B L^{-12}.                                     \tag{5}
$$

## 横应力不能滞留

在 (3) 取 $\sigma=L^8,\ p=\pm L^4$，将两式平均。由 (5) 得 $s_{ee}\ge-C_B L^{-8}$。对任意固定 $\xi$ 再在 $|r-r_0|\le2L^3,\ |z-z_0|\le L$ 的矩形上积分，两式平均的上盖为 $C_B(L^3+\sigma+|p|L)$。这是按矩形面积测度与 $K$ 卷积，其上确界共同有界。除以 $p^2$ 后其余分量的费用由前述点界乘面积即得。于是加一个充分大的固定 $C_0=C_0(B)$，有
$$
  W=s_{ee}+C_0 L^{-8}\ge L^{-8},\qquad
                 \int_{\rm 矩形} W\,dr\,dz\le C_B .                  \tag{6}
$$
由 (3) 的下盖，取 $p=\pm W^{-1/2}$、$\sigma=1+p^2$。二次式中 $s_{nn}$ 与 $p^2s_{ee}$ 的模均有共同上盖，其余已估分量亦然，故
$$
                    |s_{ne}|\le C_B\sqrt W .                        \tag{7}
$$

取 $0\le\chi\le1$ 光滑，$[-1,1]$ 上为一，支在 $[-2,2]$。设
$$
      F(z)=\int \chi((r-r_0)/L^3) W(r,\xi,z)\,dr .
$$
由 $\partial_z s_{ee}=\partial_r s_{ne}+\partial_\xi s_{de}$，在 $r$ 分部一次，得到
$$
 \int_{|z-z_0|\le L}|F'(z)|\,dz
     \le C L^{-3}\int_{\rm 矩形}|s_{ne}|\,dr\,dz
                      +C_B L^{4-40}\le C'_B/L.
$$
末步用 (6)–(7) 和 Cauchy。另一方面 $F$ 在该段的平均由 (6) 至多 $C_B/L$，故 $F(z_0)\le C'_B/L$。$W$ 的 $r$ 一阶导数有固定上盖，来自最初的固定法向估计。由非负性及 $|r-r_0|\le1$ 上积分上盖，得 $W(r_0,\xi,z_0)\le C_B L^{-1/2}$。于是
$$
              |s_{ee}|\le C_B L^{-1/2},\qquad
              |s_{ne}|\le C_B L^{-1/4}.                             \tag{8}
$$

再对一次导核使用 (5)、(8)，由 $\partial_r s_{nn}=\partial_z s_{ne}-\partial_\xi s_{dn}$ 得 $O_B(L^{-1/4})$。对 $\sigma=1,p=0$ 使用 (3) 下盖给 $s_{nn}\ge-C_B L^{-12}$。这里导核的正负拆分至多再用一次导数，起始核取有界至四阶即可。任意固定紧支光滑测试经平移、反射和线性组合适用，非负窗保留下盖。对 Schwartz 窗取非负的单位方片分割并用有限个带权半范数求和。极化给出 (1)，例如可取 $\gamma=\varepsilon/4$。

**边界。** 这是缩放后的光滑时空测试。对 $U$ 发散的列，没有把 $r$ 坐标的点值当作光滑测试。与原轴整光线荷的比较在[逐级扩窗](sweep.md)中另作。

[limit]: ../../20261211-ising-c4-05/boost/limit.md
[potential]: ../../20261211-ising-c4-05/boost/potential.md
[stress]: ../../20261211-ising-c4-08-even-spectrum/operator.md
