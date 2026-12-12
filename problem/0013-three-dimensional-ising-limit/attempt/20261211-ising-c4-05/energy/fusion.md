# 三点核的两近一远展开

**ising-c4-05，条件证明。** 用[三点稿 (1)–(5)](triple.md)、ising-c4-03 [重权混合 (1)](../../20261211-ising-c4-03-even-channel/mixing.md)、[平均秩一 (2)、(6)–(7)](../../20261211-ising-c4-03-even-channel/annealed.md)、[远能量 (1)、(4)–(5)](../../20261211-ising-c4-03-even-channel/plane/energy.md)和本端 [无穷远法向型 (1)–(6)](../evolution/infinity.md)。取三维径向的参考磁窗。记 $j=j_X^\circ$ 为远能量的六次核，$J=J_X$ 为无穷远型的三次核。$\delta_h$ 统一取[三点稿末尾](triple.md)的 $1/B_X^\circ(A_h,A_h)$。

取 $r=|x-y|\ll R=|x-z|$。对某个一致的 $\eta>0$，
$$
 \boxed{\quad N(x,y,z)
     =j(R)J(r)+O\big(R^{-6}r^{-3}(r/R)^\eta\big).\quad}            \tag{1}
$$
按几乎处处陈述。还需一份带固定小窗的版本。令 $N_h^x(y,z)$ 为在 $x$ 保留宽 $h$ 的窗，另两端宽度趋零后的核，即对与 $x$ 保持正距且互相分离的 $f,g$，
$$
      \iint f(y)g(z) N_h^x(y,z)\,d^2y\,d^2z
               =-\delta_h\langle L_f u_{A_h^x},L_g u_{A_h^x}\rangle .
$$
当 $y$ 接近 $x$ 时也允许该式，只要 $z$ 和 $x,y$ 都分开。该处 $A_h^x$ 在正高度。存在有号径向函数 $J_h$ 使
$$
 \begin{split}
       |J_h(r)|&\le C (r\vee h)^{-3},\\
       N_h^x(y,z)&=j(R)J_h(r)+O\big(R^{-6}(r\vee h)^{-3}
                                      ((r\vee h)/R)^\eta\big)
                                  \quad(r\vee h\ll R).
 \end{split}                                                       \tag{2}
$$
这里只需首项绕 $x$ 为径向，不要求 $J_h$ 非负。以下分离核都可先用有限宽度及紧支测试积分。

## 将三个条件累积量配平

为避免变动半径，固定一档 $s\le r\vee h\le2s$，其中 $s\ll R$，$R$ 也可限于固定二幂档。$A=A_h^x,B=A_l^y$，$l\ll s$，$C=A_m^z$，$m\ll R$。另一外端 $C'=A_P^x$，$P\gg R$。写 $T(A,B;C)$ 为[三点稿 (3)](triple.md)右侧除去三个 $\delta$ 后的数。取 $D=A_{K s}^x$，$K$ 大固定。则有
$$
  \left|\frac{T(A,B;C)}{E\Gamma_\xi(D,C)^2}
        -\frac{T(A,B;C')}{E\Gamma_\xi(D,C')^2}\right|
        \le C_0 (h/s)^3(l/s)^3 (s/R)^\eta .                        \tag{3}
$$
$C'$ 的水平中心还可取固定原点，只须其相对 $x$ 的水平位移不超过 $P$ 的固定小倍。

先在原格证明。将 $A,B$ 分别投至自己的小半盒，减去定底面下预测极值的中点，再除以振幅上盖 $U,V$，得绝对值至多一的 $a,b$。当 $h\asymp s$ 时在正高度清洁小盒替换 $A$ 即可，$U$ 取固定常数。选小盒使其不交，$U,V,a,b$ 除自旋外只读各自近底面。$E U^2 V^2\lesssim(h/s)^3(l/s)^3$。外端 $C$ 同样投至以 $z$ 为心、半宽 $c R$ 的半盒，得 $W,c_*$，$E W^2\lesssim(m/R)^3$。对 $C'$，在 $x$ 处取半宽 $c'R$ 的侧顶面，将 $C'$ 投向它，减中点、除振幅得 $W',c_*'$；二者除壁记录外只读 $c'R$ 以外的底面，$E(W')^2\lesssim(R/P)^3$。这是[外点灵敏度 (7)、(10)](../second.md)加清洁 Harnack。两种外端下内外读数给定壁和底面后分隔。于是
$$
 \begin{split}
 \Gamma_\xi(A,B)&=UV\Gamma_\xi(a,b),\qquad
 \Gamma_\xi(A,C)=UW\Gamma_\xi(a,c_*),\\
 \kappa_\xi(A,B,C)&=UVW\big[\Gamma_\xi(ab,c_*)-
                  u_a\Gamma_\xi(b,c_*)-u_b\Gamma_\xi(a,c_*)\big].
 \end{split}
$$
含 $C'$ 时有同一组公式。特别 $T$ 的每一项是 $U^2V^2W^2$ 乘**两份**跨段条件协方差，再乘近端条件矩系数。近端系数可以在距 $x$ 为 $s(R/s)^{1/3}$ 之外填固定图样，误差 $O((s/R)^\delta)$，由共同场赔率。这里只替换 $u_a,u_b,\Gamma_\xi(a,b)$，不改长段权。

按[平均秩一稿](../../20261211-ising-c4-03-even-channel/annealed.md)以 $K s$ 为内半径，$c_1 R$ 为外参考半径，$c_1$ 足够小。令 $b_*=\Gamma_\xi(X_{Ks}^x,X_{c_1R}^x)$，$P_*=E b_*^2$，$d\pi_*=b_*^2 d\pi/P_*$。各跨段协方差均写为 $b_*[L_{\rm in}N_{\rm out}+O((s/R)^\delta)]$，两端系数一致有界并定域于内、外圈，保留严格幂的分离比。$D$ 用正高度清洁壳替身。令 $u=(h/s)^3(l/s)^3$，$w=(m/R)^3$ 或 $(R/P)^3$。有
$$
    E_{\pi_*} U^2V^2\lesssim u,\qquad
    E_{\pi_*} W^2\lesssim w,\qquad
    E_{\pi_*} U^2 V^2 W^2\lesssim uw .
$$
第一式用 $b_*$ 可与只读内片外底面的函数可比，第二式用它也可与外端以前的局部量可比，均见[三点稿 (4)](triple.md)的两种替换。第三式用重权混合。于是有一致分解
$$
 \begin{aligned}
 T(A,B;C)/P_*&=a_*\,E_{\pi_*}(W^2 N_{c_*}^2)
                                +O(uw(s/R)^\delta),\\
 E\Gamma_\xi(D,C)^2/P_*&=d_*\,E_{\pi_*}(W^2 N_{c_*}^2)
                                +O(w(s/R)^\delta).
 \end{aligned}
$$
$a_*$ 对应上面的近端多项式连同 $U^2V^2$ 的均值，$|a_*|\lesssim u$，$d_*=E_{\pi_*}L_D^2\asymp1$。两者不随选用 $C,C'$ 改变。第二行左侧与 $w$ 可比，由真实条件平方与清洁 Harnack。取比即得 (3)，所有固定窗宽度先传到连续场，传递如[平方标定稿](square.md)。

## 去外端宽度

$\delta_m E\Gamma_\xi(D,C)^2\to e_z(D,D)$，且
$$
     e_z(D,D)=j(R)B_X^\circ(A_{K s},A_{K s})
                                       [1+O((s/R)^\eta)] .
$$
$\delta_h\delta_l\lesssim h^{-3}l^{-3}$，$B_X^\circ(A_{K s},A_{K s})\asymp s^3$。将 (3) 乘回这些标定，并对 $m,l$ 取极限，可将 $N_h^x(y,z)$ 写成 $j(R)$ 乘只与 $x,y$ 的间距有关的首项，加上 $O(R^{-6}s^{-3}(s/R)^\eta)$。确切地，在首项内先固定 $P$，取
$$
    B_X^\circ(A_{K s},A_{K s})
       \frac{\delta_h\delta_l T(A,B;A_P^x)}
            {E\Gamma_\xi(D,A_P^x)^2},
$$
再送 $l\downarrow0$。这对 $y$ 在紧集上是弱极限，由[两点核 (1)](kernel.md)和[分离二阶型 (1)](second.md)，在 $|x-y|\lesssim h$ 仍可直接用固定正高度 $A_h^x$。例如取 $x=0$ 后，式中对 $y$ 的测试可理解为 $\delta_h$ 倍
$$
  2 E[\Gamma_\xi(A_h^0,A_P^0) M^{A_h^0,A_P^0}(dy)]
                          - E[M^{C_*,C_*}(dy)] .
$$
此处 $C_*=\Gamma_\xi(A_h^0,A_P^0)$ 是面预测的多项式，梯度按[链式稿](chain.md)展开，其 $M$ 记号即有限个有界预测系数乘各个混合测度之和。前面仍须乘 $B_X^\circ(A_{K s},A_{K s})/E\Gamma_\xi(D,A_P^0)^2$。因两端 $A_h^0,A_P^0$ 都在正高度且互隔，磁窗可用分离壳替身。因此无需点态极限。每个 $P$ 的首项关于 $y$ 径向且绝对值 $\lesssim s^{-3}$，由 (4) 型上盖或上节 $a_*$ 的估计。沿 $P\to\infty$ 取有界函数的弱星子列，在各二幂档同时取得 $J_h$，即证 (2)。这里可用一个与外距离档无关的 $P$ 列，(3) 中每个固定的外距离档最终都允许该列。

最后对 (1)，在 (3) 开始即允许 $C'=A_P^0$，在任意固定紧集内选 $P$ 足够大。固定 $P$ 先对 $m,h,l\downarrow0$ 取弱极限。按[三点稿 (5)](triple.md)及[分离二阶式 (1)](second.md)，首项中 $\delta_h\delta_l T(A,B;A_P^0)$ 的 $x,y$ 核为 $-\langle L_{dx}u_P,L_{dy}u_P\rangle$ 的分离核；此处记号指以分离光滑权检验。分母除以 $e_P=e_0(A_P^0,A_P^0)$ 后趋于 $B_X^\circ(A_{K s},A_{K s})$，由[无穷远标定 (3)](../evolution/infinity.md)。对 $x$ 在紧集内一致，可用相同近端表与参考点再作一次比较，或用平移后磁窗的二阶均值连续性及该稿给出的分离核一致界。具体地，$\Gamma_\xi(D,A_P^0)$ 随 $x$ 的固定阶导数由非负稍大磁窗的条件协方差乘固定倍上盖，对 $D$ 的光滑窗微分后用条件 FKG 即得，故按 $e_P$ 归一后等度连续。由[无穷远型 (1)](../evolution/infinity.md)及其分离核一致界，上述比值的弱极限正是 $J(|x-y|)$。所有误差均有共同的有界密度上盖，故得到 (1)，无需断言 $J$ 的联合逐点极限。
