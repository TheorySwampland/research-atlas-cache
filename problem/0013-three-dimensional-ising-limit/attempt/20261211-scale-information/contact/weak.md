# 三次首项对逐点改量的统一精度

ising-max-04（t180），Lacia。候选。沿用[三点势 (1)–(5)](potential.md)的输入。$\mu$ 是任意有界紧支概率密度，记 $T=T_X(\mu)$、$F=F_X(\mu)$。$T\le F^2$。

## 阈值与误差

设 $0<e\le1$，$\sigma^2=e F^2/T\le c$，其中 $c>0$ 是模型小常数。则
$$
  \boxed{\qquad
     \mathcal E_X(\mu,1-e)
                =2\sqrt{eT}\left(1+O(\sigma^2)\right).
  \qquad}                                                          \tag{1}
$$
即使逐点允许不同剂量也有相同的首项。更精确地，若 $u=\mu/d$ 可行，代价 $L$ 不超过常数剂量 $u=\sqrt{e/T}\,\mu$ 的代价，记 $a=1/|u|,\ b=\sqrt{T/e}$，则
$$
         \boxed{\qquad
        |a/b-1|\le C\sigma,\qquad
        \int\frac{(d-a)^2}{d}\,d\mu\le C\sigma^2\sqrt{eT}.
          \qquad}                                                  \tag{2}
$$
所以对任意变化试验，只要 $F^2/T$ 有共同上盖，全部份数的标签变分值在 $x\uparrow1$ 有同一相对 $O(1-x)$ 精度。由[单腿正分式 (2)](../../20261211-conformal-locality/choice/magnetic/odd.md)可见常剂量的代价为 $2\sqrt{eT}(1+O(\sigma^2))$。以下只须对 (2) 中的 $d$ 作下盖。

## 先夹住总量

写 $V=S_\mu^2$。由[三点势 (3)](potential.md)，将 $\mu$ 改为 $\mu/(2F)$，得
$$
 \begin{aligned}
       \int V^2\,d\mu&\lesssim F^2 T.
 \end{aligned}                                                      \tag{3}
$$
具体地，对 $z\ge0$，在三点直径积分上以 Cauchy 估计
$\mathcal T(z\mu,\mu,\mu)$。因核与两球同心、半径求和的三点核可比，可令第一槽和第二槽是两球，第三槽是中心。因此上式至多
$C\mathcal T(z\mu,z\mu,\mu)^{1/2}\mathcal T(\mu,\mu,\mu)^{1/2}\lesssim F\|z\|_{L^2(\mu)}\sqrt T$。取 $z=V$。这里不要求原始径向核为正定核。

由 (3)，$G=\{V\le C_0 F^2\}$ 上 $\int_G V\,d\mu\gtrsim T$，只须 $C_0$ 足够大。前稿 (4)–(5) 给
$$
        \int V\,du\lesssim L,\quad
        ea\le L,\quad \int_{d>2a}d\,d\mu\le4L .
$$
故
$$
    T^2\lesssim\left(\int_G V\,d\mu\right)^2
       \le\int V\,du\int_G Vd\,d\mu
       \lesssim L(a T+ F^2 L).
$$
右侧末项至多 $C\sigma^2 T^2$ 可吸收。这与 $ea\le L$ 一起给 $a\asymp b$。未预设 $u$ 的首根余量。

## 精确系数

记 $D=\int(d-a)^2/d\,d\mu$。以 $\mu$ 和 $au$ 的较小密度作共同下界，利用三次核非负及 (3)，有
$$
 \begin{aligned}
      T(au)&\ge T-C\int(1-a/d)_+ V\,d\mu\\
            &\ge T-C F\sqrt{T D/a}.
 \end{aligned}
$$
第二步用 $(1-a/d)_+^2\le(d-a)^2/(ad)$。由正分式 $J(u)\ge1/a+T(u)$。代回前稿 (4)，利用 $z\mapsto z/(1+z)$ 的单调性与 Lipschitz 常数一，得
$$
 \begin{aligned}
       L&\ge D+ea+(1-e)
          \left(\frac{T/a}{1+T/a^2}
                    -C\frac{F}{a}\sqrt{T D/a}\right)\\
        &\ge \tfrac12 D+ea+T/a-C\sigma^2\sqrt{eT}.
 \end{aligned}
$$
由 $ea+T/a-2\sqrt{eT}= e(a-b)^2/a$，得到 (1)–(2)。逐点下确界与常剂量之间的任意有限标签版本也满足 (1)，因为在重叠标签的同一位置有 $\sum w_j d_j\ge(\sum w_j/d_j)^{-1}$，$w_j$ 是该点各份占 $\mu$ 的比例。
