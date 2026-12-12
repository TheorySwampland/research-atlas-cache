# 任意递增内读数的相对外壳上盖

固定原格的临界零场自由态 $\mu$，$E$ 表其期望，$G$ 为二点，$g_R^2=G(0,\lfloor R\rfloor e_1)$。对局部实函数 $H$，仍写
$$
             \ell(H)=\lim_{|y|\to\infty}
                                   \frac{E[H\sigma_y]}{G(0,y)} .
$$
使用 t13s [有号投影 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)、[外壳导数 (1)–(3)](../../20261211-tangent-uniqueness/field/cube/derivative.md)、[同异号比较 (4) 的证明](../../20261211-tangent-uniqueness/core/surface.md#对称面上的极小化只需一枚剂量)及 ising-c4-05 [有号中转 (1)、(2)、(5)](../../20261211-ising-c4-05/relay.md)的候选输入。以下先核对有号背景的单站延伸，再去掉单站限制。

## 结论

记 $I=Q_R$，$S=\partial Q_{3R}$，$R\ge1$ 为整数。取任意 $I$ 上的权 $U\ge0$，$EU=1$。只要求重权后的 $I$ 内自旋边际正关联，即任意两个递增函数协方差非负。任意有号实场及有号硬钉的权都满足要求，也允许任意保持此边际性质的其它权。给 $I$ 内任意递增实函数 $F$，写
$$
        m=E[UF],\qquad H=U(F-m),\qquad
        \beta=\ell(H).
$$
则
$$
        \boxed{\quad \beta\ge0,\qquad
              \|E[H\mid \sigma_S]\|_\infty\le C g_R\beta .\quad}
 \tag{1}
$$
常数不依赖权、读数、记录概率或 $\beta$ 的大小。特别允许 $\beta=0$。同一证明允许 $I$ 只取 $Q_R$ 的任意子集，保持 $S$ 不动。

## 一站和有号背景

令 $h$ 是 $Q_R$ 内的任意有号实场，记 $\mu_h$ 的截断二点为 $\Gamma_h$。对 $i\in Q_R$ 写
$$
      b_i(h)=\lim_{|y|\to\infty}\Gamma_h(i,y)/G(0,y).
$$
该极限由有号磁荷存在且由 FKG 非负。声称
$$
    \sup_{\xi}|E_h[\sigma_i\mid\sigma_S=\xi]-E_h\sigma_i|
                                      \le C g_R b_i(h) .
 \tag{2}
$$
这是[外壳导数稿 (1)](../../20261211-tangent-uniqueness/field/cube/derivative.md#近端响应的远侧读数)的其中一项。核对其给定 $h\ge0$ 的证明在有号时仍成立。

取固定充分大 $K$，$x=K R e_1$，$|y|\gg KR$。同号场比较及 GKS 给
$$
    \Gamma_h(x,y)\ge\Gamma_{|h|}(x,y)
       \ge G(x,y)-m_{|h|}(x)m_{|h|}(y)\ge c G(0,y).
$$
第一步将正负部分作为两组非负场使用[同异号稿 (4) 前的截断二点序](../../20261211-tangent-uniqueness/core/surface.md#对称面上的极小化只需一枚剂量)。末步用正场项 $m_{|h|}(z)\le C G(0,z)/g_R$，来自局部归一权的一次范数和[远端逼近 (2)](../../20261211-tangent-uniqueness/transport/charge.md)。因 $G(0,x)/g_R^2$ 可一致取小，得到正下盖。

以 $x$ 的半宽 $R$ 清洁盒作[中转](../../20261211-ising-c4-05/relay.md#清洁中转盒)，
$$
   \Gamma_h(i,y)\ge c\,\Gamma_h(i,x)\Gamma_h(x,y)/g_R^2 .
$$
除以 $G(0,y)$ 送远得 $\Gamma_h(i,x)\le C g_R^2 b_i(h)$。由[有号外记录 (5)](../../20261211-ising-c4-05/relay.md#一枚外点对一片内部记录)，$S$ 上各记录使 $\sigma_i$ 均值变动的总振幅至多 $C\Gamma_h(i,x)/g_R$。此处用 $J=\partial Q_{2R}$ 分隔 $i$ 与 $S$，覆盖 $J$ 的有限个固定比例盒及到 $x$ 的链均在 $Q_R$ 之外。该估计允许任意实场，给出 (2)。有硬钉时用极限，$S$ 离钉点有正距，各记录仍有正概率。固定有限内盒上 $b_i$ 是局部权的有限和，硬钉极限也可传递。

## 所有内记录之间的有序差

令 $a$ 为 $I$ 的逐站符号表。定义
$$
       L(a)=\lim_{|y|\to\infty}
               \frac{E[\sigma_y\mid\sigma_I=a]}{G(0,y)},\qquad
       V_\xi(a)=\frac{\Pr(\sigma_S=\xi\mid\sigma_I=a)}
                       {\Pr(\sigma_S=\xi)} .
$$
$L$ 非减，并且
$$
      |V_\xi(a)-V_\xi(a')|
                      \le C g_R[L(a)-L(a')]\qquad(a\ge a').
 \tag{3}
$$
只须证明一站翻号。将其余 $I$ 中符号固定为有号硬钉 $h$，保留站 $i$ 自由，由二值协方差公式，
$$
 \begin{aligned}
  L(a^+)-L(a^-)&=2 b_i(h)/\operatorname{Var}_h(\sigma_i),\\
  V_\xi(a^+)-V_\xi(a^-)
    &=\frac{2\Pr_h(\sigma_S=\xi)}
            {\operatorname{Var}_h(\sigma_i)\Pr(\sigma_S=\xi)}
          \left(E_h[\sigma_i\mid\sigma_S=\xi]-E_h\sigma_i\right).
 \end{aligned}
$$
方差严格正且在比较中约去。两概率之比有一致上盖，由固定倍率两区的[分块交叉比](../../20261211-tangent-uniqueness/box/posterior.md)。也可将有号首项应用于更大固定倍率的 $S$，相应把 (2) 的分隔层一起外移。用 (2) 后得一站版，逐站求和得 (3)。

## 一次关联即足够

$\beta=\operatorname{Cov}_{U}(F,L)$，故非负。又 $C g_R L\pm V_\xi$ 在 $I$ 的全部符号表上都递增。将它们分别与 $F$ 在 $U$ 的内边际上配对，
$$
   |E[H\mid\sigma_S=\xi]|
       =|\operatorname{Cov}_{U}(F,V_\xi)|
                         \le C g_R\operatorname{Cov}_{U}(F,L).
$$
这证明 (1)。这里不要求 $U$ 本身递增，也不要求随后在远处再作重权后这一内边际仍正关联。只在当前的单独 $U$ 上用了一次关联。

若 $U$ 是两个独立原格中第一格任意内权的边际，只要这个边际符合上述条件，且给定第一格后 $F$ 的读数关于第一格内表递增，也可直接应用 (1)。在没有条件递增性时不能仅凭两个原格分别正关联作这一替换。
