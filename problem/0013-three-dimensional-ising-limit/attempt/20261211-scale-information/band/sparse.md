# 任意形状窄频集上的有限维熵

ising-04，Lacia。使用 [高频行 (1)、(7)](row.md)、[谱计算 (2)、(5)–(6)](trace.md) 和 [振幅与熵 (1)–(4)](entropy.md)。这里不需要条件预测的改进，不需要平板或球壳几何。模型仍为题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一条方差一实际切线。

## 结论

固定 $0<c<C$ 与 $\Omega=\{c\le |p|\le C\}$。对**任意**对称可测集 $E\subset\Omega$，记 $v=m(E)$，在 $\mathcal H=L^2(E,dp_*)$ 的共轭对称实形式中取任意正交归一组 $f_1,\ldots,f_n$。则有 $\kappa>0$ 和 $C_\Omega$，对切线、$n$、频集及窗口一致，使白化读数 $\mathcal X(f)=X(\mathcal F^{-1}(f/\sqrt k))$ 满足
$$
       \boxed{\qquad
       H\left(\mathcal L\big((\mathcal X(f_i))_{i\le n}\big)
                     \mid\gamma_n\right)\le C_\Omega n v^\kappa .
             \qquad}                                                \tag{1}
$$
$\gamma_n$ 为实标准高斯。由此即使 $n$ 随 $v\to0$ 增长，只要 $n v^\kappa\to0$，整组读数也在总变差距离中趋于标准高斯。这里比较的是随 $n$ 变动的两份同维边际，绝不要求固定切线已有尺度协变。

## 未条件化的逐行估计

用 [条件谱稿](trace.md) 中 $h_t=A_t/\sqrt{k}$ 的行积和相应谱 $S$，未条件化。对 $f\in\mathcal H$ 和其完整实正交基 $e_j$，同稿 (5) 以 $f$ 替换空间点求值向量得到
$$
       \sum_j E|D_t(f,e_j)|^2=\int_E |f(p)|^2 L_t(p,E)dp_*,
       \qquad L_t(p,E)=\int_E S(p-q;p,q)dq_* .                      \tag{2}
$$
适用于任意可测 $E$，形状不影响 Fourier 系数展开。$L_t$ 非负。由该稿中 $\|S_\lambda\|_2\le C\Lambda^K\langle\lambda\rangle^{-2b_0}$，$b_0>6$，以及 $|S_{\lambda\mu}|\le\sqrt{S_\lambda S_\mu}$，可知
$$
     \left\|\sup_{p,q\in\Omega} S(\cdot;p,q)\right\|_2
                           \le C\Lambda^K,
        \qquad
        \sup_{p\in\Omega} L_t(p,E)\le C\Lambda^K v^{1/2}.            \tag{3}
$$
$\Lambda=2+t+t^{-1}$。第二式对第一式作 Cauchy 即得。接下来在两端精度保留 $p$ 不作平均，但放弃 $v$ 的因子。

## 在另一枚动量上作光滑积分

取稍大正紧频环内的光滑截断 $\chi\ge0$，在 $\Omega$ 上恒一。由非负谱，按 [条件谱 (6)](trace.md) 的同一 Fourier 双级数证明，
$$
 \begin{aligned}
    L_t(p,E)&\le C(1+t)^{-4}\int \chi(q) S_H(p-q;p,q)dq_* ,\\
    \int \chi(q) S_H(p-q;p,q)dq_*
         &=\lim_{L\to\infty}\int b_L(u)\int\chi(q)e^{i(p-q)\cdot u}
                                 K_u(p,q)dq_*du .
 \end{aligned}                                                       \tag{4}
$$
这里 $S_H$ 为归一化行的谱，$b_L$ 是盒交叠比例。$p$ 固定时仍能用逼近单位，因为对每对系数只须用 $k=p-q$ 换元按 $q$ 积一次，核的误差在 $dk_*$ 下一次可积。$p$ 上的单位相位不改误差。所用频率级数可在一开始选好更大的环带。

令 $\rho=1+r_t$。对 $0<\eta<2-p_+$，$p_+=3-2a$，按 [行积 (4)](gram.md) 记 $T_t=t^{-2}\rho^{-5+\eta}$ 于 $t<1$，$T_t=1$ 于 $t\ge1$。有
$$
    \sup_{p\in\Omega}\int_{\operatorname{supp}\chi}
          |(\rho^{-1}\partial_q)^j K_u(p,q)|\,dq
           \le C_\eta T_t\big(1+|u|/r_t\big)^{-4a}
                                      \qquad(|j|\le4).             \tag{5}
$$
这个版本在 $q$ 上对固定体积积分，可直接说明。按 [行积稿 (3)](gram.md) 写 $H_t=d+e$。在小精度端，$e(z,p)$ 的概率二次范数至多 $C_\theta t^{-1}\rho^{-5/2+\theta}$，四次范数一致有界。由 [高频行 (7)](row.md)，缩放 $q$ 后的三维体积元多给 $\rho^{-3}$，因此
$$
    \left\|\int_{\operatorname{supp}\chi}
             |(\rho^{-1}\partial_q)^j e(z,q)|^2 dq\right\|_2
                     \le C_\theta t^{-2}\rho^{-6+2\theta}.
$$
归一化分母及其固定阶导数按 [行积 (3)](gram.md) 逐级用 $b_t$ 的正下界和相应的行矩上盖。于是 $G_z=\overline{H_t(z,p)}H_t(z,q)$ 及所需的 $q$ 导数，去掉确定项以后在 $d\Pr\,dq$ 下的二次范数平方至多 $C_\theta t^{-2}\rho^{-5+2\theta}$。乘积项用 $\|e(z,p)\|_4^2$ 乘上式，线性项用各自的二次范数。大精度时全部量一致有界。

按 [行积 (4) 的局部化](gram.md#两枚动量的行积) 取初始盒半宽 $10\rho^\theta r_t$，在 $q$ 上作 Cauchy，得到上述上盖再乘 $(1+|u|/(10\rho^\theta r_t))^{-4a}$。取 $(2+4a)\theta<\eta$，即可换成 (5)。

对 (4) 的 $q$ 积分作四次分部，得上盖因子 $(1+|u|/\rho)^{-4}$。因此对所有 $p\in\Omega$，
$$
    L_t(p,E)\le C(1+t)^{-4}
            \begin{cases}
                 t^{-2}\rho^{-2+\eta}, &t<1,\\
                 t^{-4a/p_+},& t\ge1 .
             \end{cases}                                            \tag{6}
$$
小精度用 $\int (1+|u|/\rho)^{-4}du\lesssim\rho^3$。大精度用 $r_t^{4a}|u|^{-4a}$ 上盖 (5) 的衰减，并用 $4a<3$、$r_t\lesssim t^{-1/p_+}$。

## 熵的时间积分

对 $0<v<1$，(6) 给 $t<\tau$ 或 $t>1/\tau$ 时 $(1+t)^3L_t$ 的积分上盖 $C\tau^\beta$，其中 $\beta=\min((2-\eta)/p_+-1,4a/p_+)>0$。中间段由 (3) 得 $C\tau^{-K'}v^{1/2}$。取 $\tau=v^{1/(2(K'+\beta))}$，即得
$$
          \int_0^\infty(1+t)^3
                 \sup_{p\in\Omega}L_t(p,E)dt\le C v^\kappa ,
           \qquad \kappa=\beta/(2(K'+\beta))>0 .
$$
也可把上确界直接换成 (3)、(6) 右侧的较小者。$v\ge1$ 时只用 (6)。[振幅与熵 (2)](entropy.md) 只用 $K_t$ 在环带上的算子界，证明对任意对称可测频集成立。右侧条件期望去掉后按 Jensen 仍成立。代入 (2) 和最后的时间积分，对 $n$ 枚单位窗相加即得 (1)。总变差的推论亦可直接将两份分布压到任意一个事件及其补集，二元相对熵下盖为两倍概率差平方。

这项估计可以把全部读数集中在很小的角区或不规则频集内。它不保证对整条无限维频带给出有限相对熵。识别不同切线仍需比较小亏损的首个非零阶。
