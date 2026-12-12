# 三点实现不满足全部自旋交换

本端 ising-c4-08。取本端 [helicity 三点模型](helicity/exact.md)，参数 $C=3700$。它满足三个应力偏振上的两条色散、$\mu(\{0\})=0$、$h=\kappa$ 及全部剖面的二阶速度等号。下面证明它无法再满足 [07 任意输出角度及其余项](../20261211-ising-c4-07-radial-comparison/global/residue.md)。此页只排除这个具体的实现。没有证明所有可能实现都会导致同一矛盾。

## 小长度估计

仍用模型的辅助长度 $\lambda$，它与[全范数稿](norm.md)使用的 $\Lambda=\sqrt\kappa$ 要区分。质量记作 $\mathsf M$，型为[连续模型 (2)](helicity/continuous.md)，含径向一阶导数平方和角能量乘 $\lambda^{-2}$。故没有零质量向量，径向常数在 $(0,\infty)$ 不平方可积。在所有非区间块上，$\Lambda=\lambda$。对任一型域向量 $\psi$，一维 Sobolev 估计给
$$
           \sup_{\lambda>0}\|\psi(\lambda)\|_{\mathcal N}^2
                \le C(\|\psi\|^2+\|\mathsf M\psi\|^2)=:B_\psi .
$$
所以短长度 $\lambda\le 2\delta$ 上范数平方至多 $2\delta B_\psi$。

在两份区间块上，$\Lambda=\lambda a$，$a=\sin\zeta$，角概率为 $3a^2da$。对函数 $f$ 在 $0<r\le1/2$ 有
$$
   \int_0^r \|f(a)\|^2 a^2da
        \le C r^2\int_0^1
                  (\|f(a)\|^2+\|\partial_\zeta f(a)\|^2)a^2da .
$$
在 $a\in[1/2,3/4]$ 选一枚函数值不超过均方根常数倍的点，向下积分导数，用 Cauchy 及 $\int_a^{3/4} s^{-2}ds\le1/a$ 即证。取 $r=\delta/\lambda$ 并在 $\lambda>2\delta$ 积分，第一项用 $B_\psi\delta^2\int_{2\delta}^\infty\lambda^{-2}d\lambda$，第二项为质量型的 $O(\delta^2)$ 倍。于是
$$
                 \|\mathbf1_{\Lambda\le\delta}\psi\|^2
                              \le C\delta B_\psi .                  \tag{1}
$$
特别满足[全范数稿 (1)](norm.md)的全部测试条件。若把区间概率换为 $(m-1)a^{m-2}da$、$m>3$，以上积分将 $a^{-1}$ 换为 $O(a^{3-m})$，结论仍成立。

## 三份质量波

取 $D=C+1$，$\sigma=\sqrt{\pi/2}$。在[全范数稿](norm.md)中 $B=\Re\langle Z,N\rangle$。以 $\omega$ 记各标量概率读数所在的谱点，$\rho_\omega$ 为以 $\lambda$ 作单位的位置概率，$\widehat\rho_\omega(\lambda)=\int e^{i\lambda x}d\rho_\omega(x)$，$K(\omega)$ 为其二阶矩，故 $\kappa=\lambda^2 K$。这里 $d$ 为模型的单位泄漏向量，仅出现在 $K=1$ 的三点块上。由[抽象例 (4)](helicity/example.md)，
$$
 \begin{aligned}
      Z&=\sigma d/\lambda,\qquad
      N=\sigma(1-\widehat\rho_\omega(\lambda))d/\lambda ,\\
      Y&=\sigma e^{-\lambda}
               \big(\lambda(1+\lambda)d+\lambda^2 K(v+iw)\big),\\
      V&=\sigma\left[
       \frac{1-(1+\lambda+\lambda^2/2)e^{-\lambda}}{\lambda}d
              -\tfrac12 e^{-\lambda}\big((1+\lambda)v+i\lambda w\big)
                                                      \right].
 \end{aligned}                                                      \tag{2}
$$
例如 $1/(1+M^2)$ 及其平方的余弦像分别为 $\sigma e^{-\lambda}$ 和 $\sigma(1+\lambda)e^{-\lambda}/2$，用 Hardy 平均减恒等即得三半阶像。正弦项按长度求导验证。

在第一二阶矩所需的角积分中，
$$
 \begin{gathered}
  (d,\widehat\rho_\omega(\lambda)d)=(1+\lambda)e^{-\lambda},\\
  (v,\widehat\rho_\omega(\lambda)d)=\lambda^3 e^{-\lambda},\qquad
  (w,\widehat\rho_\omega(\lambda)d)=i\lambda^3 e^{-\lambda}.
 \end{gathered}
$$
可从[角矩阵 (2)](helicity/example.md)计算，$d,d$ 项为 $2/(\pi(1+x^2)^2)$ 的 Fourier 变换。另两项用[核验稿 (2)](helicity/identity.md)下方的 $-x\partial_x-1$ 换成 $\lambda\partial_\lambda$ 作用。令 $n=1-(1+\lambda)e^{-\lambda}$。则 $B=\sigma^2\int_0^\infty n\,d\lambda/\lambda^2=\pi/2$，而
$$
   \frac{\Re\langle V,N\rangle}{B}
     =\int_0^\infty\left(
        \frac{n^2}{\lambda^2}-\tfrac12 n e^{-\lambda}
                 +\tfrac12(\lambda^2+2\lambda^3)e^{-2\lambda}\right)d\lambda
                      =\tfrac12-\tfrac18+\tfrac12=\tfrac78 .        \tag{3}
$$
第一项积分可作分部积分，$n'=\lambda e^{-\lambda}$。

另有
$$
    \frac{\|V\|^2}B=\frac{3D}8,\qquad
    \frac{\|Y\|^2}{4B}
      =\frac14\left(\frac74+\frac34
                            \left(2D-1-\frac{40}7\right)\right)
      =\frac{3D}8-\frac{23}{28}.                                   \tag{4}
$$
第一式由 $D\int_0^\infty(1+M^2)^{-3}dM=3\pi D/16$。第二式中 $d\perp K v,K w$，$d$ 的贡献为 $\int\lambda^2(1+\lambda)^2e^{-2\lambda}d\lambda=7/4$。$\|v\|^2+\|w\|^2=2D-1$，其中只在两枚 $\sqrt5$ 区间块乘 $K=a^2$，故平方范数损失为 $10(1-E a^4)=40/7$。

代入[全范数等式 (2)](norm.md)即要求
$$
                       \frac{\|N\|^2}{B}
                          =\frac74-\frac{23}{28}=\frac{13}{14}.     \tag{5}
$$

## 同一三点分布上独立取两次

在 $d$ 的谱测度下，按[三点稿 (2)–(5)](helicity/exact.md)，$(n,f)$ 为均匀正交二标架，因原始标架 $n,j$ 为均匀且 $\varphi$ 独立，附加 $d^2$ 权只依赖 $\varphi$。两份 $d$ 的范数平方之和为一。此处 $n$ 改记单位向量。给定标架，$X$ 以概率 $n_i^2$ 取值 $f_i/n_i$，在同一标架再独立取一次 $X'$。有
$$
 \begin{aligned}
    E|X| &=2/\pi,\\
    E|X-X'| &= 6 E|n_1 n_2 (n\times f)_3|
                    =\frac{9}{4\pi}.
 \end{aligned}
$$
首式用[角边际](helicity/exact.md#标架积分)。次式先展开两坐标选择。给定 $n$，第三轴分量的绝对值平均为 $2\sqrt{1-n_3^2}/\pi$。给定 $n_3$ 后 $|n_1n_2|$ 的平均为 $(1-n_3^2)/\pi$。$n_3$ 在 $[-1,1]$ 均匀，而 $(1-n_3^2)^{3/2}$ 的均值为 $3\pi/16$。由[全范数 (4)](norm.md)因此得
$$
             \boxed{\quad\frac{\|N\|^2}{B}
                         =2-\frac{9}{8}=\frac78\ne\frac{13}{14}.\quad}  \tag{6}
$$
即使令输出空间增入新的正质量角谱，只要保持上述质量型及测度读数于原直和块、无零质量且 (1) 仍成立，(5) 与 (6) 不能同时成立。

**限制。** 此处用的是具体区间权 $3a^2da$。该权可以连同其余角块一起更换。改变 $\|Y\|^2$ 会改变 (5)，故只靠一个未加权范数还不足判定整个模型类。全部质量窗版本和全部 $q,r$ 仍有更强信息。
