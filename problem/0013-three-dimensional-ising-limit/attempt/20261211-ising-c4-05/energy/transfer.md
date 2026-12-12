# 预解差的无接触公式与正权检验

**ising-05 第三批，Lacia，2026-12-12 UTC，条件证明。** 用[预解角矩 (1)–(7)](resolvent.md)、t13t 的[磁谱系数 (3)–(5)](../../20261211-conformal-locality/light/wave.md)、[负转移的质量预解式 (1)–(3)](../../20261211-conformal-locality/light/resolvent.md)及[物理转移 (1)–(3)](../../20261211-conformal-locality/marginal/transport.md)。固定一条实际磁切线。这里 $A=J^*\Lambda^2J$ 是单磁内部压缩，作用在质量空间 $L^2(\rho)$，不表物理时间生成元。对一切在下文使用的热窗和预解窗，$J$ 像落在 $\Lambda^2$ 的算子域。不假定 $A$ 自伴，只用对称性。所有质量窗都取实。内积可用其实部。

## 一次微分消去接触

写 $d_q=q+N^2$，$f_q=d_q^{-1}$，$R_q=A f_q$，$N>0$ 为磁质量。沿用 t13t 的量
$$
      B(q,N)=-\frac{8N^2}{d_q}-d_q^2 R_q(N).
$$
定义
$$
      D(q,s)=\langle f'_q,f'_s\rangle-
                    \langle f_s,R_q\rangle,\qquad D(q)=D(q,q),
$$
$f'_q$ 中的导数对磁质量取。对 $q,s>0$ 有
$$
  \boxed{\begin{aligned}
    (\partial_q-\partial_s)D(q,s)
      &=\int\frac{B(q,N)-B(s,N)}{d_q^2 d_s^2}\,d\rho(N),\\
    D'(q)&=-2\int \frac{\partial_q B(q,N)}{d_q^3}\,d\rho(N),\\
    D(q)&=6\int_q^\infty ds
                   \int\frac{B(s,N)-B(q,N)}{d_s^4}\,d\rho(N).
  \end{aligned}}                                                    \tag{1}
$$
左边第二行 $D'(q)$ 表对角函数的普通导数。三式都不读 $B$ 中与 $q$ 无关的接触。特别地，只有第三式的左边需要两槽相同且未微分的目标量。

证明。由[磁谱系数的图上盖](../../20261211-conformal-locality/light/wave.md#收敛和解析性)，令 $h_t=Ae^{-tN^2}$，有
$$
   \|t^j\partial_t^j h_t\|_2
       \le C_j t \big(t^{-\delta_-/2}+t^{-\delta_+/2}\big),
                         \qquad 0<\delta_-\le\delta_+<1/4 .
$$
$R_q=\int_0^\infty e^{-qt}h_t\,dt$，各固定阶 $q$ 导数亦可在积分下求出，$\partial_q R_q=-A f_q^2$。一切关于 $\Lambda^2$ 的应用先在其闭图下作。第一行由 $f'_q=-2N/d_q^2$ 和 $A$ 的对称性直接计算。第二行两端同为
$$
             -16\int N^2/d_q^5\,d\rho+2\int R_q/d_q^2\,d\rho .
$$
特别这里在 $d_q^{-1} \partial_q R_q$ 的积分用了一次对称性。将第二行从 $q$ 积到无穷，$D$ 在无穷远为零，见[角矩稿 (6)](resolvent.md)前的绝对上盖。将 $B(s,N)-B(q,N)$ 对 $s$ 分部一次即得第三行。说明绝对性，$s\ge1$ 时
$$
    \|R_s\|_2+s\|\partial_s R_s\|_2\le C s^{-2+\delta_+/2},
       \qquad\|d_s^{-j}\|_2\le C_j s^{-j+\delta_+/2}\quad(j\ge1)
$$
由上述 Laplace 及质量幂上盖。因而 $d_s^{-3}\partial_s B$ 与 $d_s^{-4}B$ 对 $s\ge1$ 的一次空间可积，$d_s^{-3}B$ 在无穷远一次趋零。固定的 $B(q,N)$ 可用 $d_q^{-3}|B(q,N)|$ 支配上端边值，$d_s^{-4}$ 对 $s\ge q$ 的积分正比 $d_q^{-3}$。这也给全部取序。

## 转移核上的两份显式权

令 $\mathcal F_w(x,N)$ 为[负转移的质量预解式](../../20261211-conformal-locality/light/resolvent.md)的横向偶核，$0<w<1$，$x\ne0$。设
$$
       w_N=\frac{N^2}{N^2+q},\qquad
       P(z)=\int_0^\infty\frac{1-\cos(z\sqrt u)}{(1+u)^4}\,du .
$$
$P(z)\asymp\min(z^2,1)$。小端除 $z^2$ 用支配收敛得极限 $1/12$，大端用 Fourier 衰减得极限 $1/3$，其余由连续性和非零点的严格正性。则
$$
 \boxed{\begin{aligned}
   D(q)&=-\frac{12}{\pi}\int\frac{d\rho(N)}{d_q^3}
              \int_\mathbb R P(Nx)\,\mathcal F_{w_N}(x,N)\,dx ,\\
   D'(q)&=\frac{2}{\pi}\int\frac{w_N\,d\rho(N)}{d_q^3}
              \int_\mathbb R x^2\,\mathcal F_{w_N}(x,N)\,dx .
 \end{aligned}}                                                     \tag{2}
$$
两项在 $x,N$ 的乘积测度下均绝对可积。选 $w_N$ 的原因是使横向零频的预解参数 $(1-w_N)N^2/w_N$ 正好是同一个 $q$，不对磁质量作任何选带。

核对变参数和端点。引入热变量 $t>0$，置
$$
     \mathfrak b_t(N)=-8N^2 e^{-tN^2}
               -(\partial_t+N^2)^2 h_t(N).
$$
由[磁谱稿 (4)](../../20261211-conformal-locality/light/wave.md)有
$$
  \mathcal F_{w_N}(x,N)
      =\frac{\sqrt\pi}{4}\sqrt{w_N}
          \int_0^\infty t^{-1/2}
              e^{-w_N x^2/(4t)-qt}\,\mathfrak b_t(N)\,dt .         \tag{3}
$$
这里可取 $h_t$ 与各导数的共同可测版本，在任意正紧时间区间使用二次空间光滑性，或在 $t$ 上由一维 Sobolev 得几乎处处质量下的光滑版本。由此先在 $N$ 正紧段定义变参数的 (3)。在两项取绝对值后，第二项的横积分给
$$
   \frac{\sqrt\pi}{4} w_N^{3/2}\int x^2 e^{-w_Nx^2/(4t)}dx
                   =\pi t^{3/2}.
$$
第一项用 $P(Nx)\le C N|x|$，对应的横积分乘 $\sqrt{w_N}$ 至多 $C t\sqrt{d_q}$。故只需
$$
         \int_0^\infty e^{-qt}
             \int\left(t d_q^{-3}+t^{1/2}d_q^{-5/2}\right)
                                  |\mathfrak b_t(N)|\,d\rho(N)\,dt<\infty .
$$
$\mathfrak b_t$ 的显式磁项中 $N^2 d_q^{-5/2}$ 一次可积。其余各项中 $N^{2i} d_q^{-5/2}$ 对 $0\le i\le2$ 均二次可积。对剩下的 $h_t$ 导数用前述图上盖，最差为 $t^{-1/2-\delta_+/2}$，可在零端积分。故可直接用全域版本，以上界在 $q$ 正紧段统一。

对 $s\ge q$，用 (3) 做横向 Fourier 差，取 $k=\sqrt{w_N(s-q)}$。得到
$$
       \int_\mathbb R[\cos(kx)-1]\mathcal F_{w_N}(x,N)\,dx
               =\frac{\pi}{2}[B(s,N)-B(q,N)] .                   \tag{4}
$$
确实对 $x$ 积分后权正好是 $\frac{\pi}{2}(e^{-st}-e^{-qt})$，对 $t$ 两次分部按预解式稿，$h_t'$ 的零端乘 $O(t)$，$h_t$ 本身在零端为零。如此不需要先规定每个 $w$ 的各自例外零测集。用 $s=q+d_q u$ 代入 (1) 第三行，$k=N\sqrt u$，由 (4) 得 (2) 第一行。换序时 $\cos(kx)-1$ 同号，故横频差的绝对值对 $u$ 的积分正是 $P$。再使 $s\downarrow q$，(4) 除以 $s-q$，左端权趋于 $-w_N x^2/2$，按已有上盖支配。代入 (1) 第二行得 (2) 第二行。

**单窗充分条件。** 以下任一项若在每条实际切线上成立，都可经[实预解角矩判据](resolvent.md)得到完整 Comparator C，
$$
 \begin{gathered}
       \int \frac{d\rho(N)}{(1+N^2)^3}
             \int P(Nx)\,\mathcal F_{N^2/(1+N^2)}(x,N)\,dx\ge0 ,\\
       \int \frac{N^2\,d\rho(N)}{(1+N^2)^4}
             \int x^2\,\mathcal F_{N^2/(1+N^2)}(x,N)\,dx\ge0 .
 \end{gathered}                                                      \tag{5}
$$
前者即 $D(1)\le0$。后者是 $D'(1)\ge0$，按[实预解角矩 (5)](resolvent.md)对参数微分并换单位得到各切线全部 $D'(q)\ge0$，再用 $D(\infty)=0$。两项都只用了横向对角以外的物理波，权非负，但核未证定号。

## 二次差的写法

对这一族质量窗可定义
$$
            \Gamma_A(f_q)=f_q A f_q-\tfrac12 A(f_q^2).
$$
这只是二次差，未假设 $A$ 是 Markov 型的生成元。由 $B$ 的定义，
$$
    \boxed{\qquad
       \partial_q B(q,N)
          =2d_q^2\left(|f'_q(N)|^2-\Gamma_A(f_q)(N)\right).
    \qquad}                                                        \tag{6}
$$
因此 (5) 第二项也恰等价于
$$
       \int f_1\,\Gamma_A(f_1)\,d\rho
                       \ \ge\ \int f_1 |f'_1|^2\,d\rho .
$$
该比较只用一个有界光滑质量窗和它的平方。未证明 $A$ 对质量的一般乘法代数有正平方场，亦未把 (6) 的二次差换成真面 Markov 半群的平方场。
