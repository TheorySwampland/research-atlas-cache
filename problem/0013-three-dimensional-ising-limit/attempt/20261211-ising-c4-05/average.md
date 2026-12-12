# 对总质量可能无穷的伸缩平均识别双点密度

**条件证明，ising-c4-05。** 采用本端[镜奇消去](energy/cancellation.md)、[伸缩通量](energy/trace.md)、[尺度平均 (1)–(3)](energy/sum.md)、[随机能量测度](energy/measure.md)，ising-c4-03 [对角上盖 (2)](../20261211-ising-c4-03-even-channel/plane/diagonal.md)，及这些稿件的全部候选输入。另采用 ising-c4-07 的[全轨道测度 (1)–(2)](../20261211-ising-c4-07-radial-comparison/orbit/average.md)，其使用[排除慢漂移](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)的整条候选链。尚未独立核验后者。本页可以只把下面 (1) 当作前提。

## 结论

令 $m$ 是非尺度律实际切线集上的伸缩不变正 Radon 测度。记 $b_X(t)=\langle\Theta(0)\Theta(t e_3)\rangle_X$。假设
$$
           \int b_X(1)\,dm(X)=1,\qquad
           \int\sqrt{b_X(1)}\,dm(X)<\infty .                         \tag{1}
$$
若 Comparator C 失败，07 端全轨道测度稿给这种测度。其 (1) 的幂 $r/2<1/2$ 和 $b_X(1)$ 一致上盖足够。特别允许 $m$ 无穷。写 $\mathscr C_X$ 为给定真实平面的 $C_{33}$ 对角外密度，取[法向一次矩](energy/moment.md)的 $q(z)=|z|^2/2$ 和 $W_X(q,t)$。对任意支撑分离的紧支实光滑平面权 $f,g$，有
$$
 \boxed{\quad
   \int dm(X)\int_0^\infty
       \langle C_{33,X}(f,g), W_X(q,t)\rangle\,dt
       =-\frac1{12}\iint \frac{f(y)g(z)}{|y-z|^4}\,d^2y\,d^2z .
 \quad}                                                            \tag{2}
$$
左边按[法向二次矩 (2)](energy/sum.md)理解，下面还证明对 $t$ 及 $X$ 绝对可积。特别每份非零非负分离窗都要给**严格负**的平均。直接把尺度平均稿有界的端点误差对 $m$ 积分并不充分。

## 平面上的零动量

令 $F_t^x$ 是 $x+t e_3$ 处应力迹的分离壳代表，$x\in\mathbb R^2$。$w$ 是紧支于 $(0,\infty)$ 的实光滑函数。记
$$
 \begin{aligned}
 B_X(t,|y-z|)&=\int_{\mathbb R^2} Q_{F_t^x}(y,z)\,d^2x,\\
 \mathcal B_X(t;w)&=\int_{\mathbb R^2}w(|z|)B_X(t,|z|)\,d^2z .
 \end{aligned}
$$
由[二次矩稿 (3)](energy/sum.md)，单个 $X$ 时这些平均按该稿的次序绝对收敛。以下先设 $w$ 支在 $[1/2,2]$，常数允许乘 $C_w=C\|w\|_{C^k}$，$k$ 为足够大的固定整数。取光滑紧支概率密度 $\chi$，记
$$
     W_0(y,z)=\chi(y)w(|y-z|),\qquad C_*=\mathscr C_X(W_0).
$$
按有限张量和及光滑 Fourier 展开，$C_*$ 为固定分离尺度的二次读数，且
$$
        \mathcal B_X(t;w)
              =\int\langle C_*,F_t^x\rangle\,d^2x .
$$
这用[伸缩稿 (4)](energy/trace.md)。对任意相隔 $u$ 的两份平移有
$$
            |\langle C_*,\tau_u C_*\rangle|
                          \le C_w^2(1+|u|)^{-2p},\qquad p>1 .
$$
确实分支撑为固定份数的互隔片对，逐份以乘积 Fourier 级数和固定截断表示，按 03 端[远端小片 (2)](../20261211-ising-c4-03-even-channel/plane/diagonal.md)求和即可。原稿用 $p$ 取自严格壁臂，下文可取小至 $1<p<3/2$。

将 $C_*$ 和 $F^0_t$ 分别在大方片做平移和，除以面积平方根。后者给出平面预测后，自配对核为 $b_X(\sqrt{|u|^2+4t^2})$。两项用 Cauchy，令方片增大得
$$
     |\mathcal B_X(t;w)|\le C_w
                    \left(2\pi\int_{2t}^\infty r b_X(r)\,dr\right)^{1/2}.
                                                                    \tag{3}
$$
自配对核中的 $2t$ 来自反射，未将壳代表的同侧近接触乘积替成分离核。由 $b_X$ 的径向单调性、同尺度换元和 (1)，
$$
 \begin{aligned}
     \int \sqrt{b_X(r)}\,dm(X)&=c_m r^{-3},\\
     \int \left(\int_t^\infty r b_X(r)\,dr\right)^{1/2}dm(X)
       &\le C\sum_{j\ge0}2^j t\int\sqrt{b_X(2^jt)}\,dm(X)
         \le C_m t^{-2}.
 \end{aligned}                                                     \tag{4}
$$
所以 $t\le1$ 的 $t^2$ 加权积分已可交换次序。远高度需比 (3) 多得严格大于一的幂。

## 远高度的局域化

下面 $t$ 大于固定常数。把 $x$ 按 $\rho\asymp t+|x|$ 分组，$\rho=t,2t,4t,\ldots$，每档记为 $D_\rho$。断言
$$
 \begin{aligned}
 \left|\int_{D_\rho}\langle C_*,F_t^x\rangle d^2x\right|
  \le C_w\Bigg[& \rho^{-\epsilon}\sqrt{b_X(c\rho)}
    +\rho^{1-p}t^{-p}
                 \left(\int_t^\infty r b_X(r)\,dr\right)^{1/2}\Bigg]
 \end{aligned}                                                     \tag{5}
$$
对某个固定 $c,\epsilon>0$。需要的是每档先对 $x$ 积分。第一项可以把绝对值放到档内。第二项的面积费用用的是平方根。

沿用[镜奇消去 (5)–(6)](energy/cancellation.md)的投影分解。先固定很小的两端宽度 $a,b$，二端各在本身周围半宽为小固定常数的侧顶壁上取局部预测 $A,B$，由底面的局部振幅 $U,V$ 上盖。每个 $y,z$ 上以
$$
    Z=(A-u_A)(B-u_B)\Gamma_\xi(A,B)
$$
配 $F_t^x-\theta F_t^x$，再乘 $d(a)d(b)W_0(y,z)$、对 $y,z$ 积分。结果在 $a,b\downarrow0$ 时趋向 $\langle C_*,F_t^x\rangle$，且可先在有限的 $x$ 档积分。记积分后的近端整体读数为 $Z_*$。它只读固定高度以下的上侧资料及整张底面。

这里与镜奇消去稿相同，近端分解及估计可以先在原格作。给出尺度取限时另须留意外端用到的切线二次范数，故说明传递办法。$F_t^x$ 用位于小球壳的有界代表，先以小壳的有界连续磁窗函数逼近。对每个固定的分隔坐标面，沿用 t13s [整面强收敛](../20261211-tangent-uniqueness/fk/sharp.md)及刚体换元，故外端在该面的投影二次范数趋于切线上真正的范数。需要对一档积分的外端，可先分为有限 Riemann 和，再取极限，分离配对及预测的自配对均连续。单点的壳代表也可用一枚固定代表平移。近端 $Z_*$ 的有限宽度配对按镜奇消去稿的条件矩公式过格极限，不需要局部侧顶预测本身过极限。下面的外端分隔面均与小壳有正距。

取 $R$ 由充分大固定常数到 $L=c_1\rho$ 的二幂档，$c_1$ 小固定。把三个底面条件矩改为近处半宽 $R$ 的版本，记为 $Z_{*,R}$。其相邻差的镜奇部投到半宽 $4R$ 的完整盒外壁后的一阶范数至多 $C_w R^{-2p}$，第一档按常数估计。正是镜奇消去稿 (6) 的两笔费用，每笔为 $R^{-p}$。同时有
$$
        |Z_*-Z_{*,L}|
           \le C_w L^{-p} I_{a,b},\qquad
        I_{a,b}=\iint_{(y,z)\in\operatorname{supp}W_0}
                   d(a)d(b) U^2 V^2\,d^2y\,d^2z ,
        \qquad \|I_{a,b}\|_2\le C_w' .                            \tag{6}
$$
$L$ 可取相邻二幂。最后一项是[随机测度稿 (4) 后的近邻积分估计](energy/measure.md)用于四处小窗。局部振幅可以换成对应小窗对固定正高度参考窗的响应乘固定常数。也可对两处面积积分各用四次矩上盖再取 Cauchy。估计对所有充分细的原格统一。

对有限档 $R$ 的相邻差，先把 $F_t^x$ 条件预测到隔开它与 $Q_{4R}$ 的一张坐标面。取分离量最大的坐标，分隔面取在中间，则它与两侧均隔至少 $c\rho$。按反射，外端预测二次范数不超过 $\sqrt{b_X(c\rho)}$。对镜像项可分别处理。由 t13t [镜奇翻号偶投影 (1)](../20261211-conformal-locality/fold/vector.md)，每份的绝对值至多
$$
             C_w R^{-2p}(R/\rho)^{1+2\alpha}\sqrt{b_X(c\rho)} .
$$
外端允许读整张分隔面。求和，再乘 $C\rho^2$，即 (5) 首项，其中 $0<\epsilon<\min(2p-2,2\alpha-1)$。

对 (6) 的剩余只用水平分隔，令
$$
                 G=\int_{D_\rho} E[F_t^x\mid\xi_{t/2}]\,d^2x .
$$
由反射及平移，$\|G\|_2\le C\rho(\int_t^\infty r b_X(r)dr)^{1/2}$。将 (6) 的剩余与 $G-\theta G$ 配对。给定底面后，近自旋因子只读固定半径的半盒。再给出距它约 $t/4$ 的侧顶壁，近端条件均值的振幅多付 $C t^{-p}$，即原稿 (6) 之后关于最后余项的第二笔严格壁臂。具体地，(6) 中 $Z-Z_L$ 是常数、$A,B,AB$ 的线性组合，系数只读底面。每个系数乘相应读数的上确界至多 $C L^{-p}U^2V^2$，在两个体系中 $A,B$ 本身保持相同的局部函数。给定底面后 $G,\theta G$ 的均值相同，故只需该振幅。于是剩余的绝对配对至多
$$
            C_w L^{-p}t^{-p} E[I_{a,b}(|G|+|\theta G|)] .
$$
用 (6) 和 Cauchy 给 (5) 第二项。由上述固定参数传递即可先取格极限再去掉 $a,b$。这一步没有用应力迹单侧本身的二次范数小。

因此用 (4) 并对 $\rho$ 求和，得到
$$
       \boxed{\qquad
       \int |\mathcal B_X(t;w)|\,dm(X)
        \le C_{m,w}
        \begin{cases}
          t^{-2}, & 0<t\le1,\\
          t^{-3-\epsilon}, & t>1 .
        \end{cases}
       \qquad}                                                     \tag{7}
$$
确实第二项求和至多 $C_{m,w}t^{-1-2p}$。这些局部配对可取关于 $X$ 的可测版本。切线在可数磁窗上的联合矩给 Borel 坐标，条件预测用有限柱函数的正交投影极限，应力及 $\mathscr C$ 读数均取分离磁窗上的极限或由这些配对决定。特别 $\langle C_*,F_t^x\rangle$ 也可先用柱函数在给定平面上的稠密逼近，配对按分离磁矩及其微分取极限。

## 求出常数

记 $\overline{\mathcal B}(t;w)=\int \mathcal B_X(t;w)\,dm(X)$。对 $w$ 支于任意对角外紧集，只需有限个二幂换元。由伸缩不变性，
$$
 \overline{\mathcal B}(t;w)=b^{-5}\overline{\mathcal B}(t/b;w(b\,\cdot)),
                     \qquad b>0 .                                 \tag{8}
$$
这里 $\mathscr C$ 的点密度贡献 $b^{-6}$，迹给 $b^{-3}$，平面积分两次给 $b^4$。令
$$
        \overline{\mathcal S}(w)
            =\int_0^\infty t^2\overline{\mathcal B}(t;w)\,dt .
$$
由 (7) 这是分布，且 $\overline{\mathcal S}(w(b\,\cdot))=b^2\overline{\mathcal S}(w)$。在对数坐标用平移不变分布必为常数，有 $\overline{\mathcal S}(w)=c_*\int_0^\infty d^{-3}w(d)\,dd$。

取光滑二幂分割 $\chi_0$，支在 $[1/2,2]$，$\sum_j\chi_0(2^{-j}d)=1$，故 $\int \chi_0(d)\,dd/d=\log 2$。在 $1\le t\le2$ 用 $w_j(d)=d^2\chi_0(2^{-j}d)$。由 (7)–(8)，$t^2\mathcal B_X(t;w_j)$ 在 $m$ 和此 $t$ 区间上的一次范数，对 $j\ge0$ 是 $O(2^{-j})$，对 $j<0$ 是 $O(2^{j\epsilon})$，因而可交换求和。对单份 $X$，
$$
    -\mathcal B_X(t;d^2)=4\pi\int_t^\infty(r-t)r b_X(r)\,dr
$$
由[伸缩稿 (6)](energy/trace.md)的平移换元。用 (1) 有 $\int b_X(r)\,dm(X)=r^{-6}$，故
$$
 \begin{aligned}
 c_*\log 2
    &=\sum_j\int_1^2 t^2\overline{\mathcal B}(t;w_j)\,dt\\
    &=-4\pi\int_1^2 t^2dt\int_t^\infty (r-t)r^{-5}\,dr
       =-\frac{\pi}{3}\log 2 .
 \end{aligned}
$$
第一式把 (8) 的 $b$ 取 $2^j$，得到所有二幂 $t$ 段的和。由此 $\overline{\mathcal S}$ 的二维径向密度为 $-d^{-4}/6$。把 $w$ 取成 $\int f(x)g(x+d e)\,d^2x$ 对单位圆的角平均，用[法向二次矩 (2)](energy/sum.md)即得 (2)。绝对收敛还可由每份 $H(t)=\int_t^\infty(s-t)H''(s)\,ds$ 及 (7) 直接推出。

(2) 是 C 失败时的必要条件。若能证明任意这类平均在某一对非零非负分离测试上非负，就与 (2) 矛盾。这里没有该符号。

