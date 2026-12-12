# 按全部零点给膨胀速度作正平均

`ising-c4-01` · Lacia。固定任一实际磁切线 $X$，可改正常数单位。使用[镜面稿 (1)–(8)][mirror]、[配对谱稿 (6)](ray.md)、[删图压差][delete]和 t13s 的[严格 Rayleigh 性][ray]、[零点计数及尾界][count]。上游仍为候选。T 反演也由本端 gauge 独立得到，见其[变号判据](../gauge/thermal.md)。下列比较限于同一原场的膨胀，任意两条切线的谱距离收缩另见[谱隙稿](gap.md)。

## 全谱与逆函数

取非零非负实 Schwartz 窗 $f$，$U=X(f)$，$V=E U^2$，$M_f(z)=E e^{zU}$。以 $y_n=y_n(f)>0$ 表 $M_f(i y)$ 的第 $n$ 个正零点，$n=1,2,\ldots$。本页**只计正根**，$\lambda_n=1/y_n$。定义
$$
 \begin{aligned}
 E_1(z)&=\int_z^\infty \frac{e^{-u}}u\,du,\qquad
 \Theta_f(x)=\sum_{n\ge1}e^{-x y_n^2},\\
 T_f(x)&=\sum_{n\ge1} E_1(x y_n^2),\qquad
 T_f(F_f(c)^2)=c\qquad (x,c>0).
 \end{aligned}
$$
$f$ 的下标可省去。$F_f$ 此处为带实参数 $c$ 的函数，首根倒数另写 $\lambda_1$。因整函数的阶数小于二且全部根单纯，$\log M_f(\sqrt v)=\sum_n\log(1+v/y_n^2)$ 于 $v\ge0$，$\sum_n y_n^{-2}=V/2$。对 $x>0$，
$$
 \boxed{\quad
  -x T'_f(x)=\Theta_f(x),\qquad
  \int_0^\infty e^{-v x}T_f(x)\,dx
          =\frac{\log M_f(\sqrt v)}v\qquad(v>0).
 \quad}                                                              \tag{1}
$$
首式用正半轴紧段上逐项求导。第二式按 $E_1(x y^2)=\int_x^\infty e^{-s y^2}\,ds/s$ 交换正积分。$T_f$ 实解析、严格递减，从无穷到零，故 $F_f(c)$ 唯一。它随 $f$ 的幅度一次齐次，并满足
$$
        \int_0^\infty F_f(c)^{2r}\,dc
           =\Gamma(r)\sum_n y_n^{-2r}\qquad (r>0).                  \tag{2}
$$
允许两边同时为无穷。令 $c=T_f(x)$ 即可。特别是 $\int F_f^2=V/2$。给出整条 $F_f$ 等价于给出 $U$ 的概率律，由 (1) 及矩母函数唯一性得到反向。也能从 $\Theta_f$ 在 $x\to\infty$ 的指数率逐枚读出 $y_n^2$，每读出一枚先减去其贡献。

## 逐项微分

先只沿第 $j$ 轴把窗保质量膨胀 $e^t$ 倍，记为 $f_t$，各记号在需要时加下标 $t$。写
$$
        h=-\partial_t f_t|_{0}=\partial_j(x_j f),\qquad
        a_n=\partial_t\log y_n(f_t)|_{0}=\alpha_n(h).
$$
后一式由[谱稿](ray.md)的单根隐微分，注意窗的负速度。下文各式可以从任意 $t$ 重新出发。记二点为 $G(k,l)=E X(k)X(l)$。有
$$
 \boxed{\quad
       \sum_n\frac{(a_n-d)^2}{y_n^2}
          \le\frac14\left(G(h-df,h-df)+G\left(f,\frac{(h-df)^2}f\right)\right)
                      \qquad (d\in\mathbb R).
 \quad}                                                             \tag{3}
$$
零分母处补零。用谱稿 (6) 先对紧支窗和受支配的方向得出 (3)，因只计正根，右边多除以二。一般情形用紧支光滑截断 $0\le\chi_R\le1$，$\chi_R\to1$，取窗 $\chi_R f$、方向 $\chi_R(h-df)f/(f+\epsilon)$。先限制到任意有限排名，取极限后再穷尽。

说明这里所需的控制。非负光滑窗有
$$
  |\partial_j f(x)|^2\le C f(x)\left(f(x)+
               \sup_{|z-x|\le1}|\partial_{jj} f(z)|\right)
$$
由沿导数反向以步长至多一的二阶 Taylor 及优化得到。因此 $(h-df)^2/f$ 有任意快下降的有界包络，$h$ 在 $f=0$ 处也为零。二点核局部可积、远处有界，故截断极限的右边用支配收敛。读数方向的二范数收敛及固定排名的根和导数收敛给左边。对 $t$ 处于实紧段，右边有统一上盖。对三轴同时膨胀改用 $h=\operatorname{div}(xf)$ 同样成立。

令 $A_f(x)=\sum_n a_n e^{-x y_n^2}$。由 (3) 及 Cauchy，$\sum |a_n| y_n^{-2}<\infty$。在紧时间区间上一致尾小，因为 $\sum y_n^{-2}=V/2$ 随时间连续而有限排名各自连续，故正项尾和一致趋零，再用 (3)。因此对 $v>0$ 可在乘积的对数下求导，并有
$$
 \begin{aligned}
     -\partial_t|_0\frac{\log M_{f_t}(\sqrt v)}v
        &=2\sum_n\frac{a_n}{v+y_n^2}
          =2\int_0^\infty e^{-v x}A_f(x)\,dx,\\
     -\partial_t|_0 T_{f_t}(x)&=2 A_f(x),\qquad
     -\partial_t|_0\log F_{f_t}(c)
             =\frac{A_f(F_f(c)^2)}{\Theta_f(F_f(c)^2)} .
 \end{aligned}                                                       \tag{4}
$$
后两式先对 $x$ 在正紧段逐项求导，再用 (1) 作隐微分。$A_f$ 在正半轴实解析。上面关于 $x,v$ 的积分均绝对收敛。

## 同一条轴上的严格估计

现在要求 $f$ 关于第 $j$ 轴坐标镜偶、在正半轴逐纤维非增。则
$$
 \boxed{\qquad 0<A_f(x)<\Theta_f(x)\qquad(x>0).\qquad}              \tag{5}
$$
故对每个 $c>0$，$-\partial_t\log F_{f_t}(c)\in(0,1)$。对 $t>0$ 积分，等价地有
$$
 \begin{aligned}
   T_f(e^{2t}x)&<T_{f_t}(x)<T_f(x),\\
     e^{-t}F_f(c)&< F_{f_t}(c)<F_f(c).
 \end{aligned}                                                       \tag{6}
$$
若同时对三轴满足条件并作整体膨胀，$a_n$ 取整体速度，(4) 不变，(5) 的上盖为 $3\Theta_f$，(6) 左端的 $t$ 均改成 $3t$。这是沿三个轴相加或依次膨胀。没有断言 $n>1$ 时单个 $a_n$ 的符号。

**非严格部分。** 用[镜面稿 (8)][mirror]的记号 $B,G_*,w_j$，这里 $G_*=-\partial_j f$ 以区别于二点型 $G$。该稿中 $R_{w_j}(v)$ 等于 (4) 第一行，$R_1(v)=2\sum_n(v+y_n^2)^{-1}$。$R_{w_j}$ 和 $R_{1-w_j}$ 都完全单调，故两个反演密度 $2A_f$ 和 $2(\Theta_f-A_f)$ 非负。

这里和下文可用同一条初等事实。有限实测度 $\nu$ 在 $[0,\infty)$ 上的 Laplace 变换若完全单调，则 $\nu\ge0$。将 $\nu$ 按 $z=e^{-x}$ 推到 $[0,1]$，任意 $z^k(1-z)^m$ 的积分非负，因为它是带交替符号的前向差分，在零点用连续性。非负连续函数的 Bernstein 多项式一致逼近原函数，遂得结论。密度若在 $x>0$ 连续即有逐点结论。

**正的共同下盖。** 正半轴上取一个紧支小开球，使 $f,G_*,u f,B-u f$ 均为正，其中 $u=x_j$。这可由一条不恒零纤维上严格下降的内点取得。选取非零光滑镜奇窗 $b$，在正侧支于该球，且 $0\le b\le\min(u f,B-u f)$。令 $a=b/B$ 于正侧，支撑外补零。于是 $0\le a\le w_j,1-w_j$。镜面稿 (4) 及两条奇腿的正性给
$$
 R_a(0)=E X(b)X(G_*)>0 .
$$
确实在正半空间积分时二点核取直接距离的值减镜像距离的值，非负。在小球内近对角处严格正，因为二点在零附近发散，镜像距离离开零。下面证明 $R_a$ 的 Laplace 反演在每个 $x>0$ 有严格正的局部平均下界。两侧减去 $R_a$ 后仍完全单调，故由上段事实和两侧密度的连续性即得 (5)。

## 删图混合中的严格正性

把[镜面稿 (4)][mirror]用于 $b,G_*$，先在对称有限自由图上操作。奇窗对给出一份正的有限混合，混合项为删图上的零场读数矩母函数与原图矩母函数之比。格上作同样采样，记原图矩母函数为 $M_r$、删图项为 $M_{r,D}$。写 $r\to\infty$ 表实现切线的自由耗尽及格距极限。有限自由图可沿对角序列取足够大，对 Schwartz 尾用原图零场二点及指数矩上盖。混合总质量趋于 $R_a(0)$。对每个 $z\in\mathbb C$ 有
$$
                |M_{r,D}(z)|\le M_{r,D}(|z|)\le M_r(|z|).
$$
第二步是非负源的 GKS 逐矩比较。右端局部一致有界，故按整函数的紧开拓扑，所有删图矩母函数的闭包紧。抽取混合弱极限 $\xi$ 即得
$$
       R_a(v)=\int \frac{M_*(\sqrt v)}{M_f(\sqrt v)}\,d\xi(M_*) .
                                                                    \tag{7}
$$
可以把支持限制在删图函数的子列极限上。每个这样的 $M_*$ 偶、在零处为一，实非负轴取值至少一，全部零点在虚轴上，阶数小于二。理由是紧开收敛、Lee–Yang 性和 $|M_*(z)|\le M_f(|z|)$。可写其正根为 $d_l$，含重数，允许空表。

置 $B_*(v)=\log M_f(\sqrt v)-\log M_*(\sqrt v)$。由[删图压差的完全单调性][delete]及紧开极限对导数的传递，$B_*'$ 完全单调。由两边的乘积，
$$
        B_*'(v)=\int_0^\infty e^{-v x}g_*(x)\,dx,\qquad
        g_*(x)=\sum_n e^{-x y_n^2}-\sum_l e^{-x d_l^2}.
$$
两和在正半轴实解析且均可积，故 $g_*\ge0$ 于每个 $x>0$。若 $g_*$ 恒零，则 $M_*=M_f$。这类项的 $\xi$ 质量为零，因为 $0\le R_a(v)\le R_1(v)\to0$，而这类商恒等于一。所以几乎每一项的 $g_*$ 都几乎处处严格正。

对一枚这样的项，$e^{-B_*(v)}$ 是一份概率 $\nu_*$ 的 Laplace 变换。具体地，以 $g_*(s)\,ds/s$ 为强度取 Poisson 点，将所有点的位置相加，和的期望 $\int g_*<\infty$，故和有限。先在紧区间累乘 Poisson 变换再取极限，由 $B_*(0)=0$ 和上式即得所称变换。

固定任一 $x>0$。取 $0<\delta<x/8$ 足够小，使小于 $\delta$ 的点之和以至少一半概率不超过 $x/4$。对其余点只计恰有两枚的记录，和的未归一密度是一个正常数乘 $\mathbf1_{s\ge\delta}g_*(s)/s$ 的二次卷积。此卷积在 $2\delta$ 以上连续严格正，因为截断密度有界可积且在截断区间内几乎处处为正。与小点之和相加后，在 $x$ 的一个邻域有正常数密度下盖。因此
$$
         \liminf_{\epsilon\downarrow0}
          \frac{\nu_*((x-\epsilon,x+\epsilon))}{2\epsilon}>0 .
$$
$\nu_*$ 对 $M_*$ 可测，因其按 $s\mapsto e^{-s}$ 推前到 $[0,1]$ 后各阶矩由 (7) 的被积商在整数点给出，可用多项式逼近连续函数。对 $\xi$ 积分并用 Fatou，因 $\xi$ 的质量严格正，混合也有上述正下盖。此混合正是 $R_a$ 的反演，证毕。

## 单位化后的速度

记 $d=G(f,h)/V$。由 (3)–(4) 或直接对方差求导，
$$
              d=\frac{2}{V}\sum_n a_n/y_n^2,\qquad
       \partial_t|_0\log \sqrt{V_{f_t}}=-d .
$$
于是以 $\bar F_f=F_f/\sqrt{V/2}$ 记单位化逆谱，
$$
    \|\partial_t|_0\bar F_{f_t}\|_2^2
       =\frac2V\int_0^\infty\frac{(A_f(x)-d\Theta_f(x))^2}
                                    {\Theta_f(x)}\,dx
       \le \frac2V\sum_n\frac{(a_n-d)^2}{y_n^2}.                    \tag{8}
$$
第一步以 $c=T_f(x)$ 换元，第二步是 Cauchy。式 (5) 的统一速度界也保证左侧导数在二次空间中存在，因为小时间段的 $F_{f_t}$ 由 $F_f$ 的固定倍数上盖。对于任意实方向速度，在[谱隙稿](gap.md)中另作处理。该稿把 (8) 右边乘一个严格小于一、对实际切线统一的常数。

[mirror]: ../motion/mirror.md
[ray]: ../../20261211-tangent-uniqueness/field/rayleigh.md
[count]: ../../20261211-tangent-uniqueness/field/zero.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md#正实强度的完全单调性
