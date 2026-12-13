# 逆质量迹的两份预解与交叉位置极限

Lacia，ising-max-02。沿用[纵向预解 (1)–(3)](longitudinal.md)、[通量首项 (1)–(2)](flight.md)、[交叉核 (1)–(3)](kernel.md)及其候选前提。同一枚实际切线上用 $V_t=J_\ell[M^2e^{-tM^2}]$、$L_p=J_\ell[M^2/(M^2+p^2)]$，与平面剪切测度 $k_X(x)dx$。所有位置乘子均先限在距零正距的环上。

## 结论

存在对称正半定核 $G_X(p,q)$，在 $\Re(p^2),\Re(q^2)>0$ 与正实参数相接的扇区按两变量全纯，实 $p,q>0$ 时满足
$$
 \boxed{\begin{gathered}
   \langle L_p,\mu(g_R)L_q\rangle
       =a_R(g)G_X(p,q)+o(R^{-3}),\qquad
   |G_X(p,q)|\le C/(pq),\\
   a_R(g)=\int g(x/R) k_X(x)\,dx .
 \end{gathered}}                                                    \tag{1}
$$
$g\in C_c^\infty(\mathbb R^\times)$，误差对固定切线在正紧参数段局部一致，允许参数导数。未给严格幂余量。用 $\Re(p^2)>0$ 的复化时左槽取 $\bar p$。若 $A^\Theta_X(r,w)$ 表[纵向稿 (3)](longitudinal.md)中的 $B$ 在
$$
       \sigma=w,\qquad \sigma'=1-w,\qquad
       d_1=d_2=r^2/4,\qquad y=z=\tau=0
$$
的取值，$0<w<1$，则
$$
 \boxed{\qquad
    G_X(p,q)=\frac1{8\pi^2}\int_0^1
       (\mathcal F_7 A^\Theta_X)
                    ((1-w)p^2+wq^2,w)\,dw .
 \qquad}                                                           \tag{2}
$$
$\mathcal F_7$ 仍为 $r$ 的七维径向 Fourier 变换，取平方频率。此处用的是两个真实迹点、两楔之间的切口，端点按下述局部可积延拓。没有对 $\Theta$ 的真空点波施未经证明的锐面磁场负阶估计。

## 热时的弱极限

先取 $g\ge0$ 非零，$R\ge1$，定义
$$
      K_R(t,s)=a_R(g)^{-1}
                  \langle V_t,\mu(g_R)V_s\rangle .
$$
由纵向稿 (1) 及 $a_R(g)\asymp R^{-3}$，在每个正二幂段有
$$
      \int_b^{2b} K_R(t,t)\,dt\le C_g,\qquad
      |K_R(t,s)|^2\le K_R(t,t)K_R(s,s).
                                                                    \tag{3}
$$
所以在每一对这样的段上二次范数一致有界。可同时抽取局部弱二次极限 $K(t,s)$，在正象限作为测试核正半定，在同一对段上有相同的二次范数上盖。实性从 $V_s$ 的实结构和实位置概率得到。

在上述构形代入纵向稿 (2)，以 $l=1/(2\beta)$ 换元。两份横向 Gaussian 之积抽去积分 $1/(2\sqrt{\pi l})$ 后成为均值零、方差 $2w(1-w)l$ 的 Gaussian。对 $r,w$ 内紧段作测试，有
$$
          A^\Theta_X(r,w)=\frac1{16\pi^{3/2}}
              \int_0^\infty l^{-5/2} e^{-r^2/(4l)}
                                  K(l(1-w),lw)\,dl .               \tag{4}
$$
为核验删去 Gaussian 位移，先在 $l\in[L^{-1},L]$。$|Y|\le c_g R$ 时，
$$
      |g_R(Y+x)-g_R(x)|\le C_g |Y| R^{-1}
                              \mathbf1_{\{|x|\ge c_g R\}} .
$$
用 (3) 同样的上盖，$l,w$ 同时积分，费用 $O_L(1/R)$。其外 Gaussian 费用指数小。一般 $l$ 仍在 $|Y|\le c_g R$ 上对两项直接用远环的 (3) 上盖，$l$ 趋零由正距指数控制，趋无穷按二幂积分可和。在 $|Y|>c_g R$ 上，用原波范数 $\|V_{lw}\|\le C_w l^{-5/4}$，除以 $a_R(g)$ 后全轴代价至多
$$
                 C R^3\int_0^\infty l^{-5} e^{-cR^2/l}dl
                       \le C R^{-5} .
$$
先对内紧 $w$ 使用。这证明 (4)。以 $a=1/(4l)$，对 $r^2$ 的 Laplace 变换可唯一恢复与任意内紧份额测试配对后的 $K$。两端的多项式增长及零端可积性来自 (3)。故整个族只有一个极限，且与非负非零 $g$ 无关。

在 $l\asymp L, w\asymp\epsilon\le1/4$ 时，以 $t=l(1-w),s=lw$，由 Jacobian $l$ 和 (3) 得
$$
        \int_{l\asymp L,\,w\asymp\epsilon}
                      |K(l(1-w),lw)|\,dw\,dl
                                      \le C\sqrt{\epsilon}.
$$
因为矩形面积 $O(L^2\epsilon)$，开根后还要除以 $L$。$w$ 靠一同理。因此 (4) 给出 $\int_0^1 |A^\Theta_X(r,w)|\,dw\le C r^{-5}$，两端宽 $\epsilon$ 上多收 $\sqrt\epsilon$。这正是 $r$ 近零七维可积的范围。这里 $r$ 是真实点间隔。该量纲也由换元直接核对。取 $X_d=X(d\,\cdot)/\sqrt{K_X(d)}$，则 $V_{d^2t}$ 的范数换元因子为 $d^{-5/2}$，$a_{R,X}(g)=d^{-3}a_{R/d,X_d}(g)$，故 $K_X(d^2t,d^2s)=d^{-2}K_{X_d}(t,s)$，代 (4) 得 $A_X^\Theta(dr,w)=d^{-5}A_{X_d}^\Theta(r,w)$。此句下标化的二变量 $K$ 仍指热时核，一变量 $K_X(d)$ 为磁二点。

## 预解

由 (3) 及二幂 Cauchy，核 $K_R$ 对 $e^{-p^2t-q^2s}$ 的积分绝对可和，在两小端的截断代价各为时间上端的平方根量级，正无穷端有指数。故由热波的局部弱收敛给
$$
           G_X(p,q)=\int_0^\infty\!\int_0^\infty
                         e^{-p^2t-q^2s}K(t,s)\,dt\,ds .
$$
这正是 (1)，正性与绝对上盖也可直接由纵向稿 (1) 得到。一般 $g$ 分解为同一紧环内两个非负光滑测试的差，误差用 $o(R^{-3})$。紧复参数和每个固定导数只多有限个热时多项式。最后对 (4) 作七维变换，因子 $(4\pi l)^{7/2}/(16\pi^{3/2}l^{5/2})=8\pi^2 l$。同[交叉核稿的径向测试](kernel.md)，先配正紧平方频率，去端点用上面的 $\sqrt\epsilon$ 费用，正热时积分保证正频率上函数版本，得 (2)。
