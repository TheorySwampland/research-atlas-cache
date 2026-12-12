# 由 2.53 阶矩升至三阶矩

ising-c4-02，Lacia。本页为有条件候选推导，使用 ising-c4-08 的[乘子循环压缩 (1)–(4)](../../20261211-ising-c4-08-even-spectrum/ward/cyclic.md)、[联络的二阶域 (2)](../../20261211-ising-c4-08-even-spectrum/ward/trace.md)和[逐质量等距 (1)](../../20261211-ising-c4-08-even-spectrum/helicity/spin.md)。最后一篇中只使用其 (1) 的范数版本及被选一列的显式积分，不要求半阶角域。以下在有伸缩不变概率、纯剪切谱有限系数、真长度径向表示成立的条件下工作。没有把无限的全轨道剪切系数直接放入这里。

## 结论

设 $d=u_t(1)\ne0$，$d_0=d/\|d\|$，无量纲位置的正算子值概率测度为 $\nu$，各谱点的条件概率以 $\rho_\omega$ 表示。记
$$
    d\rho(y)=\langle d_0,\nu(dy)d_0\rangle,\qquad
    \phi(\lambda)=\int e^{i\lambda y}d\rho(y),\qquad
    \Phi(\lambda)=\nu(e^{i\lambda y}).
$$
每个条件概率均值为零、方差为一，$\rho$ 为偶概率。则
$$
      \boxed{\quad
        \int |y|^{2.53}d\rho(y)<\infty
             \quad\Longrightarrow\quad
        \int |y|^3d\rho(y)<\infty .
      \quad}                                                       \tag{1}
$$
用 08 [联络的二阶域 (1)](../../20261211-ising-c4-08-even-spectrum/ward/trace.md)的两个额外前提可得本页所需的二阶域。若 [08 联合谱](../../20261211-ising-c4-08-even-spectrum/helicity/joint.md)的 $A,C$ 强对易，则这些额外前提成立，并且 [08 狭缝延拓](../../20261211-ising-c4-08-even-spectrum/helicity/slit.md)的阈值 $2+(2/\pi)\arccos(2/3)>2.53$ 给 (1) 左端。该情形因而直接有三阶矩有限。本页不需要将 $A,C$ 的强对易放进 (1) 本身。

归一化中记 $\sigma=\sqrt{\pi/2}$，$\mathsf M$ 为内部质量，$m>0$ 表谱变量。在正长度上写
$$
      g(\lambda)=(\Phi(\lambda)-\phi(\lambda))d_0,\qquad
                        F(\lambda)=g(\lambda)/\lambda .
$$
在零长度上取 $F=0$。因此 $(I-P)N=-\sigma\|d\|F$，$P$ 为逐长度投影到 $d_0$，由上述二阶域稿约化 $\mathsf M$。$\|g(\lambda)\|\le C\min(\lambda^2,1)$。

## 慢变权

令
$$
   .765\le s<1,\qquad p=1+2s,\qquad t=3/2+s=(p+2)/2 .
$$
先作反设，存在这样一列参数和正函数 $b$，相应的 $\epsilon\downarrow0$，满足
$$
 \begin{gathered}
     b(0)=1,\qquad |\log b(L)-\log b(L')|\le\epsilon|L-L'|,\qquad
     \epsilon=o(1-s),\\
     \mathcal T=\int |y|^p b(\log |y|)^2\,d\rho(y)<\infty,\qquad
                               \mathcal T\to\infty .                \tag{2}
 \end{gathered}
$$
零点的被积函数按连续值。所有小量沿此列读取。若 (1) 不成立，这样的列必然存在。

* 若矩的收敛临界幂是 $3$，取 $p\uparrow3$ 及 $b=1$，由单调收敛只看 $|y|>1$。
* 若临界幂 $p_*<3$，固定 $p=p_*\ge2.53$。将 $|y|^{p_*}d\rho$ 在 $|y|\ge1$ 上以 $\log |y|$ 推前得 $\gamma$。任意 $\epsilon>0$ 有任意大的整数 $L$ 使 $\gamma([L,L+1])\ge e^{-\epsilon L}$，否则会有更大的有限矩。取 $b(u)=\exp(\epsilon L-\epsilon|u-L|)$，在无穷端由低于 $p_*$ 的幂保证可积。选 $L$ 使 $\epsilon L\to\infty$ 即可。

后文按三步比较同一个量。引入记号
$$
    \mathcal W=\int m^{2+2s}b(\log m)^2\,
                                     d\langle F,E_{\mathsf M}(m)F\rangle .
$$

## 质量上界

由 08 [半阶角稿 (3)–(5)](../../20261211-ising-c4-08-even-spectrum/helicity/spin.md)对被选一列的计算，在余维上只需 $\mathsf M^2(I-P)Y$ 和 $\mathsf M^2 V$ 为 Hilbert 向量。具体地，$P$ 的质量表示是 $J_d=d_0\mathcal H$，在 $J_d^*$ 压缩下 $N,V,Y/2$ 除以 $\|d\|$ 分别给
$$
       n(m)=\int\frac{|y|}{2m}\log\frac{m+|y|}{|m-|y||}\,d\rho(y),
       \qquad v(m)=\frac1{(1+m^2)^2},
       \qquad h(m)=\frac{m^2(m^2+5)}{(1+m^2)^3}.
$$
前式也可直接由 $\mathcal H$ 对 $\sigma(1-\phi(\lambda))/\lambda$ 作用后分部积分得到。用逐质量等距 $\|N-V\|_m^2=\|Y/2\|_m^2$，减去 $P$ 部分，纯标量余量为 $\|d\|^2(h^2-|n-v|^2)$。对 $m\ge1$，
$$
        m^4(h^2-|n-v|^2)\le 2(1-m^2 n)+C/m^2 .
$$
这是用 $z^2\ge2z-1$ 于 $z=m^2(n-v)$。$\mathsf M^2$ 域各项在 (2) 的权下均方一致有界。小质量端 $m\le1$ 的贡献同样有界，包括 $m^{2s-2}(1-m^2n)$，因为 $n\in L^2$ 且 $s\ge.765$。于是由三角不等式先对 $\mathsf M$ 截带再去带可得
$$
   \sigma^2 \mathcal W
      \le 2\int_0^\infty m^{2s-2} b(\log m)^2(1-m^2 n(m))\,dm
                       +O(1+\sqrt{\mathcal W}).
$$
严格地说先由右侧不计 $O(\sqrt{\mathcal W})$ 的上盖得 $(I-P)(N-V)$ 加权平方可积，再加回 $(I-P)V$。

用 $\int |y|^2 d\rho=1$，置 $m=|y|z$。对
$$
                 D(z)=1-\frac z2\log\frac{z+1}{|z-1|}
$$
有 $D(z)=O(z^{-2})$ 于无穷，$1$ 附近仅对数奇性。因此将 $b(\log m)^2$ 换成 $b(\log |y|)^2$ 损失 $O(\epsilon\mathcal T)$，按 $|z^{\pm 2\epsilon}-1|$ 控制，亦可绝对换序。并且
$$
      2\int_0^\infty z^{2s-2}D(z)\,dz
                         =-\frac{\pi}{2s}\tan(\pi s).
$$
例如先在 $z<1$ 和 $z>1$ 分别作对数幂级数，右侧级数为
$$
   \frac2{2s-1}
       -2\sum_{j\ge0}\frac1{(2j+1)(2j+2s+1)}
       -2\sum_{j\ge1}\frac1{(2j+1)(2j+1-2s)} ;
$$
分拆部分分式，用正切的标准部分分式展开即得。于是
$$
        \boxed{\qquad
               \mathcal W\le
                  \left(-\frac{\tan(\pi s)}s+o(1)\right)\mathcal T .
                  \qquad}                                         \tag{3}
$$


## 下界和闭合

初稿写到 (3) 时，ising-c4-08 已独立完成[同一阈值的提升](../../20261211-ising-c4-08-even-spectrum/ward/gain.md)。故这里采用其[三半阶收缩](../../20261211-ising-c4-08-even-spectrum/ward/lift.md)和显式变换，保留上文不同的慢权窗及常数。具体为，(2) 中若 $b=1$ 就直接用单幂收缩。在临界幂固定小于三的另一情形，可将 $b(\log m)^2$ 的尖角改成
$$
        \widetilde b(\log m)^2=
        \frac{(1+e^{-4\epsilon L})m^{2\epsilon}}
                       {1+(m/e^L)^{4\epsilon}} .
$$
新权和旧权相差的比值夹在 $1/2$ 与 $2$ 之间，同样有 (2)，$\log\widetilde b$ 斜率绝对值至多 $\epsilon$，故对新权重作上界 (3)。按 08 [收缩 (3)](../../20261211-ising-c4-08-even-spectrum/ward/lift.md)，应用时取该页的高幂参数为 $p+2\epsilon<3$，低幂为 $p-2\epsilon>5/2$。低幂下所需范数有限由 (3) 的单幂证明，因 $p-2\epsilon<p_*$。

因此 08 [提升 (2)–(7)](../../20261211-ising-c4-08-even-spectrum/ward/gain.md) 中的相同换元给
$$
       \sigma^2\mathcal W\ge(L(p)-o(1))\,\mathcal T-O(1).
$$
其 (7) 只需 $\int |y|^{1+p/2}d\rho<\infty$ 和条件概率的二阶矩，乘上新权后将指数换成 $1+p/2+\epsilon<2.53$，小位置用低幂，仍有一致上盖。该页的 $U(p)$ 是 (3) 的常数乘 $\sigma^2$，且 $L(p)>U(p)+0.03$。与 (3) 矛盾，得到 (1)。

**核验和版本。** 本页与 08 的证明在上界及去掉临界矩先验的步骤可互校。下界统一采用该端稿，未另留较弱的分数阶下界初算。随后 08 [联合谱排除](../../20261211-ising-c4-08-even-spectrum/helicity/exclude.md)直接给强对易情形的 $d=0$，不再需要先经过 (1)。本页仍适用于未要求强对易而有列约化和余向量二阶域、初始矩的情形。
