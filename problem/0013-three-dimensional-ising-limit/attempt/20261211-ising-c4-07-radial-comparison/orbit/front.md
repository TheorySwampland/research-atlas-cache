# 高横动量下静止自旋的支撑上盖

Lacia，ising-c4-07。采用[真迹输入 (2)](scalar.md)、[同号零点 (1)](../chart/same.md)、[06 反号零点](../../20261211-c4-06-exterior-response/light/zero.md)、[内部质量图](../../20261211-ising-c4-02-entropy/harmonic.md)及相关候选输入。对下列各列，只需相应的复零点结论。真实剪切两列不需要[同向无减项](../metric/parallel.md)。可按单纤维的[下移](resolvent.md)或直接在伸缩不变概率上使用。

## 结论

记 $S$ 为静止自旋生成元。对 $q\ge1$ 置
$$
        A(q)=\int e^{iqx}\mu(dx),\qquad
        D_q=(1+M^2/q^2)^{1/2},\qquad
        C_q=\frac{2q|S|}{q^2+M^2}.
$$
$\mu$ 为内部交换测度，$M$ 为内部物理质量。对 $T,\delta>0$，任给以下参考长度波 $V$，
$$
 \begin{array}{c|c}
     V &\text{输入条件}\\ \hline
     J_\ell \mathcal H f,\ J_t\mathcal H f,\ J_w\mathcal S f
                              & f\in C_c^\infty(0,T)\\
     J_c\mathcal C g
                              & g\text{ 光滑偶，支在 }(-T,T)
 \end{array}
$$
有
$$
      \boxed{\qquad
      \|\mathbf1_{C_q>T+\delta}D_q A(q)V\|
                      \le C_{T,\delta,V,n}\,q^{-n}
                             \qquad(n=1,2,\ldots).
      \qquad}                                                       \tag{1}
$$
这里 $J_c=J_t+J_\ell/2$，$\mathcal H,\mathcal S,\mathcal C$ 为[三类参考变换](fiber.md)。$D_q$ 只含内部质量。常数可取为固定有限阶的输入测试范数乘仅依赖 $T,\delta,n$ 的上盖，一致于切线；不用限制 $M/q$ 的大小。负向传递用横反射。

注意 $C_q$ 与 [06 联合谱中的角变量](../../20261211-c4-06-exterior-response/scalar/spin.md)不同。若写 $X_q=2MS/(q^2+M^2)$，则 $|X_q|=(M/q)C_q$。故 (1) 在质量比逃向无穷时没有给 $X_q$ 的有限支撑。这是按**参考长度**的上盖，未断言每个内部长度截断向量都能以同长度的上述三列逼近。

## 所用波的零点及增长

写输入质量为 $N$，$h_s(N)=s^2/(N^2+s^2)$，$\Re s>0$，$N_q=\nu(q)Z$，$\nu(q)=1-A(q)$。取
$$
 \begin{aligned}
       W_\ell(q,s)&=-2N_q-\nu(q)J_\ell h_s,\\
       W_\pm(q,s)&=N_q-\nu(q)\left(J_t h_s
                                  \mp J_w\frac{sN}{N^2+s^2}\right).
 \end{aligned}
$$
三者分别是 $\nu(q)L_s,\nu(q)Z_{\pm s}$。在 $|j|\ge5$ 的每个自旋上，三份都在 $s=q-i\operatorname{sgn}(j) M$ 有至少 $|j|-4$ 阶零。确实 $W_\ell$ 由[标量稿 (2)](scalar.md)，$W_+$ 由[同号稿 (1)](../chart/same.md)，$W_-$ 由[反号稿](../../20261211-c4-06-exterior-response/light/zero.md)；后者在 $s$ 变量的位置与前两者相同。先在正质量紧带上读逐质量零点，阶数允许向下减为共同的 $|j|-4$。

存在固定整数 $K$，对任一份波 $W$ 有
$$
             \|D_q W(q,s)\|\le C(1+q+|s|)^K,
                   \qquad q\ge1,\quad\Re s\ge1 .                   \tag{2}
$$
它们关于 $s$ 在开右半平面也在此图范数中全纯。说明非对角剪切 $J_w$ 的处理。对 $D_qN_q$，[调和能量 (2)](../../20261211-ising-c4-02-entropy/harmonic.md)及[单纤维尾 (7)](fiber.md)给 $O(\sqrt q)$。对 $J_\ell h_s,J_t h_s$ 直接用质量图乘子界，因 $h_s$ 在无穷端衰减为 $N^{-2}$，在 $N\le2|s|$ 的分母可用 $\Re s$ 作下界。所有质量谱都只需线性增长。对 $J_w$ 先写
$$
        \frac{sN}{N^2+s^2}
         =s\,\frac{N}{N^2+1}
                     +\frac{sN(1-s^2)}{(N^2+s^2)(N^2+1)} .
$$
后项仍可直接用图乘子界，前项在 $\nu(q)$ 之后是 $s\,\nu(q)(Z_1-Z_{-1})/2$。分别用[调和能量 (1)、(3)](../../20261211-ising-c4-02-entropy/harmonic.md)在 $1-\cos(qx),\sin(qx)$ 两枚实窗上，得其质量一阶图范数至多 $C|s|(1+q)^2$，因为导数方差由 $C q^4\kappa$ 上盖且 $\|\Lambda Z_{\pm1}\|$ 一致有界。以上也证明在右半平面紧片上的全纯性。

## 垂直积分线上的指数上盖

记 $P=\mathbf1_{C_q>T+\delta}$，先加任意有界正质量段和有限自旋截断。$q$ 足够大时，$P$ 上必有 $|j|\ge5$。对 $q>2$ 在 $\Re s\ge1$ 用
$$
                  b_j(s)=
                    \frac{s-q+i\operatorname{sgn}(j)M}
                         {s+q-2+i\operatorname{sgn}(j)M}.
$$
零点可除，边界模为一。由 (2) 和半圆盘最大模原理，
$$
       \left\|\sum_j b_j(s)^{4-|j|}\,P_jP D_q W(q,s)\right\|
               \le C(1+q)^K |1+s|^{K+1},\qquad\Re s\ge1 .
$$
具体是先除以 $(1+s)^{K+1}$；有限带内各 $b_j$ 在无穷趋于一。可去零点由逐质量的稍大盘边界上盖在小盘内作最大模得到。最后常数与两个截断无关。

固定 $b_0>0$，令 $\gamma=b_0\log q$，取 $q$ 足够大。在 $s=\gamma+i y$，$|y|\le\sqrt q$ 的段上有
$$
 \begin{aligned}
  |b_j(s)|^{|j|-4}
  &\le\exp\left\{\frac{-2(|j|-4)(\gamma-1)(q-1)}
           {(q+\gamma-2)^2+(y+\operatorname{sgn}(j)M)^2}\right\}\\
  &\le e^{-(T+\delta/2)\gamma}\qquad\text{在 }P\text{ 上}.
 \end{aligned}
$$
因为分母至多 $(q^2+M^2)(1+O_{b_0}(q^{-1/2}))$，而 $2q(|j|-4)/(q^2+M^2)>T+\delta-8/q$。解除辅助截断得到
$$
        \|P D_q W(q,\gamma+i y)\|
               \le C q^{2K+2} e^{-(T+\delta/2)\gamma},
                        \qquad |y|\le\sqrt q .                     \tag{3}
$$
所写的粗幂不依赖 $b_0$。

## 逆 Laplace 积分

对 $\mathcal H$ 输入，把它改写成余弦输入。由 [08 Hardy 恒等式 (5)](../../20261211-ising-c4-08-even-spectrum/tail.md)，
$$
       \mathcal H f=\mathcal C g,\qquad
        g(t)=\int_t^\infty f(v)\frac{dv}{v}-f(t),\quad t>0 .
$$
$g$ 近零为常数，支在 $[0,T)$ 且 $\int_0^\infty g=0$，可光滑偶延拓。对一般余弦输入及正弦输入仍记长度函数为 $g$，取任一光滑延拓到 $(-T,T)$，正弦输入可用零延拓。写
$$
       a_\gamma(y)=\frac1{2\pi_{\rm c}}\int_{\mathbb R}
                           g(t)e^{(\gamma+iy)t}\,dt .
$$
则 $g(t)=\int a_\gamma(y)e^{-(\gamma+iy)t}dy$，并且任意整数 $l\ge0$ 有
$$
   |a_\gamma(y)|
        \le C_{l,g}\,e^{T\gamma}(1+\gamma)^l(1+|y|)^{-l}.
$$
令 $s=\gamma+iy$。指数波的余弦变换、正弦变换分别为 $\sqrt{2/\pi_{\rm c}}$ 乘 $h_s/s$ 和 $N/(N^2+s^2)$。均可在底层真实质量空间按绝对收敛积分。输出先限 $P$，其中不见各真实应力标签的恒等项，得到
$$
 \begin{aligned}
    P A(q)J_t h_s &=P((W_++W_-)/2-N_q),\\
    P A(q)J_\ell h_s &=P(W_\ell+2N_q),\\
    P A(q)J_w\frac{sN}{N^2+s^2}&=P(W_--W_+)/2 .
 \end{aligned}                                                      \tag{4}
$$
因此原来的三半阶输入中 $N_q$ 乘 $\int a_\gamma(y)/s\,dy=\int_0^\infty g(t)dt=0$。在 $J_c$ 的任意余弦输入中，$N_q$ 两项本来就相消。正弦项没有 $N_q$。由 (2) 和质量图的闭性，可在使用 (4) 后把 $D_q$ 送入积分。

于是只须对三份 $W$ 积 $\|P D_q W(q,s)\|\,|a_\gamma(y)/s|$。在 $|y|\le\sqrt q$ 用 (3)，故以 $q$ 的固定幂乘 $e^{-\delta\gamma/2}$ 上盖。选 $b_0$ 足够大使之为 $O(q^{-n})$。其余 $|y|>\sqrt q$ 用 (2)，固定了 $b_0$ 后再取 $l$ 充分大，克服 $q^{T b_0}$ 及所有已有多项式代价。低端 $q$ 的紧区间用质量图乘子界和输入的真实质量图范数即可。证明 (1)。

## 适用范围

按 $q\to\infty$ 固定严格余量 $\delta$ 时，(1) 对 $T$ 的边缘没有声称一致速度。若直接输入积分非零的 $\ell$ 或 $t$ 余弦窗，(4) 留下固定倍的 $P D_q N_q$，不能直接使用 (1)。这正是[三维尾系数](center.md#只用有限的迹谱)尚未排除的一列。
