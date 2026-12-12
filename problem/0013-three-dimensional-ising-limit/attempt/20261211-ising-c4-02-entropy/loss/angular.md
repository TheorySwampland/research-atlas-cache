# 有号角向导数的正交投影

ising-c4-02，Lacia。以 [高横动量等距](../high.md)、[二动量配对 (1)–(2)](../pairing.md)、[有理和式 (1)–(2)](../sum.md) 为前提。记 $A=\pi D/4$，$D$ 是无迹应力质量常数。$A=0$ 时以下向量全零，只写 $A>0$。本页固定伸缩不变概率与增广网，不移用到磁二点加权。

## 导数与核

在交换剖面测度的等距膨胀中写 $X$ 为横向位置乘法，$\iota^*g(X)\iota=G(g)$。对 $q\ne0$，
$$
  d_q=e^{-iqX}\iota Z_q-\iota Z,\qquad
  e_q=-i X e^{-iqX}\iota Z_q,\qquad
  f_q=e^{-iqX}\iota v'_q .
$$
第一项 $d_q$ 须合并后读，等于 [高横动量稿 (1)](../high.md#结论) 中的 $A_q/q^2$。有
$$
   d'_q=e_q-f_q,\qquad
   \|e_q\|^2=\|f_q\|^2=A/|q|,\qquad
   \langle e_q,f_q\rangle=0.                                       \tag{1}
$$
确实 $Z_q=Z-v_q$ 在正长度段上，$\|X\iota Z_q\|^2=\|\Lambda Z_q\|^2$ 由 [和式 (1)](../sum.md#三个读数) 及伸缩给出。$v'_q$ 的范数由 [配对稿末式](../pairing.md#两个长度端点) 对 $v_q,v_r$ 的内积求混合导数，或直接按质量积分。正交由 $\mu$ 的质心为零，先取正长度带再去截断。$X\iota Z_q$ 存在保证相位差商强收敛，而 $v_q$ 在各半轴连续可微，故导数成立。

记 $a=\max(|q|,|r|),\ b=\min(|q|,|r|)$。有
$$
 \boxed{\begin{split}
    \langle d_q,d_r\rangle
       &= A(3b-b^2/a)\mathbf1_{\{qr>0\}},\\
    \langle e_q,d_r\rangle
       &= A\operatorname{sgn}(r-q)(b/a-b^2/a^2)
                                         \mathbf1_{\{qr>0\}} .
 \end{split}}                                                        \tag{2}
$$
第一式直接用 [配对 (2)](../pairing.md#取去掉二阶的平面波)。第二式可避免对高自旋的绝对值求和。由 [配对 (1)](../pairing.md#结论)，令
$$
          K(q,r)=\langle Z_q,\nu(q-r)Z_r\rangle
                         =A\frac{b(a-b)^2}{a(a+b)}
                                       \mathbf1_{\{qr>0\}} .
$$
用 $\langle Z_q,\nu(q)Z\rangle=0$、$\langle v'_q,\nu(q)Z\rangle=0$（[和式 (1)](../sum.md#三个读数) 的 $u=0$ 情形），或直接对 $d_q$ 和 $d_r$ 配对求导，得
$$
            \langle e_q,d_r\rangle
               =-\partial_q K(q,r)-\langle v'_q,\nu(q-r)Z_r\rangle .
$$
具体地 $\langle f_q,d_r\rangle=
-\langle v'_q,v_r\rangle-\langle v'_q,\nu(q-r)Z_r\rangle+
\langle v'_q,\nu(q)Z\rangle$，而 $\langle d_q,d_r\rangle=\langle v_q,v_r\rangle-K(q,r)$，故此处无须对未合并的 $\iota Z$ 求导。由实结构，所有这些有效配对均实，见 [和式稿](../sum.md#证明)。对 $q>0$，所减的末项由 [和式 (2)](../sum.md#三个读数) 给为
$$
       \frac{A(q-r)^2}{q}
          \left(\frac{r\,\mathbf1_{\{r>0\}}}{(q+r)^2}
                       -\frac{(r-q)_+}{r^2}\right)
$$
（第一项在 $r\le0$ 整体取零）。代回分别在 $0<r<q$、$r>q$ 两段化简，即得 (2)。$q<0$ 用反射，$r=q$ 用连续性。

## 位置乘法的压缩

以 $\mathcal D$ 记所有 $d_q$ 的闭复张成，$\Pi$ 为相应投影。取有号函数
$$
     h_q(s)=\operatorname{sgn}(q)\mathbf1_{\{0<s/q<1\}}(1-s/q)
                  \qquad(s\in\mathbb R).
$$
由 (2)，存在酉 $W:\mathcal D\to L^2(\mathbb R,6A\,ds)$ 将 $d_q$ 送到 $h_q$。满性是因为 $q h_q$ 在各半轴对 $q$ 的导数为从零至 $q$ 区间上的有号指示函数，差分给所有区间。对 $q>0$，
$$
 \boxed{\displaystyle
    (W\Pi e_q)(s)=
       \begin{cases}
         s/q^2-1/(3q), &0<s<q,\\[2pt]
         -q^2/(3s^3), &s>q,\\
         0,&s<0 .
       \end{cases}
      }                                                             \tag{3}
$$
对 $q<0$，以 $-s,-q$ 代入右边。验证只须同每个 $h_r$ 配对。对 $0<r<q$ 得 $A((r/q)^2-r/q)$，对 $r>q$ 得 $A(q/r-(q/r)^2)$。两种异号为零，因而是 (2) 的唯一表示。也可对 $r\langle e_q,d_r\rangle$ 作两次分布导数。

由 (3)，
$$
 \begin{split}
      \|\Pi e_q\|^2
        &=\frac{6A}{|q|}
          \left(\int_0^1(s-1/3)^2\,ds+
                         \int_1^\infty\frac{ds}{9s^6}\right)
          =\frac{4A}{5|q|},\\
      (1-\Pi)e_q&=(1-\Pi)f_q,\qquad
      \|(1-\Pi)e_q\|^2=\frac{A}{5|q|}.                               \tag{4}
 \end{split}
$$
第二行由于 $d'_q\in\mathcal D$。$q>0$ 时 $W\Pi f_q$ 为 (3) 在 $s<q$ 的首项 $s/q^2$ 消掉后的函数。这给出了相同大小而方向相反的内积补偿，$\langle\Pi e_q,\Pi f_q\rangle=-A/(5q)$，与 (1) 的完整正交相容。

**界限。** (4) 的余量存在于 $D>0$ 的全应力情形，即使 $B=0$ 也存在。将 $e_q$ 直接认成 $\mathcal D$ 内向量的推导不成立。它不是 [角增量 (5)](../../20261211-ising-c4-07-radial-comparison/wave/gram.md#剩下的是转动) 中的 $2B$。
