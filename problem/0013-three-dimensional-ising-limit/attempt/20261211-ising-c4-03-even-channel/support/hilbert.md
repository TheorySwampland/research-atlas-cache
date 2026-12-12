# 正能量点波的 Hilbert 变换与凸序

ising-03，Lacia。版本 1，2026-12-12 UTC。本页为纯分析计算，用于[一枚格点自旋](site.md)。与[线段凸序](triangle.md)的区别在于不要求虚能量上的核有符号。这里直接使用实轴的 Hilbert 变换。

## 卷积恒等式

固定 $0<c<1/2$，令

$$
      g_c(E)=\mathbf1_{\{E>0\}}E^c e^{-E},\qquad
      H g(x)=\frac1\pi\operatorname{PV}\int_{\mathbb R}
                                   \frac{g(y)}{x-y}\,dy .
$$

记正时间 Fourier 投影为 $\Pi=(1+iH)/2$，负时间投影为 $\Pi_-=1-\Pi$。设实光滑函数 $h$ 及其一、二阶导数的绝对值均受 $C(e^{a x}+e^{b x})$ 控制，其中 $-1<a\le b<1$。写 $g=g_c$。有

$$
 \boxed{\begin{aligned}
  &2\int_\mathbb R h(\log |x|)|\Pi_-g(x)|^2dx
          -\int_0^\infty h(\log E)g(E)^2dE\\
  &=\frac12\int_\mathbb R h(\log |x|)
                                \big((Hg(x))^2-g(x)^2\big)dx
    =\mathcal P_c[h''] ,
 \end{aligned}}                                                       \tag{1}
$$

其中 $\mathcal P_c$ 为正积分

$$
 \begin{aligned}
   \mathcal P_c[k]
    =\frac1{2\pi^2}\iint_{E,F>0}&
         g_c(E)g_c(F)\frac{\log E-\log F}{E-F}\\
    &{}\times\int_0^1\!\!\int_\mathbb R
              \log\coth(|u|/2)\,
              k((1-v)\log E+v\log F+u)\,du\,dv\,dE\,dF .
 \end{aligned}                                                       \tag{2}
$$

特别 (1) 在 $h$ 凸时非负。负时间投影作用于正能量单侧的 $g$。第一行的谱权是偶延拓，两个条件都用在计算中。

## 两侧 Cauchy 积分

取上、下半面的 Cauchy 积分 $C_\pm g$，核分别为 $\pm(2\pi i)^{-1}(E-z)^{-1}$。边值分别是 $\Pi g,\Pi_-g$。在相应闭半面有

$$
      |C_+g(z)|\le\frac{C_c}{1+|z|},\qquad
  \boxed{\quad
      \frac{c_c}{1+|z|}\le |C_-g(z)|
                                \le\frac{C_c}{1+|z|}.
             \quad}                                                 \tag{3}
$$

端点 $E=0$ 的 Hölder 正则性已足够给出两侧的连续边值和有界性。具体在 $|E-\Re z|<1$ 的对称段减去中心值，余项可由 $C|E-\Re z|^{c-1}$ 支配，常数项的对称积分有界并有单侧极限。大端用

$$
      z\int\frac{g(E)}{E-z}dE
                   =-\int g+\int \frac{E g(E)}{E-z}dE .
$$

末项在 $|z|\to\infty$ 时一致趋零。若虚部大，直接用一次范数。若实部大，近实部小段扣常数后用 $E g(E)$ 的尾和导数尾，远处用一次范数截断。故无穷端得两侧所需阶数。下半面的积分在内部有定号的虚部，正实轴上有严格正的 $g/2$ 作为 $C_-g$ 的实部。负实轴及零端由 $g(E)/(E-x)$ 的正积分给出非零值，零端积分为 $\Gamma(c)$。紧性给 (3)。以上常数在 $c$ 的任一内紧段可统一。

## 两次反对称化

先取 $w(x)=h(\log|x|)$，$h$ 光滑紧支。对实 $g$ 有

$$
                 (Hg)^2-g^2=2H(g\,Hg).
$$

可从 $(g+iHg)^2$ 位于正时间子空间得到，先看光滑紧支的 $g$，或直接用 (3) 确保上半面 Hardy 平方可积函数的平方仍在该空间内。把 $H$ 向另一槽移，令

$$
  I_h(E)=\operatorname{PV}\int_\mathbb R \frac{w(x)}{x-E}dx
            =\int_0^\infty
                 \frac{h(\log E+t)-h(\log E-t)}{\sinh t}\,dt ,
                \qquad E>0 .
$$

第二式将正负轴合并后取 $x=Ee^t$。零点的对称主值在换元后有 $O(\epsilon^2)$ 的截断长度差，被积式仅有一阶奇异。于是

$$
 \begin{aligned}
 \frac12\int w\big((Hg)^2-g^2\big)
     &=\frac1\pi\int I_h(E)g(E)Hg(E)dE\\
     &=\frac1{2\pi^2}\iint_{E,F>0}g(E)g(F)
                       \frac{I_h(E)-I_h(F)}{E-F}\,dE\,dF.
 \end{aligned}
$$

第二步先作 $|E-F|>\epsilon$ 对称截断，按二次空间 Hilbert 变换收敛去截断。右侧差商由下面的正核绝对可积上盖控制。最后

$$
       \frac{d}{dx}I_h(e^x)
        =\int_0^\infty\frac{h'(x+t)-h'(x-t)}{\sinh t}dt
        =\int_\mathbb R\log\coth(|u|/2)\,h''(x+u)du ,
$$

用到 $\int_{|u|}^\infty dt/\sinh t=\log\coth(|u|/2)$。在 $\log E,\log F$ 之间积分，得到 (1)–(2)。

## 去截断

一般 $h$ 先乘 $\chi(x/L)$，其中 $\chi$ 光滑紧支且近零恒一。$L\ge1$ 时两阶内保持同一指数上盖。左侧用 (3)，近零只须 $a>-1$，远端只须 $b<1$。右侧的 $u$ 积分对任一 $-1<r<1$ 都有有限的 $e^{ru}$ 矩。其余权 $E^{(1-v)r}F^{vr}$ 可用 $E^r+F^r$ 上盖。在 $0<E<F$ 令 $E=tF$，则差商与 $dE$ 的乘积为 $|\log t|dt/(1-t)$，乘 $g(E)g(F)$ 后只须

$$
        \int_0^1 \frac{|\log t|}{1-t}
                            (t^{c+r}+t^c)dt<\infty,\qquad
        \int_0^\infty F^{2c+r}e^{-F}dF<\infty .
$$

故可按支配收敛去掉截断。在 $c$ 与 $r$ 的任一内紧段仍有指数余量，允许附加固定次对数。特别在 (2) 中把 $c$ 和 $r$ 在该紧段的小复邻域内作全纯变化也允许逐项积分。
