# 对照算子的临界负阶范数

ising-max-03，Lacia。2026-12-12 UTC。固定题定磁实际切线的一份磁权。沿用 t16w [全质量对照 (1)][column]（Git blob `b8b5818a69de`）、t16x [齐次波与正长度带 (3)–(5)][kernel]（`86930640a6de`）及 08 [联络型 (1)–(2)][connection]（`c47d8c16ed12`）的候选前提。内积右线性。本页不限制静止自旋。使用一份直积分的完整内部质量 $M$ 和真实长度 $\Lambda$。

## 一份等价范数

在 $x=\log M,\ y=\log\Lambda$ 的 Lebesgue 表示，角重数为 $\mathcal E,\mathcal N$。用 $\mathsf S(z):\mathcal E\to\mathcal V^*$ 表质量至长度的 Mellin 对照，$\mathcal V=\operatorname{Dom}\sqrt A$。记
$$
         z=t+i\sigma,\quad 0<\sigma_0\le\sigma\le\sigma_1<1,\qquad
         P(t)=A+2t C+t^2 I\ge0 .
$$
$P(t)$ 为实频率的闭型所定的自伴算子。有 $\sqrt{P(t)}$ 的型域等于 $\mathcal V$。质量坐标下令
$$
           w_v(x)=e^{-izx}v,\quad
         \|w_v\|_{-1}=\|(1+M^2)^{-1/2}w_v\|\asymp\|v\|
                   \qquad (v\in\mathcal E).
$$
给定固定 $a>0$，取
$$
       N_a(w)=
          \sup\left\{|\langle u,w\rangle|:
          \operatorname{supp}_\Lambda u\Subset(a,\infty),\
                     \|u\|^2+\|Mu\|^2\le1\right\} .
$$
则
$$
      \boxed{\quad
       N_a(w_v)\asymp
        \|(1+P(t))^{-\sigma/2}\mathsf S(t+i\sigma)v\|
                           \le C\|v\| .
           \quad}                                                   \tag{1}
$$
常数只看 $a,\sigma_0,\sigma_1$。尤其对**全部实部**统一。中间算子起初只按对偶谱截断读，证明同时得到其有界性。若 $t$ 留在紧段，可用 $1+A$ 的同阶负图。证明末尾还给出只用 $1+A$ 时增长的次数。

## 分壳测量

记 $d=\mathsf S(z)v$。t16x (4) 按张量和再依其图稠密性给
$$
          \langle u,w_v\rangle
              =\left\langle\int e^{-ity-\sigma y}
                           u_\Lambda(y)\,dy,\ d\right\rangle .
                                                                    \tag{2}
$$
以下也验证积分取值于 $\mathcal V$。把 $u$ 限在 $|y-l|<2$，$l$ 为整数。取 $b(y)=e^{-y}u_\Lambda(y)$，则 $\|Mu\|^2$ 为 08 联络型 $\int\|\sqrt{P(p)}\widehat b(p)\|^2dp/(2\pi)$。由联络 (2) 或型的非负二次式，
$$
      \|\sqrt{P(t)}n\|
             \le \|\sqrt{P(p)}n\|+|p-t|\,\|n\|\qquad(n\in\mathcal V).
$$
以 $n_l=\int e^{-ity} e^{-\sigma(y-l)}u_\Lambda(y)dy$，得到
$$
      \|n_l\|^2+e^{-2l}\|\sqrt{P(t)}n_l\|^2
                      \le C(\|u\|^2+\|Mu\|^2).                     \tag{3}
$$
具体把 $e^{-l}n_l$ 写作 $b$ 乘一枚 $e^{(1-\sigma)(y-l)}$ 的固定平滑截断后取频率 $t$。卷积核按 $p-t$ 有任意快降，以上式及 Cauchy 即得。此处无须 $b$ 自身有一次普通导数，取谱截断和闭性即可定义积分。因 $\operatorname{Dom}\sqrt{P(t)}=\mathcal V$，(2) 从张量推广至整个壳内质量型域。

反向，对任意 $n\in\mathcal V$，取 $u_\Lambda(y)=e^{ity} \chi(y-l)n$，$\chi$ 是固定非负非零光滑窗，支在 $(-1/4,1/4)$。则 $n_l=c_\sigma n$，$c_\sigma$ 有共同正下界，且
$$
    \|u\|^2+\|Mu\|^2
                   \le C(\|n\|^2+e^{-2l}\|\sqrt{P(t)}n\|^2)
$$
由同一个型不等式交换 $p,t$ 得出。故每个长度壳对 (2) 的反对偶范数，与
$$
                 e^{-\sigma l}\|(1+e^{-2l}P(t))^{-1/2}d\|
$$
可比。上盖用宽壳，下盖只用窄壳。

## 合并

上盖取有界重叠的单位光滑分割。各片 $\|u_l\|^2+\|Mu_l\|^2$ 之和至多为原图范数平方的固定倍，常数允许依赖 $a$。例如由有界长度乘子的二重对易子，先取平方和为一的分割，再额外乘上分割一次得到普通和分割；在 $\Lambda>a$ 上各窗关于真长度的导数至多 $C/a$ 且重叠有界。等价地在 08 联络型中有相同的平方分割式，代价是 $\sum|\chi_l'(y)|^2|e^{-y}u_\Lambda|^2$。下盖取所有窄壳已在 $\Lambda>a$ 的整数 $l$，不同壳的图内积为零，由型的异带局域性。对每个有限壳集作 Hilbert 直和对偶后增大。故上下界仅需以不同固定 $l_0$ 计算
$$
           \sum_{l\ge l_0}
               \frac{e^{-2\sigma l}}{1+e^{-2l}p}
                         \asymp_{l_0,\sigma_0,\sigma_1}(1+p)^{-\sigma}
                          \qquad(p\ge0).
$$
在 $e^{2l}\asymp1+p$ 分开求两段几何和即可。对 $P(t)$ 谱积分得 (1)。此处若改成整整负一阶，反向比较在大 $p$ 一般不成立。

最后由 $1+P(t)\le C(1+t^2)(1+A)$ 及反向交换的型界，正阶至一的比较用 $(1+x)^{-1}$ 单调及其正积分表示即可，故将 (1) 的 $P(t)$ 换成 $A$ 至多在上下两端各付 $C(1+|t|)^\sigma$。这份实部损失没有加在 (1) 本身。

[column]: ../../20261211-conformal-locality/midpoint/column.md
[kernel]: ../../20261211-ising-kac-fold/mellin/kernel.md
[connection]: ../../20261211-ising-c4-08-even-spectrum/ward/connection.md
