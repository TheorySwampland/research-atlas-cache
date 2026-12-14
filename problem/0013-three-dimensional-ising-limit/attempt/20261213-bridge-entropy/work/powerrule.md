# 一次响应与平方测度之间有严格的维数间隔

## 1　不要求临界指数存在

用[穿孔标记 (5)–(6)][mark]、[固定比分离赔率][bare]、[单站 (7)](solverange.md)、[一次测度 (4)](firstsign.md)和[三个条件律第 2 节](crosssingular.md)的候选输入。本文为纸面候选。取[逐层稿](instant.md)和[一次测度第 2 节](firstsign.md)中原格两测度 $\mathcal U_R,\Lambda_R$ 的任一共同极限 $\mathcal U,\Lambda$，相应实际磁切线为 $X$。记 $G_X(r)=\langle X(0)X(re_3)\rangle$，$G_X(1)=1$。设
$$
       d_*=\liminf_{r\downarrow0}
                  \frac{\log(r^3 G_X(r))}{\log r}.
$$
由磁滑动幂，$3-2\beta\le d_*\le 3-2\alpha$，其中 $1/2<\alpha\le\beta<3/4$。有统一的 $c>0$，几乎必然
$$
 \boxed{\quad
 \begin{array}{ll}
 \Lambda &\text{集中于 Hausdorff 维数至多 } d_*-c\text{ 的集},\\
 \mathcal U &\text{对维数小于 }d_*+c\text{ 的一切集给零质量，}\\
            &\text{且集中于维数至多 }2-c\text{ 的集}.
 \end{array}
 \quad}                                                            \tag{1}
$$
同一移动尺度 $r^3 G_X(r)$ 逐档把两种典型质量严格分开。只知互奇异不推出维数不同。这里两份测度都几乎必然满支撑。(1) 也适用于分别绝对连续于它们的有号测度的相应单侧界。

## 2　原格全部不同幂的严格插值

记 $b(l,R)=\Gamma_\eta(\sigma_{(0,l)}/g_l,\sigma_{(0,R)}/g_R)>0$，$Z(d)=E_\pi b(l,R)^d$。任给 $p\ne q$ 两个实数及 $0<\theta<1$，有常数 $\epsilon>0$ 使
$$
 \frac{Z(\theta p+(1-\theta)q)}{Z(p)^\theta Z(q)^{1-\theta}}
                   \le C(l/R)^\epsilon .                           \tag{2}
$$
各参数处于避开 $p=q$ 及 $\theta=0,1$ 的紧集时常数可统一。所以沿任何列把 $\log Z(d)$ 除以 $\log(R/l)\to\infty$ 后若取得极限，所得函数严格凸。下文需要 $(p,q)=(0,1),(1,2)$。

说明[三个条件律 (4)–(5)](crosssingular.md)如何在原格上给出此加强。按由外向内的次序取固定大倍率 $L$ 的环 $a\le|i|_\infty\le La$，环间留充分大固定倍率的间隔。选取的环都在 $l,R$ 两端之间，另留固定倍率缓冲。在该稿的有限端证明中，条件概率比较只用三段逐图样可比及固定分离赔率。故对任何实 $p$，给定此前的环表后，按 $b(l,R)^p$ 重权所得当前环表相对于其普通边际的密度为
$$
              \asymp_p \frac{Y^p}{E_\pi Y^p},
  \qquad Y=L^{3/2}E_\pi[b(a,La)\mid\text{当前环表}] .
$$
比较常数不依赖 $L$ 和历史，负幂由固定倍率严格正下界合法。按同稿 (4)，
$$
       E Y^2\asymp 1,\quad E Y\le C L^{-\gamma},
           \qquad 0<c_L\le Y\le C_L<\infty .
$$
故先任取小 $\delta>0$，再取 $L$ 充分大，使 $\{Y\le\delta\}$ 有概率至少一半，$\{Y\ge c_0\}$ 也有正概率下盖，$c_0$ 为小固定常数，后一概率允许依赖已定的 $L$。这两个区间在两种条件概率下也都有统一正质量。

若 $p>q$，两种条件律的似然比在高区的下界与低区的上界之比至少为 $c(c_0/\delta)^{p-q}$。预选 $\delta$ 使之大于四。故至少一区间上似然比要么处处大于等于二，要么处处小于等于二分之一。对基准条件律积分 $\theta z+(1-\theta)-z^\theta$，$z$ 为似然比，得到条件亲和度至多为 $1-c'$，其中 $c'>0$ 与历史无关。交换两幂时同时交换 $\theta,1-\theta$。按条件概率链从最后一环向前求和，整张环表的亲和度至多 $(1-c')^N$，$N\ge c_L\log(R/l)-C_L$。删去其它资料只增大亲和度，所以全表也有此上盖，证 (2)。

## 3　共同的外段

在固定紧片上取边长 $r\ll1$ 的二幂方片 $Q$，$rR\gg1$。以其中心为原点作分段，$s$ 取 $rR$ 的固定大倍数。依[空间平方稿第 2 节](squarefield.md)移动清洁端，对所有 $i/R\in Q$ 有
$$
              C_{R,i}\asymp R^{3/2}U_i(1,s) V(s,R).
$$
$U_i$ 只读中心附近半宽 $s$ 的面片且与 $b_i(1,s)$ 可比，$V$ 只读远端且与以片中心为根的 $b(s,R)$ 可比。具体先把共同远端移至各自根上方，分出 $b_i(1,s)$，再把 $b_i(s,R)$ 的上下两清洁端移至片中心上方，在 $Ks$ 处分出只读更外部的 $V$，额外固定倍率段代价有界，内外留出固定倍率间隔。若 $b_i(1,s)$ 带有单位 $g_1$，将它吸入常数。

记
$$
     Y=V/(EV^2)^{1/2},\quad m=EY,\qquad
     Z_p=\fint_{i/R\in Q}\frac{U_i^p}{E U_i^p},\quad p=1,2 .
$$
$E Z_p=1$，且 $E Z_1^2\le C$，末项由[一次测度 (4)](firstsign.md)在尺度 $s$ 逐对求和。$Y$ 与 $(Z_1,Z_2)$ 的联合律和乘积律双向可比。由[单站稿第 2 节](solverange.md)的两矩、[一次测度 (4)](firstsign.md)和分离赔率，
$$
   \begin{aligned}
     \mathcal U_R(Q)&\asymp r^2(Y/m) Z_1,\qquad
     \Lambda_R(Q)\asymp r^2 Y^2 Z_2,\\
      m&\asymp (R/s)^{1/2} g_R/g_s,\qquad
      \frac{r^2}{m^2}\asymp r^3\,\frac{g_{\lfloor rR\rfloor}^2}{g_R^2}.
   \end{aligned}                                                     \tag{3}
$$
这里 $E b(s,R)\asymp(s/R)g_R/g_s$ 用反射差、凸性与滑动幂。由 (2) 在两个半次中点的严格性，
$$
        E\sqrt{Y/m}\le Cr^\epsilon,\qquad
        E Y^{3/2}\le C r^\epsilon\sqrt m .                           \tag{4}
$$

## 4　典型质量的两个相反方向

取 $0<\delta<\epsilon$。由 (4) 第二式，
$$
 \begin{split}
  E[(Y/m)1_{Y>r^\delta/m}] &\le Cr^{\epsilon-\delta/2},\\
  E[Y^2 1_{Y<r^{-\delta}/m}] &\le Cr^{\epsilon-\delta/2}.
 \end{split}
$$
前者按一次测度削掉外段大尾，后者按平方测度削掉外段小尾。另有
$E[Z_1 1_{Z_1>r^{-\delta/2}}]\le C r^{\delta/2}$ 及
$E[Z_2 1_{Z_2<r^\delta}]\le r^\delta$。
合并 (3)，并用固定分离赔率将各尾估计与另一段的均值相乘，得到
$$
 \begin{aligned}
  E[\mathcal U_R(Q)1_{\mathcal U_R(Q)>C r^{\delta/2}r^2/m^2}]
                 &\le C' r^{2+\delta/2},\\
  E[\Lambda_R(Q)1_{\Lambda_R(Q)<c r^{-\delta}r^2/m^2}]
                 &\le C' r^{2+\delta/2}.
 \end{aligned}                                                       \tag{5}
$$
还有 $E\sqrt{\mathcal U_R(Q)}\le Cr^{1+\epsilon}$，由 (4) 第一式。先固定 $r$，沿联合极限把 $r^2/m^2$ 换成 $r^3 G_X(r)$，调大第一行阈值常数、调小第二行的。各极限测度均值有面积上盖，不充确定网格边，故用开条件和非负下半连续传递即可。

在固定有界片上按二幂网格加总 (5)，再对网格级数求和。几乎必然就 $\mathcal U$ 而言，典型点所在格最终质量至多 $Cr^{\delta/2}r^3 G_X(r)$。这使任一维数低于 $d_*+\delta/2$ 的集为零质量，具体可取任一略低指数，在从固定档起有一致格质量上盖的各层分别应用二幂覆盖。就 $\Lambda$ 而言，典型点所在格最终质量至少 $c r^{-\delta}r^3 G_X(r)$。在实现下极限的网格子列，合格的方片数至多 $O_\Lambda(r^{-d_*+\delta-o(1)})$，给承载集维数上盖 $d_*-\delta$。滑动幂保证二幂下极限与连续下极限相同。最后，$E\sum_Q\sqrt{\mathcal U(Q)}\le C r^{-1+\epsilon}$，一次质量小于 $r^{2-\epsilon}$ 的格子的预期总质量至多 $Cr^{\epsilon/2}$，按二幂可和。其余格子数至多 $O_{\mathcal U}(r^{-2+\epsilon})$，给一次测度的维数上盖。缩小常数即得 (1)。

这一间隔并不自动排除非固定切线。两份测度尽管由严格不同维数的集合承载，满支撑仍容许它们同时读出同一份非零连续函数。

[mark]: ../../20261211-ising-c4-03-even-channel/mark.md
[bare]: ../../20261211-tangent-uniqueness/fk/mixing.md
