# 二阶矩的 Mellin 卷积式

输入为[对称势 (3)](potential.md)。本页把两个核方程换成同一条实线上的卷积方程，保留所有常数。$d$ 记两个无迹标签的共同谱常数。没有假设光线测度在零点无原子。

## 符号和结论

齐次次数 $-5$ 的核 $K$ 用归一 Mellin 变换
$$
   \mathcal N K(\xi)=\frac{\displaystyle\int_0^\infty
                     t^{3/2+i\xi} K(1,t)\,dt}
              {\Gamma(5/2+i\xi)\Gamma(5/2-i\xi)} .
$$
按对称势页的记号取
$$
       p=\frac14\mathcal N(A+B),\qquad q=\frac14\mathcal N(A-B),
                \qquad f=\mathcal N\phi_F,\quad g=\mathcal N\phi_G.
$$
$q$ 是频率的函数，区别于[尾项](../tail.md)的单一常数。记
$$
     k(u)=\frac{2u}{\sinh(\pi u)},\qquad
                  \mathcal K v(\xi)=\int_{\mathbb R} k(\xi-t)v(t)\,dt .
$$
$k$ 取连续延拓，普通 Lebesgue 测度下积分为一。四个符号在实轴上均为实偶函数，且
$$
 \boxed{\begin{aligned}
      0\le p(\xi)&\le \tfrac d2(\xi^2+9/4),\qquad
                   0\le q(\xi)\le \tfrac d2(\xi^2+1/4),\\
           2(p-q)&=(I-\mathcal K)f,\\
              g&=2(I-\mathcal K)(p+q)+\frac{a}{12}.
 \end{aligned}}                                                     \tag{1}
$$
$a$ 是[对称势 (2)](potential.md)中的系数。记 $b=\tfrac12\|F_2+G_2\|^2$，则
$$
 \boxed{\begin{aligned}
     p(i/2)&=b/4,\qquad q(i/2)=0,\qquad f(i/2)=g(i/2)=b/2,\\
     \int_{\mathbb R}\frac{f(\xi)}{\cosh(\pi\xi)}\,d\xi&=0,\qquad
         a=24\int_{\mathbb R}\frac{p(\xi)+q(\xi)}{\cosh(\pi\xi)}\,d\xi .
 \end{aligned}}                                                     \tag{2}
$$
特别 $0\le a\le36d$。用 $q_*=q-(a/24)(\xi^2+1/4)$ 也可写成
$$
            g=(I-\mathcal K)^2 f+4(I-\mathcal K)q_* ,
$$
因为 $k$ 的二阶矩为 $1/2$。待证 $b=0$。目前没有用 (1) 的上盖取等号。

## 可积性及谱上盖

对 $K=A,B,\phi_F,\phi_G$ 及其任意固定阶的对数导数，均有
$$
           \int_0^\infty (t+t^2)|K(1,t)|\,dt<\infty .              \tag{3}
$$
对 $A,B$，在位置 $y$ 的积分内用 $u=1/y,\ v=t/y$，正是[二次式 (4)](../quadratic.md)及[核方程](kernel.md)对 $Q,C$ 的版本。对 $\phi_F,\phi_G$ 直接用同一组积分。因此四个符号在 $|\Im\xi|\le1/2$ 连续、内侧全纯。核的转置对称给出实轴偶性。实轴上去掉分母后的 Fourier 变换迅速衰减。

由 $\mu$ 的二阶矩及反射
$$
 \begin{aligned}
  (A+B)(x,z)/4&=\tfrac12\Re\langle \sqrt\kappa J_t\psi_x,\sqrt\kappa J_t\psi_z\rangle,\\
  (A-B)(x,z)/4&=\tfrac12\Re\langle \sqrt\kappa J_w\psi_x,\sqrt\kappa J_w\psi_z\rangle .
 \end{aligned}
$$
这里在正半轴积分，反射给另一半相等，故出现 $1/2$。这两个正核分别按二次型不超过 $\tfrac d2\langle\psi_x,h_j\psi_z\rangle$，$j=2,1$，见[截锥 (7)](../parabola.md)。变量 $x,z$ 取对数后乘 $(xz)^{5/2}$，变为平移不变核。以长区间截断的指数波测试并除以区间长度，按 (3) 取极限，得到 Fourier 变换逐点非负及相应上盖。参考核的归一变换是 $\xi^2+1/4+j(j-1)$。确实
$$
           \int_0^\infty z^{3/2+i\xi}\psi_z(M)\,dz
                      =\Gamma(5/2+i\xi) M^{1/2-i\xi}.
$$
用 $h_j=-\partial_M^2+j(j-1)M^{-2}$ 并与 $\psi_1$ 配对，所得两个 Gamma 因子恰约掉。微分后按同阶的绝对积分上盖也可交换积分，因 $M$ 在零点的余幂为 $3/2$。这证明 (1) 第一行。

## 两方向互换

设 $Y$ 为齐次次数 $-3$ 的光滑对称函数，$D^2Y=K$，$K$ 满足 (3) 及导数版。沿共同平移方向有
$$
                  Y(x,z)=\int_0^\infty s K(x+s,z+s)\,ds .
$$
则
$$
        \mathcal N(\delta^2 Y)=(I-\mathcal K)\mathcal N K .         \tag{4}
$$
以下只需实频率。记 $\widehat K(\xi)$ 为 $\mathcal N K$ 的分子。由 Fourier 反演，
$$
 K(x,z)=\int_{\mathbb R} \widehat K(t)\,
                x^{-5/2+it}z^{-5/2-it}\,\frac{dt}{2\pi}.
$$
求 $\int_0^\infty u^{1/2+i\xi}Y(1,u)\,du$，先作 $u$ 再作 $s$ 积分。每个 $t$ 对应的因子是
$$
 \begin{aligned}
  &\int_0^\infty \int_0^\infty
       s (1+s)^{-5/2+it}(u+s)^{-5/2-it} u^{1/2+i\xi}\,du\,ds\\
     &\hspace{2em}=\mathrm B(3/2+i\xi,1+i(t-\xi))
                 \,\mathrm B(1+i(\xi-t),3/2-i\xi)\\
     &\hspace{2em}=\frac{|\Gamma(3/2+i\xi)|^2\,
                            |\Gamma(1+i(\xi-t))|^2}
                          {|\Gamma(5/2+it)|^2}.
 \end{aligned}
$$
取绝对值后用 $t=\xi=0$ 时的两次 Beta 积分和 $\widehat K\in L^1$。$Y$ 的对数导数同样绝对可积，因被积式的对数导数只多出有界比例和频率多项式。由齐次性和分部积分，$\partial_x\partial_zY$ 的归一变换是上面所得 $Y$ 的积分除以 $|\Gamma(3/2+i\xi)|^2$，其中微分贡献 $\xi^2+9/4$。最后用 $D^2-\delta^2=4\partial_x\partial_z$ 和
$$
           \frac4{2\pi}|\Gamma(1+iv)|^2=\frac{2v}{\sinh(\pi v)}
$$
得 (4)。$\mathcal N(l^{-5})=1/24$，且 $\delta^2(l^{-3})=0$，故 $\mathcal K 1=1$。二阶矩可在 $v>0$ 将 $1/\sinh(\pi v)$ 展为奇数次指数的和后积分。将 (4) 应用于[对称势 (3)](potential.md)的 $S,R$ 即得 (1) 的另两行。

## 两端和零阶积分

$\xi=i/2$ 时 $\mathcal N$ 的分母为 $2$，分子权为 $t$。由[核方程 (3)–(4)](kernel.md)及[横轴稿 (3)、(6)](../detector.md)连同反号版本，
$$
         \int_0^\infty tA(1,t)\,dt
         =\int_0^\infty tB(1,t)\,dt
         =\int_0^\infty t\phi_F(1,t)\,dt
         =\int_0^\infty t\phi_G(1,t)\,dt=b .
$$
因此得 (2) 第一行。对 $f$，$\mathcal K f$ 的积分允许将卷积自变量延拓到 $|\Im\xi|\le1/2$。确实 $\widehat{\phi_F}$ 迅速衰减，且
$$
   |\Gamma(5/2+it)|^2=\frac{\pi(t^2+1/4)(t^2+9/4)}{\cosh(\pi t)} .
$$
$k(\xi-t)$ 在此闭带没有极点，固定实部后以 $C(1+|t|)e^{-\pi |t|}$ 衰减，实部在紧集时一致。对 $p+q$ 更可直接用 (1) 上盖。由全纯唯一性及边界连续性，(1) 在 $\xi=i/2$ 仍成立。利用
$$
       \Re k(i/2-t)=1/\cosh(\pi t)
$$
即得 (2) 第二行。$1/\cosh(\pi t)$ 积分为一，二阶矩为 $1/4$，可将其 Fourier 积分以 $e^{2\pi t}$ 换元后用 Beta 公式求两阶导数。于是 $a\le36d$。

**适用范围。** 式 (2) 的 $a$ 用的是频率上的加权零阶积分。若用位置上 $\mu$ 的零阶矩，还须保留[对称势 (4)](potential.md)的原子及一阶边值。正性在 (1) 只直接施于 $p,q$，没有证明 $f$ 有定号。

## 额外的接触归一

若再有 [02 和式 (1)](../../20261211-ising-c4-02-entropy/sum.md) 的 $\|\sqrt\kappa Z_1\|^2=\pi d/4$，则
$$
                             \boxed{a=12d.}                         \tag{5}
$$
确实在[径向稿](../radial.md)按长度 $\lambda=\sqrt\kappa$ 分解。写 $s=3/2+i\xi$，对 [02 接触 (3)](../../20261211-ising-c4-02-entropy/contact.md) 的两份输入作 Mellin 变换，得 $(r^{-1}+1)e^{-r}$ 的系数是 $s\Gamma(s-1)$，$e^{-r}$ 的系数是 $(s-1)\Gamma(s-1)$。对应的径向乘子 $u_t(s),u_w(s)$ 因反射奇偶正交，按[径向 (3)](../radial.md)，分别有 $|s|^2\|u_t(s)\|^2=2p(\xi)$ 和 $|s-1|^2\|u_w(s)\|^2=2q(\xi)$。两输入虽未必在原长度空间平方可积，乘一次长度后均平方可积，按该稿的加权连续性先在紧带截断即可。Plancherel 及 $|\Gamma(1/2+i\xi)|^2=\pi/\cosh(\pi\xi)$ 给
$$
            \|\sqrt\kappa Z_1\|^2
              =\frac\pi2\int_{\mathbb R}
                           \frac{p(\xi)+q(\xi)}{\cosh(\pi\xi)}\,d\xi
              =\frac{\pi a}{48}.
$$
故有 (5)。此系数需要额外归一，单用横轴交换式未在此证明。
