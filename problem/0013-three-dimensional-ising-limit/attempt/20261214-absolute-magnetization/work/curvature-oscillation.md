# 任意长窗口上的相对斜率频谱与纯幂振幅误差

本页转回相对尺度 $t=\log R$。对任何固定非零实 Schwartz 窗 $f$ 和充分大的 $t$，写
$$
 Q_R(f)=E M_{1/R}(f)^2,\qquad
 q(t)=\log(e^t Q_{e^t}(f)),\qquad u(t)=-q'(t),\qquad
 F_a(t)=q(t)+a t .
$$
$e^{F_a(t)}=R^{1+a}Q_R(f)$ 是按纯幂重标后的方差。对 $T>0$ 写
$$
 B_T h(t)=\frac1T\int_{-T/2}^{T/2}h(t+v)\,dv.
$$
$B_Tu$ 正好是原格对数方差在倍率 $e^T$ 上的弦斜率减去一，斜率按衰减方向取正。以下接入[宽窗稿 (5)–(7)](curvature-wide.md#从动量比较到角向相对误差)，包括其中的 [Qiu 二点旋转输入](https://arxiv.org/pdf/2611.35889#page=3)。不用原格有界角误差估计，不需平方泡严格增长，也不需任一指数存在。式 (1) 对每个充分晚的原格窗口成立。式 (2) 的右端是原格读数的实际误差，未证明它趋零。式 (3)、(4)、(10) 各有单独的收敛假设。

## 三个上界

**每个真实窗口的振荡。** 在 $[A,A+L]$ 上，$L\ge1$，取
$$
 c_n=\frac1L\int_A^{A+L}u(t)e^{-2\pi i n(t-A)/L}\,dt,\qquad
 p=\min(1,\max(0,c_0/2)).
$$
对任意频率阈值 $\Omega>0$，
$$
 \boxed{\quad
 \left(\sum_{|2\pi n/L|\ge\Omega}|c_n|^2\right)^{1/2}
 \le\frac{\pi\Omega}{\sinh(\pi\Omega/2)}
           \sqrt{p(1-p)}+\frac C{\sqrt L}+o_A(1).
 \quad}                                                          \tag{1}
$$
余项对 $L,\Omega$ 一致。这个高频均方根界不预设周期性，也不把相隔很远的区间做总体平均。

**两条弦对瞬时量的控制。** 以下两个量都适用
$$
                  h=u,\qquad h=F_a .
$$
取两倍率 $r,s>1$，$T_1=\log r,T_2=\log s$，任给两个实数 $b_1,b_2$，置
$$
 E=\max_{i=1,2}\limsup_{t\to\infty}|B_{T_i}h(t)-b_i|.
$$
设 $0\le E\le1/2$。有 $|b_1-b_2|\le2E$，且
$$
 \boxed{
 \limsup_{t\to\infty}|h(t)-b_1|
 \ \le\
 \begin{cases}
 C_{r,s} E^{\pi^2/(\pi^2+T_1T_2)}\log(2/E),
       & r,s\text{ 为乘法独立的整数},\\
 C_{r,s} E\log^2(2/E),
       & T_2/T_1\text{ 为二次无理数}.
 \end{cases}}                                                     \tag{2}
$$
零处按连续延拓。二倍和三倍时幂次约为 $0.92837$。第二行例如可取 $r=2,s=2^{\sqrt2}$。用于 $F_a$ 时，输入是带号误差的原函数，因为
$$
 B_T F_a(t)= B_T F_a(t_0)-\int_{t_0}^t(B_Tu(v)-a)\,dv .
$$
尤其两条弦的带号积分各自有有限极限时，$R^{1+a}Q_R(f)$ 有严格正的有限极限。这里未要求绝对可积。

**一条弦尚能隐藏的周期振幅。** 若单独有 $B_Tu(t)\to a$，令 $\omega_n=2\pi n/T$，则
$$
 \boxed{\quad
 \limsup_{t\to\infty}|u(t)-a|
     \le 2\sum_{n\ge1}\frac{\omega_n}{\sinh(\pi\omega_n/2)}.
 \quad}                                                          \tag{3}
$$
二倍时右边小于 $2.38\times10^{-5}$，三倍时小于 $2.88\times10^{-3}$。对球高斯，上界分别可压到 $2.48\times10^{-7}$ 和 $2.64\times10^{-4}$，证明见[末节](#球高斯的进一步压缩)。若 $B_T F_a(t)\to b$，则
$$
 \limsup_{t\to\infty}|F_a(t)-b|
     \le 2\sum_{n\ge1}\frac1{\sinh(\pi\omega_n/2)}.                 \tag{4}
$$
两倍时小于 $2.63\times10^{-6}$。这些余量都非零，一条弦的假设也没有在临界模型上证明。

## 斜率是一个有界输入的卷积加整尾小量

由前引宽窗稿，存在正的 Stieltjes 函数 $W$ 满足
$$
 \widetilde q(t)=\log W(e^{2t}),\qquad q(t)=\widetilde q(t)+o(1).
$$
确实，$W(R^2)$ 是该稿 (7) 中的 $W_R$，即一个非负常数乘 $R^{-2}$ 加上对 $|\widehat f(p)|^2/(|p|^2+yR^2)$ 的固定正积分。$y=0$ 的部分为常数。我们要用
$$
 \boxed{\qquad
       \widetilde u=-\widetilde q'=K*\theta,\qquad
       K(t)=\operatorname{sech}^2 t,\quad 0\le\theta\le1,\qquad
       u=\widetilde u+o(1).
 \qquad}                                                         \tag{5}
$$

先取 $W(z)=c+\sum_{j=1}^N d_j/(z+\lambda_j)$，$c\ge0$，$d_j>0$，$0\le\lambda_1<\cdots<\lambda_N$。由极点间的严格单调性，零点为 $-\mu_j$，其中 $\lambda_j<\mu_j<\lambda_{j+1}$，末个 $\mu_N>\lambda_N$，$c=0$ 时把末个记成无穷。于是
$$
 -2z\frac{W'(z)}{W(z)}
   =\sum_j 2z\left(\frac1{z+\lambda_j}-\frac1{z+\mu_j}\right)
   =\int_\mathbb R K(t-v)\,
          \mathbf1_{\cup_j[\lambda_j,\mu_j]}(e^{2v})\,dv,\quad z=e^{2t}.
$$
最后一步换元 $x=e^{2v}$。一般 Stieltjes 测度按 $(1+\lambda)^{-1}$ 加权为有限测度，取有限原子逼近，$W,W'$ 在正半轴紧集上一致收敛。对指示函数取弱星子列即得 (5) 前半。纯常数情形取 $\theta=0$。

$|\widetilde q''|$ 有界，因为 $K'\in L^1$。另一方面，$Q_R(f)\asymp_f \chi_R/R^3$ 由[宽窗稿 (7) 的频带比较](curvature-wide.md#单一谱积分控制整条尾)。求一次、两次对数宽度导数只把测试换成 $(-3-x\cdot\nabla)^j f$，按[铺盒估计](absolute.md#格点输入与紧性)及 Cauchy 得 $|q''|\le C_f$。用步长 $\delta$ 的差商，导数差的上极限至多 $C_f\delta$。送 $\delta\downarrow0$，证明 (5) 末式。全程无须对 $o(1)$ 直接求导。

以 $\widehat K(\xi)=\int e^{-i\xi t}K(t)dt$ 为约定，
$$
            \widehat K(\xi)=\frac{\pi\xi}{\sinh(\pi\xi/2)}.         \tag{6}
$$
把实轴积分向上平移 $i\pi$ 即得，内部二阶极点 $i\pi/2$ 的留数为 $i\xi e^{\pi\xi/2}$，两侧直边趋零。零频取值为二。

## 任意窗口的截断误差

把 $\theta$ 在 $[A,A+L]$ 上的限制延为 $L$ 周期函数 $\theta_L$，令 $v_L=K*\theta_L$。在距两端较小距离为 $d$ 的点，$|v_L-\widetilde u|\le C e^{-2d}$。故 $u$ 与 $v_L$ 在窗口上的均方根差至多 $C/\sqrt L+o_A(1)$，均值差至多 $C/L+o_A(1)$。记 $\theta_L$ 均值为 $m$，则 $v_L$ 均值为 $2m$，$\theta_L$ 方差至多 $m(1-m)$。由 (6) 的频率单调性及周期 Parseval，$v_L$ 的高频均方根至多 $\widehat K(\Omega)\sqrt{m(1-m)}$。将 $m$ 换成 $p$ 只消耗 $O(L^{-1/2})+o_A(1)$。由此得到 (1)。

## 两个整数步差出一个短步

现在分别用 $\widetilde h=\widetilde u$ 或 $\widetilde h=\widetilde q+a t$。它们与对应 $h$ 的尾差趋零，导数有界，至多线性增长。由 $E<\infty$，任一固定宽度的均值在正尾有界，故 $\widetilde h$ 自己也在正尾有界。两次平均交换次序即得 $|b_1-b_2|\le2E$。若 $m,n$ 为正整数，$\delta=|mT_1-nT_2|>0$，则
$$
 \limsup_{t\to\infty}|B_\delta\widetilde h(t)-b_1|
                         \le C_{r,s}(m+n)E/\delta .                \tag{7}
$$
把两段从同一左端起的积分相减，各自在内部按 $T_i$ 分段。尾上极限对每一对固定 $m,n$ 都成立。

设 $N\ge2$，用频域光滑截止 $P(\xi)$，在 $|\xi|\le N$ 等于一，外部取零的起点稍后选择。均令 $0\le P\le1$ 且 $|P'|\le C$。写 $\check P$ 为逆 Fourier 变换。有
$$
 \|\widetilde h-\check P*\widetilde h\|_\infty
                 \le C (1+N)e^{-\pi N/2}.                         \tag{8}
$$
对 $\widetilde u$，高频部分由 $\theta$ 与乘子 $(1-P)\widehat K$ 的逆变换卷积给出。对 $\widetilde q+a t$，因导数为 $a-\widetilde u$，用 $-(1-P)\widehat K/(i\xi)$ 即可，零频邻域已消失。两乘子及其一阶导数在 $L^2$ 的范数由 (6) 上盖为右端量级。用 Cauchy 与 Plancherel 得 $\|\check g\|_1\le C(\|g\|_2+\|g'\|_2)$，证明 (8)。

当 $\delta(N+1)<2\pi$，可令 $P$ 在 $|\xi|\ge N+1$ 为零。定义
$$
     J(\xi)=P(\xi)\frac{\delta\xi/2}{\sin(\delta\xi/2)} .
$$
此时 $\check P*\widetilde h=\check J*B_\delta\widetilde h$，$\int\check J=1$。$\check J$ 迅速下降，负尾至多线性增长不影响正尾上极限。因此
$$
 \limsup|\widetilde h-b_1|
 \le C (1+N)e^{-\pi N/2}
           +C_{r,s}\|\check J\|_1(m+n)E/\delta .                  \tag{9}
$$
有两个可用的截止选择。

* 若 $\delta\le\pi/(2N)$，改用 $P(\xi)=P_0(\xi/N)$，$P_0$ 固定、支撑于 $[-2,2]$，在 $[-1,1]$ 为一。把频率除以 $N$ 后，$J$ 及一阶导数在固定区间上一致有界，故 $\|\check J\|_1\le C$。
* 若 $\pi/(2N)<\delta\le2\pi/(N+2)$，用截止到 $N+1$ 的第一种 $P$。在支撑内 $\delta|\xi|/2\le\pi-\pi/(N+2)$，乘子与导数均至多 $C(N+2)^2$，故 $\|\check J\|_1\le C(N+2)^3$。

取 $M=\lceil T_1(N+2)/(2\pi)\rceil$。将 $0,T_2/T_1,\ldots,M T_2/T_1$ 的小数部分放入 $M$ 个等长区间，得 $1\le n\le M$，$m$ 为相应整数，$\delta\le T_1/M\le2\pi/(N+2)$。取 $N$ 足够大则 $m\ge1$。对乘法独立整数 $r,s$，由 $|r^m-s^n|\ge1$ 得
$$
 \delta\ge e^{-\max(m T_1,n T_2)}
       \ge c_{r,s} e^{-\lambda N},\qquad \lambda=T_1T_2/(2\pi).
$$
因此 (9) 末项至多 $C_{r,s}(1+N)e^{\lambda N} E$。第二种截止时只需用 $\delta^{-1}\le C N$，固定次幂可由指数吸收。取 $N=\log(1/E)/(\pi/2+\lambda)$，得 (2) 首行。

若 $T_2/T_1$ 为二次无理数，改取 $M=\lceil 2T_1 N/\pi\rceil$，则总可用第一种截止且 $\delta\ge c_{r,s}/N$。此下界由其整系数二次多项式在 $m/n$ 处的绝对值至少 $1/n^2$，再提取另一个有界根因子即得。此时 (9) 末项至多 $C_{r,s} N^2 E$，取 $N=2\log(1/E)/\pi$ 即得 (2) 次行。两处 $N$ 可设固定下限，$E=0$ 时直接送 $N\to\infty$。

## 一条弦的残余

若 $B_Tu\to a$，从任意 $t_j\to\infty$ 出发，将 $\theta(t_j+\cdot)$ 弱星取列，(5) 给 $u(t_j+\cdot)$ 在紧区间上一致趋向 $U=K*\Theta$。$B_TU=a$，故 $U$ 是均值为 $a$ 的 $T$ 周期函数。将 $\Theta$ 的前 $N$ 个整周期平移取平均后再取弱星极限，可使 $\Theta$ 本身也 $T$ 周期，仍在 $[0,1]$ 且卷积不变。其非零 Fourier 系数绝对值至多 $1/\pi$，因为转到实部为正后，最多保留余弦的正半波。由 (6) 直接得 (3)。

若 $B_T F_a\to b$，同样取列，由 $F_a'=a-u$、尾有界性得到周期极限 $F$，且 $F'=a-U$，周期均值为 $b$。非零频率多除一个 $\omega_n$，得 (4)。

## 球高斯的进一步压缩

取 $p(x)=(4\pi)^{-3/2}e^{-|x|^2/4}$。若 $B_Tu\to a$，在上一节任一平移极限上，
$$
 V(t)=\exp\left(at-\int_0^t U(v)\,dv\right)
$$
是严格正的 $T$ 周期函数。$a\in[0,2]$，端点由 $0\le U\le2$ 迫使 $U$ 恒定。只需处理 $0<a<2$。

由于 $|\widehat p(k)|^2=e^{-2|k|^2}$，宽窗稿的 $W$ 是 $z^{-1}$ 项加以下关于质量 $c\ge0$ 的正混合
$$
                \Phi(c\sqrt z)=\int_0^\infty
                         \frac{r^2 e^{-2r^2}}{r^2+c^2z}\,dr .
$$
在 $t_j$ 处按各分量对 $W(e^{2t_j})$ 的贡献取概率，并把质量改记为 $c e^{t_j}$，把 $z^{-1}$ 项放到无穷点。沿进一步子列在 $[0,\infty]$ 上弱收敛到概率 $\mu$。因 $\Phi(c e^t)/\Phi(c)$ 在两端连续延拓为 $1,e^{-2t}$，得
$$
                V(t)=\int e^{at}\frac{\Phi(c e^t)}{\Phi(c)}\,\mu(dc).
$$
周期有界性排除两端原子。写 $y=-\log c$，则 $V=H_a*\nu$，其中 $H_a(v)=e^{av}\Phi(e^v)$，$\nu$ 是把 $\mu$ 换元后乘 $e^{ay}/\Phi(e^{-y})$ 所得的正测度。$H_a$ 两端指数下降且在单位区间有正下界，故 $\nu$ 在所有单位区间上质量一致有界。与前节同样取整周期平移平均再取模糊极限，得到周期的 $\nu$，卷积不变。指数尾与单位区间质量上界保证可传极限。

记 $V_n$ 为 $V$ 的归一 Fourier 系数。周期正测度的每个系数绝对值不超过零频，故
$$
 \frac{|V_n|}{V_0}
 \le\frac{|\widehat H_a(\omega_n)|}{\widehat H_a(0)}
 =\frac{\sin(\pi a/2)}{|\sin(\pi(a-i\omega_n)/2)|}
    \frac{|\Gamma((1+a-i\omega_n)/2)|}{\Gamma((1+a)/2)}
 \le D_n:=\frac{\sqrt{1+\omega_n^2}}{\cosh(\pi\omega_n/2)^{3/2}} .
$$
等式先在 $\Phi$ 中作 $e^v=r x$ 换元，分别用 $\int_0^\infty x^{z-1}/(1+x^2)\,dx=\pi/[2\sin(\pi z/2)]$ 和高斯矩。末步第一因子至多 $1/\cosh(\pi\omega_n/2)$。对第二因子，$\left|\Gamma(s+ix)/\Gamma(s)\right|^2=\prod_{j\ge0}(1+x^2/(s+j)^2)^{-1}$ 随 $s>0$ 递增。在 $s=3/2$ 用递推及反射公式得到余下因子。

于是 $2\sum_{n\ge1}D_n<1$ 时有
$$
 \boxed{\qquad
 \limsup_{t\to\infty}|u(t)-a|
    \le \frac{2\sum_{n\ge1}\omega_n D_n}{1-2\sum_{n\ge1}D_n}.
 \qquad}                                                         \tag{10}
$$
这由 $U-a=-V'/V$ 直接得出。二倍、三倍的数值上界可用
$D_n\le2^{3/2}n\sqrt{1+\omega_1^2}\, e^{-3\pi n\omega_1/4}$
后分别求 $\sum n x^n$ 和 $\sum n^2 x^n$。式 (3)–(4) 的数值同样只需等比级数。由于球窗本身在对数尺度上有平滑作用，这些振幅上界只约束所测二点量，不能直接当作全场律距离。
