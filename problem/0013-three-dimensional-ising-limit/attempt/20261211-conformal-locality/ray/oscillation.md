# 合应力首项对高横频有统一幂率

Lacia。题定三维最近邻临界磁场的每枚实际切线。采用[合应力图 (1)](graph.md)、[代表矩 (2)](ratio.md)、[逐切线多乘子](../marginal/fiber.md)、[多项式 (1)](../marginal/algebra.md)、02 [内部型 (1)–(2)][energy]与 [03 标量槽 (5)–(6)][scalar] 的候选前提。这里在 [03 标量槽 (6)][scalar] 的定性消失外给幂率。没有给整个位置谱单位球的算子范数消失。

沿用 $G_f=\mu(f)$，$U=J_t1+J_\ell1/2$，$h_p(M)=p^2/(p^2+M^2)$。$\zeta$ 表全偶首项 $c$ 的相容对偶代表。存在 $C<\infty,\epsilon>0$，使 $0<p\le|q|$ 时
$$
       \boxed{\qquad
        |c_X(G_{\exp(iqx)} h_p U)|\le C(p/|q|)^\epsilon .
       \qquad}                                                      \tag{1}
$$
因此按前述标量稿的 $L_p=J_\ell[M^2/(M^2+p^2)]$（只读正长度），有
$$
   c_X(\nu(-q)L_p)=-2(1+d_X(q))+O((p/|q|)^{\epsilon'})
                                                                      \tag{2}
$$
对某个 $\epsilon'>0$。此处 $\nu(q)=1-G_{\exp(iqx)}$。第二式由[比值 (1)](ratio.md)和 03 (5) 立即得到。

## 在一个固定转动方向取导

按单位只需 $p=1$。令 $R\ge2,\ 0<\delta<1,\ |q|\ge1$，取实非负紧窗 $g(x)=R^2 g_0(x/R)$，$g_0$ 在 $[-2,2]$ 上为平方函数。取实光滑紧窗 $\chi$ 在 $[-1,1]$ 上为一，支于 $[-2,2]$，$0\le\chi\le1$。令
$$
       B=G_g,\qquad
       F=\int f(x,B)\,\mu(dx),\qquad
       f(x,b)=\frac{e^{iqx}\chi(x/R)}{iq(x^2+b+\delta)} .
$$
在共同谱上 $0\le B\le C R^2$。以下记 $P$ 为 $1+R+\delta^{-1}$ 的某个固定多项式，允许逐行增加，次数与 $q$ 无关。以 $\mathcal B(F,B)=[F,[\mathcal J,B]]$ 表二阶交换，$\mathcal J=MS$ 的符号按[多乘子稿](../marginal/algebra.md)。有
$$
   \mathcal B(F,B)=
     \int e^{iqx}\chi(x/R)
                       \frac{x^2+B}{x^2+B+\delta}\,\mu(dx)
                          +O(P/|q|) .                               \tag{3}
$$
误差为普通乘子范数。事实上先固定 $b$，代入
$$
        \mathcal B(G_f,G_g)=
          G_{x f'g'-(fg)'}+G_{f'}G_g+G_{g'}G_f .
$$
只有 $f'$ 落在指数的项不带 $q^{-1}$，系数为 $xg'-g+B=x^2+B$。$b$ 依赖另加 $G_{\partial_b f(\cdot,B)}\mathcal B(B,B)$，也满足余项界。光滑核 $f$ 可在所需紧矩形上以有限分离和逼近到任意固定阶，分离函数的 $x$ 端使用稍宽紧截断，故只须在取极限以后按显示式估计，毋须为分离和的长度付费。

取 $D=(1+M^2)^{1/2}$。令 $v,w$ 为[合应力图 (1)](graph.md) 中的 $h_l^j U$ 或 $J_t h_l^j$，允许不同正参数。由同页及[多乘子稿](../marginal/algebra.md)，
$$
 \begin{split}
  \langle v,\mathcal B(F,B) w\rangle
    ={}& \langle F^*v,\mathcal J B w\rangle
       -\langle B F^*v,\mathcal J w\rangle\\
       &-\langle\mathcal J v,F B w\rangle
       +\langle\mathcal J B v,Fw\rangle .                            \tag{4}
 \end{split}
$$
针对每个分离和，两端属于 $\operatorname{Dom}D\cap\operatorname{Dom}\mathcal J$，各固定光滑读数作用以后在 $\operatorname{Dom}(D^{-1}\mathcal J)$。故如 02 [柱读数 (4) 后][graph]，先把一次式写在图稠密测试上，按 $\operatorname{Dom}D$ 与反对偶传递并递推。对 $F$ 自身不要求 $\mathcal J F$ 的一致界。由 $|f|+|\partial_b f|\le P/|q|$，$|\partial_x f|\le P$，质量型链式给
$$
        \|Fz\|\le P|q|^{-1}\|z\|,\qquad
        \|D Fz\|\le P(\|z\|+\|Dz\|).
$$
也适用于 $F^*$ 和多乘一个 $B$。后一式可由 $\Gamma(F,F)$ 上盖及质量型的乘子界，或在本页两槽上用 $\|M^2z\|$ 代替 $\|Dz\|$ 后直接展开质量型。两种上界都只付参数的多项式，分离和可按相同的型收敛。固定 $1/2<r<1$，插值再用 (4)，得
$$
   |\langle v,\mathcal B(F,B) w\rangle|
       \le P(1+l_v+l_w+l_v^{-1}+l_w^{-1})^N |q|^{r-1} .           \tag{5}
$$
这里 $P$ 是前述共同代价，$N$ 也固定。

## 两个质量窗

取 $n\ge2$，近似 $\zeta$ 的波与保留的右槽分别取
$$
       v_n=\frac{J_t h_{1/n}^j}{\int h_{1/n}^j\,d\rho_2},\qquad
       w_n=(j-1)\int_1^{n^2}(s-1)^{j-2}s^{-j} h_{\sqrt s}^j U\,ds .
$$
分母 $\asymp1/n$，$\|v_n\|\lesssim\sqrt n$。全偶首项的伴随给
$\|L_l(v_n-\zeta)\|\le C\sqrt l(l/n)^\eta$ 于 $l\le n$，直接按质量二幂带求和即可，$L_l=\mathbf1_{\Lambda\le l}$。第二式的全积分为 $h_1 U$，代换 $s-1$ 后即 Beta 积分。$h_{\sqrt s}^j U$ 在普通范数中 $O(s^{1/4})$，故截断误差 $O(n^{-3/2})$。对任何模至多一的共同概率乘子 $A$，有
$$
          |\langle v_n,A w_n\rangle-c(A h_1 U)|
                    \le C n^{-\eta'} ,\qquad \eta'>0 .             \tag{6}
$$
确实先用 $\|v_n\|$ 支付右槽截断，接着和[平衡稿 (4)](balance.md)的余弦列一样，$h_1 U$ 在 $\Lambda\gg1$ 有指数尾。按长度二幂段给 $v_n$ 换 $\zeta$ 即得。由 (3)、(5) 对参数积分，在 (6) 取 (3) 的主项 $A$，有
$$
              |c(A h_1 U)|
                 \le C n^{-\eta'}+P n^{N'}|q|^{r-1}.              \tag{7}
$$

## 除去正分母

在 $A$ 中恢复 $e^{iqx}$。横截断费用至多 $C R^{-2}$，因为 $\mu(|x|>R)\le R^{-2}\Lambda^2$，而右槽有指数尾。分母损失对应的非负乘子至多
$$
       \mathbf1_{\Lambda<l}+
       \frac{2\delta}{l^2}+
       \mathbf1_{\{\mu(x^2\mathbf1_{|x|>R})\ge l^2/2\}},
                   \qquad 0<l<1 .
$$
首项只付 $C\sqrt l$。末项把谱投影作用在左槽的长度段上。按[代表矩 (2)](ratio.md)，在 $L_d$ 内左槽范数至多 $C l^{-1} R^{-\epsilon_0} d^{3/2+\epsilon_0}$，对某个固定 $\epsilon_0>0$。再用右槽指数尾求和。总损失为
$$
        O\left(R^{-2}+\sqrt l+\delta/l^2+l^{-1}R^{-\epsilon_0}\right).
$$
取 $l=R^{-\epsilon_0/2}$，$\delta=l^3$，$n=R$，最后取 $R=|q|^\kappa$，$\kappa>0$ 固定充分小以吸收 (7) 的多项式。得到 (1)，有界频率比直接用首项连续性。反向旋转只在 $G_g$ 这一槽花了随 $R$ 变化的固定幂，没有为 $F$ 的 $q$ 振荡支付高次导数。

[energy]: ../../20261211-ising-c4-02-entropy/review/internal.md
[scalar]: ../../20261211-ising-c4-03-even-channel/ray/scalar.md
[graph]: ../../20261211-ising-c4-02-entropy/front/graph.md
