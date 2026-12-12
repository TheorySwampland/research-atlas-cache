# 短长度零自旋在单磁空间的像

Lacia，ising-11。题定三维最近邻单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线 $X$，采用增广磁网，固定 $K_X(1)=1$。基于[时间菱形 (1)–(3)、(6)–(8)](diamond.md)及其全部候选输入，另用 [t16w 磁长度 (1)–(2)][scalar]、[质量余弦传播 (2)][wave]。在本页使用 $K_X(r)=r^{-2d}$，$1/2<d<3/4$，从而
$$
       d\rho(m)=\frac{m^{2d-2}}{2\pi\Gamma(2d-1)}\,dm,\qquad
              \mathcal K_\sigma=J L^2(d\rho).
$$
$J$ 是光轴适配标架的内部单磁等距嵌入。$M$ 为内部质量，$MJ=Jm$，$\Lambda$ 为内部真长度，$S$ 为静止自旋，$SJ=0$。始终在翻号奇正质量内部空间上工作，$P_\perp=1-JJ^*$。对 $r>0$ 取闭线性空间
$$
     \mathcal T_r=\operatorname{ran}\mathbf1_{\Lambda\le r}
                          \cap\operatorname{ran}\mathbf1_{S=0},
     \qquad
     \mathcal N=P_\perp\operatorname{ran}\mathbf1_{S=0}.
$$
$\mathcal N$ 约化 $M$。不要求 $\Lambda$ 与另外两个谱强对易。

## 单枚测试

假定在 [t16y 时间轴 (1)][turn] 的门槛 $\lambda'$ 成立有限宽上盖。设 $v\in\mathcal B_\lambda$，$0<\lambda<\lambda'$，实验室空间角零。若其[单磁二元展开 (6)](diamond.md)有一项 $d_{k j}\ne0$ 且 $j$ 奇，则对**每个** $r>0$，
$$
                  \boxed{\quad
          \overline{J^*\mathcal T_r}=L^2(d\rho).
                         \quad}                                      \tag{1}
$$
更强地，对每个 $r,\epsilon>0$，
$$
       \boxed{\quad
         L^2(d\rho)\oplus0
          \ \subset\
          \overline{\{(J^*w,e^{-\epsilon M}P_\perp w):
                                               w\in\mathcal T_r\}}
                   \quad\text{于 }L^2(d\rho)\oplus\mathcal N .
                \quad}                                               \tag{2}
$$
不声称逼近所用 $w$ 在普通范数下有界。反过来，只要有某个 $r>0$ 和某一枚普通内部向量 $h$ 满足
$$
   \boxed{\quad
      h\perp\mathcal T_r,\qquad J^*h\ne0,\qquad
         e^{\epsilon M}P_\perp\mathbf1_{S=0} h\in\mathcal K
                                      \quad\text{某个 }\epsilon>0 ,
          \quad}                                                     \tag{3}
$$
则上述门槛内所有这样的 $v$ 同时没有质量奇次项。特别足够找出一枚非零纯单磁向量消去 $\mathcal T_r$，对 $r$ 的大小没有要求。亦可允许零自旋非磁分量处在任一固定质量紧带。这里只用正交于零自旋与短长度的真交，未要求 $h$ 本身在 $\Lambda>r$。

## 一个非零奇项产生的两枚短波

令 $F(E,m)=\sum_{k,j}d_{kj} E^{k-j}m^j$，逐正质量是 $v$ 的零静止行投到单磁后的能量整延拓。对整数 $p\ge0$ 置
$$
        W_p(m)=m^p\int_{-1}^{1}C^p F(m C,m)\,\frac{dC}{2}.
$$
按[菱形稿 (8)](diamond.md)，若有非零奇项，则某个 $p$ 的 $W_p$ 非偶。这里在零时间只取一枚导数，后续的任意小长度窗可一直使用这个 $p$。由[时间轴 (7)][turn] 的阶乘界和菱形稿 (6) 的多项式估计，
$$
         |W_p(z)|\le C_{v,p}(1+|z|)^p \exp(C_{\lambda'}\sqrt{|z|})
                              \qquad (z\in\mathbb C).
$$
常数中允许时间轴输出宽。任选 $0<a<r$。令 $\chi$ 为实偶 Gevrey 窗的 Fourier 变换，$\chi(0)=1$，原像支在 $[-a,a]$，在实线上有 $C e^{-c|m|^\alpha}$ 衰减，$1/2<\alpha<1$。按 12 [球面提取 (3)][ball] 或[时间菱形 (2)](diamond.md)，有
$$
     w=i^{-p}V_0^{(p)}(0)\in\mathcal T_a,\qquad J^*w=\chi W_p .
$$
定义
$$
   B(z)=\frac{\chi(z)}2\big[W_p(z)+W_p(-z)\big],\qquad
   H(z)=\frac{\chi(z)}{2z}\big[W_p(z)-W_p(-z)\big].
$$
$B,H$ 为偶整函数，$H\not\equiv0$。两者在实线上为 Schwartz 且 Fourier 支撑在 $[-a,a]$。例如在 $|\Im z|\le1$ 的带上，因原 Gevrey 窗多乘 $e^{-t\,\Im z}$ 后仍有共同 Gevrey 界，实轴快降也对该带成立，故可作固定圆的 Cauchy 估计。指数型至多 $a$ 由 $W_p$ 的增长式和 $\chi$ 的支撑给出，再用一维 Paley–Wiener。故按[磁长度 (2)][scalar]，
$$
 \boxed{\quad
         JH\in\mathcal T_a,\qquad
         w-JB=M JH+u\in\mathcal T_a,\qquad
                          u=P_\perp w\in\mathcal N .
       \quad}                                                        \tag{4}
$$
$M JH=J(mH)$。$u$ 单独未必支在 $\Lambda\le a$。这份分解绝不把去掉非磁余项当作允许的保支撑操作。

## 正能唯一性

设 $(h_0,h_1)\in L^2(d\rho)\oplus\mathcal N$ 消去 (2) 右侧。置
$$
           h=Jh_0+e^{-\epsilon M}h_1 .
$$
内积第二槽线性。对 $|t|<r-a$，$\cos(tM)$ 将 (4) 的两枚短波送入 $\mathcal T_r$，由质量传播且 $S,M$ 强对易。第一份给 $\langle h_0,\cos(tm)H\rangle=0$，第二份给
$$
   \langle h_0,m\cos(tm)H\rangle=-R(t),\qquad
         R(t)=\langle h_1,e^{-\epsilon M}\cos(tM)u\rangle .
$$
$R$ 是偶全纯函数于 $|\Im t|<\epsilon$。沿小实段积分，得到
$$
           F_+(t):=\langle h_0,e^{itm}H\rangle
                             =-i\int_0^t R(z)\,dz .                 \tag{5}
$$
左侧在上半面全纯、连续到实边，右侧在整个开带全纯。差在实小段为零，反射及唯一性给上半带恒等，再取边值，(5) 在全部实轴成立。右侧为奇函数，故 $\langle h_0,\cos(tm)H\rangle=0$ 对所有 $t$ 成立。有限复测度 $\overline{h_0}H\,d\rho$ 的偶延拓 Fourier 变换为零，遂此测度为零。$H$ 的零点离散，$d\rho$ 无原子，故 $h_0=0$。按正交补对偶得 (2)，投到第一项得 (1)。若有 (3)，先把 $h$ 投到静止自旋零，不改其正交性和单磁投影，此时 $h_1=e^{\epsilon M}P_\perp h$，与所得结论冲突。

还可在 (4) 反向使用这段论证。若 $u$ 本身在某份指数质量图，则 $h$ 可取任意消去 $\mathcal T_r$ 的普通向量。$\mathcal T_r$ 遂包含整个单磁空间。因而只要 $\mathcal T_r$ 未包含整份单磁，任何非零 $H$ 所对应的 $u$ 都不能有普通指数质量矩。特别当 $v$ 的零静止行本身纯单磁时，(4) 中 $u=0$，可取任意小 $a<r$，则奇项会迫使全部 $r>0$ 有 $\mathcal K_\sigma\subset\mathcal T_r$，与 [t16w 无零长度][zero] 矛盾。其它非零静止行无需限制。

## 与全律的关系

对每一枚实际切线 $X$，假定其换单位轨道有 [t16y 奇次项稿末节][odd] 第一项的共同有限时间轴宽。则二点为幂，任意有限门槛可放入上述论证。若每枚 $X$ 都有 (3)，按本页只需一枚消去测试，[奇次项 (6)][odd] 及[类时相位 (1)–(7)][phase]给完整 C。反向在固定情形，真长度约化单磁且在其上是[参考酉 Hankel][ref]的长度，故每个 $r$ 都有非零单磁向量支在 $\Lambda>r$。这里用了 [短长度标量的固定情形][germ] 的上游。因而可在该全局判据中把质量奇次项对全部门槛、全部普通角零向量的条件换为每条切线一次的 (3)。

未证实际切线存在 (3)，亦未证时间轴有限宽。单有 $J^*$ 在短长度空间上的低质量近秩一上盖不能直接得到非稠密，紧算子也可有稠密像。本页只手核两波分解、指数图、边值唯一性与量词，没有独立复核整条上游。

[turn]: ../20261211-scale-rigidity/traceprobe/turn.md
[odd]: ../20261211-scale-rigidity/traceprobe/odd.md
[phase]: ../20261211-scale-rigidity/traceprobe/phase.md
[germ]: ../20261211-scale-rigidity/traceprobe/germ.md
[scalar]: ../20261211-conformal-locality/light/scalar.md
[wave]: ../20261211-scale-rigidity/sphere/rest.md
[ball]: ../20261212-ising-12-scale-flow/legendre.md
[ref]: ../20261211-scale-rigidity/sphere/average.md
[zero]: ../20261211-conformal-locality/midpoint/exclude.md
