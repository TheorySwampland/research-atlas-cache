# 在共同首根单位下，磁荷可一致逼近任意连续读数

条件推导。使用 t13s 的[首根单纯性][simple]、[磁荷传递][mag]，以及 t13v 的[远端展开][remote]、[法向恢复][normal]。按各稿的条件使用实际磁切线，允许场乘正常数。本页采用一枚特制 Schwartz 窗来换单位，**不要求原固定方差探针等于此窗**。

取 [t13v 的窗 (4)][normal] 记为 $v>0$。对方差一的切线 $X$，记 $F_X(v)$ 为 $t\mapsto E e^{it X(v)}$ 首个正零点的倒数。令 $Y=X/F_X(v)$，则 $F_Y(v)=1$。写 $\mathcal Y$ 为这些场的律，依旧以弱拓扑理解。由于首根单纯、整函数局部一致收敛和实际切线族紧，$F_X(v)$ 连续且有统一正上下界。反向用原固定探针标准差还原，故这次更换单位是紧空间间的同胚。$Q_Y(h)=\mathcal L_Y(e^{Y(h)})/E e^{Y(h)}$，$\mathcal L_Y(Y(h))=\int h$。

**定理。** 给定 $j\in\mathbb N$、$\epsilon>0$，由下列函数生成的实线性空间在 $C(\mathcal Y,\mathbb R)$ 中一致稠密，
$$
       Y\longmapsto Q_Y(h)-\int h,\qquad
          h\in C_c^\infty(\mathbb R^3,\mathbb R),\
          h\ge0,\quad\|h\|_{C^j}<\epsilon .                        \tag{1}
$$
进一步，对每个连续实函数 $B$ 和 $\delta>0$，可用**一枚**实光滑紧支有号源 $h$ 实现
$$
  \int h=0,\qquad \|h\|_{C^j}<\epsilon,\qquad
                   \sup_{Y\in\mathcal Y}|Q_Y(h)-B(Y)|<\delta .     \tag{2}
$$
可同时要求 $h$ 立方对称。没有 (2) 中的场依赖乘子。与[三次式稿](cubic.md)不同，结论 (2) 在特制首根单位下使用；在原单位上以同一固定源读取磁荷时，(2) 没有直接给出一致逼近。

## 共同极点的主部

记 $V$ 为 (1) 的一致闭线性张成。实窗 $u$ 和 $s$ 为零附近复数时，记
$$
 M_Y(u)=E e^{iY(u)},\qquad H_Y(u)=\mathcal L_Y(\sin Y(u)),\qquad
 J_Y(u)=H_Y(u)/M_Y(u).
$$
使用共同有界的有限维 Schwartz 窗族时，前两项是整函数，复紧集上的界对所有 $Y$ 一致；$H_Y$ 对非紧支窗的定义及截断见[远端展开 (1)][remote]前后。具体用逐壳磁泛函范数至多按固定幂增长，Schwartz 尾的指数权差由 Wick 和二阶半范数比任意负幂小。因此固定阶导数也可用紧支窗一致逼近。

在零附近，考虑
$$
                  J_Y(u)-\int u=\frac{Q_Y(iu)-i\int u}{i}.
$$
对 $u$ 的所有 Taylor 系数作为 $Y$ 的实函数均在 $V$ 中。先对紧支非负方向上的对角系数用任意小正步长的有限差分，因为只有奇数阶，复旋转只带实符号。再用极化、紧支有号光滑窗分解成两枚非负窗之差，最后用前段的截断收敛。

故对任意固定 $m\ge0$、实紧支光滑方向 $w_1,\dots,w_m$ 及 $0<t<1$，有
$$
           Y\longmapsto D^m\big(J_Y-\textstyle\int\big)(t v)
                                      [w_1,\ldots,w_m]\in V .
$$
这可将 $C(\mathcal Y)$ 取商 $V$ 后作实解析延拓。每个紧子区间上分母一致有正下界，故商空间中的函数确实解析。

令 $d_Y=DM_Y(v)[v]<0$，$\rho_Y=-H_Y(v)/d_Y>0$，$N_Y(w)=DM_Y(v)[w]/d_Y=DF_Y(v)[w]$。这里 $\rho_Y$ 的严格正性来自[远端系数 (2)][remote]，这些量都连续。对上式乘 $(1-t)^{m+1}$ 令 $t\uparrow1$，最高阶极点来自每次求导都作用在逆分母上，
$$
  \lim_{t\uparrow1}(1-t)^{m+1}
      D^m\big(J_Y-\textstyle\int\big)(tv)[w_1,\ldots,w_m]
                   =m!\,\rho_Y\prod_{i=1}^m N_Y(w_i).             \tag{3}
$$
收敛一致，因为 $d_Y$ 一致远离零，所有固定阶 Taylor 误差一致。$m=0$ 给空积。按[法向恢复][normal]，$N_Y$ 在紧支方向上的取值分开 $\mathcal Y$ 中的点，因法向射影类已足够且 $F_Y(v)=1$ 固定单位。实 Stone–Weierstrass 定理应用于这些坐标生成的含一代数。乘以严格正连续函数 $\rho_Y$ 仍稠密，故 (3) 证明 (1)。

## 从实系数到一枚实际源

有一个容易忽略的区别，清分母只能保留符号，不能直接给出 (2)。写 $R_Y(f)=Q_Y(f)-\int f$。对每个固定小源 $f$，
$$
 R_Y(f)=\int_0^1\frac{d}{dt}R_Y(tf)\,dt .
$$
用有限 Riemann 和一致逼近。任意实数倍 $\lambda\,\frac{d}{dt}R_Y(tf)$ 可由
$$
             n\,[R_Y((t+\lambda/n)f)-R_Y(tf)]
$$
一致逼近，系数为整数。对有限多个小源事先留出严格的光滑范数余量，允许用有号源。因而给定精度可用有限个小源 $f_i$ 的 $\sum_i R_Y(f_i)$ 逼近 $B$，负系数已用奇性吸收。

记 $m=\sum_i\int f_i$，取一枚积分一的固定紧支光滑非负 $\phi$。加 $n$ 份 $-(m/n)\phi$，使全部积分恰相消。它们的 $R_Y$ 总和为 $O_m(n^{-2})$，由一致 Taylor 估计。于是小源的磁荷之和已经按规定精度逼近 $B$。最后把各小源平移到两两距离趋于无穷的位置，以[多盒加法 (4)](addition.md)将磁荷之和替换成一枚源的磁荷。为使立方不变，可以先按 $B/48$ 做此构造，平移到一般位置后对立方群求和，再隔远一次。取有限但足够大的间距得到 (2)。

## 后果

* 对 $\mathcal Y$ 上任意两个概率测度，若对每一枚小非负源的磁荷平均相同，则概率测度相同。也适用于尺度平均的聚点。只确定一个共同的平均律仍可有多枚切线。
* 对任意有限组互异切线 $Y_i$，即使只给出小非负源，$R_{Y_i}$ 作为源的函数也线性无关。对有号源能近似同时指定任意实值，代价可能是极大的支撑。
* 前述输入没有证明一枚实源的格上磁荷有唯一全尾极限。这里处理了读取连续函数时的逼近误差，不提供尺度稳定性。

[simple]: ../../20261211-tangent-uniqueness/field/simple-zero.md
[mag]: ../../20261211-tangent-uniqueness/transport/charge.md
[remote]: ../../20261211-ising-kac-fold/extremal/remote.md
[normal]: ../../20261211-ising-kac-fold/extremal/normal.md
