# 有限自旋近核的外部平移模

Lacia，t16x。沿用[零自旋核稿 (3)–(5)](../mellin/kernel.md)、02 [内部传播][cosine]、[二阶矩 (1)][moment]、07 [角平均 (2)][angle]、[局部正规 (1)–(2)][local]、08 [应力 (1)][stress]及[抛物线荷 (1)–(6)][tight]的逐实际切线输入。以下是候选结论。使用光线公式时特指全输入版，包含上述角平均稿列出的 02 有限轨道窗和两侧前件。平移的正负号不影响估计。

## 内部输入

沿题定实际切线 $X_i\to X$ 取自由超滤子。取内部质量型域的反对偶向量 $w_i$，静止自旋限在固定有限集。要求
$$
 \|(1+M)^{-1}w_i\|\le C,\qquad
 \left.w_i\right|_{\Lambda>r}=d_{i,r},\qquad
                   \lim_\omega\|d_{i,r}\|=0\quad(r>0).             \tag{1}
$$
第二式指与一切长度紧带在 $(r,\infty)$ 中、属于 $\operatorname{Dom}M$ 的测试配对时，可用同一个普通 Hilbert 向量 $d_{i,r}$。只需取正有理 $r$。下文首先假设对每个静止自旋分量分别有 (1)。特别可直接用静止自旋零的近核。最后说明有多种自旋且只知总和 (1) 时还需要什么。

举例，在核稿的直积分上取 $z_i=t_i+i\sigma_i$，$\sigma_i$ 在 $(0,1)$ 的紧子段，$\|v_i\|\le1$。若
$\|\mathsf S(z_i)v_i\|_{\mathcal N}=\eta_i\to0$，则 $w_i(x)=e^{-iz_ix}v_i$ 满足总和的 (1)，且
$$
       \|d_{i,r}\|\le (2\sigma_i)^{-1/2}\eta_i r^{-\sigma_i}.      \tag{2}
$$
用核稿 (4) 和正长度带图稠密性即可，正长度带上是 $e^{iz_i y}\mathsf S(z_i)v_i$。限制到 $\Lambda>r$ 的检验可放宽到支于 $\Lambda\ge r'>r$，因为乘远端光滑截断时质量图代价有共同上盖，且强趋恒等。具体用 02 [内部二次型 (1)–(3)][graph] 所给 $\Gamma(\chi(\Lambda/H))\le C H^{-2}$，先在 $\operatorname{Dom}M^2$ 用
$\|M Fh\|^2=\Re\langle M^2 h,F^2h\rangle+\langle h,\Gamma(F)h\rangle$，$F=1-\chi(\Lambda/H)$，再以图稠密性逼近。(2) 只用了 $\mathcal N$ 范数小，不从 $\mathcal V^*$ 范数小推出。

直积分例子的使用方式如下。质量反对偶及 $d_{i,r}$ 都逐纤维分解，关系用可数个带和图稠密测试传递，允许插任意有界中心乘法。用 $B_i(X)=\|(1+M)^{-1} w_{i,X}\|$ 归一，舍去 $B_i=0$ 的纤维，测度改为 $B_i^2d\pi$。每个固定 $r$ 的归一误差趋于测度零，因为其二次积分至多为 (2) 的平方。若一个有统一常数的估计在改权下以固定正测度违背，可在坏集选出一列单独纤维，使前 $k_i\to\infty$ 个有理门槛上的归一误差同时趋零，再抽切线极限。因此无需先假设这些误差逐点一致。若要单独控制每种自旋，须对各分量分别有相应的小量。

## 能量紧波

在光向标架中 $2ab=M^2+k^2$，$b=P\cdot n_\theta$，$a=P\cdot\bar n_\theta$，$Y=i\partial_k$。实验室时间能量为 $D=(a+b)/\sqrt2$。取 $\psi$ 为支在严格未来类时锥内的光滑紧支动量窗，令 $\xi_i=\psi(P)w_i$，即在一个固定标架取外变量常值内部波后再乘窗。可用有限和。取 $u\in\mathbb R$，$\xi_{i,\theta,u}=e^{-iua}\xi_i$。则对任意 $N$ 有
$$
 \begin{split}
 \sup_\theta\|\mathbf1_{\{|Y|>L\}} \xi_{i,\theta,u}\|
       &\le C_N (1+|u|)^{m_N} L^{-N},\\
 \sup_\theta\|\mathbf1_{\{\Lambda>L\}}\xi_{i,\theta,u}\|
       &\le C_N(1+|u|)^{m_N}
               (L^{-N}+\|d_{i,1}\|),\qquad L\ge4 .                 \tag{3}
 \end{split}
$$
右边的 $d_{i,1}$ 可用分量范数之和。全向 $b,M$ 在共同正紧带内，$k$ 有界。换标架只需乘一个有界自旋的 Wigner 相位及作动量换元，故这一族标量窗的一切 $k,M$ 导数有关于 $1+|u|$ 的多项式上盖。在严格类时紧集上这也可直接由两枚光向标准标架及静止旋转的光滑性得到，无须选全局实相角。第一式用 $k$ 导数。第二式固定 $b,k$，把质量乘子偶延拓，用余弦逆像乘 $\chi(t/(L/2))$，$\chi$ 是在零附近为一、支于 $(-1,1)$ 的光滑窗。余项在质量频率上乘 $1+M$ 后的一致上盖是第一项所列的任意幂，按 (1) 支付。所留乘子的伴随把 $\Lambda>L$ 的测试送入 $\operatorname{Dom}M$ 且支在 $\Lambda\ge L/2$，用 02 内部传播。因此可用 $d_{i,1}$，乘子普通范数由余弦逆像的一次范数控制。最后在外变量积分。对 $\Lambda>L$ 的测试也可直接用 $d_{i,L/3}$。

于是 $\xi=[\xi_i]$ 属于 07 的能量紧空间 $\mathcal L$，并且 $Q_\theta=b(Y^2+\Lambda^2)$ 满足 08 [抛物线荷 (1)][tight]，在所有方向上一致。该稿 (6) 也满足，故
$$
                      Z_{\rm vac}\xi\in\mathcal H_X .              \tag{4}
$$
即在真空中心支撑上已经是强收敛副本。这里的 $Q$ 尾在先取超极限后有任意幂，没有声称原列的未截高矩有界。

## 外代数上的估计

对 $R>4$，令 $\mathfrak E_R$ 是距零大于 $R$ 的零时面小盘代数所生成的范数闭代数，按整枚闭盘离零计算。也可用紧含 $\{|\mathbf x|>|t|+R\}$ 的小菱形。用 $\pi$ 表 07 的局部正规表示。记
$$
 L(R)=\max_{\nu=0,1,2}\,
       \sup_{C\in\mathfrak E_R,\ \|C\|\le1}
       |\langle P_\nu\xi,\pi(C)\xi\rangle-
                    \langle \xi,\pi(C) P_\nu\xi\rangle| .
$$
则任取 $0<\epsilon<1$ 都有
$$
                 \boxed{\quad
       \sum_{j\ge3}2^{2(1-\epsilon)j} L(2^j)^2<\infty .
                     \quad}                                        \tag{5}
$$
为说明增强条件，令 $s>0$。若另有
$$
 \lim_\omega\int_{0}^{2\pi}\!\!d\theta\int_{\mathbb R}
       |h(u)|\,
       \|\mu_\theta\big((|Y+x|\wedge B)^{2+s}\big)
                                    \xi_{i,\theta,u}\|^2du
                 \ \le C_s\qquad(B\ge1),                           \tag{6}
$$
其中 $h$ 是任一固定的实 Schwartz 窗、积分一、Fourier 光滑紧支，则 (5) 中 $1-\epsilon$ 可换成任一 $0<d<1+s/2$。只需存在一枚这样的 $h$。对 $s=0$ 可直接由 (3) 得 (6)，先截 $Y^2+\Lambda^2$，在截断内分层求和，尾乘 $B^2$ 后先取超极限再撤掉 $Y^2+\Lambda^2$ 截断。没有从 $\Lambda$ 高矩推出 $s>0$。

### 角平均的空间支撑

令 $g$ 为实偶 Schwartz 函数，$\widehat g$ 光滑且支在 $1<|q|<2$，$g(t)=1+O(|t|^m)$ 于零，$m>2+s$。取若干离散点附近的光滑偶化窗，解有限个偶矩方程即可。置 $r=R^\alpha$，$0<\alpha<1/2$，$g_r(t)=g(t/r)$。固定实光滑角权 $\eta$，支在短弧内。记
$$
   A_r=\int \eta(\theta)d\theta\int h(u)e^{iua}
                     H_{n_\theta,g_r}e^{-iua}du,\qquad
   b_\eta=\int\eta(\theta)b_\theta\,d\theta .
$$
由 07 [角平均 (2)][angle]，$A_r=T(F_r)$。此处需要的时空尾可直接估。Fourier 换元为
$$
      (\theta,\lambda,q)\mapsto\lambda n_\theta+q e_\theta,
                  \quad |\lambda|\le C,\quad |q|\asymp r^{-1}.
$$
分开 $q$ 正负后在各片上单射。时间分量决定 $\lambda$，空间长度再决定 $|q|$，最后由方向定 $\theta$。Jacobian 模为 $|q|/\sqrt2$。一次动量导数在这套坐标中是 $\partial_\theta,\partial_\lambda,\partial_q$ 的组合，系数及其 $k$ 次坐标导数至多 $C_k r^{1+k}$，由余子式和行列式可见。初始密度有一份 $r\widehat g(rq)$ 和一份 Jacobian 倒数。于是 $j$ 次动量导数的上盖是 $C_j r^{2+2j}$，允许乘任意固定动量多项式。因 $2\alpha<1$，分部积分后 $F_r$ 截到 $|t|+|\mathbf x|< R/2$ 的误差在每个固定 Schwartz 半范数下为任意 $R$ 负幂。可用一枚在 $R/4$ 内恒一的实光滑截断。

由 08 [应力能量界和从属][stress]，对任意共同紧能量带上的两槽，$A_r$ 可在该精度内换成一枚小菱形内的对称局域算子。外部有界元与其闭包交换，故交换子配对为零。由 07 [局部正规提升][local]，有限组外部代数的任一收缩可在原列以同范数界、同外部支撑余量提升，理由是对生成元的乘积作强星逼近并作单位球截断，用同一大盘中的提升唯一性。于是
$$
       L(R)\le C\max_\eta\lim_\omega
                \|(b_\eta-A_r)\xi_i\| + O_N(R^{-N}).               \tag{7}
$$
取三枚角权使 $b_\eta$ 张成三个平移生成元即可。误差常数对整份外部单位球一致，包括任意多相距很远的分量。

### 以位置二阶矩求和

对 $R=2^j$ 写 $r_j=2^{\alpha j}$。标量不等式为
$$
 \sum_{j\ge3} r_j^{2+s}|1-g(t/r_j)|
                         \le C_{\alpha,s}|t|^{2+s}.
$$
对 $j\le J$ 的有限和，右边可将 $|t|$ 换成 $|t|\wedge r_J$ 并调整常数。把非负函数代入共同乘法谱中的位置概率 $\mu_\theta$。点上平方和不超过和的平方，$b$ 在输入上有共同上界。对角权和法向窗用 Cauchy，得
$$
    \sum_{j=3}^J r_j^{4+2s}\lim_\omega
              \|(b_\eta-A_{r_j})\xi_i\|^2\le C .
$$
所用正是 (6) 的 $B=r_J$ 版本。送 $J\to\infty$ 再用 (7)，得 (5) 及其增强式。

### 范围

用 (5) 可使长度 $R^{1-\epsilon}$ 的平移对远代数态的误差在二幂尺度上平方可和。用于一枚远环沿接缝整体移到无穷时，需要再付长度约 $R$ 的费用，仅有 (5) 尚不足。取 $s>0$ 时的接口另述。

若只在自旋总和上有 (1)，一般不能先投到各分量，因为自旋与真长度并未证明强对易。单一轴的 (3) 仍成立。全角结论则需在旋转后的质量乘子中能对 $w_i$ 使用同一正长度估计。例如各静止自旋相同，或已得到各分量的 (1)，均已足够。这里的核稿 (2) 有关磁源的重数判断只涉及静止自旋零。

[cosine]: ../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试
[moment]: ../../20261211-ising-c4-02-entropy/review/orbit.md
[angle]: ../../20261211-ising-c4-07-radial-comparison/massless/angle.md
[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[stress]: ../../20261211-ising-c4-08-even-spectrum/operator.md
[tight]: ../../20261211-ising-c4-08-even-spectrum/screen/tight.md
[graph]: ../../20261211-ising-c4-02-entropy/review/internal.md
