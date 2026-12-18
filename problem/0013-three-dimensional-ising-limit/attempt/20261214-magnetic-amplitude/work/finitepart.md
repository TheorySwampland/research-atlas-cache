# 单磁荷与两磁点的硬球比较没有一阶常数差

采用[斜率比较 (4)–(8)][slope]、[硬球单磁荷 (2)][flux]、[外壳 (2)–(4)][shell]、[归一的迹插入 (4)–(6)](layer.md)与[单层稿](strip.md)的候选输入。用 $d(N)$ 表[切口稿](cut.md)的球外量，$\lambda(t)$ 表单层稿的光滑二点斜率，$t=\log N$。在慢支上有
$$
 \boxed{\begin{aligned}
        d(N)&=\lambda(t)+o(t^{-1-\kappa}),\\
        a(t)&=\lambda(t)-\tfrac13\lambda'(t)+o(t^{-1-\kappa}),\\
        F(N)&=\lambda(t)+\lambda'(t)+o(t^{-1-\kappa}).
 \end{aligned}}                                                       \tag{1}
$$
其中 $a(t)=4\pi N^3 A(N e_3)$ 按轴插值，$F$ 是两种方向的正切口。这里的 $o$ 相对整个慢速度，不保证在首磁系数为零时相对 $\lambda'$ 小。第一式加强了引文中 $O(t^{-1-\kappa})$ 的估计。关键是单端的硬球半径与两磁点间距相等。

## 有限部分

取 $e=e_1$。下面是绝对收敛的实积分，
$$
 \int_{\mathbb R^3}\left[
        |x|^{-3}|x-e|^{-3}
           -\mathbf1_{|x|\le1}|x|^{-3}
           -\mathbf1_{|x-e|\le1}|x-e|^{-3}\right]dx=0 .              \tag{2}
$$
在原点和 $e$ 处，分组后奇性至多为距离的负二次方。将全部 $-3$ 换为 $z-3$，$0<z<1/2$。第一项的积分是
$$
       \frac{\pi^{3/2}\Gamma(z/2)^2\Gamma(3/2-z)}
                         {\Gamma((3-z)/2)^2\Gamma(z)}
               =\frac{8\pi}{z}+O(z).
$$
等式可把两腿写成高斯参数积分，先积 $x$，再用两参数之和与比例。展开时 $\Gamma(z/2)^2/\Gamma(z)=4/z+O(z)$，另两项对数的一次导数相消。两球各减 $4\pi/z$，用分组后的可积上盖送 $z\downarrow0$ 得 (2)。若两次都扣半径 $b$ 的球，则右边为 $-8\pi\log b$。

## 真实格上的相减

以 $p=N e$ 为另一磁根，$N$ 先取正整数，$2^m\asymp N^{1-\delta}$，取[斜率稿 (5)–(8)][slope]的同一 $\delta$ 及 $u=N^{1-\eta},\ L=N^\xi$。用其带接触校正的迹 $\Theta^{[m]}$ 记
$$
        J(x)=G(N)^{-1}E[\Theta^{[m]}(x)\sigma_0\sigma_p],\qquad
        I(x)=\ell(\Theta^{[m]}(x)\sigma_0).
$$
令 $s_N=(\log N)^{-1-\kappa}$。按[两磁点总和 (6)][slope]和[单磁荷 (2)][flux]，
$$
   2(d(N)-\lambda(t))=
        \sum_{|x|\le LN}\left[J(x)-
           \sum_{b=0,p}\mathbf1_{|x-b|\le N}I(x-b)\right]
                                               +O(N^{-c}) .          \tag{3}
$$
磁斜率插值误差 $O(1/N)$ 已并入。不能将贴近磁点的各项单独除以 $s_N$。

先对 $J-I(\,\cdot-b)$ 用[斜率稿 (7)][slope]，在 $u$ 内取一、到 $2u$ 平滑降为零的该稿权 $\psi$，加权和为 $O(N^{-c})$。这一带中来自另一球的扣项至多 $C s_N(u/N)^3$。在 $u\le |x-b|\le \rho N$ 用同稿 (8)，含余权 $1-\psi$。此处 $h_k$ 由[速度 (4)](speed.md)至多为 $C s_N$，整个近端余量至多 $C s_N\rho^{c'}$。远于 $M N$ 的尾直到 $LN$，逐倍圈内用中心化的迹、两个磁点的分离壳及相对混合，各圈有 $C s_N (N/|x|)^\alpha$ 上盖，$\alpha>0$。因 $\log |x|$ 与 $\log N$ 可比，两端和远尾的所有常数都可独立于 $\rho,M$ 选取。

在固定分离紧区，取 $j$ 使 $t_j\le\log N<t_{j+1}$。按[外壳替换][shell]和[横面稿 (5)](layer.md)，$N^3\Theta^{[m]}/s_N$ 的分离插入趋向一枚维数三的初级标量 $O$。只需逐列取子列，允许 $O=0$。从光滑窗到点可先在固定半径的壳上用 (5) 的 $C s_N$ 上盖，再对磁点撤窗。迹的位置也可用平移把位移挪到两磁点，用其分离梯度。单磁 $I$ 同样传递，先取固定大倍率的远根并向自己的壳预测，再用[有号投影 (2)][rank]，由于迹端在局部投影后带 $s_N$，已除 $s_N$ 的误差仍有远根倍率的严格负幂。故在 $x/N\to y$ 时
$$
           N^3 J(x)/s_N\to c(O)|y|^{-3}|y-e|^{-3},\qquad
           N^3 I(x)/s_N\to c(O)|y|^{-3}.
$$
将 (3) 除以 $s_N$，先传固定分离区，再送 $\rho\downarrow0,\ M\to\infty$。两球边界为零体积，(2) 给第一行。$N$ 改为正实数时，宽一的球层按 $|A(x)|\le C N^{-3}$ 只付 $O(N^{-1})$，插值斜率也有同样精度。

## 另两种几何

用[切口稿 (5)](cut.md)的第一行及[逐阶展开](ray.md)，
$$
              d(e^t)=a(t)+\tfrac13(a(t+\tau)-a(t))/\tau
                                  + O(t^{-2-\kappa}) .
$$
为见此，$a(t_j)-\Delta=O(j^{-\kappa})$ 由展开和极限给出，二阶差为 $O(j^{-\kappa-2})$ 由[变化率 (2)](index.md)。在每个固定紧段作 Newton 插值，故 $a(t+v)-a(t)=v(a(t+\tau)-a(t))/\tau+O((1+v)^2t^{-2-\kappa})$，先对一档再逐档相加。代入指数积分即得。两边取一次 $\tau$ 差，配合第一行及单层稿 (4)，得到第二行；第三行用[单层稿 (6)](strip.md)即可。

特别在 $\lambda'$ 确有首项的情形，径向点、球外和切口的偏差系数依次是 $-1/3,0,1$。这三个数只来自取样几何，不能把径向点与切口直接相减后忽略这一阶。

[slope]: ../../20261212-ising-trace-ward/slope.md
[flux]: ../../20261212-ising-trace-ward/flux.md
[shell]: ../../20261212-ising-trace-ward/shell.md
[rank]: ../../20261211-tangent-uniqueness/higher/signed.md
