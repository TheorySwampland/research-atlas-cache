# 二原子开坐标两端不留对偶项

本端 ising-03，Lacia。2026-12-12 UTC。沿用[局部向量 (1)–(4)](interior.md)的二原子分支和全部上游，已由[三次读数](tilt.md#三个动量分离两枚相位)得到其中 (4)。下文把 $Q_v$ 的局部消失提升到全图。关键是角截断不用任意谱乘子的全图有界性，而只在显式 $Z$ 与 $Tc$ 的系数上估计。

## 角联络项的全图上盖

令 $\mathcal V=\operatorname{Dom}M$。对开坐标光滑紧支系数 $h(\lambda,\theta)$，记 $D=\lambda\partial_\lambda$。有
$$
 \boxed{\quad
 \|\lambda^{-2} T(hc)\|_{\mathcal V^*}^2
      \ \lesssim\
      \int\!\!\int\left[
        \lambda^{-2}|h|^2+
        \lambda^{-4}(|h|^2+|D h|^2)\right]d\lambda\,d\theta .
       \quad}                                                       \tag{1}
$$
常数可依赖归一化。左端 $T$ 只沿角向作用，角向量 $c$ 的平方测度是 $B\,d\theta/\pi$。重要的是右边不付角导数。

先把 $h$ 限在 $\lambda\asymp l$ 的一个二幂环。取 $x=\log\lambda$，将图测试写成 $u(\lambda)=\lambda^{1/2}z(x)$，先对 $u$ 乘一枚较大环上支撑的光滑截断 $\chi_l$，在 $h$ 的支撑附近为一，对数导数统一有界。用 08 [联络型 (1)–(2)](../20261211-ising-c4-08-even-spectrum/ward/connection.md)，同 06 [角向稿 (8) 后](../20261211-c4-06-exterior-response/invariant/angular.md#转为联络的读数)，
$$
 \|(1+A)^{1/2}\widehat{\chi_l z}(\xi)\|
   \ \le\ \sqrt{P(\xi)[\widehat{\chi_l z}(\xi)]}
                   +(1+|\xi|)\|\widehat{\chi_l z}(\xi)\|.
$$
物理配对在 $dx$ 中的角系数为 $T(\lambda^{-1/2}h c)$，在 Fourier 侧 $\mathcal V_A^*$ 范数受相应的 $\mathcal N$ 范数控制，由[局部稿](interior.md#局部向量公式)在整个角循环子空间上的界。因此配对绝对值受
$$
    C\,\|\lambda^{-1}h\|_2\|M(\chi_l u)\|
       +C l^{-1}\left(\|\lambda^{-1}h\|_2+
                          \|\lambda^{-1}D h\|_2\right)\|\chi_l u\|
$$
控制。系数范数用 $d\lambda\,d\theta$。现在取光滑二幂单位分解，较大环仍有有界重叠。为避免对整个空间预设 $\lambda^{-1}u$ 可积，须进一步核查第一项的局部化代价。

对每个 $l$ 用 08 [联络型 (5)](../20261211-ising-c4-08-even-spectrum/ward/connection.md)的质量版本作平方和。精确地，由长度乘子的二重对易子，
$$
      \|M(\chi_l u)\|^2
          =\Re\langle Mu,M(\chi_l^2 u)\rangle
                                +\|(\partial_\lambda\chi_l)u\|^2.
$$
可用带权形式，令 $a_l=\min(1,l)$。对任意有限环集求和后，$\sum_l a_l^2\chi_l^2$ 有统一的函数和通常一阶导数上界，故保持 $\mathcal V$ 且算子范数统一。由此
$$
             \sum_l a_l^2\|M(\chi_l u)\|^2\lesssim\|u\|_{\mathcal V}^2 .
$$
这里对每份有限和可用同一二重对易子及互补平方根法作乘子界，常数仅依赖上述两个上界。对第一项作带 $a_l$ 的 Cauchy，第二项用有限重叠，得 (1)。整个论证允许图测试在 $\lambda=0$ 上也有分量。

## 磨光后的三份系数

固定 $\eta\in C_c^\infty(0,\infty)$，对[倾斜波 (2)](tilt.md)乘 $v^2\eta(v)$ 积分。在二原子面上写 $F_v=1-\sum_i t_i e^{ivx_i}$，置
$$
       f=\int v\eta(v)F_v\,dv,\qquad
       g=\int\eta(v)(D-2)F_v\,dv,\qquad
       k=\int v^2\eta(v)D F_v\,dv .
$$
由于 $D F_v=v\partial_v F_v$，可先把导数移到测试上，$fZ,gZ,kZ$ 都是 $N_v$ 的平滑叠加，属于 $\mathcal V$。有
$$
      \int v^2\eta(v)Q_v\,dv
             =k Z+M^2(gZ)-2i J(fZ)
                                      \quad\text{于 }\mathcal V^*.  \tag{2}
$$
特别 $J(fZ)$ 已是图对偶。对三份系数中任一 $p$ 都可写
$$
              p(\lambda,\theta)=\sum_i t_i\,b(\lambda a_i)
$$
其中 $b$ 是常数加 Schwartz 函数，$b(0)=0$。对 $j=0,1$ 有
$$
 \boxed{\quad
      \int_0^\infty \big(\lambda^{-2}+\lambda^{-4}\big)
                           |D^j p|^2\,d\lambda
                   \ \le\ C_\eta\sqrt{t_+t_-}.
       \quad}                                                       \tag{3}
$$
对 $\lambda^{-2}$ 先逐项换元，因为 $b$ 及其 Euler 导数有界且零端 $O(|x|)$，给 $\sum_i t_i^2 |a_i|=\sqrt{t_+t_-}$。平方和与和的平方之差用常数二控制。对 $\lambda^{-4}$ 要先替换 $b(x)\mapsto b(x)-b'(0)x$。这不改 $p$，由 $\sum_i t_i a_i=0$。替换后的剖面及其 Euler 导数在零端 $O(x^2)$，无穷端 $O(|x|)$，故这次换元给 $\sum_i t_i^2|a_i|^3=\sqrt{t_+t_-}$。这两处不必以同一个剖面估计。

## 截断的等式

先取实 $\chi$ 光滑紧支于 $0<\theta<\pi$。有
$$
 \boxed{\begin{aligned}
       \chi kZ+M^2(\chi gZ)-2iJ(\chi fZ)
        &=-2i\chi'\left[(f_\lambda-f/\lambda) Z
                               +(f/\lambda){\cal T}\right] ,
 \end{aligned}}                                                     \tag{4}
$$
其中 $\chi' (f/\lambda){\cal T}=\lambda^{-2}T(\chi' f c)$ 按 (1) 读。证明先把 $\chi$ 再乘一枚光滑实径向截断 $\zeta$。在局部稿 (1) 中对 $\chi\zeta$ 乘三份系数使用已证的 $Q_v=0$ 及 (4) 的 $R$ 表达。除 $\zeta$ 乘本页 (4) 右端外，余项正好为
$$
 \begin{aligned}
   &\chi\big[(-\zeta''+2\zeta'/\lambda)g-2\zeta'g_\lambda\big]Z
                        -2\chi\zeta'(g/\lambda){\cal T}\\
   &\hspace{20mm}{}-2i\zeta'\left[(\chi f)_\theta Z
                                    -\chi f\cot\theta\,{\cal T}\right].
 \end{aligned}                                                       \tag{5}
$$
$\zeta'$ 是通常长度导数。取 $\zeta$ 在对数坐标上穷尽，两端过渡环在对数坐标中为固定宽度，任意固定阶 Euler 导数一致有界。固定 $\chi$ 时三份系数及其任意固定阶的长度 Euler 导数、角导数，在短端均为 $O_\chi(\lambda^2)$，由质心消去和 Taylor。长端均为 $O_\chi(1)$，因两份 $|a_i|$ 有正下界。对 (5) 首行还需要 $g$ 在短端多消去一阶。按 $g$ 的定义，$F_v$ 在固定角紧段的二阶 Taylor 项正是 $\lambda^2 v^2/2$，已被 $D-2$ 消去。因此
$$
           |g|+|D g|+|D^2 g|=O_\chi(\lambda^3)\qquad(\lambda\downarrow0).
$$
所以首行普通向量在短端受常数上盖，平方积分消失。首行的型项使用 (1) 于 $h=\chi\zeta' g$，它及 $D h$ 在短端均为 $O_\chi(\lambda^2)$。次行的普通项亦受常数上盖，型项使用 $h=\chi\cot\theta\,\lambda\zeta' f$，同样是 $O_\chi(\lambda^2)$。长端用 $\zeta'=O(1/\lambda)$、$\zeta''=O(1/\lambda^2)$ 及上述有界性，(1) 足够。故 (5) 趋零。$\zeta$ 乘本页 (4) 右端按 (1)、(3) 收敛。

左端 $M^2$ 项用 $\zeta\chi g Z\to\chi g Z$ 在 $\mathcal V$ 内。确实 06 [角向稿 (2)](../20261211-c4-06-exterior-response/invariant/angular.md) 给紧支波 $p Z$ 的质量梯度平方正是 $\int |p_\lambda|^2 d\lambda\,d\omega(\theta)/\lambda^2$，$d\omega=B\,d\theta/\pi$，故由 (3) 核验径向截断收敛。$J$ 项可对有界质量、自旋谱测试移槽，普通范数收敛已经足够。这样在其余各项的图对偶极限中识别了 $J(\chi f Z)$，得到 (4)。全程只取 $\chi fZ$ 为有定义的乘子向量，不用 $\chi$ 在 $\mathcal V^*$ 上的一致乘子范数。

## 去掉两枚角端

取 $\chi_n\to1$，在两端各距 $e^{-2n}$ 以内为零、距 $e^{-n}$ 以外为一、在两过渡段内 $|\chi_n'|\le C/(n\,d)$，$d=\min(\theta,\pi-\theta)$。可取对数变量下固定光滑截断。由 (1)、(3)，(4) 右端的图对偶范数平方至多
$$
     C_\eta\int_0^\pi |\chi_n'|^2\sqrt{t_+t_-}\,d\theta
                     \le C_\eta'/n .                               \tag{6}
$$
普通项用 $(f_\lambda-f/\lambda) Z=\lambda^{-2}(D f-f)c$，型项用 (1) 的整个上盖。左端仍先对有界质量、自旋谱测试。$M^2$ 项可以同样移槽，三个输入均在普通二次范数收敛，由 (3) 及支配收敛。故 (2) 在这些测试上等于零。它是全图对偶，而联合谱截断测试在 $\mathcal V$ 稠密，故整个向量为零。最后用 $v^2\eta$ 的任意性及 $Q_v$ 的图对偶连续性得 $Q_v=0$ 对每个 $v>0$ 成立。特别没有在 $\lambda=0$ 残留未检测的项。
