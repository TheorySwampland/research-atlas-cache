# 对数个格层前差的统一严格序

采用[单步稿](retreat.md)、[一盒多窗](saddle.md)及[两盒稿 (1)–(2)](many.md)和所列原格输入。以下在同一张三维临界无限自由格上进行，依赖上游候选结论。令 $\delta f_n=f_n-f_{n+1}$，$K_n=u_s^2 G(n e_1)$，$k=n/s$。两盒形状、有限张窗表和 $M_n,L_n$ 如[两盒稿](many.md)。

## 陈述

有 $s_0,k_0,c>0$ 只依模板，使 $s\ge s_0$、$k\ge k_0$、整数 $1\le m\le c\log k$ 时
$$
          [z^\alpha w^\beta]\ \delta^m L_n>0
       \quad\big(|\alpha|,|\beta|\ge1,\quad
                           |\alpha|+|\beta|\text{ 偶}\big).         \tag{1}
$$
这个范围对两侧各张窗的任意重复次数同时有效。并未对固定间距断言全部差分阶数的符号。

实场版本还包括硬钉。取
$$
   F=\frac{e^{X_s(h)}}{E e^{X_s(h)}},\quad
   D=\frac{e^{Y_s(l)}}{E e^{Y_s(l)}},\quad
   Q_F=u_s^{-1}\ell(F),\quad Q_D=u_s^{-1}\ell(D) ,
$$
其中 $h,l$ 各为同侧单一符号的非零实系数向量。两侧可异号。也可在一侧或两侧令同号的一个或多个强度趋于无穷，得到相应整块钉正或钉负的条件权。令
$$
                 B_n=\log E[F\, \tau_{n e_1}D].
$$
则有某个 $\eta>0$，在同一范围内对强度一致地满足
$$
 \boxed{\quad
      \delta^m B_n= Q_F Q_D\,\delta^m K_n\,(1+O(k^{-\eta})),\qquad
      K_n(c_1m/n)^m\le\delta^m K_n\le K_n(C_1m/n)^m .
          \quad}                                                   \tag{2}
$$
第一式还允许 $m=0$。特别是两块钉正的对数相对概率按此范围逐阶严格交替，块内每个格点原有的钉正代价无需估计。

## 半群在复盘上的界

按[单步稿 (5) 前][step]，把两侧中心化读数投到各自包围层，支撑轴向半宽至多 $b=O(s)$，配对写为
$$
                     \langle a,P^{n-2b}d\rangle .
$$
在 $|\zeta-n|\le n/3$ 上，改用 $P^{\zeta-2b}$，谱值零处取零。两边分出 $P^{\lfloor n/5\rfloor}$，余下算子范数至多一。于是两枚复磁窗的正弦配对、中心化余弦配对在整个复盘上的界分别为 $C K_n$、$C K_n^2 k^{-\eta_0}$。这里以及以下针对虚窗的界都对[一盒稿 (1)][saddle]所需的大系数多圆盘一致。两侧若是任意预先给定的局部读数 $F,D$，中心化后的配对上盖为
$$
               C K_n N_F N_D,\qquad N_F=E|F-EF|,\quad N_D=E|D-ED| .\tag{3}
$$
这是对两个投影范数的平方分别使用[奇偶投影 (4) 的推法][step]，允许一次矩归一的读数。

为避免对无限体积层转移作额外前提，可先在有限横截面圆柱上延拓，再用上述两份范数平方在横截面耗尽时的极限得到局部一致的上界。固定 $s,n$ 后所需的范数平方只涉及固定几何的反射配对，故有极限。窗参数在有限维复紧集上时由有限支撑和有限和一致传递。取正规族子列，得到在系数与距离上联合全纯的延拓，保留全部盘内整数点的原格值。只需每个复盘单独有一份这样的延拓。$K(\zeta)$ 则可直接用轴向自旋的正谱测度，$K(\zeta)=u_s^2\int_0^1 x^\zeta\,d\mu(x)$，来自圆柱谱概率的弱子列。其模同样至多 $C K_n$。

若上述复盘上的一项 $R$ 满足 $|R|\le A$，且盘内实整数点有 $|R|\le C A k^{-\gamma}$，则对某个 $\gamma'>0$ 和常数 $C_2$ 有
$$
           |R^{(m)}(t)|\le C A k^{-\gamma'} m!(C_2/n)^m
                \quad(|t-n|\le n/32).                            \tag{4}
$$
确实先用 Cauchy 一阶界，在 $|t-n|\le n/4$ 实区间内插，损失 $O(A/n)$，可把 $\gamma$ 缩小到至多一。在上下两个半径 $n/4$ 的半圆盘，对 $\log(|R|/A)$ 用调和上盖。半径 $n/8$ 内，直径的调和测度有统一正下界，由缩放到单位半圆盘及连续性即可。故整个小盘仍有严格正幂，再用 Cauchy 得 (4)。

## 二点的谱带

写 $K_m(t)=(-\partial_t)^m K(t)$。在 $n\le t\le n+n/32$ 及 $1\le m\le c\log k$ 时，
$$
                K_n(c_2 m/n)^m\le K_m(t)\le K_n(C_3 m/n)^m .       \tag{5}
$$
上界为 Cauchy。下界令 $q=n/m$，$q$ 一致趋大，记 $y=-\log x$。用 $x^q d\mu/\int x^q d\mu$ 作概率。存在固定 $0<a<A<\infty$，使 $a\le q y\le A$ 的概率至少为一半。事实上取 $H$ 大使 $K(Hq)/K(q)\le1/8$，则 $qy<a$ 的概率至多 $e^{(H-1)a}/8$；而 $qy>A$ 至多 $e^{-A/2}K(q/2)/K(q)$。用[滑动幂][power]及实数插在相邻整数之间即可选常数。在该带上 $y^m\ge (a/q)^m$，$x^{t-q}\ge e^{-2Am}$。用 $K(q)\ge K_n$ 得下界。对 (5) 在单位 $m$ 维立方积上以 $t=n+u_1+\cdots+u_m$ 积分，便是 (2) 第二式。

因 $m!\le m^m$，(4) 除以 (5) 中的导数尺度仅损失 $C_4^m$。取 $c>0$ 充分小，可吸收这个损失且保留严格幂。以后把仍有的正幂统一记作 $\eta$。

## 全实强度

对非负单侧剂量 $h$，记 $a=\sum h_i$。则
$$
       N_F\lesssim\min(a,1),\qquad Q_F\asymp\min(a,1).            \tag{6}
$$
第一式用 $N_F\le2$，小 $a$ 时用 Wick 和一次展开。第二式的上界来自[局部磁荷界][charge]。下界由 $Q_F$ 随非负实场不减，先在远站读数用 FKG 再送远即得。小 $a$ 的一次项是各窗正质量的格和乘以各系数，除以 $s^3$，余项由 Wick 与局部磁荷界为 $O(a^2)$。先取共同小剂量再沿射线单调即可。负场用翻号，硬钉由有限支撑极限保留。

(3) 给 $E[F\,\tau_{\zeta e_1}D]-1$ 的解析延拓模至多 $C K_n |Q_F Q_D|$，这里复距离只表示上节的配对延拓。因此足够大 $k$ 时可在全盘对一附近取对数。由[两盒磁投影][addition]在盘内整数点，
$$
                B_j=K_j Q_F Q_D+O(K_n k^{-\eta_0}|Q_F Q_D|).
$$
用中心化的两端读数，误差受 $N_F N_D$ 控制；对数的二次误差由 $K_n$ 的正幂衰减吸收。对 $B(\zeta)-K(\zeta)Q_FQ_D$ 应用 (4)–(5)，以 $A=C K_n|Q_F Q_D|$，再对实立方积分得到 (2)。

## 虚窗的全部系数

在复距离上同样延拓[两盒稿](many.md)的 $A=O+E=1-M/(M_f M_g)$。先对未除单窗分母的正弦配对减去 $K(\zeta)H_f H_g$，其整数点由[单步稿 (4)][step]有幂余量。对中心化余弦配对直接用全盘上盖和 Cauchy。由 (4)–(5) 及[一盒稿 (1)][saddle]，对 $n\le t\le n+m$、$1\le j\le m$，
$$
 \begin{aligned}
  O(t)&=X_t+O_c(k^{-\eta}X_t), & E(t)&=O_c(k^{-\eta}X_t^2),\\
  \frac{K(t)}{K_j(t)}(-\partial_t)^jO(t)
        &=X_t+O_c(k^{-\eta}X_t),&
  \frac{K(t)}{K_j(t)}(-\partial_t)^j E(t)
        &=O_c(k^{-\eta}X_t^2),\qquad X_t=K(t)J_f J_g .
 \end{aligned}
$$
$O_c$ 指逐项取绝对值后的形式级数界。于是[两盒稿的带号代数][many]给
$$
                \frac{(-\partial_t)^j A(t)}{1-A(t)}\succeq0,
$$
且所有两侧次数非零、总次数偶的系数严格正。为看对数的第 $m$ 阶导数，在形式变量 $u$ 中取
$$
      \log\frac{1-A(t)}{1-A(t-u)}
       =\sum_{p\ge1}\frac1p
             \left(\sum_{j\ge1}\frac{u^j}{j!}
                    \frac{(-\partial_t)^j A(t)}{1-A(t)}\right)^p .
$$
到 $u^m$ 为止只用了已控制的阶数，$p=1$ 的项已严格正。左边的 $u^m$ 系数为 $(-\partial_t)^m L(t)/m!$。对 $t=n+u_1+\cdots+u_m$ 积分还原差分，得到 (1)。

这里缩小的是 $c$，它不依赖格宽、磁窗次数及距离。每次只用同一张原格内的平移。未证明紧邻布局或不同格距之间的比较。

[step]: retreat.md
[saddle]: saddle.md
[many]: many.md
[power]: ../../20261211-tangent-uniqueness/transport/local.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[addition]: ../../20261211-scale-rigidity/response/addition.md
