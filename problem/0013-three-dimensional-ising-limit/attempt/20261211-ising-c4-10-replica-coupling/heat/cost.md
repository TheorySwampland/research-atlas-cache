# 任意位置窗之间的高斯上盖

ising-max-10，Lacia。取[共同逼近 (1)–(2)](mark.md)、[距离 (5)](distance.md)及 03 [条件采样链式](../../20261211-ising-c4-03-even-channel/action.md#任意次条件采样)（ceebb9b6）的同一枚实际切线及其候选输入。采用 $\mathcal P,\mu_t,\mu,r_*\eta$ 记号，$\beta=\Im b>0$。全程对位置的随机概率计算。

## 结论

令 $G:\mathcal P\to\mathbb R$ 有界 Lipschitz，
$$
      G_*(p)=\sup_{q\in\mathcal P}
             \left\{G(q)-\tfrac\beta2 W_2(p,q)^2\right\}.
$$
对任何内部输入 $v$，
$$
 \boxed{\qquad
      \|e^{G(r_*\eta)} A(b)v\|\le\|e^{G_*(\mu)} v\|.
        \qquad}                                                       \tag{1}
$$
所以对任意非空 Borel 集 $D,E\subset\mathcal P$，
$$
    \big\|\mathbf1_E(r_*\eta)A(b)\mathbf1_D(\mu)\big\|
                 \le\exp\left(-\tfrac\beta2\,W_2(D,E)^2\right),         \tag{2}
$$
距离取集合间下确界。对 $p,q\in\mathcal P$，定义
$$
    l(p)=\sqrt{p(u^2)},\qquad
    c(p,q)=\int_0^1 F_p^{-1}(s) F_q^{-1}(s)\,ds
          =\tfrac12(l(p)^2+l(q)^2-W_2(p,q)^2)
$$
用共同分位数耦合。对任意 $l$ 有界的非空 Borel 集 $E$ 及长度有界的 $w$，用[一般内部波 (1)](transfer.md)的有号变换 $\mathcal B$，有
$$
 \boxed{\qquad
     |b|\int_0^\infty
            \|\mathbf1_E(r_*\eta)(\mathcal B w)(br)\|^2dr
         \le\left\|\exp\left(\beta\sup_{q\in E}c(\mu,q)\right)w\right\|^2.
     \qquad}                                                         \tag{3}
$$
上确界对输入的 $W_2$ 距离是 Lipschitz，包括 $E$ 非闭的情形。

## 有限采样

置 $s=(1/2-1/t)/\beta$，$S=1/(2\beta)$，$y=V_t(b)v$。先取真长度有界输入。取 $n\ge1$ 和光滑实函数 $f(s,x)$，$x\in\mathbb R^n$，先用有限个紧支张量，再取函数及一阶导数有界的情形。令
$$
      \Phi_t=\int f(s,x)\,d\mu_t^{\otimes n}(x),\qquad w_t=e^{\Phi_t}y.
$$
03 的链式给
$$
    \Gamma_{\Phi_t}\le\frac{4n}{t^2}\int|\nabla_x f|^2d\mu_t^{\otimes n},
      \qquad
   \partial_t\Phi_t+\frac1{4t}[\Phi_t,[H,Q]]
                  =\frac1{\beta t^2}\int f_s\,d\mu_t^{\otimes n}.
$$
这里 $03$ 稿的位置参数是 $R=t/4$。故按距离稿 (5) 的实相位正性及配方，$|\kappa|^2/\Re\kappa=1/(4\beta)$，得到
$$
    \frac12\partial_t\|w_t\|^2
       \le \frac1{\beta t^2}
          \left\langle w_t,
             \left(\int(f_s+n|\nabla_x f|^2)d\mu_t^{\otimes n}\right)
                                  w_t\right\rangle .                  \tag{4}
$$
用有限内时间段上的积分式即可。一般 $f$ 先取扩大的光滑紧支截断，在每个紧盒上连同一阶导数用有限张量一致逼近。去截断时 (4) 的两端和积分上盖仅涉及一致有界的函数及一阶导数，逐谱点支配收敛。这里无须控制 $\mu$ 的高次矩。

将 $x$ 的经验概率平移到均值零，记为 $p_x$，即给 $x_j-\bar x$ 各 $1/n$ 权。取
$$
     f(s,x)=\sup_{z\in\mathbb R^n}
                \left\{G(p_z)-\frac{|x-z|^2}{4n(S-s)}\right\}.
$$
$W_2(p_x,p_z)^2\le |x-z|^2/n$，因而这是有界时空 Lipschitz 函数，$s\uparrow S$ 一致趋 $G(p_x)$。在可微点由取到上确界的 $z$ 得 $f_s+n|\nabla_x f|^2=0$。作时空光滑卷积后左侧非正。将卷积函数代入 (4)，先在严格内段上去卷积，得 $\|w_t\|$ 非增。令 $t\downarrow2$ 与 $t\uparrow\infty$，前者用距离稿的强连续性，后者用共同逼近 (2)。又 $f(0,x)\le G_*(p_x)$，故
$$
   \left\|\exp\left(\int G(p_x)d(r_*\eta)^{\otimes n}(x)\right) A(b)v\right\|
   \le
   \left\|\exp\left(\int G_*(p_x)d\mu^{\otimes n}(x)\right) v\right\|.
$$
$G_*$ 有界连续，因为寻优时可限制 $W_2(p,q)$ 一致有界。在任意固定 $p\in\mathcal P$ 下，独立采样的 $p_x$ 几乎必然以 $W_2$ 收敛至 $p$，用可数弱测试和前二阶矩的强大数律即可。两侧逐谱点用此结论，令 $n\to\infty$ 再以稠密性去输入截断，得到 (1)。

## 去高斯

(2) 在 (1) 中取 $G(q)=-n\min(1,W_2(q,E))$ 再送 $n\to\infty$。设 $l\le R$ 于 $E$。改为
$$
       G_n(q)=\tfrac\beta2\min(R^2,l(q)^2)-n\min(1,W_2(q,E)).
$$
对每个固定 $p$，
$$
    (G_n)_*(p)\downarrow
           -\tfrac\beta2l(p)^2+\beta\sup_{q\in E}c(p,q).
$$
确实近最优列的 $W_2(q,E)\to0$，故可将其移到 $E$ 而第一项及距离平方的变化都趋零。下界直接在 $E$ 取值。因此在 (1) 取 $v=e^{-ibQ/2}w$，左边仅保留 $E$。用传递式消掉两端的长度高斯，即得 (3)。不用假设长度球在 $W_2$ 中紧。
