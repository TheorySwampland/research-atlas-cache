# 有界面读数的首谱窗上盖

本端 ising-c4-07，Lacia。采用[有号角度 (1)–(4)](angle.md)的全部候选前提。以下常数对每枚实际切线一致。$B$ 为二次时钟，$\lambda$ 为其中心化谱底，$P$ 为该谱点投影，$g$ 为正取向的单位首态，$h$ 为参考正磁窗的预测。令 $\ell(e)=\log(2/e)$，$0<e\le1/2$。

**结论。** 有 $\kappa>0$、$C<\infty$ 使任意实中心化 $f\in\operatorname{Dom} B$，$\|f\|_2\le1$、$\|(B-\lambda)f\|_2\le e$ 时，

$$
    \boxed{\quad
       \|(1-P)f\|_1+\int w |D((1-P)f)|\,d\mu
                              \le C\ell(e)^{-\kappa} .
    \quad}                                                         \tag{1}
$$

因而对全部实有界面读数 $z$，$t\ge2$，

$$
 \begin{aligned}
     \|\mathbf1_{(\lambda,\lambda+e]}(B) z\|_2
         &\le C \ell(e)^{-\kappa}\|z\|_\infty,\\
     \left\|(1+B)^{1/2}
       \big[e^{t\lambda} e^{-tB}(z-Ez)-Pz\big]\right\|_2
         &\le C [\log(2+t)]^{-\kappa}\|z\|_\infty .
 \end{aligned}                                                     \tag{2}
$$

还可取任意确定的 $|\alpha(y)|\le w(y)$，将 $\int\alpha Dg Df\,d\mu$ 视为变速型的一阶扰动。若要直接用 (1)，乘在 $Df$ 上的量需除以 $w$ 后有界。这里只断言对所有 $|\alpha|\le w$ 有 $\left|\int\alpha Dh\,D((1-P)f)\,d\mu\right|\le C\ell(e)^{-\kappa}$，因 $Dh=1$。没有假设 $Dg$ 有确定上盖。

## 有界测试的定量回收

对中心化 $u$，若 $\|u\|_2+\|B^{1/2}u\|\le C_0$，则存在 $\theta>0$ 使

$$
          \|u\|_1\le C_{C_0}\left(\int |Du|\,d\mu\right)^\theta .
                                                                    \tag{3}
$$

先写出[严格隙稿 (2) 后的几何上盖](../review-heat/strict.md)的一种多项式版本。$0<d<1/2$，$t\ge d$，$|z|\le1$，$|y|\le d^{-1}$ 时，

$$
                  |D_y e^{-tA} z|\le C d^{-C_1}.                  \tag{4}
$$

用压缩性只须证明 $t=d$。在 $y$ 上方的高度 $c d$ 取一枚按自身单位归一的正磁窗 $H_{d,y}$，$c$ 为充分小的确定数。由[05 固定底面 (1)](../../20261211-ising-c4-05/oscillation.md)同严格隙稿的内端比较，$|D_y e^{-dA}z|\le C D_y u_{H_{d,y}}$。可在半宽 $d$ 的每一小片选一枚固定参考窗。将小片参考与 $H$ 比较，在高度 $C/d$ 转接。两端各按[远端比较 (5)](../review-heat/majorant.md)的两段振幅证明，内根到 $d$ 档的共同因子先消去。余下两份归一响应从 $d,1$ 到 $C/d$ 均有粗多项式下盖，按 [05 两段 (7)–(10)](../../20261211-ising-c4-05/second.md)与清洁 Harnack 只走 $O(1+|\log d|)$ 个固定倍率。近距离时也可先把远点放到 $C/d$ 用侧顶振幅的单侧下盖。具体将从内根到 $H$ 的协方差按清洁区逐级比较到该远点，再将远点同样比较到小片参考，路径均在两目标窗一端，远离先放到充分低的内根。各级高度及磁单位比有固定上盖，故得 (4)。先对有界柱，最后以二次逼近及 $D e^{-dA}$ 的有界性传递。

按[角度稿末节](angle.md)把 $\langle u,z\rangle$ 分段。起段 $[0,d]$ 代价 $C\sqrt d$。尾段 $[1/d,\infty)$ 代价 $C d^{1/4}$，因为[低能估计](../review-heat/ground.md#从一次下盖到固定磁窗)给 $u$ 在能量 $\le s$ 的谱质量至多 $C s^{1/2}$，对指数核积分即可。中段 $|y|>d^{-1}$ 代价至多 $C d\int_d^{1/d}t^{-1/2}dt\le C\sqrt d$。所余由 (4) 控制。因此

$$
     \|u\|_1\le C\left(d^{1/4}+d^{-1-C_1}\int|Du|\,d\mu\right) .
$$

优化 $d$ 即证 (3)，较大的一次范数情形直接用原二次上盖。

## 有号比值的定量取向

只需证 $f\perp g$ 的情形，可先减 $Pf$。按[角度稿](angle.md)在 $B$ 图中将第一槽用有界函数逼近到 $e$，第二槽 $g$ 用正取向热向量逼近到 $e$。取[两次预解 (4)](strong.md)，两份在解除封顶后的梯度 $F,G$ 满足

$$
  \|F-Df\|_{L^2(w\mu)}+\|G-Dg\|_{L^2(w\mu)}\le C e,
       \qquad G\ge0,\qquad \int w G\,d\mu\ge c_0>0 .               \tag{5}
$$

末式因 $\int w Dg\,d\mu=\lambda\langle g,h\rangle$ 及[单位重叠 (1)](../review-heat/ground.md)，这里及下文只须 $e$ 充分小。封顶足够大时近本征误差和至多 $C' e$，取 $b=C'e$、$a=b^{1/3}$。令 $U=G+b$，$r=\arctan(F/U)$，$L=l_a(G)$。由[有号角度 (4) 后的两乘子估计](angle.md)和[联合平均 (1)](average.md)，有确定 $0\le l\le1$、$|\rho|\le\pi/2$，记 $\varepsilon=\ell(e)^{-1/4}$，使

$$
        \|L-l\|_{L^2(w\mu)}+\|Lr-\rho\|_{L^2(w\mu)}
                                                 \le C\varepsilon .
$$

由 $\sup_{s\ge0}s(1-l_a(s))\le C/|\log a|$ 及 (5)，有
$(1-l)c_0\le C(\varepsilon+|\log a|^{-1})$，故 $\|r-\rho\|_{L^2(w\mu)}\le C\varepsilon$。又

$$
     c_0\le\int w U\,d\mu
         =\int w\sqrt{F^2+U^2}\cos r\,d\mu
         \le C(\cos\rho+\varepsilon).
$$

于是 $p=\tan\rho$ 有确定上盖。用
$F-p U=\sqrt{F^2+U^2}\sin(r-\rho)/\cos\rho$，
二次 Cauchy 及 (5) 给

$$
              \int w|D(f-pg)|\,d\mu\le C\varepsilon .
$$

对 $f-pg$ 用 (3) 得一次范数至多 $C\varepsilon^\theta$。首态的[统一高矩 (1)](../review-heat/moment.md)给某个 $q>2$ 上的 $\|g\|_q\le C$。由插值和 $f\perp g$，

$$
               |p|\le C\|f-pg\|_{q/(q-1)}
                        \le C\varepsilon^{\theta(1-2/q)} .
$$

这证明了 (1)，可用 $\kappa=\min(1,\theta(1-2/q))/4$。

## 从窗到热演化

对实谱窗内的单位向量应用 (1)，与 $z$ 配对取上确界即得 (2) 首行。第二行取 $e=t^{-1/2}$，近窗中 $(1+B)^{1/2}$ 一致有界，较远的中心化余谱用 $\sup_{x\ge t^{-1/2}}(1+\lambda+x)^{1/2}e^{-t x}\le C e^{-\sqrt t/2}$。有界时长区间可放大常数。取 $z=h$，再用 (5) 所用的一致重叠即可定量化[首态热提取 (2)](strong.md)。
