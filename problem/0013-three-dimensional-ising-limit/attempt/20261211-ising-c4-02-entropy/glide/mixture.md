# 裸点探针的正尺度平均与短距下盖

Lacia，ising-02。采用[单枚原格自旋判据 (1)–(3)](tilt.md)的模型、磁场网和候选输入。以下是该稿二点线性项的另一表达，直接作用在二点值上，不涉及谱导数。$d\in(0,1)$，$a=d/2$，$f(E)=\mathbf1_{E>0} E^a e^{-E}$，$f_-=(1-\Pi)f$。

## 线性项

在 $\ell>0$ 上定义
$$
  M_a(\ell)=\frac{1}{\pi^2}\int_0^\ell t^a(\ell-t)^a
     \left(\frac{1}{\ell-2}\operatorname{pv}\frac{1}{t-1}
                   +\frac{1}{\ell+2}\frac{1}{t+1}\right)dt .
$$
单点 $\ell=2$ 的值不使用。则
$$
 \boxed{\quad
    M_a(\ell)>0\quad\text{几乎处处},\qquad
    Y(X)=K_X(2)-\int_0^\infty M_a(\ell)K_X(\ell)d\ell+2D_d(X).
       \quad}                                                       \tag{1}
$$
记 $\nu_d$ 为 $2 M_a(2s)s^{-1-d}ds$ 在 $v=\log s$ 下的推前。则
$$
     \int d\nu_d=1,\qquad \int v\,d\nu_d=0,\qquad
            \int e^{c|v|}d\nu_d<\infty\quad(0<c<1).
                                                                    \tag{2}
$$

为证 (1)，在 $E>0$ 写出 Cauchy 边值并以 $E$ 作单位。得
$$
 \begin{aligned}
   2 E^{-d}\big(|f_-(E)|^2+|f_-(-E)|^2\big)
   =\frac1{2\pi^2}\left(
     \left|\int_0^\infty\frac{t^a e^{-Et}}{t-1+i0}dt\right|^2+
     \left|\int_0^\infty\frac{t^a e^{-Et}}{t+1}dt\right|^2\right).
 \end{aligned}
$$
第一项先用 $i\epsilon$ 代 $i0$。展开两个平方，以两变量之和 $\ell$ 作 Laplace 参数。固定 $\epsilon>0$ 时绝对收敛。第二项的系数直接给 $M_a$ 中 $\ell+2$ 部分。第一项用
$$
    \frac1{(t-1+i\epsilon)(\ell-t-1-i\epsilon)}
      =\frac1{\ell-2}\left(\frac1{t-1+i\epsilon}
                         +\frac1{\ell-t-1-i\epsilon}\right)
$$
得 $M_a$ 中 $\ell-2$ 部分，但以
$(t-1)/((t-1)^2+\epsilon^2)$ 代替主值。此部分非负且在 $\epsilon\downarrow0$ 时单调增加。确实 $t^a(\ell-t)^a$ 是以 $c=\ell/2$ 为中心的对称单峰权，可按水平集写成区间指标的正积分。每个区间 $[c-h,c+h]$ 上，内核积分再除以 $\ell-2$ 为
$$
       \frac{1}{2(\ell-2)}
         \log\frac{(c-1+h)^2+\epsilon^2}{(c-1-h)^2+\epsilon^2} .
$$
它有上述两性质。对几乎处处的 $\ell$ 极限正是主值，故按单调收敛，原左侧等于 $\int_0^\infty e^{-\ell E}M_a(\ell)d\ell$，没有在 $\ell=2$ 额外留下原子。乘 $S(E)dE$ 取积分即得 (1)。

再取测试 $S(E)=E^{d+\xi}$，$|\xi|<1$。这只是对上段恒等式的数值测试。左侧积分为 $2\int_{\mathbb R}|E|^\xi |f_-(E)|^2dE<\infty$，右侧积分为
$$
            \Gamma(1+d+\xi)\,2^{-1-d-\xi}
                                  \int e^{-\xi v}d\nu_d(v).
$$
故所需指数矩均存在。并且
$$
    \int_{\mathbb R}|E|^\xi(f^2-2|f_-|^2)dE
             = -2\|\Pi[(-iE)^{\xi/2}f_-]\|^2=O(\xi^2)
                                     \qquad(\xi\to0).
$$
确实 $(-iz)^{\xi/2} f_+(z)$ 在上半平面 Hardy 二次空间，而 $(-iE)^{\xi/2}f(E)$ 是实波乘常相位，其两份 Hardy 投影等范。展开平方得等号。在 $\Pi$ 内扣掉 $f_-$，用 $\log|E|$ 乘两端任意小幂的二次支配得末步。因此 $1-\int e^{-\xi v}d\nu_d(v)=O(\xi^2)$，即得 (2)。

## 短距余项

假定一枚实际切线 $X$ 的二点满足
$$
          r^{1+d}K_X(r)=A+o(r^d)
                         \qquad(r\downarrow0),\qquad A>0 .
                                                                    \tag{3}
$$
等价地 $rK_X(r)-A r^{-d}\to0$。不另要求整场有短距极限。若 $X$ 非固定，则有
$$
          \boxed{\quad
       \liminf_{r\downarrow0}rK_X(r)\,Y(\sigma_{\log r}X)
                    \ge 2c\,G_X(1)>0 .
                \quad}                                             \tag{4}
$$
这里 $c$ 可用[单点稿 (3)](tilt.md#去幂后的精确投影差)的原常数。确实 $h(t)=tK_X(t)-A t^{-d}$ 由 (3) 和共同滑动幂在正半轴有界。用 (1)–(2) 消去纯幂项，得
$$
  rK_X(r) I_d(\sigma_{\log r}X)
       =\frac{h(2r)}2-\int_0^\infty\frac{M_a(\ell)}{\ell}h(\ell r)d\ell
                         \longrightarrow 0 .
$$
支配收敛使用 (2) 中的 $d$ 阶指数矩。由[裸点波下盖 (2)](gram.md#结论)有 $rK_X(r)D_d(\sigma_{\log r}X)\ge cG_X(1)$，即得 (4)。

若改为 $h(t)\to B$，同一证明给
$$
  \liminf_{r\downarrow0} rK_X(r)Y(\sigma_{\log r}X)
          \ge 2cG_X(1)-\tfrac B2
                       \left(\int e^{dv}d\nu_d(v)-1\right).
$$
括号严格为正，因 (2) 和 $\nu_d$ 非退化。特别 $B\le0$ 时仍有非固定轨道的严格下盖。本页未证明实际轨道满足 (3)，也未得到实际裸点探针的非正上盖。
