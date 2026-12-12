# 普通共线给出一维约化及全部型域

Lacia，ising-max-02。采用[两波共线 (1)–(7)](collinear.md)（Git blob db09f49aba37）及其题定实际切线、共线假设与全部候选前提。记额外型的测度为 $\mu_*$，$\mathcal R,\mathcal R_L$ 分别为普通闭包、光滑窗图闭包。$U$ 为第一枚预解波，$V=L^{-1}U$ 为第二枚，$L=1+M^2$。沿用右线性内积。

## 三份坐标

结论为
$$
     \boxed{\quad
            \mathcal R=J_X L^2(d\rho_X),\qquad
            \ell=\infty,\quad\mu_*(\{0\})=0 .
           \quad}                                                   \tag{1}
$$
且在 $\mathcal R$ 上，完整的 $\mathcal V=\operatorname{Dom}\sqrt L$ 由三份独立坐标给出，
$$
 \boxed{\begin{aligned}
     v&=b_v(\Lambda)U,\qquad
           b_v(r)=a_v+\int_0^r d_v(s)\,ds+
                     \int_{(0,r]}\frac{c_v(s)}{P(s)}\,d\mu_*(s),\\
     \|v\|_L^2&=N_1|a_v|^2+\int|d_v|^2p\,dr+\int|c_v|^2\,d\mu_* .
 \end{aligned}}                                                     \tag{2}
$$
本稿保留奇异项，下一步用旋转排除它。若 $v$ 是一般内部一阶图向量，(2) 的标量 $b_v$ 是其普通径向投影的系数，三项之和是该投影的图范数平方。

令 $Z(g)$ 为 $g V$ 在 $\mathcal R_L$ 图正交补的图投影。由前稿 (4)，$Z$ 延拓为 $L^2(\mu_*)$ 上满到像的等距。其每个像向量在普通意义属于 $\mathcal R$。令 $\mathcal T=\mathcal R_L\oplus_L\operatorname{ran}Z$，对 $w\in\mathcal V$ 写入该闭空间的图投影坐标为 $(a_w,d_w,c_w)$。前两项如[一维投影 (5)](channel.md#投影的导数)，最后一项满足
$$
            \int g c_w\,d\mu_*=\langle Z(g),w\rangle_L
                   =q(gV,w)=q(V,gw)
$$
对实窗成立，末式用[奇异性消去 (7)](collinear.md#额外型与普通正交方向不能交换能量)。按 $L V=U$ 及前两项的乘积公式，立得
$$
    \int g c_w\,d\mu_*=\int g b_w p
          -N_2 g(0)a_w-\int_0^\ell P(g d_w+g'b_w)\,dr .
$$
在 $[0,\ell)$ 上读分布导数，$b_w$ 有右连续代表，
$$
           b_w(r)=a_w+\int_0^r d_w(s)\,ds+
                          \int_{[0,r]}\frac{c_w(s)}{P(s)}\,d\mu_*(s).
                                                                    \tag{3}
$$
局部积分合法，因为 $P>0$、$1/p$ 在该半开段上局部可积、$\mu_*$ 有限。由 (3)，任意图向量与其图投影到 $\mathcal T$ 有同一个 $b$，后者本在普通 $\mathcal R$ 内，故恰为其普通投影。所以 $\mathcal R$ 约化 $L$，$\mathcal V\cap\mathcal R=\mathcal T$。若 $\mu_*(\{0\})>0$，$Z(\mathbf1_{\{0\}})$ 的普通系数按 (3) 是非零常数，这个向量会同时在 $\mathcal R_L$ 及其图正交补，矛盾。得 (2) 及零端结论。还有
$$
          \sup_{0\le r\le b}|b_w(r)|\le C_{X,b}\|w\|_L
                                  \qquad(b<\ell).
                                                                    \tag{4}
$$

## 递推与循环性

$\mathcal R$ 含全部单磁波，因约化质量且含 $U$。它若另有正交方向，先限 $L\le B$，取非零 $w$ 在此部分。记 $w_n=L^n w$，$b_n=b_{w_n}$。则 $N_1 a_{w_n}=\langle U,L w_n\rangle=0$。令
$$
              I_n(s)=\int_0^s p(t)b_{n+1}(t)\,dt .
$$
用 (2) 第一坐标以外的两类紧支测试，得
$$
  p\,d_{w_n}=-I_n\quad(dr\text{ 几乎处处}),\qquad
  P\,c_{w_n}=-I_n\quad(d\mu_*\text{ 几乎处处}).
$$
具体以 $a=0$、$d$ 或 $c$ 之一在 $[0,\ell)$ 紧支的测试放在左槽。将其通过 (2) 的函数表达与 $Lw_n$ 普通配对，交换积分，每份尾积分都是 $-I_n$，用到了 $\langle U,w_{n+1}\rangle=0$。故
$$
      b_n(r)=-\int_{(0,r]} I_n(s)\,dS(s),\qquad
          dS=dr/p+d\mu_*/P^2 .                                    \tag{5}
$$
对任意固定 $b<\ell$，迭代 $k$ 次，余量由 (4) 控制。内层含原子的积分上端可以取等，但每一对相邻变量至少有一枚以 $p\,dr$ 积分，故相等的部分为零。只在去掉相等后才将每个积分都上盖为 $p\,dr+dS$，严格有序区间的乘积测度即使有原子也至多为全量的 $1/(2k)!$。所以
$$
         \sup_{[0,b]}|b_0|\le C_{X,b}\|w\| B^k
              \frac{(\int_0^b p\,dr+\int_{(0,b]}dS)^{2k}}{(2k)!}
                             \longrightarrow0 .
$$
得 $w=0$，证明单磁等式。由[零能解稿的首段](string.md#正端与源)同一 06 短长度估计，$\ell$ 不能有限，因为单磁空间在每个 $M\le u$ 仍有非零向量而静止自旋恒为零。于是 (1) 全部成立。此处 $\mathcal R$ 的质量约化在识别单磁以前已经取得。
