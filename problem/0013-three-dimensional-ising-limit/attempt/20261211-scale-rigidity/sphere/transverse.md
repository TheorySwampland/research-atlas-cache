# 从共同谱带提取全重数零长度系数

用本端[共同谱带 (1)–(5)](../traceprobe/band.md)、02 [全角 Hankel (1)–(3)][hankel]、[质量余弦的传播 (2)](rest.md)及所引上游的候选前提。取一枚实际切线，光轴适配标架、角频和质量均按 02。只取非真空正质量部分，在此表示中
$$
    \mathcal H_+=L^2(db\,dk/b;\mathcal K),\quad
    E=b+(M^2+k^2)/(4b),\quad
    Q=b(Y^2+\Lambda^2),\quad Y=i\partial_k .
$$
$M$ 是内部质量，$\Lambda$ 是内部长度，$S$ 是静止自旋。$M,S$ 强对易，**不要求**其中任何一个与 $\Lambda$ 对易。下文对输入要求共同谱带和实验室空间角频 $m=0$。同样的结论只需这一角频和一侧的 $Q$ 谱带。若有额外非正质量扇区，要求输入本身在 $\mathcal H_+$，不可先投掉该扇区再用 $Q$ 的谱带。

## 结论

取 $\lambda>0$，$v\in\mathcal B_\lambda\cap\mathcal H_+$，$m=0$。在静止自旋 $j$ 上写 $n=|j|$，$f_j(E)$ 为 02 的无旋转标架径向振幅，置
$$
    F_j(E)=(-1)^j f_j(E)/(E^2-M^2)^{n/2}.
$$
逐质量和重数读，$F_j$ 整。定义多项式
$$
\begin{aligned}
   D_0&=1,\qquad D_1=E-zM^2,\\
   D_{n+1}&=2(E-zM^2)D_n-(E^2-M^2)D_{n-1}\quad(n\ge1),\\
   G_z(E)_j&=D_n(E,z)F_j(E),\qquad
   A_z(h)_j=\mathcal A_0[G_z(\cdot)_j](h),
\end{aligned}
$$
其中 $\mathcal A_0$ 是核 $J_0(2\sqrt{hE})$、测度 $dE$ 的酉 Hankel 变换，使用**未移位的** $E\in[0,\infty)$。上标 $[l]$ 表示取 $z^l$ 的系数。取偶质量窗 $\chi$，其 Fourier 原像光滑支在 $[-r,r]$，且 $|\chi(t)|\le C e^{-c |t|^\alpha}$，$1/2<\alpha<1$。例如可用阶数 $1/\alpha$ 的 Gevrey 紧窗作 Fourier 变换。称内部系数为零长度，只指对每份这样的 $\chi$ 有以下支撑，不声称它本身为二次空间向量。

对任意整数 $l\ge0$，
$$
 \boxed{\quad
     \chi(M)A^{[l]}\in L^2([0,\lambda],dh;\mathcal K),\qquad
     \mathbf1_{\Lambda>r}\chi(M)A^{[l]}=0,\qquad
     \mathbf1_{|S|<l} A^{[l]}=0 .
        \quad}                                                        \tag{1}
$$
前两式保留**全部**静止自旋之和，最后一式可逐质量局部读。相同长度结论适用于 $\chi(M)G^{[l]}(E)$ 在任意复 $E$ 的值及各阶导数。特别对 $w_{l,q}=[E^q]G^{[l]}(E)$，
$$
   \boxed{\quad
     \mathbf1_{\Lambda>r}\chi(M)w_{l,q}=0,\qquad
     \|(w_{l,q})_j(M)\|
       \le C_{\lambda,l,q}
          \frac{C_\lambda^n M^{n+l-q}}{(2n)!}\,
          e^{C_\lambda\sqrt M}\,\|f_j\|_{L^2_E(M,\infty)} .
        \quad}                                                        \tag{2}
$$
后式用于 $M>0$，小 $M$ 且 $n+l<q$ 时可改用常数上盖。没有对单个 $j$ 断言长度支撑。尤其没有以 (1) 将 $\Lambda$ 的谱截断与角投影互换。

## 适配标架和统一增长

在 02 [四个复点][hankel]的标架公式中取 $m=0$。对实 $k$，
$$
     v_j(b,k)=\left(E-\frac{M^2}{2b}
                    -i\,\operatorname{sgn}(j)\frac{Mk}{2b}\right)^n
                           F_j(E) .
$$
确实正自旋时一次因子为 $((k-iM)^2+4b^2)/(4b)$，标架相位另有负号，已收入 $F_j$。负自旋只共轭标架多项式。取 $v^e(b,k)=(v(b,k)+v(b,-k))/2$，这里只在适配标架上反射变量，不作用内部重数。置 $z=1/(2b)$，则 $(zMk)^2=E^2-M^2-(E-zM^2)^2$。两根
$$
       E-zM^2\ \pm\ \sqrt{(E-zM^2)^2-(E^2-M^2)}
$$
的 $n$ 次幂平均即 $D_n$。故 $v^e_j=G_z(E)_j$。反射与 $Y^2,\Lambda$ 对易，$v^e$ 仍保有这一轴的 $Q$ 谱带。

由 02 稿 (3) 中的最高项，$x^n F_j(M+x)$ 是 $[0,\lambda]$ 上一份二次函数的 $\mathcal A_{2n}$ 变换，原像范数至多 $\|f_j\|_2$。用该文的 Bessel 积分式于复数，得到
$$
      \|F_j(E)\|\le
         \frac{\lambda^{n+1/2}}{\sqrt{2n+1}\,(2n)!}
         e^{2\sqrt\lambda |\Im\sqrt{E-M}|}\|f_j\|_2 .                  \tag{3}
$$
按固定 $M,j,z$，$G_z$ 在正半轴二次可积，在无穷处只须注意 $D_n/(E^2-M^2)^{n/2}$ 有界。以 $E=\xi_1^2+\xi_2^2$ 代入，$|\Im\sqrt{E-M}|\le|\Im \xi|+\sqrt M$，故 (3) 和平面 Paley–Wiener 如 02 稿 (3) 给 $\operatorname{supp} A_z\subset[0,\lambda]$。

以下统一控制所有 $j$。记 $L=1+M$。对 $|z|\le1/L$，有
$$
        \|(A_z)_j\|_{L^2_h}=\|(G_z)_j\|_{L^2_E(0,\infty)}
                   \le C_\lambda e^{C_\lambda\sqrt L}\|f_j\|_2 .      \tag{4}
$$
在 $0\le E\le2L$ 两根至多 $C L$，用 (3) 和 $\sum (C_\lambda L)^n/(2n)!\le e^{C_\lambda\sqrt L}$，积分长度也可吸收。$E>2L$ 时两根除以 $\sqrt{E^2-M^2}$ 的模至多 $1+C\sqrt{L/E}$，所以 $n\le C_0\sqrt{\lambda E}$ 时直接与 $f_j$ 比较。其余用 (3) 和根模至多 $C E$，取 $C_0$ 足够大给 $C_\lambda e^{-n}\|f_j\|_2$，区间长度至多 $n^2/(C_0^2\lambda)$。证 (4)。因此每阶系数在紧质量段上有内向量意义，增长至多再乘 $L^l$。在 $|E|=M, |z|=1/M$ 两根仍至多 $C M$，用 (3) 及双 Cauchy 即得 (2) 的估计。小质量时还可改用 $|E|=|z|=1$。特别在所取质量窗后，自旋尾有快于任意固定指数的衰减，因为 $1/\alpha<2$。

## 横坐标 Fourier 和 Volterra 逆

取 $s=bY^2$，用酉 Fourier 规范，令
$$
   Z_b(s)=(2b)^{-1/2}\widehat {v_b^e}(\sqrt{s/b}),\quad
   I g(s)=\int_s^\lambda g(h)\,dh,\quad
   I^{1/2}g(s)=\pi^{-1/2}\int_s^\lambda\frac{g(h)}{\sqrt{h-s}}\,dh .
$$
对几乎处处的 $b$，
$$
     \mathbf1_{\Lambda>\sqrt{\lambda/b}} Z_b=0,\quad
     \|Z_b\|_{L^2_s(0,\lambda)}
              \le C_\lambda b^{-1/4}\|v(b,\cdot)\|_{L^2_k}.
$$
第一式来自 $\Lambda^2+Y^2\le\lambda/b$，第二式用 $ds=2bY\,dY$。逐质量和自旋有精确恒等式
$$
     \boxed{\qquad
        e^{bI} Z_b=I^{1/2}\exp(-z M^2 I/2)A_z,\qquad z=1/(2b).
            \qquad}                                                   \tag{5}
$$
事实上置 $B=b+M^2/(4b)$，对 $J_0(2\sqrt{h(B+k^2/(4b))})$ 在 $k$ 作 Fourier 变换，由平面圆周平均直接得
$$
     \sqrt{2b/\pi}\,\mathbf1_{s<h}(h-s)^{-1/2}
                      \cos(2\sqrt{B(h-s)}) .
$$
先以 Schwartz 窗在 $k$ 上测试，$A_z$ 在有限区间可积，等式可按分布读。右侧在 $s\in(0,\lambda)$ 和 $A_z$ 卷积后是二次函数，由 $(h-s)^{-1/2}$ 局部可积。这就在 $Y>0$ 给了几乎处处的同一版本。展开余弦并用半阶积分的 Beta 公式得 $Z_b=I^{1/2}e^{-BI}A_z$，证 (5)。左边只逆去与质量无关的一段。由 $\|I^a\|\le\lambda^a/a!$ 对整数 $a\ge0$，有 $\|e^{bI}\|\le e^{2\sqrt{\lambda b}}$，而且该算子保前述长度支撑。

## 在全内部空间取极限

选取良好的 $b\to\infty$ 使 $\|v(b,\cdot)\|_{L^2_k}\le C$，由 $db/b$ 的无穷尾和原二次范数可行。先对 (5) 左边施加 $\chi(M)$，由[余弦传播 (2)](rest.md)得
$$
      \operatorname{supp}_\Lambda \chi(M)e^{bI} Z_b
                        \subset[0,r+\sqrt{\lambda/b}].
$$
随后才为估计误差而拆质量。$M>b/4$ 的贡献至多 $C_\lambda b^{-1/4}\exp(2\sqrt{\lambda b}-c(b/4)^\alpha)$，故小于任意 $b^{-N}$。$M\le b/4$ 时在 $|z'|\le1/L$ 对
$\exp(-z'M^2 I/2)A_{z'}$ 用 (4) 与同样的指数算子界，右侧仍是 $C_\lambda e^{C_\lambda\sqrt L}\|f_j\|_2$。实际 $zL\le1/2$。故取至 $N$ 阶的余项至多再乘 $2(zL)^{N+1}$。乘 $\chi$ 后可积平方并对全部重数求和。有限展开的每个系数在 $M>b/4$ 的尾同样小于任意 $b^{-N'}$。于是得到全空间渐近式
$$
   \chi(M)e^{bI} Z_b=
   \sum_{l=0}^N z^l I^{1/2}\chi(M)
          \sum_{a=0}^l\frac{(-M^2 I/2)^a}{a!} A^{[l-a]}
                      +O_{\lambda,\chi,N,v}(z^{N+1}) .               \tag{6}
$$
先取常数项，再减去已取出的项并依次除相应次幂，故各阶系数均支在 $\Lambda\le r$。$I^{1/2}$ 与长度对易且单射，因为平方为 $I$。$M^{2a}\chi(M)$ 仍是同半径的许可窗，故按 $l$ 对所有窗同时归纳，去掉内和中 $a>0$ 的各项，得 (1)。静止自旋消失来自 $D_n$ 的次数。将 (1) 与 $h\mapsto J_0(2\sqrt{hE})$ 及其各阶导数在有限区间配对，即得 (2) 的长度结论。

尚缺从整组带有自旋尾的零长度系数提取有限低阶局域波的方法。[真菱形方向 (1)–(4)](../mirror/real.md)可用于纯光向幂的真局域波。$\Lambda$ 支撑小和静止自旋衰减本身尚未验证该局域输入。

[hankel]: ../../20261211-ising-c4-02-entropy/front/hankel.md
