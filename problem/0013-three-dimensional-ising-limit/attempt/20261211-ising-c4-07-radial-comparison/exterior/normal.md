# 有限热时上盖的法向导数

Lacia，ising-07。采用[有限热时 Jensen (1)–(4)](jensen.md)及其候选前提。固定一枚题定模型的实际切线。令 $M$ 是完整内部质量，$L=\Lambda^2$，$I$ 为磁嵌入。仍写
$$
   u_t=I[e^{-tm^2}],\qquad n(t)=\int e^{-tm^2}d\rho_X(m),\quad
   p(t)=-\frac{t n'(t)}{n(t)},\qquad
   b(t)=\frac{\|\Lambda u_t\|^2}{2t n(2t)} .
$$
$p$ 是磁质量热核的对数斜率，$b$ 的分母用 $n(2t)=\|u_t\|^2$。令 $U$ 在 $(0,\pi/2)$ 上均匀，
$$
             \bar p(t)=\mathbb E\,p(t\cos^2 U).
$$

## 逐点严格代价

对任意 $t>0$，置
$$
   Z_t(y)=e^{iy L/(4t)} I\big[e^{-tm^2/(1+iy)}\big],
   \qquad
   H(t)=\frac1\pi\int_{\mathbb R}
       \log\frac{n(2t)\,n(2t/(1+y^2))}
                        {|\langle u_t,Z_t(y)\rangle|^2}
                                                \frac{dy}{y^2}.
$$
有
$$
 \boxed{\quad
     2\bar p(2t)-p(2t)-b(t)\ \ge\ H(t)\ \ge\ 0 .
       \quad}                                                       \tag{1}
$$
只要该切线没有整场尺度律，每个 $t>0$ 都有 $H(t)>0$。这里 $H(t)$ 只用单磁窗和真实长度的酉群，积分不用主值。第二个不等式由 Cauchy 逐项成立，未要求另一端误差也是某个有限和。

在前稿半平面中写 $a=1-s$，$G_s=G_{s,X}(t)$，$v_s=e^{sL/(4t)}u_t$。保留投影到 $v_s$ 的那次损失，得
$$
 \begin{aligned}
   &\int_{\mathbb R}\log n\left(\frac{2ta}{a^2+y^2}\right)
                         \frac{s\,dy}{\pi(s^2+y^2)}-\log G_s\\
   &\qquad\ge\int_{\mathbb R}
      \log\frac{G_s n(2ta/(a^2+y^2))}
          {|\langle v_s,e^{iyL/(4t)}I[e^{-tm^2/(a+iy)}]\rangle|^2}
                               \frac{s\,dy}{\pi(s^2+y^2)} .
 \end{aligned}                                                      \tag{2}
$$
两边除 $s$ 并令 $s\downarrow0$。右边用 Fatou。左边第二项用长度指数的相对余量，有 $\partial_s\log G_s|_0=b(t)$。第一项先减去在 $y=0$ 的值 $\log n(2t/a)$，该值在 $s=0$ 的导数是 $-p(2t)$。余下部分除以 $s$ 后受共同常数乘 $\log(1+4y^2)/y^2$ 支配，因 $p$ 有共同上盖。其极限为
$$
     \frac1\pi\int_{\mathbb R}
          \log\frac{n(2t/(1+y^2))}{n(2t)}\frac{dy}{y^2}
        =\frac2\pi\int_{\mathbb R}
             p(2t/(1+y^2))\frac{dy}{1+y^2}=2\bar p(2t).
$$

中间等式由两侧分别分部，最后取 $y=\tan U$。这证明 (1)，也给积分有限。若 $H(t)=0$，则 $Z_t(y)$ 全部和 $u_t$ 共线，因边界范数非零且向量连续。对应的全纯函数是
$$
               e^{(z-1)L/(4t)} I[e^{-t m^2/z}],\qquad \Re z>1 .
$$
用前稿的相同长度尾在 $a=1$ 取得边界连续，再对任意垂直于 $u_t$ 的方向作零延拓。故前稿 (3) 对每个 $r\ge1$ 成立，接同一处证明即给整场固定。反过来在固定点 $p(t)=b(t)$ 恒为磁维数减去 $1/2$，故 (1) 的两步都是等号。

## 与真面推进轨道的关系

对 $t=1$，以下条件已足够且必要于完整 C，
$$
   \boxed{\quad
        b(1)\ge p(2)
          \quad\text{对每枚满足 } p(2)\ge\bar p(2)
                     \text{ 的实际切线}.
      \quad}                                                        \tag{3}
$$
确实 $p(2)-\bar p(2)$ 是连续有界函数的沿流导数，可用
$$
     \tfrac12\mathbb E\int_{\log\cos^2 U}^0 p(2e^x)\,dx .
$$
按 $\sigma_r X=X_{[e^r]}$ 变单位，$p$ 的对数变量平移 $2r$，交换微分由共同斜率上盖和移动端点即可。若全部非固定点均给严格负导数，应用[前稿回归段](jensen.md)的相反函数得到矛盾。故 C 失败时至少一个非固定点进入 (3) 的检验，在该点由 (1) 下盖严格正而 $b(1)<p(2)$。$1$ 可换为任一共同正热时。

另用本端[真点 (1)](../ground/point.md)及所列候选输入。给定物理正高度 $T$，设
$$
        d\gamma_T(l)=\frac{2\sqrt\pi}{K_X(2T)}
                l^{-1/2}e^{-4T^2 l} n(1/(4l))\,dl\qquad(l>0).
$$
这是概率，先固定磁质量再积 $l$，用
$\int_0^\infty l^{-1/2}e^{-4T^2l-m^2/(4l)}dl=\sqrt\pi e^{-2Tm}/(2T)$
即可。记 $Q$ 为真面二次位置型，$A$ 为物理能量，$J$ 为一轴推进，$X_T=e^{-TA}\xi(0)$ 是正高度磁点。则
$$
 \begin{aligned}
    &\frac{-T^2 K_X'(2T)-
           \lim_{\theta\to\infty}Q[e^{-i\theta J}X_T]/\cosh\theta}
                   {T K_X(2T)}\\
    &\qquad=\int\big[p(2t)-b(t)\big]\,d\gamma_T(l)\\
    &\qquad\ge\int\big[2 p(2t)-2\bar p(2t)+H(t)\big]\,d\gamma_T(l),
                  \qquad t=1/(8l).
 \end{aligned}                                                      \tag{4}
$$
确实 t16w [单条线段 (1)](../../20261211-conformal-locality/light/single.md) 的对角差型等于 $2t n(2t)(p(2t)-b(t))$，代入真点 (1) 便得。$H(t)$ 在非固定点给每个 $T$ 都有的严格正项，但同一概率下的两份斜率之差没有在每条线上定号。未得到所需的反向上盖。

## 将热斜率并回实际二点

写
$$
    a(T)=-\frac{T K_X'(2T)}{K_X(2T)}-\tfrac12,\qquad
          \bar a(T)=\mathbb E a(T\cos U).
$$
令 $\gamma_T^y$ 为将 $\gamma_T$ 按 $n(2t/(1+y^2))/n(2t)$ 重权后再归一的概率，其中 $t=1/(8l)$。令 $\operatorname{Ent}(\gamma\mid\eta)=\int\log(d\gamma/d\eta)d\gamma$。则 (4) 的左端 $\mathcal P_X(T)$ 满足
$$
 \boxed{\quad
  \mathcal P_X(T)\ge 2\big[a(T)-\bar a(T)\big]
       +\int_{\mathbb R}\operatorname{Ent}(\gamma_T\mid\gamma_T^y)
                                         \frac{dy}{\pi y^2}
       +\int H(1/(8l))\,d\gamma_T(l) .
     \quad}                                                        \tag{5}
$$
第一项是 02 [切楔上盖 (4)](../../20261211-ising-c4-02-entropy/isolate/cap.md) 给出的 $2L(T)-I(T)$。后两项非负，若整场不固定则末项严格正。只要二点不是纯幂，中间项也严格正。

为证，以 $v=4T^2 l$ 换元，归一函数为
$$
        N(x)=\int_0^\infty v^{-1/2} e^{-v} n(x/v)\,dv
                                 =\frac{\sqrt x}{\sqrt\pi}K_X(2\sqrt x).
$$
因此 $-x N'(x)/N(x)=a(\sqrt x)$，而 $\int p(2t)d\gamma_T=a(T)$。

按相对熵定义，
$$
  \int\log\frac{n(2t/(1+y^2))}{n(2t)}d\gamma_T
        =\log\frac{N(T^2/(1+y^2))}{N(T^2)}
                               -\operatorname{Ent}(\gamma_T\mid\gamma_T^y).
$$
用 $dy/(\pi y^2)$ 积分。两份对数比非负，由共同斜率上盖各至多 $C\log(1+y^2)$。按 (2) 后分部，等式左边变为 $2\int\bar p(2t)d\gamma_T$，右边首项变为 $2\bar a(T)$，代入 (4) 得 (5)。若熵积分为零，则几乎处处的 $y$ 对应的重权在全部 $l>0$ 恒定，由连续性推广到每个 $y$。故 $n(cx)/n(x)$ 对任一 $0<c<1$ 与 $x$ 无关，由连续性及相乘关系得 $n$ 是纯幂，从而二点为纯幂。

$a(T)-\bar a(T)$ 是沿长度伸缩的导数，可取有界连续原函数 $\mathbb E\int_{\log\cos U}^0 a(T e^v)\,dv$。故[真点 (2)](../ground/point.md) 的下界检验可进一步只在满足 $a(1/2)\ge\bar a(1/2)$ 的实际切线上做，证明同 (3)。这里仍未证明该反向条件。
