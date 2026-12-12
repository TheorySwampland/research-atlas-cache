# 截断三次和的同窗比较

采用[三标稿 (3)](stretch.md)的碰撞连续性与全几何上盖。固定整数 $k>1$，令
$$
    P_X(f)=\tfrac16\iiint \rho_X(x,y,z) f(x)f(y)f(z)\,dx\,dy\,dz,
             \qquad
    M_k=\sup_{X,\ f}\frac{P_X(f)}{P_{X(k\cdot)}(f)}
$$
其中 $X$ 取全部实际切线，$f$ 取非负非零光滑紧支体窗。按[三边伸长](stretch.md)和[逐三标上盖](dilation.md)，$1<M_k\le D_k<\infty$。这里**三个槽必须取同一枚窗**。本页给出从光滑同窗比较回到跨越任意多尺度的原格三次和的一种办法。分组保留首尾误差的思想也见 [01 端弥散稿 (5)、(10)][diffuse]，该稿处理两条固定切线的虚源首根。

## 要估的和

令 $H$ 为非空有限点表，$\nu$ 为其上非负权，每站取一枚 $r_i\ge1$。对有序三标 $i,y,z$ 令 $D=\operatorname{diam}_\infty(i,y,z)$，$s=\max(r_i,r_y,r_z)$，$\chi=\mathbf1_{\{2D\ge s\}}$。$P(\nu),P'(\nu)$ 均为对 $\nu^{\otimes3}$ 配以 $\chi/6$ 的和，两者的核分别为 $\rho(i,y,z)$ 及 $\rho(ki,ky,kz)$，在原格计算。置 $q(r)=g(r)^2$，
$$
                   B(\nu)=\sum_i \nu_i q(r_i) \nu(B_{r_i}(i))^2.
$$
若 $\min r_i\to\infty$，$B(\nu)=o(P(\nu))$，则
$$
                     \boxed{\quad P(\nu)\le (M_k+o(1))P'(\nu).\quad}  \tag{1}
$$
可假定 $P(\nu)>0$。这里不要求在全部格距上抽出同一条切线，$r_i$ 也无需满足 Lipschitz 性质。

## 一张固定尺度窗

固定正整数 $m$，置 $\delta=2^{-m}$。每个二幂 $R\ge1$ 取独立连续均匀平移的边长 $R$ 的半开立方网格。只取 $r_i\le R$ 的站。在每个顶盒 $C$ 上，用 $\nu_i$ 乘一枚在 $i/R$ 的光滑概率窗，半宽 $\delta$，基准形状固定在单位盒。按 $R$ 为单位可先平移顶盒至单位立方。用格原核计算三次和时，可等价地将每份概率窗换成原格尺度下的格胞质量 $p_i$，格胞标号只作相对 $i$ 的整数平移，$\max p_i\le C/(\delta R)^3$。映后仍用原格计算，把**已取好的格点**逐一乘 $k$，不改质量。

写 $E_{C,R},E'_{C,R}$ 为这张表用两种核计算的不加 $\chi$ 的三次和，仍有 $1/6$。固定 $m$ 时，对任意顶盒及权有
$$
               E_{C,R}\le(M_k+o_{R\to\infty;m}(1)) E'_{C,R}.      \tag{2}
$$
确实齐次性允许把总质量取一。若有违反列，取 $1/g(R)$ 为单位，先抽出切线，再抽取单位盒内中心概率的弱极限。卷积后是固定紧集上光滑概率密度，格胞近似在物理单位下一致有界，故按三点直径的全几何上盖及 $2\beta<3$，碰撞带上积分一致可忽略。分离部分按[切线传递](stretch.md)收敛。除以 $q(R)$ 后两个极限正好为同一光滑窗在 $X$ 及 $X(k\,\cdot)$ 上的三次项，后者严格正。这证明 (2)。

## 把各尺度相加

令 $E=m^{-1}\sum_R E_{\rm grid}\sum_C E_{C,R}$，$E'$ 同理。对每个固定 $m$，令 $\min r_i$ 充分大，使 $\delta R\ge1$ 在非空盒都成立。所有项非负，以下估计同时证明总和有限。

对 $2D\ge s$ 的三标，$D$ 趋于无穷。在 $R\ge\max(D,s)$ 时，三站同胞的概率为
$$
          \prod_{j=1}^3(1-\operatorname{span}_j/R)_+=1+O(D/R);
$$
$\operatorname{span}_j$ 为第 $j$ 坐标极差。$R<D$ 或 $R<s$ 时无贡献。将三份标记按相应的概率窗独立扰动，重复标记也独立。扰动后的任一种核的期望上盖为
$$
                        C_k q(\max(D,\delta R)).
$$
当 $D\ge10\delta R$ 时由直径比较；否则只用两枚扰动标记的相对距离，用单份最大胞质量和二点行和上盖。对 $\delta R\le\xi D$，$\xi$ 小且固定，扰动后的核与原值相差至多
$$
             (\omega_k(\xi)+o_{\min r_i\to\infty}(1)) q(D),
            \qquad \omega_k(\xi)\to0\quad(\xi\downarrow0).
$$
这是三标碰撞延拓与切线紧性给出的全形状一致连续模。

因此 $D\le R\le D/\delta$ 间共 $m+O(1)$ 项，其中 $R<s$ 至多损失固定个，距上端 $O(1+\log(1/\xi))$ 项只用常数比较，其余项用连续模。所有 $D/R$ 误差之和有界。$R>D/\delta$ 的尾用 $q(\delta R)$ 几何求和。故在 $2D\ge s$ 的三标上，两种总核与各自原核的相对差均至多
$$
       C_k\Big(\omega_k(\xi)+\frac{1+\log(1/\xi)}{m}\Big)
                       +o_{\min r_i\to\infty}(1).
$$
先固定 $\xi,m$，再送最小半径。

若 $2D<s$，只看 $R\ge s$。同样的扰动期望上盖可改为 $C_k q(\delta R)$，从 $s$ 起求和至多 $C_{k,m}q(s)$。以给出最大半径的站为 $i$，其余两站均在 $B_{r_i}(i)$，故这类误差总共至多 $C_{k,m}B(\nu)$。由全几何式 $P\asymp_k P'$。现在将 (2) 相加，先令 $\min r_i\to\infty$ 且 $B/P\to0$，再令 $m\to\infty$、$\xi\downarrow0$，得到 (1)。

[diffuse]: ../../20261211-c4-01-dilation-order/terminal/diffuse.md
