# 异侧通量的共形对照与对角项

沿用[磁权热配对 (1)–(5)](thermal.md)的坐标和符号。下文先对一份明确指定的共形三点核作检验，不把共形性作为原格输入。第二节只用热配对的正定性和一份所列的有限性前提。

## 共形三点

附加模型为三维共形标量的常规无迹应力三点形状，标量二点归一为 $r^{-2d}$。具体在 $T_{vv}(0,v,X)$ 插入处定义
$$
 \begin{aligned}
      A_v&=(X-y)^2-2s(v-\epsilon),&
      C_v&=(X-z)^2+2t(v+\epsilon),\\
      U&=t A_v+s C_v
                =t(X-y)^2+s(X-z)^2+4\epsilon st ,\\
      T(v,X)
        &=\frac{3d}{8\pi}\, r^{1-2d}
                U^2(A_v-i0)^{-5/2}(C_v-i0)^{-5/2}.
 \end{aligned}
$$
取积的两个边界值由 Wightman 次序 $C,T,A$ 给出，正能量真空波的 $A$ 腿加正虚时间，$C$ 腿共轭。两个奇点分开，因为 $U>0$。$U^2$ 也可由无迹三点中两个零指标的收缩 $(-s/A_v-t/C_v)^2$ 得出。常数以 $F=1$ 的平移校准。

积分后密度为
$$
 \boxed{\quad
     \mathcal K_\epsilon(s,t;y,z;X)
         :=\frac1i\int_{\mathbb R}T(v,X)\,dv
          =\frac{4d}{\pi}\,
                 \frac{r^{1-2d}(st)^{3/2}}{U^2} .
       \quad}                                                       \tag{1}
$$
确实，先在 $A_v,C_v$ 中各减 $i\eta$，$\eta>0$。用
$$
 (x-i\eta)^{-5/2}
       =\frac{e^{5\pi i/4}}{\Gamma(5/2)}
               \int_0^\infty l^{3/2}e^{-ilx-\eta l}\,dl .
$$
对 $v$ 作积分取 $2\pi\delta(2sl-2tl')$，可先加宽 Gaussian 窗再按连续衰减的频率卷积取极限。令 $l'=sl/t$ 后余下 $\int l^3e^{-il U/t-\eta(1+s/t)l}dl$ 在 $\eta\downarrow0$ 得 $6t^4/U^4$。两个相位相乘为 $i$，系数 $6\pi/\Gamma(5/2)^2=32/3$。这正给 (1)，且 $v$ 远端衰减可积。

写 $U=L[(X-Y_0)^2+\theta r^2]$，(1) 在[热配对式 (1)](thermal.md)中的标准化测度为
$$
               d\nu_w(x)=
                 \frac{2\theta^{3/2}}{\pi(x^2+\theta)^2}\,dx ,
 \qquad
       \widehat\nu_w(q)=(1+\sqrt\theta |q|)e^{-\sqrt\theta |q|}.
                                                                    \tag{2}
$$
Fourier 式可对 $(x^2+\theta)^{-1}$ 的变换求 $\theta$ 导数。总质量一、二次矩 $\theta$，故 $F=1$ 的通量为 $2d L r^{-2d-2}$，$F=X^2$ 的通量为 $2d r^{-2d-2}(ty^2+sz^2+4\epsilon st)$，核对 $P=0$。特别当 $\epsilon=0$，$s+t=1$，非负非零紧支 $F$ 在 $y$ 附近为零时，
$$
    \partial_s^2\mathcal K_0^F(s,1-s;y,z)\big|_{s=1/2}
     =-\frac{6d}{\pi}|y-z|^{1-2d}
           \left(\int\frac{F(X)}{(X-y)^4}\,dX+O(|y-z|)\right).
                                                                    \tag{3}
$$
这里 $\partial_s$ 沿 $s+t=1$，用 $[s(1-s)]^{3/2}$ 的中点二阶导数 $-3/2$。因为 $1-2d<0$，右端发散。此例没有额外的对角支撑分布，因为在上述横向正余量内，$r^{1-2d}\le |y-z|^{1-2d}$ 局部可积，$U$ 还有固定正下界。即使排除了支在 $y=z$ 的分布，依然有 (3) 的发散。

## 正定核能给的切口符号

固定非负紧支光滑 $F$，横窗在开区间 $I$ 上，$\bar I$ 与 $\operatorname{supp}F$ 分开。作以下有限性假设。设 (3) 号热配对即[热配对稿 (3)](thermal.md)中的核在 $\epsilon\downarrow0$ 时，在 $s,t>0$、$y,z\in I$ 内有分布极限，且极限为按离对角式 (1) 的局部可积延拓。只须假设分布极限存在并满足下述一次齐次性，余下结论也成立。

对实 $\varphi\in C_c^\infty(I)$，令 $K_\varphi(s,t)$ 为极限对 $\varphi(y)\varphi(z)$ 的积分。它在 $(0,\infty)$ 上是正定分布核，由 (3) 号热配对在正 $\epsilon$ 时的 Gram 式直接取极限。又
$$
         K_\varphi(\lambda s,\lambda t)
                              =\lambda K_\varphi(s,t),\quad\lambda>0 ,
$$
由未取极限时 $\epsilon$ 变为 $\lambda\epsilon$ 的式 (1) 也可得。取 $s=e^x,\ t=e^y$，移去 $\sqrt{st}$，所得平移不变正定分布核是 $V_\varphi(x-y)$。故按正定分布的 Fourier 表示，有非负缓增测度 $d\omega_\varphi$ 使
$$
              K_\varphi(s,t)=\sqrt{st}
                      \int e^{i\xi\log(s/t)}\,d\omega_\varphi(\xi)
$$
按分布成立。这里是平滑换坐标后的分布取值，正性在每个紧集由 Jacobian 作为两因子相乘而保持。若 $K_\varphi$ 连续且在 $s=t=1/2$ 可沿 $s+t=1$ 作二阶导，则
$$
     -\left.\frac{d^2}{dw^2}K_\varphi(w,1-w)\right|_{w=1/2}
          =8\int(\tfrac14+\xi^2)\,d\omega_\varphi(\xi)\ge0 .         \tag{4}
$$
确实，连续时测度有限。采用 $V_\varphi(0)-\Re V_\varphi(x)$ 除以 $x^2$ 的上盖，Fatou 引理给有限二次矩，再在积分下求导。

一般地，$g\in C_c^\infty(\mathbb R)$ 为实，$\tilde g(x)=g(-x)$，置
$$
      w_0(w)=\sqrt{w(1-w)}\,
                  (g*\tilde g)(\log(w/(1-w))) .
$$
则有无需点值的式子
$$
      -\int_0^1 w_0(w)\,\frac{d^2}{dw^2}K_\varphi(w,1-w)\,dw
                   =\int(\tfrac14+\xi^2)|\widehat g(\xi)|^2
                                             \,d\omega_\varphi(\xi)\ge0 .
                                                                    \tag{5}
$$
限制 $s+t=1$ 用齐次分解定义。计算用
$$
    -\frac{d^2}{dw^2}\left(\sqrt{\theta}e^{i\xi\log(w/(1-w))}\right)
         =(\tfrac14+\xi^2)\theta^{-3/2}
                                   e^{i\xi\log(w/(1-w))},
   \qquad dw=\theta\,d\log(w/(1-w)).
$$
因此 (4)–(5) 给横窗二次型的非负性，但 (3) 说明即使共形也不能由对角趋零再用 Cauchy 不等式。还应注意，$F=X^2$ 与横窗无法保持这里的正余量，且 [热配对式 (5)](thermal.md)的 $|y-z|^{-2d}$ 在对角已不可积。不能将 (5) 无条件用于整条二次横权。
