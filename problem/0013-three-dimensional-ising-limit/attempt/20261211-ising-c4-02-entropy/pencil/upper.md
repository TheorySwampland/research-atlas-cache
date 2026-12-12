# 与剪切谱系数无关的解析上盖

ising-02，Lacia。采用本端[指数波扣除 (1)–(8)](../infinite/free.md)、[完整换轴 (3)](../balance/vector.md)、[全轨道导数图式](../infinite/speed.md)及其候选上游。图的定性高阶正则性使用 [08 余波右逆 (2)](../../20261211-ising-c4-08-even-spectrum/residue/inverse.md)，只对每个固定模型使用。下文给出的解析半径和上盖则不依赖模型。允许回归平衡测度的总质量无穷，不要求 $Cd=0$，不要求 $Cv_1$ 是角 Hilbert 向量。用于不变概率时中心窗取一。**解析上盖本身不使用多乘子压力式。**

## 结论

写 $N_p=\mu(1-e^{ipx})Z$，$U_p=\mathscr R(p)N_p$，$N=N_1$，$U=U_1$，$\mathcal V=\operatorname{Dom}\mathsf M$ 取图内积。令 $d=-u_\ell(1)/2$。存在绝对常数 $C$，对所有整数 $n\ge0$，
$$
      \boxed{\quad
      \left\|\partial_s^n U_{e^s}\big|_{s=0}\right\|_{\mathcal V}
                      \le C^{n+1}n!\,\|d\| .
               \quad}                                              \tag{1}
$$
所以 $s\mapsto U_{e^s}$ 在原点附近有共同大小的图值全纯盘，在稍小盘有 $C'\|d\|$ 上盖。负实倍率按反射得到同样结论。按[全轨道导数 (1)](../infinite/speed.md#公式)，
$$
     \boxed{\qquad 6Q_*+J\lesssim\|d\|^2 .\qquad}                  \tag{2}
$$
这里 $J=\|\mathsf M N\|^2$。在有限剪切谱下 $Q_*=4F(1,0,-1)$。与[统一下界](lower.md)及角压力的组合见末节。

## 扣除波的两个方程

只需 $d\ne0$，按 $\|d\|=1$ 同时重标全部应力列。以下 $D=\lambda\partial_\lambda$，$A,C$ 为角型和联络，$T=iC$，$\mathcal V_A=\operatorname{Dom}\sqrt A$ 取含普通范数的图。用[指数波稿](../infinite/free.md)的
$$
    \phi(\lambda)=\sqrt2 e^{-\lambda},\qquad
    w+u=c/\lambda,\qquad c=\sqrt{\pi/2}\,d,
    \qquad k=\lim(A-1/4)c_h,\quad l=\lim T c_h .
$$
$u,w$ 都是该稿的真长度波，区别于大写的换轴波 $U$。有
$$
 \begin{gathered}
       \|k\|_{\mathcal V_A^*}+\|l\|_{\mathcal V_A^*}
          +\|w\|_2+\|D w\|_2+\|D^2w\|_2
                 +\|\lambda^2 u\|_{\mathcal V}\lesssim1 .          \tag{3}
 \end{gathered}
$$
除末项外，按[统一扣除上盖 (3)](source.md#剪切项的统一上盖)的证明及其中已用的一维右逆即可。末项的底空间范数也由同一右逆给出。质量部分可按下节的配对在零阶取得。

令 $p=e^s$，$V_p f(\lambda)=p f(p\lambda)$，$w(s)=V_p w$，$u(s)=V_p u$，$H_p=\mathsf M^2+p^2$，
$$
       K(s)=p\phi(p\lambda)\big(k+(1+2p\lambda)l\big).
$$
仍取正实 $p$。用[指数波 (2)](../infinite/free.md#结论)、[真实换轴](../balance/vector.md)及[角型消去 (5)](source.md#消去发散的指数项)得
$$
  \begin{aligned}
           H_p u(s)&=\lambda^{-2}K(s)
                                    &&\text{于开长度轴},\\
       U_p&=\tfrac12 p^2\lambda^2 u(s)-
          p^2 H_p^{-1}\big((1+2D) w(s)+K(s)/2\big)
                                    &&\text{于 }\mathcal V,\\
          2U_p&=p^2\lambda^2 u(s)+D(D-1)w(s)
                                    &&\text{于底空间}.
  \end{aligned}                                                     \tag{4}
$$
第二式在 $p=1$ 时，先取中心窗 $h$，将 $v_h=w_h+\phi c_h$ 代入换轴式，$z_h=u_h-\phi c_h$。两项中 $\phi c_h$ 的贡献相加正好是 $-H_1^{-1}\phi(k_h+(1+2\lambda)l_h)/2$，其中 $k_h=(A-1/4)c_h$、$l_h=T c_h$，另有 $-2 H_1^{-1}\dot h v_1\to0$。下节给 $K$ 的全图对偶估计，故可令 $h\to1$。第三式由[中心窗 (3)](../infinite/cutoff.md#输入和结论)的 $\mathcal Rv_h=\lambda^2 z_h+D(D-1)v_h$，因 $D(D-1)\phi=\lambda^2\phi$。三式再按伸缩换元即可，$V_p D=D V_p$，$V_p\mathsf M^2=p^{-2}\mathsf M^2 V_p$。

## 指数源项与零端

有绝对常数 $r,C>0$，使 $K(s)$ 在 $|s|<r$ 为 $\mathcal V^*$ 值全纯函数，范数至多 $C$。验证时先把 $K$ 限于长度环 $[R/2,2R]$ 的光滑分割。对固定角型对偶 $z$ 与标量波 $b(\lambda)$，若 $b$ 及一次 Euler 导数在该环受 $B_R$ 控制，则环上项的图对偶范数至多
$$
          C B_R R^{3/2}(1+R^{-1})\|z\|_{\mathcal V_A^*}.            \tag{5}
$$
这是 [08 角平均 (5)](../../20261211-ising-c4-08-even-spectrum/residue/angle.md#一份径向平均)同一估计。确实对图测试 $f$，用稍大环上的截断 $\chi_R$，$v(x)=\lambda^{-1/2}\chi_R f$，$x=\log\lambda$。则 $\|v\|_2\lesssim R^{-1}\|f\|_2$，对数闭型平方根为 $\|\mathsf M(\chi_R f)\|\lesssim(1+R^{-1})\|f\|_{\mathcal V}$。将 $v$ 与标量测试 $\lambda^{3/2}b$ 乘分割后积分，角图范数由 $\|\sqrt A a\|\le\sqrt{P(\xi)(a,a)}+|\xi|\|a\|$ 在 Fourier 侧和 Cauchy 控制，标量 $H^1(dx)$ 范数至多 $C R^{3/2}B_R$，即得 (5)。在小复盘内 $B_R\le C(1+R)^2e^{-c_0R}$，两端二幂和绝对收敛，去环截断给全纯性和上盖。零长度上按该收敛级数定义，不引入点支撑项。

在上节 $\phi c_h$ 的消去中，(5) 允许[低动量稿 (5)](source.md#消去发散的指数项)用于任意全图测试。为核对零端，先取固定 $h$，再给 $\lambda^2\phi c_h$ 乘双端光滑窗。去零端截断时，原波图误差趋零，因为 $\lambda^2\phi$ 二次消失，$c_h\in\mathcal V_A$。展开对数导数时，$[\delta,2\delta]$ 上的新底向量系数和角图对偶系数至多固定常数，一阶 Euler 导数也有相同上盖，因此由 (5) 误差趋零。大端用指数衰减。这个零端核验在对 $h$ 取极限前完成。

## 质量图的递推

在零点以 $s$ 求 Taylor 系数，以下下标 $n$ 均包含 $1/n!$，如 $w_n=(D+1)^n w/n!$。仅先使用[指数波稿末段](../infinite/free.md#与另一份右逆的衔接)的定性结论，给 $D^j w$、$\lambda D^j u$ 在角图中平方可积，$\lambda^2D^j u$ 在质量图中，$j$ 任意固定。后一条由该稿 $\|\mathsf M(\lambda g)\|\le\|\sqrt A g\|+\|(D+1/2)g\|$ 应用于 $g=\lambda D^j u$ 得出。因此可在 (4) 的每个指定空间求固定阶导数。记
$$
    a_n=\|\lambda^2u_n\|_{\mathcal V},\qquad b_n=\|w_n\|_2,
       \qquad e_n=\|U_n\|_{\mathcal V},
$$
此处 $U_n$ 表 $U_{e^s}$ 的第 $n$ 个 Taylor 系数，不表示动量为整数 $n$ 的波。由 (5) 有 $\|K_n\|_{\mathcal V^*}\le C_0^{n+1}$。

由 (4) 首式有 $H_1u_n=\lambda^{-2}K_n-\sum_{j=1}^n (2^j/j!)u_{n-j}$。取 $\lambda^4 u_n$ 与之配对得
$$
       a_n^2=4\|\lambda u_n\|_2^2+
          \Re\langle\lambda^2 u_n,K_n\rangle
         -\sum_{j=1}^n\frac{2^j}{j!}
                    \Re\langle\lambda^2u_n,\lambda^2u_{n-j}\rangle . \tag{6}
$$
严格地先取 $f=\chi\lambda^2$，在局部方程中用 $f^2 u_n$ 作测试。质量平方的二重对易子给 $\|f' u_n\|^2$，其余左边为 $\|f u_n\|_{\mathcal V}^2$。$\chi$ 为两端对数截断，趋一时由定性图估计知 $\chi\lambda^2 u_n,\chi^2\lambda^2 u_n$ 均在图中收敛，$f' u_n\to 2\lambda u_n$ 在底空间中收敛。故 (6) 只用了开长度轴上的方程。

$n=0$ 时 $\|\lambda u\|$ 由指数波的一维右逆亦有绝对上盖，代入 (6) 给 (3) 末项。$n\ge1$ 时 $u_n=-w_n$，故 $\|\lambda u_n\|^2\le a_n b_n$。于是
$$
          a_n\le 4 b_n+C_0^{n+1}+\sum_{j=1}^n\frac{2^j}{j!}a_{n-j}.
                                                                    \tag{7}
$$
在固定小复盘 $p^2H_p^{-1}:\mathcal V^*\to\mathcal V$ 由谱乘子直接得统一全纯上盖，$(1+2D)w_n=2(n+1)w_{n+1}-w_n$。故 (4) 后两式给某绝对常数 $C_1\ge C_0+1$，
$$
 \begin{aligned}
     e_n &\le C_1^{n+1}+\sum_{j=0}^n C_1^{j+1}
            \big(a_{n-j}+b_{n-j}+(n-j+1)b_{n-j+1}\big),\\
     (n+1)(n+2)b_{n+2}
          &\le 2e_n+\sum_{j=0}^n\frac{2^j}{j!}a_{n-j}
                           +3(n+1)b_{n+1}+2b_n .
 \end{aligned}                                                      \tag{8}
$$
第二行用 $D(D-1)=(D+1)^2-3(D+1)+2$。

取 $K_*>2 C_1$ 充分大。若 $b_j\le M K_*^j$ 对 $0\le j\le n+1$ 成立，$M\ge1$ 固定到足以覆盖 (3) 的初值，则 (7) 给 $a_j\le C_2 M K_*^j$ 于 $0\le j\le n$。确实卷积余量的相对和为 $e^{2/K_*}-1$，可小于一半。故 (8) 给 $e_n\le C_3 M(n+1)K_*^{n+1}$，继而 $b_{n+2}\le C_4 M K_*^{n+1}/(n+2)$，其中 $C_2,C_3,C_4$ 可取为独立于 $K_*$ 的绝对常数。令 $K_*\ge C_4$，归纳完成。吸收 $n+1$ 后得 (1)。定性实解析性由原导数稿给出，故 Taylor 级数确为所求延拓。

## 与角压力合用

再取[低动量稿 (6)](source.md#所需的二阶矩一致紧性)所用的角压力前提，则
$$
             \boxed{\qquad B\asymp\|d\|^2 .\qquad}                 \tag{9}
$$
若归一模型序列上 $B\to0$，则 $\|U_{e^s}\|_{\mathcal V}\lesssim\sqrt B$ 在固定实邻域一致成立，由 $\|N\|^2+J=2B$ 及伸缩直接得到。由 (1) 的二阶导数在该邻域的统一上盖，用固定步长差商再送步长趋零，得 $\partial_pU_p|_{p=1}\to0$ 于图空间。故[角振幅导数](score.md) $W$ 也在图中趋零，此时低动量稿 (6) 在 $b=1$ 给 $\liminf B\ge\pi^2/8$，矛盾。这个推论本身不需要自旋一筛。由 (1)–(2)、(9) 及[统一下界 (1)](lower.md)，
$$
      B\asymp J\asymp Q_*\asymp\|W\|_{\mathcal V}^2\asymp\|d\|^2 .
$$
因此无量纲位置在 $d$ 的角谱下满足 $\mathbb E|X|\ge c>0$，常数不依赖剪切谱系数。上述量同阶仍不推出它们为零。
