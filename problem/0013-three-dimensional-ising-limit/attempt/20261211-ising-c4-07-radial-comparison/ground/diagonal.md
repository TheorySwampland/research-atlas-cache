# 变高度磁窗与二次时钟的二阶差

本端 ising-c4-07，Lacia。采用[高度导数 (1)–(3)](height.md)、[坐标 (2)](coordinate.md)、t16w [任意阶点导数](../../20261211-conformal-locality/local/point.md)、t16x [磁面导子](../../20261211-ising-kac-fold/generator/commutator.md)及各自候选前提。下文取固定实际切线上的去常数二次空间，$f$ 为光滑紧支面窗，$w(x)=1+|x|^2$。写 $\mathsf D=\mathsf D_y$，$A$ 为物理生成元，$B=L_w$。令
$$
    X_t(f)=e^{-tA}\xi(f),\qquad
    Y_s(f)=\int f(x)u_{s w(x)}^x\,d^2x,\qquad
    Z_s(f)=e^{-s B}\xi(f),
$$
其中 $u_t^x$ 是正高度磁点预测。两种时间的参数均为正。

## 结论

在 $s\downarrow0$ 时有二次强极限
$$
 \boxed{\begin{aligned}
  \mathcal R_s(f)&:=B Y_s(f)+Y_s'(f)=B Y_s(f)-A Y_s(wf),\\
     s^{-1}\mathcal R_s(f)&\longrightarrow 2\mathsf D\xi(w f),\qquad
     \mathcal R_s'(f)\longrightarrow 2\mathsf D\xi(w f),\\
  s^{-2}\big(Z_s(f)-Y_s(f)\big)&\longrightarrow-\mathsf D\xi(wf),\\
  s^{-1}B\big(Z_s(f)-Y_s(f)\big)&\longrightarrow0 .
 \end{aligned}}                                                      \tag{1}
$$
最后一行的 $B$ 也可换为 $A$ 或刚体推进 $J_i$，由共同图估计。此处的二次时钟取最大型域，未用原始磁窗是其型核的假定。

## 变高度的代入

令 $R_h(t)=B X_t(h)-A X_t(w h)$。对每个 $j=0,1,2,\ldots$，同一紧支集 $K$ 中的光滑窗 $h$ 有
$$
    \|\partial_t^j R_h(t)\|\le C_{K,j} t^{1-j}\|h\|_{C^1},
                            \qquad 0<t\le 1.                         \tag{2}
$$
具体地，按[高度导数 (1) 前](height.md)分解。对 $2t X_t(-\operatorname{div}(x h))$ 逐次在传递上用谱界即可。另一项在 $j=0$ 用 t16x [强入口 (1)–(3)](../../20261211-ising-kac-fold/generator/strong.md)证明中的可和上盖。对 $j\ge2$，将[高度稿 (2)–(3)](height.md)中的低端换成 $t^j\partial_t^j X(x,t)/g(t)$ 的同壳代表。该稿两近端和分离簇估计均只要求此代表有固定上确界与同一支撑，[点插入末段](../../20261211-conformal-locality/local/point.md)已给任意固定阶。故将两处 $\partial_t^2$ 同换成 $\partial_t^j$、两处 $t^2/g(t)$ 同换成 $t^j/g(t)$，得到 $t^{j-1}$ 乘积分后的同一上盖，其中 $h$ 的费用至多 $C_K\|h\|_\infty$。$j=1$ 用 $j=0,2$ 在 $[t,2t]$ 取差商即可，接近一时可用 $[t/2,t]$。这里只用有限个固定阶数。

说明为何可以在 (2) 及其一阶极限中把高度 $t$ 换成 $s w(x)$。取固定区间 $[a,b]\subset(0,\infty)$，内含 $w(K)$，$\chi\in C_c^\infty((a,b))$ 在该集上为一。令 $L=b-a$，$\omega=2\pi/L$。对族 $G_h(t)$，记
$$
  \operatorname{diag}_s(G,f)
     =\frac1L\sum_{n\in\mathbb Z}\int_a^b
             \chi(q)e^{-in\omega q}\,G_{f\exp(in\omega w)}(s q)\,dq .
                                                                    \tag{3}
$$
对 $G=X,R$ 及其所需导数，固定 $s>0$ 时此式就是在积分中的位置 $x$ 代入 $q=w(x)$。确实在正距紧高度区间，点预测及其任意固定阶高度导数都有共同壳代表，并在 $A,B$ 的算子图中有一致上盖。对 $B$ 用[通量稿](../../20261211-tangent-uniqueness/harnack/rotation/flux.md)的正高度紧支有界输入及[二次图末段](../../20261211-tangent-uniqueness/harnack/rotation/radial.md#由整排交线改成单个中心)。逐点对 $q$ 作光滑 Fourier 展开后可积分，也可先在共同壳的有界代表范数中展开。于是 $Y_s(f)=\operatorname{diag}_s(X,f)$，$Y_s'(f)=-A Y_s(w f)$，$\mathcal R_s(f)=\operatorname{diag}_s(R,f)$，$\mathcal R'_s(f)=\operatorname{diag}_s(R',w f)$。

对 $s^{-1}\mathcal R_s,\mathcal R_s'$，在 (3) 中按 $q$ 分部四次，(2) 给第 $n$ 项一致上盖 $C_f(1+|n|)^{-3}$。其中窗的一阶导数耗一个频次。按[高度导数 (1)](height.md)与 t16x [强入口 (1)](../../20261211-ising-kac-fold/generator/strong.md)，对固定 $n,q$ 可分别把 $s^{-1}R_h(sq),R_h'(sq)$ 换成 $2q\mathsf D\xi(h),2\mathsf D\xi(h)$。求和即把 $q\chi(q)$ 或 $\chi(q)$ 的光滑 Fourier 级数在 $w(x)$ 处重合，$\mathsf D\xi$ 对窗连续，给 (1) 的第二行。对 $X$ 同理，$t^j A^j X_t(h)$ 在 $j\ge1$ 时强趋零，$j=0$ 时趋于 $\xi(h)$，并有固定紧支上 $C_{K,j}\|h\|_\infty$ 的上盖。故
$$
   Y_s(h)\longrightarrow\xi(h),\qquad
   s^j A^j Y_s(h)\longrightarrow0\quad(j\ge1).                    \tag{4}
$$
水平平移可先对等高度窗求导。改用变高度窗后，链式法则给
$$
    \partial_iY_s(h)=Y_s(-\partial_{x_i}h)
                                +s A Y_s\big((\partial_{x_i}w)h\big).
$$
因此 $\partial_iY_s(h)\to\partial_i\xi(h)$，$s A\partial_iY_s(h)\to0$。同样刚体式变为
$$
       J_iY_s(h)= A Y_s(x_i h)+s\partial_i Y_s(w h).               \tag{5}
$$

## 两种传递之差

由 (4) 和 (1) 首行积分，
$$
   Z_s(f)-Y_s(f)=-\int_0^s e^{-(s-u)B}\mathcal R_u(f)\,du .
$$
把 $\mathcal R_u=u(2\mathsf D\xi(w f)+o(1))$ 代入，得到 (1) 第三行。对 $B$ 图先用谱截断，由 $\mathcal R_0=0$ 及 $\mathcal R'$ 有界有
$$
  B(Z_s(f)-Y_s(f))
        =-\int_0^s \big(I-e^{-(s-u)B}\big)\mathcal R'_u(f)\,du .
$$
因 $\mathcal R_u'$ 趋于一个固定二次向量，右端为 $o(s)$，并可解除谱截断。证 (1)。
