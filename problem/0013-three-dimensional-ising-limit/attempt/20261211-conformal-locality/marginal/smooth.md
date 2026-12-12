# 单磁长度平方压缩的高质量带

固定任意实际切线，采用[质量留隙 (1)–(4)](resonance.md)、[磁谱反演 (3)–(7)](../light/wave.md)、[内部长度型](../../20261211-ising-c4-02-entropy/review/internal.md)、[单磁质量 (1)–(3)](../light/scalar.md)及其候选前提。仍记 $J_X$ 为磁质量嵌入，$\Lambda$ 为真长度，$N$ 为磁质量。下文 $a$ 表正热时，并非光向动量。置
$$
    A=J_X^*\Lambda^2 J_X,\qquad h_a=A e^{-aN^2}.
$$
使用 $d\rho_X(N)$，不把 $A$ 看成乘法算子。

## 结论

有 $\kappa>0$，使得对每个实 $a>0$，
$$
      \boxed{\qquad
           h_a\in\operatorname{Dom}N^{1+\kappa}
                           \quad\text{于 }L^2(\rho_X) .
      \qquad}                                                       \tag{1}
$$
$\kappa$ 及 $a$ 在正紧段上的图上盖可对切线一致。对一个显式测试族还有任意 $p<2-\beta$ 的图上盖，见 (4)。$\beta<3/4$ 是滑动磁上幂。这里得到的是**压缩到磁标签**后的质量正则性。

## 原有的一阶

对 $\Re a>0$ 有 $\|Nh_a\|\le\|M\Lambda^2J_X e^{-aN^2}\|$，其中 $M$ 是内部质量。右端在每个闭内扇区至多按 $|a|+|a|^{-1}$ 的固定次幂增长。确实，令 $v=J_X e^{-aN^2}$，由长度支撑和 Gaussian 的余弦分片，$\|\Lambda^j v\|$ 对任意固定整数 $j\ge0$ 有此种上盖，$\|M^2 v\|$ 同样可控。对 $U=\Lambda^2$ 取光滑截断，由[长度乘子 (3)](../midpoint/arc.md#乘子的图估计)的内部部分，
$$
          \|M U v\|^2=\Re\langle M^2 v,U^2v\rangle+
                                        4\|\Lambda v\|^2 .
$$
这里的等式可先对 $U_L=\Lambda^2\chi(\Lambda^2/L)$ 使用，导数项换为 $4\Lambda^2|\partial_{\Lambda^2}U_L|^2$ 的期望。对两截断之差用同式及支配收敛即得所列等式。$J_X$ 交织质量乘法，故得首项不等式。$\Lambda^2 v$ 对 $a$ 在开右半平面全纯，按相同分片局部一致收敛即可。特别对 $P_R=\mathbf1_{\{R\le N\le 2R\}}$，
$$
             \|P_R h_a\|\le C R^{-1}
                         (|a|+|a|^{-1})^m                          \tag{2}
$$
在每个上述扇区成立。下文用此式处理恢复多项式的余项。

## 带权平均

取非负非零 $\chi_1,\chi_2\in C_c^\infty(1,2)$，置
$$
     Z(a)=a^{-1/2}\int\!\!\int
       e^{-u a-v/a}\chi_1(u)\chi_2(v)\,du\,dv .
$$
允许两窗换成任意固定支在正紧段的光滑函数。给定 $0<\varepsilon<1-\beta$，对 $1\le n\le \log R,\ 0\le j\le n$ 有
$$
   \left\|P_R\int_0^\infty e^{-(n+j)a-n/a}\,Z(a) h_a\,da\right\|
                 \le C_\varepsilon R^{\beta-2+\varepsilon}(1+n)^m .
                                                                    \tag{3}
$$
同样可取 $n=j=0$，于是对 $p<2-\beta$，
$$
     \boxed{\quad
         A\!\left[\int_0^\infty Z(a)e^{-aN^2}\,da\right]
                              \in\operatorname{Dom}N^p .
       \quad}                                                       \tag{4}
$$
这里闭图步骤直接对 $\Lambda^2 J_X$ 使用，$Z(a)$ 在两端均有指数衰减。

证明 (3)。在[质量留隙 (1)](resonance.md)取
$$
     \psi(R^2s,l,N/R)=\chi_1(sN^2-n-j)\,\chi_2(l-n).
$$
可在 $N/R$ 上加固定光滑窗，在 $[1,2]$ 恒一。此处支撑随 $n$ 至多线性增长。核验原证明的常数时，$b,b'$ 仍在固定正紧段，$x\asymp\sqrt{1+n}$，$Y-y$ 有固定正下限，$cR^{-2}\le b-b'\le C(1+n)R^{-2}$。故余弦半径 $d_0/R$ 可不变，所用 $y$ 窗可固定。其余横窗与 $R^2(b'-b)$ 的支撑盒、函数的各固定阶半范数皆至多按 $1+n$ 多项式增长。按单位盒分割再展开 Fourier 级数，只付固定多项式。法向留隙最后一节的 $O(R^{2\lambda})$ 误差可改为 $O((1+n)R^{2\lambda})$，对固定的充分小 $\lambda$ 仍小于所留间隙。故 (1) 上盖只需多乘 $(1+n)^m$，$n=j=0$ 本来就允许。

代入[磁谱反演 (3)–(4)](../light/wave.md)，以 $u=sN^2-n-j,\ v=l-n$ 换元。得到上盖为 $C_\varepsilon R^{\beta+\varepsilon}(1+n)^m$ 的波，在无关常数外为
$$
       P_R N^{-2}\int_0^\infty e^{-(n+j)a-n/a}Z(a)
          \left(-8N^2 e^{-aN^2}
                 -h_a''-2N^2h_a'-N^4 h_a\right)da .
$$
撇号为热时导数。前三项乘 $N^{-2}$ 后的积分均有共同上盖，由质量幂及 $h_a$ 的有限阶导数上盖，$Z$ 支付两端。余项在该带乘 $N^{-2}$ 即得 (3)。取 $n=j=0$ 按二幂段相加即证 (4)。

## 从平均回到热时一点

先取目标热时为一。置 $y=e^{-a},\ y_0=e^{-1}$，权测度为
$$
          d\nu_n(a)=e^{-n(a+a^{-1})} Z(a)\,da ,
$$
本节两测试取非负非零。对任意 $1\le m_0\le n$，存在实多项式 $K_n(y)$，次数至多 $m_0$，使
$$
     \int K_n(e^{-a})p(e^{-a})\,d\nu_n(a)=p(y_0)
                        \qquad(\deg p\le m_0).
$$
按有限维二次空间的取值泛函构造。若多项式系数的一次和记作 $|\cdot|_1$，则
$$
        \|K_n\|_{L^2(\nu_n)}\le C n^{1/4}(1+m_0)e^n,\qquad
                       |K_n|_1\le e^{C_1 n}.                         \tag{5}
$$
首式在 $|y-y_0|\le c n^{-1/2}$ 上用 $d\nu_n/dy\ge c' e^{-2n}$。以该区间的归一 Legendre 多项式展开，点值常数至多 $C n^{1/4}(1+m_0)$，用 $|P_j(0)|\le1$ 即得。对次式，在固定的 $y_0$ 邻域有 $d\nu_n/dy\ge c e^{-C n}$，故 $K_n$ 在固定区间的普通二次范数至多指数增长。将 Legendre 多项式作固定仿射换元后，各阶系数一次和至多 $C^{j+1}$，由三项递推的系数界即可。再展开一次即得 (5) 次式。

取 $m_0=\lfloor c_* n\rfloor$，$c_*>0$ 固定充分小。对
$$
                 H(y)=P_R h_{-\log y}
$$
在 $y_0$ 取 $m_0$ 阶 Taylor 多项式 $T$。对一枚固定半径 $2d>0$ 的复圆盘，$-\log y$ 留在右半平面内紧集。由 (2)，$|y-y_0|\le d$ 上误差至多 $C R^{-1}2^{-m_0}$，而 $0<y<1$ 时 $\|T(y)\|\le C R^{-1}e^{C_2m_0}$。在 $|y-y_0|>d$ 上，$a+a^{-1}\ge 2+\gamma$，其中 $\gamma>0$。由 (2) 和 $Z$ 的衰减，若 $C_2 c_*<\gamma/4$，则有某个 $c_2>0$ 使
$$
        \|H-T\|_{L^2(\nu_n; L^2(\rho_X))}
                             \le C R^{-1}e^{-n-c_2 n}.
$$
将 $K_n$ 配入，按 (5) 首式估计此误差。余下用再生性质及 (3) 对各幂估计，整理为
$$
          \|P_R h_1\|\le C R^{-1} e^{-c_3 n}
                        +C_\varepsilon R^{\beta-2+\varepsilon}
                                     e^{C_3 n},\qquad 0<c_3<c_2 .
$$
先取 $\varepsilon<(1-\beta)/2$，再取 $n=\lfloor c_4\log R\rfloor$，其中 $0<c_4<1$ 足够小。两个幂均严格优于 $R^{-1}$。故存在 $\kappa>0$ 使右端为 $O(R^{-1-2\kappa})$。按二幂求和得 (1) 在 $a=1$ 成立。一般正热时 $a_0$ 把积分变量换为 $a/a_0$，在 (3) 证明中相应将 $sN^2,l$ 换为 $a_0sN^2,l/a_0$ 即可。也可直接由切线按长度 $\sqrt{a_0}$ 换单位得到同一指数，常数在正紧段一致。

**界限**　使用的是 $s,l$ 的光滑平均，恢复一点时两项之间取了幂的折衷。未将 (4) 的全部指数转给未平均的 $h_a$，也未推算 $N^2 h_a$ 的普通范数。
