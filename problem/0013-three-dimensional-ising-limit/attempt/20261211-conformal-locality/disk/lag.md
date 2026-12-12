# 两个自旋上限之间的伸缩压缩

Lacia。采用[逆权 (1)–(3)](inverse.md)、[磁列 (1)–(4)](schur.md)及其候选输入。在逆权 $\tau$ 的直积分上固定整数 $0\le k<j$。用 $P_{r,j}$ 表真实长度不超过 $r$ 且静止自旋绝对值不超过 $j$ 的交投影，$U_s$ 为酉伸缩，$U_s P_{r,j}U_s^*=P_{e^s r,j}$。各层按自然包含放到同一空间，不把高径向频率得到的速度匹配当作包含。记
$$
    A_r=P_{r,j}-P_{r,k},\quad \mathcal D=A_1 H,\quad
    w=z_{1,j}-z_{1,k},\qquad
    \|w\|^2=B_j-B_k .
$$
下文 $L(s)$ 作用于 $\mathcal D$，与[整数速度](../horizon/integer.md)的 $T_j$ 无关。

## 压缩的两个方向

对 $s\ge0$，$L(s)=A_1 U_{-s}|_{\mathcal D}$ 构成强连续收缩半群。对 $x\in\mathcal D$，
$$
 \boxed{\begin{aligned}
     L(s)x&=U_{-s}(1-P_{e^s,k})x,&
      \|x\|^2-\|L(s)x\|^2&=\|P_{e^s,k}x\|^2,\\
     L(s)^*x&=U_sP_{e^{-s},j}x,&
      \|x\|^2-\|L(s)^*x\|^2&=\|(1-P_{e^{-s},j})x\|^2 .
 \end{aligned}}                                                     \tag{1}
$$
确实 $x=P_{1,j}x$，$P_{1,k}x=0$，所以 $A_{e^s}x=(1-P_{e^s,k})x$，$A_{e^{-s}}x=P_{e^{-s},j}x$。由任一行的投影嵌套得半群律。$L(s)^*\to0$ 强，而
$\lim_{s\to\infty}\|L(s)x\|=\|\mathbf1_{\{|S|>k\}}x\|$，后者用[各带闭包 (1)](../horizon/match.md)。

高层中同一个 $x$ 在 $y=\log R_j$ 坐标写成 $x_+(y)$，把 $\mathbf1_{|S|\le k}x$ 在 $\log R_k$ 坐标写成 $x_-(y)$。则 $x_+$ 支在负轴，$x_-$ 支在正轴。两行的平方损失对 $s$ 求导分别是 $\|x_-(s)\|^2$、$\|x_+(-s)\|^2$，几乎处处成立。

相邻层时，这两份读数还由同一个有界算子给出。按[相邻层](characteristic.md)取 $k=j-1$，$d_\pm=T_\pm-X_\pm^2/j^2$，$W$ 为相邻速度等距，$C=\sqrt{d_+}-W\sqrt{d_-}I^*$。由 $W$ 交织伸缩、长度且在 $d_->0$ 上为等距，在相应角坐标有
$$
 \boxed{\quad
        (Cx)(y)=
        \begin{cases}
           \sqrt{d_+}\, x_+(y),& y<0,\\
           -W\sqrt{d_-}\,x_-(y),& y>0 .
        \end{cases}
 \quad}                                                            \tag{2}
$$
右边的 $W$ 指作用在角纤维上的算子。故 $\|Cx\|^2=\|\sqrt{d_+}x\|^2+\|\sqrt{d_-}I^*x\|^2$。这里没有任意声称两种长度的本征向量正交，(2) 用了 $x\in\mathcal D$ 才有的两份单侧支撑。

## 零层输入的收敛与反向读数

以下取 $k=0$。$s\ge0$ 时有
$$
 \boxed{\begin{aligned}
      e^{\delta s} L(s)^* w
             &= z_{1,j}-P_{1,j} z_{e^s,0},\\
      e^{\delta s}\langle w,L(s)x\rangle
             &=\langle w,x\rangle-
                   \int_0^s e^{\delta t}\langle a_0,x_-(t)\rangle\,dt,
                \qquad x\in\mathcal D,\\
      \|L(s)^*w\|&\le C_j e^{-(\delta+\eta)s}.
 \end{aligned}}                                                     \tag{3}
$$
第一式由 (1) 及 $U_s z_{1,\ell}=e^{-\delta s} z_{e^s,\ell}$ 直接得到。第二式代入 $z_{e^s,0}(y)=\mathbf1_{y\le s}e^{\delta y}a_0$，第三式用[磁列 (3)](schur.md)。因此对 $x=w$，
$$
   B_j-B_0=\lim_{s\to\infty}
                  \int_0^s e^{\delta t}\langle a_0,w_-(t)\rangle\,dt .
                                                                    \tag{4}
$$
在 $k>0$ 时，(3) 前两式仍可把零层换成 $k$，但[降阶多项式 (4)][ladder]含有 $B_{jk}(S)$，此处不使用第三式的相应推广。

## 若磁系数的平均发散

若 $B_j\to\infty$，令 $b_j=(B_j-B_0)^{1/2}$，$\xi_j=w/b_j$，省略 $b_j=0$ 的项。任意 $s\ge0$ 有
$$
 \boxed{\quad
    \|e^{\delta s}L(s)^*\xi_j-\xi_j\|
        \le b_j^{-1}\sqrt{B_0(e^{2\delta s}-1)} .
 \quad}                                                            \tag{5}
$$
这是 (3) 首式减去 $w$ 后只保留零层 $1<R_0\le e^s$ 的输入。特别对于任意 $0<\theta<1$，在
$$
        0\le s\le (1-\theta)(\log b_j)/\delta
$$
上，右边一致趋零。故 (3) 末行的常数在这些层上必然无界。若 $B_j$ 来自紧集上的全一极点，则[逆权 (5)](inverse.md)已保证这种发散。

同一结论可以按固定输入的平方和读取。写 $w_\ell=z_{1,\ell}-z_{1,\ell-1}$，$A^{(\ell)}=P_{1,\ell}-P_{1,\ell-1}$，仍以 $s\ge0$ 计。则
$$
 \boxed{\quad
     \sum_{\ell=1}^{\infty}
        \|A^{(\ell)} z_{e^s,0}\|^2
           \le B_0(e^{2\delta s}-1),\qquad
        \lim_{s\to\infty} A^{(\ell)} z_{e^s,0}=w_\ell
                     \quad(\ell\text{ 固定}).
 \quad}                                                            \tag{6}
$$
首式因各正交差只读零层外段，次式由 (3) 的两次使用。以 (6) 左侧开平方记 $G(s)$。若有 $\liminf_{s\to\infty}G(s)<\infty$ 则 $\sup_j B_j<\infty$。反过来，若 $\sup_j B_j=\infty$，则 $G(s)\to\infty$，而非仅有某列 $s$ 上无界。这里没有交换极限和无穷和。在 [12 有限自旋真交的稠密性 (1a)][finite]下，
$$
          G(s)=\|(\mathbf1_{\Lambda\le1}-P_{1,0}) z_{e^s,0}\| .
$$
因此可固定远端的零自旋磁输入，考察它在真实长度单位带的返回。尚缺的是这个返回量随 $s$ 的上盖。(5) 中的半群空间随 $j$ 变化，不给固定有限层上的非零本征向量。

[ladder]: ../../20261212-ising-12-scale-flow/cone/ladder.md
[finite]: ../../20261212-ising-12-scale-flow/finite.md
