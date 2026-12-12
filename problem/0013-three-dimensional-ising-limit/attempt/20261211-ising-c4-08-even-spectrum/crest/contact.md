# 负能量评价在全部有限质量列上迫使等速

本端 ising-c2-08，Lacia。2026-12-12 UTC，条件证明。采用[有限角列 (1)–(4)](poly.md)、[正核 (1)–(7)](chain.md)及其全部上游。仍是任一三维临界最近邻 Ising 实际磁切线，固定 $\ell\ge0,N\ge1$。所用谱族是 $\mathcal R^{(\ell,N)}\cap P_{r^2}\mathcal H$ 的正交投影。它的变量记为 $\widetilde Z$，$r$ 是其标量值。以下不把不同 $N$ 的投影视为彼此对易。

## 结论

在开正轴，[正核稿 (1)](chain.md#有限重数的表示) 的 $dm$ 与 $d\mu$ 纯绝对连续，两者的密度满足
$$
 \boxed{\qquad
         m'(r)>0,\qquad \mu'(r)>0,\qquad
                    m'(r)\mu'(r)=4I_N
                     \quad\text{几乎处处}.
       \qquad}                                                       \tag{1}
$$
两处严格正指矩阵正定。故 $\widetilde Z$ 纯绝对连续，谱型与整条正半轴的 $dr$ 等价，重数处处按几乎处处的意义为 $N$。取 $\xi\in\mathcal R^{(\ell,N)}\cap\operatorname{Dom}\sqrt E$，任意实 $s$，
$$
  \boxed{\qquad
     \|\sqrt E e^{is\widetilde Z}\xi\|^2+
     \|\sqrt E e^{-is\widetilde Z}\xi\|^2
            =2\|\sqrt E\xi\|^2+\tfrac12 s^2\|\xi\|^2 .
       \qquad}                                                       \tag{2}
$$
这里 $E$ 为物理能量。矩阵证明不先由波速上盖取迹，而从评价的双边增长确定每一个分量的速度。

## 定标及上盖

用正核稿的 $z=1+k^2,\ A_k,B_k,C_k,\mathsf N_z$，$\Delta=\operatorname{diag}(z^{d_i})$ 同有限角列稿，令
$$
             g_k(r)=\frac{e^{2kr}}{\sqrt{z w(z)}} .
$$
在每个正紧段上，$k\to\infty$ 时有共同的矩阵序比较
$$
   c g_k(r)^2 I\le \Delta\mathsf N_z(r)\Delta\le C g_k(r)^2 I,
      \qquad d\mathsf N_z=A_k^*d\mu\,A_k .                           \tag{3}
$$
取 $r>0$ 为 $\mu,m$ 各矩阵元的有限导数点，起初不要求导数正定。这个集合有 Lebesgue 满测度。下文的矩阵范数取普通算子范数，常数可依赖此 $r$。在 $x\in[3r/4,5r/4]$，
$$
 \begin{split}
    \|B_k(x)\Delta\|&\le C_r k^{3/2}(1+k|x-r|)^{1/2}g_k(x),\\
    \|A_k(x)\Delta\|&\le C_r k^{1/2}(1+k|x-r|)^{3/2}g_k(x).
 \end{split}                                                       \tag{4}
$$
说明核算。取正核稿中 $a<r/8$，$S_a$ 的 $-z$ 值至多 $C_a e^{2a\sqrt z}$。$B_k$ 的公式在 $x\ge r/2$ 可把 $r/4$ 以下的贡献连同这项一起估为 $C(1+k)^C g_k(r/4)$，用 $U_a$ 的二次范数和 (3)。在 $[r/4,x]$ 从右向左拆长 $1/k$ 的小段。距 $x$ 为 $j/k$ 起的一段内，$\operatorname{tr}d\mu$ 的质量至多
$$
        C_r (1+k|x-r|+j)/k ,
$$
因为它包含于以 $r$ 为心、半径 $|x-r|+(j+1)/k$ 的区间，使用 $r$ 处的有限导数及局部有限性。对 $\int d\mu\,A_k\Delta$ 用 Cauchy 和 (3)，此段至多
$$
      C_r\left(\frac{1+k|x-r|+j}{k}\right)^{1/2}
                                        e^{-2j} g_k(x).
$$
乘 $k^2$ 求和得首式，实际上在 $x\ge r/2,\ x\le5r/4$ 即成立。由 $A_k=m B_k-k^2 L_k$，在 $r/2$ 处先有 $C_r(1+k)^C g_k(r/2)$ 上盖。再对 $dA_k=dm\, B_k$ 作同样的小段分解，$\operatorname{tr}dm$ 有相同的小段质量上盖，遂得第二式。此处允许 $m$ 尚有奇异部分。

## 放大到整条实轴

令 $x=r+t/k$，取两份矩阵
$$
      X_k(t)=\frac{A_k(x)\Delta}{k^{1/2} g_k(r)},\qquad
      Y_k(t)=\frac{B_k(x)\Delta}{k^{3/2}g_k(r)} .
$$
在固定紧 $t$ 段，$k\,dm(r+dt/k)$ 和 $k\,d\mu(r+dt/k)$ 两份推前的累积函数分别一致趋于 $m'(r)t,\mu'(r)t$，以 $t=0$ 为基点。确实在一阶余项中用 $|x-r|\le C/k$，再乘 $k$。这也意味着在每个紧段上各小区间的迹质量被其长度的固定倍加 $o(1)$ 控制。由 (4) 及
$$
           dX_k=(k\,dm)\,Y_k,\qquad dY_k=(k\,d\mu)\,X_k
$$
得局部一致有界，且连续模至多为 $C|t-u|+o(1)$。有限维、有限网格和对角取列给在每个紧段的一致收敛子列，极限 $X,Y$ 连续。积分通过极限，得全实轴的常系数方程
$$
   \frac d{dt}\binom X Y
        = \begin{pmatrix}0&m'(r)\\ \mu'(r)&0\end{pmatrix}
                                      \binom X Y .
                                                                    \tag{5}
$$
由 (4)，两个极限范数和至多 $C_r(1+|t|)^{3/2}e^{2t}$。另外，(3) 在 $r$ 和 $r-H/k$ 相减，先取固定 $H$ 充分大再过极限，得到
$$
                 \int_{-H}^0 X(t)^*\mu'(r) X(t)\,dt\ge c_r I .
                                                                    \tag{6}
$$
这里 $k\,d\mu$ 的推前与 $X_k$ 的两个 $k^{-1/2}$ 正好相消。故 (5) 至少有 $N$ 个线性无关的列解服从所述双向上盖。

(5) 的系数矩阵所有特征值为实数。其平方的两个块是半正定矩阵的乘积，非零特征值与用一个因子的平方根对称化后的矩阵相同，皆非负。由于 $t\to+\infty$ 和 $t\to-\infty$ 两端都有同一个 $e^{2t}$ 乘多项式上盖，Jordan 展开只容许特征值 $2$ 的广义特征空间。由 (6) 它的维数至少 $N$。以 $\operatorname{diag}(I,-I)$ 作相似变换会把 (5) 的系数变号，所以 $-2$ 亦有相同的代数重数。总维为 $2N$，没有零特征值。两份导数遂均正定，$m'\mu'$ 相似于正定 Hermitian 矩阵且其特征值全为四，证得 (1) 的密度关系。

## 行列式的局部总量

对 $r$ 的每一正则点，在 (4) 取 $x=r$，由正核稿 (5) 的下盖，
$$
      c_r k^2 g_k(r)^2 I\le
          \Delta C_k(r)\Delta
                   \le C_r k^2 g_k(r)^2 I .                         \tag{7}
$$
令 $H_k=A_k B_k^{-1}$。$C_k=B_k^* A_k>0$，故 $H_k$ 正定。在每个正紧段 $C_k$ 为正定递增矩阵，$dC_k=B_k^*dm B_k+k^2 A_k^*d\mu A_k$。由行列式微分，在连续部分有
$$
        d\log\det C_k
             =\operatorname{tr}(H_k^{-1}dm+k^2 H_k\,d\mu).
                                                                    \tag{8}
$$
对局部有界变差矩阵，连续部分的链式可由光滑函数在正定紧段上逐次取差得到，跳点另计真实函数差。由密度关系 $m'\mu'=4I$，(8) 的绝对连续密度为
$$
       \operatorname{tr}(H_k^{-1}m'+4k^2 H_k (m')^{-1})
                                  \ge4Nk .
$$
确实这是一份正定矩阵及其逆乘 $4k^2$ 的迹和。奇异部分非负。因 (7) 在任意两枚正则端点适用，且 $\det\Delta$ 不依赖半径，
$$
            d\log\det C_k-4Nk\,dr\ge0
$$
在两点间的总量至多为与 $k$ 无关的常数。这给每个正紧段上的同样上盖。

## 两份奇异部分

先对任意固定 $x>0$ 证明
$$
       \lambda_{\min}(k^2 H_k(x))\longrightarrow\infty,
                     \qquad \|H_k(x-)\|\longrightarrow0 .           \tag{9}
$$
第一式使用 $d\mu$ 无原子。任取 $0<y<x$，$y$ 可取正则点。$B_k(y)\Delta$ 有 (4) 的上盖。在 $[y,x]$ 用 $dB_k=k^2 d\mu A_k$，Cauchy 及 (3) 给
$$
    \limsup_k\frac{\|B_k(x)\Delta\|}{k^2 g_k(x)}
               \le C_x \sqrt{\operatorname{tr}\mu([y,x])}.
$$
这里 $y$ 只需在 $[x/2,x)$ 取，$C_x$ 可统一。送 $y\uparrow x$ 得左侧为零。由
$$
   (B_k(x)\Delta)^* k^2 H_k(x)(B_k(x)\Delta)
       = k^2 \Delta C_k(x)\Delta\ge c_x k^4 g_k(x)^2 I
$$
即得首式，最后的不等式只用正核稿 (5) 与 (3)，对非正则点也成立。

次式对任意向量 $v$ 用
$$
  \|A_k(x-)v\|^2
      \le2\|A_k(y)v\|^2+
          2\operatorname{tr}(m(x-)-m(y))\, v^* C_k(x-)v .
$$
这是在 $(y,x)$ 对 $\int dm B_k$ 作矩阵 Cauchy，积分的平方费用由 $dC_k$ 控制。按 (4) 在 $y$ 处的上盖和 $C_k(x-)\ge k^2\mathsf N_z(x)$，第一项除以 $v^* C_k(x-)v$ 后对 $v\ne0$ 一致趋零，两边可令 $v=\Delta v_0$。再取正则 $y\uparrow x$。因 $A_k C_k^{-1} A_k^*=H_k$ 对左极限也成立，故得 (9) 次式。

由 (8) 和 (9) 首式，$d\mu$ 的奇异部分若非零，将使前节的局部总量按 Fatou 发散。若 $dm$ 在 $x$ 有非零跳 $J_x$，则 $C_k$ 跳 $B_k(x)^*J_x B_k(x)$，$\log\det C_k$ 跳
$$
       \log\det(I+J_x^{1/2}H_k(x-)^{-1}J_x^{1/2}).
$$
由 (9) 次式亦发散，故没有正端跳。现在 $H_k$ 在开正轴连续，再用 (8) 与 Fatou 排除 $dm$ 的奇异连续部分。两种运用 Fatou 都可取正矩阵测度的迹为标量控制测度。得 (1) 全部结论。

## 重数与能量

$d\mu=U^*U\,d\nu$，$U$ 几乎处处满射。因 $\nu$ 为最大谱型，纤维非零几乎处处，故 $\operatorname{tr}d\mu$ 与 $d\nu$ 等价。由 (1)，$d\nu$ 与 $dr$ 等价，$U$ 几乎处处可逆，每份纤维为 $N$ 维。用 $f\mapsto U f$，得到 $L^2(\mu)$ 的表示。此时 $T$ 的核是 $m(\min(r,t))$，对右边按矩阵测度 $d\mu(t)$ 积分。

如[单重稿 (4)](single.md#能量的闭型)，在 $dm$ 中允许零端矩阵原子 $m(0+)$，令 $\mathcal J g(r)=\int_{[0,r]}dm(t)g(t)$。对支在正紧段的 $f$，其伴随是 $\int_{[t,\infty)}d\mu(r) f(r)$，按核等式给
$\|\mathcal J^* f\|^2=\langle f,Tf\rangle$。因此 $\mathcal J$ 有界，$T=\mathcal J\mathcal J^*$，$\mathcal J$ 单射由满秩密度和原函数右连续性得到。极分解仍给
$$
              \mathfrak q_{1+E}[\mathcal J g]
                              =\int g^*dm\,g .
$$
对正紧段内的绝对连续 $f$，这份型在该段的密度为
$f'^*(m')^{-1}f'=\frac14 f'^*\mu' f'$。对 $f$ 乘 $e^{\pm isr}$ 仍在型域，确实在正轴求导，新增项的平方型正是 $s^2\|f\|^2/4$；原点取值不变，按原函数式保留零端项即可。两号相加消去一次项，得 (2)。

**范围。** 每个固定 $N$ 的交谱都已在它自己的空间中取等。没有将普通范数中的稠密性换成不损失能量的相位收敛，亦未将 $\widetilde Z$ 识别为全空间的 $Z$。
