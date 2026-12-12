# 在整个零模正交补上有绝对常数的 Hardy 界

记 $P_+=\mathbf1_{(0,\infty)}(h_N)$，$r^2=\sum_i\operatorname{Tr}X_i^2$。对题面的每个 $N\ge2$ 及物理形式域，有
\[
 \boxed{\qquad
    \|r^{-1}P_+ u\|\le C\,\|h_N^{1/2}P_+ u\|,\qquad C=1100 .
 \qquad} \tag{1}
\]
这里给出一个从宽的数值常数。算符是全空间原算符。可以有零模，不预设其维数；可用于连续谱及点谱。证明中只有[非平凡旋转型的 Hardy 界](hardy.md)、原超荷与[旋转反对易式](rotation.md#核心恒等式) 及以下有限维估计。正耦合改变不影响常数。此结论本身仍不排除在 $q^2$ 的能量上，波函数位于半径 $1/q$ 及更远处。

## 旋量列

只需证明旋转单态。先取 $u$ 为旋转不变列，谱支撑在某个 $[a,b]\subset(0,\infty)$。记 $B=\|h_N^{1/2}u\|$，令
\[
 V_\alpha=Q_\alpha h_N^{-1}u,\qquad
 t_{ij}=i\gamma^{ij},\qquad
 J^{\rm ph}_{ij} V=V t_{ij}/2.
\]
最后一式由超荷的旋转性给出，$V$ 视为从 $\mathbb C^{16}$ 出发的列。$\|\cdot\|_\tau$ 表示归一化列范数。$t_{ij}$ 为自伴酉矩阵。由超荷代数，
\[
 Q_\beta V_\alpha=\delta_{\alpha\beta}u+W_{\beta\alpha},\qquad
 W_{\beta\alpha}=-W_{\alpha\beta},\qquad
 \|r^{-1}W_{\beta\alpha}\|\le4B . \tag{2}
\]
事实上 $W$ 属于旋量外平方的像，无旋转单态。若有不变反对称双线性型，则相对实正交旋量度量给出与所有 $\gamma^{ij}$ 对易的反对称矩阵，而偶 Clifford 代数为全矩阵代数。$\beta\ne\alpha$ 时 $W_{\beta\alpha}$ 是两个归一化超荷依次作用于 $u$，故其能量半范数为 $B$。这就可用[非平凡型界 (1)](hardy.md#全部非平凡旋转型上的统一-hardy-不等式)。

令 $f=(r^2+\ell^2)^{-1/2}$，$\ell>0$，$w=f^4$，$M=\|f^2 V\|_\tau$。平面 $P=(i,j)$，$i<j$，记
\[
 a_{P,l}=\begin{cases}1& l=i,j,\\-2/7& l\ne i,j,\end{cases}
 \qquad B_{P,\beta}=\sum_\delta\gamma^{ij}_{\beta\delta} C_\delta(a_P x).
\]
其中 $C_\delta$ 是[超荷动量符号](rotation.md#核心恒等式)。用 $w V t_P$ 与 $J^{\rm ph}_{P} V$ 配对，取实部、列迹，对 36 平面求和。左边为 $18 M^2$。在右边用 $J_P^{\rm ph}=\operatorname{av}_\beta\{Q_\beta,B_{P,\beta}\}$，有两类项。

* 两个未打在 $w$ 上的超荷项合为
\[
 2\operatorname{Re}\sum_P\operatorname{av}_\beta
       \langle w B_{P,\beta} V t_P,Q_\beta V\rangle_\tau .
\]
(2) 的对角项**严格消去**。对每个 $P$，
\[
 \sum_\beta B_{P,\beta} V t_P e_\beta
 =-i\sum_\delta C_\delta(a_P x)V e_\delta .
\]
使用了 $(\gamma^{ij})^2=-I$。再按 $P$ 相加，每个坐标的系数都是 $8-28\cdot2/7=0$。剩余的 $W$ 项至多为 $144\sqrt2\,B M$，由 $\|B_{P,\beta}(x)\|\le r/\sqrt2$、$fr\le1$ 和 (2) 即得。
* 权导数项使用 $[Q_\beta,w]=4i f^6 C_\beta(x)$。对单位九元组 $n=x/r$ 设
\[
 D_P(n)=2i\operatorname{av}_\beta C_\beta(n)B_{P,\beta}(n),\qquad
 \mathcal T_P U=U t_P,\qquad
 \Sigma(n)=\sum_{P} D_P(n)\mathcal T_P .
\]
该项的绝对值至多为 $2\sup_n\|\Sigma(n)\| M^2$，因为 $r^2 f^6\le w$。下面证明
\[
 \boxed{\quad\|\Sigma(n)\|\le 9\sqrt{43}/7<9.\quad} \tag{3}
\]

上述分部积分可先给 $w$ 乘径向紧截断。$V$ 在所有超荷图域内并且是旋转有限型，局部椭圆性或紧支撑图核逼近足以使用反对易式。外截断导数与 $B_{P,\beta}$ 相乘有界，支撑逃逸，误差随列尾消失。所有估计均先固定 $\ell$。

## 点态 Clifford 计算

### 对角标架及颜色矩阵

$\Sigma$ 在同时旋转 $n$、费米旋量及列指标时酉等价。为核对两指标的协变性，在 $B_{P,\beta}$ 里把 $a_P n$ 分成 $-2n/7$ 与 $9/7$ 倍的 $i,j$ 两分量。前者只出现 $\gamma^{ij}$ 的二形式作用，后者用 $\gamma^i\gamma^{ij}=\gamma^j,\ \gamma^j\gamma^{ij}=-\gamma^i$ 恰为反对称二形式。$t_{ij}$ 也按相同二形式变换。因此可以把 $n$ 的九维 Gram 矩阵旋到对角形。写 $n_l=c_l e'_l$，$c_l\ge0,\sum c_l^2=1$，$e'_l$ 为正交实颜色方向。若可用颜色数不足九，只给零分量添辅助 Clifford 方向，所有原算符等距表示为若干份，不改变范数。

设 $\chi_{l,\alpha}=\sqrt2\,\theta^{e'_l}(\gamma^l e_\alpha)$，则 $\{\chi_{l,\alpha},\chi_{m,\beta}\}=2\delta_{lm}\delta_{\alpha\beta}$。记 $c=(c_l)$，$p_i=c_i e_i$ 为九维实向量，$g_i=c_i^2$。置
\[
 H_i=\operatorname{sym}\big(c(p_i-c/9)^t\big),\qquad
 a=9/7,\qquad S_{ij}=a(H_i+H_j),
\]
其中 $\operatorname{sym}(Y)=(Y+Y^t)/2$。局部记号 $S_{ij}$ 在本节仅指实对称颜色矩阵。对实对称矩阵 $S$，写
\[
 D_{ij}(S)=\frac i{16}\chi^t (S\otimes\gamma^{ij})\chi .
\]
由定义 $D_P(n)=D_{ij}(S_{ij})$。确实 $S_{ij}=\operatorname{sym}(c b_{ij}^t)$，$b_{ij,l}=a_{P,l} c_l$，反对称颜色部分因 CAR 和 $\operatorname{tr}\gamma^{ij}=0$ 消失。对秩一正交投影 $P'$，$D_{ij}(P')$ 等于[标准 256 维旋转生成元](rotation.md#算符与空间) 的一半，允许任意重数。由对称矩阵谱分解和单平面界，
\[
 \|D_{ij}(S)\|\le\|S\|_1,\qquad
 \sum_{i<j}D_{ij}(S_{ij})^2
    \le \sum_{i<j}|b_{ij}|^2 I=\tfrac{72}{7}I . \tag{4}
\]
$\|\cdot\|_1$ 为核范数，$\|\operatorname{sym}(c b^t)\|_1\le |b|$。

### 八个共轴平面的平方

给定实对称 $H$，令
\[
 L_i(H)=\sum_{j\ne i} D_{ij}(H)\mathcal T_{ij},\qquad
 \Sigma=\tfrac97\sum_i L_i(H_i).
\]
两指标同时反序保持每项不变。对秩一正交投影 $P'$，互异的 $i,j,k$ 有
\[
 [D_{ij}(P'),D_{ik}(P')]=-\tfrac i2 D_{jk}(P'),\qquad
 \mathcal T_{ij}\mathcal T_{ik}=+i\mathcal T_{jk}. \tag{5}
\]
前者由 Clifford 关系或 $D_{ij}(P')$ 为半个旋转生成元给出，后者的正号来自**右乘逆序**。置 $R_{ij}=2D_{ij}(P')$，用[平方和 $\sum R_{jk}^2=18$](rotation.md#算符与空间) 得
\[
 \begin{aligned}
 L_i(P')^2
 &=\tfrac14\sum_{j\ne i}R_{ij}^2+
   \tfrac14\sum_{j<k,\ j,k\ne i}R_{jk}\mathcal T_{jk}\\
 &=\tfrac14\left(25 I-
      \sum_{j<k,\ j,k\ne i}(R_{jk}-\mathcal T_{jk}/2)^2\right)
 \le \tfrac{25}4 I .
 \end{aligned} \tag{6}
\]
常数 25 来自 18 加其余八个轴上的 $28/4$。这里不需要指定耦合后属于哪一个旋转型。

若秩一投影 $P',P''$ 互相正交，则不同投影的左作用是不同颜色上的偶次项，彼此对易。同一共轴指标下，右作用 $\mathcal T_{ij},\mathcal T_{ik}$ 在 $j\ne k$ 时反对易。所以
\[
 \left\|\{L_i(P'),L_i(P'')\}\right\|
 =\left\|2\sum_{j\ne i}D_{ij}(P')D_{ij}(P'')\right\|
 \le 9
\]
由列 Cauchy 不等式及两个 $\sum_{j\ne i}D_{ij}(P')^2\le18I/4$ 得到。按 $H$ 的实谱分解展开平方，设其特征值为 $\lambda_l$，有
\[
 \|L_i(H)\|^2\le \tfrac{25}{4}\sum_l\lambda_l^2+
              9\sum_{l<m}|\lambda_l\lambda_m|
       =\tfrac92\|H\|_1^2+\tfrac74\operatorname{tr}H^2. \tag{7}
\]

### 余量

对 $\operatorname{sym}(c z^t)$，$|c|=1$，至多两个非零本征值，由 $(c\cdot z\pm |z|)/2$ 给出。故
\[
 \|H_i\|_1^2=7g_i/9+1/81,\qquad
 \operatorname{tr}H_i^2=\tfrac12(g_i^2+5g_i/9+2/81).
\]
于是 (7) 的平方根为
\[
 F(g_i)=\sqrt{\tfrac78g_i^2+\tfrac{287}{72}g_i+\tfrac{25}{324}} .
\]
该函数在非负轴上为凹函数，因为 $4(7/8)(25/324)<(287/72)^2$。$\sum g_i=1$，从而
\[
 \|\Sigma\|\le\tfrac97\sum_i F(g_i)
 \le \tfrac97\cdot9F(1/9)=9\sqrt{43}/7.
\]
这完成 (3)。这一短证来自本次旋转型复核，代替了较早的算符上界 $9\sqrt{195/196}$。

## 回到单态

由先前的两类项，
\[
 18(1-\sqrt{43}/7)M^2\le144\sqrt2\, B M .
\]
因 $1-\sqrt{43}/7>1/16$，得 $M\le 128\sqrt2\,B$。固定 $\alpha$，则 $\|f^2 V_\alpha\|\le4M$。任选 $\beta\ne\alpha$，$f V_\alpha$ 是物理形式域向量，所有实单位超荷作用的范数相同，所以
\[
 \begin{aligned}
 \|f u\|&\le \|Q_\alpha(f V_\alpha)\|+2\sqrt2 M\\
        &=\|Q_\beta(f V_\alpha)\|+2\sqrt2 M\\
        &\le4B+4\sqrt2 M .
 \end{aligned}
\]
先送 $\ell\downarrow0$，再在旋转单态的正谱上作双端谱截断逼近，得 (1)。与非平凡型相加时两边按旋转正交。作为直接推论，在任意秩有
\[
 \|\mathbf1_{\{r\le R\}}\mathbf1_{(0,q^2]}(h_N)\|\le C Rq .
\]
和[近零波长逃逸](escape.md) 的差别在于这里任意 $q,R>0$ 都适用，谱带可以下达零的右侧，但只能控制相对于波长较小的球。

## 超过一次的逆矩

同一证明还给出
\[
 \boxed{\quad
 \|r^{-s}P_+ u\|\le C\,\|h_N^{s/2}P_+u\|,\qquad 0\le s\le9/8 ,
 \quad} \tag{8}
\]
其中 $C$ 可用绝对常数。先对谱支撑在正的紧区间内的 $u$ 证明。$s\le1$ 时，对 $f^z h_N^{-z/2}$ 在该谱区间输入上作三线插值。虚轴的界为一，实部一的界由 (1) 给出，因为虚次幂在两侧均酉，$f\le1/r$。$\ell\downarrow0$ 给 $\|r^{-s}P_+u\|\le1100^s\|h_N^{s/2}P_+u\|$。

对 $1<s\le9/8$，先取非平凡旋转型的列 $U$。$f^{s-1} U$ 仍属非平凡型。由[常数 4 的界](hardy.md) 及 $|\nabla f|\le f^2$，
\[
 \|f^s U\|
  \le4\|f^{s-1}Q_\alpha U\|+2\sqrt2(s-1)\|f^s U\| .
\]
第二项可吸收，第一项用前一段，因 $Q_\alpha$ 保持正谱且其绝对值为 $h_N^{1/2}$。因此
$\|f^s U\|\le 8\cdot1100^{s-1}\|h_N^{s/2}U\|$。

最后对旋转单态 $u$ 重做上文，取 $w=f^{2s+2},\,M=\|f^{s+1}V\|_\tau$。对角项仍为零，非导数项同样用 $f^s W_{\beta\alpha}$ 的界，因为 $w r\le f^{2s+1}$。前一段给出其范数至多 $8\cdot1100^{s-1}\|h_N^{s/2}u\|$。导数项至多 $(s+1)\|\Sigma\|M^2$。仍有严格余量
\[
 18-(s+1)9\sqrt{43}/7
 \ge 18\left(1-\frac{17\sqrt{43}}{112}\right)>0 ,
\]
因 $17^2\cdot43=12427<12544=112^2$。所以 $M\le C\|h_N^{s/2}u\|$。将最后一对超荷作用到 $f^s V_\alpha$，交换子界为 $s f^{s+1}/\sqrt2$，得到 (8)。谱截断及 $\ell$ 的极限用非负乘子的下半连续性处理。

特别地，任意 $q>0$ 和 $\rho>0$ 有
\[
 \|\mathbf1_{\{r\le\rho\}}\mathbf1_{(0,q^2]}(h_N)\|
        \le C(q\rho)^{9/8},\qquad
 \|\mathbf1_{\{r\le\rho\}}r^{-1}\mathbf1_{(0,q^2]}(h_N)\|
        \le C q(q\rho)^{1/8}.
\]
这里没有去掉任何正谱成分。对零能量本身没有这两个界。

## 秩二颜色矩阵的进一步加强

还可用 (6) 中的未丢弃项，得到
\[
 \boxed{\quad \|\Sigma\|\le54/7,\qquad
     \|r^{-s} P_+ u\|\le C_s \|h_N^{s/2} P_+ u\|,\quad
     0\le s<4/3 .\quad} \tag{9}
\]
$C_s$ 与 $N$ 无关，$s=1$ 时可取 64。下面给出复核过程中的这一改进。

对秩一正交投影 $P'$ 和固定 $i$ 写
\[
 A_{P'}=\sum_{j<k,\ j,k\ne i}R_{jk}(P')^2,\qquad
 B_{P'}=\sum_{j<k,\ j,k\ne i}(R_{jk}(P')-\mathcal T_{jk}/2)^2,
 \qquad R_{jk}(P')=2D_{jk}(P').
\]
这是 $\operatorname{Spin}(8)$ 的左作用和对角作用的 Casimir。$A_{P'}+B_{P'}\ge7I$。确实，左作用的非平凡型上 $A_{P'}\ge7I$。半整数型的 28 个平面各有平方至少 $1/4$。整数非平凡型取一平面非零整数权 $m$，与该平面共轴的六对平面由旋转交换子和正平方给总期望至少 $6|m|$，另有 $m^2$。左平凡型上 $B_{P'}=7I$，且 $A_{P'}$ 与 $B_{P'}$ 对易。

每个 $H_i$ 至多秩二。写 $H_i=\lambda P'+\mu P''$，两个投影正交，允许零系数。由 (6) 及 (7) 前的精确反对易式，
\[
 \begin{aligned}
 4 L_i(H_i)^2
 ={}&\lambda^2(25I-B_{P'})+\mu^2(25I-B_{P''})\\
 &+2\lambda\mu\sum_{j\ne i} R_{ij}(P') R_{ij}(P'')\\
 \le{}&\lambda^2(43I-A_{P'}-B_{P'})
       +\mu^2(43I-A_{P''}-B_{P''})
 \le 36\operatorname{tr}(H_i^2) I .
 \end{aligned}
\]
最后用 $\sum_i\sqrt{\operatorname{tr}(H_i^2)}\le 2$，因为 $\sqrt{(g^2+5g/9+2/81)/2}$ 是凹函数，得第一条。式 (8) 的证明原样成立，非平凡型要求 $2\sqrt2(s-1)<1$，旋量列要求 $18>(s+1)54/7$。两者都在 $1<s<4/3$ 成立。

$s=1$ 时，非导数项可按平面、列及超荷指标一起作 Cauchy 估计。按 (2)，每个 $\beta$ 有 $\|f W_\beta\|_\tau^2\le15B^2$。另一方面 $\sum_P\operatorname{av}_\beta B_{P,\beta}^2=(36/7)r^2 I$，右乘 $t_P$ 保持列范数。故两项之和至多 $72\sqrt{15/7}\,B M$，从而 $M\le28\sqrt{15/7}\,B$。在收尾时用
$\|fu\|\le4B+\sqrt2\|f^2 V_\alpha\|$
对 $\alpha$ 取均方根，常数 $4+28\sqrt{30/7}<64$ 足够。在 (8) 和 (9) 的一般 $s$ 情形只需常数有限。

## 旋量型的二次逆矩

令 $P_{\rm sp}$ 为旋转群十六维旋量等型投影。有绝对常数 $C$ 使
\[
 \|r^{-2}P_{\rm sp}v\|\le C\|h_N P_{\rm sp}v\|,\qquad v\in D(h_N).
 \tag{10}
\]
可直接对任意满足 $J^{\rm ph}_{ij}V=Vt_{ij}/2$ 的旋量列重做证明。此时 $Q_\beta V_\alpha$ 的旋转单态投影为 $\delta_{\beta\alpha}u_0$，因为旋量的旋转不变双线性型空间是一维。对角相消仍然成立。其余项分别用[非平凡型估计](hardy.md) 控制为至多 $4\|h_N V_\alpha\|$ 的一次逆矩范数。因此 (3) 及同一配对给出 $\|f^2V\|_\tau\le C\|h_N V\|_\tau$。按不可约副本及重数展开，取极限即得 (10)。此处没有把任意物理列的二次逆矩当成已知。
