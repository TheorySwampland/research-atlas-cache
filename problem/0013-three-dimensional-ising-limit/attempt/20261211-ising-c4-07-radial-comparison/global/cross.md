# 迹到剪切的二阶位置矩

本端 ising-c4-07，Lacia。沿用[整锥等号的压缩 (1)–(2)](kernel.md)、[完整向量式 (3)](../../20261211-ising-c4-02-entropy/balance/vector.md)、[正长度常波](../../20261211-ising-c4-08-even-spectrum/tail.md)及其候选前提。仍设 $A>0$，$K_*=0$。定义
$$
 \begin{aligned}
  &m=1-18c+2a,\qquad n=-6c-2a,\qquad h=m-2n=1-6(c-a),\\
  &f_q(M)=q^2/(M^2+q^2),\qquad
               \nu(q)=1-G(e^{iqx}),\qquad
   Z^\ell=J_\ell1=-2 Z\quad(\Lambda>0).
 \end{aligned}
$$
其中 $a,c$ 是位置压缩的系数，$h$ 此处只表示一个实数。则
$$
 \boxed{\begin{aligned}
   J_\ell^*\nu(q)Z^\ell
       &= A\big(m f_q-2n f_q(1-f_q)\big),\\
   J_\ell^*\kappa J_t&= A M^{-2}(-h-n M\partial_M),\\
   \langle Z,\nu(1)Z\rangle&=\frac{\pi A}{8}(m-n)>0 .
 \end{aligned}}                                                     \tag{1}
$$
第二式先对 $C_c^\infty(0,\infty)$，还可在 $-\partial_M^2+2/M^2$ 的图上作强延拓。取反射奇的 $J_w$ 时同样的压缩为零。并未假定 $\kappa$ 保持任何一份应力谱的像。

## 参考长度上的常波

写 $\sigma=\sqrt{\pi/2}$。以偶光滑紧支余弦原像的质量窗 $H(\epsilon M)$ 近似常数，$H(0)=1$。其三半阶变换 $F_\epsilon=\mathcal H[H(\epsilon M)]$ 在 $r>C\epsilon$ 恰为 $\sigma/r$，在小段为 $O(1/\epsilon)$。由 $\mathcal H\mathcal C=P-I$，$P$ 为 Hardy 平均，或从三半阶核直接积分得到。故 $|F_\epsilon|+|TF_\epsilon|\le C/r$，两者逐点趋 $\sigma/r$。左边 $\nu(q)J_\ell H(\epsilon M)$ 的通常二次极限是 $\nu(q)Z^\ell$，因 $\nu(q)=O_q(\Lambda^2)$ 且只在短长度上有差，用[截锥尾](../../20261211-ising-c4-08-even-spectrum/tail.md)及同一余弦近似即可。

取 $g(x)=1-\cos(qx)$。对 $R^*\nu(q)R$，奇部因反射为零。用[位置压缩 (1)](kernel.md)，$p_r(g),w_r(g)$ 均由 $C_q\min(1,r^2)$ 上盖，故可按通常二次范数传到 $F_\epsilon\to\sigma/r$ 的极限。$T^*f(r)=r^{-1}\int_0^r f(s)ds$。因此
$$
    A^{-1}\mathcal H J_\ell^*\nu(q)Z^\ell(r)
       =\frac{\sigma}{r}\left[p_r(g)+
                                   \int_0^r w_s(g)\frac{ds}{s}\right].
$$
对 $g$ 允许先按 $x$ 积分，近零用二阶矩支配。若 $w_s(x)=s^{-1}w_1(x/s)$，则
$$
 \int_0^r w_s(x)\frac{ds}{s}
           =-\frac1{|x|}\int_0^{|x|/r} w_1(t)\,dt,\qquad
 \int_0^v w_1(t)dt
           =\frac{48}{\pi}\frac{cv-av^3/3}{(1+v^2)^3}.
$$
第一式只在 $x\ne0$ 使用，利用 $\int_0^\infty w_1=0$。特别不能先将 $g$ 分成两个不在零点消失的项并各自换序。上面方括号给出的无量纲密度为
$$
     p_1(t)-t^{-1}\int_0^t w_1(l)dl
                  =\frac{2}{\pi}\frac{1-24c+(1+8a)t^2}{(1+t^2)^3}.
$$
以 $z=|q|r$ 记特征函数变量，它的 Fourier 变换为 $(m(1+z)+n z^2)e^{-z}$。直接对 $1/(t^2+\lambda^2)$ 的 Fourier 变换 $\pi e^{-\lambda z}/\lambda$ 作两次参数微分即可。故
$$
     A^{-1}\mathcal H J_\ell^*\nu(q)Z^\ell(r)
          =\frac{\sigma}{r}
              \big[m(1-(1+z)e^{-z})-n z^2 e^{-z}\big].
$$
第一项等于 $m\mathcal H f_q$，第二项对 $\mathcal H$ 反变换用 $\mathcal H[\sigma r e^{-|q|r}]=2M^2/(M^2+q^2)^2$。这给 (1) 第一式。

取 $q=1$ 后再在左边配 $H(\epsilon M)$。由第一式的右边一次可积及 $\int f_1=\pi/2,\ \int f_1(1-f_1)=\pi/4$ 得第三式。双端极限左边是 $4\langle Z,\nu(1)Z\rangle$，小长度处以二阶零点控制平方读数的误差，量级 $O(\epsilon)$。严格正性由[截锥判据](../../20261211-ising-c4-08-even-spectrum/criterion.md)和[位置读数 (2)](../../20261211-ising-c4-08-even-spectrum/radial.md)，也可直接把 $Z$ 的非零平方测度写在 $\Lambda^{-2}d\Lambda$ 上，条件位置方差为 $\Lambda^2$。

## 换轴与有理波

取 $q>0$。完整向量式在 $J_\ell$ 输出上给
$$
           J_\ell^*\nu(q)Z^\ell=-q^2 J_\ell^*\kappa Z_q ,
$$
因为换轴对真实迹标签作用为一，显式剪切余项与该标签正交。右边的 $Z_q=Z-J_t f_q+J_w[Mq/(M^2+q^2)]$ 先作整体。对另一 $s>0$ 取差，$J_w$ 部分由反射消去。对 $f_q-f_s$ 单独使用 $\kappa J_t$ 合法，此函数在零点二阶消失，且在无穷为 $O(M^{-2})$，在三半阶算子 $H_2=-\partial_M^2+2/M^2$ 的图中。因此
$$
       J_\ell^*\kappa J_t(f_q-f_s)
          =\frac{J_\ell^*\nu(q)Z^\ell}{q^2}
                       -\frac{J_\ell^*\nu(s)Z^\ell}{s^2}.
$$
有反射奇波时可先投到反射偶部再作两参数差，无需使奇波单独落入 $\kappa$ 域。第一式已得的有理函数给
$$
      M^2 \frac{J_\ell^*\nu(q)Z^\ell}{A q^2}
         =m(1-f_q)-2n(1-f_q)^2
         =h+(-h-n M\partial_M) f_q .
$$
取差即给所需表达式。

## 图稠密性

由三半阶截锥支撑，$\|\kappa J_t F\|\le\sqrt D\|H_2 F\|$，$D$ 是一份剪切的谱常数。右边的 $M^{-2}$ 与 $M^{-1}\partial_M$ 在该图上也连续。具体令 $F=M^{3/2}v(\log M)$，$\|H_2 F\|=\|(-\partial_x^2-2\partial_x+5/4)v\|_{L^2(dx)}$，用 Fourier 乘子的上盖即可，先对正半轴内紧支测试再作图闭包。

取 $q^2$ 的差商知闭张成包含每份 $M^2/(M^2+b)^2$，$b>0$。该族图稠密。事实上若连续图泛函消灭它们，则由
$$
    \frac{M^2}{(M^2+b)^2}=
           \int_0^\infty u e^{-bu}M^2e^{-uM^2}\,du
$$
及 Laplace 唯一性，消灭全部 $M^2 e^{-uM^2}$，因为它们的普通范数与 $H_2$ 范数分别为常数乘 $u^{-5/4}$ 和 $u^{-1/4}$。解析延拓到 $\Re u>0$ 后，在 $\Re u=1$ 作 Fourier 反演，任一紧支正质量测试均可写为 $M^2e^{-M^2}$ 乘 $M^2$ 的光滑紧支函数，积分在图中收敛。正质量紧支测试是 $H_2$ 的图核，见[三半阶域](../../20261211-ising-c4-08-even-spectrum/ward/trace.md)。故 (1) 第二式成立。
