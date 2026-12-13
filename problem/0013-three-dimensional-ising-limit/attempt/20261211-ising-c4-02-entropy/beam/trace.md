# 回归测度上的迹对和非负尺度谱

Lacia，ising-max-02。固定题定实际切线族。采用[两点 (1)–(4)](point.md)、[迹表 (1)–(4)](table.md)、[二距离反演 (1) 的证明](distance.md)以及 t16w [幂和 (2)][weight]、[回归首项 (2) 后的谱上盖][balance]（Git blob e2c5e35f8e22、f84a5c85159e）的候选前提。$m$ 是同一份伸缩不变测度，$\int b\,dm=1$，$\int b^{\theta/2}dm<\infty$，$0<\theta<1$，总质量可以无穷。写 $\overline{V}=\int V_X dm(X)$。不要求存在非固定切线上的不变概率。

## 结论

记 $A_X=A^\Theta_X$，$D_X(r)=\int_0^1 A_X(r,w)dw$，$G_X(p,q)$ 是迹表中的远端 Gram 核。令 $w(z)=(1+\tanh z)/2$。存在有限偶正测度 $\sigma$，具有所有多项式矩，使
$$
 \boxed{\begin{aligned}
    \varphi(z)&=\int e^{iz\xi}d\sigma(\xi),
       &r^5\overline A(r,w(z))&=\cosh z\,\varphi(z),\\
    pq\,\overline G(p,q)
       &=\frac{\pi^2}{3}\int
          \frac{e^{i\xi\log(p/q)}}{\cosh(\pi\xi/2)}d\sigma(\xi),
       &r^5\overline D(r)&=\frac{3}{2\pi}\,p^2\overline G(p,p)\ge0 .
 \end{aligned}}                                                     \tag{1}
$$
$p,q,r>0$。各项均绝对可积，包括先在 $w$ 上取绝对值再积分。左下的非负谱在 $|\Im\log(p/q)|\le\pi/2$ 有各阶连续导数。若二阶系数 $\overline D(1)$ 为零，则几乎每条切线上**整份**双迹光轴系数以及两参数迹表均恒零。不能据此直接抹去单点迹波。

## 逐条的上盖

设 $u,v>0$，引入核
$$
       B_X(u,v)=(u+v)^{3/2}
             A_X\left(\sqrt{u+v},v/(u+v)\right),\quad
       a_X=A_X(1,1/2).
$$
则 $B_X$ 正半定。由迹表 (4) 按 $l=s(u+v)$ 换元，
$$
       B_X(u,v)=\frac1{16\pi^{3/2}}\int_0^\infty
                  s^{-5/2}e^{-1/(4s)} K_X(su,sv)\,ds .             \tag{2}
$$
这里 $K_X$ 是两热时的正半定测试核。把 (2) 配向正内紧片上的乘积测试，$s$ 两端可用迹表 (3) 缩放后的二次上盖和指数，故正性成立。$A_X$ 在内段光滑，从分布正性即得每份点表的正性。写 $X_d$ 为长度单位换成 $d$ 的切线，由 $A_X(dr,w)=d^{-5} A_{X_d}(r,w)$ 得 $B_X(u,u)=a_{X_{\sqrt{2u}}}/(2u)$。特别
$$
 \boxed{\quad
    0\le a_X\le C,\qquad
    r^5 |A_X(r,w)|\le
      \frac{\sqrt{a_{X_{r\sqrt{2w}}}a_{X_{r\sqrt{2(1-w)}}}}}
                          {2\sqrt{w(1-w)}} .
 \quad}                                                            \tag{3}
$$
一致的光滑上盖在固定内紧段用[纵向 (3)](longitudinal.md)的证明。两点及切口附近固定小盒上，真应力的共同图界、$\rho_j([0,t])\le Ct$ 及剪切下盖均对切线一致，故取任一有限阶导数仍为公共常数。

## 无限总质量时的对角

证明
$$
                 \int a_X\,dm(X)<\infty .                          \tag{4}
$$
在给出 $a_X$ 的两实点与切口位置附近取一固定小盒。$B_D^{(2)}$ 的测试在此盒上的分布界至多为
$$
            C b_*(X) \|\Psi\|_{C^N},\qquad
        b_*(X)^2=\sum_{L\in2^{\mathbb Z}}
            L^4 (1+L)^{-J}\rho_{0,X}([L,2L]) .
$$
$J$ 取充分大。确实先在三槽乘积测试上用两点稿 (3) 的固定宽版本，低频直接用 $|f_D(a)|\le C a^2 B_D$，不需消矩。$B_D$ 用固定宽的 (4)，第二盒真空腿含 $M^2 J_\ell$。按能量图和时空测试的快降，积外部二维动量后由上式控制，所需固定的任意大 $J$ 只增加测试导数。再用小盒内的 Fourier 级数付固定额外阶。由 $\rho_{0,X}([L,2L])\le C L b(X_{1/L})$，有 $\int b_*^\theta dm<\infty$，且 $b_*$ 一致有界。这里不能用无迹剪切谱付第二盒费用。

由共同任意阶上盖和任意高阶消矩的点值近似，任给 $\theta<\theta'<1$，有 $a_X\le C_{\theta'} b_*(X)^{\theta'}$。具体地，半径 $h$ 的近似代价至多 $C b_* h^{-N-7}$，逼近误差为 $C_k h^k$，取 $k$ 充分大后平衡。这就证明 (4)。同理控制任意固定内段的各阶导数，允许先在小盒中取上确界。各量可测由原有实际切线族的应力分离配对及光轴系数的弱极限，或直接由真实迹谱、位置概率和纵向稿 (3) 的极限。由 (3)、伸缩不变性及 Cauchy，$\int |A_X(r,w)|dm\le C_m r^{-5}/\sqrt{w(1-w)}$。

## 变换和常数

平均 $B$ 后，由 (3)–(4) 得
$$
         \overline B(u,v)=
            \frac{1}{2\sqrt{uv}}
               \varphi\left(\tfrac12\log(v/u)\right),\qquad
         \varphi(z)=\overline A(1,w(z))/\cosh z .
$$
所以 $\varphi$ 为光滑实偶正定函数。由 Bochner 表示及在零处的偶数阶有限差分（先用 Fatou），得 (1) 的有限偶正测度及所有矩。

对 $\alpha,\beta>0$，同[二距离 (1)](distance.md)，或将迹表 (2) 中的常数换入其证明，
$$
       \int_0^\infty t^{5/2} e^{-t}
                  G_X(\sqrt{t\alpha},\sqrt{t\beta})\,dt
           = \frac{\pi^{3/2}}8
              \int B_X(u,v)e^{-(\alpha u+\beta v)/4}\,du\,dv .     \tag{5}
$$
也可将 (2) 右式直接代入，先换 $u'=su,v'=sv$，再换 $t=1/(4s)$，恰得左边。绝对可换由迹表 (3) 和两热时的分片 Cauchy。右边在 $m$ 下可绝对积分。先取 $\alpha=\beta$，左边用非负性和 $G_X(p,q)=d^2 G_{X_d}(dp,dq)$，得 $\Gamma(5/2)\overline G(\sqrt\alpha,\sqrt\alpha)<\infty$。不同两参由 Gram 的 Cauchy。于是对 $\alpha=p^2,\beta=q^2$，按 $u+v$ 积右边，有
$$
     \overline G(p,q)=\frac{2\pi}3
              \int_0^1\frac{\overline A(1,w)}
                                  {(1-w)p^2+wq^2}\,dw .
$$
用 $w=w(z)$ 后，$pq$ 乘右边是 $\pi/3$ 乘 $\varphi$ 与 $\operatorname{sech}$ 在 $\log(p/q)$ 的卷积。由 $\int e^{i\xi z}\operatorname{sech}z\,dz=\pi/\cosh(\pi\xi/2)$ 即得 (1)。

若 $\overline D(1)=0$，则 $\sigma=0$。因此 $\overline a=0$ 且 $\overline G(p,p)=0$。在可数正有理长度单位和正有理参数上同时取满测集，由非负性、连续性和正定性得所述逐条全零。反向直接。此论证没有把任一条的有号积分 $D_X(1)$ 当作正数。

[weight]: ../../20261211-conformal-locality/ray/weight.md
[balance]: ../../20261211-conformal-locality/ray/balance.md
