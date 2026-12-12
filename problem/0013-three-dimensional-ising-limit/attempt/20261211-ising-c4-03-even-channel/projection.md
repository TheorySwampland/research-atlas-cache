# 两个嵌套区域的实投影与一枚分开的流

ising-03，Lacia。2026-12-12 UTC。下列是标准代数的估计，目标是 07 [相切盘 (2)](../20261211-ising-c4-07-radial-comparison/cone/ball.md)中近端固定时的远端损失。只在两份实空间确有下述逼近时使用。这里没有用条件互信息的上界，也没有假定有限菱形的模群为几何流。

## 两份真空投影

设 $N\subset M$ 是 Hilbert 空间上的 von Neumann 代数，单位向量 $\Omega$ 各自循环分离。记
$$
       H(M)=\overline{M_{\rm sa}\Omega}^{\,\mathbb R},\qquad
       P_M=\operatorname{proj}_{H(M)}^{\mathbb R},
$$
同样定义 $P_N$ 等。$P_M$ 是实正交投影，区别于 Tomita 图第一块。内积第二槽线性。固定 $Y\in M'$，$\|Y\|\le1$，令
$$
       x=Y\Omega,\qquad p=P_M x,\qquad q=P_N x,\qquad
       d=\|p-q\|=(\|p\|^2-\|q\|^2)^{1/2}.
$$
则存在自伴收缩 $A\in M,\ B\in N$ 满足 $p=A\Omega,\ q=B\Omega$。且有绝对常数 $C$ 使
$$
 \boxed{\qquad
        \|(A^2-B^2)\Omega\|\le C\,\omega(d),\qquad
        \omega(t)=t[1+\log(1+|\log t|)]\quad(0<t\le1),
             \quad \omega(0)=0 .
     \qquad}                                                      \tag{1}
$$
两个代数无需分裂。此处双对数来自在一端截断模频率。

令 $J,\Delta$ 为 $M$ 的模数据。$Y_0=(Y+Y^*)/2$，有
$$
      p=P_M Y_0\Omega
        =\frac{2\sqrt\Delta}{1+\Delta}\,JY_0J\Omega .
                                                                  \tag{2}
$$
第一步因为 $iH(M')$ 是 $H(M)$ 的实正交补。为验证第二步，令 $w=JY_0J\Omega\in H(M)$。因 $Jw=\Delta^{1/2} w=Y_0\Omega$，要投影 $\Delta^{1/2}w$。$g(t)=1/\cosh(t/2)$ 实偶，故 $g(\log\Delta)w\in H(M)$。差
$(\sqrt\Delta-g(\log\Delta))w$ 属于 $iH(M')$，因为对 $f(\lambda)=\sqrt\lambda(\lambda-1)/(1+\lambda)$ 有 $f(1/\lambda)=-f(\lambda)/\lambda$，从而 $J\Delta^{-1/2} f(\Delta)w=-f(\Delta)w$。这里 $\lambda^{-1/2}f(\lambda)$ 有界，计算可用同时截于 $[1/n,n]$ 的谱再放开。式 (2) 得证。

函数 $g(t)$ 是概率密度 $1/\cosh(\pi s)$ 的 Fourier 变换，直接用 $r=e^{2\pi s}$ 后的 Beta 积分。于是可以取
$$
         A=\int_{\mathbb R}
             \Delta^{is}JY_0J\Delta^{-is}\frac{ds}{\cosh(\pi s)}
$$
作弱积分。$B$ 按 $N$ 的模数据同取。

取实光滑 $\chi$，在 $[-1,1]$ 为一，在 $[-2,2]$ 外为零。令 $T\ge2$。由 (2) 可取 $D_T\in M'$ 满足
$$
          \|p-D_T\Omega\|\le C e^{-T/2},\qquad
          \|D_T\|\le C(1+\log T).
                                                                  \tag{3}
$$
具体将 $m_T(t)=2\chi(t/T)/(1+e^t)$ 的 Fourier 逆核用于 $Y_0$ 的模轨道。作用在真空上即 $\chi((\log\Delta)/T)p$，误差用 (2) 的 $g$。核的一次范数由 $C\min(T,1/|s|,1/s^2)$ 积分控制，因 $m_T$ 的前两阶正阶导数均有一致一次范数。

现在
$$
 \begin{aligned}
       \|(A^2-B^2)\Omega\|
       &\le \|(A-B)p\|+\|B(p-q)\|\\
       &\le 2\|p-D_T\Omega\|+(\|D_T\|+1)d .
 \end{aligned}
$$
只用 $D_T$ 同时与 $A,B$ 对易。$d>0$ 取 $T=2+2|\log d|$，$d=0$ 送 $T\to\infty$，得到 (1)。

## 一枚流的两个分片

对任意 $j$ 令
$$
       I(h,j)=\langle h,Yj\rangle-\langle j,Yh\rangle,\qquad
       e_+=\operatorname{dist}(j,H(M)),\quad
       e_-=\operatorname{dist}(j,H(N')) .
$$
则
$$
 \boxed{\qquad
     |\Im I(q,j)|
        \le C\|j\|\omega(d)+3e_++e_- .
     \qquad}                                                      \tag{4}
$$
特别，若 $j$ 是一枚自伴流的正段作用在真空上，负段的真空向量接近 $-j$ 且属于 $H(N')$，则 $e_-$ 至多是全流的真空残量。若正段未全部落在 $M$ 内，$e_+$ 仍须另付。

事实上先取 $j=F\Omega,\ F=F^*\in M$。因 $Y$ 与 $F,A$ 对易，
$$
        I(p,j)=\langle [F,A]\Omega,x\rangle .
$$
$i[F,A]$ 自伴，故取虚部可将 $x$ 换为 $p$，再用 $F$ 自伴得
$$
              \Im I(p,j)=-\Im\langle j,A^2\Omega\rangle.
$$
对 $j\in H(M)$ 仍成立。对任意 $j$，将其换成 $P_M j$ 再还原，误差至多 $3e_+$。将 $A^2$ 换成 $B^2$ 用 (1)，而 $\Im\langle j,B^2\Omega\rangle$ 的模至多 $e_-$。最后 $I(p,j)-I(q,j)$ 的模至多 $2d\|j\|$。这证明 (4)。

若 $L$ 自伴，$x\in\operatorname{Dom}L$ 且
$|\langle q,Lx\rangle-I(q,j)|\le e_0$，则直接有
$$
       |\Im\langle p,Lx\rangle|
             \le e_0+d\|Lx\|+C\|j\|\omega(d)+3e_++e_- .
                                                                  \tag{5}
$$
左端是 $\|P_M e^{itL}x\|^2$ 在零处导数的绝对值之半。这里并未在 $p$ 上作用无界的 $L$。

## 对递增区间积分

若 $M_s$ 递增，$\Omega$ 对每份均循环分离，$s\in[0,2]$，且 $Y\in M_2'$，取 $M=M_s,\ N=M_{s-h}$，$0<h<1$。由投影的勾股式，
$$
         \int_1^2 d(s)^2\,ds\le h,\qquad
         \int_1^2 \omega(d(s))\,ds
                 \le C\sqrt h\,[1+\log(1+|\log h|)] .             \tag{6}
$$
第二式可直接在 (3) 后先统一取 $T=2+|\log h|$ 再积分，或在 $d\le\sqrt h$ 与补集分别估计。(4) 因而允许 $\|j_s\|=O(h^{-1/4})$，所得混合项为 $O(h^{1/4}(1+\log(1+|\log h|)))$。若只对每一对 $s-h,s$ 有同一个 $x$ 的两份投影和变化的 $Y_s\in M_s'$ 代表，$\|Y_s\|\le1$，也足够。

**限制。** [08 光面 (1)](../20261211-ising-c4-08-even-spectrum/ward/flux.md)极化后有 (5) 前的配对形式，须有同一楔的两侧代表及实际支撑余量。将尖锐截锥切到有限菱形时，两实空间的误差、真空波大小及 $e_0$ 不能从代数序一项直接读出。(6) 单用四分之一次幂也不足 07 的相切盘尾式。未得所需的条件信息损失率。
