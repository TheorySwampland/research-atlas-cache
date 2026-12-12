# 双位置倒数律排除整族调权实现

Lacia，ising-06，2026-12-12 06:15 UTC。输入为本端[两次差 (6)](../scalar/variance.md) 的必要等式，Git blob `f02d261c`。本文不使用任何逐质量等距或高质量余项的定义域。模型见[混合稿](mixture.md)、08 [三点实现](../../20261211-ising-c4-08-even-spectrum/helicity/exact.md)、08 [调权稿](../../20261211-ising-c4-08-even-spectrum/helicity/domain.md)及 02 [非对易例](../../20261211-ising-c4-02-entropy/pencil/obstruction.md)，后三份分别取 `c6f7a433`, `0689d877`, `695ef615`。

**结论。** 上述三个实现和下文整个两参数族均不能满足
$$
    K(q)\int |x-x'|^q\,d\gamma
       =K(5-q)\int |x-x'|^{5-q}\,d\gamma\qquad(2<q<3),\qquad
   K(q)=\int_0^\infty\frac{\cos t-1+t^2/2}{t^{1+q}}dt .             \tag{1}
$$
这里 $\gamma$ 在 $Z_1$ 的平方权下积分每个谱点上两个条件独立的实际位置。此处是任意一种满足 (1) 的内部实现必须避开的特殊结构。并未从 (1) 排除一般非对易联络。

## 辅助径向下的变换

用 $r>0$ 表辅助长度，$y$ 为按该长度计的位置。一个角谱点上固定概率 $\rho$，条件独立抽样 $y,y'$，记
$$
       G_{ab}(q)=\int (a,b)_\omega\,\mathbb E_\omega |y-y'|^q\,d\omega .
$$
角向量 $d,v,w$ 为实，$\omega$ 含各直和块的参数，有限重数取普通内积。只设在该表示中有
$$
     Z_1(r)=\sigma e^{-r}((1+r^{-1})d+v+iw),\qquad
           \sigma=\sqrt{\pi/2},\qquad x=r y,\quad x'=r y'.
$$
于是
$$
 \begin{split}
 K(q)\int |x-x'|^q\,d\gamma
      &=c(q)\,\mathcal W(q),\\
 \mathcal W(q)&=\frac{1}{b(q)}
       \left(\frac{q+3}{q-1}G_{dd}
               +\frac{2(q+2)}qG_{dv}+G_{vv}+G_{ww}\right),\\
 b(q)&=2^{q-1}\frac{\Gamma((3-q)/2)}{\sqrt\pi\Gamma((4-q)/2)},\\
 c(q)&=\frac{\sigma^2\sqrt\pi}8
                   \Gamma((q-2)/2)\Gamma((3-q)/2) .
 \end{split}                                                       \tag{2}
$$
确实径向先提出 $\sigma^2\Gamma(1+q)2^{-1-q}$，$r^{-1},r^{-2}$ 分别多给 $2/q,4/(q(q-1))$。$dd$ 的系数为 $1+4/q+4/(q(q-1))$。两次分部后用 $t^{1-q}$ 的 Laplace 表示并对 $1-\cos t$ 积分，得 $K(q)=-\pi/(2\Gamma(1+q)\sin(\pi q/2))$。反射公式给 (2)。各项在本文模型中绝对可积，可用 $\mathbb E|y-y'|^q\le 2^q\mathbb E |y|^q$ 和单位置矩阵的 $q$ 阶矩有限。因为 $c(q)=c(5-q)>0$，故 (1) 等价于
$$
                          \mathcal W(q)=\mathcal W(5-q).             \tag{3}
$$

## 允许的改动

在混合稿中将三点比例 $p=4/7$ 换为任意 $0<p\le1$，取 $L=60/\sqrt p$。将两份缩放块改为 08 调权稿的参数 $l>3$，$a$ 的概率为 $(l-1)a^{l-2}da$，$\theta$ 的概率为
$$
      (1-3\cos(4\theta)/(l^2-1))\,2d\theta/\pi,\qquad
      0<\theta<\pi/2 .
$$
标签各取常数 $\sqrt{l+1}$，剩余二点矩阵的 $vv,ww$ 两个对角元各减 $l-4$，其余完全不变。$c_*$ 只需足够大使该矩阵为正。每个缩放块读单次 $|y|^q$ 的相对矩为
$$
       (l+1)\frac{l-1}{l-1+q}
            \left(1+\frac{q(2-q)}{l^2-1}\right)=l+1-q ,
$$
故单次矩阵不变。原三点模型为 $p=1,l=4$，02 的例子为 $p=1,l=5$。

## 两点和三点的间距

原二点条件概率是 $\cos^2\theta\,\delta_{\tan\theta}+\sin^2\theta\,\delta_{-\cot\theta}$。记 $T=\sin(2\theta)$，对均匀 $\theta$ 取平均，条件间距 $2/T$ 的概率为 $T^2/2$，故 $q$ 阶间距矩为 $2^{q-1}\mathbb E T^{2-q}=b(q)$。带 $\cos4\theta=1-2T^2$ 时再乘
$$
              h(q)=1-2\frac{3-q}{4-q}=\frac{q-2}{4-q} .
$$
因此二点块的 $G_{dd}/b$ 为 $1-p$，$G_{dv}=0$，$G_{vv}/b+G_{ww}/b$ 加上两个缩放块一共为
$$
  R_l(q)=2c_*-2L^2-2l-1-6 h(q)
     +2(l+1)\frac{l-1}{l-1+q}
                         \left(1-\frac{3 h(q)}{l^2-1}\right).
                                                                    \tag{4}
$$

对三点块写均匀标架 $(n,f)$，每个位置 $f_i/n_i$ 的概率为 $n_i^2$。设 $u=n_3,\ t=1-u^2$，$n=(\sqrt t\cos\theta,\sqrt t\sin\theta,u)$。取
$$
  f=(-\sin\theta,\cos\theta,0)\cos\alpha
                   +(u\cos\theta,u\sin\theta,-\sqrt t)\sin\alpha .
$$
$u$ 在 $[-1,1]$ 均匀，$\theta,\alpha$ 为独立均匀圆角，三者独立。按两次选取坐标一、二的权，乘六即计入所有有序异点。间距为 $2|\cos\alpha|/(\sqrt t\,|\sin2\theta|)$，权为 $t^2\sin^2(2\theta)/4$。所以均匀三点块的间距矩除以 $b(q)$ 等于
$$
 \begin{aligned}
   R(q)&=3\mathbb E[t^{2-q/2}]\,\mathbb E|\cos\alpha|^q\\
       &=\frac{3\Gamma(3-q/2)\Gamma((1+q)/2)}
                      {2\Gamma((7-q)/2)\Gamma(1+q/2)}=R(5-q).
 \end{aligned}                                                       \tag{5}
$$
单个 $dd$ 权只影响混合稿的 $\varphi$，不改变 $(n,f)$ 的均匀性。$vv,ww$ 则逐点范数固定。故三点对 $G_{dd}/b$ 给 $p R(q)$，对 $(G_{vv}+G_{ww})/b$ 给 $2 L^2 R(q)$。

**交叉项。** 由混合稿的圆谐波计算，$dv$ 在给定 $(n,f)$ 下的条件权是 $-40H_2(n,f)$，
$$
           H_2(n,f)=\sum_i n_i^2\big(f_i^2-(1-n_i^2)/2\big).
$$
把上一段的间距权归一为概率，即分别按 $t^{2-q/2}$、$|\sin2\theta|^{2-q}$、$|\cos\alpha|^q$ 加权。此时 $\cos^2\alpha,\sin^2\alpha$ 的均值为 $(q+1)/(q+2),1/(q+2)$，混合项的均值为零。用 $f$ 的两份正交方向，得 $H_2$ 在 $\alpha$ 上的均值为
$$
     \frac{q}{2(q+2)}t\left(\frac{1+u^2}{2}\sin^2(2\theta)-2u^2\right).
$$
余下两角的三个平均分别为
$$
 \mathbb E_q\sin^2(2\theta)=\frac{3-q}{4-q},\quad
 \mathbb E_q[t(1+u^2)]=\frac{(6-q)(10-q)}{(7-q)(9-q)},\quad
 \mathbb E_q[t u^2]=\frac{6-q}{(7-q)(9-q)} .
$$
各式均由一阶或二阶 Beta 矩得到。代入并乘 $-40$，即
$$
         \frac{G_{dv}(q)}{b(q)}
           =\frac{10q(6-q)(q-2)}{(q+2)(4-q)(9-q)} R(q).             \tag{6}
$$

## 不相容

代回 (2)，
$$
 \begin{aligned}
    \mathcal W(q)&=R_l(q)+(1-p)\frac{q+3}{q-1}+A(q)R(q),\\
    A(q)&=2L^2+p\frac{q+3}{q-1}
                 +\frac{20(6-q)(q-2)}{(4-q)(9-q)} .
 \end{aligned}                                                       \tag{7}
$$
$R(q)$ 在 $q=-1,-3,-5,\ldots$ 处有真极点，因而不是有理函数。若 (3) 成立，利用 (5) 及亚纯唯一性，必有有理恒等式 $A(q)=A(5-q)$，否则由 (7) 得到 $R(q)$ 有理。但 $A(q)$ 在九有真极点，在负四正则，矛盾。这里九及负四只是有理函数的检验点，从未在这两点对位置分布取矩。

证明实际允许把 (4) 换成任意有理函数，加上任意关于 $q\leftrightarrow5-q$ 对称的函数。故即使更换剩余块的实现和质量域，只要归一间距贡献满足这个限制，也无法用它们补救上述 $dv$ 交叉项。尚未证明真实非对易联络中存在这里的辅助指数径向表示。

