# 真实两色路径条件下的两端全部记录

ising-max-10，Lacia。采用[固定端双臂 (1)](arm.md)（8f41f29e）、[键镜环带 (1)](ring.md)（821e1820）、[整格响应 (1)–(3)](tail.md)（bfcecb9c）、[跨层逼近 (5)](ends.md)（a0cbe3c9）、[两方向 (1)](cross.md)（3852ad8a），t16w [键镜秩一 (1)](../../20261211-conformal-locality/thermal-seam/nearest.md)（Git blob f3f54705）、t16v [双向相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)（d499381e）及其候选输入。这次保留的是一张镜上的两种**真实 FK 路径**。不是两键镜的四颜色开边表，也不把真实 FK 键逐条认成 $(O,B,C)$ 表。

## 事件和读数

仍取 $e=(e_1,e_1+e_2)$，$z=m e_2+R e_3,\ |m|\le C_0 R$，$f=e+z$。按固定端双臂稿取 $S,T$ 及其各自的实键。事件 $\mathcal J_{e,f}$ 要求每端两站异色，两个 $S$ 站相连，两个 $T$ 站相连。两条路不指定长度。令 $h=h_e,U=U_e=-d(0)$ 如双号表稿，记
$$
       H=E[h\tau_z h],\qquad M=E[U\tau_z h],\qquad L=E[U\tau_z U].
$$
则 $H=4\Pr(\mathcal J_{e,f})\asymp_{C_0} b_R^2$，$b_R=p_R/R$。给定 $\mathcal J_{e,f}$，两起点的负颜色联合律仍是[双号表 (2)](joint.md)（9690be46），因
$U=-c_x h$，$c_x=\sigma_x\sigma_{\theta x}$。先在有限自由盒给实簇赋号，后自由耗尽。任一端图案的条件律也按此极限，见下文。

围绕每枚方格中心取最大范数半径 $r$ 的格盒，留全部类型与正半盒内全部实键，将两张图的坐标各自平移回原点。令 $\pi_z^r$ 为给定 $\mathcal J_{e,f}$ 的两份图案联合律。写 $\iota$ 为盒内沿第二坐标的反射，$\mathsf e=(1+\iota)/2,\ \mathsf o=(1-\iota)/2$，作用在图案表上。$k_R^2=E[U\tau_{Re_3}U]$。置
$$
             d_{r,R}=\frac{k_R/b_R}{k_r/b_r}.
$$
小到 $k_r$ 尚未使用的有界半径可取固定正单位。任意 $R\ge Cr$，有 $d_{r,R}\lesssim (r/R)^\eta$，由整格响应末节的固定大倍径迭代及热臂下界。

## 四份余项

存在原格一份概率律在各盒的边际 $\mu_r$ 和相容的奇有号表 $\omega_r$，均独立于 $m,R$。以 $\|\ \|_1$ 表有限表绝对值之和。则 $\mu_r$ 在 $\iota$ 下不变，$\|\omega_r\|_1\le C b_r/k_r$，某个 $\gamma>0$ 使
$$
 \boxed{\begin{aligned}
 \|(\mathsf e\otimes\mathsf e)\pi_z^r-\mu_r\otimes\mu_r\|_1
                   &\lesssim (r/R)^\gamma,\\
 \|(\mathsf o\otimes\mathsf e)\pi_z^r
                       -(M/H)\,\omega_r\otimes\mu_r\|_1
                   &\lesssim (r/R)^\gamma d_{r,R},\\
 \|(\mathsf e\otimes\mathsf o)\pi_z^r
                       +(M/H)\,\mu_r\otimes\omega_r\|_1
                   &\lesssim (r/R)^\gamma d_{r,R},\\
 \|(\mathsf o\otimes\mathsf o)\pi_z^r
                       -(L/H)\,\omega_r\otimes\omega_r\|_1
                   &\lesssim (r/R)^\gamma d_{r,R}^2 .
 \end{aligned}}                                                     \tag{1}
$$
常数可依赖 $C_0$。特别 $r=o(R)$ 的全部记录以总变差趋于两份独立的 $\mu_r$。在 $\mu$ 下，根边两端异色且各自的实簇无限，因为给定远连通后的每个固定出臂事件必然发生。奇有号表的总变差不要求在所有半径有统一界。

## 图案的共同费用

令 $w_a$ 为给定原格自旋时半盒内得到图案 $a$ 的概率，$F_a=h w_a$，不读任何簇的符号。给定类型和全部 FK 键，各簇的符号独立公平。于是
$$
           \pi_z^r(a,b)=E[F_a\,\tau_z F_b]/H .                     \tag{2}
$$
这也是任意固定的两图案取有限盒极限的证明。$\sum_a F_a=h$。每个 $F_a$ 关于第一键镜奇，翻号偶。取第二镜奇偶部正好对应 (2) 的表上投影。

以 $P_s$ 表条件到半径 $s$ 的格盒内边界。对第一张足够包住所有图案的面，例如 $s=3r+O(1)$，有
$$
                 \sum_a E|P_s F_a|\lesssim b_r .                  \tag{3}
$$
确实，逐图案用任意面上模至多一的函数检验。给定类型和实键，如果任一根簇不碰此面，翻掉这个簇的符号使 $h$ 换号，保留其余测试。故每一项只收两簇都到面的图案概率乘二。求和时每份记录只算一次。与给自旋后先取 $|F_a|$ 有别，这里得到完整的双臂因子。奇偶投影后同一上盖成立。若额外乘 $|J(a)|^j$，$j\ge0$，同一证明给该次权在局部双臂事件上的矩，不必取全表上确界。

再传至 $s'=K s$，由分离相对混合有 $\sum_a\|P_{s'} F_a\|_\infty\lesssim b_r$。两个半径均可取固定倍径范围内的指定传递面。定义
$$
       \mu_r(a)=L_{\rm b}(\mathsf e F_a),\qquad
       \omega_r(a)=\ell(\mathsf o F_a).
$$
这里 $\mathsf e,\mathsf o$ 在自旋读数上按第二镜投影；$L_{\rm b}$ 为热偶极，$L_{\rm b}(h)=1$，$\ell(U)=1$。它们给定更外边界后取值不变。热偶极对第二镜奇部为零，可将定义中的远标也关于第二镜对称化，或由该奇部 $O(k_R)$ 的条件范数及 $k_R/b_R\to0$ 得到。沿第三轴远处用 $h$ 测试后，(2) 的单端极限为 $\mu_r$，所以全表非负。两泛函对缩小图案范围均相容。

## 分别传到同一末端

从 $s'$ 到半径 $t\asymp R$，两端末盒不相交。热偶极稿 (1) 给
$$
       \sum_a\|P_t\mathsf e F_a-\mu_r(a)P_t h\|_2
                         \lesssim (r/R)^\gamma b_R .
$$
双镜余项用跨层逼近稿 (5) 从 $s'$ 开始，$k$ 和该稿条件范数 $n$ 在固定倍率上可比，得
$$
 \begin{aligned}
       \sum_a |\omega_r(a)|&\lesssim b_r/k_r,\\
       \sum_a\|P_t\mathsf o F_a-\omega_r(a)P_t U\|_2
                         &\lesssim (r/R)^\gamma b_r k_R/k_r .
 \end{aligned}
$$
取 $t$ 为合适末层，$\|P_t U\|_2\lesssim k_R$ 且 $\|P_t h\|_2\lesssim b_R$。所有不等式对有界初半径先补固定步。应用于 (2) 的两个因子，误差绝对值求和后用 Cauchy。主项是原来的 $H,M,-M,L$，交叉项的异号由中点反演。除 $H$ 即证 (1)，亦有 $|M|\lesssim k_R b_R,\ |L|\lesssim k_R^2$。两端独立用到 $d_{r,R}\to0$，不能将它提升为 (1) 最后一行主项的消失。
