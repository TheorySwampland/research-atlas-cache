# 在整个零模正交补上有绝对常数的 Hardy 界

记 $P_+=\mathbf1_{(0,\infty)}(h_N)$，$r^2=\sum_i\operatorname{Tr}X_i^2$。对题面的每个 $N\ge2$ 及物理形式域，有
\[
 \boxed{\qquad
    \|r^{-1}P_+ u\|\le C\,\|h_N^{1/2}P_+ u\|,\qquad C=10^5 .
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
 \boxed{\quad\|\Sigma(n)\|\le 9\sqrt{195/196}<9.\quad} \tag{3}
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

令 $L_i=\sum_{j\ne i}D_{ij}(S_{ij})\mathcal T_{ij}$，两指标同时反序保持每项不变。于是 $\Sigma=\sum_i L_i/2$。对互异的 $i,j,k$ 有
\[
 \begin{aligned}
 [D_{ij}(S),D_{ik}(T)]&=-\tfrac i4 D_{jk}(ST+TS),\\
 \mathcal T_{ij}\mathcal T_{ik}&=+i\mathcal T_{jk}.
 \end{aligned} \tag{5}
\]
第一式用实反对称矩阵 $M,N$ 的 $[\chi^t M\chi,\chi^t N\chi]=4\chi^t[M,N]\chi$，以及 $\gamma^{ij}\gamma^{ik}=-\gamma^{jk}$。第二式的正号来自**右乘逆序**。所以
\[
 \begin{aligned}
 \Sigma^2&\le\tfrac94\sum_i L_i^2,\\
 \sum_i L_i^2&=2\sum_{i<j}D_{ij}(S_{ij})^2+
     \tfrac14\sum_{j<k}D_{jk}(W_{jk})\mathcal T_{jk},\\
 W_{jk}&=\sum_{i\ne j,k}\{S_{ij},S_{ik}\}\\
 &=a^2\left(2\sum_i H_i^2-4H_j^2-4H_k^2+5\{H_j,H_k\}\right).
 \tag{6}
 \end{aligned}
\]
最后一行只用到了 $\sum H_i=0$ 和剩下七个 $i$。

### 固定颜色二次型的改进

给定秩一投影 $P'$，把所有平面系数均换成同一个 $P'$，记为 $L_i(P')$ 和 $\Sigma(P')$。有
\[
 \Sigma(P')-L_i(P')\le9I,\qquad
 L_i(P')^2\le9I,\qquad
 2\Sigma(P')-4L_i(P')\le24I . \tag{7}
\]
为见第一式，置 $R_{jk}=2D_{jk}(P')$，则左边是去掉 $i$ 轴的 $\operatorname{Spin}(8)$ 上左右旋转的点积
$\sum_{j<k,\ j,k\ne i}R_{jk}\mathcal T_{jk}/2$。左边的 Casimir $C_L$ 至多为 18，因全部九维旋转的平方和恰为 18。右边生成元 $t_{jk}/2$ 的平方和为 7。对角作用为 $R_{jk}-\mathcal T_{jk}/2$，其 Casimir $C_{\rm diag}$ 满足
\[
 2(\Sigma(P')-L_i(P'))=C_L+7I-C_{\rm diag}.
\]
非平凡 $\operatorname{Spin}(8)$ 型的 Casimir 至少为 7。半整数权时每一平面平方至少 $1/4$，共 28 个平面。整数权时取一平面非零权 $m$，其平方及与其共享一个指标的其余六对平面平方和的期望至少 $m^2+6|m|$，由旋转交换子和正平方得到。平凡型上 $C_L=7$，因为每个左生成元等于右生成元作用，且左右可交换。$C_L$ 保持这两部分，故得上界 9。按 (5)，
\[
 L_i(P')^2=\sum_{j\ne i}D_{ij}(P')^2+
          \tfrac12(\Sigma(P')-L_i(P'))\le 18/4+9/2=9 .
\]
第三式由 $2(\Sigma(P')-L_i(P'))-2L_i(P')$ 立得。它对任意半正定 $S$ 也成立，右侧改为 $24\operatorname{tr}S$，用线性性即可。

### 余量

令 $S_0=\sum_i\operatorname{tr}H_i^2$。直接算得
\[
 \operatorname{tr}H_i^2=\tfrac12(g_i^2+5g_i/9+2/81),
 \qquad S_0=\tfrac12(7/9+\sum g_i^2)\le8/9,
 \qquad \sum_i\sqrt{\operatorname{tr}H_i^2}\le2 .
\]
最后一式因为平方根函数 $x\mapsto\sqrt{x^2+5x/9+2/81}$ 在 $x\ge0$ 为凹函数（$8/81-25/81<0$），最大和在 $g_i=1/9$ 取得。于是
$\sum_{j<k}\|\{H_j,H_k\}\|_1\le 4-S_0$。按 (6) 的前三项用 (7)，最后一项用 (4)，得
\[
 \sum_{j<k}D_{jk}(W_{jk})\mathcal T_{jk}
 \le a^2\big(24 S_0+5(4-S_0)\big)I
 \le \tfrac{2988}{49}I .
\]
因而
\[
 \|\Sigma\|^2\le
 \tfrac94\left(\tfrac{144}{7}+\tfrac{2988}{196}\right)
   =81\cdot\tfrac{195}{196}.
\]
这完成 (3)。这里用的是算符上界，不用 $W_{jk}$ 的正性。

## 回到单态

由先前的两类项，
\[
 18(1-\sqrt{195/196})M^2\le144\sqrt2\, B M .
\]
因 $1-\sqrt{195/196}>1/392$，得 $M\le 3136\sqrt2\,B$。固定 $\alpha$，则 $\|f^2 V_\alpha\|\le4M$。任选 $\beta\ne\alpha$，$f V_\alpha$ 是物理形式域向量，所有实单位超荷作用的范数相同，所以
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
