# 内盘与远端代数的量子互信息严格快于一次

本页另给一项适用于任意实际切线的候选估计。采用 t13v 的[乘积分解 (3)、(10)–(11)][split]、[远距上界稿 (3)、(7)][decay]、[中间因子 (2)][factor]和[真面条件赔率 (3)][normal]，t13t 的[严格贴壁臂 (1)][arm]，t13s 的[有号首项][rank]及全尺度幂。版本约定沿[结果池](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)。下文不预设尺度律，不限于翻号偶代数。

## 结论

取任一实际磁场切线的零时平面，$D_R$ 为半径 $R$ 的开圆盘，$\mathcal M$ 为片迹乘法与局部重采样生成的代数。以 $a>1/2$ 表滑动上幂，以 $p>1$ 表真面条件赔率指数。则对每个
$$
                1<\lambda<\min(2a,p)
$$
有
$$
 \boxed{\quad I\big(\mathcal M(D_R):\mathcal M(D_S)'\big)
                    \le C_\lambda(R/S)^\lambda
                      \qquad(S\ge2R).\quad}                         \tag{1}
$$
由单调性也可取外部场代数。关键是将两个量子边际的**正泛函**分别按离各自一侧的距离展开。每对分离的增量有一项相对于真实边际乘积的算子序上盖，以及一项额外带贴壁幂的态范数上盖。对称的二次型同时使用这两个上盖。一般的非交换一侧逆密度二次型无此估计。

## 正泛函的条件化

只需考虑 $R/S$ 充分小，其余由[中间因子 (1)][factor]及包含单调。记 $S_0=S/2$，在同心圆盘上取四个界面半径
$$
                  R,\qquad 2R,\qquad S_0/2,\qquad S_0.
$$
将由内向外五组平面迹记录记为 $u,e,c,f,v$，$m=(e,c,f)$。取 $\nu_e=\mathcal L(u\mid e)$、$\rho_f=\mathcal L(v\mid f)$。使用[乘积稿 (3)][split]和[中间因子稿 (2)][factor]，乘条件密度平方根以后，内、外侧代数的作用分别为 $A_e\otimes 1$ 和 $1\otimes B_f$，纤维为 $L^2(\nu_e)\otimes L^2(\rho_f)$，真空的纤维向量是
$$
               \psi_m=\sqrt{\frac{d\mathcal L(u,v\mid m)}
                                            {d(\nu_e\otimes\rho_f)}}.
$$
每个 $\psi_m$ 为单位向量。本页用到[真面条件赔率 (3)][normal]的同心盘版本。可在更小的中间圆环内先取从半宽可比 $R$ 的内正方形到半宽可比 $S_0$ 的外正方形的完整正方形环，已知其记录后比较内外全部记录，再分别给定圆环中剩余的两组记录。具体地，若联合密度相对于条件边际积在 $[1-\epsilon,1+\epsilon]$，再给定两侧的各自一组子记录，则新的联合密度与新边际积之比在 $[(1-\epsilon)^2/(1+\epsilon)^2,(1+\epsilon)^2/(1-\epsilon)^2]$，按四项条件密度直接计算。截取、放大半径固定倍不改变幂次。固定倍径处只需一致常数的分离赔率。

令 $\nu_m=\mathcal L(u\mid m)$、$\rho_m=\mathcal L(v\mid m)$，记
$$
        \alpha_m=\sqrt{d\nu_m/d\nu_e},\qquad
        \beta_m=\sqrt{d\rho_m/d\rho_f}.
$$
条件赔率应用于 $u,v$，中带全部给定，得到
$$
                \|\psi_m-\alpha_m\otimes\beta_m\|_2
                     \le C(R/S_0)^p .                            \tag{2}
$$
另外，对 $2R\le l\le S_0/2$，在定义 $\alpha_m$ 时把 $\nu_m$ 换成只给定 $R<|x|<l$ 的记录后的 $u$ 律，得 $\alpha_{m,l}$。定义 $\beta_{m,l}$ 类似，只给定 $l<|x|<S_0$ 的记录再读取 $v$。同一条件赔率分别应用于 $R,l$ 和 $l,S_0$，将未用的远端记录积分掉，给
$$
       \|\alpha_m-\alpha_{m,l}\|_2\le C(R/l)^p,\qquad
       \|\beta_m-\beta_{m,l}\|_2\le C(l/S_0)^p .                    \tag{3}
$$
固定倍径用两单位向量的平凡界也足够。这里的条件是指定区域的完整真平面记录，未改变真空态。

先限于内、外两侧任意一对有限矩阵子代数。所有估计对维数一致。记 $\omega$ 为联合态，$\omega_A,\omega_B$ 为真实边际，$\omega_0=\omega_A\otimes\omega_B$。每个 $m$ 上令 $a(m),b(m)$ 为 $\psi_m$ 对这两侧的正边际态，故 $Ea=\omega_A$，$Eb=\omega_B$。由 (2) 及单位向量给出的态距离上盖，
$$
       \left\|\omega-E[a(m)\otimes b(m)]\right\|_1
                            \le C(R/S_0)^p .                        \tag{4}
$$
事实上 $\omega$ 和两个真边际的乘积在每个纤维都可先同 $\alpha_m\otimes\beta_m$ 的乘积向量态比较。由 (2)–(3)，$a(m)$ 在迹范数下一致逼近于只读 $R<|x|<l$ 的态 $A_e\mapsto\langle\alpha_{m,l},A_e\alpha_{m,l}\rangle$，误差 $O((R/l)^p)$。外端同理。这里 $l\ge2R$ 确保已知 $e$，外端需 $l\le S_0/2$ 以确保已知 $f$。

## 中带的两个滤过

令 $N=\lfloor\log_2(S_0/R)\rfloor$。取 $l_i=2^iR$，$1\le i\le N-1$。将 $a(m)$ 按 $m$ 在 $R<|x|<l_i$ 的记录取条件均值 $a_i$。将 $b(m)$ 按 $l_j<|x|<S_0$ 的记录取条件均值 $b_j$。端点约定为 $a_0=\omega_A,a_N=a(m)$，$b_0=b(m),b_N=\omega_B$。所有这些都是正的概率态，且各自期望为相应真实边际。置
$$
             U_i=a_i-a_{i-1}\quad(1\le i\le N),\qquad
             V_j=b_j-b_{j+1}\quad(0\le j<N).
$$
由 (3) 后的近似及条件平均的压缩性，
$$
       EU_i=EV_j=0,\qquad
       \|U_i\|_1\le C2^{-pi},\qquad
       \|V_j\|_1\le C2^{-p(N-j)}                                  \tag{5}
$$
几乎处处成立。首末位置所差固定倍数计入 $C$。写 $D_{ij}=E[U_i\otimes V_j]$，则
$$
              E[a\otimes b]-\omega_0=\sum_{i,j}D_{ij}.
$$

若 $j-i$ 大于固定常数，$U_i,V_j$ 依赖的两组记录相隔一段完整环带。用[有号首项][rank]的一般相对密度上盖，先在原格取两组片迹逼近，再传极限，或用 t13t [局部函数 (3)](../../20261211-conformal-locality/field/base.md) 的无尺度律版本，得联合律与边际积的相对密度差至多 $C2^{-a(j-i)}=:\epsilon_{ij}$。此处没有给定中间片迹，使用的是普通零场的两端混合，需保留 $a>1/2$。从而
$$
 \begin{aligned}
      \|D_{ij}\|_1 &\le C\epsilon_{ij}2^{-p(i+N-j)},\\
       -4\epsilon_{ij}\omega_0&\le D_{ij}\le4\epsilon_{ij}\omega_0 .
 \end{aligned}                                                       \tag{6}
$$
第一式按 (5) 对两边际的独立积积分，因中心化可减去常数一。第二式将 $U_i,V_j$ 各展开成两个正的概率态之差。四个乘积均为正，其在两独立边际下的平均恰为 $\omega_0$。这是用真实边际而非任意支配态的原因。

## 对称二次型与相对熵

取 $K=\lceil C_0\log(2+N)\rceil$，$C_0$ 足够大。写
$$
        D=\sum_{j-i\ge K}D_{ij},\qquad \tau=\omega_0+D .
$$
有 $\sum_{j-i\ge K}4\epsilon_{ij}\le1/2$，故 $\omega_0/2\le\tau\le3\omega_0/2$，$\tau$ 为态。由 (4)、(5)，其余各对的总误差满足
$$
                   \|\omega-\tau\|_1
        \le C\big(2^{-pN}+N^2 2^{-p(N-K)}\big)=:h_N .              \tag{7}
$$
在 $\omega_0$ 的支撑上定义 Hilbert 范数
$$
              \|L\|_*^2=\operatorname{tr}
                           L^*\omega_0^{-1/2}L\omega_0^{-1/2}.
$$
用 (6) 得
$$
 \begin{aligned}
     \|D_{ij}\|_*^2
       &\le\|D_{ij}\|_1
                 \|\omega_0^{-1/2}D_{ij}\omega_0^{-1/2}\|_\infty\\
       &\le C 2^{-2a(j-i)-p(i+N-j)},\\
     \|D\|_*^2&\le C N^4\,2^{-\min(2a,p)N}.                        \tag{8}
 \end{aligned}
$$
最后一步先取平方根求和再平方。相对熵满足 $D_{\rm rel}(\tau\Vert\omega_0)\le C\|D\|_*^2$。为核对，令 $\xi_t=\omega_0+tD$，对 $\operatorname{tr}\xi_t(\log \xi_t-\log\omega_0)$ 微分两次。首值与一阶项均为零，二阶项为
$$
        \int_0^\infty\operatorname{tr}
             D(\xi_t+sI)^{-1}D(\xi_t+sI)^{-1}\,ds .
$$
用 $\xi_t\ge\omega_0/2$，正张量积的算子序给上盖 $4$ 倍的 $t=0$ 积分。确实每个逆算子均被 $2(\omega_0+sI)^{-1}$ 支配，在矩阵 Hilbert 空间上左右乘使用张量积，两个因子中一个取转置。在 $\omega_0$ 的本征基中，$t=0$ 的系数是 $(\log x-\log y)/(x-y)\le1/\sqrt{xy}$，对角按连续值，故得上盖。

[远距稿 (3)][decay]及[交换子稿 (2)][factor]提供与 $S/R$ 无关的常数 $C$ 和两侧正规态 $\sigma_A,\sigma_B$ 使 $\omega\le C\sigma_A\otimes\sigma_B$。这是对所比较的真实两代数使用的结论，与本页用来定义 $m$ 的分割可分别选取。用[远距稿 (7)][decay]证明的中间估计得到
$$
          D_{\rm rel}(\omega\Vert\omega_0)
                \le D_{\rm rel}(\tau\Vert\omega_0)
                             +C h_N\log(e/h_N)                    \tag{9}
$$
于 $N$ 足够大时成立。为完整起见，令 $h=h_N<1/2$，$\chi=((1-h)\omega_A+h\sigma_A)\otimes((1-h)\omega_B+h\sigma_B)$。链式法则给 $D_{\rm rel}(\omega\Vert\omega_0)\le D_{\rm rel}(\omega\Vert\chi)$。由对数的算子单调性，$D_{\rm rel}(\tau\Vert\chi)\le D_{\rm rel}(\tau\Vert\omega_0)-2\log(1-h)$。使用[乘积稿 (11)][split]的相对熵积分表示，第一项 $E_t(\cdot,\chi)/t$ 在 $t>C'h^{-2}$ 时两边均零，之前差至多 $h/t$。第二项 $E_t(\chi,\cdot)/t^2$ 的差至多 $\min(1,th)/t^2$。积分即 (9)。

合并 (7)–(9)，对任何 $\lambda<\min(2a,p)$ 得 $C_\lambda 2^{-\lambda N}$。估计已对两侧任意有限矩阵子代数一致。若使用有限维直和，同一计算取直和上的迹即可。以下只用有限矩阵版本取极限。

**关于极限。** 为避免需要交换子网的外连续性，可在稍大的内端和稍小的外端各固定一个 I 型因子。取
$$
 \mathcal M(D_R)\subset N_1\subset\mathcal M(D_{2R}),\qquad
 \mathcal M(D_{S/2})\subset N_2\subset\mathcal M(D_S).
$$
则 $\mathcal M(D_S)'\subset N_2'\subset \mathcal M(D_{S/2})'$。将上面**有限矩阵**证明用于 $N_1,N_2'$ 中的任意有限维子代数，在计算时把 $R,S$ 换成 $2R,S/2$。$N_1,N_2'$ 是可分表示的 I 型因子，各自可按有限矩阵块和标量余部强逼近。由此先得到 $I(N_1:N_2')$ 的上盖，再限制即 (1)。这个做法无需对本页更大的可测纤维代数另行证明支配。

**使用边界。** 本估计是同一平面上的两个严格分离区域的无条件互信息上界，亦可对整个构形同时作 Poincaré 变换。没有由此得到隔着其它已知代数的条件互信息上界，也未在不同切线之间比较信息常数。

[split]: ../../20261211-ising-kac-fold/modular/split.md
[decay]: ../../20261211-ising-kac-fold/modular/decay.md
[factor]: ../../20261211-ising-kac-fold/modular/factor.md
[normal]: ../../20261211-ising-kac-fold/modular/normal.md
[arm]: ../../20261211-conformal-locality/surface/arm.md
[rank]: ../../20261211-tangent-uniqueness/higher/signed.md
