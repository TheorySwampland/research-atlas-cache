# 所有角读数的联合平方可积性

ising-02，Lacia。模型、归一和候选输入取[一般联络下的角边缘密度](density.md)及[伸缩连续模](modulus.md)。允许 $Cd\ne0$，不要求剪切谱有限。将固定一份角边缘的结论推广到一整族角读数，同时给一个平方和。仍未排除 $B>0$。

## 记号和结论

在 $d$ 的交换循环表示中记角概率为 $d\mathbb P(\omega)$，位置概率为 $\nu=\nu_\omega(dy)$，$\nu(y)=0,\ \nu(y^2)=1$。期望 $\mathbb E$ 只对 $\omega$ 积分。$a$ 先为有限个 $\nu(g_j)$ 的多项式，允许常数，$g_j\in C_c^\infty(\mathbb R^\times)$ 实。记
$$
 \begin{gathered}
   V_0(y)=\sum_j (\partial_j a)g_j(y),\qquad
   V(y)= V_0(y)-\tfrac12 y^2\nu(y V_0')-y\nu(V_0')-\nu(V_0)
                                    +\tfrac12\nu(y V_0'),\\
   \|a\|_{\mathcal A}^2=\mathbb E\big[
       |a|^2+\nu(|V'|^2)+\nu(|V|^2/(1+y^2))\big].
 \end{gathered}                                                      \tag{1}
$$
$V$ 是选择仿射项后的变分，$\nu(V)=\nu(V')=\nu(yV')=0$。以读数连同变分的三元组按 (1) 取闭包得 $\mathcal A$。不要求变分已是 $L^2(\mathbb P)$ 上的可闭算子。把 $a$ 的第一分量所给的有号或复测度记为
$$
                 \rho_a(dy)=\mathbb E[a\nu(dy)] .
$$

对 $\mathcal A$ 中每一标准正交系 $(a_n)$，
$$
     \boxed{\qquad
         d\rho_{a_n}=r_{a_n}(y)dy,\qquad
         \sum_n\int_{\mathbb R}(y^2+y^4)|r_{a_n}(y)|^2dy\lesssim1 .
      \qquad}                                                       \tag{2}
$$
即到带权密度的映射是 Hilbert–Schmidt 算子。常数不依赖正交系。对任一符号 $\epsilon=\pm1$，$k=1,2$，令 $f_{n,k}(x)=e^{(k+1/2)x}r_{a_n}(\epsilon e^x)$。有
$$
     \sum_n\|f_{n,k}(\cdot+t)-f_{n,k}\|_{L^2(dx)}^2
              \lesssim |t|\log^2(2/|t|)
                           \qquad(0<|t|\le1/2).                    \tag{3}
$$
所以在离零位置紧段 $I$，$(\sum_n |r_{a_n}|^2)^{1/2}$ 的 $L^p(I)$ 范数受 $C_I p^2$ 控制，对每个 $2\le p<\infty$ 成立。

## 角读数上的压力

记 $\sigma=\sqrt{\pi/2}$，$L_1=\mathscr R(1)\partial_p(\mathscr R(p)N_p)|_{p=1}$，$\mathcal V=\operatorname{Dom}\mathsf M$ 取质量图范数。取实径向测试 $u\in C_c^\infty(0,\infty)$，置 $F(\lambda)=\lambda u(\lambda)/\sigma$，$P=F(\lambda)a$，$x=\lambda y$。以 $m$ 表 $x$ 变量的条件积分，$C_x$ 表协方差，不取复共轭。由 $\lambda^2=m(x^2)$ 和链式法则，$P$ 的位置变分在仿射项之外为
$$
       U(x)=F'(\lambda)a\,x^2/(2\lambda)+F(\lambda)V(x/\lambda).
$$
这里求 $U'$ 时保持该枚概率不动。由 [07 的压力式 (2)–(4)](../../20261211-ising-c4-07-radial-comparison/wave/pressure.md#单个常数控制所有测度多项式)和[有限窗解释](density.md#带号转动式的中心窗)，
$$
 \begin{split}
    \langle\overline P Z,L_1\rangle_{\mathcal V}
       =\sigma^2\int_0^\infty \mathbb E\big[
         &-m(U')m(xe^{ix})-2i C_x(U',e^{ix})\\
         &+C_x(U,e^{ix})-iP m(xe^{ix})\big]\frac{d\lambda}{\lambda^2}.
 \end{split}                                                       \tag{4}
$$
仿射变分的贡献相消。由两项梯度正交，
$$
   \|\overline P Z\|_{\mathcal V}^2
    =\mathbb E|a|^2\int (|u|^2+|u'+u/\lambda|^2)d\lambda
          +\mathbb E\nu(|V'|^2)\int |u/\lambda|^2 d\lambda .        \tag{5}
$$

说明逼近。先把 (4) 改用 $p$ 邻近一时的式子，对 $p$ 作紧支磨光。由[压力稿末段](../../20261211-ising-c4-07-radial-comparison/wave/pressure.md#单个常数控制所有测度多项式)同一配对计算，左端用 $\mathsf M^2+p^2,L_p$，右端把振荡项换成 $e^{ipx}$，四个系数分别多乘 $p,1,p,p^2$。因磨光后 $xe^{ipx}$ 项有界，适用[带号稿的二次逼近](derivative.md#试探函数与径向极限)。具体取该处 $\lambda_k=\sqrt{m(g_k^*)}$，$g_k^*$ 表双端截断的二次函数。将 $P$ 中所有 $\lambda$ 换为 $\lambda_k$。固定 $k$ 后，$g_j(x/\lambda_k)$ 只须在 $F,F'$ 支撑的稍大紧长度带内取值。可在该带及共同的离零紧位置窗上用张量和逼近至一阶，长度因子写成 $m(g_k^*)$ 的光滑函数并在零附近置零，再用无常数项多项式逼近至一阶。固定 $k$ 时误差用[带号稿](derivative.md)同一图界。

送 $k\to\infty$，在读数与变分支撑上均有 $\lambda\ge c>0$，$m(g_k^*)$ 有统一上盖。$|(g_k^*)'|\le C\sqrt{g_k^*}$，且 $g_j$ 与 $y g_j'$ 有界，故 $m(|U|),m(|U'|^2),|P|$ 一致有界。逐点趋真变分时前者取条件一次范数，导数取二次范数，先用未作仿射调整的代表。支配收敛可用于 (4) 的磨光形式和 (5) 的图逼近。去掉 $p$ 磨光时，$\lambda$ 已限于紧带，右侧由条件二阶矩得连续性，左侧由 $L_p$ 的图连续性。最后按复线性解释 (4)，对复 $u$ 左槽也取共轭。

## 一个张量积上的型

记 $K=1-\partial_\lambda^2+2/\lambda^2$ 的三半阶实现，$\mathcal D=\operatorname{Dom}\sqrt K$。第一步，(4) 的左边给出 $\mathcal D\otimes_2\mathcal A$ 上的有界线性泛函 $\mathcal L$。这里 $\otimes_2$ 是 Hilbert 张量积。确实 (5) 用分部积分及极化后，测试 $\sum u_j\otimes a_j$ 的物理图范数平方为
$$
   \Big\|\sum u_j\otimes a_j^{(0)}\Big\|^2_{\mathcal D\otimes_2 L^2(\mathbb P)}
   +\Big\|\sum (u_j/\lambda)\otimes V'_j
                         \Big\|^2_{L^2(d\lambda)\otimes_2 L^2(\mathbb P\nu)} ,
$$
其中 $a_j^{(0)}$ 是 (1) 中的第一分量。两项都由张量积范数控制。只分别对 $u,a$ 估计不会给出这个结论。

取 $\mathcal A^*$ 值的函数
$$
      \Phi(\lambda)[a]=\mathbb E[a\nu(e^{i\lambda y})],
      \qquad n_0(\lambda)=\sigma(\Phi(0)-\Phi(\lambda))/\lambda .
$$
$\Phi$ 有两阶连续导数且至二阶均一致有界。确实对 $j=0,1,2$，$\nu(|y|^j)\le1$，逐个条件积分的收敛也是 $L^2(\mathbb P)$ 收敛。又 $\Phi'(0)=0$，所以 $n_0\in\mathcal D\otimes_2\mathcal A^*$，在零端由 $n_0=O(\lambda),n_0'=O(1)$，在无穷端由 $n_0,n_0'=O(1/\lambda)$。

在 $\lambda>0$ 作分布计算得
$$
     2\mathcal L
       = K(-\sigma\Phi')+(3K-2)n_0-\sigma\Phi(0)/\lambda
                                                     +2\mathcal R,  \tag{6}
$$
其中余项 $\mathcal R$ 为普通函数
$$
    \mathcal R(\lambda)[a]=\frac{\sigma}{\lambda}
           \mathbb E\left[\nu(Ve^{i\lambda y})-
                    \frac{2i}{\lambda}\nu(V'e^{i\lambda y})\right] .
$$
具体地，(4) 中 $V$ 的部分即为余项，因三份中心条件。其余部分按 $\sigma^2 d\lambda/\lambda^2$ 积分的被积式为
$$
         -2F'\Phi'-\tfrac12\lambda F'(\Phi''+\Phi)
                                    -\lambda F\Phi' .
$$
取 $F=\lambda u/\sigma$，转移 $u'$ 到系数并合并即为 (6)。这一写法不要求 $\Phi$ 在全轴有三阶矩。

有 $\|\mathcal R(\lambda)\|_{\mathcal A^*}\lesssim 1/\lambda$。第一项使用 $\nu(1+y^2)=2$，第二项使用 $\nu(V')=0$ 后的 $|e^{i\lambda y}-1|\le\lambda|y|$。故余项和 $\Phi(0)/\lambda$ 都在 $\mathcal D^*\otimes_2\mathcal A^*$ 中，零端与 $u/\lambda$ 配对，远端直接平方积分。所有向量函数均可取可测版本，因为 (1) 的测试族可按支撑与一阶光滑范数作可数逼近。

由 (6) 得 $K(-\sigma\Phi')$ 在同一对偶空间有有界延拓。取 $K$ 的型逆，得到 $b\in\mathcal D\otimes_2\mathcal A^*$。在正半轴上 $b+\sigma\Phi'$ 是 $K$ 的零解。每个标量读数只能是 $e^{-\lambda}(1+1/\lambda)$ 和 $e^\lambda(1-1/\lambda)$ 的线性组合。无穷端因 $b$ 平方可积及 $\Phi'$ 有界，后一项系数为零。零端因局部平方可积，前一项系数也为零。故
$$
          \Phi'\in\mathcal D\otimes_2\mathcal A^* .
$$
利用 $\overline{\Phi(\lambda)[\bar a]}=\Phi(-\lambda)[a]$ 延至负轴，得到 $\Phi',\Phi''$ 在全轴为平方可积向量函数。Plancherel 和正交系的 Bessel 不等式给 (2)。零位置无原子由[边缘稿](density.md#从导数到密度)及 $\rho_a\ll\rho_1$。这里的下标 $1$ 代表常数读数。

## 联合伸缩模

令 $T_t u(\lambda)=e^{t/2}u(e^t\lambda)$，在型对偶上按对偶于 $T_{-t}$ 解释。对 (6) 用此伸缩。$K$ 的导数项及逆平方项同阶，故
$$
   \|(T_t K-KT_t)u\|_{\mathcal D^*}
                   \lesssim |t|\,\|u\|_{\mathcal D}
                          \qquad(|t|\le1/2).
$$
这对张量积也成立。$\mathcal L$ 的伸缩差在 $\mathcal D^*\otimes_2\mathcal A^*$ 中由 $C|t|^{1/2}\log(2/|t|)$ 控制。事实上 (5) 所用的嵌入将 $T_t$ 交织成物理长度伸缩，即质量伸缩 $U_{-t}$。后者在图内积的伴随与逆仅差 $O(|t|)$，因此用[连续模 (4)](modulus.md#导数波的相位)的 $L_1$ 估计即可。$n_0$ 在 $\mathcal D\otimes_2\mathcal A^*$ 中的一阶伸缩差是 $O(|t|)$，因为 $(\lambda\partial_\lambda+1)n_0=-\sigma\Phi'$ 已在该空间。该生成元结论可先按分布写差为沿伸缩的一阶导数积分，再用伸缩在图中局部有界。

对任一满足 $\|g(\lambda)\|_{\mathcal A^*}\le C/\lambda$ 的项，伸缩差在张量积对偶中都为 $O(|t|^{1/2})$。在 $\lambda>|t|^{-1}$ 用底空间尾。其余部分将差移至 $\mathcal A$ 值测试 $u$，用
$$
    \|(T_{-t}-I)u/\lambda\|_2
         \lesssim |t|\big(\|u/\lambda\|_2+\|u'\|_2\big)
$$
和区间长度的平方根。综上对 (6) 取差、用型逆得 $\Phi'$ 的图伸缩模 $O(|t|^{1/2}\log(2/|t|))$。依[连续模稿末节](modulus.md#到角边缘的传递)的 Fourier 和对数换元，得 (3) 及其 $L^p$ 结论。

## 条件读数

例如 $A(\omega)$ 为取值于标准 Borel 空间的角变量，若有有界线性映射 $J:L^2(\mathbb P_A)\to\mathcal A$ 使第一分量为 $b\mapsto b(A)$，则给定 $A$ 后的位置律几乎处处有密度 $r_A$，且
$$
         \mathbb E\int (y^2+y^4)|r_A(y)|^2dy<\infty .
$$
确实将 (2) 的 Hilbert–Schmidt 算子与 $J$ 复合，取其平方可积核。对 $b$ 和离零位置窗测试，核即条件分布的密度。用可数生成族并去掉零位置原子即可。本页没有验证对任意角变量存在这种提升，也不由此断言全部条件概率 $\nu_\omega$ 都有密度。
