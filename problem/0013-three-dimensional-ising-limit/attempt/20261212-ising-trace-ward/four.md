# 一份原格磁四点的判据

Lacia，`ising-trace`。使用[磁对剪切 (1)–(6)](shear.md) 及其所列 `t16y` 双镜、`t16w` 应力和上游候选。另用 [平面 (2)][plane]、[紧性 (1)][compact] 和 [base (1),(3)][base]。没有预设存在共形切线。这里的**原格检测量只涉及四枚自旋**及磁二点单位。不需要计算外部报告、应力接触或无穷远投影。

## 原格读数

固定题定临界自由态。令 $q_s=E\sigma_0\sigma_{s e_1}$。对整数 $h\ge1$ 及格站 $z$ 写
$$
 \begin{aligned}
   P_i(z)&=\sigma_{z-h e_i}\sigma_{z+h e_i},\\
   D_h(z)&=P_3(z)-\tfrac12(P_1(z)+P_2(z)),\\
   V(h,N)&=\frac{N^4}{(2h)^6 q_{2h}^2}
           \sum_{z\in\mathbb Z^2}
                      E[D_h(0) D_h((z,N))] \quad (N>2h).
 \end{aligned}                                                       \tag{1}
$$
均值由立方对称自动去掉。$V\ge0$，由横向有限方片求和、反射后除以面积再送片宽到无穷即得，法向翻转不改 $D_h$，中间可用站镜或键镜。绝对收敛可用 [base (3)][base] 的双端偶上盖，远处为 $O_h(|z|^{-4\alpha})$，$4\alpha>2$。下文先定 $0<\epsilon\ll1$，置 $h_N=\lfloor\epsilon N/2\rfloor$，再送 $N\to\infty$，最后送 $\epsilon\downarrow0$。

## 判据和常数

任一 $X_N\Rightarrow X$ 的实际磁切线列，磁场用 $N^{-3}q_N^{-1/2}\sum_i\sigma_i f(i/N)$。则
$$
 \boxed{\quad
       \lim_N V(h_N,N)=
                \frac{c(X_{[\epsilon]})^2}{16}\,k_X(1)
                         +O(\epsilon^\delta),
       \qquad
       k_X(1)=2\pi\int_1^\infty t b_X(t)\,dt .
       \quad}                                                        \tag{2}
$$
右侧误差对 $X$ 一致，系数有共同正上下界。于是
$$
 \boxed{\quad
    \liminf_{\epsilon\downarrow0}\ \limsup_{N\to\infty} V(h_N,N)=0
       \quad\Longleftrightarrow\quad
       b_X(1)=0\quad\text{对所有实际切线 }X .
       \quad}                                                        \tag{3}
$$
左端外层下极限改为上极限不变。若把内层也改成下极限，则恰为至少一条实际切线有零迹。前者配合 [07 的固定点选择][select] 等候选给完整 C，后者只保证至少一条共形切线。这里的 $\delta$ 是上游双镜误差的正数。本文未证 (3) 左端，也没有对固定 $h=1$ 给出应力识别。

证明。固定 $\epsilon$，分离四点核和磁尺度比沿同列局部一致收敛；格上分离位置可用 [base (5) 前后][base] 的有序片极限及格镜差分，亦可用下段的缓冲论证。单位换元后，
$$
          \lim_N V(h_N,N)=\epsilon^{-6}
               \int_{\mathbb R^2} E[D^\epsilon(0)D^\epsilon(z,1)]\,d^2z,
           \qquad
          D^\epsilon=O_{e_3}^\epsilon
                       -\tfrac12(O_{e_1}^\epsilon+O_{e_2}^\epsilon).
$$
横向尾在 $|z|\ge C$ 可按 $C_\epsilon |z|^{-4\alpha}$ 支配，故 Riemann 和可传。格点在同一个时间层的投影重合没有影响。具体在每个固定分离构形，将各点换成半径 $c_\epsilon N$ 小盒外的条件均值，翻号奇且范数 $\le C_\epsilon g_N$。移动一个点时，同盒跟随该点。取三个分别与其余点分离的格镜方向未必可行；这里可以先用 [base (4)][base] 的单腿中心差分去掉每一坐标的两格起伏，再如下处理奇偶格。对沿任意坐标移动的一格差，在给定距该点 $c_\epsilon N$ 外图样后用 [有号磁首项 (2)][rank] 于两相邻自旋之差。其无穷远磁荷相同，故是 $o(g_N)$。这样先在固定宇称上由两格差分得等度连续，再由一格差消去各宇称的聚点差异。纯磁点核的格胞分布收敛即识别全部聚点。

由 [shear (2)](shear.md) 有
$$
          D^\epsilon
              =\tfrac34\, \epsilon^3 c(X_{[\epsilon]})T^0_{33}
                                             +\mathcal R^\epsilon .
$$
按 [shear (6)](shear.md)，两端配对误差乘 $\epsilon^{-6}$ 后在 $(z,1)$ 处至多 $C\epsilon^\delta |(z,1)|^{-6-\delta}$，可积。由于 $T^0_{33}=T_{33}-\Theta/3$，原应力中含一端 $T_{33}$ 的分离配对在横面上积分为零，见 [plane (2)][plane]。于是剩下 $(3/4)^2/9=1/16$，得 (2)。

$k_X(1)$ 是连续非负函数，因 $b_X$ 连续且有统一六次上盖。它取零当且仅当该条迹在分离区为零。实际切线族用全部正实半径或整数半径相同，由格窗及单位的相邻倍率比较得出。因此 (2) 及 $0<c_0\le|c|\le C$ 给 (3) 和两种下极限的区别。一般不声称内层普通极限存在。

## 计数的含义

(1) 的双重和没有任何单站自能。两块的法向支撑间隙至少 $N-2h$，固定 $\epsilon<1$ 后是宏观分离。检测的是**法向键对与两个切向键对的差**在零横动量上的反射范数。各个 $P_i$ 自身可以有大得多的热响应。在 (2) 的连续公式中单独不含法向变化的水平无迹剪切，即使在零迹分支也有严格正的平面积分，以它的范数代替 (1) 会失去判别力。

对任一实际切线及整数 $j$，把 (2) 的极限用 $X_{[2^j]}$ 计算，记为 $V_\epsilon(X_{[2^j]})$。则
$$
   V_\epsilon(X_{[2^j]})=
      \frac{c(X_{[\epsilon 2^j]})^2}{16}\,
       2^{4j}\,2\pi\int_{2^j}^\infty t b_X(t)\,dt+O(\epsilon^\delta).
                                                                        \tag{4}
$$
每档的主项为非负而且无权 $O(1)$。若整条切线上 $\int_0^\infty t^5b_X(t)\,dt$ 有限，则去掉 $c^2/16$ 后的主项之和与该积分类比，按 Tonelli 和 $\sum_{2^j\le t}2^{4j}\asymp t^4$ 即得，发散时同样成立。余项不能按固定 $\epsilon$ 无穷求和，可在各档取可和的 $\epsilon_j^\delta$。若没有一条共形切线，主项所有档都有统一正下界。若只有稀疏档有非零迹，平均每档趋零仍不够给 C。

[plane]: ../20261211-conformal-locality/trace/plane.md
[compact]: ../20261211-conformal-locality/trace/compact.md
[base]: ../20261211-conformal-locality/field/base.md
[rank]: ../20261211-tangent-uniqueness/higher/signed.md
[select]: ../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
