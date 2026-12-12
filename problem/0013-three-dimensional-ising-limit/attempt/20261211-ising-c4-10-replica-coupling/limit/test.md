# 固定时刻的取等与一阶损失

沿用[配平时钟极限](transport.md)的三维输入，$D=[0,1)^3$，$F=\int_D(X+Y)$，$X,Y$ 各为真实方差归一后的格胞密度。$J(T)=J_{R,k}(T)$ 是[中间尺度稿](../clock/window.md)的响应共同份额。固定任意 $0<T<\infty$。记
$$
              e(T)=1-2J(T)
             = A^{-1}E\int_D|a^X_T(z)-a^Y_T(z)|\,dz ,
$$
$A=E F^2$，$a^X,a^Y$ 是[空间稿 (4)](space.md)的真实响应密度。以下得到对每个 $0<\theta<1$ 与每个整数 $n\ge1$，
$$
 \boxed{\qquad
 \left|E\left[F\prod_{j=1}^n (X-Y)(f_j)\right]\right|
         \le C_{T,n,\theta} e(T)^\theta\prod_j\|f_j\|_\infty .
 \qquad}                                                          \tag{1}
$$
测试支撑在 $D$ 内，允许有号。相应的极限量满足
$$
                   J_{\mu,\nu}(T)=1/2\quad\Longleftrightarrow\quad
                                \mu=\nu .                          \tag{2}
$$
反推整场同律使用分离点解析性和正场次线性。这里不需要对高精度取极限。

## 从当前控制切换到固定方向

记 $v_s=(p_s,-q_s)$，$v_0^*=(1,-1)/\sqrt2$。后者是固定比较方向，不一定是初始控制。取 $\|f\|_\infty\le1$，先作细胞常数投影。记
$$
       B=\langle f, v_0^*\cdot\Xi\rangle,\qquad
       U_s=Z_s(f)+(T-s)B .
$$
在给定两层信号的生成试验里，$U_s$ 的漂移恰为 $\langle f,(v_s-v_0^*)\cdot\Xi\rangle$。取多项式
$$
           H_n(u,s)=E_G[(u+\sqrt{T-s}\|f\|_2G)^n]
$$
其中 $G$ 是标准实高斯。它满足反向热方程，故
$$
 E[F H_n(U_0,0)]
 =-\int_0^T E\big[F\,\partial_u H_n(U_s,s)
                           \langle f,(v_s-v_0^*)\cdot\Xi\rangle\big]ds .
                                                                    \tag{3}
$$
这里用 $E[F\mid\mathcal Z_T]=0$ 消去终项。$Z_s(f)$ 有一致固定阶矩，因在真实记录的创新表示里其漂移是 $\langle f,v_s\cdot E[\Xi\mid\mathcal Z_s]\rangle$。其中单点后验均值由全报告均值的条件期望给出，[空间稿](space.md)保证一致矩界。

## 有标单点的矩界

对任意 $m\ge0$ 和 $1\le p<\infty$ 有
$$
  \sup_{s\le T,z,e}\|E[F B^m \Xi_e(z)\mid\mathcal Z_s]\|_p\le C_{T,m,p}.
                                                                    \tag{4}
$$
先给出截至 $s$ 的完整两份报告，再投回 $\mathcal Z_s$，见[补全 (7)](../clock/completion.md)。全报告下两层独立且各自只有实场。用 $E_*$ 表此条件律。$E_*[\Xi_e(z)]\,E_*[F B^m]$ 的矩由单点均值界、条件 Jensen 和 Wick 控制。下面估计协方差。

以 $P(r,b)=r b^m$。对固定 $m$，可取如下导数包络
$$
    H(r,b)=C_m[\sinh(2r+b)+\sinh(2r-b)] ,
$$
这里非减是指作为 $H(F,B)$ 对各个自旋坐标非减，$H$ 的取值允许负号。确实，沿 $dF\ge0,|dB|\le dF$，有 $|dP|\le dH$，因为 $\cosh(2r+b)+\cosh(2r-b)$ 支配两变量的任意指定次数多项式。故 FKG 给
$$
     |\operatorname{Cov}_*(\Xi_e(z),P(F,B))|
                   \le \operatorname{Cov}_*(\Xi_e(z),H(F,B)).
$$
对 $L=\pm(2F\pm B)$，$|\operatorname{Cov}_*(\Xi_e(z),e^L)|\le C E_*e^L$，因为在当前场上加 $L$ 后单点均值的变化由任意实场协方差上盖和原二点行和控制。$E_*e^L$ 在真实试验中的各阶矩由条件 Jensen 和原指数矩控制。这就证明 (4)。

## 误差与识别

比值公式及非负性给
$$
 |v_s(z)-v_0^*|\le C
    \left(\frac{|a_s^X(z)-a_s^Y(z)|}{a_s^X(z)+a_s^Y(z)}\right)^\theta .
$$
将 (3) 的多项式按 $Z_s(f)$ 和 $B$ 展开，先给定 $\mathcal Z_s$。在概率与空间的乘积上作 Hölder，用 (4)、[下尾 (6)](../clock/tail.md)和 $e(s)\le e(T)$，得 (3) 的右侧绝对值至多 $C_{T,n,\theta} e(T)^\theta$。左侧最高项为 $T^n E[F B^n]$，低次按 $n$ 归纳，起步用 $E F=0$。最后极化得 (1)。

若在某一 $T>0$ 的极限 $e(T)=0$，传 (1) 并用指数矩得
$$
      E[(X(\mathbf1_D)+Y(\mathbf1_D))e^{(X-Y)(f)}]=0
$$
对于独立的 $X\sim\mu,Y\sim\nu$ 和任意有界内测试成立。于是两份对数矩母函数之差沿 $\mathbf1_D$ 平移不变。对紧内窗 $g$，在 $a\mathbf1_D+f$ 处的每层二次变分满足
$$
  0\le\partial_g^2 K(a\mathbf1_D+f)
           \le C_g\partial_{\mathbf1_D}^2 K(a\mathbf1_D/2)
           \le (2C_g/a)\partial_{\mathbf1_D} K(a\mathbf1_D/2)=o(1).
$$
这里 $K$ 为相应对数矩母函数，$a$ 足够大。用 FKG、GHS 和[正场次线性证明 (5)](../../20261211-ising-kac-fold/transport/posterior.md)。因而在 $f$ 的两层二次变分相同。两份对数矩母函数在零点的值与梯度均为零，得到内域同律。分离点解析延拓、无接触项及指数矩决定性同上述单窗稿，给出全部场律相同。反向由[时钟极限 (9)](transport.md)。
