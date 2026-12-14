# 从一张磁柱的变阈值窗口取全部光面剖面

沿用[单柱稿](kkstrip.md)的约定和候选依赖。再用 08 [剖面与对偶 (1)–(2)][prof]。换到 $ds^2=du\,dv-dz^2$，记
$$
 W_f=\operatorname{int}\{u<0,\ v\ge f(y)-(z-y)^2/(-u)\ \text{对一切 }y\}.
$$
以 $v$ 平移为单位，则 $P_v=H_1$，$Q=H_{y^2}$，并有
$$
  \mathcal W(W_f)=e^{iH_f}\mathcal W(W)e^{-iH_f},\qquad
  \Delta_{W_f}^{-it/(2\pi)}=e^{i(1-e^t)H_f}e^{it B}.
$$
这里 $B$ 为右楔几何 boost 生成元，$H_f=\int f(y)\,E(dy)$ 是同一交换表示中的实乘子，$E$ 为正测度，质量 $P_v$，二阶矩 $Q$。以下只对连续至多二次增长的 $f$ 使用几何公式。模对数差 $B-K_f$，$K_f=-\log\Delta_{W_f}/(2\pi)$，一律由模群的乘积读为 $H_f$，无需在任意向量上分别取两个无界算子的期望。

## 1　变阈值

取 $R>0$，$D\subset\mathbb R$ 开，$b:D\to(0,\infty)$ 连续。记
$$
 \mathcal N_R(D,b)=\mathcal A_R\big(\{(s,w):w\in D,\ R e^s>b(w)\}\big).
$$
令 $a_w=R^2/b(w)$，$p_w(y)=b(w)+(y-w)^2/a_w$。则
$$
 \mathcal N_R(D,b)=\mathcal W\left(\bigcup_{w\in D} W_{p_w}\right),
 \quad W_{p_w}=\{-a_w<u<0,\ v>b(w)+(z-w)^2/(a_w+u)\}.             \tag{1}
$$
区域公式只需配方。固定 $w$，让[局部双锥 (1)](jlocal.md)的下端降到阈值，上端升到无穷，所生成的开区正是 $W_{p_w}$。反向，曲面窗支撑紧含于右侧开区，故限制场闭图从属于右侧。这里用[单柱稿第 1 节](kkstrip.md)中开区的可加性。

## 2　半轴窗的三阶导数

固定 $b>0$ 为常数，$a=R^2/b$，取 $D=(-\infty,c)$。则
$$
 \boxed{\quad
 \mathcal N_R((-\infty,c),b)=\mathcal W(W_{g_c}),
       \qquad g_c(y)=b+(y-c)_+^2/a .\quad}                         \tag{2}
$$
确实，(1) 右侧为 $-a<u<0,\ v>b+(z-c)_+^2/(a+u)$。算 $W_{g_c}$ 时，$u<-a$ 的点被 $y\to+\infty$ 排除。若 $-a<u<0$，$z\le c$ 时上确界在 $y=z$ 取得，$z>c$ 时由二次配方取得，结果相同。

记 (2) 的模生成元为 $K_c$，则
$$
        B-K_c=bP_v+\frac1a\int (y-c)_+^2 E(dy).
$$
故对任意 $\xi\in{\rm Dom}(P_v+Q)^{1/2}$，用上述模差约定，有分布等式
$$
  \boxed{\quad
  -\frac a2\,\partial_c^3\langle B-K_c\rangle_\xi
      =\langle E(dc)\rangle_\xi\ \ge0,\qquad
  \int_{\mathbb R}\langle E(dc)\rangle_\xi=\langle P_v\rangle_\xi .
  \quad}                                                           \tag{3}
$$
证明只用 $\partial_c^3(y-c)_+^2=-2\delta_y(c)$，Fubini 由二阶矩保证。特别，在一组互不相交的横区间上读三阶响应，其总质量有共同上界。若要避免分布读数，任意 $\chi\in C_c^\infty$ 给
$$
   \langle H_\chi\rangle_\xi=
       \frac a2\int\chi'''(c)\langle B-K_c\rangle_\xi\,dc .
$$
式 (3) 的正性是对一个方向上非线性变化的原始磁窗成立的。单靠区域单调，只能控制一阶差。

## 3　任意光滑紧支剖面的精确实现

任给实 $\chi\in C_c^\infty(\mathbb R)$，取 $g=C+\chi$，$C$ 充分大，下列条件足够。
$$
 m=\inf g>0,\qquad R\|g'\|_\infty<m,\qquad
                        \sup g''< 2m/R^2.
$$
取 $D=\mathbb R$ 与
$$
    b(w)=\sup_y\frac{g(y)}{1+(y-w)^2/R^2}.
$$
它连续，$m\le b(w)\le M=\sup g$。本篇得到
$$
                \boxed{\mathcal N_R(\mathbb R,b)=\mathcal W(W_g).}    \tag{4}
$$
先证 $g(y)=\inf_w p_w(y)$ 且每一点有相切上盖。按定义 $p_w\ge g$。给定 $y$，置
$$
 d=\frac{R^2 g'(y)}{g(y)+\sqrt{g(y)^2-R^2g'(y)^2}},\qquad
 w=y-d,\qquad b_*=\frac{g(y)}{1+d^2/R^2}.
$$
以 $w$ 为中心、高度为 $b_*$ 的抛物线同 $g$ 在 $y$ 处一阶相切。需保证曲率足够大。这个结论可直接从
$$
 b_*=\tfrac12\big(g(y)+\sqrt{g(y)^2-R^2g'(y)^2}\big)\ge m
$$
看出，其中最后一步在 $g(y)<2m$ 时用
$|g'(y)|^2\le 4m(g(y)-m)/R^2$。该界由 $g''\le 2m/R^2$，在 $y-R^2g'(y)/(2m)$ 处比较上方 Taylor 抛物线与全局下界 $m$ 即得。故这条抛物线全局盖住 $g$，$b(w)=b_*$。

现取 $0<-u<R^2/M$，任给 $z$。使 $g(y)-(z-y)^2/(-u)$ 最大化的点存在，且导数为零。在此点取刚证的相切 $p_w$。因 $1/(-u)>b(w)/R^2$，换成 $p_w$ 后严格凹且极大点不动。故 (1) 中的并夹在 $W_g$ 与 $W_g\cap\{-R^2/M<u<0\}$ 之间。按 02 [末端条带 (1)][slab]及[单柱稿](kkstrip.md)中的 $T=0$，两者代数相同，证毕。

因此不必先重构体场再到光面取极限。用普通单柱的变阈值实时间窗模共轭 $J_b$ 就有
$$
                     J_b J_W= e^{2i(CP_v+H_\chi)} .
$$
用常阈值去掉 $C$ 项，且可重复应用于任意实倍数的 $\chi$。这里 (3) 是同一切线同一向量的横向预算。若随尺度改变向量或把整条磁柱相对真空点波作法向平移，则目前没有权利把各尺度所得的正测度当作同一份测度累加。

[prof]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
[slab]: ../../20261211-ising-c4-02-entropy/review/slab.md
