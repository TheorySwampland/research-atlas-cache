# 径向约化时的一维能量与全部静止角层

Lacia，ising-max-02。固定[长度分布稿 (1)–(6)](channel.md)的题定实际切线及候选前提，**假设在一枚 $z>0$ 有 $\mathfrak a_X(z)=0$**。另用 06 [短长度 (1)][short]（Git blob 78a1551cde6d）、12 [径向倒数积分 (1)–(3)][resistance]（17795935c739）的零层版本及单条[预解稿](resolvent.md)所用输入。未假设伸缩协变。

## 正端与源

在前稿的普通等距 $f\mapsto f(\Lambda)U$ 下，单磁空间为 $L^2(p(r)dr)$，$U=J_X[(m^2+z)^{-1}]$ 对应常数一。$\ell=\infty$。否则所有单磁向量都在 $\Lambda\le\ell$ 的静止角零行内。由 06 稿 (1)，这些向量投到 $M\le u$ 的算子范数是 $O_\ell(h_X(u))=o(1)$。但原磁谱在 $(0,u]$ 有正质量，故此范数为一。

写 $n(a)=\int(m^2+a)^{-1} d\rho_X$，$a>0$。$U(a)=J_X[(m^2+a)^{-1}]$ 对应的函数记为 $f_a$，$f_z=1$。由[完整闭型 (2)](channel.md)，
$$
       \int f_a' g' p+(a-z)\int f_a g p+n(z) f_a(0)g(0)=n(z)g(0)
                                                                    \tag{1}
$$
对实图测试成立。确实对源 $\Phi=J_X1$，$\langle\Phi,g(\Lambda)U\rangle=n(z)g(0)$，它连续作用于一阶图。$U(a)$ 由 $H+a$ 的严格正闭型唯一确定。对应极小化问题的二次项在 $f\mapsto |f|$ 时不变，而源项不减，故 $f_a\ge0$。另有 $n(z) f_a(0)=n(a)>0$。在每个闭有限段，
$$
          (p f_a')'=(a-z)p f_a,\qquad
                     (p f_a')(0)=n(a)-n(z) .
$$
函数与通量均有绝对连续代表。若内点处为零，非负性给通量也为零，否则在该点两侧用 $p^{-1}>0$ 积分会变号。两者同时为零违反一次系统的初值唯一性，其系数只用 $p,p^{-1}$ 局部可积。故 $f_a$ 在闭有限段有正下界。

由此有
$$
             \boxed{\qquad \mathfrak a_X(a)=0\quad(a>0).\qquad}      \tag{2}
$$
确实新的谱密度为 $p_a=f_a^2 p$。对任意一枚单磁一阶图向量，先作长度大端截断，再在有限段将其长度系数除以 $f_a$，所得函数绝对连续且导数对 $p_a$ 平方可积。故由前稿 (3) 的完备化，长端截断后的向量在 $U(a)$ 的长度窗图闭包。去截断用真实长度乘子的图强收敛。应用于 $J_X[(m^2+a)^{-2}]$ 即得 (2)。这里用的是该闭包的描述，不需要预先假定新参数的等号。

## 低质量的零能解

由两端幂 $n(a)\asymp a^{-1}h_X(\sqrt a)^2$，故 $a\downarrow0$ 时 $n(a)\to\infty$。一次系统的系数在有限段中按 $L^1$ 收敛，初值也收敛。因此 $f_a/n(a)$ 和通量在每个闭有限段一致趋于解 $h$ 和通量，
$$
      (p h')'=-z p h,\qquad h(0)=1/n(z),\qquad (p h')(0)=1 .
                                                                    \tag{3}
$$
仍有 $h>0$，理由同前。定义 $d\omega=w(r)dr=h(r)^2 p(r)dr$，并置
$$
           \mathscr I g=(gh)(\Lambda)U .
$$
则 $\mathscr I$ 是 $L^2(d\omega)$ 到全部单磁空间的满等距，交织真实长度。对在零端允许非零的光滑实紧窗 $g$，用 (3) 乘 $hg^2$ 分部，零端项和 (1) 的边界项相消，得到
$$
       \boxed{\quad
           \|M\mathscr I g\|^2=\int |g'|^2 w\,dr,\qquad
           \langle\Phi,\mathscr I g\rangle=g(0).
           \quad}                                                   \tag{4}
$$
此式还给整个闭型。先在每个有限段用 $h,1/h$ 有界和两份通量的局部可积性完成换元，再去大端截断。反向若 $g$ 局部绝对连续且 $g,g'$ 均对 $d\omega$ 平方可积，用 $\chi_b(r)=\chi(r/b)$ 大端截断，$\|\chi_b'g\|_{L^2(d\omega)}\to0$。在固定长度带上用导数的加权二次逼近和初值，乘一枚稍大共同截断即给光滑紧窗逼近。

## 同一份 Riesz 向量

在 $\Lambda\le r,\ |S|\le j$ 的真实交空间内，$j\ge0$ 任意固定，首系数的 Riesz 向量为
$$
 \boxed{\qquad z_{r,j}=\mathscr I\mathbf1_{[0,r]}
                    \qquad (r>0,\ j=0,1,\ldots). \qquad}            \tag{5}
$$
取该带的任意向量 $v$。先核
$$
              \lim_{a\downarrow0}\frac{\langle U(a),v\rangle}{n(a)}
                              =c_X(v).
$$
在质量上端 $u\le1/r$，用 06 稿 (1) 及 Cauchy，测度 $\langle\Phi,dE_M(v-c_X(v)\Phi)\rangle$ 的总变差在 $(0,u]$ 上至多 $C_{r,j,v}u^\eta h_X(u)^2$。故任意固定小 $u_0\le1/r$ 上，将正递减乘子 $(m^2+a)^{-1}$ 分层得到误差至多 $C_{r,j,v}u_0^\eta n(a)$，用了 $h_X(u)^2\asymp\rho_X((0,u])$。高段有 $O_{u_0,v}(1)$ 上盖，先送 $a$ 再送 $u_0$ 即得。另一方面，因长度约化，投影到 $[0,r]$ 的 $U(a)/n(a)$ 在普通范数趋于 $\mathscr I\mathbf1_{[0,r]}$。后者本在静止角零行，故 (5) 成立。没有对 $j$ 取一致的 06 常数。

由零行真交估计和 12 倒数积分，
$$
 \boxed{\qquad
     \int_0^r w(s)\,ds\asymp \frac1{r K_X(r)},\qquad
     \int_0^r\frac{ds}{w(s)}\asymp r^3 K_X(r).
     \qquad}                                                       \tag{6}
$$
确实在单磁子空间上真交 $R_0$ 的每枚投影就是原长度投影，因该子空间约化原长度并在静止零行内。由 (4) 和整数速度稿的能量公式，$T_0=1$ 在 $\mathscr I$ 的像上。故 12 稿 (3) 的 $\rho_0$ 即 $w$。可取其中的 $b/r$ 为统一大常数，由 $F_0(r)\asymp h_X(1/r)^{-2}$ 和滑动幂即得。给出倒数的上盖，反向用普通 Cauchy。特别只要同一紧伸缩族上每条切线各在某个参数有等号，取该族的任一逆权时 $B_j=B_0$ 全部相等。

## 剩下的标量问题

在 (2) 前提下，单条全律固定等价于存在 $0<\delta<1/4$、$B>0$，使 $w(r)=2\delta B r^{2\delta-1}$ 几乎处处。确实由 (4) 得到参考 Hankel 的径向闭型，或将 $f=(1+r^2)^{-1}$ 代入 (4) 并在零端用 $w f'\to0$ 分部，即得[预解稿 (5)](resolvent.md#一枚窗确定所有窗)及其等号。全内部空间的方程由质量约化保证。反向由固定点计算。仅 (6) 尚未给出这样的密度恒等式。

[short]: ../../20261211-c4-06-exterior-response/disk/short.md
[resistance]: ../../20261212-ising-12-scale-flow/resistance.md
