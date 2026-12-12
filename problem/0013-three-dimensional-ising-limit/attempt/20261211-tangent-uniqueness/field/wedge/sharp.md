# 虚度实射线的解析界能否单独改进

**抽象反测。** 取 t16x [复参数带 (H)–(1)](../../../20261211-ising-kac-fold/generator/lens.md) 的记号。下述模型有严格伸缩协变、全频率的 (H)、交换的无原子正位置概率、精确零源接触和二次长度图界。对虚度比 $0<d<1$，该稿的指数恰为本模型的最佳幂次上确界。故要越过参数门槛须用额外性质。末节指出它违反实际候选中的内部质量双对易式。**模型只反测列出的接口，不是 Ising 切线，也不反测 C。**

## 结论

任取 $0<\delta<1/4,\ 0<\eta<1/20$。令 $s=m^2$，单磁谱 $d\rho=s^{\delta-1}ds/2$。有 Hilbert 空间 $\mathcal K$、非负质量 $M$、交织 $m,M$ 的等距嵌入 $J:L^2(d\rho)\to\mathcal K$ 和一份交换的算子值概率 $\mu$。$\mu$ 关于原点对称，绝对连续。写
$$
 \Phi=J1,\qquad P_t=\mathbf1_{M\le t},\qquad
 A_q=\mu(\cos(qx)),\qquad
 f_{q,d}(s)=(s/q^2+d)^{-1},\qquad W_{q,d}=A_qJ f_{q,d}.
$$
$M$ 谱绝对连续，$\|P_t\Phi\|=t^\delta/\sqrt{2\delta}$。$q>0$ 任意。对所有 $d>0$ 有有界于紧集的实数 $c(d)$。若 $d\ge1$，则
$$
 \|P_t(W_{q,d}-c(d)\Phi)\|
       \lesssim_d t^\delta(t/q)^\eta,\qquad 0<t\le q .              \tag{1}
$$
若 $0<d<1$，置
$$
 u_d=2\arccos\sqrt d/\pi,\qquad
 \epsilon_d=\eta-(\delta+\eta)u_d .
$$
当 $t/q\downarrow0$ 时，
$$
 \boxed{\quad
  \frac{\inf_{b\in\mathbb C}\|P_t(W_{q,d}-b\Phi)\|}{t^\delta}
 \ \asymp_d\
  \frac{\|P_t(W_{q,d}-c(d)\Phi)\|}{t^\delta}
 \ \asymp_d\ (t/q)^{\epsilon_d}
                    e^{-\sqrt{\log(q/t)}} .
 \quad}                                                           \tag{2}
$$
在 $d=\cos^2(\pi\eta/(2(\eta+\delta)))$ 只能得次幂以下的小量。在其下方，最优投影误差除以磁单位后发散。即使每个 $d>0$ 的磁分量都有二次余量也如此。这里丢失的是别的质量通道。

## 一列实 Stieltjes 密度

设 $a=\delta+\eta,\ \tau_n=2an/\pi$，$n=1,2,\dots$。在 $d\notin(-\infty,0]$ 取
$$
 H_n(d)= e^{-an-\sqrt n}
       \cosh(\tau_n\arccos\sqrt d)\,
       \exp(-d^{1/4}-d^{-1/4}).                                    \tag{3}
$$
从 $0<d<1$ 出发。$\cosh$ 的偶性消去 $d=1$ 处的分支。$0\le\Re\arccos\sqrt d\le\pi/2$ 取作两侧的范围。边值 $\arccos\sqrt{-s+\mathrm i0}=\pi/2-\mathrm i\operatorname{arsinh}\sqrt s$。由此在两端绕小圆及大圆的积分都消失，沿割线的 Cauchy 公式给
$$
 H_n(d)=\int \frac{\psi_n(s)}{s+d}\,d\rho(s),\qquad
 \psi_n(s)=-\frac2\pi s^{1-\delta}\Im H_n(-s+\mathrm i0).
                                                                    \tag{4}
$$
令 $d\to+\infty$，有 $\int\psi_n\,d\rho=0$。实函数 $\Psi_n(y)=e^{\delta y}\psi_n(e^{2y})$ 及其任意固定阶导数，比任意 $e^{-C y^2}$ 衰减都快，常数可取 $O_C((1+n)^k e^{-\sqrt n})$，$k$ 依所用导数阶。确实边界上 $\cosh$ 乘 $e^{-an}$ 后是两枚有界相位之和，剩下最后一个因子以 $\exp[-c(e^{y/2}+e^{-y/2})]$ 衰减。还有
$$
                     \int e^{\delta y}\Psi_n(y)\,dy=0.
$$
在 $d\ge1$ 上，$|H_n(d)|\le e^{-an-\sqrt n}$。在 $0<d<1$ 上，$H_n(d)\asymp_d e^{-a(1-u_d)n-\sqrt n}$。

## 把磁源放入各尺度

以 $y=\log m$ 将 $f$ 酉换成 $F(y)=e^{\delta y}f(e^{2y})$。在 $L^2(dy)$ 上置
$$
 BF(y)=F(y)-2\delta\int_{-\infty}^y e^{-\delta(y-z)}F(z)\,dz.
$$
这是实酉，Fourier 乘子为 $(\mathrm i p-\delta)/(\mathrm i p+\delta)$。其积分式把形式上的 $e^{\delta y}$ 送到零。对 $F_d(y)=e^{\delta y}/(e^{2y}+d)$ 写 $G_d=BF_d$，则
$$
 |G_d(y)|\lesssim_d
  \min(e^{(\delta+2)y},e^{-\delta y}).                             \tag{5}
$$
左端由先减去 $d^{-1}e^{\delta y}$ 得到，右端用 $e^{\delta y}F_d$ 可积。因 (4) 后的零矩，$B\Psi_n$ 的衰减仍与 $\Psi_n$ 相同，右尾将积分改从 $y$ 至正无穷即可。

取 $L^2$ 单位高斯 $\chi(r)>0$，令 $\mathcal H=L^2(dr)\oplus\ell^2(\mathbb N)$。先将磁波嵌入 $L^2(d\lambda;\mathcal H)$ 的第一分量，
$$
             F\longmapsto \big(\chi(r)BF(\lambda+r),0\big).         \tag{6}
$$
以 $y=\lambda+r$ 作变量即见等距。下面将 $\lambda$ 当作对数质量尺度。目标是让第一分量在 $\lambda$ 的局部读数沿非磁的第 $n$ 道出现 $H_n(d)$。

## 一份交换概率

下用内积第二槽线性。取非零偶实窗 $\zeta\in C_c^\infty(\{1/2<|\xi|<2\})$。对 $\xi\ne0$ 取算子 $T_\xi:L^2(dr)\to\ell^2$，
$$
 (T_\xi g)_n=\zeta(\xi)
     \left\langle \frac{(B\Psi_n)(\,\cdot-\log|\xi|)}{\chi},
                        g\right\rangle .
$$
按前述快降，这是偶实的 Hilbert–Schmidt 范数光滑紧支函数。令 $K(u)$ 为
$\left(\begin{smallmatrix}0&T_\xi^*\\T_\xi&0\end{smallmatrix}\right)$ 的逆 Fourier 变换，按 $\widehat K(\xi)=\int e^{\mathrm i\xi u}K(u)\,du$ 归一。$K$ 偶实自伴、快降、积分为零。取偶概率密度 $p(u)$，使 $p(u)\ge2b\|K(u)\|$ 对某个 $b>0$ 成立，且有全部多项式矩。可将 $\|K(u)\|+e^{-u^2}$ 归一化。于是
$$
 Q(u)=p(u)I+bK(u)\ge0,\qquad
 U:\mathcal H\to\mathcal L=L^2(du;\mathcal H),\quad
 Uh=Q(u)^{1/2}h
$$
为正密度与等距嵌入。置 $\mathcal K=L^2(d\lambda;\mathcal L)$，$J$ 为 (6) 后逐 $\lambda$ 用 $U$。在 $(\lambda,u)$ 纤维上，$\mu$ 为 $e^{-\lambda}(\pm u+Z)$ 的概率分布，其中两符号等权，$Z$ 为独立中心正态，方差二。按乘法表示即有交换性、无原子和零均值。在该层
$$
 A_q=e^{-\xi^2}\cos(\xi u),\quad \xi=qe^{-\lambda},\qquad
 U^* A_q U=e^{-\xi^2}
 \left[\widehat p(\xi)I+
  b\begin{pmatrix}0&T_\xi^*\\ T_\xi&0\end{pmatrix}\right].          \tag{7}
$$
这里用 $U$ 是为在扩大空间上保留交换性。下文计算也包括 $U\mathcal H$ 正交补的全部低质量输出。

## 质量与伸缩

在 $\mathcal K$ 正交分解中如下指定 $M$。

1. 在逐层 $U\mathcal H$ 内的 $L^2(dr)$ 部分，改写成 $L^2(dy\,dr)$。沿 $\chi(r)$ 的磁分量用 $B m B^*$，即经 (6) 拉回为原磁质量 $m=e^y$。沿 $\chi^\perp$ 的分量用乘法 $e^y$。
2. 在逐层 $U\mathcal H$ 内的 $\ell^2$ 部分，第 $n$ 道用 $e^{\lambda-n}$。
3. 在逐层 $(U\mathcal H)^\perp$ 用 $e^\lambda$。

故 $M$ 绝对连续。令 $D_h$ 将 $\lambda$ 平移 $h$，作用为取 $\lambda-h$ 的值。它在磁通道平移 $y$ 同样的量，且
$$
 D_h^* M D_h=e^h M,\qquad
 D_h^* A_qD_h=A_{qe^{-h}},\qquad
 Jf_{q,d}=q^\delta D_{\log q}Jf_{1,d}.
$$
所以只须证明 $q=1$。

## 各输出道

第一项的 $\chi$ 分量拉回磁坐标为 $B^*(a_0 G_d)$，其中
$$
 a_0(y)=\int|\chi(r)|^2
  e^{-e^{2(r-y)}}\widehat p(e^{r-y})\,dr .
$$
由 (5) 及 $B^*$ 的积分方向，有
$$
 B^*(a_0G_d)(y)=c(d)e^{\delta y}+O_d(e^{(\delta+2)y})
 \quad(y\le0),\qquad
 c(d)=-2\delta\int_{\mathbb R} e^{-\delta y}a_0(y)G_d(y)\,dy .
$$
第一项的 $\chi^\perp$ 分量逐 $y$ 范数至多 $|G_d(y)|$，第三项逐 $\lambda$ 范数至多 $e^{-e^{-2\lambda}}\|(\chi G_d(\lambda+\cdot),0)\|_{\mathcal H}$。故这两项及磁余项在 $M\le t\le1$ 的合计为 $O_d(t^{\delta+2})$。

剩下第二项。此时 $\log\xi=-\lambda$，由 (4)、(6)、(7)，第 $n$ 道的输出恰为
$$
 b e^{-e^{-2\lambda}}\zeta(e^{-\lambda})
       \langle B\Psi_n,G_d\rangle
       =b e^{-e^{-2\lambda}}\zeta(e^{-\lambda})H_n(d).
$$
这个 $\lambda$ 窗固定且非零。写 $N=\log(1/t)$，取 $M\le t$ 恰为 $n\ge N+\lambda$。所以平方范数夹在 $\sum_{n\ge N+C}|H_n(d)|^2$ 和 $\sum_{n\ge N-C}|H_n(d)|^2$ 的正常数倍之间。代入 (4) 后的界即得 (1)、(2)，下盖因这一道永远正交于原磁通道。

## 接触和缺失的条件

令 $\Lambda^2=\mu(x^2)=e^{-2\lambda}(u^2+2)$。由 $Q(u)\le 2p(u)I$、$p$ 的矩、(5) 及伸缩，
$$
 0<\|\Lambda^2J f_{\ell,d}\|\asymp_d \ell^{\delta-2},\qquad
 \|(A_q-I)J f_{\ell,d}\|\le(q^2/2)\|\Lambda^2J f_{\ell,d}\| .
$$
在固定 $q$ 时令 $\ell\to\infty$，这给出 $(A_q-I)\Phi=0$ 的预解逼近版，余项在全空间范数中趋零。特别在 $\ell\ge q$ 还保留了相对磁单位的二次阶数。

然而 $\mu(\sin(qx))=0$ 恒成立，故它与 $M^2$ 的双对易子为零。实际候选的[内部质量双对易式](../../../20261211-conformal-locality/midpoint/arc.md)要求一半双对易子等于 $q^2(\mu(\cos^2(qx))-A_q^2)$。后者逐纤维严格为正，因高斯平滑后仍有正方差。这直接区分两种情形。本文没有检验完整楔网、实时间局域性及其余物理输入。继续改进 (1) 时可优先利用质量与位置的关系，单靠解析延拓及上述交换和伸缩条件已经达到幂次边界。
