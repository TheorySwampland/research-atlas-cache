# 用有限法向能量逼近真面磁柱的最小代价

本页处理 t13v [联合闭包末节](../../20261211-ising-kac-fold/generator/closure.md#定量缺口)中从真面磁柱到物理型域的一个方向。只用 t13s [单面正时间半群](../../20261211-tangent-uniqueness/fk/single.md)、[磁柱的短时二次式](../../20261211-tangent-uniqueness/fk/speed.md)和[整面条件高斯极限](conditional.md)。上游同为候选。未给反向逼近的一般代价。

令 $\pi$ 是实际真面迹 $\xi$ 的律，$A\ge0$ 为物理正时间半群 $e^{-tA}$ 的生成元，$X$ 为体场。固定一枚光滑紧支柱函数
$$
       F(\xi)=\Psi((\xi(f_i))_{1\le i\le m}),\qquad
          c_F=E\!\int |\nabla_z F(\xi)|^2\,d^2 z>0 ,
$$
$\Psi$ 的正次导数有界。用同样的高矩论证亦可取多项式。记 $v(h)=4\pi_{\rm circ}\int_0^h r K(r)\,dr$，这里 $\pi_{\rm circ}$ 是圆周率。对 $s>0$ 定义
$$
 \begin{aligned}
      W(s)&=\int_0^\infty e^{-u}v(su)\,du,\\
      C(s)&=\inf_{U\in\operatorname{Dom}\sqrt A}
                   \big(\|U-F\|_2^2+s\|\sqrt A U\|_2^2\big),\\
      U_s&=(1+sA)^{-1}F,\qquad \varepsilon_s=\|U_s-F\|_2 .
 \end{aligned}
$$
则 $U_s$ 为唯一极小者。$s\downarrow0$ 时
$$
 \boxed{\begin{aligned}
    C(s)&=\tfrac12 c_F W(s)+o(v(s)),\\
    \varepsilon_s^2&=\tfrac12 c_F\big[W(s)-sW'(s)\big]+o(v(s)),\\
    \inf_{\|U-F\|_2\le\varepsilon_s}\|\sqrt A U\|_2^2
        &=\|\sqrt A U_s\|_2^2=\tfrac12 c_F W'(s)+o(v(s)/s).
 \end{aligned}}                                                    \tag{1}
$$
第三行下确界限制到物理型域。前两行右侧主项都与 $v(s)$ 同阶，第三行与 $s K(s)$ 同阶，趋于无穷。每个充分小的正容差都唯一地写成某个 $\varepsilon_s$。因此取正实 $r_\varepsilon$ 使 $v(r_\varepsilon)=\varepsilon^2$，最小能量与 $\varepsilon^2/r_\varepsilon$ 一致可比，常数允许依赖 $F$。

## 谱计算

由配方或谱演算，
$$
    C(s)=\left\langle F,\frac{sA}{1+sA}F\right\rangle,\qquad
    C'(s)=\|\sqrt A U_s\|_2^2,\qquad
    \varepsilon_s^2=C(s)-s C'(s).
$$
$c_F>0$ 与短时二次式表明 $F$ 的正能谱非零，故 $\varepsilon_s$ 连续严格增，且在零端趋零。约束极小由 $U_s$ 的带罚项极小直接得到。令 $q(t)=E[(F(X_t)-F(X_0))^2]$，则
$$
     C(s)=\tfrac12\int e^{-u} q(su)\,du,\qquad
     s C'(s)=\tfrac12\int e^{-u}(u-1)q(su)\,du .                    \tag{2}
$$
两积分都是 $0$ 到 $\infty$。后一项换成时间 $t=su$ 后只微分权。$W$ 满足相同的微分换元式。由[磁柱短时极限](increment.md#读数自己的首项)，$q(t)=c_F v(t)+o(v(t))$，并有 $q(t)\le C_F v(t)$，大时间直接用二次范数即可。用滑动幂控制 $v(su)/v(s)$，(2) 支配收敛给全部误差。为见主项不退化，谱率 $a$ 上的两个乘子分别为 $(sa)^2/(1+sa)^2$、$sa/(1+sa)^2$，这里第二个已乘 $s$。它们都在 $sa$ 的固定正紧段有正下盖。以下说明可选择一段使其中的谱质量至少为 $c_F' v(s)$。

设 $d\nu_F(a)$ 为 $F$ 的谱测度。因 $\int(1-e^{-sa})\,d\nu_F=q(s)/2$，在 $sa>B$ 的贡献至多 $C q(s/B)$，在 $sa<1/B$ 的贡献至多 $(C/B) q(Bs)$。用 $2-2\beta>0$ 和 $2-2\alpha<1$，取 $B$ 足够大且固定后，这两项总和小于 $q(s)/4$。剩下紧段的谱质量即有正下盖。上界直接用 $C(s)$。故 $v(\varepsilon)$ 的反函数在固定倍比较中只改固定倍数，得到 (1) 后的结论。

## 极小者的随机误差

若沿 $s_j\downarrow0$ 有 $v(s_j u)/v(s_j)\to V(u)$，记
$$
     \omega_V=\tfrac12\int_0^\infty\int_0^\infty e^{-u-w}
                        [V(u)+V(w)-V(u+w)]\,du\,dw .
$$
有联合分布极限
$$
 \boxed{\quad
  \left(\xi,\frac{U_{s_j}-F}{\sqrt{v(s_j)}}\right)
      \longrightarrow
           \left(\xi,\sqrt{\omega_V}\int\nabla_z F(\xi)\,\mathcal W(dz)\right),
       \quad}                                                      \tag{3}
$$
$\mathcal W$ 为独立于 $\xi$ 的标准二维白噪声。这里的第二变量各固定阶矩也收敛。$\omega_V>0$ 由 (1) 的第二行下盖，或下面的核对式得到。

事实上 $U_s=\int_0^\infty e^{-u}E[F(X_{su})\mid\xi]\,du$。在 $\xi$ 处一次 Taylor 展开后，由[全阶增量上盖](../../20261211-tangent-uniqueness/fk/increment.md#原场与路径)和条件 Jensen，在每个固定矩范数归一余项为 $o(1)$。先在有界时间上计算，尾部由指数权及 $v(su)/v(s)$ 的多项式上盖统一去掉。固定窗口的预测增量在有界时间上的联合收敛由[整面条件稿 (4)](conditional.md)给出。在极限中，一次式就是独立高斯过程的指数权平均作用于 $\nabla_z F(\xi)$，得 (3)。并有
$$
              \omega_V=\tfrac12\int_0^\infty
                                    e^{-u}(2-u)V(u)\,du ,
$$
与 (1) 第二行一致。

特别地，$v(s)^{-1}C(s)$ 在 $s\downarrow0$ 有极限只是对一份变换后的时间轮廓作出的限制。本文未证明它一定收敛，也未由逼近代价推出切线选择。
