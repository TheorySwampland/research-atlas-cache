# 零角全部系数在共同谱带上的临界衰减

Lacia。使用[共同角空间 (1)–(2)](degree.md)、[零角恒等式 (1)–(4)](damping.md)和各自候选输入。沿用二点逆权 $\tau$ 及 $d=1/2+\delta$。这是全方向共同谱 $P$ 上的估计，$Z=\sqrt P$。投影和系数均在逆权物理直积分。

## 与最高次数无关的上盖

设 $\mathcal H_c(R)$ 是全部 $C_{j,0}(\sqrt R)$ 的闭线性张成，$j\ge0$。这些向量是单磁分量在零质量方向的普通角零行各 Taylor 系数的 Riesz 代表。则存在只依赖 $\delta$ 的常数，使任意 $R>0,\ 0<r\le1$ 有
$$
 \boxed{\qquad
      \|\mathbf1_{P\le rR}v\|^2
                        \le C_\delta r^\delta\|v\|^2
                  \qquad(v\in\mathcal H_c(R)).
       \qquad}                                                       \tag{1}
$$
允许任意复线性组合，不需要各阶范数的增长估计。特别 $R=1$，$P$ 门槛换成 $Z\le l\le1$ 时，范数上盖为 $C_\delta^{1/2} l^\delta$。支撑和指数不同的另一项是 [真实内部短长度的逆权判据](inverse.md)。

在 $s=-\log P$ 上先证 $R=1$。记
$$
       h(s)=\sum_{j=0}^n e^{-\lambda_j s} t_j v_j,\qquad
       u(s)=\int_s^\infty h(z)\,dz,\qquad s\ge0,
$$
$v_j=a_{j,0},\ \lambda_j=j+d$。令 $D u=(D_1u,D_2u)$，$\ell u=(\ell_1u,\ell_2u)$，$B=1-D^*D$，$A,C$ 如[零角稿](damping.md)。在实部运算中用圆括号表示复内积的实部，$B(u,h)=(Bu,h)$，$B[u]=B(u,u)$，$A[u]=A(u,u)$。有
$$
 \begin{aligned}
       u'&=-h,\qquad
       B h'=A u+C h-2\delta h,\\
       E(s)&= A[u(s)]+B[h(s)]
               =4\delta\int_s^\infty\|h(z)\|^2dz,\qquad
       A[u]=\|\ell u\|^2-(1/4-\delta^2)\|u\|^2\ge\delta^2\|u\|^2 .
 \end{aligned}                                                       \tag{2}
$$
第一行在 $v_j$ 张成间作型式，由[零角稿 (2)](damping.md)逐项相加。以下只用有限和做计算。

## 临界权和全轴正型

对实变量上的角向量函数 $w$ 写
$$
 \begin{aligned}
      q[w]&=\|\ell w-2D w'\|^2-\tfrac14\|w\|^2
                     +B[w']+\tfrac{\delta^2}{4}B[w],\\
      \mathcal Q(w)&=\int_\mathbb R q[w](s)\,ds .
 \end{aligned}
$$
只需值在同一有限维张成、在全轴属于一次 Sobolev 空间的函数。则
$$
                         \mathcal Q(w)\ge0 .                        \tag{3}
$$
对 $s$ 作 Fourier 变换，将[零角稿 (1)](damping.md)用于 $p=-2\xi$，即得前两项的积分非负。**不使用逐点的 $q[w]\ge0$**。

对 $s\ge0$ 置
$$
 \begin{aligned}
     w(s)&=e^{\delta s/2}u(s),\qquad z(s)=e^{\delta s/2}h(s),\\
     H(s)&=E(s)-2\delta B(u,h)+2\delta(Du,\ell u)
                                      +\tfrac{\delta^2}{2}B[u].
 \end{aligned}
$$
则
$$
 \boxed{\qquad
                 -\big(e^{\delta s}H(s)\big)'=\delta q[w](s) .
       \qquad}                                                       \tag{4}
$$
确实 $E'=-4\delta\|h\|^2$。由 (2)，
$$
  (B(u,h))'=-B[h]+A[u]+(\ell u,Dh)-(Du,\ell h)-2\delta(u,h).
$$
用 $(Du,\ell u)'=-(Dh,\ell u)-(Du,\ell h)$，得
$$
   \frac{-H'-\delta H}{\delta}
      =4\|h\|^2-3B[h]+A[u]+4(\ell u,Dh)-2\delta(Du,\ell u)
               -4\delta(u,h)+3\delta B(u,h)-\tfrac{\delta^2}2 B[u].
$$
乘 $e^{\delta s}$，代 $z=\delta w/2-w'$，得 (4)。

## 每个截点使用同一个右延拓

对 $t\ge0$ 在全轴定义
$$
     w_t(s)=
        \begin{cases}
           e^{\delta s/2}w(0),&s\le0,\\
           w(s),&0\le s\le t,\\
           e^{-\delta(s-t)/2}w(t),&s\ge t.
        \end{cases}
$$
在右段直接积分，
$$
     \delta\int_t^\infty q[w_t](s)\,ds
          =A[w(t)]+2\delta (Dw(t),\ell w(t))
                                      -\tfrac{\delta^2}2 B[w(t)] .
$$
与 (4) 拼接，得
$$
 \boxed{\quad
       \delta\mathcal Q(w_t)+B[z(t)-\delta w(t)]
           =H(0)+\delta\int_{-\infty}^0 q[w_0](s)\,ds
           \le C_\delta E(0) .
       \quad}                                                       \tag{5}
$$
最后一项上盖由 (2) 及 Cauchy。左端两项各非负。这样不必对全轴正型在截点处强行分段取正。

## 两个截点之差

对 $l>0$ 取 $g=w_{t+l}-w_t$。在 $s<t$ 为零。在 $s=t+a,\ 0\le a\le l$，写
$$
              b(a)=w(t+a)-e^{-\delta a/2}w(t).
$$
随后 $g(t+a)=e^{-\delta(a-l)/2}b(l)$。由 (3)、(5) 和正型的三角不等式，
$\mathcal Q(g)\le C_\delta E(0)$，与 $t,l$ 无关。在中段有
$$
     q[b]\ge \|b'\|^2-\|\ell b\|^2-\tfrac14\|b\|^2 .
$$
确实第一项平方下盖为 $2\|D b'\|^2-\|\ell b\|^2$，再加 $B[b']$ 即够。尾积分用 (5) 前的直接公式，下盖为 $c_\delta\|\ell b(l)\|^2-C_\delta\|b(l)\|^2$。因 $b(0)=0$，
$\sup_{0\le a\le l}\|b(a)\|^2\le l\int_0^l\|b'\|^2$。故取只依赖 $\delta$ 的固定小 $l_0>0$ 后，对每个 $0<l\le l_0$，
$$
    \int_0^l\|b'(a)\|^2da+\|\ell b(l)\|^2
        \le C_\delta E(0)+ C_\delta\int_0^l\|\ell b(a)\|^2da .
$$
右边的 $b(a)$ 在各个 $l$ 下是同一个函数。由 Grönwall 不等式，
$$
       \|w(t+l)-e^{-\delta l/2}w(t)\|
         +\|\ell w(t+l)-e^{-\delta l/2}\ell w(t)\|
                                  \le C_\delta\sqrt{E(0)} .
                                                                    \tag{6}
$$
以固定 $l_0$ 迭代并补最后小段。因 $e^{-\delta l_0/2}<1$，由 (2)、(6) 有
$\sup_t(\|w(t)\|+\|\ell w(t)\|)\le C_\delta\sqrt{E(0)}$。再由 (5) 得 $B[z(t)]\le C_\delta E(0)$。因此
$$
       e^{\delta t} E(t)=A[w(t)]+B[z(t)]
                                     \le C_\delta E(0) .
$$
按 (2) 及 $r=e^{-t}$ 即为 (1)。先以普通二次范数完成有限和的闭包，再按[换单位 (1)](degree.md)平移到任意 $R$。

**范围。** 这是零角磁系数张成在较小共同谱带上的一致算子估计。尚不能把该张成换成全部零角物理空间，或把共同谱投影换成任一单轴光荷的投影。也未将此上盖传至[真实内部长度](inverse.md)。
