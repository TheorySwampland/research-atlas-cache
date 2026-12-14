# 磁响应补偿以后，单个热点在整个三维空间有统一的严格负下界

## 1　任意点数及尺度的结论

固定题定模型任一实际临界切线，用[矩阵场序第 4 节](matrixghs.md)的单热核和[热荷稿](thermalmetric.md)的归一化。写
$$
 \begin{split}
     G(r)&=\langle X(0)X(r e_1)\rangle,\qquad
     p(r)=\langle\epsilon(0)\epsilon(r e_1)\rangle^{1/2},\\
     A(r)&=\Lambda(X(0)X(r e_1))\asymp G(r)/p(r),\\
     L_x(y,z)&=\langle\epsilon(x)X(y)X(z)\rangle,\qquad
                          L_x(y,y)=0\qquad(y,z\ne x).
 \end{split}
$$
对角零是热导数的连续延拓，不给未插热的磁点规定自方差。采用所引两稿、[内部热标](fyinner.md)、[外部热标](fyheat.md)、[全阶原格差分 (1)][diff]及各自的候选输入。以下为纸面候选。

取任意 $n\ge2$ 和不同的磁站 $y_1,\ldots,y_n\ne x$，记
$$
    r_i=|x-y_i|,\quad R=\max r_i,\quad s=\min\big(\min_i r_i,\min_{i\ne j}|y_i-y_j|\big),\qquad
    q_i=G(r_i).
$$
若补偿掉热点处的磁响应 $\sum_i c_iq_i=0$，则对任意实系数有
$$
 \boxed{\qquad
    -\sum_{i,j}c_i c_j L_x(y_i,y_j)
      \ \ge\ c\sum_i |c_i|^2 p(r_i)^2 A(s r_i/R)
      \ \ge\ c' p(R)^2 A(s)\sum_i |c_i|^2 .
      \qquad}                                                      \tag{1}
$$
常数不看点数、排列、尺度或实际切线。这里 $s$ 是磁点和热点在内的最小距离，$s/R$ 无需下盖。特别，单热矩阵恰有一个正特征值，另 $n-1$ 个严格为负且模至少 $c'p(R)^2 A(s)$，由极值原理及对角为零即得。消去条件只用真空磁二点。

送热点至无穷远得到三维热荷的新结论
$$
  \boxed{\qquad -\sum_{i,j} c_i c_j A(|y_i-y_j|)
            \ge c A(s)\sum_i |c_i|^2 \qquad (\sum c_i=0).\qquad}   \tag{2}
$$
[热荷稿 (2)](thermalmetric.md)用法向积分给出平面和直线的结果。这里没有法向维度可用，也不要求三维 Fourier 密度没有零点。

## 2　同一估计的两个方向

令 $d=|y-z|$，$r=|y-x|$，$t=|z-x|$。下文所用的关键界为
$$
 \begin{split}
 L_x(y,z)&\asymp p(r)p(t) A(d),\\
 |\partial_y^k\partial_z^l L_x(y,z)|
   &\le C_{k,l} p(r)p(t) A(d)
                       \min(r,d)^{-k}\min(t,d)^{-l}.               \tag{3}
 \end{split}
$$
导数代表任意相应阶数的方向。第一式用两磁腿的逐键结论。当 $r,t\gg d$，它就是[外部热标 (1)](fyheat.md)。否则例如 $r\le t\asymp d$ 时，[内部热标 (1)](fyinner.md)给 $p(r)G(d)$，仍为所写形式。各处先固定实际位置再取格极限。所用常数是原格全位置一致的，传到切线后亦然。

导数界同样可直接由预测取得。在 $r,t\gg d$ 时，把含差分的两枚磁点分别投到小常数倍 $d$ 的壁，按[原格差分 (1)][diff]在原有磁费用上各多付相应逆长度幂。乘积去常数作为偶读数传到 $r$ 级壁，代价 $C p(r)/p(d)$，中心化热键另付 $C p(r)$。$r\ll t\asymp d$ 时，在 $r$ 级互离小壁预测磁热两点，再将奇乘积向 $t$ 级传递，付 $C\sqrt{G(t)/G(r)}$，远磁点独立预测。三距可比时各自预测即可。这里用连续符号表达各份格费用，先在原格做整阶差分并乘格距相应负幂，分离紧集上的极限用再高一阶界或分布差商识别。同理 $G(|x-y|)$ 的倒数在 $y$ 处作 $k$ 阶微分支付 $C_k r^{-k}$ 的相对费用。

由[热荷稿 (4)](thermalmetric.md)，存在 $0<\gamma\le\rho<1$，使 $A(v)/A(u)$ 在 $v\ge u$ 时介于 $c(v/u)^\gamma$ 与 $C(v/u)^\rho$。后面既用到对角的严格退化，也用到上指数**严格小于一**。

## 3　各放一个高阶消矩的磁试验

记 $\mathcal B(\nu,\eta)=-\iint L_x(y,z)d\nu(y)d\eta(z)$。在有限实点测度中限于 $\int G(|x-y|)d\nu(y)=0$。由[矩阵场序 (8)](matrixghs.md)及其对角逼近，$\mathcal B$ 是半正定双线性型。

取固定整数 $N>3+\rho$，固定单位方向 $v$。有大数 $M$ 和支于 $0,1,M,2M,\ldots,NM$ 的实点测度
$$
    \eta=\delta_1-\delta_0+\sum_{k=1}^N b_k\delta_{kM},\qquad
    \int t^j d\eta(t)=0\ (0\le j<N),\qquad |b_k|\le C_N/M .
$$
确实将第 $j$ 个矩方程除以 $M^j$ 后，解一个固定 Vandermonde 系统。令 $\lambda>0$ 足够小，$t_i=\lambda s r_i/R$，取
$$
       \nu_i=\int\frac{q_i}{G(|x-y_i-t_i t v|)}
                           \delta_{y_i+t_i t v}\,d\eta(t),\qquad
       w_i=p(r_i)\sqrt{A(t_i)} .
$$
各 $\nu_i$ 自动满足磁补偿。先定 $M$，再使 $NM t_i\le\min(s,r_i)/10$，因 $s\le2R$ 可行。对角测试有
$$
       |\mathcal B(\nu_i,\delta_{y_i})|\ge c w_i^2,\qquad
                    0\le\mathcal B(\nu_i,\nu_i)\le C_M w_i^2 .     \tag{4}
$$
确实第一个近点 $t=1$ 由 (3) 给足额 $c w_i^2$，$t=0$ 精确为零。其余点总和至多 $C_N M^{\rho-1}w_i^2$，选 $M$ 大吸收。第二式直接展开。这里 $\mathcal B$ 对不满足补偿的单点只是按公式算数，未对它单独用半正定性。

## 4　所有非对角项的费用

令 $d=|y_i-y_j|$，$i\ne j$。由消矩、Taylor 余项和 (3)，
$$
 \frac{|\mathcal B(\nu_i,\delta_{y_j})|
               +|\mathcal B(\nu_i,\nu_j)|}{w_i w_j}
    \le C_M\frac{A(d)}{\sqrt{A(t_i)A(t_j)}}
                      \left(\frac{t_i}{\min(r_i,d)}\right)^N .     \tag{5}
$$
对 $\nu_j$ 只需其总变差界。取尺度 $t_i$ 随到热点距离缩短，是为了即使 $r_i\ll d$ 仍有足够的衰减。

当 $r_i,r_j$ 在两倍以内，若 $d\le r_i$，右侧至多 $C_M(\lambda s/d)^{N-\rho}$。若 $d>r_i$，用 $d\le3r_i$ 得同一上盖。当两径相差超过两倍时，$d\asymp\max(r_i,r_j)$。此时 (5) 的最后因子至多 $C_N(\lambda s/R)^N$，但 $t_j$ 可能极小。用 $r_i,r_j\ge s$ 得
$$
       A(d)/\sqrt{A(t_i)A(t_j)}
                      \le C\lambda^{-\rho}(R/s)^{2\rho}.
$$
将 $N$ 取为 $8$。相近两径的贡献按 $s$ 分离的三维体积计数求和；相隔两径最多有 $C(R/s)^3$ 个点。于是两份非对角矩阵在这些指标上，无论行和列和都至多 $C_M\lambda^{N-\rho}$。

## 5　合成及无穷远

取定 $\lambda$ 小，使第一份非对角矩阵的二次空间算子范数至多 (4) 对角下盖的一半。于是
$$
   C_{ij}=\frac{\mathcal B(\nu_i,\delta_{y_j})}{w_iw_j},\qquad
   D_{ij}=\frac{\mathcal B(\nu_i,\nu_j)}{w_iw_j}
$$
分别满足 $\|C u\|_2\ge c\|u\|_2$ 及 $0\preceq D\preceq C_0 I$。对 $\mu=\sum c_i\delta_{y_i}$，半正定空间的 Cauchy 不等式给
$$
   c^2\sum_i |c_i w_i|^2
       \le\sum_i|\mathcal B(\nu_i,\mu)/w_i|^2
       \le C_0\mathcal B(\mu,\mu),
$$
末步可先与任意单位向量配对，再用 $D$ 的上盖。吸收固定 $\lambda$ 的费用。$p(r_i)/p(R)\gtrsim(R/r_i)^{d_-}$，而 $A(s r_i/R)/A(s)\gtrsim(r_i/R)^\rho$，$2d_->\rho$，得 (1)。

固定任意有限组 $y_i$，取 $x$ 趋于无穷，$q_i/q_1\to1$ 由磁二点导数界。对零和系数只需在第一枚调整 $o(1)$ 使磁补偿精确。由[热荷稿第 2 节](thermalmetric.md)的远热二点比，$L_x(y_i,y_j)/p(R)^2\to A(|y_i-y_j|)$。此时 $s$ 终为最小磁距。故 (2) 成立。

## 6　原格中的精度和一个谱后果

原格临界模型也有 (1) 的直接版本。$x$ 取热键的一个端点，$q_i=G_{xy_i}$，$L_x(y,z)$ 换作该键的 $D_e G_{yz}$，$A(r)$ 换作 $g_r^2/p_r$。只需额外要求 $s^2/R\ge C_*$，使所有试验尺度至少为两格。半正定性用[矩阵场序 (3)](matrixghs.md)，消去 $\sum c_i G_{xy_i}$ 后，键导数的两份交叉项为零。$t_i$ 改取整数部，$v$ 取格轴，$\eta$ 的各位置取整数。消矩后用同阶前向差分控制余项，具体把第 $k$ 格的值按初点的低阶差分和 $\binom{k}{j}$ 展开，余项至多 $C_N k^N$ 乘区间内最高阶差分上盖。乘积和倒数用离散乘积公式，余下计数不变。这个额外条件只为原格的整点试验所需，连续结论没有它。

另取连续的三维 $A$。用[热荷稿第 3 节](thermalmetric.md)的约定
$A(y)=\int(1-\cos(k\cdot y))w(k)\,d^3k$。则每个 $s>0$，每个非零 $\theta\in[-\pi,\pi]^3$ 都有
$$
               s^{-3}\sum_{m\in\mathbb Z^3}
                    w((\theta+2\pi m)/s)\gtrsim A(s).
$$
在 $s\mathbb Z^3$ 用有限零和系数，(2) 和 Plancherel 先给此周期密度对原点消失的三角多项式的二次下盖。乘上 $e^{i\theta_j}-1$ 可除去原点的不可积性，因为 $w(k)\lesssim |k|^{-3} A(1/|k|)$；在所得有限测度上用一致三角逼近，恢复 $\theta_j\ne0$ 处的下盖。级数在离零紧集一致收敛且连续，同用 $A$ 的两侧幂。这仍允许单列 Fourier 权在孤立半径为零。

这项严格性直接用于带号磁阵的单热响应。它没有给出两个彼此分离的热点作差后的矩阵序，也没有为临界伸缩导数指定一个热点。

[diff]: ../../20261213-single-source-dynamics/work/difference.md
