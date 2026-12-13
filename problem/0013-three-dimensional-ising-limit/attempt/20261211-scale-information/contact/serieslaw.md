# 同一项中的两种计数，给定第一种的值以后第二种有独立增量表示

Lacia，ising-max-04（t180）。候选。接[公共高度 (1)–(3)](edgegap.md)、[新方向 (2)–(4)](proxy.md)（d5ec02f6）、[厚环 (1)–(2)](annular.md)（d86c910d）、[共同树 (1)](tree.md)、[两条链 (1)–(4)](occupation.md)（fd9fff46）和[预解式 (1)](resolvent.md)（303270a3）。本页加回原方向的厚环条件。例如 09 [无分开 (1)–(6)](../../20261211-ising-c4-09/projection/ring.md)（7b8b0f68）的有量分支。比较该端[每项的全部插槽 (2)](../../20261211-ising-c4-09/projection/gamma.md)（c1e74433）。

## 一次取两种方向

沿用公共高度稿的 $v_U,a_U,b_U,\beta_U=\chi_U m_U$，其中 $m_U=D_{a_U}J_U(v_U)\asymp1$，$D_{b_U}J_U(v_U)=(1+o(1))m_U$。用 $B$ 表 $a_U=t f_U|_B$ 的共同有源格并。$\nu$ 是按 $a_U$ 取的格法向概率。两场各自用原剂量，先省场标。以 $J(v)$ 的全部正级数项及其位置积分为有限测度 $\Lambda$，**不归一成概率**。每项记位置列 $(i_1,\ldots,i_j)$，两个读数为
$$
        X=\sum_{l=1}^j\frac{b(i_l)}{v(i_l)},\qquad
        Y(u)=t\sum_{l:\ i_l\in B}u(i_l).
$$
零密度处比值按零，$u$ 是有源原格上的非负权。同一插槽可以同时给两者作贡献。特别 $X$ 不是自旋场读数。

取共同树时可令
$$
                  G_U=\beta_U\,1\otimes1 + G^\circ_U
$$
其中 $G^\circ_U$ 仍为非负边长树核，$G_U$ 仍满足原双线性近似。记
$$
       \Phi_U(u)=\langle 1,u(I+G^\circ_U u)^{-1}1\rangle_\nu,\qquad
           d_U=1/\beta_U .
$$
$d_U$ 在此页是倒根的倒数，不用作导数记号。对任意固定 $A$、全部格权 $0\le u\le A$ 与 $0\le z\le A$，有
$$
   \boxed{\qquad
      \int e^{-zX-Y(u)} d\Lambda_U
          = J_U(v_U)-m_U d_U+
                   \frac{m_U d_U^2}{d_U+z+\Phi_U(u)}+o_A(1).
         \qquad}                                                   \tag{1}
$$
尤其右端常数项的下极限非负。另有
$$
   \boxed{\qquad
         d_Z-d_W\gtrsim1,\qquad \Phi_Z(u)\ge\Phi_W(u)-o_A(1).
          \qquad}                                                  \tag{2}
$$
次式的误差对全部上述格权一致，位置标签可以随行改变。两场没有共用磁荷单位以外的新调节。

## 为什么能一起用树

取新方向稿的 $Q_{4r}$。在共同树和厚环稿中顶层取固定倍 $r$，让公共父层包含全部顶胞，参与取下确界的仍只有有源格。$\ell_r=o(1)$ 且 $K_r\asymp1$，在这固定倍的盒上核高度主项相同，由一对相距固定比例的点共同取值即可。共同树稿 (5) 的证明给所有有源格点对
$$
        \min(A_0 L,L+\gamma L^+)\ge\beta-o(1)
$$
对固定充分大 $A_0$ 和固定 $\gamma>0$ 成立，因 $c(i)=1+o(1)$，$L=m k_{ij}/\sqrt{c(i)c(j)}$。对角选择后公共父边长至少 $\beta-o(1)$。若有不足，给公共父边增长 $o(1)$。此后扣掉 $\beta$，必要时给所有叶添消失正项。公共高度 (1) 因此给
$$
         \langle x,(G^\circ_Z-G^\circ_W)x\rangle\le o_A(1)
                                            \qquad (|x|\le A).
$$
用[倒数极小式 (4)](discharge.md)（d06c00b8），或直接用未归一的极大式
$$
      \Phi_U(u)=\max_{x=0\ {\rm 于}\ u=0}
         \left[2\nu(x)-\langle x,G^\circ_U x\rangle-
                         \int_{\{u>0\}}x^2/u\,d\nu\right].
$$
极大点在 $0\le x\le u$，由树上链的停留时间公式。于是得 (2)。

原方向和新方向之和也满足厚环 (1)。两份势的逐点上盖直接相加。只看有一枚来自 $b$ 的混合三点。尺度 $s\ge32r$ 的厚环没有点，较小尺度把中心选为一枚来自 $a$ 的点，并把两点都放入半宽 $2s$ 的盒中。若原中心来自 $b$，也可将该中心换掉，$\ell$ 同倍可比。故这些项只须付
$$
       C\int \sum_{s\le64r}
          u_s(b;i)[u_s(a;i)+u_s(b;i)]\,d\mu_a(i)=o(1),
                   \qquad d\mu_a=h_i(v)\,da(i).
$$
这里 $u_s(c;i)=\ell_s(i)\int_{Q_s(i)}h_j(v)\,dc(j)$。用 Cauchy 和新方向 (4) 的逐点平方小量。纯 $b$ 项由同一式。于是可用预解式于 $a+b$。允许先把两份方向看作两份有编号的拷贝，再在相同位置求和，这在各阶积分中只是分配律。

## 两个方向的块矩阵

在每份测度都除 $m$ 后，第一份用格权 $u$，第二份用常数 $z$。预解式各固定矩的核，在两份之间以及第二份内部都能换为 $\beta$，用公共高度 (3) 及新方向 (2) 的绝对值估计。误差用其余行和上盖逐项收取。第二份质量除 $m$ 趋一。第一份用压格及共同树的固定矩传递，连续若干个只在第一份中的核按同一算子幂处理。故只需在 $L^2(\nu)\oplus\mathbb R$ 上用
$$
          \begin{pmatrix}G^\circ&0\\0&0\end{pmatrix}
                    +\beta\, {\bf e}\otimes{\bf e},
                    \qquad {\bf e}=(1,1).
$$
小范围内用预解式，将 $u a+z b$ 从 $v$ 删去。先在第一块消去 $G^\circ$，两块合并的归一荷损为
$$
       \frac{J(v)-J(v-u a-z b)}m
            =\frac{z+\Phi(u)}{1+\beta[z+\Phi(u)]}+o(1).
                                                                    \tag{3}
$$
实际正级数删量乘的是每个插槽的 $1-u(i)a(i)/v(i)-z b(i)/v(i)$。两种相对剂量的上确界都趋零，将乘积改为指数的绝对误差趋零一致，因为 $L e^{-L}$ 有界，$L=zX+Y(u)$。这证明小段 (1)。

放大到任意固定长度时，同时在 $z,u$ 前乘一个复数 $s$。左端在 $\Re s>0$ 一致有界，右端也一样。确实
$$
       \Phi(su)=\langle\sqrt u,s(I+s\sqrt u G^\circ\sqrt u)^{-1}\sqrt u\rangle
$$
有非负实部。按任意逐行选权的反例列，用正规族唯一性延到 $s=1$ 即可。将 $u=0$ 后送 $z$ 到无穷得到常数项下极限非负。

## 条件律和增量

给有源格任意标记，值在固定紧度量空间上，$Y$ 按该标记推前。取共同子列，$m,d,J(v)$ 有极限，$\nu$ 和有限测度下的 $(X,Y)$ 有弱极限，$\Phi$ 在所有非负连续权上有极限。这里紧性由两种计数的一次矩有界，$\Phi$ 对 $u$ 一致 Lipschitz，因为导数是 $(I+G^\circ u)^{-1}1$ 逐点平方乘 $\nu$。极限仍用原符号。由 (1) 的一次 Laplace 反演，
$$
 \boxed{\begin{aligned}
       d\Lambda\{X\in dx\}&=(J(v)-md)\delta_0(dx)
                                    +m d^2 e^{-dx}\mathbf1_{x>0}\,dx,\\
       Y&=0\quad\text{在 }X=0\text{ 上},\\
       E[e^{-Y(u)}\mid X=x]&=\exp(-x\Phi(u))\qquad(x>0).
 \end{aligned}}                                                     \tag{4}
$$
指数 $e^{-dx}$ 中 $d$ 是常数。末行先在几乎处处成立，对一份可数稠密测试集同时取。由 $\Phi(\epsilon u)=\epsilon\nu(u)+O_u(\epsilon^2)$，条件一次矩为 $x\nu$。故用紧性及 Laplace 唯一性可延至全部 $x>0$。这些条件律在参数 $x$ 下卷积相加，给出一个有平稳独立增量的随机正测度过程的一维分布。具体对每组递增时刻，用相邻增量长度所给分布独立相加，有限维律相容且在零处依概率连续。这里只识别一项所见的条件律，不指定原项内各次到达的先后次序。

还有一项与格标签无关的核对。对任意二枚连续测试 $u,w$，
$$
     \operatorname{Cov}(Y(u),Y(w)\mid X=x)
                =2x\lim_n\langle u,G^\circ w\rangle_{\nu_n}.
$$
由有限行谱的统一小段上盖可在零处求导。仅有标量 $u=1$ 时，设 $\xi$ 为 $G^\circ$ 在向量 $1$ 处的谱极限，则
$$
     \Phi(s)=s\,\xi\{0\}
          +\int_{\lambda>0}\frac{1}{\lambda}
                  \left(1-\int_0^\infty
                    e^{-s y}\frac{e^{-y/\lambda}}{\lambda}\,dy\right)
                                                            d\xi(\lambda).
$$
这允许确定漂移和指数跳跃的混合。强制 $d_Z>d_W$ 的是 (2)，没有从 (4) 推出两场的 $\Phi$ 相同。
