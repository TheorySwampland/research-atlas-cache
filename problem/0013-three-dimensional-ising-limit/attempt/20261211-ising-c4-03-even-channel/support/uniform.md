# 修正压力的统一二次下盖

ising-03，Lacia。版本 1，2026-12-12 UTC。采用[端点代价 (1)–(3)](rate.md)、[磁导数点波](probe.md)、[质量内函数 (1)–(2)](inner.md)及其候选前提。以下所有常数与实际切线 $X$、$\gamma\in I=[2\delta_-,2\delta_+]$ 无关。按本端各稿，压力用增广网，易于传递的上半连续探针用磁场自身的网。

## 结论

记 $T_\gamma(X)$ 为[探针稿](probe.md#定义与结论)的非负读数。它为零即得该切线以 $d=(1+\gamma)/2$ 整场尺度协变。取[对角稿 (1)](diagonal.md)的有限压力开集 $U$ 和修正密度 $D_\gamma$，以及[端点稿](rate.md)的修正高斯压力 $B_\gamma$。存在统一 $c>0$，使

$$
 \boxed{\begin{aligned}
 D_\gamma(x)&\ge c\,T_\gamma(X)^2 e^{\gamma x-|x|}
                                    &&\text{几乎处处于 }U,\\
 2\ell_X[g]-\int L_\gamma^*\chi\,d\lambda_X
     &\ge c\,T_\gamma(X)^2\int_{\mathbb R}
                         \chi(x)e^{\gamma x-|x|}dx,\\
 B_\gamma(a)&\ge c\,T_\gamma(X)^2 (1+a)^{-(1+\gamma)/2}
                                    &&(a>0).
 \end{aligned}}                                                     \tag{1}
$$

第二行取任意实 $g\in C_c^\infty(0,\infty)$，$\chi(x)=g(e^x)^2$。无穷压力允许。对 $a$ 阶导数也有[端点稿 (3)](rate.md#结论)的对应加强，即常数取 $c_k T_\gamma(X)^2$。在全部实际切线与指数的紧集上，只要避开匹配该指数的整场固定点对，$T_\gamma$ 便有正下盖。这给出了一个对所有质量和所有高斯参数都统一的版本。

## 中线的量

令 $p(y)=1/(\pi\cosh y)$，它是条带中线的总概率核。按增广网的[标准部分](current.md#磁质量的标准部分)记 $\lambda_X=w(x)dx+\lambda_\perp$，其中 $\lambda_X$ 是全磁质量向对数轴推前。设

$$
 \begin{gathered}
   A_\gamma=\int p(y)e^{-\gamma y}d\lambda_X(y),\qquad
   G=\exp\int p(y)\log w(y)\,dy,\\
   r=\|n(i\pi/2)\|,\qquad
   \delta=A_\gamma-G e^{-(1-r)} .
 \end{gathered}
$$

若标准部分无磁质量，取 $G=r=0$。否则 $G>0$，由[对数可积性](rapidity.md#设定)。因 $\int y p(y)dy=0$，$G$ 也是 $q(y)=e^{-\gamma y}w(y)$ 的加权几何平均。由算术几何平均、[质量累计量 (2)](outer.md#质量累计量)及 $0<2\delta_-\le\gamma\le2\delta_+<1/2$，

$$
                  0\le G\le A_\gamma\le C,\qquad
                  0\le\delta\le C .
$$

下文证明两式

$$
     D_\gamma(x)\ge e^{\gamma x-|x|}\delta,\qquad
                       T_\gamma(X)\le C\sqrt\delta .               \tag{2}
$$

## 转到每个质量

$L$ 的核 $j(t)=\cosh t/(\pi\sinh^2 t)$ 支配 $p(t)$，且 $p(y-x)\ge e^{-|x|}p(y)$。因此 $r_\gamma(x)$ 的标准外项至少为 $e^{\gamma x-|x|}\int p(y)e^{-\gamma y}d\lambda_\perp(y)$。若 $G=0$，这已是所需首式。否则，熵项 $e_\gamma(x)$ 至少为

$$
             e^{\gamma x-|x|}\int p(y)h(q(x),q(y))\,dy ,
         \qquad h(c,d)=c\log(c/d)-c+d .
$$

[内函数稿 (2)](inner.md#结论)中的两核又都支配 $p(t)/4$。两边各按 $p(y)/2$ 平均，向量的均值正是 $n(i\pi/2)$。故

$$
     b(x)\ \ge\ e^{-|x|}\big(1-\Re\langle n_0(x),n(i\pi/2)\rangle\big)
                   \ \ge\ e^{-|x|}(1-r).
$$

三项合并后，提去 $e^{\gamma x-|x|}$，余下的下盖为

$$
   A_\gamma+q(x)\log(q(x)/G)-q(x)+q(x)(1-r)
                  \ge A_\gamma-G e^{-(1-r)} .
$$

这证明 (2) 首式。即使 $U$ 为空，只要 $\lambda_\perp=0$，同一估计仍给[端点稿 (1)](rate.md#结论)中允许无穷的被积密度的下盖。

## 二点控制

有

$$
 \begin{aligned}
   \int p(y)e^{-\gamma y}d\lambda_\perp(y)&\le\delta,\\
   \int p(y)h(G,q(y))\,dy &\le\delta,\qquad
                    G(1-r^2)\le C\delta .
 \end{aligned}                                                     \tag{3}
$$

第二行取 $G>0$ 时由 $A_\gamma-G\le\delta$ 和 $1-e^{-z}\ge (1-e^{-1})z$ 于 $0\le z\le1$ 得出。$G=0$ 时只需第一行和下面的零参考值。利用 $h(G,q)\ge(\sqrt q-\sqrt G)^2$ 和 Cauchy，有

$$
                \int p(y)|q(y)-G|dy\le C\sqrt\delta .
$$

因此对 $1\le R\le2$，

$$
  \left|G_4(R)-2\pi G\Gamma(4+\gamma)R^{-5-\gamma}\right|
                                         \le C\sqrt\delta .         \tag{4}
$$

确实积分中只要把 $d\lambda_X$ 换成 $G e^{\gamma x}dx$。用 (3) 及 $e^{(4+\gamma)x-R e^x}\le C p(x)$，代价正如上式。高次质量权在低端保证了该比较。

## 分数矩控制

固定 $\theta=\pi/4$。对 $G>0$，置 $q_\theta(x)=\exp(P_\theta*\log q)(x)$。由几何平均不超过算术平均、两边界核在此固定角均被 $Cp(t)$ 上盖，以及 $p(y-x)\le e^{|x|}p(y)$，

$$
 h(G,q_\theta(x))
       \le \int P_\theta(y-x)h(G,q(y))\,dy
       \le C e^{|x|}\delta .
$$

从而 $|q_\theta(x)-G|\le C(\sqrt\delta e^{|x|/2}+\delta e^{|x|})$。对 $n(x+i\theta)$ 用两边界方差公式，以 $n(i\pi/2)$ 为参考中心。中线上的方差是 $1-r^2$，所以同一核比较给

$$
        G(1-\|n(x+i\theta)\|^2)
                   \le C e^{|x|}G(1-r^2)
                   \le C e^{|x|}\delta .
$$

于是对**增广网**的分数矩 $M_4^{\rm aug}$，由[探针稿 (1)](probe.md#分数矩的一致上盖)和 $\exp(P_\theta*\log w)(x)=e^{\gamma x}q_\theta(x)$ 得

$$
       |M_4^{\rm aug}-2\pi G\Gamma(4+\gamma)|\le C\sqrt\delta .
$$

这里使用 $e^{(4+\gamma)x-e^x}(1+e^{|x|})$ 一致可积及 $\delta\le C$。若 $G=0$，增广网标准部分无单磁波，此式两项均为零。由实图包含，$M_4^{\rm aug}\le M_4$，再用 (4) 即得 (2) 次式。这里没有假定增广代数随切线连续。

## 统一性

(2) 和[端点稿末段](rate.md#固定小窗强迫两端下盖)的正积分直接给 (1)。探针稿已证 $T_\gamma$ 是非负联合下半连续函数。故在任一避开匹配固定点的紧集上取到严格正的最小值。特别若沿实际切线 $X_n\to X$、$\gamma_n\to\gamma$ 和任意正数 $a_n$ 有

$$
             (1+a_n)^{(1+\gamma_n)/2} B_{\gamma_n}^{X_n}(a_n)
                                      \longrightarrow0 ,
$$

则极限切线 $X$ 的整场按 $(1+\gamma)/2$ 伸缩。此结论允许 $a_n$ 同时逃向任一端，未将其与 $X_n$ 的取极限顺序互换。对应的实际压力上界仍缺。
