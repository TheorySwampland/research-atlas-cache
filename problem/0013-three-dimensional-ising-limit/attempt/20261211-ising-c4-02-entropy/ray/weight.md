# 非孤立原子的位置与权

ising-02，Lacia。取伸缩不变概率的增广网、翻号偶的正纵向动量正物理质量部分，及 [07 幂稿 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)、[07 密度稿 (2)–(4)](../../20261211-ising-c4-07-radial-comparison/commutator/density.md)、[四分之一阶 (1)](../audit/quarter.md) 和 [带权反向旋转 (1)](../audit/mixed.md) 的共同候选输入。这里是条件推导，待独立复核。内部交换谱给出质心零的标量概率 $p=p_\omega$，内部质量算子为 $M$，自旋方向按 [07 自旋稿 (2)](../../20261211-ising-c4-07-radial-comparison/commutator/spin.md) 的 $J=MS$。无须先有完整径向群。

## 结论

任取有限谱控制测度 $\sigma$，记 $d\pi_m=\sigma(d\omega)p^{\otimes m}(d\mathbf x)$。固定整数 $1\le l\le m$，限在如下样本上。

* $x_1,\ldots,x_m$ 互异，且 $p$ 没有全部集中于这些点。
* 对 $1\le i\le l$，$w_i=p(\{x_i\})>0$，且有
$$
  p(0<|z-x_i|<d)=O(d^\alpha)\qquad (d\downarrow0),\qquad \alpha>2/3. \tag{1}
$$
    常数、指数和起始尺度都可依赖样本。

则
$$
  \boxed{\quad (\mathbf x,w_1,\ldots,w_l)_*\pi_m
         \ll {\rm Leb}_{m+l}\quad\text{在上述限制后成立。}\quad}        \tag{2}
$$
任意有限组可测选出的此类原子，在还留有正质量于所选点以外时也有联合绝对连续性，因为按序抽到它们的条件概率是严格正的权乘积。尤其可有连续背景或稠密小原子，条件只管所选原子处的去点增长。给定有限个这样的权，也能把若干额外的随机位置一起读出。对于支撑有限的层，去掉一枚原子后又得到 07 已有的结论。这个证明不需要预设原子附近的统一平均界。

## 两个对易子所需的分数阶

写 $D=(1+M^2)^{1/2}$，$\|v\|_s=\|D^s v\|$，负阶用完备化。固定 $1/2<\theta<1$。在 07 密度稿的测试族中可取普通稠密的可数向量 $u$，使 $Ju,M^2u$ 为通常向量，且对任一实 $g\in C_c^\infty(\mathbb R)$，
$$
             \|M^2G(g)u\|_{-\theta}+\|JG(g)u\|_{-\theta}<\infty ,
                    \qquad G(g)=p(g).                                \tag{3}
$$
这里只须每个固定 $g$ 的常数。

说明对 07 幂稿的加强处。在该稿原测试 $x$ 上，$\psi=H_gx$，$H_g=bG(g(Y+\cdot))$。在外动量 $b$ 的正紧带 $I$ 内，$2ba=k^2+M^2$。四分之一阶 (1) 取 $1-\theta/2<3/4$，即得 $D^{2-\theta}\psi$ 带内二次可积。带权反向旋转 (1) 则取 $\theta/2>1/4$。由 $J=bN+kB-aG_{\rm sh}$ 得
$$
                   \mathbf 1_I(1+a)^{-\theta/2}J\psi\in\mathcal H .
$$
确实 $G_{\rm sh}=bY$ 与 $H_g$ 强交换，$G_{\rm sh}x$ 仍为原测试的允许线性组合，故末项也用四分之一阶。$k B\psi$ 本身为向量，由 $i[B,H_g]=H_g$、$[k,H_g]=-iH_{g'}$，以及原测试的群导数闭性得到。等式可先在紧动量正质量有限自旋的光滑波上读为分布。对 $k\psi=H_g kx-iH_{g'}x$ 重复上述论证，因 $k$ 与 $J$ 强交换，利用
$$
              (1+M^2)^{-\theta}\le C_I(1+k^2)(1+a)^{-\theta}
$$
即得 $\mathbf1_I D^{-\theta}J\psi$ 二次可积。照 07 幂稿 (3) 后的闭图及 Fourier 模求和，在共同满测的 $b,Y$ 纤维取值，再平移剖面去掉 $Y$，得 (3)。具体地，固定紧支盒时映射到 $D^{2-\theta},D^{-\theta}J$ 的共同图闭，因普通空间中有 $\|g\|_\infty\|b x\|$ 上盖。故带截断的 Fourier 模在该图中至多多项式增长，以高次逆幂加权平方可和后，几乎处处的纤维也有多项式界，足以允许依纤维平移的光滑紧支剖面。选取原测试时同步保留 $M^2u,Ju$ 和普通稠密性，见 07 密度稿 (3) 前。

## 样本函数的微分式

以下固定一枚 $u$，把 $\sigma$ 换成向量权 $\sigma_u(d\omega)=\|u(\omega)\|^2\sigma(d\omega)$，相应记 $\pi_{m,u}$。给定 $g$，记
$$
 a_g(z)=g'(z)-p(g'),\qquad c_g(z)=zg'(z)-g(z)+p(g).
$$
对 $F=F(p,\mathbf x)$ 记 $H_F(p)=\int F(p,\mathbf x)\,dp^{\otimes m}$。用 $\mathcal A_g$ 表示把每个样本以及 $p$ 都以速度 $a_g$ 搬运的一阶变化。用 $\mathcal C_g$ 表示速度 $c_g$ 的同一变化，同时把 $p$ 乘以 $1-t a_g$ 再搬运。此记号只在 $t=0$ 求导，速度中的 $p$ 取初值。由 07 密度稿 (3) 及本页 (3)，对 $\mathcal L=\mathcal A_g,\mathcal C_g$，
$$
   \left|\int\mathcal L F\,d\pi_{m,u}\right|
              \le C_{g,u,m}\big(\|H_Fu\|_\theta+\|F\|_\infty\big).     \tag{4}
$$
第二行对外面 $m$ 个样本的权微分另生 $-\sum_i a_g(x_i)F$，已用上确界支付。右边只须把 $M^2G(g)u,JG(g)u$ 与 $H_Fu$ 配对，在其余项上用 $M^2u,Ju$ 的普通范数。

用 $(\delta_p F)(z)$ 记只对 $p$ 的积分槽作变分的导数，例如 $p(K(\cdot,x_i))$ 的变分是 $K(z,x_i)$。定义
$$
 U_F(z)= \sum_i \int \left.\partial_{x_i}F\right|_{x_i=z}
                            \prod_{j\ne i}p(dx_j)
              +\int \partial_z(\delta_p F)(z)\,dp^{\otimes m}.
$$
由 07 密度稿 (4) 中的方差公式，
$$
  \|H_Fu\|_1^2\le C_u\|F\|_\infty^2+
                         \int p(|U_F|^2)\,d\sigma_u .                 \tag{5}
$$
这里只把 $\Re\langle M^2u,H_F^2u\rangle$ 用普通范数估计。以下用实 $F$，都是有限个紧支光滑剖面读数和 $p(K(\cdot,x_i))$ 的光滑函数，样本坐标在紧集截断。对每个固定尺度可先把二元核乘上样本的大截断，在紧盒连同一阶导数一致逼近为光滑紧支张量和。于是 (4)–(5) 由 07 密度稿传递，(5) 对差给出所需图收敛。在此逼近中不要求常数对尺度一致。

## 逐层限制

只须证固定有理 $\alpha\in(2/3,1]$ 的结论。取光滑 $0\le h\le1$，在 $[-1,1]$ 为一，支在 $[-2,2]$。另取非负光滑 $q$，支在 $1/4\le|s|\le4$，在 $1/2\le|s|\le2$ 为一，可取光滑截断的平方使 $|q'|^2\le Cq$。写 $d_r=2^{-r}$，
$$
 W_{i,r}=p\big(h((z-x_i)/d_r)\big),\qquad
 A_{i,r}=p\big(q((z-x_i)/d_r)\big),\qquad 1\le i\le l .
$$
固定正整数 $r_0$ 和常数 $K\ge1$。取光滑单调不增的 $0\le\chi\le1$，在 $[0,1]$ 为一，在 $[2,\infty)$ 为零，记
$$
                  E_s=\prod_{i\le l}\prod_{r=r_0}^s
                                      \chi(A_{i,r}/(Kd_r^\alpha)).
$$
$E_s$ 下降至 $E_\infty$。在 $E_s>0$ 上，每个相应的 $A_{i,r}\le 2Kd_r^\alpha$，特别
$$
       |W_{i,r+1}-W_{i,r}|\le A_{i,r}
                         \qquad(r_0\le r\le s).                      \tag{6}
$$
把 $K,r_0$ 取遍正整数可使每个满足 (1) 的样本都在某个 $E_\infty=1$ 上。

固定 $m$ 个光滑紧剖面 $g_j$，记 $A=(a_{g_j}(x_i))_{i,j\le m}, C=(c_{g_j}(x_i))_{i,j\le m}$，$A_l$ 为 $A$ 前 $l$ 行。把样本限制在 $A$ 可逆处。对 $W=(W_i)_{i\le l}$ 正的读数，矩阵
$$
             R=\begin{pmatrix} A&C\\0&-\operatorname{diag}(W) A_l
                    \end{pmatrix}
$$
满行秩。取非负光滑紧截断 $\zeta$，变量为 $\mathbf x,W$ 和 $p(g_j),p(g_j')$，支在以上开集内，令 $T=\zeta R^t(RR^t)^{-1}$，零延拓。写 $\epsilon=d_s$，$Z_s=(\mathbf x,W_{\cdot,s})$，$\zeta_s,T_s$ 表示代入 $W_{\cdot,s}$。矩阵的 $2m$ 列按 $\mathcal A_{g_j},\mathcal C_{g_j}$ 排列，记它们为微分 $\mathcal L_b$。在 $E_s>0$ 上，
$$
    \mathcal L_b Z_s=R_{\cdot b}\big|_{W=W_{\cdot,s}}+O(\epsilon^\alpha).
                                                                         \tag{7}
$$
确实搬运 $W_{i,s}$ 的项含 $(v(z)-v(x_i))h'((z-x_i)/\epsilon)/\epsilon$，速度 $v$ 的 Lipschitz 常数有界，积分受 $CA_{i,s}$ 控制。权变化产生 $-a_{g_j}(x_i) W_{i,s}+O(\epsilon)$。此外 $|\mathcal L_b E_s|\le C\epsilon^{-\alpha/2}$，因为每项微分只在 $A_{i,r}\le2Kd_r^\alpha$ 上有贡献，搬运项用 $|q'|^2\le Cq$ 得 $O(\sqrt{A_{i,r}})$，权微分为 $O(A_{i,r})$。除以 $Kd_r^\alpha$ 后按几何级数求和。此处与下文常数可依赖固定截断、剖面及 $K,r_0,\alpha$。

## 图代价和可和尺度

令 $N\ge1$，$\varphi$ 是 $\mathbb R^{m+l}$ 上的实光滑函数，满足 $\|\varphi\|_\infty\le1/N,\ \|\nabla\varphi\|_\infty\le1$。固定 $1\le j\le m+l$，对每行 $b$ 令
$$
                     F_b=E_s(T_s)_{bj}\varphi(Z_s).
$$
有一致估计
$$
 \|H_{F_b}u\|\le C/N,\qquad
 \|H_{F_b}u\|_1\le C\left(1+\epsilon^{-1+\alpha/2}
                              +N^{-1}\epsilon^{-1-\alpha/2}\right). \tag{8}
$$
为核对后一式，在 (5) 中分别估计样本偏导的上确界和 $\|\partial_z(\delta_p F_b)\|_{L^2(p)}$。微分 $W_{i,s}$ 时，$|h'|^2\le Cq$ 使这两项各至多 $C\epsilon^{-1}\sqrt{A_{i,s}}$，再用 $E_s$ 的限制。微分 $\chi(A_{i,r}/(Kd_r^\alpha))$ 时，两项各至多 $Cd_r^{-1-\alpha}\sqrt{A_{i,r}}\le C d_r^{-1-\alpha/2}$，此时保留 $\|\varphi\|_\infty$。对 $r$ 求和并用积分三角不等式，得到 (8)。其余固定剖面与样本坐标的微分只有常数。

令 $\nu_s=(Z_s)_*(E_s\zeta_s\pi_{m,u})$。对 (4) 的 $F_b$ 分别使用 $\mathcal L_b$ 再求和。由 (7)、$RT=\zeta I$ 和 $\mathcal L_b T_s=O(1)$，插值 (8) 得
$$
 \begin{split}
  \left|\int\partial_j\varphi\,d\nu_s\right|
   \le C\left[\epsilon^\alpha+N^{-1}\epsilon^{-\alpha/2}
       + N^{-(1-\theta)}
       \left(1+\epsilon^{-1+\alpha/2}
                        +N^{-1}\epsilon^{-1-\alpha/2}\right)^\theta\right].
                                                                    \tag{9}
 \end{split}
$$
选 $\theta>1/2$ 充分接近 $1/2$，再取
$$
  \frac1\alpha<\beta<
         \min\left(\frac{1-\theta}{\theta(1-\alpha/2)},
                   \frac1{\theta(1+\alpha/2)},\frac2\alpha\right).
$$
在 $\theta=1/2$ 处前两份严格不等式都等价于 $\alpha>2/3$。令 $N=2^n,\ s=s_n=\lfloor\beta n\rfloor$，忽略 $s_n<r_0$ 的有限项。此时 (9) 右端及 $N\epsilon^\alpha$ 分别对 $n$ 可和。

## 不要求极限事件的收敛速率

取一维光滑紧支概率核 $\rho$，令 $\rho_N(t)=N\rho(Nt)$，$P_N=\rho_N^{\otimes(m+l)}$。则
$$
                    P_{2^n}*\nu_{s_n}
                  \quad\text{在 }L^1\text{ 中收敛。}                \tag{10}
$$
每次增大 $n$，先变卷积尺度，再变读数和截断。

* 固定 $\nu_{s_n}$ 时，$P_{2N}-P_N$ 逐坐标拆成 $m+l$ 项。每项在一坐标有 $\rho_{2N}-\rho_N$，它的原函数一次范数为 $O(1/N)$。该项沿此坐标积分一次后，全核一次范数为 $O(1/N)$，所有一阶偏导数的一次范数为 $O(1)$。故用任意绝对值不超过一的函数对偶测试，反射核卷积后恰可用 (9)，只差固定常数。所得一次范数对 $n$ 可和。
* 变读数时，先把 $E_{s_n}$ 换成 $E_{s_{n+1}}$，总费用由 $\sum_n\int(E_{s_n}-E_{s_{n+1}})\,d\pi_{m,u}$ 控制。在新的截断非零处，(6) 给 $|Z_{s_{n+1}}-Z_{s_n}|\le C\epsilon^\alpha$。由 $\|\nabla P_{2N}\|_1=O(N)$ 和 $\zeta$ 的光滑性，变更位置及 $\zeta$ 的费用合计至多 $CN\epsilon^\alpha$。

这证明 (10)，避免了假设 $\sum_n\int(E_{s_n}-E_\infty)\,d\pi_{m,u}<\infty$。另一方面 $W_{i,s}\to w_i$ 逐点成立。故 (10) 的弱极限正是 $(\mathbf x,\mathbf w)_*(E_\infty\zeta_\infty\pi_{m,u})$，它绝对连续。

最后只需可数个剖面和截断。若某行向量 $h$ 湮灭所有 $a_g(\mathbf x)$，有限测度 $\sum h_i\delta_{x_i}-(\sum h_i)p$ 的分布导数为零，故该测度为零。由剩余质量和位置互异知 $h=0$。逐紧盒取 $C^1$ 稠密可数表即可选出 $A$ 可逆的 $m$ 枚剖面。用可数截断覆盖 $A$ 可逆且 $w_i>0$ 的开集，再取遍 $K,r_0,\alpha$。对每个 $\alpha$，用 (3) 的可数普通稠密向量恢复原谱控制测度，得 (2)。

## 范围和版本

本页没有证明所有非孤立原子都满足 (1)。尤其在去点质量只按对数衰减的情形，(9) 与读数误差的可和性尚不能同时保证。结论也不排除带有连续位置、连续权的离散标量概率。所用文件的 Git blob 短号为 07 幂稿 d58b13f0511a、密度稿 f25d762fa4e1、自旋稿 a26cf54ce8a5，以及本端四分之一阶 171d7abe0f28、带权反向旋转 e14dbdd34827。采用 $J$ 在负阶对偶域的配对，不取未经证明的 $JG(g)u$ 普通范数。
